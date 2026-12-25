#!/usr/bin/env python3
"""Local tools for the first PoirotBench release. They make no network requests."""
import argparse
import csv
import hashlib
import json
import shutil
import sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path
from statistics import mean

sys.dont_write_bytecode = True
from scoring import evaluate, require

ROOT = Path(__file__).resolve().parent


def file(name):
    p = (ROOT / name).resolve()
    require(ROOT in p.parents and p.is_file(), f'Missing or unsafe path {name}')
    return p


def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(2**20), b''):
            h.update(chunk)
    return h.hexdigest()


def unique(d):
    out = {}
    for k,v in d:
        require(k not in out, f'Duplicate JSON key {k}')
        out[k] = v
    return out


def jsonl(p):
    with p.open(encoding='utf-8-sig') as f:
        for i,line in enumerate(f,1):
            if line.strip():
                try:
                    obj = json.loads(line,object_pairs_hook=unique)
                    require(isinstance(obj,dict), 'Expected an object')
                    yield obj
                except ValueError as exc:
                    raise ValueError(f'{p.name} line {i} — {exc}') from exc


def manifest():
    rows = {}
    for row in jsonl(file('manifest.jsonl')):
        uid = row['id']
        require(uid not in rows and uid==row['task']+'/'+row['case'], f'Invalid ID {uid}')
        rows[uid] = row
    return rows


def records(name):
    with file('results/'+name+'.csv').open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def fmt(value):
    x = Fraction(value) if not isinstance(value,float) else Fraction(str(value))
    return format((Decimal(x.numerator)/x.denominator).quantize(Decimal('.01'),rounding=ROUND_HALF_UP),'f')


def baselines(rows):
    ratios = records('ratios')
    ids = list(dict.fromkeys(x['task'] for x in rows.values()))
    models = list(ratios[0])[4:]
    groups = {x['task']:x['category'] for x in rows.values()}
    require(len(ids)==22 and len(models)==4 and [r['id'] for r in ratios]==ids,'Invalid baseline dimensions')
    all_scores = {}
    for r in ratios:
        key = r['id']
        require(r['in_mean']=='1' and r['category']==groups[key],'Invalid inclusion or category')
        v = [Fraction(r[m])*int(r['multiplier']) for m in models]
        require(all(0<=x<=100 for x in v),f'Score out of range for {key}')
        all_scores[key] = v
    def average(keys):
        return [mean(column) for column in zip(*(all_scores[k] for k in keys))]
    def compare(row, values):
        require([row[m] for m in models]==[fmt(v) for v in values],f'Baseline mismatch for {row.get("id",row.get("group"))}')
    table = records('scores')
    require([r['id'] for r in table]==ids+['MEAN'],'Wrong task order')
    for r in table:
        compare(r,average(ids) if r['id']=='MEAN' else all_scores[r['id']])
    totals = records('means')
    require([r['group'].lower() for r in totals]==['overall','reconstruct','identify','estimate'],'Invalid summary')
    for r in totals:
        subset = [i for i in ids if r['group']=='Overall' or groups[i]==r['group'].lower()]
        require(len(subset)==int(r['tasks']), 'Group size differs')
        compare(r,average(subset))
    print('Verified 88 task scores and all category and overall means.')
    for m,val in zip(models,average(ids)):
        print(f'{m:<16} {fmt(val):>7}')


def verify(rows, text_only=False):
    require(len(rows)==87,'Expected 87 cases')
    index = {}
    for line in file('SHA256SUMS').read_text(encoding='utf-8').splitlines():
        hashval,name = line.split('  ',1)
        require(name not in index and name!='SHA256SUMS','Duplicate checksum')
        index[name] = hashval
    archives = json.loads(file('assets.json').read_text(encoding='utf-8'))['archives']
    media = {k:h for a in archives.values() for k,h in a['files'].items()}
    require(len(media)==149 and all(index.get(k)==h for k,h in media.items()), 'Invalid media index')
    require({r['id'] for r in rows.values() if r['availability']=='withheld'} ==
            {'person/P01','person/P02','person/P03'}, 'Invalid withheld set')
    for uid,r in rows.items():
        available = r['availability']=='available'
        require(available == bool(r['inputs']), f'Invalid input status for {uid}')
        if available:
            archive = archives[r['archive']]
            require(r['task'] in archive['tasks'] and set(r['inputs']) <= set(archive['files']),uid)
            require(all(f not in media or f in archive['files'] for f in r['reference_files']),uid)
        require(r['weight']>0 and r['rubric'] in index, f'Invalid case {uid}')
        require(r['prompt']==f'inputs/{uid}/prompt.txt',uid)
        require(all(Path(f).parent.as_posix()==f'inputs/{uid}' for f in r['inputs']),uid)
        require(r['ground_truth']==f'ground_truth/{uid}/answer.json' and r['answer_text']==f'ground_truth/{uid}/answer.txt',uid)
        key = json.loads(file(r['ground_truth']).read_text(encoding='utf-8'))
        require(key['id']==uid and key['answer'], f'Invalid reference {uid}')
        targets = {r['prompt'],r['prompt_en'],r['ground_truth'],r['answer_text'],*r['inputs'],*r['reference_files']}
        require(set(r['sha256'])==targets and all(index.get(k)==v for k,v in r['sha256'].items()),f'Manifest mismatch {uid}')
        for name in key.get('evidence',[]):
            require('ground_truth/'+uid+'/'+name in r['reference_files'],f'Missing evidence for {uid}')
    count = 0
    for name,h in index.items():
        if name in media:
            if text_only:
                continue
            require((ROOT/name).is_file(), 'Media missing. Run python3 download.py or verify --text-only.')
        require(digest(file(name))==h,f'Checksum mismatch for {name}')
        count += 1
    print(f'Checked {count} files for {len(rows)} case records (84 with public inputs).')
    baselines(rows)


def prepare(rows,uid,dest,lang):
    require(uid in rows, 'Unknown case ID. See cases.csv')
    r = rows[uid]
    require(r['availability']=='available', f'{uid} — input video withheld for privacy.')
    require(all((ROOT/x).is_file() for x in r['inputs']), f"Run python3 download.py --pack {r['archive']} first.")
    dest = dest.expanduser().resolve()
    require(ROOT!=dest and ROOT not in dest.parents, 'Choose an empty folder outside this dataset')
    dest.mkdir(exist_ok=True,parents=True)
    require(not any(dest.iterdir()),'Destination must be empty')
    sources = [(r['prompt_en' if lang=='en' else 'prompt'],'prompt.txt')]
    sources += [(x,Path(x).name) for x in r['inputs']]
    for name,target in sources:
        require(digest(file(name))==r['sha256'][name], f'Input integrity failure for {uid}')
        with file(name).open('rb') as src, (dest/target).open('xb') as dst:
            shutil.copyfileobj(src,dst)
    print(f'Prepared {len(sources)} files in {dest}. Give the solver access only to this folder.')


def score(rows,path):
    results = {}
    by_task = defaultdict(list)
    for r in rows.values():
        by_task[r['task']].append(r)
    for q in jsonl(path):
        uid = q.get('id')
        require(uid in rows and uid not in results, f'Unknown or repeated ID {uid}')
        row = rows[uid]
        status = q.get('status','ok')
        if status in ('timeout','abstention','empty','invalid'):
            require(not q.get('answer'),f'{uid} — omit answer for an explicit zero')
            results[uid] = dict(points=0,status=status)
        else:
            require(status=='ok',f'{uid} — invalid status')
            p = file(row['ground_truth'])
            answer = json.loads(p.read_text(encoding='utf-8'))['answer']
            try:
                results[uid] = evaluate(row,q['answer'],answer,p.parent)
            except (KeyError,ValueError,TypeError,OverflowError) as exc:
                raise ValueError(f'{uid} — invalid or missing field {exc}') from exc
    require(results, 'Empty prediction file')
    totals = {}
    for task,group in by_task.items():
        if all(x['id'] in results for x in group):
            totals[task] = sum(Fraction(str(results[x['id']]['points']))*x['weight'] for x in group)/sum(x['weight'] for x in group)
    all_done = len(totals)==len(by_task)
    return dict(cases_scored=len(results), cases_expected=len(rows),
                overall=fmt(mean(totals.values())) if all_done else None,
                complete_tasks={k:fmt(v) for k,v in totals.items()},
                incomplete_tasks={k:[x['id'] for x in g if x['id'] not in results] for k,g in by_task.items()
                                  if k not in totals and any(x['id'] in results for x in g)},
                cases=results)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest='action', required=True)
    v = sub.add_parser('verify',help='Verify file integrity and frozen results')
    v.add_argument('--text-only',action='store_true',help='Skip media distributed via release archives')
    sub.add_parser('baselines',help='Recompute the published scores from archived aggregates')
    p = sub.add_parser('prepare',help='Export one blind input folder without ground truth')
    p.add_argument('case_id')
    p.add_argument('destination',type=Path)
    p.add_argument('--lang',choices=['en','original'],default='en')
    s = sub.add_parser('score',help='Score one set of structured predictions')
    s.add_argument('predictions',type=Path)
    args = cli.parse_args()
    rows = manifest()
    if args.action=='verify':
        verify(rows, args.text_only)
    elif args.action=='baselines':
        baselines(rows)
    elif args.action=='prepare':
        prepare(rows,args.case_id,args.destination,args.lang)
    else:
        print(json.dumps(score(rows,args.predictions),ensure_ascii=False,indent=2,allow_nan=False))


if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError,KeyError,TypeError,ArithmeticError) as exc:
        sys.exit(f'Error — {exc}')

