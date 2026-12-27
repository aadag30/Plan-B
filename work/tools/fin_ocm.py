import sys,json,re,random,collections
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
from names import *
D='/home/claude/plan-b/work/data/'
A=json.load(open(D+'ocm_checked.json'))
COW=r'(?:charge ?mod(?:e|d)?|charge ?zone|go ?ec|zeon(?: charging)?|relux(?: electric)?|statiq|jio ?-?bp(?: ?pulse)?|pulse|tata power(?: ez ?charge)?|ez ?charge|shell recharge|capgo|adani|bpcl|kseb|xobolt|volttic|chargex|evee buddy|eesl)'
GEN=re.compile(r"^(?:the )?(?:"+COW+r"|ev|dc|ac|fast|ultra|super|charger?s?|chargi?ng|chrging|station|stations|evcs|hub|point|electric|vehicle|network|\d+ ?kwh?|&|and|-|–|'s)(?:\s+(?:"+COW+r"|ev|dc|ac|fast|ultra|super|charger?s?|charging|station|stations|evcs|hub|point|electric|vehicle|network|\d+ ?kwh?|&|and|-|–))*$",re.I)
def name(x):
    r=x['raw'];n=r['name'].replace('ing\u200b','ing')
    n=re.sub(r'\bKESEB\b','KSEB',n);n=re.sub(r'\s*[–-]\s*Powered by.*$','',n,flags=re.I)
    parts=[p.strip() for p in re.split(r'\s*\|\s*|\s+[-–]\s+|\s*,\s+',n) if p.strip()]
    keep=[p for p in parts if not GEN.match(p)]
    n=keep[0] if keep else ''
    n=re.sub(r'^(?:'+COW+r'|alpha evcs|evcs)\s+(?=\S{3})','',n,flags=re.I) if not re.match(r'(?i)^(shell recharge|tata power|go ec|statiq|zeon|relux)$',n) else ''
    n=re.sub(r'\s*\(?(?:ev )?(?:dc )?(?:fast ?|super ?|ultra ?fast ?)?(?:ev )?(?:charging|chargning) (?:station|stations|hub|point)\)?s?$','',n,flags=re.I)
    n=re.sub(r'\s+(?:evcs|ev charger|dc fast charger|fast charger|ev charging)$','',n,flags=re.I)
    n=re.sub(r'\b\d+ ?kw\b','',n,flags=re.I);n=re.sub(r"^['’]s ",'',n)
    n=tidy(n)
    if len(n)<3 or GEN.match(n): n=''
    return n[:48].rsplit(' ',1)[0] if len(n)>48 else n
def area(x):
    r=x['raw'];t=tidy(re.split(r'[,/(|]',r['town'])[0])
    if re.search(r'\d',t) or len(t)<3 or t.lower() in('india','kerala','karnataka','tamil nadu','maharashtra','gujarat','haryana'): t=''
    m=re.search(r'\bN\.?H\.?[\s\-–]*(\d{1,3}[A-Z]?)\b',r['a1']+' '+r['a2'],re.I);hw=f", on NH {m[1].upper()}" if m else ''
    g=near(x['lat'],x['lon'])
    if not t: return g+hw
    if x['town']: return t+hw
    gn=re.sub(r'^near |^\d+ km from ','',g)
    return t+hw if not gn or gn.lower()==t.lower() else (f"{t}, {x['state']}" if ' km from ' in g else f"{t}, near {gn}")+hw
E=[]
for x in A:
    r=x['raw'];a=area(x);n=name(x)
    if not n: n=(x['co'] or 'Charger')+' '+re.split(r'[,]',a)[0].replace('near ','')
    cost=r['cost'] or '';price,guess=24,True
    if r['seen']>='2026' and re.search(r'\d',cost):
        m=re.findall(r'(\d{1,2}(?:\.\d+)?)\s*(?:/|per)?\s*(?:rs|inr|₹)?\s*/?\s*(?:kwh|unit|kw)?',cost,re.I);v=[float(z) for z in m if 8<=float(z)<=45]
        if v: price,guess=round(v[0]*(1.18 if re.search('gst',cost,re.I) else 1),2),False
    y,mo,d=r['seen'].split('-');seen=f"{int(d)} {'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(mo)-1]} {y}"
    E.append(dict(id=x['id'],name=n,area=a,co=x['co'],kw=x['kw'],plugs=x['plugs'],price=price,guess=guess,q=f"{x['lat']:.5f},{x['lon']:.5f}",src='o',seen=seen,state=x['state'],assumed=x['assumed']))
json.dump(E,open(D+'new_ocm.json','w'),ensure_ascii=False)
print(len(E),'price known',sum(not e['guess'] for e in E),[ (e['price'],) for e in E if not e['guess']][:30]);print(collections.Counter(e['kw'] for e in E).most_common(25));print(collections.Counter(e['co'] for e in E).most_common(60))
print('costs',collections.Counter((x['raw']['cost'] or '')[:40] for x in A if x['raw']['seen']>='2026').most_common(25))
random.seed(5)
for e,x in random.sample(list(zip(E,A)),45): print(e['id'],'|',e['name'],'|',e['area'],'|',e['co'],e['kw'],e['plugs'],'<<',x['raw']['name'][:60],'|',x['raw']['a1'][:36],'|',x['raw']['town'])
