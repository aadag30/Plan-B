# Plans the listed routes again in the browser, starting from the roads we already saved (data/roads/*.json). Only chargers that weren't measured yet are looked up, so it asks the route service little.
# usage: python3 probe3.py [first] [last]  -> run/probe.html and run/chargers.js. After FINISHED: screenshot (png, 500 x 600) -> python3 tools/unclip.py <picture> data/roads/all.json
import json,sys,glob,re,shutil,subprocess
from routes import R,SPOTS
a=int(sys.argv[1]) if len(sys.argv)>1 else 0;z=int(sys.argv[2]) if len(sys.argv)>2 else len(R)
raw={}
for f in sorted(glob.glob('data/roads/*.json')): raw.update(json.load(open(f))['raw'])
subprocess.run([sys.executable,'probe2.py',str(a),str(z)],check=True)
s=open('run/probe.html',encoding='utf8').read()
want={k for _,x,_,y in R[a:z] for k in (x+'>'+y,y+'>'+x)}
saved={k:v for k,v in raw.items() if k in want}
old="const t0=Date.now();\n  if(mid.length){";assert s.count(old)==1
new="""const t0=Date.now(),s0=SAVED[a+'>'+b],s1=SAVED[b+'>'+a];
  if(s0?.[0]?.s){const rs=s0.map(r=>{const L=B.line(r.s);return {L,km:r.km,at:B.walk(L,r.km),steps:r.t,h:r.h||undefined,known:{...r.k},m:1,keep:1}});
   B.store(a,b,rs.map(g=>B.shape(g,a,b,g.known)));B.cache[b+'>'+a]=B.cache[b+'>'+a].map((R,i)=>{R.g.m=1;Object.assign(R.g.known,s1?.[i]?.k||{});return B.shape(R.g,b,a,R.g.known)})}
  else if(mid.length){"""
s=s.replace(old,new)
s=s.replace("{const L=[[","{const SAVED="+json.dumps(saved,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+";const L=[[",1);assert 'const SAVED=' in s
open('run/probe.html','w',encoding='utf8').write(s);shutil.copy('out/chargers.js','run/chargers.js');print('run/probe.html',len(s),'saved roads for',len(saved),'directions')
