# Puts exact spots and measured distances into base.html and site.json.  usage: node tools/town_measure.js rows x id,id > out.txt; python3 tools/move_rows.py out.txt
# Each number was measured at the old spot too. Where that gives the old number back, the new one is taken as it is. Where not, the old number changes by the difference (never the smaller one for driving past a town).
import re,json,sys
fix={'c'+l.split()[0]:tuple(map(float,l.split()[1].split(','))) for l in open('data/fix_cz.txt') if l.strip() and l[0]!='#'}
SEEN={'c4UA1Tl':'29 Oct 2026'};num=lambda x:('%.1f'%x).rstrip('0').rstrip('.')
def new(was,old,ex,home):
    ex=max(0,ex);o=max(0,old)
    if was is None or was==99: return (ex if old>12 and ex<=12 else None) if home else was
    if abs(o-was)<=.7 or was==2 and o<2.7: return ex
    d=max(0,was+ex-o);return d if home or ex>12 else max(d,ex)
T={};H={};R={}
for l in open(sys.argv[1]):
    m=re.match(r'(\S+) (.*) was (\S*) \| old spot (\S+) \| exact (\S+) \| base \S+ \| at (\S+) -> (\S+)',l)
    if not m: continue
    id,w,was=m[1],m[2],float(m[3]) if m[3] else None;old,ex,a,b=map(float,m.groups()[3:])
    if w.startswith('past '): T.setdefault(id,[]).append(new(was,old,ex,0))
    elif w.startswith('ROW '): _,rid,road,way=w.split(' ',3) if w.count(' ')<4 else (0,w.split()[1],0,0);way=re.search(r' ([sn]) \(at',w)[1];r=R.setdefault(rid,{'d':[]});r[way]=new(was,old,ex,0);r['d'].append((b-a)*(1 if way=='s' else -1))
    else:
        ar,_,rest=w.partition(' - ');road=re.sub(r' (out .*|home)$','',rest);h=H.setdefault((id,ar,road),{})
        if ' home' in rest: h['n']=new(was,old,ex,1)
        else: h['s']=new(was,old,ex,1);h['d']=b-a
s=open('base.html',encoding='utf8').read();L=s.split('\n');site=json.load(open('data/site.json'))
i0=next(i for i,l in enumerate(L) if l.startswith('const REAL=['));i1=next(i for i,l in enumerate(L) if i>i0 and l.startswith('const REALROADS='))
row=re.compile(r"^ \['([^']+)',.*?,(\d+(?:\.\d+)?),(-?[\d.]+),(-?[\d.]+),'((?:[^'\\]|\\.)*)','(\w)','([^']+)'\],?$");keep=[];mv=[]
for l in L[i0:i1]:
    m=row.match(l)
    if not m or m[1] not in R: keep.append(l);continue
    r=R[m[1]];c=m[1].split('-')[0];p=fix[c];q='%.5f,%.5f'%p;sn=SEEN.get(c,'28 Dec 2026');km=float(m[2])+sum(r['d'])/2
    # not past either end of its road
    base=float(m[2]);km=round(km if int(km)==int(base) or abs(km-base)>.25 else base,1)
    mv.append((km,l[:m.start(2)]+f"{num(km)},{num(r['s'])},{num(r['n'])},'{q}','{m[6]}','{sn}'],"));site[c].update(q=q,p=[round(x,5) for x in p],seen=sn)
    print(m[1],m[2],m[3],m[4],'->',num(km),num(r['s']),num(r['n']))
assert len(mv)==len(R)
for km,l in sorted(mv):
    j=next(j for j,x in enumerate(keep) if row.match(x) and float(row.match(x)[2])>km);keep.insert(j,l)
L[i0:i1]=keep
for (id,ar,road),h in H.items():
    i=next(i for i,l in enumerate(L) if l.startswith(f" '{ar}':"+'{'));g=re.search("'"+road+"':'([^']*)'",L[i]);e=g[1].split(' ');k=next(j for j,x in enumerate(e) if x.startswith(id));o=e.pop(k);n,km,*_=o.split(',')
    if h['s'] is not None or h['n'] is not None:
        v=[x if x is not None and x<=12 else None for x in (h['s'],h['n'])];km=round(max(.3,float(km)+h['d']),1)
        if any(x is not None for x in v): e.insert(next((j for j,x in enumerate(e) if float(x.split(',')[1])>km),len(e)),','.join([n,num(km)]+['' if x is None else num(x) for x in v]))
    print('HOME',ar,road,o,'->',next((x for x in e if x.startswith(id)),'gone'));L[i]=L[i][:g.start(1)]+' '.join(e)+L[i][g.end(1):]
s='\n'.join(L)
for id,v in T.items():
    a=re.search(id+r':\["[^"]+",([^\]]*)\]',s);s=s[:a.start(1)]+','.join(num(x) for x in v)+s[a.end(1):];print('TURN',id,a[1],'->',','.join(num(x) for x in v))
open('base.html','w',encoding='utf8').write(s);json.dump(site,open('data/site.json','w'),ensure_ascii=False)
