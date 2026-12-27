import sys,glob,re,json,collections
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import *
D='/home/claude/plan-b/work/data/'
R={}
for f in sorted(glob.glob(D+'hp_[a-n].txt')):
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if f.endswith('hp_a.txt'):
            n,q,k,p,nm,ar=l.split('|')
        else:
            n,q,k,p,nm=l.split(' ',4);ar=''
        la,lo=map(float,q.split(','));n=int(n)
        assert n not in R or f.endswith('hp_n.txt'),n
        R[n]=dict(n=n,lat=la,lon=lo,kw=int(k),pin=p,name=nm,area=ar)
for l in open(D+'hp_pins.txt'):
    n,p=l.split();R[int(n)]['pin0']=R[int(n)]['pin'];R[int(n)]['pin']=p
RNG=[(1,218,'Andhra Pradesh'),(219,258,'Assam'),(259,330,'Bihar'),(331,359,'Chandigarh'),(360,414,'Chhattisgarh'),(415,422,'Dadra and Nagar Haveli and Daman and Diu'),(423,481,'Delhi'),(482,488,'Goa'),(489,684,'Gujarat'),(685,876,'Haryana'),(877,896,'Himachal Pradesh'),(897,920,'Jammu and Kashmir'),(921,980,'Jharkhand'),(981,1202,'Karnataka'),(1203,1326,'Kerala'),(1327,1328,'Jammu and Kashmir'),(1329,1705,'Madhya Pradesh'),(1706,2037,'Maharashtra'),(2038,2039,'Manipur'),(2040,2045,'Meghalaya'),(2046,2050,'Nagaland'),(2051,2130,'Odisha'),(2131,2135,'Puducherry'),(2136,2274,'Punjab'),(2275,2514,'Rajasthan'),(2515,2810,'Tamil Nadu'),(2811,2955,'Telangana'),(2956,2964,'Tripura'),(2965,3248,'Uttar Pradesh'),(3249,3282,'Uttarakhand'),(3283,3500,'West Bengal')]
def st(n): return next(s for a,b,s in RNG if a<=n<=b)
bad=[];ok=[];hist=collections.Counter()
for n,r in sorted(R.items()):
    r['state']=st(n);r['in']=states(r['lat'],r['lon'],3);a,b=pinkm(r['pin'],r['lat'],r['lon']) if r['pin'] else (None,None);r['pk']=a
    r['okstate']=r['state'] in r['in'] or (r['state']=='Telangana' and 'Andhra Pradesh' in r['in'] and False)
    hist['none' if a is None else min(100,int(a//5)*5)]+=1
print(len(R),'rows; km to PIN code:',sorted(hist.items(),key=lambda x:(isinstance(x[0],str),x[0])))
print('state wrong:',sum(not r['okstate'] for r in R.values()))
for n,r in sorted(R.items()):
    if not r['okstate']: print(n,r['lat'],r['lon'],r['state'],r['in'],r['name'][:30],r['pin'],None if r['pk'] is None else round(r['pk']))
json.dump(R,open(D+'hp_all.json','w'))
