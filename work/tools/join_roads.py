# Puts the answers of probe4.py (data/roads/part_*.json, in the order of run/probe_ids.json) into data/roads/all.json and deletes the parts. A route with an error keeps its old line
import json,glob,os,re
T=json.load(open('data/roads/all.json'));ids=json.load(open('run/probe_ids.json'));L=[]
fs=sorted(glob.glob('data/roads/part_*.json'),key=lambda f:int(re.search(r'part_(\d+)',f)[1]))
for f in fs:
    d=json.load(open(f));L+=d['lines'];T['raw'].update(d['raw']);T['made']=d['made']
assert len(L)==len(ids),(len(L),len(ids))
for i,l in zip(ids,L):
    a,b=(re.match(r'\d+ (.*?) (?:\d+km c|OWN|ERROR)',x)[1] for x in (T['lines'][i],l));assert a==b,(a,b)
    if 'ERROR' in l: print('kept the old one:',l);continue
    T['lines'][i]=l
json.dump(T,open('data/roads/all.json','w'),ensure_ascii=False)
for f in fs: os.remove(f)
print(len(L),'routes put in')
