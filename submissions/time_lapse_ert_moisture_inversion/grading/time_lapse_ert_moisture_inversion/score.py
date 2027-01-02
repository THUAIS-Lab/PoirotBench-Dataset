"""Score independent measured volumetric water profiles, percentage-point RMS."""
import sys,json,math
from pathlib import Path
T='time_lapse_ert_moisture_inversion';ID=T+'/A01';ROOT=Path(__file__).resolve().parents[2];G=ROOT/'ground_truth'/T/'A01'
def read(p):
 def strict(pairs):
  d={}
  for k,v in pairs:
   if k in d:raise ValueError('duplicate key')
   d[k]=v
  return d
 return json.loads(Path(p).read_text(),object_pairs_hook=strict,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('invalid constant')))
def valid(row):
 return type(row) is list and len(row)==14 and all(type(x) in (int,float) and math.isfinite(x) and 0<=x<=100 for x in row)
def details(answer,key):
 total=0;counts={100:0,50:0,0:0};out={}
 if type(answer) is not dict or type(answer.get('profiles')) is not dict:answer={'profiles':{}}
 for campaign,probes in key['profiles'].items():
  out[campaign]={};p=answer['profiles'].get(campaign)
  for probe,t in probes.items():
   val=p.get(probe) if type(p) is dict else None;rms=None;pts=0
   try:
    if valid(val):
     e=[(a-b)**2 for a,b in zip(val,t) if b is not None];rms=math.sqrt(sum(e)/len(e));pts=100 if rms<=1.5+1e-12 else 50 if rms<=3.0+1e-12 else 0
   except (ValueError,TypeError,OverflowError,ArithmeticError):rms=None;pts=0
   total+=pts;counts[pts]+=1;out[campaign][probe]={'rms_pp':rms,'points':pts}
 n=sum(counts.values())
 return {'id':ID,'points':total/n,'task_score':total/n,'full_profiles':counts[100],'half_profiles':counts[50],'zero_profiles':counts[0],'profiles':out}
def main():
 key=read(G/'answer.json')['answer']
 if len(sys.argv)==1:
  for ex in read(Path(__file__).with_name('examples.json')):
   s=details(ex['answer'],key)['points'];assert ex['id']==ID and abs(s-ex['points'])<1e-9,(s,ex['points']);print(s,ex['why'])
 elif len(sys.argv)==2:
  try:
   a=read(sys.argv[1])
   if type(a) is dict and 'id' in a:a=a.get('answer') if a['id']==ID and a.get('status','ok')=='ok' else None
   result=details(a,key)
  except (TypeError,ValueError,OverflowError,OSError):result=details(None,key)
  print(json.dumps(result,allow_nan=False))
 else:raise SystemExit('Usage: score.py [response.json]')
if __name__=='__main__':main()
