"""Score pleth_respiration using Python stdlib only."""
import json, math, sys
from pathlib import Path

def score_case(ans, key):
    if not isinstance(ans, dict):
        return 0
    pts = 0
    hr = ans.get("mean_hr_bpm")
    if isinstance(hr, (int, float)) and not isinstance(hr, bool) and math.isfinite(hr):
        dh = abs(float(hr) - float(key["mean_hr_bpm"]))
        if dh <= 1.5: pts += 30
        elif dh <= 3.0: pts += 15
    rr = ans.get("mean_rr_brpm")
    if isinstance(rr, (int, float)) and not isinstance(rr, bool) and math.isfinite(rr):
        dr = abs(float(rr) - float(key["mean_rr_brpm"]))
        if dr <= 1.0: pts += 50
        elif dr <= 2.0: pts += 25
        elif dr <= 3.0: pts += 10
    tr = ans.get("rr_trend")
    if isinstance(tr, str) and tr.strip().lower() == key["rr_trend"]:
        pts += 20
    return pts

def load_keys(root):
    out = {}
    for p in sorted((root / "ground_truth/pleth_respiration").glob("*/answer.json")):
        obj = json.loads(p.read_text(encoding="utf-8"))
        out[obj["id"]] = obj["answer"]
    return out

if __name__ == "__main__":
    script = Path(__file__).resolve()
    root = script.parents[2]
    keys = load_keys(root)
    if len(sys.argv) == 1:
        for ex in json.loads(script.with_name("examples.json").read_text(encoding="utf-8")):
            sc = score_case(ex["answer"], keys[ex["id"]])
            if sc != ex["points"]:
                raise SystemExit(f"Mismatch on {ex['id']}: got {sc}, expected {ex['points']}")
            print(sc, ex["id"], ex["why"])
    elif len(sys.argv) == 2:
        entries = [json.loads(ln) for ln in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if ln.strip()]
        by_id = {e["id"]: e for e in entries}
        scores = {}
        for cid, key in keys.items():
            e = by_id.get(cid, {})
            scores[cid] = score_case(e.get("answer"), key) if e.get("status", "ok") == "ok" else 0
        task_score = round(sum(scores.values()) / len(scores), 2)
        print(json.dumps({"case_scores": scores, "task_score": task_score}, indent=2))
