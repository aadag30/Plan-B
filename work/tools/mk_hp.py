# HP pumps not on the site yet -> data/new_hp.json
import sys,json,re,collections
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
D='/home/claude/plan-b/work/data/'
R={int(k):v for k,v in json.load(open(D+'hp_all.json')).items()};dec=json.load(open(D+'hp_decisions.json'));site=json.load(open(D+'site.json'))
KW={30:(30,1),60:(30,2),120:(60,2)}
rows=[]
for n,r in R.items():
    if n in dec['drop'] or not r['okstate']: continue
    rows.append(dict(n=n,lat=r['lat'],lon=r['lon'],rate=60 if n in dec['kw60'] else r['kw'],name=r['name'],area=r['area'],pin=r['pin'],state=r['state']))
known=json.load(open(D+'hp_known.json'));added=0;skip=collections.Counter()
for n,v in known.items():
    if v[0]!='note': continue
    l=v[2];p=l.lstrip('#').strip().split('|')
    note=p[6] if len(p)>6 else ''
    if len(p)<6 or not p[2] or not p[3]: skip['no spot']+=1;continue
    if re.search(r'wrong|not sure|unsure|uncertain|AC only|closed|V-Green',note,re.I): skip['noted: '+note[:60]]+=1;continue
    rate=max([int(x) for x in re.findall(r'\d+',p[4])] or [0])
    if rate not in KW: skip['power '+p[4]]+=1;continue
    rows.append(dict(n=int(n),lat=float(p[2]),lon=float(p[3]),rate=rate,name=re.sub('^HP ','',p[0].strip()),area=p[1],pin='',state='',note=note,commented=l.startswith('#')));added+=1
print('rows',len(rows),'from notes',added,skip)
# same pump twice, or already on the site
hpsite=[(c['p'],i) for i,c in site.items() if c['co']=='HP' and c['p']]
new=[];dupsite=0;dup=0
for r in sorted(rows,key=lambda r:(-r['rate'],r['n'])):
    p=(r['lat'],r['lon'])
    if any(km(p,q)<.15 for q,_ in hpsite): dupsite+=1;continue
    if any(km(p,(q['lat'],q['lon']))<.15 for q in new): dup+=1;continue
    new.append(r)
print('already on the site',dupsite,'same pump twice',dup,'new',len(new))
low=[r for r in new if not states(r['lat'],r['lon'],0)];print('outside every state outline',len(low),[(r['n'],r['name']) for r in low][:20])
json.dump(new,open(D+'new_hp.json','w'),ensure_ascii=False)
# names and areas that need tidying
odd=[r for r in new if len(r['name'])<4 or re.search(r'MSHSD|MS/HSD|[|#]|  |\bHP\b.*\bHP\b',r['name']) or r['name'].upper()==r['name'] and len(r['name'])>6]
print('odd names',len(odd),[(r['n'],r['name']) for r in odd][:40]);print('no area',sum(not r['area'] for r in new));import random;random.seed(1)
for r in random.sample(new,12):print(r)
