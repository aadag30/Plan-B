# What drivers said with "It worked" and "It's down". usage: python3 reports.py r.json   (r.json: the database's /r.json, saved from the cloud browser)
import sys,json,time,collections
D='/home/claude/plan-b/work/data/';now=time.time()*1000;R=json.load(open(sys.argv[1])) or {}
N={k:v['name']+', '+v['area'] for k,v in json.load(open(D+'site.json')).items()}
N.update({e['id']:e['name']+', '+e['area'] for e in json.load(open(D+'../extra.json'))})
S=collections.defaultdict(list)
for k,v in R.items():
    if isinstance(v,dict) and v.get('v') in('ok','down'):S[k.rsplit('_',1)[0]].append((v['v'],(now-v['t'])/864e5))
rows=[(sum(a=='down' and d<120 for a,d in l),sum(a=='ok' and d<120 for a,d in l),min(d for _,d in l),i) for i,l in S.items()]
print(len(R),'answers about',len(S),'chargers');print('DOWN more often than working in the last 120 days:')
for down,ok,last,i in sorted(rows,reverse=True):
    if down>ok:print(f'  {i} {N.get(i,"not on the site any more")}: {down} down, {ok} worked, the last answer {last:.0f} days ago')
