"""Score a single frozen ground-truth / prediction pair, in Python 3.10+."""
import json,math,sys
from pathlib import Path
def unique(items):
    d=dict(items)
    if len(d)!=len(items):raise ValueError('duplicate key')
    return d
def load(path):
    return json.loads(Path(path).read_text(encoding='utf8'),object_pairs_hook=unique)
def pairs(obj,n):
    if type(obj)!=dict or set(obj)!={'uv'} or type(obj['uv'])!=list or len(obj['uv'])!=n:raise ValueError('rows')
    for p in obj['uv']:
        if type(p)!=list or len(p)!=2 or not all(type(x) in (float,int) and math.isfinite(x) for x in p):raise ValueError('pair')
    return obj['uv']
def score(ref,pred):
    n=len(ref['uv'])
    actual=pairs(ref,n)
    proposed=pairs(pred,n)
    e=[math.dist(i,j) for i,j in zip(actual,proposed)]
    v=[math.hypot(*i) for i in actual]
    total=math.fsum(e)
    if not math.isfinite(total):raise ValueError('overflow')
    return dict(score=100*max(0,1-total/math.fsum(v)),rows=n,mean_vector_error_mps=total/n,mean_observed_speed_mps=math.fsum(v)/n)

def compute(case,answer):
    gold=load(ROOT/'ground_truth'/TASK/case/'answer.json')['answer']
    return score(gold,answer)

# Public entry point. The key and the candidate are data, never executable.
import argparse, json, math, sys
from pathlib import Path
DIR=Path(__file__).resolve().parent
ROOT=DIR.parents[1]
TASK=DIR.name
META=json.loads((ROOT/'task.json').read_text(encoding='utf-8'))
CASES={c['case']:c['weight']for c in META['cases']}
VALID_STATUSES=('empty','timeout','abstention','invalid')

def different(pairs):
    seen={}
    for k,v in pairs:
        if k in seen:raise ValueError('duplicate key')
        seen[k]=v
    return seen

def finite_literal(x):raise ValueError('non-finite literal')

def strict(raw):
    return json.loads(raw,object_pairs_hook=different,parse_constant=finite_literal)

def evaluate(case,answer):
    if case not in CASES:raise ValueError('unknown case')
    try:
        if type(answer)!=dict:raise ValueError('expected a JSON object')
        result=compute(case,answer)
        points=result.get('score',result.get('points'))
        if not math.isfinite(points) or points<0. or points>100.0000001:raise ValueError('invalid score')
        result['score']=min(100.,float(points))
        return result
    except (TypeError,ValueError,ArithmeticError,RecursionError):
        return {'score':0.,'status':'invalid'}

def check_examples():
    report=[]
    for ex in strict((DIR/'examples.json').read_text(encoding='utf8')):
        case=ex['id'].split('/')[1]
        result=evaluate(case,ex['answer'])
        if abs(result['score']-ex['points'])>1.e-6:
            raise AssertionError((case,ex['points'],result['score']))
        report.append({'id':ex['id'],'points':result['score']})
    return {'validated':len(report),'examples':report}

def collect(rows):
    seen={}
    for row in rows:
        if not row.strip():continue
        record=strict(row)
        if type(record)!=dict or type(record.get('id'))!=str or record['id']not in [TASK+'/'+k for k in CASES]:
            raise ValueError('unknown or missing id')
        case=record['id'].split('/')[1]
        if case in seen:raise ValueError('duplicate case')
        if set(record)=={'id','answer'}:
            seen[case]=evaluate(case,record['answer'])
        elif set(record)=={'id','status'}and record['status']in VALID_STATUSES:
            seen[case]=dict(score=0.,status=record['status'])
        else:raise ValueError('invalid envelope')
    missing=[c for c in CASES if c not in seen]
    total=None if missing else math.fsum(CASES[c]*seen[c]['score']for c in CASES)/sum(CASES.values())
    return {'task':TASK,'score':total,'missing':missing,'cases':seen}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--case',choices=CASES)
    p.add_argument('--examples',action='store_true')
    p.add_argument('submission',nargs='?',type=Path)
    args=p.parse_args()
    if args.submission is None:
        if args.case:p.error('missing response file for --case')
        ans=check_examples()
    elif args.examples:p.error('--examples does not accept a file')
    elif args.case:
        try:ans=evaluate(args.case,strict(args.submission.read_text(encoding='utf8')))
        except (ValueError,ArithmeticError,RecursionError,OSError):ans=dict(score=0.,status='invalid')
    else:
        try:ans=collect(args.submission.read_text(encoding='utf8').splitlines())
        except (TypeError,ValueError,ArithmeticError,RecursionError,OSError):p.error('invalid task JSONL')
    print(json.dumps(ans,indent=2,allow_nan=False))

if __name__=='__main__':main()
