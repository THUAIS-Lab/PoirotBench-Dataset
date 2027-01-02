"""MIT; normalized word error rate."""
import sys,json,unicodedata
from pathlib import Path
UID='estrangelo_line_restoration/A01'
def words(s):
 if not isinstance(s,str):return []
 s=unicodedata.normalize('NFC',s)
 if any(c.isalpha() and not '\u0710'<=c<='\u072f' for c in s):return []
 s=''.join(c if '\u0710'<=c<='\u072f' else (' ' if c.isspace() or unicodedata.category(c).startswith('P') or '\u0700'<=c<='\u070d' else '') for c in s)
 return s.split()
def edit(a,b):
 row=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  new=[i]
  for j,y in enumerate(b,1):new.append(min(row[j]+1,new[-1]+1,row[j-1]+(x!=y)))
  row=new
 return row[-1]
def pairs(items):
 d={}
 for k,v in items:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d
def stats(answer,key):
 raw=answer.get('lines',{}) if isinstance(answer,dict) else {}
 if not isinstance(raw,dict):raw={}
 e=n=exact=0
 for q,t in key['lines'].items():
  a=words(t); b=words(raw.get(q,''))
  n+=len(a); e+=edit(a,b);exact+=int(a==b)
 pts=100*max(0,n-e)/n
 return dict(points=pts,task_score=pts,word_errors=e,reference_words=n,exact_lines=exact,line_count=len(key['lines']))
if __name__=='__main__':
 p=Path(__file__).resolve();key=json.loads((p.parents[2]/'ground_truth'/UID/'answer.json').read_text())['answer']
 if len(sys.argv)==1:
  for ex in json.loads(p.with_name('examples.json').read_text()):
   r=stats(ex['answer'],key);assert r['points']==ex['points'] and ex['id']==UID
   print(r['points'],ex['why'])
 elif len(sys.argv)==2:
  ln=[l for l in Path(sys.argv[1]).read_text().splitlines() if l.strip()]
  if len(ln)!=1:raise SystemExit('One JSONL entry expected')
  try:e=json.loads(ln[0],object_pairs_hook=pairs)
  except (TypeError,ValueError):e={'id':UID,'status':'invalid'}
  if not isinstance(e,dict) or e.get('id')!=UID:raise SystemExit('Invalid case id')
  status=e.get('status','ok')
  if status not in ('ok','timeout','abstention','empty','invalid'):raise SystemExit('Invalid status')
  print(json.dumps(dict(id=UID,**stats(e.get('answer',{}) if status=='ok' else {},key))))
 else:raise SystemExit('Usage score.py [entries.jsonl]')
