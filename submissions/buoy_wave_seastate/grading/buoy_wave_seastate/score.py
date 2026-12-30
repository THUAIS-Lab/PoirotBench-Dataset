"""Score buoy_wave_seastate using Python stdlib only."""
import json, math, sys
from pathlib import Path
def num(x): return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
def score_case(ans, key):
    if not isinstance(ans, dict): return 0
    pts = 0
    for k, hi_t, hi_p, lo_t, lo_p in [
        ("peak_wvht_m", 0.10, 25, 0.20, 12),
        ("peak_hour", 1.0, 20, 3.0, 10),
        ("peak_dpd_s", 0.8, 20, 1.6, 10),
        ("mean_apd_s", 0.35, 20, 0.70, 10),
        ("storm_growth_ratio", 0.08, 15, 0.16, 7),
    ]:
        v = ans.get(k)
        if num(v):
            d = abs(float(v) - float(key[k]))
            pts += hi_p if d <= hi_t else (lo_p if d <= lo_t else 0)
    return pts
def load_keys(root):
    return {json.loads(p.read_text())["id"]: json.loads(p.read_text())["answer"] for p in sorted((root / "ground_truth/buoy_wave_seastate").glob("*/answer.json"))}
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
