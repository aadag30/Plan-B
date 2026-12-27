# Open Charge Map: every usable CCS2 charger in India from today's export
import sys,json,glob,re,collections
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
S='/home/claude/src/ocm-export/data/';D='/home/claude/plan-b/work/data/'
ref=json.load(open(S+'referencedata.json'));OP={o['ID']:o['Title'] for o in ref['Operators']};ST={o['ID']:o['Title'] for o in ref['StatusTypes']};US={o['ID']:o['Title'] for o in ref['UsageTypes']};CT={o['ID']:o['Title'] for o in ref['ConnectionTypes']}
prov={o['ID']:(o['Title'],o.get('License'),o.get('IsOpenDataLicensed')) for o in ref['DataProviders']}
R=[json.load(open(f)) for f in glob.glob(S+'IN/*.json')]
print('providers used:',{prov[i]:n for i,n in collections.Counter(r['DataProviderID'] for r in R).items()})
drop=collections.Counter();out=[]
for r in R:
    t=json.dumps(r).lower();a=r['AddressInfo'];C=[c for c in r.get('Connections') or [] if c.get('ConnectionTypeID')==33 and (c.get('PowerKW') is None or c['PowerKW']>=15) and c.get('StatusTypeID') not in(100,150,200,210)]
    if 'google place' in t: drop['google place id']+=1;continue
    if r['DataProviderID']!=1: drop['other data provider']+=1;continue
    if r['StatusTypeID'] in (100,150,200,210): drop['closed or planned']+=1;continue
    if r['UsageTypeID'] in (2,3,6): drop['private']+=1;continue
    if not C:
        k=[c for c in r.get('Connections') or []];drop['no CCS2 of 15 kW or more']+=1;continue
    out.append(dict(id='o'+str(r['ID']),name=a.get('Title','').strip(),a1=a.get('AddressLine1') or '',a2=a.get('AddressLine2') or '',town=a.get('Town') or '',state=(a.get('StateOrProvince') or '').strip(),pin=(a.get('Postcode') or '').replace(' ',''),lat=a['Latitude'],lon=a['Longitude'],op=OP.get(r.get('OperatorID'),''),status=r['StatusTypeID'],usage=r['UsageTypeID'],cost=r.get('UsageCost'),seen=r['DateLastVerified'][:10],made=r['DateCreated'][:10],plugs=[(c.get('PowerKW'),c.get('Quantity') or 1) for c in C],com=(r.get('GeneralComments') or '')[:200],acc=a.get('AccessComments') or ''))
print(len(R),'->',len(out),drop)
print('power',collections.Counter(p[0] for o in out for p in o['plugs']).most_common(30))
print('ops',collections.Counter(o['op'] for o in out).most_common(40))
json.dump(out,open(D+'ocm_all.json','w'),ensure_ascii=False)
site=set(json.load(open(D+'site_ids.json'))) if glob.glob(D+'site_ids.json') else set()
