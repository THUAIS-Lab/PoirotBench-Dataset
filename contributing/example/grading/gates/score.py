"""Score the synthetic example. Uses only the Python standard library."""
import json
import sys
from decimal import Decimal
from pathlib import Path


def points(answer, key):
    if not isinstance(answer, dict):
        return 0
    first = answer.get("first_gate")
    speed = answer.get("speed_m_s")
    ok = isinstance(first, str) and first.strip().upper() == key["first_gate"]
    total = 40 if ok else 0
    if type(speed) in (int, float):
        v = Decimal(str(speed))
        target = Decimal(str(key["speed_m_s"]))
        if v.is_finite() and v >= 0 and abs(v - target) <= Decimal("0.05"):
            total += 60
    return total


if __name__ == "__main__":
    script = Path(__file__).resolve()
    reference = script.parents[2] / "ground_truth/gates/G01/answer.json"
    key = json.loads(reference.read_text(encoding="utf-8"))
    if len(sys.argv)==1:
        for ex in json.loads(script.with_name("examples.json").read_text(encoding="utf-8")):
            score = points(ex["answer"], key["answer"])
            if ex["id"] != key["id"] or score != ex["points"]:
                raise SystemExit("Scoring example failed")
            print(score, ex["why"])
    elif len(sys.argv)==2:
        entries = [json.loads(line) for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if line.strip()]
        if len(entries)!=1 or entries[0].get("id")!=key["id"]:
            raise SystemExit("Expected one entry for gates/G01")
        entry=entries[0]
        status=entry.get("status","ok")
        if status not in ("ok","timeout","abstention","empty","invalid"):
            raise SystemExit("Unrecognized submission status")
        score=points(entry.get("answer"),key["answer"]) if status=="ok" else 0
        print(json.dumps(dict(id=key["id"], points=score, task_score=score)))
    else:
        raise SystemExit("Usage: python3 score.py [entries.jsonl]")
