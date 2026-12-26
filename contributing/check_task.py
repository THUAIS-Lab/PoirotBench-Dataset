#!/usr/bin/env python3
"""Prepare or inspect one PoirotBench candidate. Standard library, no network or uploads."""
import argparse
import hashlib
import json
import math
import re
import stat
import sys
import tempfile
import zipfile
from pathlib import Path


def need(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    record = {}
    for k, v in pairs:
        need(k not in record, f"Duplicate JSON key: {k}")
        record[k] = v
    return record


def invalid_number(value):
    raise ValueError(f"Invalid JSON number: {value}")


def decode(text):
    return json.loads(text, object_pairs_hook=unique, parse_constant=invalid_number)


def encode(data):
    return json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def sha(stream):
    h = hashlib.sha256()
    for b in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(b)
    return h.hexdigest()


def component(s):
    need(isinstance(s, str) and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", s)
         and not s.endswith("."), f"Use a simple file or case name: {s!r}")
    return s


def task_id(s):
    need(isinstance(s, str) and re.fullmatch(r"[a-z][a-z0-9_]*", s),
         "Use a lowercase task ID, starting with a letter")
    return s


def new(t):
    root = Path(task_id(t))
    need(not root.exists(), f"{root} already exists")
    def save(name, value):
        f = root / name
        f.parent.mkdir(parents=True, exist_ok=True)
        with f.open("x", encoding="utf-8") as out:
            out.write(value if isinstance(value, str) else json.dumps(value, indent=2) + "\n")

    case = {"case": "A01", "inputs": ["clue.csv"], "weight": 1, "prompt_language": "en"}
    save("task.json", {"task": t, "title": "", "category": "", "grading": "automatic",
         "difficulty": "", "solution": "", "sources": "", "reuse_terms": "", "privacy": "",
         "cleared_for_release": False, "partial_credit": True,
         "scoring_command": "", "grading_files": [f"grading/{t}/score.py"], "cases": [case]})
    save(f"inputs/{t}/A01/prompt.txt", "")
    save(f"ground_truth/{t}/A01/answer.txt", "")
    save(f"ground_truth/{t}/A01/answer.json", {"id": t+"/A01", "answer": {}, "evidence": ["evidence.md"]})
    save(f"ground_truth/{t}/A01/evidence.md", "")
    save(f"tasks/{t}.md", "")
    save(f"grading/{t}/score.py", "")
    save(f"grading/{t}/examples.json", [
        {"id": t+"/A01", "answer": {}, "points": n, "why": ""} for n in (100, 50, 0)])
    print(f"Created {root}. Fill the empty files and task.json, then add your own input files.")


def validate(names, op, against=None):
    used = set()
    digests = {}
    def read(name):
        used.add(name)
        need(name in names, f"Missing file: {name}")
        with op(name) as src:
            b = src.read(4 * 1024 * 1024 + 1)
        need(len(b) <= 4 * 1024 * 1024, f"Move bulky evidence out of the text field: {name}")
        s = b.decode("utf-8-sig")
        need(s.strip(), f"Empty file: {name}")
        digests[name] = hashlib.sha256(b).hexdigest()
        return s

    def data(name):
        try:
            return decode(read(name))
        except ValueError as error:
            raise ValueError(f"{name}: {error}") from error

    def get_hash(name):
        used.add(name)
        need(name in names, f"Missing file: {name}")
        if name not in digests:
            with op(name) as src:
                digests[name] = sha(src)
        need(digests[name] != hashlib.sha256(b"").hexdigest(), f"Empty file: {name}")
        return digests[name]

    meta = data("task.json")
    t = task_id(meta["task"])
    if against:
        with against.open(encoding="utf-8-sig") as f:
            reserved = {decode(s)["task"] for s in f if s.strip()}
        need(t not in reserved, f"Existing task ID {t}. Review as an extension or use a distinct ID.")
    for field in ("title", "difficulty", "solution", "sources", "reuse_terms", "privacy", "scoring_command"):
        need(isinstance(meta.get(field), str) and meta[field].strip(), f"Fill in {field} in task.json")
    need(meta["cleared_for_release"] is True, "Check privacy and permission before marking cleared_for_release true")
    category = meta.get("category", "")
    need(isinstance(category, str) and category.isprintable(), "Use a single line of text for category")
    category = category.strip() or "undecided"
    need(meta["grading"] in ("automatic", "human", "hybrid"), "Unknown grading method")
    need(type(meta["partial_credit"]) is bool, "Specify partial_credit as true or false")
    rubric = f"tasks/{t}.md"
    read(rubric)
    graders = meta["grading_files"]
    need(isinstance(graders, list) and graders and len(set(graders)) == len(graders), "Declare your scoring script first in grading_files")
    need(graders[0].startswith(f"grading/{t}/"), "List your task-specific scoring script first")
    if meta["grading"] in ("human", "hybrid"):
        need(any(f.startswith("worksheets/") for f in graders), "Include the manual worksheet")
    for f in graders:
        need(f.startswith((f"grading/{t}/", "worksheets/")) and f != f"grading/{t}/examples.json",
             f"Unexpected grading path: {f}")
        if f==graders[0]:
            read(f)
        else:
            get_hash(f)
    need(isinstance(meta["cases"], list) and meta["cases"], "Supply at least one case")
    rows, ids, blind, refs = [], set(), set(), set()
    for c in meta["cases"]:
        case = component(c["case"])
        uid = t+"/"+case
        need(uid not in ids, f"Duplicate ID: {uid}")
        ids.add(uid)
        need(type(c["weight"]) is int and c["weight"] > 0, f"{uid}: use a positive integer weight")
        lang = c["prompt_language"]
        need(isinstance(lang, str) and re.fullmatch(r"[a-z]{2,3}(-[A-Za-z0-9]+)*", lang),
             f"{uid}: specify the prompt language")
        p, g = f"inputs/{uid}/", f"ground_truth/{uid}/"
        prompt = p+"prompt.txt"
        en = prompt if lang=="en" else f"prompts/en/{uid}.txt"
        read(prompt)
        read(en)
        keys = g+"answer.json"
        ans = data(keys)
        need(ans["id"] == uid and isinstance(ans["answer"],dict) and ans["answer"], f"{uid}: check answer.json ID and answer fields")
        read(g+"answer.txt")
        for arr in (c["inputs"], ans["evidence"]):
            need(isinstance(arr,list) and arr and len(arr)==len(set(arr)), f"{uid}: declare distinct inputs and independent evidence")
        inputs = [p+component(n) for n in c["inputs"]]
        evidence = [g+component(n) for n in ans["evidence"]]
        need(not (set(c["inputs"]) & {"prompt.txt","answer.json","answer.txt"}), f"{uid}: invalid clue filename")
        need(not (set(ans["evidence"]) & {"answer.txt","answer.json"}), f"{uid}: evidence must be separate from the answer")
        allowed = [prompt,en,*inputs]
        withheld = [keys,g+"answer.txt",*evidence]
        blind.update(get_hash(f) for f in allowed)
        refs.update(get_hash(f) for f in withheld)
        rows.append(dict(id=uid, task=t, case=case, category=category,
                         condition=c.get("condition",""), level=c.get("level",""),
                         weight=c["weight"], grading=meta["grading"], prompt=prompt, inputs=inputs,
                         ground_truth=keys, rubric=rubric, note=c.get("note",""),
                         reference_files=evidence, sha256={f:get_hash(f) for f in [*allowed,*withheld,rubric]},
                         prompt_en=en, prompt_language=lang, answer_text=g+"answer.txt",
                         availability="available", archive=t+".zip"))
    need(not blind.intersection(refs), "A solver file duplicates a reference file")
    examples = data(f"grading/{t}/examples.json")
    need(isinstance(examples,list), "Use a JSON array of grading examples")
    scores, seen = set(), set()
    for ex in examples:
        need(ex["id"] in ids and isinstance(ex["answer"],dict) and ex["answer"], "Invalid grading example")
        key = ex["id"],json.dumps(ex["answer"],sort_keys=True)
        need(key not in seen, "Repeated grading example")
        seen.add(key)
        n = ex["points"]
        need(type(n) in (int,float) and 0 <= n <= 100 and math.isfinite(n), "Example points outside 0–100")
        need(isinstance(ex.get("why"),str) and ex["why"].strip(), "Explain every example score")
        scores.add(n)
    need({0,100}<=scores, "Show both a full-credit and a zero-credit answer")
    need(bool(scores-{0,100}) == meta["partial_credit"], "Partial credit flag and examples disagree")
    text = "".join(encode(r)+"\n" for r in rows)
    if "manifest.jsonl" in names:
        need(text==read("manifest.jsonl"), "Generated manifest differs from the files or metadata")
    need(used==names, f"Undeclared files: {sorted(names-used)[:4]}")
    return t, text, rows


def safe_names(paths):
    names = set()
    folded = set()
    for name in paths:
        for part in name.split("/"):
            component(part)
        need(name.casefold() not in folded, f"Ambiguous or duplicate path: {name}")
        folded.add(name.casefold())
        names.add(name)
    return names


def pack(root):
    need(root.is_dir() and not root.is_symlink(), "Choose a regular task folder")
    files = []
    for f in root.rglob("*"):
        need(not f.is_symlink(), f"Link not permitted: {f.name}")
        if f.name==".DS_Store" or "__pycache__" in f.parts:
            continue
        if not f.is_dir():
            need(f.is_file(), f"Expected a regular file: {f.name}")
            files.append(f.relative_to(root).as_posix())
    names = safe_names(files)
    need("manifest.jsonl" not in names, "The kit generates manifest.jsonl. Keep it outside the source folder.")
    t, text, _ = validate(names,lambda n:(root/n).open("rb"))
    out = root.resolve().parent / (t+".zip")
    need(not out.exists(), f"{out.name} exists. Save the previous version elsewhere before rebuilding.")
    with zipfile.ZipFile(out,"x",compression=zipfile.ZIP_DEFLATED,compresslevel=1) as z:
        for n in sorted(names):
            z.write(root/n,n)
        z.writestr("manifest.jsonl",text)
    check(out,None,None)


def report(path, t, digest, rows):
    """Keep the submitted family name literal in the Markdown review sheet."""
    family = rows[0]["category"]
    ticks = "`" * (1 + max((len(run) for run in re.findall(r"`+", family)), default=0))
    lines = [f"## Review of `{t}`", "", f"Archive SHA-256 `{digest}`", "",
             f"Family {ticks} {family} {ticks} · {rows[0]['grading']} grading · {len(rows)} case(s)",
             "", "| Case | Inputs | Evidence files | Weight | Blind run | Reference check |",
             "| --- | ---: | ---: | ---: | --- | --- |"]
    for r in rows:
        lines.append(f"| `{r['id']}` | {len(r['inputs'])} | {len(r['reference_files'])} | {r['weight']} | pending | pending |")
    lines += ["", "### Review decisions", "",
              "- [ ] Confirm permission to reuse and redistribute every component. Inspect all files for privacy.",
              "- [ ] Check novelty, solvability from the allowed inputs and possible answer leaks.",
              "- [ ] Independently verify the reference, including uncertainty and alternative valid answers.",
              "- [ ] Reproduce full, partial where applicable and zero credit. Verify weights and 0–100 normalization.",
              "- [ ] Confirm the integration PR preserves the previous release.", "",
              "Decision and rationale (request changes, accept for integration, or decline)", "",
              "Submission PR or issue, target release and integration PR", ""]
    with path.open("x", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Created a review sheet at {path}")


def prepare_pr(z, t, rows, digest):
    """Copy the reviewable text from a validated submission, without running code."""
    parent = Path("submissions")
    need(not parent.is_symlink(), "Choose a checkout with a regular submissions directory")
    parent.mkdir(exist_ok=True)
    dest = parent / t
    need(not dest.exists() and not dest.is_symlink(), f"{dest} exists. Compare revisions in a fresh folder.")
    meta = decode(z.read("task.json").decode("utf-8-sig"))
    files = {"task.json", rows[0]["rubric"], f"grading/{t}/examples.json", meta["grading_files"][0]}
    for row in rows:
        files.update(row[k] for k in ("prompt", "prompt_en", "ground_truth", "answer_text"))
    # Only include text already checked by validate(). Clues, evidence and
    # secondary dependencies stay in the complete ZIP, even if they are text.
    with tempfile.TemporaryDirectory(dir=parent) as temp:
        draft = Path(temp) / t
        for name in sorted(files):
            data = z.read(name)
            need(b"\0" not in data, f"Expected text for review: {name}")
            path = draft / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as f:
                f.write(data)
        (draft / "archive.sha256").write_text(digest + "\n", encoding="ascii")
        draft.rename(dest)
    print(f"Prepared {dest} for local review. Inspect the files before committing. Nothing was uploaded.")


def check(archive,expected,against,sheet=None,pr=False):
    with archive.open("rb") as fh:
        actual=sha(fh)
        if expected:
            need(expected.lower()==actual,"Archive SHA-256 mismatch")
        fh.seek(0)
        with zipfile.ZipFile(fh) as z:
            members=z.infolist()
            names=safe_names(i.filename for i in members)
            for i in members:
                need(i.orig_filename==i.filename and not (i.flag_bits&1)
                     and stat.S_IFMT(i.external_attr>>16) in (0,stat.S_IFREG), "Unexpected ZIP entry")
            need("manifest.jsonl" in names,"Use a candidate ZIP made by this kit")
            t, _, rows = validate(names,z.open,against)
            if pr:
                prepare_pr(z, t, rows, actual)
    print(f"Structure OK: {t}, {len(rows)} case(s). Archive: {archive.name}\nSHA-256: {actual}")
    print("Human review still needed for permissions, privacy, leakage, ground truth and scores.")
    if sheet:
        report(sheet,t,actual,rows)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="cmd",required=True)
    sub.add_parser("new").add_argument("task")
    sub.add_parser("pack").add_argument("folder",type=Path)
    draft = sub.add_parser("prepare-pr",help="Write review files under submissions/ locally")
    draft.add_argument("archive",type=Path)
    review = sub.add_parser("check")
    review.add_argument("archive",type=Path)
    review.add_argument("--sha256")
    review.add_argument("--against",type=Path,help="A trusted local release manifest for ID checks")
    review.add_argument("--report",type=Path,help="Create a new Markdown review sheet without posting it")
    args = cli.parse_args()
    if args.cmd=="new":
        new(args.task)
    elif args.cmd=="pack":
        pack(args.folder)
    elif args.cmd=="prepare-pr":
        check(args.archive,None,None,pr=True)
    else:
        check(args.archive,args.sha256,args.against,args.report)


if __name__ == "__main__":
    try:
        main()
    except (AttributeError, KeyError, OSError, RuntimeError, TypeError, ValueError, OverflowError,
            RecursionError, EOFError, zipfile.BadZipFile) as e:
        print(f"Check failed: {e}",file=sys.stderr)
        raise SystemExit(1)
