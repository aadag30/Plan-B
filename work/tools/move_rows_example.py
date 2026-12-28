# How the 20 ChargeZone rows were moved on 28 December 2026 (ran once, keep as an example for the next ones: new numbers in M, T and H)
import re,json
B='base.html';s=open(B,encoding='utf8').read()
fix={l.split()[0]:tuple(map(float,l.split()[1].split(','))) for l in open('data/fix_cz.txt') if l.strip() and l[0]!='#'}
# id: km change, extra km as the road is named, extra km the other way   (measured 28 Dec 2026, own_legs_e.json and town_measure.js)
M={'cmReNyr':(2.1,.8,2.7),'cr67POW':(-3.8,0,1.9),'c2NvDlJ':(2,0,.1),'c3V58QQ':(-.8,6.8,7.1),'c2vWVWO':(-1.6,0,4.3),'c2vWVWO-k':(.7,5.1,8.1),'c2vWVWO-m':(0,23.3,23.5),
 'c5DlVZ8':(.7,6.4,.3),'c5VcR7n':(3,2.4,0),'c45iEdM':(3.8,0,2.7),'c5DN68Y':(-5.1,3.6,.2),'c53AOd3':(-3.3,0,4.6),'c3X4f4S':(0,4,0),'c1a2JCZ':(-3.3,3.5,.3),'c30NuCI':(.2,0,3.3),
 'c2MlV91':(2.4,.2,.2),'c47gvma':(1.8,1.6,0),'c54IDVy':(-1.6,7.6,0),'c4sXFNA':(3.7,0,5.4),'c4bBIJg':(-4.9,.3,2.4),'c1FLG2N':(-14.9,1.3,0)}
SEEN={'c4sXFNA':'22 Dec 2026'}
num=lambda x:('%.1f'%x).rstrip('0').rstrip('.')
lines=s.split('\n');i0=next(i for i,l in enumerate(lines) if l.startswith('const REAL=['));i1=next(i for i,l in enumerate(lines) if i>i0 and l.startswith('const REALROADS='))
row=re.compile(r"^ \['([^']+)',.*?,(\d+(?:\.\d+)?),(-?[\d.]+),(-?[\d.]+),'((?:[^'\\]|\\.)*)','(\w)','([^']+)'\],?$")
site=json.load(open('data/site.json'));done=set();new=[];moved=[]
for i in range(i0,i1):
    l=lines[i];m=re.match(r"^ \['([^']+)',",l)
    if not m or (m.group(1) not in M and m.group(1)!='c3cpjzg'): new.append(l);continue
    id=m.group(1);r=row.match(l);assert r,l
    if id=='c3cpjzg': done.add(id);continue      # not on the Indore - Bhopal road: it goes to the ordinary list
    d,a,b=M[id];km=round(float(r.group(2))+d,1);p=fix[id[1:].split('-')[0]];q=f"{p[0]:.5f},{p[1]:.5f}";sn=SEEN.get(id,'28 Dec 2026')
    head=l[:r.start(2)];l2=head+f"{num(km)},{num(a)},{num(b)},'{q}','{r.group(6)}','{sn}'],"
    moved.append((km,l2));done.add(id)
    if id=='c3V58QQ': K=l2.replace("'c3V58QQ'","'c3V58QQ-k'")
    c=id.split('-')[0]
    site[c].update(q=q,p=[round(p[0],5),round(p[1],5)],seen=sn)
assert done==set(M)|{'c3cpjzg'},(set(M)|{'c3cpjzg'})-done
# the end of Sambalpur > Kharagpur: the same station lies right on the bypass for whoever comes from there
K,n=re.subn(r",26750\.3,6\.8,7\.1,",",30295.6,0.4,3.2,",K);assert n==1
moved.append((30295.6,K))
# put every moved row back in the order of the km
kmof=lambda l:(lambda r:float(r.group(2)) if r else None)(row.match(l))
for km,l in sorted(moved):
    j=next((j for j,x in enumerate(new) if (kmof(x) or -1)>km),None);assert j,l
    new.insert(j,l)
lines[i0:i1]=new;s='\n'.join(lines)
# driving past a town
T={'cmReNyr':[.8,2.7,43.5,40.7,2.7,.8],'cr67POW':[0,1.9,56.1,53.3,1.9,0],'c2vWVWO':[0,4.9,0,4.9],'c1a2JCZ':[3.5,.3],'c47gvma':[1.6,0],'c4bBIJg':[.3,2.3]}
for id,v in T.items():
    s,n=re.subn(id+r':\["([^"]+)",[^\]]*\]',lambda m:id+':["'+m.group(1)+'",'+','.join(num(x) for x in v)+']',s);assert n==1,(id,n)
# from the parts of Kolkata: km from home, extra km out, extra km home
H={'Barrackpore':{'Kharagpur':(28.2,4.9,0)},'Behala':{'Kharagpur':(16.8,5.4,4.2),'Durgapur':(18.5,2.6,4.9)},'Dum Dum':{'Kharagpur':(23.6,4.9,3)},'Garia':{'Kharagpur':(23.7,5.4,4.2),'Durgapur':(25.3,2.6,4.9)},
 'Howrah':{'Kharagpur':(5.6,4.2,1.6),'Durgapur':(5.3,5.1,8.1),'Malda':(5.2,4.5,7.6)},'Jadavpur':{'Kharagpur':(20.1,5.4,4.2),'Durgapur':(21.6,2.6,4.9)},
 'New Town':{'Kharagpur':(28.2,3.1,0),'Durgapur':(21.1,'',11.9)},'Park Street':{'Kharagpur':(13.4,5.4,4.2),'Durgapur':(14.4,4.9,4.9)},'Salt Lake':{'Kharagpur':(17.8,4.2,0),'Durgapur':(15.4,8,9.6)}}
lines=s.split('\n');n=0
for i,l in enumerate(lines):
    m=re.match(r" '([^',]+), Kolkata':\{",l)
    if not m or 'c2vWVWO' not in l: continue
    for road,(km,a,b) in H[m.group(1)].items():
        g=re.search("'"+road+"':'([^']*)'",l);e=g.group(1).split(' ');k=[j for j,x in enumerate(e) if x.startswith('c2vWVWO')];assert len(k)==1,(m.group(1),road)
        nm=e.pop(k[0]).split(',')[0];f=lambda x:x if x=='' else num(x);new_=f"{nm},{num(km)},{f(a)},{f(b)}"
        j=next((j for j,x in enumerate(e) if float(x.split(',')[1])>km),len(e));e.insert(j,new_);l=l[:g.start(1)]+' '.join(e)+l[g.end(1):];n+=1
    lines[i]=l
s='\n'.join(lines);left=[x for x in re.findall(r"c2vWVWO[-\w]*,[\d.]*,[\d.]*,[\d.]*",s)];print('area entries',n,'in the page',len(left));assert n==len(left)
open(B,'w',encoding='utf8').write(s)
x=site.pop('c3cpjzg');json.dump(site,open('data/site.json','w'),ensure_ascii=False)
c=open('data/cz_a.txt',encoding='utf8').read().rstrip('\n');assert '3cpjzg' not in c
open('data/cz_a.txt','w',encoding='utf8').write(c+'\n3cpjzg 23.1634596,76.15241978 MP Padlya, VinFast, on the Mumbai - Agra highway north of Dewas\n')
