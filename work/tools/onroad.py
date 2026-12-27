# Where a place lies on a saved road: km from the start, how far off it is, and the point on the road. usage as a module: road('Rishikesh>Joshimath',0) -> points, at(points,lat,lon), point(points,km)
import json,math
def line(t):
    o=[];i=0;la=lo=0
    while i<len(t):
        for k in (0,1):
            sh=v=0
            while True:
                b=ord(t[i])-63;i+=1;v|=(b&31)<<sh;sh+=5
                if b<32:break
            v=~(v>>1) if v&1 else v>>1
            if k:lo+=v
            else:la+=v
        o.append((la/1e5,lo/1e5))
    return o
def km(a,b):return math.hypot((b[1]-a[1])*math.cos(math.radians((a[0]+b[0])/2)),b[0]-a[0])*111.19
def road(key,n=0,f='/home/claude/plan-b/work/data/roads/all.json'):
    r=json.load(open(f))['raw'][key][n];L=line(r['s']);d=[0]
    for a,b in zip(L,L[1:]):d.append(d[-1]+km(a,b))
    k=r['km']/d[-1];return [(x*k,*p) for x,p in zip(d,L)]
def at(R,la,lo):
    best=None
    for (d1,a1,o1),(d2,a2,o2) in zip(R,R[1:]):
        c=math.cos(math.radians(la));x,y=(o2-o1)*c,a2-a1;l=x*x+y*y;t=0 if not l else max(0,min(1,((lo-o1)*c*x+(la-a1)*y)/l))
        p=(a1+t*(a2-a1),o1+t*(o2-o1));e=km(p,(la,lo))
        if best is None or e<best[0]:best=(e,d1+t*(d2-d1),p)
    return best
def point(R,k):
    for (d1,a1,o1),(d2,a2,o2) in zip(R,R[1:]):
        if d1<=k<=d2:
            t=(k-d1)/(d2-d1) if d2>d1 else 0;return a1+t*(a2-a1),o1+t*(o2-o1)
