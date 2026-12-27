import sys,json,collections
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
D='/home/claude/plan-b/work/data/'
R={int(k):v for k,v in json.load(open(D+'hp_all.json')).items()}
# grid of post offices
G=collections.defaultdict(list)
for p,l in PIN.items():
    for la,lo,nm,di,stt in l: G[int(la*5),int(lo*5)].append((la,lo,p,di,stt,nm))
def around(lat,lon,n=25):
    o=[]
    for r in (1,2,4,8):
        o=[(km((lat,lon),x),x) for i in range(int(lat*5)-r,int(lat*5)+r+1) for j in range(int(lon*5)-r,int(lon*5)+r+1) for x in G.get((i,j),[])]
        if len(o)>=n: break
    return sorted(o)[:n]
norm=lambda s:re.sub(r'[^a-z]','',s.lower())
c=collections.Counter();sus=[]
for n,r in sorted(R.items()):
    A=around(r['lat'],r['lon']);ds=collections.Counter(norm(x[3]) for d,x in A);r['ndist']=collections.Counter(x[3] for d,x in A).most_common(3)
    # median position of the closest pin codes with the same first three digits
    pd=pindist(r['pin']);same3=sum(x[2][:3]==r['pin'][:3] for d,x in A);same2=sum(x[2][:2]==r['pin'][:2] for d,x in A)
    r['pd']=pd;r['same3']=same3
    good=(r['pk'] is not None and r['pk']<=12) or norm(pd) in ds or same3>=5
    c['ok' if good else 'sus']+=1
    if not good: sus.append(n)
print(c)
for n in sus:
    r=R[n];print(n,round(r['lat'],3),round(r['lon'],3),r['state'][:8],r['name'][:28],r['pin'],r['pd'],None if r['pk'] is None else round(r['pk']),'| spot:',', '.join(k for k,_ in r['ndist'][:2]))
json.dump(R,open(D+'hp_all.json','w'))
