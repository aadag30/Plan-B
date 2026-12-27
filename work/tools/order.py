# Which unread stations are worth reading first: the ones in places where we have no charger close by.
# The place comes from the PIN code or the name in the address, so it's rough (a few km). It's only used for the order, never as a charger's spot.
# usage: python3 order.py  -> data/order.json {code or number: km to the closest charger we have}; next_cz.py and next_jio.py use it
import json,re,collections,sys
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
D='/home/claude/plan-b/work/data/'
CODE=dict(KL='Kerala',UP='Uttar Pradesh',HP='Himachal Pradesh',MP='Madhya Pradesh',MH='Maharashtra',HR='Haryana',TN='Tamil Nadu',RJ='Rajasthan',GJ='Gujarat',DL='Delhi',TG='Telangana',PB='Punjab',KA='Karnataka',GA='Goa',AP='Andhra Pradesh',OD='Odisha',BR='Bihar',WB='West Bengal',CG='Chhattisgarh',JH='Jharkhand',UK='Uttarakhand',CH='Chandigarh',AS='Assam',DD='Dadra and Nagar Haveli and Daman and Diu',JK='Jammu and Kashmir',PY='Puducherry',SK='Sikkim')
flat=lambda s:re.sub(r'[^a-z]','',s.lower())
mid=lambda l:sorted(l)[len(l)//2]
P=[tuple(e['p']) for e in json.load(open(D+'merged.json')) if e['p']]+[tuple(c['p']) for c in json.load(open(D+'site.json')).values() if c['p']]
G=collections.defaultdict(list)
for p in P:G[(int(p[0]*2),int(p[1]*2))].append(p)
def nearest(p):
    a,b=int(p[0]*2),int(p[1]*2);l=[km(p,q) for i in range(a-2,a+3) for j in range(b-2,b+3) for q in G[(i,j)]]
    return min(l) if l else 150
# place names: towns first, then post offices
NAME=collections.defaultdict(list)
for n,s,a,b,i in TOWNS:NAME[(flat(n),s)].append((a,b))
POST=collections.defaultdict(list);DIST=collections.defaultdict(list)
for pin,l in PIN.items():
    for a,b,n,d,s in l:POST[(flat(re.sub(r'\b(S\.?O|B\.?O|H\.?O)\b.*','',n)),s)].append((a,b));DIST[(flat(d),s)].append((a,b))
def place(names,states_):
    for n in names:
        for s in states_:
            for T in (NAME,POST,DIST):
                l=T.get((flat(n),s))
                if l and (T is not POST or max(km(l[0],x) for x in l)<40):return (mid([x[0] for x in l]),mid([x[1] for x in l]))
def pinspot(pin):
    l=PIN.get(pin)
    return (mid([x[0] for x in l]),mid([x[1] for x in l])) if l else None
# In a city the PIN positions of GeoNames can be far off, so there the town itself is better: same first four digits as the city's own post office
OWN=collections.defaultdict(set)
for pin,l in PIN.items():
    for a,b,n,d,s in l:OWN[(flat(re.sub(r'\b(S\.?O|B\.?O|H\.?O|City|Town)\b.*','',n)),s)].add(pin[:4])
def spot(pin,loc,city,sts):
    for s in sts:
        if NAME.get((flat(loc),s)):return NAME[(flat(loc),s)][0]
    if pin:
        for s in sts:
            if NAME.get((flat(city),s)) and pin[:4] in OWN.get((flat(city),s),()):return NAME[(flat(city),s)][0]
        if pinspot(pin):return pinspot(pin)
    return place([loc,city],sts)
out={};none=[]
have={l.split()[0] for l in open(D+'cz_a.txt') if l.strip() and l[0]!='#'}|{k[1:] for k in json.load(open(D+'site.json')) if k[0]=='c'}
for c,x in json.load(open(D+'todo_cz.json')).items():
    if c in have:continue
    m=re.search(r'\b(\d{6})\b',x['hint']);city,loc=x['url'].split('/')[:2]
    sts=[CODE.get(s.strip(),s.strip()) for s in x['state'].split(',')]
    p=spot(m and m[1],loc,city,sts)
    if p:out[c]=round(nearest(p),1)
    else:none.append(c)
have=set(re.findall(r'^(\d{5}) ',open(D+'jio_a.txt').read()+open(D+'jio_b.txt').read(),re.M))|{'72156','17797','45800','95950','68018','56020','34764','71933','43751','55622','50038','92200','46534','94312','20273','68007','81522','29267','12881','10655','64700','34100','46754','20271'}|{k[1:] for k in json.load(open(D+'site.json')) if re.match(r'j\d{5}$',k)}
for l in open(D+'todo_jio.txt'):
    if l[0]=='#' or not l.strip():continue
    st,*xs=l.split()
    for x in xs:
        i=x[-5:]
        if i in have:continue
        p=place([x[:-6],*[w for w in x[:-6].split('-') if len(w)>4]],[CODE.get(st,st)])
        if p:out[i]=round(nearest(p),1)
        else:none.append(x)
json.dump(out,open(D+'order.json','w'))
h=lambda ks:collections.Counter('over 20 km' if out[k]>20 else '10 to 20 km' if out[k]>10 else '5 to 10 km' if out[k]>5 else 'under 5 km' for k in ks)
print('ChargeZone',dict(h([k for k in out if not re.match(r'\d{5}$',k)])));print('Jio-bp',dict(h([k for k in out if re.match(r'\d{5}$',k)])));print('place not found',len(none),none[:12])
