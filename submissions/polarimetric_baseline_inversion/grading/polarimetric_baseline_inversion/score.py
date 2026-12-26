"""Standard-library scoring of independently measured complex Q/U visibilities."""
import csv,json,sys,math
from pathlib import Path
TASK='polarimetric_baseline_inversion';ID=TASK+'/A01';ROOT=Path(__file__).resolve().parents[2]
def read(path):
 def no_dup(pairs):
  d={}
  for k,v in pairs:
   if k in d:raise ValueError('duplicate key')
   d[k]=v
  return d
 return json.loads(Path(path).read_text(),object_pairs_hook=no_dup)
def data():
 key=read(ROOT/'ground_truth'/TASK/'A01'/'answer.json')['answer']['polarization_mJy']
 with (ROOT/'inputs'/TASK/'A01'/'withheld_polarization_epochs.csv').open() as f:
  tol={r['query_id']:float(r['full_credit_radius_mJy']) for r in csv.DictReader(f)}
 assert set(tol)==set(key) and len(key)==32
 return key,tol
def points(answer,key,tol):
 if type(answer) is not dict:return 0.
 v=answer.get('polarization_mJy')
 if type(v) is not dict:return 0.
 p=0
 for k,z in key.items():
  row=v.get(k)
  if type(row) is not dict:continue
  for s,target in z.items():
   x=row.get(s)
   if type(x) is not list or len(x)!=2 or any(type(t) not in (int,float) for t in x):continue
   try:
    if not all(math.isfinite(t) for t in x):continue
    e=math.hypot(x[0]-target[0],x[1]-target[1])
    # 1e-12 mJy numerical slack only for inclusive boundary evaluation.
    p+=100 if e<=tol[k]+1e-12 else 50 if e<=2*tol[k]+1e-12 else 0
   except (TypeError,OverflowError,ValueError):continue
 return p/(2*len(key))
def main(argv):
 k,t=data()
 if len(argv)==1:
  for ex in read(Path(__file__).with_name('examples.json')):
   score=points(ex['answer'],k,t)
   assert ex['id']==ID and score==ex['points'],(score,ex['points'])
   print(score,ex['why'])
  return
 if len(argv)!=2:raise SystemExit('Usage: python3 score.py [response.json]')
 try:
  v=read(argv[1])
  if type(v) is dict and 'id' in v:
   if v['id']!=ID:raise ValueError('wrong case')
   status=v.get('status','ok')
   if status not in {'ok','timeout','abstention','empty','invalid'}:raise ValueError('invalid status')
   v=v.get('answer') if status=='ok' else None
  score=points(v,k,t)
 except (ValueError,TypeError,OSError,ArithmeticError):score=0.
 print(json.dumps({'id':ID,'points':score,'task_score':score}))
if __name__=='__main__':main(sys.argv)
