# Open Charge Map fast chargers not on the site yet -> data/new_ocm.json
import sys,json,re,collections,difflib
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
D='/home/claude/plan-b/work/data/'
O=json.load(open(D+'ocm_all.json'));site=json.load(open(D+'site.json'))
CO={'ChargeMod (IN)':'ChargeMOD','GO EC (IN)':'GO EC','Chargezone (India)':'ChargeZone','Zeon Charging':'Zeon','Statiq (IN)':'Statiq','JIO BP Pulse (India)':'Jio-bp','Relux Electric (India)':'Relux','Shell Recharge (IN)':'Shell Recharge','EESL (IN)':'EESL','Adani Gas-EV (TR)':'Adani','eDrive BPCL (IN)':'BPCL','Wheels Drive (IN)':'Wheels Drive','Volttic (IN)':'Volttic','Vijaya Power (IN)':'Vijaya Power','Bolt.Earth (IN)':'Bolt.Earth','Xobolt (IN)':'Xobolt','Renoch (IN)':'Renoch','Rebolt (IN)':'Rebolt','BHEL (IN)':'BHEL','E-Fill Electric (IN)':'E-Fill','Hydra Charging (IN)':'Hydra','EarthtronEV (IN)':'EarthtronEV','Joulepoint (IN)':'Joulepoint','Powerbank (IN)':'Powerbank','Tryk (IN)':'Tryk','Nikol EV (IN)':'Nikol EV','CHARGE+':'Charge+'}
NONE={'(Unknown Operator)','','(Business Owner at Location)','GE WattStation (No longer active)'}
BYNAME=[(r'zeon','Zeon'),(r'gl?ida','GLIDA'),(r'relux','Relux'),(r'xobolt','Xobolt'),(r'aargo','AARGO'),(r'\bksed?b\b','KSEB'),(r'bescom','BESCOM'),(r'bpcl|bharat petroleum|edrive|\bbp petrol','BPCL'),(r'iocl|indian ?oil','Indian Oil'),(r'hpcl|hindustan petrol|\bhp (petrol|pump|centre|center)','HP'),(r'tucker','Tucker'),(r'charge ?mod','ChargeMOD'),(r'mobilane','MobiLane'),(r'lithium','Lithium'),(r'vechaarge','VeChaarge'),(r'bharat charge','Bharat Charge'),(r'volttic','Volttic'),(r'powerbank','Powerbank'),(r'salzer','Salzer'),(r'chargex','ChargeX'),(r'jio','Jio-bp'),(r'tata power','Tata Power'),(r'statiq','Statiq'),(r'goego','goEgo'),(r'uplug','Uplug'),(r'celectric','Celectric'),(r'hindavi','Hindavi'),(r'v ?green|vinfast','V-Green')]
PRIV=re.compile(r'^home$|captive|lithium|bmw|mercedes|\baudi\b|volvo car|porsche|jaguar|staff only|employees|residents|society|apartment|private(?! limited| ltd)',re.I)
ST={'tamilnadu':'Tamil Nadu','tamil nasdu':'Tamil Nadu','keral':'Kerala','keraka':'Kerala','mp':'Madhya Pradesh','rj':'Rajasthan','mh':'Maharashtra','gj':'Gujarat','mahrashtra':'Maharashtra','karnatak':'Karnataka','uttarakhnad':'Uttarakhand','uttaranchal':'Uttarakhand','up':'Uttar Pradesh','ap':'Andhra Pradesh','ts':'Telangana','wb':'West Bengal','new delhi':'Delhi'}
norm=lambda s:re.sub('[^a-z]','',s.lower())
drop=collections.defaultdict(list);out=[]
def power(P):
    q=collections.Counter()
    for kw,n in P:
        if not kw or kw>400: kw=None
        q[None if kw is None else (round(kw/2) if kw>=60 and n>=2 else round(kw))]+=n
    n=sum(q.values());known={k:v for k,v in q.items() if k}
    if not known: return 60,n,True   # power not listed, so we assume 60 kW
    return max(known,key=lambda k:(known[k],k)),n,False
for o in O:
    if o['id'] in site: continue
    t=' '.join([o['name'],o['a1'],o['a2'],o['com'],o['acc']])
    co=CO.get(o['op'],o['op'] if o['op'] not in NONE else '')
    if not co:
        for r,c in BYNAME:
            if re.search(r,o['name']+' '+o['a1']+' '+o['com'],re.I): co=c;break
    if co=='V-Green': drop['V-Green, left out'].append(o['id']);continue
    if PRIV.search(o['name']) or co=='Lithium': drop['private or for one brand'].append((o['id'],o['name']));continue
    s=ST.get(o['state'].lower().strip(),o['state'].strip().title().replace('And','and') if o['state'] else '')
    here=states(o['lat'],o['lon'],3)
    if not here: drop['not in India'].append((o['id'],o['name'],o['lat'],o['lon']));continue
    pd=pindist(o['pin']) if re.fullmatch(r'\d{6}',o['pin']) else None;pk=pinkm(o['pin'],o['lat'],o['lon'])[0] if re.fullmatch(r'\d{6}',o['pin']) else None
    T=towns(o['lat'],o['lon'],30)
    tn=norm(o['town']);tm=[x for x in T if tn and (difflib.SequenceMatcher(None,tn,norm(x[1])).ratio()>.72 or len(tn)>4 and (tn in norm(x[1]) or norm(x[1]) in tn))]
    stok=any(difflib.SequenceMatcher(None,norm(s),norm(h)).ratio()>.8 for h in here) if s else None
    ds=[x['DISTRICT'] for x in district(o['lat'],o['lon'],6)]
    kw,plugs,assumed=power(o['plugs'])
    out.append(dict(id=o['id'],raw=o,co=co,state=here[0],stok=stok,pd=pd,pk=pk,ds=ds,town=tm[0][1] if tm else '',near=T[0][1] if T else '',neark=T[0][0] if T else None,lat=o['lat'],lon=o['lon'],kw=kw,plugs=plugs,assumed=assumed))
def alike(a,b):
    a,b=norm(a),norm(b);return a==b or a in b or b in a or difflib.SequenceMatcher(None,a,b).ratio()>.72
for x in out: x['conf']=('pin' if x['pk'] is not None and x['pk']<=8 else '')+('district ' if x['pd'] and any(alike(x['pd'],d) for d in x['ds']) else '')+('town' if x['town'] else '')
BAD={'o297628','o190068','o301365','o297625','o297627','o297626','o301154','o309387'}  # address and spot are in different places
out=[x for x in out if x['id'] not in BAD]
print(len(out),{k:len(v) for k,v in drop.items()});print(drop['private or for one brand'],drop['not in India'])
json.dump(out,open(D+'ocm_checked.json','w'),ensure_ascii=False)
