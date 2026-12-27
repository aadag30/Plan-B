# The chargers we already have closest to a spot, to see if a new one is a double. usage: python3 tools/near.py 27.3052,88.5767 [more spots]
import json,math,sys
D='/home/claude/plan-b/work/data/';m=json.load(open(D+'merged.json'));s=json.load(open(D+'site.json'))
A=[(e['id'],e['name'],e['area'],e['co'],e['kw'],e['p'],e['src']) for e in m]+[(i,v['name'],v.get('area',''),v['co'],v.get('kw'),v['p'],v['src']) for i,v in s.items() if v['p']]
km=lambda a,b:math.hypot((b[1]-a[1])*math.cos(math.radians((a[0]+b[0])/2)),b[0]-a[0])*111.19
for t in sys.argv[1:]:
    p=tuple(map(float,t.split(',')));print(t)
    for d,a in sorted((round(km(p,a[5]),2),a) for a in A)[:5]: print('   ',d,'km',*a)
