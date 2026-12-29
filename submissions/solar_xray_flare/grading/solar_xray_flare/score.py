"""Score solar_xray_flare using Python stdlib only."""
import json, math, sys
from pathlib import Path
def num(x): return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
def score_case(ans, key):
    if not isinstance(ans, dict): return 0
    pts = 0
    v = ans.get("peak_minute")
    if num(v):
        d = abs(float(v) - float(key["peak_minute"]))
        pts += 25 if d <= 3 else (12 if d <= 10 else 0)
    v = ans.get("peak_flux_log10")
    if num(v):
        d = abs(float(v) - float(key["peak_flux_log10"]))
        pts += 25 if d <= 0.06 else (12 if d <= 0.12 else 0)
    v = ans.get("flare_letter")
    if isinstance(v, str) and v.strip().upper() == key["flare_letter"]:
        pts += 15
    v = ans.get("background_flux_log10")
    if num(v):
        d = abs(float(v) - float(key["background_flux_log10"]))
        pts += 15 if d <= 0.08 else (7 if d <= 0.16 else 0)
    v = ans.get("excess_fluence_jm2")
    if num(v) and float(v) >= 0:
        rel = abs(float(v) - float(key["excess_fluence_jm2"])) / max(abs(float(key["excess_fluence_jm2"])), 1e-9)
        pts += 20 if rel <= 0.12 else (10 if rel <= 0.25 else 0)
    return pts
def load_keys(root):
    return {json.loads(p.read_text())["id"]: json.loads(p.read_text())["answer"] for p in sorted((root / "ground_truth/solar_xray_flare").glob("*/answer.json"))}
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
