import re,json,glob,subprocess
K='/home/claude/build'
rows=json.loads(subprocess.run(['node','-e',"const B=require('"+K+"/load.js')('"+K+"/base.html');console.log(JSON.stringify(B.REAL))"],capture_output=True,text=True).stdout)
print(len(rows),'rows on the site')
known={}
for r in rows:
    i=r['id'].split('-')[0]
    if i[0]=='h' and i[1:].isdigit(): known[int(i[1:])]=('site',r['name'],r['q'])
print('HP pumps on site',len(known))
notes=[]
for f in sorted(glob.glob(K+'/notes/hp*_notes.txt')):
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        p=l.lstrip('#').split('|')
        if not p[0].startswith('HP '): continue
        if len(p)>=6 and re.search(r'\d',p[5]):
            for n in re.findall(r'\d+',p[5]):
                notes.append((int(n),l))
dup=0
for n,l in notes:
    if n not in known: known[n]=('note',l.split('|')[0],l)
print('row numbers seen',len(known))
json.dump({str(k):v for k,v in known.items()},open('/home/claude/plan-b/work/data/hp_known.json','w'),ensure_ascii=False)
def rng(a):
    a=sorted(a);o=[];s=p=a[0]
    for x in a[1:]:
        if x!=p+1:o.append((s,p));s=x
        p=x
    o.append((s,p));return ' '.join(f'{a}-{b}' if a!=b else str(a) for a,b in o)
miss=[n for n in range(1,420) if n not in known]
print('not seen 1-419:',rng(miss))
print('max',max(known))
un=[(n,v) for n,v in known.items() if v[0]=='note']
print('in notes, not on site as own id',len(un))
print([ (n,v[2][:90]) for n,v in un[:6]])
