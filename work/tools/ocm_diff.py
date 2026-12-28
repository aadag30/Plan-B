# What changed on Open Charge Map since the last time. usage: python3 ocm_diff.py old_new_ocm.json (update.sh runs this)
import sys,json
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
D='/home/claude/plan-b/work/data/';A={e['id']:e for e in json.load(open(sys.argv[1]))};B={e['id']:e for e in json.load(open(D+'new_ocm.json'))};site=json.load(open(D+'site.json'))
RAW={e['id'] for e in json.load(open(D+'ocm_all.json'))};one=lambda e:f"{e['id']} {e['name']} | {e['area']} | {e['co'] or 'no company'} | {e['kw']} kW x {e['plugs']} | {e['q']} | {e['seen']}";xy=lambda e:tuple(map(float,e['q'].split(',')))
new=[B[i] for i in B if i not in A];gone=[A[i] for i in A if i not in B];moved=[(A[i],B[i]) for i in B if i in A and A[i]['q']!=B[i]['q']];power=[(A[i],B[i]) for i in B if i in A and (A[i]['kw'],A[i]['plugs'])!=(B[i]['kw'],B[i]['plugs'])]
hw=[i for i in site if i[0]=='o' and i not in RAW]
print(f'NEW {len(new)}: look at each name, company and spot');[print(' ',one(e)) for e in new]
print(f'GONE {len(gone)}: closed, private or taken off the map. They drop out by themselves');[print(' ',one(e)) for e in gone]
print(f'MOVED {len(moved)}');[print(' ',one(b),'was',a['q']) for a,b in moved]
print(f'OTHER POWER OR PLUGS {len(power)}');[print(' ',one(b),'was',a['kw'],'x',a['plugs']) for a,b in power]
print(f"ON OUR OWN HIGHWAYS (site.json, rows in base.html), but not on the map any more {len(hw)}: check them by hand",hw)
