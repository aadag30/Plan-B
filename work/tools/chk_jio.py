# Does the address of each Jio-bp or ChargeZone station name a place near its spot?
import sys,json,re,difflib,glob
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
PL=[]
for pin,e in PIN.items():
    for la,lo,n,d,s in e: PL.append((la,lo,n,d))
import collections
G=collections.defaultdict(list)
for x in PL: G[(int(x[0]*4),int(x[1]*4))].append(x)
stop=set('road highway near hotel mall station sector phase plot survey khasra village main east west north south new old bypass city park centre center estate industrial area building tower block office shop floor nagar colony india delhi jio charging bus toll plaza state national expressway restaurant petroleum resort square street marg chowk cross gate complex district railway airport market'.split())
nn=lambda s:re.sub('[^a-z]','',s.lower())
bad=[]
for f in sorted(glob.glob('/home/claude/plan-b/work/data/'+(sys.argv[1] if len(sys.argv)>1 else 'jio_*.txt'))):
    for l in open(f,encoding='utf8'):
        m=re.match(r'(\S+) ([\d.]+),([\d.]+) ([A-Z]{2}) (.+)$',l.strip())
        if not m: continue
        i,la,lo,st,t=m.groups();la,lo=float(la),float(lo)
        w=[x for x in re.split(r'[^A-Za-z]+',t) if len(x)>3 and x.lower() not in stop]
        near=[n for a in range(int(la*4)-1,int(la*4)+2) for b in range(int(lo*4)-1,int(lo*4)+2) for (x,y,n,d) in G[(a,b)] if km((la,lo),(x,y))<16]
        near+=[n for _,n,_,_ in towns(la,lo,16)]+[x['DISTRICT'] for x in district(la,lo,4)]
        N={nn(z) for n in near for z in re.split(r'[^A-Za-z]+',n) if len(z)>3}|{nn(n) for n in near}
        ok=any(nn(x) in N or difflib.get_close_matches(nn(x),N,1,.82) for x in w)
        if not ok: T=towns(la,lo,40);bad.append((i,la,lo,st,t[:70],'| near',[(round(d),n) for d,n,_,_ in T[:2]]))
print(len(bad));
for b in bad: print(*b)
