import json,os,statistics as st
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
D=json.load(open('data/data.json'))
EVs=open('src/events.js').read()
import re
evs=[(m.group(1),m.group(2)) for m in re.finditer(r"m:'(\d{4}-\d\d)'.*?p:\[([^\]]*)\]",EVs)]
cpi=D['cpi']
def ann(s,y):
    v=[x for x in s[(y-2000)*12:(y-1999)*12] if x is not None]; return st.mean(v) if v else None
ca={y:ann(cpi,y) for y in range(2000,2027)}
for p in D['products']:
    rows=[]
    for y in range(2001,2027):
        a,b=ann(p['s'],y-1),ann(p['s'],y)
        if a is None or b is None: continue
        c=b/a-1; cc=ca[y]/ca[y-1]-1; ex=c-cc
        if abs(c)>=0.08 or abs(ex)>=0.07:
            cov=[e for e,(m,pl) in zip(range(99),evs) if p['id'] in pl and int(m[:4]) in (y-1,y)]
            rows.append(f"{y}:{c*100:+.0f}%(cpi{cc*100:+.1f}){'*' if cov else ''}")
    print(f"{p['id']:10s}", ' '.join(rows))
