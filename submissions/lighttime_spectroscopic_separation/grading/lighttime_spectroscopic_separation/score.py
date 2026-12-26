"""Standalone PoeirotBench grader, no nonstandard dependencies."""
import json
import sys
from decimal import Decimal
from pathlib import Path

TASK = "lighttime_spectroscopic_separation"
ID = TASK + "/A01"

def points(answer, reference):
    if not isinstance(answer, dict) or set(answer) != {"separation_km_s"}:
        return Decimal("0")
    values = answer["separation_km_s"]
    if not isinstance(values, dict):
        return Decimal("0")
    total = 0
    for epoch, target in reference["separation_km_s"].items():
        value = values.get(epoch)
        if type(value) not in (int, float):
            continue
        v = Decimal(str(value))
        if not v.is_finite() or v < 0:
            continue
        d = abs(v - Decimal(str(target)))
        total += 100 if d <= 4 else 50 if d <= 8 else 0
    return Decimal(total) / Decimal(len(reference["separation_km_s"]))

def read_json(path):
    def reject_duplicate_pairs(pairs):
        out = {}
        for k, v in pairs:
            if k in out:
                raise ValueError(f"duplicate JSON key {k}")
            out[k] = v
        return out
    return json.loads(path.read_text(encoding="utf-8"),object_pairs_hook=reject_duplicate_pairs)

def main(argv):
    here = Path(__file__).resolve()
    g = here.parents[2] / f"ground_truth/{TASK}/A01/answer.json"
    key = read_json(g)
    if len(argv) == 1:
        for ex in read_json(here.with_name("examples.json")):
            score = points(ex["answer"], key["answer"])
            if ex["id"] != ID or score != Decimal(str(ex["points"])):
                raise SystemExit("Scoring example failed")
            print(score, ex["why"])
        return
    if len(argv) != 2:
        raise SystemExit("Usage: python3 score.py [response.json]")
    try:
        response = read_json(Path(argv[1]))
        if isinstance(response, dict) and "id" in response:
            if response["id"] != ID:
                raise ValueError("response case ID does not match")
            status = response.get("status", "ok")
            if status not in {"ok", "timeout", "abstention", "empty", "invalid"}:
                raise ValueError("unrecognized status")
            response = response.get("answer") if status == "ok" else None
        score = points(response, key["answer"])
    except (ValueError, TypeError, OSError):
        score = Decimal("0")
    print(json.dumps({"id": ID, "points":float(score), "task_score":float(score)}))

if __name__ == "__main__":
    main(sys.argv)
