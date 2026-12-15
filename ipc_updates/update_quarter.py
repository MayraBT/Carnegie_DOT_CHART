"""Replace one quarter of a course's pacing (COURSES.<key> pace + cal) with weeks from a JSON file.
usage: python3 ipc_updates/update_quarter.py index.html <course key> <quarter> <weeks.json>
weeks.json: [{"q":4,"wk":1,"start":"YYYY-MM-DD","days":[{"date","dow","lid","act","text","kind"}, ...]}, ...]"""
import json, sys
f, key, Q, wf = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
s = open(f).read(); weeks = json.load(open(wf))
a = s.index(f"\n  {key}:{{key:'{key}'")
dec = json.JSONDecoder()
def blob(k, frm):
    i = s.index(k, frm) + len(k); o, e = dec.raw_decode(s[i:]); return i, i + e, o
dk, de, data = blob('data:', a); pk, pe, pace = blob('pace:', de); ck, ce, cal = blob('cal:', pe)
idx = [i for i, w in enumerate(cal) if w['q'] == Q]
assert idx == list(range(idx[0], idx[0] + len(idx))), 'quarter weeks not contiguous'
cal[idx[0]:idx[0] + len(idx)] = weeks
P = pace['lessons']
for v in P.values(): v['days'] = [d for d in v['days'] if d['q'] != Q]
for w in weeks:
    for d in w['days']:
        if d['kind'] != 'lesson': continue
        P.setdefault(d['lid'], {"q": [], "first": None, "last": None, "days": []})['days'].append(
            {"q": Q, "wk": w['wk'], "day": d['dow'], "date": d['date'], "act": d['act']})
for lid in list(P):
    v = P[lid]; v['days'].sort(key=lambda d: d['date'])
    if not v['days']: del P[lid]; print('unpaced now:', lid); continue
    v['q'] = sorted({d['q'] for d in v['days']}); v['first'] = v['days'][0]['date']; v['last'] = v['days'][-1]['date']
order = [l['id'] for l in data['lessons']]
pace['lessons'] = {k: P[k] for k in sorted(P, key=lambda k: order.index(k) if k in order else 999)}
s = s[:pk] + json.dumps(pace, ensure_ascii=False) + s[pe:ck] + json.dumps(cal, ensure_ascii=False) + s[ce:]
open(f, 'w').write(s); print(key, 'Q%d updated:' % Q, len(weeks), 'weeks')
