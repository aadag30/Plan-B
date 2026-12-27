# The table for the last message, from the newest results in data/roads/all.json. One row a route: a car with a 45 kWh battery (Nexon EV) and one with 24 kWh (Tiago EV), 90% to 20%
import json,re,collections,sys
A={1:'Coastal Karnataka and Kerala',2:'Rest of the south',3:'Maharashtra, Goa, Gujarat',4:'Rajasthan and the centre',5:'North',6:'East',7:'Northeast',8:'Trips that had no plan before',9:'Known gaps',10:'More hill roads'}
W={'yes':'possible','risk':'risky','NO':'not possible'}
rows=collections.defaultdict(list);tot=collections.Counter();gap=[]
for l in json.load(open('data/roads/all.json'))['lines']:
    if 'ERROR' in l: print('ERROR',l);continue
    p=l.split(' | ');m=re.match(r'(\d+) (.*?) (?:\d+km c|OWN)',p[0]);ar,name=int(m[1]),m[2]
    r={x[:2]:re.match(r'..(yes|risk|NO)',x)[1] for x in p[1:]};g={x[:2]:int(re.search(r' g(\d+)',x)[1]) if ' g' in x else int(re.search(r'NO (\d+)km',x)[1]) if re.search(r'NO (\d+)km',x) else 0 for x in p[1:]}
    f=lambda c:W[r[c+'>']] if r[c+'>']==r[c+'<'] else f"{W[r[c+'>']]}, back: {W[r[c+'<']]}"
    if ar<9: tot[('N',r['N>'])]+=1;tot[('T',r['T>'])]+=1
    n=name.replace('Goa (Panaji)','Panaji').replace('Wayanad (Kalpetta)','Kalpetta');n=n if n.count('-')<1 else n.replace('-',' – ')
    rows[ar].append((n,f('N'),f('T'),g));gap.append((max(min(g['N>'],g['T>']),min(g['N<'],g['T<'])),n,g))
for a in sorted(rows):
    if a>=9 and '-all' not in sys.argv: continue
    print(f'\n**{A[a]}**\n\n| Route | Nexon EV | Tiago EV |\n|---|---|---|')
    for n,x,y,g in rows[a]: print(f'| {n} | {x} | {y} |')
print('\nway out:',dict(tot));print('\nlongest stretch without a charger on the best road, both ways:');[print(g,n,x) for g,n,x in sorted(gap,reverse=True) if g>=90]
