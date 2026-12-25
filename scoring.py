"""PoirotBench scoring of structured answers and human review fields. See tasks/ for extraction rules."""
from collections import Counter
import math
import re
import unicodedata

def require(test, message):
    if not test:
        raise ValueError(message)


def number(x):
    return type(x) in (float, int) and math.isfinite(x)


def tokenize(s):
    require(isinstance(s, str), 'moves must be a string')
    s = re.sub(r'[\s()\[\]{},，]', '', s.replace('²','2'))
    s = re.sub("[’′‘\x60]", "'", s).replace("2'", '2').replace("'2", '2')
    seq = re.findall(r"(?:[URFDLB]w|[URFDLBMESurfdlbxyzXYZ])[2']?", s)
    require(s and ''.join(seq) == s and len(seq) <= 256, 'Unrecognized moves')
    return [m[0].lower()+m[2:] if m[1:2]=='w' else m.lower() if m[0] in 'XYZ' else m for m in seq]


def inner(seq):
    lo, hi = 0, len(seq)
    while lo < hi and seq[lo][0] in 'xyz':
        lo += 1
    while hi > lo and seq[hi-1][0] in 'xyz':
        hi -= 1
    return seq[lo:hi]


def jumps(arr, mask):
    out = set()
    for i in range(1, 20):
        if all(mask[i-1:i+1]) and None not in arr[i-1:i+1]:
            delta = arr[i] - arr[i-1]
            if abs(delta) >= 3-1e-8:
                out.add((i,delta>0))
    return out


def peak_score(pred, truth, margin):
    i = j = hits = 0
    while i<len(pred) and j<len(truth):
        diff = pred[i]-truth[j]
        if abs(diff)<=margin+1e-8:
            i += 1
            j += 1
            hits += 1
        elif diff<0:
            i += 1
        else:
            j += 1
    return 2*hits/max(1,len(pred)+len(truth)), hits


def speaker(answer, ref):
    h, p, period, song = (answer[k] for k in ('hz','peaks','period','song'))
    require(isinstance(h,list) and len(h)==20 and all(x is None or number(x) and 10<=x<=55 for x in h), 'Invalid hz')
    require(period is None or number(period) and .5<=period<=4.5, 'Invalid period')
    require(song is None or isinstance(song,str), 'Invalid song')
    require(isinstance(p,list) and all(number(t) and 0<=t<=10 for t in p), 'Invalid peaks')
    bad = any(y-x<.2999999 for x,y in zip(p,p[1:]))
    if bad:
        raise ValueError('Peaks must increase by at least 0.30 s')
    err = [abs(v-t) if v is not None else math.inf for v,t,m in zip(h,ref['hz'],ref['use']) if m]
    freq = sum(1 if x<=1.0000001 else .7 if x<=2.0000001 else .3 if x<=4.0000001 else 0 for x in err)*35/len(err)
    a,b = jumps(h,ref['use']),jumps(ref['hz'],ref['use'])
    changes = 40*len(a & b)/max(1,len(a)+len(b))
    f,n = peak_score(p,ref['peaks'],.1)
    g,_ = peak_score(p,ref['peaks'],.2)
    timing = 25*(f+g)/2
    rel = min(abs(period-x)/x for x in ref['periods']) if period else math.inf
    cycle = 10 if rel<=.02000001 else 6 if rel<=.05000001 else 3 if rel<=.10000001 else 0
    def canon(t):
        return ''.join(c for c in unicodedata.normalize('NFKC', t or '').casefold() if c.isalnum())
    title = 10*int(canon(song)==canon(ref['title'].split('·')[-1]))
    return dict(points=round(freq+changes+timing+cycle+title,3), frequency=round(freq,3),
                jumps=round(changes,3), timing=round(timing,3), period=cycle, title=title,
                windows_within_2hz=sum(x<=2.0000001 for x in err), peaks_within_100ms=n,
                status='valid')


def count(x, maximum):
    require(type(x) is int and 0 <= x <= maximum, f'Expected integer from 0 to {maximum}')
    return x


def label(s):
    require(isinstance(s, str), 'Expected a single title or name')
    return ''.join(c for c in unicodedata.normalize('NFKC', s).casefold() if c.isalnum())


def points(x, **details):
    require(number(x) and -1e-7 <= x <= 100.0000001, 'Score outside [0,100]')
    return dict(points=min(100., max(0., x)), **details)


def transcript(t, a, r):
    def normalize(s):
        require(isinstance(s, str), 'Expected text')
        if t == 'lips':
            return ''.join(c for c in s if not (c.isspace() or unicodedata.category(c).startswith('P')))
        if t == 'letter':
            return s.replace('\r\n', '\n').replace('\r', '\n').strip()
        return ' '.join(unicodedata.normalize('NFKC', s).split())
    u, v = normalize(a['text']), normalize(r['text'])
    n = len(v)
    if not u or (t == 'letter' and not any(c.isalnum() for c in u)):
        return points(0, characters=n, blank=True)
    if len(u) >= 2*n:
        return points(0, characters=n, reason='length alone implies at least N edits')
    row = list(range(n+1))
    for i, ch in enumerate(u, 1):
        nxt = [i]
        for j, other in enumerate(v, 1):
            nxt.append(min(row[j]+1, nxt[-1]+1, row[j-1]+int(ch != other)))
        row = nxt
    return points(100*max(n-row[-1], 0)/n, edits=row[-1], characters=n)


def paper(a, r):
    placed = count(a['placed'], 26)
    lines = count(a['lines'], 10)
    ev = a['events']
    require(isinstance(ev, list) and len(ev) <= 25, 'At most 25 ordered event slots')
    def group(event):
        if event is None:
            return frozenset()
        require(isinstance(event,dict) and isinstance(event.get('pairs'),list), 'Expected event.pairs')
        out = set()
        for p in event['pairs']:
            require(isinstance(p,str) and re.fullmatch(r'\d{1,2}[-–↔]\d{1,2}',p), 'Use pair format 01-02')
            i, j = sorted(map(int,re.findall(r'\d+',p)))
            require(1 <= i < j <= 26, 'Invalid paper fragment pair')
            out.add(f'{i:02}-{j:02}')
        return frozenset(out.difference(r['ignore_pairs']))
    vs = ev + [None]*(25-len(ev))
    pred, key = list(map(group,vs)), list(map(group,r['events']))
    groups = sum((Counter(pred) & Counter(key)).values())
    aligned = []
    for i,(x,y) in enumerate(zip(vs,r['events'])):
        valid = pred[i] == key[i] and x is not None
        aligned.append(valid and all(number(x.get(k)) and abs(x[k]-y[k])<=.5+1e-9
                                     for k in ('start_s','end_s')) and 0<=x['start_s']<=x['end_s'])
    adjacent = sum(u and v for u,v in zip(aligned,aligned[1:]))
    total = 10*(2*placed/26+lines/10)/3 + 10*groups/25 + 80*adjacent/24
    return points(total, placed=placed, lines=lines, groups=groups, consecutive_pairs=adjacent)


def vibration(case, a, r, folder):
    if case == 'V01':
        start, end, hz = a['start_s'], a['end_s'], a['hz']
        require(all(number(x) for x in (start,end,hz)) and 0<=start<end<=5.91 and hz>0, 'Check window and frequency')
        try:
            from scipy.io.wavfile import read
            from scipy import signal
        except ImportError as exc:
            raise ValueError('V01 requires scipy. See requirements-v01.txt') from exc
        sr, x = read(folder / 'wheel.wav')
        fs = sr//12
        y = signal.resample_poly(x.T.astype(float),1,12,axis=1)
        segment = y[:,int(start*fs):int(end*fs)]
        require(segment.shape[-1]>=2, 'No usable samples in this window')
        f,p = signal.periodogram(segment,fs=fs,window='hann',nfft=2**19,axis=-1)
        mask = (f>=20) & (f<=120)
        target = float(f[mask][p.mean(axis=0)[mask].argmax()])
        return points(100*int(abs(hz-target) <= r['tolerance']*target + 1e-10), target_hz=target)
    if case == 'V02':
        require(isinstance(a['events'],list) and len(a['events'])<=500, 'Expected at most 500 [onset_s, Hz] pairs')
        pool = []
        for y in a['events']:
            require(isinstance(y,list) and len(y)==2 and all(map(number,y)) and y[0]>=0 and y[1]>0, 'Invalid onset/Hz pair')
            pool.append(tuple(y))
        hits = []
        for t,f in r['events']:
            if not pool:
                hits.append(False)
                continue
            nearest = min(pool,key=lambda y:abs(t-y[0]))
            if abs(t-nearest[0])>.30000001:
                hits.append(False)
                continue
            pool.remove(nearest)
            hits.append(abs(1200*(math.log2(nearest[1])-math.log2(f)))<=50.0000001)
        n = r['primary_count']
        return points(100*int(all(hits[:n])), primary_hits=sum(hits[:n]), extra_hits=sum(hits[n:]))
    return speaker(a,r)


def evaluate(row, a, r, folder):
    """Compute one case. a is a structured prediction or the fields entered by a reviewer."""
    t = row['task']
    require(isinstance(a,dict) and a, 'Expected an answer object')
    if t == 'traffic':
        return points(100*count(a['matched'],r['observed'])/r['observed'])
    if t == 'cards':
        seen = set()
        hits = 0
        for hand in ('hand_2','hand_3'):
            x = a[hand]
            require(isinstance(x,list) and len(x)<=18 and all(isinstance(c,str) for c in x), 'Max 18 card codes per hand')
            cards = [c.strip().upper() for c in x]
            require(all(re.fullmatch(r'(?:(?:[2-9AJQK]|10)[SHCD]|JOKER)',c) for c in cards), 'Invalid card code')
            require(len(cards)==len(set(cards)) and seen.isdisjoint(cards), 'A card can only be assigned once')
            seen.update(cards)
            hits += len(set(cards).intersection(r[hand]))
        return points(100*hits/36, assigned_correctly=hits)
    if t == 'cube':
        return points(100*int(inner(tokenize(a['moves'])) == inner(tokenize(r['moves']))))
    if t == 'paper':
        return paper(a,r)
    if t == 'reflection':
        passed = a['passed']
        require(isinstance(passed,list) and all(k in r['checklist'] for k in passed)
                and len(set(passed))==len(passed), 'Expected unique checklist IDs')
        return points(len(passed)*r['points_each'])
    if t in ('lips','side','bare','letter'):
        return transcript(t,a,r)
    if t == 'phone':
        require(isinstance(a['digits'],str) and re.fullmatch('[0-9?]{11}',a['digits']),'Use 11 digits with ? for unknowns')
        return points(100*sum(u==v for u,v in zip(a['digits'],r['digits']))/11)
    if t == 'wheel':
        require(isinstance(a['roads'],list) and len(a['roads'])<=2,'Use up to two verified road labels')
        return points(50*len(set(map(label,a['roads'])).intersection(map(label,r['roads']))))
    if t == 'eggs':
        require(count(a['id'],30)>=1, 'Use egg ID 1 through 30')
        return points(100*int(a['id']==r['id']))
    if t == 'person':
        n,hit = a['candidates'],a['hit']
        require(type(n) is int and n>=0 and type(hit) is bool and (n or not hit), 'Invalid candidate review')
        return points(100/n if hit else 0)
    if t in ('poem','shadow','piano','yangqin'):
        allowed = set(map(label,r.get('accepted',[r['title']])))
        if label(a['title']) in allowed:
            return points(100)
        if t=='piano' and label(a.get('after_hint','')) in allowed:
            return points(50)
        return points(0)
    if t == 'vibration':
        return vibration(row['case'],a,r,folder)
    if t == 'wind':
        return points(100*int(count(a['grade'],17)==r['grade']))
    if t == 'pour':
        l,h = a['low_ml'],a['high_ml']
        require(number(l) and number(h) and 0<=l<=h, 'Check volume bounds')
        v = r['volume_ml']
        error = math.hypot((l+h)/2-v,(h-l)/math.sqrt(12))
        return points(100*math.exp(-error/(.2*v)))
    if t == 'location':
        lo,la = a['lon'],a['lat']
        require(number(lo) and number(la) and abs(lo)<=180 and abs(la)<=90,'WGS-84 lon and lat in degrees required')
        hav = math.sin(math.radians(la-r['lat'])/2)**2 + math.cos(math.radians(la))*math.cos(math.radians(r['lat']))*math.sin(math.radians(lo-r['lon'])/2)**2
        d = 2*6371000*math.asin(math.sqrt(min(1,hav)))
        return points(100*math.exp(-d/200), distance_m=round(d,2))
    if t == 'time':
        def minutes(s):
            require(isinstance(s,str) and re.fullmatch(r'(?:[01]\d|2[0-3]):[0-5]\d',s), 'Use 24-hour HH:MM')
            return int(s[:2])*60+int(s[3:])
        delta = abs(minutes(a['local_time']) - minutes(r['local_time']))
        d = min(delta,1440-delta)
        return points(100*max(0,120-d)/120, error_minutes=d)
    raise ValueError(f'Unknown task {t}')

