# Shared helpers: which state a spot is in, where a PIN code is, and which town is closest
import json,math,re,collections,functools
from shapely.geometry import shape,Point
from shapely.strtree import STRtree
REF='/home/claude/src/ref/'
FIX={'Arunanchal Pradesh':'Arunachal Pradesh','NCT of Delhi':'Delhi','Jammu & Kashmir':'Jammu and Kashmir','Dadara & Nagar Havelli':'Dadra and Nagar Haveli and Daman and Diu','Daman & Diu':'Dadra and Nagar Haveli and Daman and Diu','Andaman & Nicobar Island':'Andaman and Nicobar Islands'}
_f=json.load(open(REF+'docs_data_geojson_states.geojson'))['features']
_g=[(FIX.get(f['properties']['ST_NM'],f['properties']['ST_NM']),shape(f['geometry']).buffer(0)) for f in _f]
_t=STRtree([g for _,g in _g])
def km(a,b):
    return math.hypot((b[1]-a[1])*math.cos(math.radians((a[0]+b[0])/2)),b[0]-a[0])*111.19
def states(lat,lon,tol=0):
    """states at this spot, or within tol km of it"""
    p=Point(lon,lat);r=tol/105
    return [_g[i][0] for i in _t.query(p.buffer(r) if r else p) if (_g[i][1].distance(p)<=r)]
PIN=collections.defaultdict(list)
for l in open(REF+'IN.txt',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    try: PIN[p[1]].append((float(p[9]),float(p[10]),p[2],p[5],p[3]))
    except ValueError: pass
def pinkm(pin,lat,lon):
    """km to the closest and to the median post office of a PIN code"""
    e=PIN.get(str(pin))
    if not e:return None,None
    d=sorted(km((lat,lon),x) for x in e);return d[0],d[len(d)//2]
def pindist(pin): 
    e=PIN.get(str(pin));return e[0][3] if e else ''
def pinstate(pin):
    e=PIN.get(str(pin));return e[0][4] if e else ''
TOWNS=[]
for s,l in json.load(open('/home/claude/build/towns.json',encoding='utf8')).items():
    for i,x in enumerate(l.split(';')):
        n,a,b=x.split('|');TOWNS.append((n,s,float(a),float(b),i))
def towns(lat,lon,r=40):
    o=[(km((lat,lon),(a,b)),n,s,i) for n,s,a,b,i in TOWNS if abs(a-lat)<r/105 and abs(b-lon)<r/85]
    return sorted(o)
# Districts of 2011 (DataMeet, CC BY 4.0)
def _shp(path):
    import struct
    d=open(path+'.shp','rb').read();o=[];i=100
    while i<len(d):
        n=struct.unpack('>i',d[i+4:i+8])[0]*2;r=d[i+8:i+8+n];i+=8+n
        t=struct.unpack('<i',r[:4])[0]
        if t==0:o.append(None);continue
        np_,nq=struct.unpack('<2i',r[36:44]);pa=list(struct.unpack('<%di'%np_,r[44:44+4*np_]))+[nq];q=struct.unpack('<%dd'%(2*nq),r[44+4*np_:44+4*np_+16*nq])
        o.append([[(q[2*k],q[2*k+1]) for k in range(pa[j],pa[j+1])] for j in range(np_)])
    b=open(path+'.dbf','rb').read();n,h,l=struct.unpack('<IHH',b[4:12]);f=[];p=32
    while b[p]!=13:f.append((b[p:p+11].split(b'\0')[0].decode(),b[p+16]));p+=32
    rows=[]
    for k in range(n):
        r=b[h+k*l+1:h+(k+1)*l];x={};c=0
        for nm,w in f:x[nm]=r[c:c+w].decode('latin1').strip();c+=w
        rows.append(x)
    return rows,o
_D=None
def district(lat,lon,tol=0):
    """names of the 2011 districts at this spot, or within tol km"""
    global _D
    if _D is None:
        from shapely.geometry import Polygon
        from shapely.ops import unary_union
        rows,sh=_shp(REF+'dist2011');g=[]
        for r,s in zip(rows,sh):
            if s: 
                ps=[Polygon(x).buffer(0) for x in s if len(x)>3];big=unary_union(ps) if ps else None
                if big is not None:g.append((r,big))
        _D=(g,STRtree([x for _,x in g]))
    g,t=_D;p=Point(lon,lat);r=tol/105
    return [g[i][0] for i in t.query(p.buffer(r) if r else p) if g[i][1].distance(p)<=r]
