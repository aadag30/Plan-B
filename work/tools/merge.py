# All vetted lists -> extra.json. One entry per charger that isn't on the site yet
import sys,json,re,collections,glob,os
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
from names import *
W='/home/claude/plan-b/work/';D=W+'data/'
site=json.load(open(D+'site.json'));SEEN='27 Dec 2026'
KW={30:(30,1),60:(30,2),120:(60,2)}
CODE=dict(KL='Kerala',UP='Uttar Pradesh',HP='Himachal Pradesh',MP='Madhya Pradesh',MH='Maharashtra',HR='Haryana',TN='Tamil Nadu',RJ='Rajasthan',GJ='Gujarat',DL='Delhi',TG='Telangana',PB='Punjab',KA='Karnataka',GA='Goa',AP='Andhra Pradesh',OD='Odisha',BR='Bihar',WB='West Bengal',CG='Chhattisgarh',JH='Jharkhand',UK='Uttarakhand',CH='Chandigarh',AS='Assam',DD='Dadra and Nagar Haveli and Daman and Diu',JK='Jammu and Kashmir',LA='Ladakh',PY='Puducherry',SK='Sikkim',ML='Meghalaya',TR='Tripura',AR='Arunachal Pradesh',NL='Nagaland',MN='Manipur',MZ='Mizoram')
cut=lambda n:n if len(n)<=46 else re.sub(r'[ ,.&-]+$','',n[:46].rsplit(' ',1)[0])
all_=[];wrong=[]
def here(lat,lon,want=None):
    s=states(lat,lon,0) or states(lat,lon,8)
    return want if want and want in states(lat,lon,5) else (s[0] if s else '')
# --- HP
for r in json.load(open(D+'new_hp.json')):
    kw,pl=KW[r['rate']];n=re.sub(r'\s+',' ',r['name']).strip(' ,.')
    all_.append(dict(id=f"h{r['n']}",name=cut('HP '+re.sub(r'^HP\b ?|\s+HP$','',n)),area=r['area'] or near(r['lat'],r['lon']),co='HP',kw=kw,plugs=pl,price=24,guess=True,p=(r['lat'],r['lon']),q='',src='h',seen=SEEN,state=here(r['lat'],r['lon'],r['state'])))
# --- Open Charge Map
for e in json.load(open(D+'new_ocm.json')):
    lat,lon=map(float,e['q'].split(','))
    all_.append(dict(id=e['id'],name=cut(e['name']),area=e['area'],co=e['co'],kw=e['kw'],plugs=e['plugs'],price=e['price'],guess=e['guess'],p=(lat,lon),q='',src='o',seen=e['seen'],state=e['state'],assumed=e['assumed']))
# --- lists without power: 60 kW assumed, so 30 a plug. TATA.ev MegaChargers are at least 120 kW, so 60 a plug. A line is: id lat,lon STATE Name|address (the address only when the spot is rough)
LISTS=[('j','Jio-bp','Jio-bp ','Jio-bp pulse charging station, ','jio_*.txt'),('c','ChargeZone','ChargeZone ','ChargeZone charging station, ','cz_*.txt')]
for src,co,pre,link,pat in LISTS:
    for f in sorted(glob.glob(D+pat)):
        seen=SEEN
        for l in open(f,encoding='utf8'):
            l=l.strip()
            if l.startswith('# read on '): seen=l[10:];continue # the date for the lines below it
            if not l or l[0]=='#': continue
            m=re.match(r'(\S+) ([\d.]+),([\d.]+) ([A-Z]{2}) ([^|]+)(?:\|(.*))?$',l)
            if not m: print('cannot read',l);continue
            i,la,lo,st,nm,ad=m.groups();lat,lon=float(la),float(lo);st=CODE[st]
            if st not in states(lat,lon,5): wrong.append((src+i,nm,st,here(lat,lon)));continue
            dec=min(len(re.sub(r'0+1?$','',x.split('.')[1])) if '.' in x else 0 for x in (la,lo));rough=dec<=2
            nm,_,rest=nm.partition(', ');mega=nm.startswith('TATA.ev MegaCharger ')
            full=re.sub(r'^(TATA.ev MegaCharger) ',r'\1, ',nm) if mega else pre+nm
            all_.append(dict(id=src+i,name=cut(full),area=rest or near(lat,lon),co=co,kw=60 if mega else 30,plugs=0,price=24,guess=True,p=(lat,lon),q=(link+(ad or nm+(', '+rest if rest else ''))+('' if st in (ad or '') else ', '+st)) if rough else '',src=src,seen=seen,state=st,rough=rough))
# --- single entries typed by hand (Tata, Voltran, news, government lists)
if os.path.exists(D+'more.json'):
    for e in json.load(open(D+'more.json')):
        e=dict(e);e['p']=tuple(e['p']);e.setdefault('q','');e.setdefault('state',here(*e['p']));e.setdefault('price',24);e.setdefault('guess',True);all_.append(e)
# --- the government's list (BEE, as of 26 Oct 2025): checked and named by tools/bee_*.py. It comes last, so every newer list wins
if os.path.exists(D+'bee.json'):
    for n,e in enumerate(json.load(open(D+'bee.json'))): all_.append(dict(e,p=tuple(e['p']),q='',price=24,guess=True,src='b',seen='26 Oct 2025',ord=n))
print('collected',len(all_),collections.Counter(e['src'] for e in all_));print('in the wrong state, left out:',wrong)
# --- the same charger on two lists, or already on the site, counts once. Best details first
rank={'t':0,'v':0,'n':0,'w':0,'g':1,'r':1,'s':1,'o':1,'h':2,'c':3,'j':4,'b':5}
firm=lambda c:{'ChargeZone and Tata.ev':['ChargeZone'],'Statiq and Jio-bp':['Statiq','Jio-bp']}.get(c,[c])
G=collections.defaultdict(list);cell=lambda p:(int(p[0]*20),int(p[1]*20))
def close(p,co,r):
    a,b=cell(p);return [x for i in range(a-1,a+2) for j in range(b-1,b+2) for x in G[(i,j)] if km(p,x['p'])<=r and set(firm(x['co']))&set(firm(co)) ]
SAME=json.load(open(D+'same.json')) # the same charger as another one, seen by hand: id -> why
KEEP=json.load(open(D+'keep.json')) # of the government's list: seen to be a different charger than the one of another company within 100 m: id -> why
OFF=json.load(open(D+'off.json')) # looked at one by one and not there, or closed: id -> why. Take the line out when it's back
for i,c in site.items():
    if c['p']: G[cell(c['p'])].append(dict(id=i,co=c['co'],p=tuple(c['p']),src=c['src'],site=1,rough=not re.match(r'^[\d.]+,[\d.]+$',c['q'] or ''),name=c['name']))
CZ=[e for e in all_ if e['src']=='c']
out=[];same=collections.Counter();log=[]
for e in sorted(all_,key=lambda e:(rank[e['src']],e.get('ord',0),e['id'])):
    if e['id'] in site: same['id on the site']+=1;continue
    if e['id'] in OFF: same['not there or closed']+=1;continue
    if e['id'] in SAME: same['by hand']+=1;log.append((e['id'],e['name'],'',SAME[e['id']],0));continue
    hit=[x for x in close(e['p'],e['co'],1.6) if e['co'] and km(e['p'],x['p'])<=(1.3 if (e.get('rough') or x.get('rough')) and x['src']!=e['src'] else .15 if e['src'] not in 'jc' or x['src']==e['src'] else .4)]
    # two rough spots on the same list: only the same if the name matches too
    hit=[x for x in hit if not (x['src']==e['src'] and (e.get('rough') or x.get('rough'))) or x['name'].lower()==e['name'].lower()]
    # two stations of ChargeZone's own list can't both be the same charger of another list: only the closer one is (Aerocity in Delhi)
    if e['src']=='c': hit=[x for x in hit if x['src']=='c' or not any(f is not e and km(f['p'],x['p'])<km(e['p'],x['p'])-.1 for f in CZ)]
    if hit: same[e['src']+' = '+hit[0]['src']+(' on the site' if hit[0].get('site') else '')]+=1;log.append((e['id'],e['name'],hit[0]['id'],hit[0]['name'],round(km(e['p'],hit[0]['p']),2)));continue
    # The government's list is older and can have a rough spot: the same company within a kilometre is the same charger, and so is any charger within 100 metres
    if e['src']=='b' and not hit and e['id'] not in KEEP:
        a,b=cell(e['p']);near=[(km(e['p'],x['p']),x) for i in range(a-1,a+2) for j in range(b-1,b+2) for x in G[(i,j)]]
        hit=[x for d,x in near if d<=.1 or d<=1 and x['src']!='b' and set(firm(x['co']))&set(firm(e['co']))]
        if hit: same['b = '+hit[0]['src']+(' on the site' if hit[0].get('site') else '')]+=1;log.append((e['id'],e['name'],hit[0]['id'],hit[0]['name'],round(km(e['p'],hit[0]['p']),2)));continue
    G[cell(e['p'])].append(e);out.append(e)
print('same charger:',dict(same));print('new',len(out),collections.Counter(e['src'] for e in out))
json.dump(log,open(D+'merged_away.json','w'),ensure_ascii=False)
# The government's list has Statiq under its legal name, Sharify Services
for e in out:
    if e['co']=='Sharify': e['co']='Statiq';e['name']=e['name'].replace('Sharify','Statiq',1)
ids=[e['id'] for e in out];assert len(set(ids))==len(ids)
none=[e['id'] for e in out if not e['state']];print('outside India',none)
print(collections.Counter(e['state'] for e in out))
X=[]
for e in out:
    p=f"{e['p'][0]:.5f},{e['p'][1]:.5f}";x={k:e[k] for k in ('id','name','area','co','kw','plugs','price','guess')}
    x['q']=e['q'] or p
    if e['q']: x['p']=p
    if e.get('assumed'): x['as']=1
    x['src']=e['src'];x['seen']=e['seen'];X.append(x)
json.dump(X,open(W+'extra.json','w'),ensure_ascii=False,indent=0)
json.dump(out,open(D+'merged.json','w'),ensure_ascii=False)
