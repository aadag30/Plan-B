import sys,json,collections,difflib
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
D='/home/claude/plan-b/work/data/'
R={int(k):v for k,v in json.load(open(D+'hp_all.json')).items()}
norm=lambda s:re.sub(r'[^a-z]','',re.sub(r'\(.*?\)|district|rural|urban|north|south|east|west|paschim|purba|central|new','',s.lower())) or re.sub('[^a-z]','',s.lower())
def alike(a,b):
    a,b=norm(a),norm(b);return a==b or a in b or b in a or difflib.SequenceMatcher(None,a,b).ratio()>.72
miss=collections.defaultdict(list)
for n,r in sorted(R.items()):
    ds=[x['DISTRICT'] for x in district(r['lat'],r['lon'],6)];r['sd']=ds
    r['dok']=bool(r['pd']) and any(alike(r['pd'],d) for d in ds)
    if not r['dok'] and not (r['pk'] is not None and r['pk']<=8): miss[(r['pd'],ds[0] if ds else '')].append(n)
print(sum(len(v) for v in miss.values()),'rows,',len(miss),'pairs')
for k,v in sorted(miss.items(),key=lambda x:-len(x[1])): print(k[0],'->',k[1],':',' '.join(f"{n}({'' if R[n]['pk'] is None else round(R[n]['pk'])})" for n in v))
json.dump(R,open(D+'hp_all.json','w'))
