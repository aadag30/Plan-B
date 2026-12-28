# The checked rows -> /tmp/bee/stations.json: one entry a station, with the power of one plug
import json,re,sys,collections as C
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
import names as NM
D='/home/claude/plan-b/work/data/'
V=json.load(open('/tmp/bee/vetted.json'));norm=lambda s:re.sub('[^a-z]','',s.lower())
TW=C.defaultdict(list)
for n,s,a,b,i in TOWNS: TW[norm(n),norm(s)].append((a,b))
CO={'BPCL':'BPCL','BPM':'BPCL','IOCL':'Indian Oil','Tata Power':'Tata Power','Fortum':'GLIDA','Zeon charging':'Zeon','Tesco charge zone':'ChargeZone','Bescom':'BESCOM','CORPORAT ION OF CHENNAI':'Chennai Corporation','Surat Municipal Corporatio n':'Surat Municipal Corporation','Power bank green':'Powerbank','B G Enterprises':'BG Enterprises','Nikol':'Nikol EV','Joule':'Joulepoint','UPPCL':'UPPCL'}
why=C.Counter();ok=[]
def no(k): why[k]+=1
for e in V:
    c=e['co']
    if c in('HPCL','Reliance BP'): no(f'{c}: their own newer list is on the site in full');continue
    if c in('OLA','JBM'): no(f'{c}: for its own vehicles');continue
    if not e['dok']: no('spot in another district than the address');continue
    m=re.search(r'City=([^,=]*)',e['ad']);far=None
    for t in {e['city'],m[1] if m else ''}:
        k=norm(t);q=TW.get((k,norm(e['st'])))
        if q and len(k)>4 and k!=norm(e['district']):
            d=min(km(e['p'],x) for x in q);far=d if far is None else min(far,d)
    conf=(e['pin'] is not None and e['pin']<=10) or e['cm'] is not None or e['am'] is not None
    if far is not None and far>25 and not (e['pin'] is not None and e['pin']<=10): no('more than 25 km from the town of the address');continue
    if e['pin'] is not None and e['pin']>25 and e['cm'] is None and e['am'] is None: no('far from its PIN code, and no name fits');continue
    # power: what one plug gives a car. A unit with two plugs of 60 kW or more counts as half each
    P=[float(x) for x in re.findall(r'[\d.]+',e['pk'])];n=int(e['n'] or 1);unit=float(e['ck']);combo='CHADEMO' in e['typ'].upper() or 'TYPE' in e['typ'].upper()
    k=max(P)
    if '+' in e['pk']: k=P[0];guns=sum(x==P[0] for x in P) if 'CHADEMO' not in e['typ'].upper() else 1
    elif combo: guns=1
    else: guns=n
    if k<25: no('slower than 25 kW');continue
    if guns>=2 and k>=60 and unit<=k: k=k/2
    e.update(co=CO.get(c,c),kw=round(k),unit=unit,guns=guns,conf=conf);ok.append(e)
print(len(V),'rows with a spot ->',len(ok),dict(why))
cell=lambda p:(int(p[0]*20),int(p[1]*20));g=C.defaultdict(list);S=[]
for e in sorted(ok,key=lambda e:(-e['kw'],e['row'])):
    a,b=cell(e['p']);h=[x for i in(-1,0,1) for j in(-1,0,1) for x in g[a+i,b+j] if x['co']==e['co'] and km(x['p'],e['p'])<=.15]
    if h: h[0]['rows'].append(e);continue
    x=dict(e,rows=[e]);g[a,b].append(x);S.append(x)
for x in S:
    # several rows of one gun with the same rating at one place: they may be the guns of one unit, so 60 kW counts as 30 each
    top=[r for r in x['rows'] if r['kw']==x['kw']];x['plugs']=sum(r['guns'] for r in x['rows'])
    if x['kw']>=60 and all(r['guns']==1 for r in x['rows']) and sum(r['guns'] for r in top)>=2 and x['unit']<=60: x['kw']=30
print('stations',len(S),C.Counter(x['co'] for x in S).most_common(30))
json.dump([{k:v for k,v in x.items() if k!='rows'}|{'n_rows':len(x['rows'])} for x in S],open('/tmp/bee/stations.json','w'),ensure_ascii=False)
