"""MIT. Score fixed archaeological sign positions by canonical Unicode identity."""
import json,re,sys
from pathlib import Path
UID='haft_tappeh_sign_sequence/A01'
def cp(s):
 if not isinstance(s,str):return ''
 s=s.strip().upper()
 if len(s)==1 and 0x12000<=ord(s)<=0x1254f:return f'U+{ord(s):X}'
 m=re.fullmatch(r'(?:U\+|0X)?([0-9A-F]{5})',s)
 if not m:return ''
 n=int(m[1],16)
 return f'U+{n:X}' if 0x12000<=n<=0x1254f else ''
def pairs(items):
 o={}
 for k,v in items:
  if k in o:raise ValueError('Duplicate JSON key')
  o[k]=v
 return o
def stats(answer,key):
 lines=answer.get('lines',{}) if isinstance(answer,dict) else {}
 if not isinstance(lines,dict):lines={}
 correct=total=0; exact=0
 for q,t in key['lines'].items():
  a=lines.get(q)
  if isinstance(a,str):
   a=[c for c in a if not c.isspace()] if all(c.isspace() or 0x12000<=ord(c)<=0x1254f for c in a) else re.split(r'[,\s]+',a.strip())
  if not isinstance(a,list):a=[]
  got=sum(cp(a[i])==code for i,code in enumerate(t) if i<len(a))
  # Extra tokens are unmarked and do not receive credit. Score the fixed
  # numbered physical signs; a missing position receives zero.
  correct+=got; total+=len(t); exact+=int(got==len(t) and len(a)==len(t))
 pts=100*correct/total
 return dict(points=pts,task_score=pts,signs_correct=correct,sign_count=total,exact_lines=exact,line_count=len(key['lines']))
if __name__=='__main__':
 p=Path(__file__).resolve();key=json.loads((p.parents[2]/'ground_truth'/UID/'answer.json').read_text())['answer']
 if len(sys.argv)==1:
  for e in json.loads(p.with_name('examples.json').read_text()):
   r=stats(e['answer'],key);assert r['points']==e['points'] and e['id']==UID
   print(r['points'],e['why'])
 elif len(sys.argv)==2:
  ls=[l for l in Path(sys.argv[1]).read_text().splitlines() if l.strip()]
  if len(ls)!=1:raise SystemExit('One JSONL row required')
  try:e=json.loads(ls[0],object_pairs_hook=pairs)
  except (ValueError,TypeError):e={'id':UID,'status':'invalid'}
  if not isinstance(e,dict) or e.get('id')!=UID:raise SystemExit('Wrong case')
  status=e.get('status','ok')
  if status not in ('ok','timeout','abstention','empty','invalid'):raise SystemExit('Unknown status')
  print(json.dumps(dict(id=UID,**stats(e.get('answer',{}) if status=='ok' else {},key))))
 else:raise SystemExit('Usage score.py [entries.jsonl]')
