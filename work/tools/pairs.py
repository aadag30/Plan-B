# Chargers that stand so close together that they could be the same one twice.  usage: python3 tools/pairs.py [same|other|spot]
# same: one company, 20 to 300 m apart. other: different companies less than 150 m apart, one of them from the government's list. spot: less than 20 m apart
import json,sys,math,collections,re
W='/home/claude/plan-b/work/'
site=json.load(open(W+'data/site.json'));L=[dict(e,id=i) for i,e in site.items() if e.get('p')]+json.load(open(W+'data/merged.json'))
firm=lambda c:{'ChargeZone and Tata.ev':['ChargeZone'],'Statiq and Jio-bp':['Statiq','Jio-bp']}.get(c,[c])
def km(a,b): return math.hypot((a[1]-b[1])*math.cos(math.radians((a[0]+b[0])/2)),a[0]-b[0])*111.2
G=collections.defaultdict(list)
for e in L: G[(int(e['p'][0]*50),int(e['p'][1]*50))].append(e)
def pairs(lim):
    for (a,b),l in list(G.items()):
        for e in l:
            for i in (-1,0,1):
                for j in (-1,0,1):
                    for f in G.get((a+i,b+j),[]):
                        if e['id']<f['id'] and km(e['p'],f['p'])<=lim: yield km(e['p'],f['p']),e,f
rough=lambda e:bool(e.get('q')) and not re.match(r'^[\d.]+,[\d.]+$',e['q'])
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else 'same';out=[]
    for d,e,f in pairs(.3):
        s=bool(set(firm(e['co']))&set(firm(f['co'])));b='b' in (e['src'],f['src'])
        if (m=='same' and s and d>=.02) or (m=='other' and not s and b and d<.15) or (m=='spot' and d<.02): out.append((e['co'],d,e,f))
    out.sort(key=lambda x:(x[0],x[1]))
    for _,d,e,f in out: print('%3d m'%(d*1000),'|'.join([e['id']+('~' if rough(e) else ''),e['name'],e['area'],'%gx%s'%(e['kw'],e['plugs'])]),' = ','|'.join([f['id']+('~' if rough(f) else ''),f['name'],f['area'],'%gx%s'%(f['kw'],f['plugs'])]))
    print(len(out))
