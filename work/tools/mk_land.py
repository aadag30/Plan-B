# Makes data/land.txt: the area where a road may run (India with the sea around it, about 3 km wider than the border), as an encoded line for build.py.
# From DataMeet's state outlines (CC BY 4.0). Left out by hand, roughly: what lies beyond the Line of Control and the Line of Actual Control, because nobody can drive there from India.
import sys,json
sys.path.insert(0,'/home/claude/plan-b/work/tools')
import geo
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
u=unary_union([g.buffer(0.004) for _,g in geo._g]).buffer(-0.004);ps=sorted(u.geoms,key=lambda p:-p.area);main=Polygon(ps[0].exterior)
sea=Polygon([(68.25,23.62),(62,23.6),(62,0),(95.5,0),(95.5,14.6),(91.6,14.6),(89.12,21.62),(88.2,22.3),(80,18),(77,10),(73.5,16),(72,21.5)])
u=unary_union([main,sea]+[p for p in ps[1:] if p.centroid.x<89.3 or p.centroid.x>92 and p.centroid.y<14.6]).buffer(0.03).buffer(-0.005)
u=Polygon((max(u.geoms,key=lambda p:p.area) if u.geom_type!='Polygon' else u).exterior)
loc=Polygon([(73.9,32.6),(74.30,32.80),(74.34,32.92),(74.26,33.02),(74.06,33.08),(73.96,33.17),(74.00,33.32),(74.02,33.45),(73.98,33.55),(73.95,33.68),(73.96,33.81),(74.04,33.89),(74.12,33.93),(74.20,33.97),(74.12,34.01),(74.00,34.02),(73.90,34.08),(73.89,34.20),(73.86,34.30),(73.72,34.33),(73.69,34.43),(73.79,34.54),(73.86,34.68),(74.03,34.77),(74.30,34.82),(74.62,34.78),(74.90,34.76),(75.10,34.72),(75.45,34.66),(75.75,34.62),(76.05,34.72),(76.35,34.82),(76.55,34.90),(76.72,34.99),(76.95,35.08),(76.98,35.3),(76.80,35.75),(76.5,36.4),(75.0,37.4),(72.0,37.4),(72.0,33.5),(73.0,32.6)])
lac=Polygon([(78.2,35.55),(78.35,35.0),(78.52,34.7),(79.08,34.35),(79.02,33.9),(78.95,33.7),(79.08,33.35),(79.48,33.0),(79.62,32.7),(80.6,32.7),(80.6,36.5),(78.0,36.5),(78.0,35.62)])
v=u.difference(loc).difference(lac);v=Polygon((max(v.geoms,key=lambda p:p.area) if v.geom_type!='Polygon' else v).exterior).simplify(0.012)
def enc(L):
    o='';p=[0,0]
    for q in L:
        for i in (0,1):
            w=round(q[i]*1000)*100;d=w-p[i];p[i]=w;d=~(d<<1) if d<0 else d<<1
            while d>=32:o+=chr((32|d&31)+63);d>>=5
            o+=chr(d+63)
    return o
s=enc([(y,x) for x,y in v.exterior.coords[:-1]])
if __name__=='__main__': open('/home/claude/plan-b/work/data/land.txt','w').write(s);print(len(v.exterior.coords),'points',len(s),'characters')
