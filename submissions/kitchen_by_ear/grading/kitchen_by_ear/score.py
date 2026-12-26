"""Score kitchen_by_ear. Python 3.10+, standard library only.

python3 -B grading/kitchen_by_ear/score.py                 check the worked examples
python3 -B grading/kitchen_by_ear/score.py entries.jsonl   score new answers, one JSON object per line
"""
import json
import math
import sys
from pathlib import Path

CASES = ("K01", "K02", "K03")
JOBS = {"beat", "bread", "crack_eggs", "cut", "drawer", "grate", "hob_beeps", "kettle_pour", "light_gas",
        "pan_1", "pan_2", "pasta", "pepper", "pound", "spread", "tap", "tip_in"}
GAP = 9.0           # breaks shorter than this are part of one stretch
FULL, HALF = 4.0, 8.0  # seconds of error for full and half credit
STATUS = ("ok", "timeout", "abstention", "empty", "invalid")


def number(v):
    return type(v) in (int, float) and math.isfinite(v)


def stretches(rows):
    """Return (valid stretches after merging short breaks, number of invalid rows)."""
    if not isinstance(rows, list):
        return {}, 0
    good, bad = {}, 0
    for r in rows:
        if (isinstance(r, list) and len(r) == 3 and isinstance(r[0], str) and r[0] in JOBS
                and number(r[1]) and number(r[2]) and 0 <= r[1] <= r[2]):
            good.setdefault(r[0], []).append([float(r[1]), float(r[2])])
        else:
            bad += 1
    for job, spans in good.items():
        spans.sort()
        merged = [spans[0]]
        for s, e in spans[1:]:
            if s - merged[-1][1] < GAP:
                merged[-1][1] = max(merged[-1][1], e)
            else:
                merged.append([s, e])
        good[job] = merged
    return good, bad


def near(a, b):
    d = round(abs(a - b), 6)
    return 1.0 if d <= FULL else 0.5 if d <= HALF else 0.0


def pair(p, r):
    """Credit for one predicted and one reference stretch. A start more than 8 s off is no match."""
    s = near(p[0], r[0])
    return (s + near(p[1], r[1])) / 2 if s else 0.0


def align(p, r, credit):
    """Best total credit of an order-preserving one-to-one matching."""
    t = [[0.0] * (len(r) + 1) for _ in range(len(p) + 1)]
    for i, x in enumerate(p, 1):
        for j, y in enumerate(r, 1):
            t[i][j] = max(t[i - 1][j], t[i][j - 1], t[i - 1][j - 1] + credit(x, y))
    return t[-1][-1]


def f1(hit, n, m):
    return 2 * hit / (n + m) if n + m else 1.0


def timeline(rows, key):
    pred, bad = stretches(rows)
    ref, _ = stretches(key["timeline"])
    hit, n = 0.0, bad
    for job, spans in pred.items():
        want = ref.get(job, [])
        hit += align(spans, want, pair)
        # A stretch seen on video but not annotated as audible is neither rewarded nor penalized.
        maybe = [o for o in key.get("optional", []) if o[0] == job]
        n += sum(1 for p in spans if any(pair(p, r) for r in want) or not any(near(p[0], o[1]) for o in maybe))
    return f1(hit, n, sum(map(len, ref.values()))) if hit else 0.0


def breaks(rows):
    """Return (well-formed breaks sorted by time, number of invalid rows)."""
    if not isinstance(rows, list):
        return [], 0
    good = [r for r in rows if isinstance(r, list) and len(r) == 3 and number(r[0]) and number(r[1])
            and 0 <= r[0] <= r[1] and isinstance(r[2], list)]
    return sorted(good, key=lambda r: (r[0], r[1])), len(rows) - len(good)


def break_credit(p, r):
    """Timing credit times agreement of the two ordered job lists."""
    same = align(p[2], r[2], lambda x, y: float(isinstance(x, str) and x == y))
    return pair(p, r) * f1(same, len(p[2]), len(r[2]))


def pan(rows, key):
    got, bad = breaks(rows)
    return f1(align(got, key["breaks"], break_credit), len(got) + bad, len(key["breaks"]))


def score(ans, key):
    """Points out of 100, with the parts."""
    if not isinstance(ans, dict):
        ans = {}
    c = ans.get("recipe")
    parts = {"timeline": round(55 * timeline(ans.get("timeline"), key), 2),
             "breaks": round(30 * pan(ans.get("breaks"), key), 2),
             "recipe": 15.0 if isinstance(c, str) and c.strip().upper() == key["recipe"] else 0.0}
    return round(sum(parts.values()), 2), parts


def main():
    here = Path(__file__).resolve()
    root = here.parents[2] / "ground_truth" / "kitchen_by_ear"
    keys = {}
    for c in CASES:
        k = json.loads((root / c / "answer.json").read_text(encoding="utf-8"))
        keys[k["id"]] = k["answer"]
    if len(sys.argv) == 1:
        for ex in json.loads(here.with_name("examples.json").read_text(encoding="utf-8")):
            got, parts = score(ex["answer"], keys[ex["id"]])
            print(f'{got:6.2f}  {ex["id"]}  {ex["why"]}')
            if abs(got - ex["points"]) > 0.005:
                raise SystemExit(f'Scoring example failed: expected {ex["points"]}, got {got} {parts}')
        return
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 score.py [entries.jsonl]")
    seen = {}
    for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        e = json.loads(line)
        if e.get("id") not in keys or e["id"] in seen:
            raise SystemExit(f'Unknown or repeated id: {e.get("id")}')
        status = e.get("status", "ok")
        if status not in STATUS:
            raise SystemExit("Unrecognized submission status")
        pts, parts = score(e.get("answer") if status == "ok" else None, keys[e["id"]])
        seen[e["id"]] = pts
        print(json.dumps({"id": e["id"], "points": pts, "parts": parts}))
    missing = [i for i in keys if i not in seen]
    print(json.dumps({"task_score": round(sum(seen.values()) / len(keys), 2) if not missing else None, "missing": missing}))


if __name__ == "__main__":
    main()
