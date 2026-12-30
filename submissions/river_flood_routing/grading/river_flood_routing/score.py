"""Score river_flood_routing using Python stdlib only."""
import json, math, sys
from pathlib import Path
def num(x): return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
def score_case(ans, key):
    if not isinstance(ans, dict): return 0
    pts = 0
    for k, hi_r, hi_p, lo_r, lo_p in [
        ("peak_downstream_cfs", 0.08, 30, 0.15, 15),
        ("mean_downstream_cfs", 0.08, 25, 0.15, 12),
        ("min_downstream_cfs", 0.10, 20, 0.20, 10),
    ]:
        v = ans.get(k)
        if num(v) and float(v) > 0:
            rel = abs(float(v) - float(key[k])) / max(abs(float(key[k])), 1.0)
            pts += hi_p if rel <= hi_r else (lo_p if rel <= lo_r else 0)
    v = ans.get("peak_hour")
    if num(v):
        d = abs(float(v) - float(key["peak_hour"]))
        pts += 25 if d <= 4 else (12 if d <= 10 else 0)
    return pts
def load_keys(root):
    return {json.loads(p.read_text())["id"]: json.loads(p.read_text())["answer"] for p in sorted((root / "ground_truth/river_flood_routing").glob("*/answer.json"))}
if __name__ == "__main__":
    script = Path(__file__).resolve(); keys = load_keys(script.parents[2])
    if len(sys.argv) == 1:
        for ex in json.loads(script.with_name("examples.json").read_text()):
            sc = score_case(ex["answer"], keys[ex["id"]])
            if sc != ex["points"]: raise SystemExit(f"Mismatch on {ex['id']}: {sc} vs {ex['points']}")
            print(sc, ex["id"], ex["why"])
    elif len(sys.argv) == 2:
        entries = [json.loads(ln) for ln in Path(sys.argv[1]).read_text().splitlines() if ln.strip()]
        by_id = {e["id"]: e for e in entries}
        scores = {cid: (score_case(by_id[cid].get("answer"), k) if cid in by_id and by_id[cid].get("status","ok")=="ok" else 0) for cid, k in keys.items()}
        print(json.dumps({"case_scores": scores, "task_score": round(sum(scores.values())/len(scores), 2)}, indent=2))
