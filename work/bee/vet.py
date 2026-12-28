# Checks every fast CCS2 row of the government list: is the spot where the address says? -> /tmp/bee/vetted.json
import json,re,sys,collections as C,difflib,functools
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
R=[r for r in json.load(open('/tmp/bee/rows.json')) if r[1]!='CPO Name']
# Some rows use a font without a character table: the letters come out as glyph numbers. Calibri's order gives them back
low=dict(zip('abcdefghijklmnopqrstuvwxyz',[258,271,272,282,286,296,336,346,349,361,364,367,373,374,381,393,395,396,400,410,437,448,449,454,455,460]))
cap=dict(zip('BCDEFGHIJKLMNOPQRSTUVWXYZ',[17,18,24,28,38,39,44,47,58,60,62,68,69,75,87,89,90,94,100,104,115,116,121,122,127]))
G={chr(v):k for k,v in low.items()};G.update({chr(1004+i):str(i) for i in range(10)});G.update({chr(0x355):',',chr(0x358):'.',chr(0x372):'-',chr(0x2010):'-'})
CG={chr(v):k for k,v in cap.items() if v>32}
def plain(s):
    if not re.search('[ĂĞŝŽƌ]',s): return s
    s=re.sub(r'\bʹ',' - ',s);s=''.join(G.get(c) or CG.get(c) or c for c in s);s=re.sub(r'[\x00-\x1f]+',' ',s);s=re.sub(r'(?<=[a-z])(?=[A-Z])|(?<=[a-z])(?=\d)|(?<=,)(?=\S)',' ',s);return re.sub(r'\s+',' ',s)
norm=lambda s:re.sub('[^a-z]','',s.lower())
STATE={'uttrakhand':'uttarakhand','pondicherry':'puducherry','orissa':'odisha','jammukashmir':'jammuandkashmir','andamannicobar':'andamanandnicobarislands','dadranagarhaveli':'dadraandnagarhavelianddamananddiu','damandiu':'dadraandnagarhavelianddamananddiu','dadraandnagarhaveli':'dadraandnagarhavelianddamananddiu','damananddiu':'dadraandnagarhavelianddamananddiu','ladakh':'ladakh','newdelhi':'delhi','nctofdelhi':'delhi','chattisgarh':'chhattisgarh'}
stn=lambda s:STATE.get(norm(s.replace('&','')),norm(s.replace('&','and')))
# districts made after 2011 -> the 2011 district(s) they came from
PAR=json.load(open('/home/claude/plan-b/work/bee/parents.json')) if __import__('os').path.exists('/home/claude/plan-b/work/bee/parents.json') else {}
like=lambda a,b,r=.8:bool(a and b) and (a==b or len(a)>4 and a in b or len(b)>4 and b in a or difflib.SequenceMatcher(None,a,b).ratio()>r)
PL=C.defaultdict(list);seen=set()
for pin,e in PIN.items():
    for la,lo,n,d,s in e:
        n=re.sub(r'\b(B\.?O|S\.?O|H\.?O|G\.?P\.?O)\b\.?','',n).strip()
        k=(n,round(la,2),round(lo,2))
        if k not in seen: seen.add(k);PL[int(la*4),int(lo*4)].append((la,lo,n))
for n,s,a,b,i in TOWNS: PL[int(a*4),int(b*4)].append((a,b,n))
STOP=set('road highway near hotel mall station sector phase plot survey khasra village main east west north south new old bypass city park centre center estate industrial area building tower block office shop floor nagar colony india charging toll plaza state national expressway restaurant petroleum resort square street marg chowk cross gate complex district railway airport market khata taluka tehsil taluk mandal dist post opposite beside behind junction circle filling petrol pump indian corporation limited dealer service bharat outlet retail company owned operated coco tata power iocl bpcl hpcl police school college temple hospital bazar bazaar gram panchayat ward house survey number garhi ganj'.split())
def names(la,lo,r):
    o=[]
    for a in range(int(la*4)-1,int(la*4)+2):
        for b in range(int(lo*4)-1,int(lo*4)+2):
            for x,y,n in PL.get((a,b),()):
                d=km((la,lo),(x,y))
                if d<=r:o.append((d,n))
    return o
def words(s): return [w for w in re.split(r'[^A-Za-z]+',s) if len(w)>3 and w.lower() not in STOP]
@functools.lru_cache(None)
def where(n,st):
    """known places with this name in this state"""
    return tuple((x,y) for l in PL.values() for x,y,m in l if norm(m)==n)
out=[];why=C.Counter();samples=C.defaultdict(list)
for i,r in enumerate(R):
    if 'CCS' not in r[9].upper(): continue
    pg,co,own,st,di,city,ad,la,lo,typ,ck,pk,n=[plain(x) if isinstance(x,str) else x for x in r]
    e=dict(row=i+1,page=pg,co=co,state=st,district=di,city=city,ad=ad,typ=typ,ck=ck,pk=pk,n=n)
    def no(k): why[k]+=1;samples[k].append(e);e['no']=k
    try: la,lo=float(la),float(lo)
    except ValueError: no('no spot');continue
    e['p']=[la,lo]
    here=states(la,lo,3)
    if not here: no('outside India');continue
    w=stn(st);H=[norm(x) for x in here]
    if not any(like(w,h,.85) for h in H): no('wrong state');continue
    e['st']=[x for x,h in zip(here,H) if like(w,h,.85)][0]
    if min(len(x.split('.')[1].rstrip('0')) if '.' in x else 0 for x in (r[7],r[8]))<=2: no('spot only given to a kilometre');continue
    m=re.search(r'District=([^,=]*)',ad);D=[norm(x) for x in [di]+([m[1]] if m else [])]
    D2=[]
    for x in D:
        D2.append(x);D2+=[norm(y) for y in PAR.get(x,[])]
    ds=[norm(x['DISTRICT']) for x in district(la,lo,6)]
    e['dok']=any(like(a,b,.8) for a in D2 for b in ds);e['ds']=ds
    pin=re.findall(r'(?<!\d)[1-9]\d{2} ?\d{3}(?!\d)',ad);e['pin']=min((round(k,1) for k in (pinkm(p.replace(' ',''),la,lo)[0] for p in pin) if k is not None),default=None)
    near=names(la,lo,12);N=C.defaultdict(lambda:99)
    for d,nm in near:
        N[norm(nm)]=min(N[norm(nm)],d)
        for z in re.split(r'[^A-Za-z]+',nm):
            if len(z)>4 and z.lower() not in STOP:N[z.lower()]=min(N[z.lower()],d)
    m=re.search(r'City=([^,=]*)',ad);cs=[x for x in {city,m[1] if m else ''} if x.strip()]
    def hit(t,cut=.84):
        t=norm(t)
        if len(t)<3:return None
        if t in N:return N[t]
        q=difflib.get_close_matches(t,N,1,cut) if len(t)>4 else [];return N[q[0]] if q else None
    c=[x for x in ([hit(z) for z in cs]+[hit(z) for t in cs for z in words(t)]) if x is not None]
    base=re.sub(r'(City|District|State)=[^,]*','',ad);skip={norm(st)}|set(D)
    a=[x for x in (hit(z,.88) for z in words(base) if norm(z) not in skip) if x is not None]
    e['cm']=min(c,default=None);e['am']=min(a,default=None)
    out.append(e)
json.dump(out,open('/tmp/bee/vetted.json','w'),ensure_ascii=False)
json.dump({k:v for k,v in samples.items()},open('/tmp/bee/left_out.json','w'),ensure_ascii=False)
print(len(out),why)
print('district fits',C.Counter(e['dok'] for e in out));print('PIN given',sum(e['pin'] is not None for e in out),'within 10 km',sum((e['pin'] or 99)<=10 for e in out if e['pin'] is not None),'within 25',sum(e['pin']<=25 for e in out if e['pin'] is not None))
print('city name nearby',sum(e['cm'] is not None for e in out),'address word nearby',sum(e['am'] is not None for e in out))
print(C.Counter((e['dok'],e['pin'] is not None and e['pin']<=10,e['cm'] is not None,e['am'] is not None) for e in out).most_common())
