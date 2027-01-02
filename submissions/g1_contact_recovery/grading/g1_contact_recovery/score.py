"""Grade one XYZ submission. The package uses the original pilot scoring functions."""
import math, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
ROOT = Path(__file__).resolve().parent

def pairs(arr):
    if len(dict(arr)) != len(arr):
        raise ValueError('duplicate key')
    return dict(arr)

def load(p):
    return json.loads(Path(p).read_text(encoding='utf-8-sig'), object_pairs_hook=pairs)
KEY = ROOT.parents[1] / 'ground_truth' / 'g1_contact_recovery' / 'XYZ' / 'answer.json'
ref = load(KEY)['answer']

def num(x, integer=False):
    return x is None or (type(x) in ([int] if integer else [int, float]) and math.isfinite(x))

def dt(x, y):
    return float('inf') if x is None else abs(x - y)

def credit(x, y, b):
    e = dt(x, y)
    return 1 if e <= b else 0.5 if e <= 2 * b else 0

def valid(a):

    def req(b):
        if not b:
            raise ValueError('invalid entry or order')

    def ts(t):
        return t is None or (num(t, True) and 0 <= t <= 6380)
    req(isinstance(a, dict) and set(a) == set(ref['X']) and isinstance(a['events'], list))
    req(a['floor_foot'] in ['L', 'R', None] and a['peak_zone'] in ['head', 'hip', 'torso', 'arm', 'leg', 'none', None])
    req(ts(a['floor_ms']) and ts(a['pelvis_ms']) and num(a['pelvis_dz_cm']) and num(a['lidar_dz_cm']))
    last = -1
    for e in a['events']:
        req(isinstance(e, dict) and set(e) == set(ref['X']['events'][0]))
        req(ts(e['ms']) and (e['ms'] is None or e['ms'] >= last))
        if e['ms'] is not None:
            last = e['ms']
        req(e['side'] in ['L', 'R', 'C', None] and e['part'] in ['foot', 'shin', 'thigh', 'hand', 'arm', 'trunk', None])
        req(e['rung'] is None or (num(e['rung'], True) and 1 <= e['rung'] <= 7))
        req(type(e['sustained']) is bool or e['sustained'] is None)
        req(num(e['impulse_Ns']) and (e['impulse_Ns'] is None or e['impulse_Ns'] >= 0))

def match(e, b):
    w = credit(e['ms'], b['ms'], 80)
    s = 15 * (e['rung'] == b['rung'])
    if e['part'] == b['part']:
        s += 40 + 20 * (e['side'] == b['side']) + 10 * (e['sustained'] == b['sustained']) + 15 * (dt(e['impulse_Ns'], b['impulse_Ns']) <= max(4.0, 0.3 * b['impulse_Ns']))
    return w * s / 100

def evaluate(a, k):
    valid(a)
    b = ref[k]
    e = a['events']
    t = b['events']
    M = np.array([[match(x, y) for y in t] for x in e], dtype=float).reshape(len(e), len(t))
    ii, jj = linear_sum_assignment(-M)
    detail = [dict(pred=int(i) + 1, true=int(j) + 1, similarity=float(M[i, j])) for i, j in zip(ii, jj) if M[i, j] > 0]
    event = 160 * sum((r['similarity'] for r in detail)) / (len(e) + len(t))
    f = credit(a['floor_ms'], b['floor_ms'], 80)
    rest = 4 * f + 4 * (f > 0 and a['floor_foot'] == b['floor_foot']) + 4 * credit(a['pelvis_ms'], b['pelvis_ms'], 80) + 4 * (a['peak_zone'] == b['peak_zone'])
    rest += sum((2 * credit(a[n], b[n], 8) for n in ['pelvis_dz_cm', 'lidar_dz_cm']))
    return dict(score=event + rest, events=event, ground=rest, reported=len(e), truth=len(t), matches=detail)

def score(o):
    if not isinstance(o, dict) or set(o) != set(ref):
        raise ValueError('expected X Y Z')
    d = {k: evaluate(o[k], k) for k in ref}
    return dict(total=sum((v['score'] for v in d.values())) / 3, records=d)

def examples():
    results = []
    for ex in load(ROOT / "examples.json"):
        result = score(ex["answer"])["total"]
        if not math.isclose(result, ex["points"], abs_tol=1e-8):
            raise ValueError("wrong example score")
        results.append(dict(points=result, why=ex["why"]))
    return results

def trials():
    data = KEY.parent
    result = {}
    for name in ("max_63", "max_62", "direct", "fixed"):
        value = score(load(data / (name+".json")))
        expected = load(data / (name+"_score.json"))
        if value != expected:
            raise ValueError("saved breakdown differs: "+name)
        result[name] = dict(total=value["total"], **{k:r["score"] for k,r in value["records"].items()})
    return result

if __name__ == "__main__":
    if len(sys.argv)!=2:
        raise SystemExit("usage: score.py examples | trials | prediction.json")
    arg = sys.argv[1]
    result = examples() if arg=="examples" else trials() if arg=="trials" else score(load(arg))
    print(json.dumps(result, indent=2, allow_nan=False))
