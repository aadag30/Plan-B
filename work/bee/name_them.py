# /tmp/bee/stations.json -> data/bee.json: readable names, the way the other chargers have them
import json,re,sys,collections as C
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
from names import modern,NEW
S=json.load(open('/tmp/bee/stations.json'));norm=lambda s:re.sub('[^a-z]','',s.lower())
NEW.update({'Fyzabad':'Ayodhya','Faizabad':'Ayodhya','Bangalore':'Bengaluru','Vishakhapatnam':'Visakhapatnam','Vizag':'Visakhapatnam','Cochin':'Kochi','Calicut':'Kozhikode','Trivandrum':'Thiruvananthapuram','Trichy':'Tiruchirappalli','Baroda':'Vadodara','Poona':'Pune','Sholapur':'Solapur','Ahmednagar':'Ahilyanagar','Tuticorin':'Thoothukudi','Kotamangalam':'Kothamangalam','Dinapore':'Danapur','Cawnpore':'Kanpur','Kizhake Chalakudi':'Chalakudy','Pondicherry':'Puducherry','Davangere':'Davanagere','Ferozepur':'Firozpur','Mohali':'Mohali','Nowgong':'Nagaon','Burdwan':'Bardhaman','Asansole':'Asansol','Keonjhar Garh':'Keonjhar','Kendujhargarh':'Keonjhar'})
OLD={'Aurangabad':'Chhatrapati Sambhajinagar'}
def nearest(p):
    """(town, distance): a well-known town close by reads better than a suburb"""
    T=towns(*p,70)
    if not T:return '',99
    big=[t for t in T if t[3]<60 and t[0]<9];t=big[0] if big and big[0][0]<T[0][0]+4 else T[0]
    return modern(t[1],t[2]),t[0]
def near(p):
    n,d=nearest(p);return '' if not n else n if d<3.5 else f'near {n}' if d<13 else f'{round(d)} km from {n}'
UP=r'(NH|SH|NE|EV|HP|BP|GL|DLF|KSEB|BPCL|IOCL|HPCL|TVS|KTM|MIDC|GIDC|RIICO|SIDCO|KIADB|HUDA|IT|ITC|IHCL|JK|GT|G\.?T\.?|MG|M\.?G\.?|SP|S\.?P\.?|AB|LB|KR|NTR|YMCA|BDA|BBMP|EESL|MSEDCL|II|III|IV|LHS|RHS|DSCL|BHEL|BEL|NTPC|AIIMS|RTO|RTC|MLA|PWD|CNG|COCO|KP|BT|HSR|BTM|JP|VIP|KTDC|TTDC|RML|JSW)'
def title(s):
    s=re.sub(r'[^\x20-\x7e\u00c0-\u024f]','',s);s=re.sub(r'\s+',' ',s).strip(" -|,.;:#&/'\"")
    w=[]
    for x in s.split(' '):
        if re.fullmatch(UP,x,re.I) and (x.isupper() or len(x)<=4 and x.upper() in('NH','SH','DLF','IOCL','HPCL','BPCL','MIDC','GIDC','KSEB','ITC')): w.append(x.upper())
        elif re.fullmatch(r'(NH|SH)-?\d+[A-Z]?',x,re.I): w.append(re.sub(r'(?i)(NH|SH)-?(\d+)',lambda m:m[1].upper()+' '+m[2],x).upper())
        else: w.append(re.sub(r"[A-Za-z][A-Za-z']*",lambda m:m[0][0].upper()+m[0][1:].lower() if m[0].isupper() or m[0].islower() or 1 else m[0],x))
    s=' '.join(w)
    for a,b in(('Of','of'),('And','and'),('The','the'),('On','on'),('At','at'),('By','by')): s=re.sub(r'(?<=[a-z0-9] )'+a+r'\b',b,s)
    return s
cut=lambda n:n if len(n)<=46 else re.sub(r'[ ,.&(-]+$','',n[:46].rsplit(' ',1)[0])
def town(c,e):
    """the place of the address, if it reads like one"""
    c=re.sub(r'\(.*?\)|\[.*?\]','',c);c=re.sub(r'(?i)\b(village|vill?|vpo|v\.?p\.?o|p\.?o|post|tq|tal|taluka?|tehsil|teh|mandal|mdl|dist(rict)?|city|town|rural|urban|gramin|no|nh|sh)\b\.?[-: ]*\d*[a-z]?\b','',c);c=re.split(r'[,/;]| - ',c)[0]
    c=title(re.sub(r'[\d_#*]+','',c))
    if not 3<=len(c)<=26 or not re.fullmatch(r"[A-Za-z .'-]+",c) or norm(c) in('na','nil','others','india','road','highway','bypass','newdelhi'): return ''
    return modern(NEW.get(c,c),e['st'])
def host(ad):
    """the first part of the address that names something"""
    for x in re.split(r',|;| - (?=[A-Z])',ad):
        x=re.sub(r'^\s*(m/s\.?|messrs)\s*','',x,flags=re.I).strip()
        if len(re.sub('[^A-Za-z]','',x))<5 or re.search(r'\w{4}\+\w{2,3}',x) or re.search(r'\d{4,}',x) or re.match(r'(?i)^(no|plot|survey|sy|s\.? ?no|door|d\.? ?no|shop|h\.? ?no|flat|khasra|gat|gut|opp|opposite|near|beside|behind|sector|ground|address|unit|floor|block|phase|main road|at|charger)\b',x): continue
        return title(x)
    return ''
def street(ad,t):
    """a road or an area in the address, for a town with several of them"""
    for x in re.split(r',|;',re.sub(r', *City=.*','',ad)):
        x=re.sub(r'(?i)^\s*(opp(osite)?|near|beside|behind|at|on|along|nr|adj|vill(age)?|vpo)\b[ .:-]*(to )?','',x).strip(' .#-')
        if re.search(r'\d',re.sub(r'(?i)\b(NH|SH)[- ]*\d+[A-Z]?\b','',x)) or not 5<=len(x)<=34 or norm(x) in(norm(t),'village','mainroad','road','bypass','highway','national','statehighway','nationalhighway','taluka','tehsil'): continue
        if re.search(r'(?i)\b(dealers?|lock|ioc|iocl|bpcl|limited|ltd|dist|district|india|state|survey|plot|khasra)\b',x): continue
        return title(x)
    return ''
dn=lambda d:title(re.sub(r'\(.*?\)','',d))
PRIV=re.compile(r'captive|lithium|bmw|mercedes|\baudi\b|volvo car|porsche|jaguar|staff only|employees|residents|housing society|apartment',re.I);priv=[]
out=[];nm=C.Counter()
for x in S:
    n,d=nearest(x['p']);a=near(x['p']);co=x['co']
    if PRIV.search(re.split(r',',re.sub('City=.*','',x['ad']))[0]): priv.append((co,x['ad'][:80]));continue
    t=town(x['city'],x);di=norm(x['district'])
    if co=='BPCL' and 'City=' in x['ad']:
        if not t or norm(t)==di and d<13 and norm(n)!=norm(t): t=n
        name='BPCL '+(t or n)
    elif co in('BPCL','Indian Oil'):
        if not t or norm(t)==di or not x['cm']: t=n
        name=co+' '+(t or n)
    else:
        h=host(re.sub(r'City=.*','',x['ad']))
        h=re.sub(r'(?i)^(iocl|hpcl|bpcl)\b[ :-]*',lambda m:m[1].upper()+' ',h);h=re.sub('(?i)^'+re.escape(co)+r'\b[ :-]*','',h)
        name=co+' '+(h or t or n);t=''
    if t and norm(a) in(norm(t),'near'+norm(t)): a=(street(x['ad'],t) if co=='BPCL' else '') or (f"{dn(x['district'])} district" if norm(dn(x['district']))!=norm(t) and len(di)>2 else x['st'])
    nm[name]+=1;out.append(dict(id='b'+str(x['row']),name=cut(name),area=a or x['st'],co=co,kw=x['kw'],plugs=x['plugs'],p=[round(v,6) for v in x['p']],state=x['st'],conf=x['conf'],ad=x['ad']))
print('for one brand or not open to everyone, left out',len(priv),priv[:40]);print(len(out),'the same name more than 3 times',[(k,v) for k,v in nm.most_common(12)])
json.dump(out,open('/tmp/bee/named.json','w'),ensure_ascii=False)
o2=sorted(out,key=lambda o:(-o['conf'],-o['plugs'],int(o['id'][1:])))
json.dump([{k:o[k] for k in ('id','name','area','co','kw','plugs','p','state')} for o in o2],open('/home/claude/plan-b/work/data/bee.json','w'),ensure_ascii=False,indent=0)
print('data/bee.json',len(o2))
