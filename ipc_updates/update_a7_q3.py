"""Replace 7th Advanced Q3 pacing (COURSES.a7 pace + cal) with the 26-27 Q3 7th Adv Math IPC as revised by Jackie (Dec 3, 2026)."""
import json, sys, re
f=sys.argv[1]; s=open(f).read()
a=s.index("\n  a7:{key:'a7'")
dec=json.JSONDecoder()
def blob(key,frm):
    k=s.index(key,frm)+len(key); o,e=dec.raw_decode(s[k:]); return k,k+e,o
dk,de,data=blob('data:',a); pk,pe,pace=blob('pace:',de); ck,ce,cal=blob('cal:',pe)
assert ce<s.index('\n  ',ce)+5
L=lambda lid,act:('lesson',lid,act,'')
OFF=lambda t:('off',None,'',t); AS=lambda t:('assess',None,'',t)
WEEKS=[('2027-01-04',[OFF('Student Staff Holiday'),OFF('Professional Development'),L('M3.T3.L1','GS, A1'),L('M3.T3.L1','A2, A3 or CB25, TT'),L('M3.T3.L2','GS, A1, A2')]),
 ('2027-01-11',[L('M3.T3.L2','A3, TT'),L('M4.T1.L1','A2, TT'),L('M4.T1.L2','A1, A2'),L('M4.T1.L2','A3, CB26'),L('M4.T1.L3','A1, A2')]),
 ('2027-01-18',[OFF('Dr. M. L. King Day'),L('M4.T1.L3','TT, CB27'),L('M4.T1.L4','A1, A2'),L('M4.T1.L4','A3, CB28'),AS('M3 T3 & M4 T1 Learning Check (LC5) Blueprint')]),
 ('2027-01-25',[L('M4.T2.L1','CB29, A1'),L('M4.T2.L1','A2, A3'),L('M4.T2.L1','A4, MW18'),L('M4.T2.L2','A1'),L('M4.T2.L2','A3')]),
 ('2027-02-01',[L('M4.T2.L3','CB31, GS'),L('M4.T2.L3','A1'),L('M4.T2.L3','A2, TT'),L('M4.T2.L4','A1'),L('M4.T2.L4','A2, TT')]),
 ('2027-02-08',[L('M4.T3.L1','GS, A1'),L('M4.T3.L1','A2, A3, TT'),L('M4.T3.L2','A1, A2'),L('M4.T3.L2','A3, TT'),AS('M4 T2–T3 Learning Check (LC6) Blueprint')]),
 ('2027-02-15',[OFF('Presidents Day'),L('M4.T4.L1','GS'),L('M4.T4.L1','A1'),L('M4.T4.L1','A2'),L('M4.T4.L1','A4')]),
 ('2027-02-22',[L('M4.T4.L2','GS, A2'),AS('SMC 3 (RLA)'),L('M4.T4.L2','A3'),L('M4.T4.L3','GS'),L('M4.T4.L3','A2, MW21')]),
 ('2027-03-01',[AS('SMC 3 (Math)'),AS('SMC 3 (Science)'),L('M4.T4.L4','GS'),L('M4.T4.L4','A1'),L('M4.T4.L4','A3')])]
import datetime as dt
DOW=['Mon','Tue','Wed','Thu','Fri']
newq3=[]
for wi,(st,days) in enumerate(WEEKS,1):
    d0=dt.date.fromisoformat(st); ds=[]
    for j,(kind,lid,act,text) in enumerate(days):
        ds.append({"date":(d0+dt.timedelta(j)).isoformat(),"dow":DOW[j],"lid":lid,"act":act,"text":text,"kind":kind})
    newq3.append({"q":3,"wk":wi,"start":st,"days":ds})
# cal: replace Q3 weeks in place
i0=next(i for i,w in enumerate(cal) if w['q']==3); n=sum(1 for w in cal if w['q']==3)
assert n==9
cal[i0:i0+n]=newq3
# pace: drop all Q3 days, add new ones
P=pace['lessons']
for lid,v in P.items(): v['days']=[d for d in v['days'] if d['q']!=3]
for w in newq3:
    for d in w['days']:
        if d['kind']!='lesson': continue
        P.setdefault(d['lid'],{"q":[],"first":None,"last":None,"days":[]})['days'].append({"q":3,"wk":w['wk'],"day":d['dow'],"date":d['date'],"act":d['act']})
for lid in list(P):
    v=P[lid]; v['days'].sort(key=lambda d:d['date'])
    if not v['days']: del P[lid]; print('unpaced now:',lid); continue
    v['q']=sorted({d['q'] for d in v['days']}); v['first']=v['days'][0]['date']; v['last']=v['days'][-1]['date']
# keep lesson order as in data
order=[l['id'] for l in data['lessons']]
pace['lessons']={k:P[k] for k in sorted(P,key=lambda k:order.index(k) if k in order else 999)}
out=s[:pk]+json.dumps(pace,ensure_ascii=False)+s[pe:ck]+json.dumps(cal,ensure_ascii=False)+s[ce:]
open(f,'w').write(out); print('a7 Q3 updated')
