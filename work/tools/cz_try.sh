# Tries the merge on a copy, without touching the real files: which of the new ChargeZone stations are new, doubles, or push out one of BEE's. sh tools/cz_try.sh
set -e
rm -rf /tmp/dry; mkdir -p /tmp/dry/work; cd /home/claude/plan-b/work; cp -r data tools /tmp/dry/work/
grep -rl "/home/claude/plan-b/work" /tmp/dry/work/tools/*.py | xargs sed -i 's#/home/claude/plan-b/work#/tmp/dry/work#g'
cd /tmp/dry/work; python3 tools/merge.py | grep -E "wrong state|cannot read|outside India"; python3 tools/chk_jio.py 'cz_*.txt' > /tmp/dry/chk.txt
python3 - <<'P'
import json,re,math
D='/tmp/dry/work/data/';a={e['id']:e for e in json.load(open('/home/claude/plan-b/work/data/merged.json'))};b={e['id']:e for e in json.load(open(D+'merged.json'))}
km=lambda a,b:math.hypot((b[1]-a[1])*math.cos(math.radians((a[0]+b[0])/2)),b[0]-a[0])*111.19
T=[l for l in open(D+'cz_a.txt',encoding='utf8')];i=T.index('# read on 29 Oct 2026\n');late={'c'+l.split()[0] for l in T[i:] if l[0]!='#'}
new=[i for i in b if i not in a];gone=[i for i in a if i not in b];L=[x for x in json.load(open(D+'merged_away.json')) if x[0] in late]
print('read since 28 December',len(late),'| new',len(new),'| on the site already',len(L),'| pushed out',[(i,a[i]['name'],a[i]['co']) for i in gone])
S=json.load(open(D+'site.json'));A=[(i,e['name'],e['co'],e['p']) for i,e in b.items()]+[(i,v['name'],v['co'],v['p']) for i,v in S.items() if v['p']]
for i in new:
    e=b[i];n=[(round(km(e['p'],x[3]),2),*x[:3]) for x in A if x[0]!=i and km(e['p'],x[3])<=.15]
    if n: print('  close to another one:',i,e['name'],'|',e['area'],n)
for l in open('/tmp/dry/chk.txt',encoding='utf8'):
    if 'c'+l.split()[0] in late: print('  address?',l.strip()[:170])
P
