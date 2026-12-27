// Plans the listed routes again on the roads we already looked up (data/roads/*.json), without asking the route service. usage: node offline.js out/test.html [words to match] [-v]
const fs=require('fs'),B=require('./load.js')(process.argv[2]),want=(process.argv[3]||'').replace('-v',''),verb=process.argv.includes('-v');
const {execSync}=require('child_process'),[R,SP]=JSON.parse(execSync('python3 -c "import json;from routes import R,SPOTS;print(json.dumps([R,SPOTS]))"').toString());
for(const n in SP)if(!B.WHERE[n]||!B.STATE[n]){B.SPOT[n]=SP[n];B.STATE[n]??='India'}
// the towns are in the part of the page that isn't loaded here
{const m=fs.readFileSync(process.argv[2],'utf8').match(/const TOWNLIST=Object\.entries\((\{.*?\})\)\.flatMap/);if(m)B.setTowns(Object.entries(JSON.parse(m[1])).flatMap(([s,l])=>l.split(';').map((x,r)=>{const [n,a,b]=x.split('|');return {n,s,r,p:[+a,+b]}})))}
const raw={};for(const f of fs.readdirSync('data/roads').sort())if(f.endsWith('.json'))Object.assign(raw,JSON.parse(fs.readFileSync('data/roads/'+f)).raw);
const CARS=[['N','Tata Nexon EV',0],['T','Tata Tiago EV',0]],out=[];let ms=0;
for(const [ar,a,mid,b] of R){const head=ar+' '+[a,...mid,b].join('-');if(want&&!head.includes(want))continue;const k=a+'>'+b,z=b+'>'+a;
 if(raw[k]&&raw[k][0]?.s){const rs=raw[k].map((r,i)=>{const L=B.line(r.s);return {L,km:r.km,at:B.walk(L,r.km),steps:r.t,h:r.h||undefined,known:{...r.k},m:1,keep:1}});
  B.store(a,b,rs.map(g=>B.shape(g,a,b,g.known)));B.cache[z]=B.cache[z].map((R,i)=>{Object.assign(R.g.known,raw[z]?.[i]?.k||{});return B.shape(R.g,b,a,R.g.known)})}
 const line=[];for(const [x,y] of [[a,b],[b,a]])for(const [c,m,v] of CARS){const q={from:x,to:y,soc:90,end:20,ppl:2,bag:30,start:420,lim:0,bud:0,spec:B.specOf(m,v,1)};const t0=Date.now(),all=B.allPlans(q),o=B.choices(all,0,0);ms+=Date.now()-t0;const w=c+(x===a?'>':'<');
  if(o.length){const p=o[0];q.road=p.road;q.goal=p.goal;const V=B.verdict(q,p.r,o);line.push(w+V.k+' '+p.n+'st '+p.r.items.map(i=>i.arr+(i.safe?'':'!')).join(',')+' g'+Math.round(B.gaps(B.routeOf(x,y,p.road))));
   if(verb)console.log(w,x,'to',y,p.r.D+' km',(p.t/60).toFixed(1)+' h, Rs',Math.round(p.cost),'via',p.r.by.join(', '),'\n   ',V.h+'.',V.t,'\n   '+p.r.items.map(i=>`${Math.round(i.d)} km ${i.c.name}, ${i.c.area} [${i.c.co} ${i.c.kw}kW x${i.c.x}${i.c.est?' est':''}] ${i.arr}>${i.dep}${i.safe?'':'!'}`).join('\n    '))}
  else{const V=B.whyNot(q);line.push(w+'NO '+(V.cuts?V.cuts.map(k=>k.km+'km@'+Math.round(k.a.d)).join(','):V.h.slice(13)));if(verb)console.log(w,x,'to',y,V.h+'.',V.t)}}
 out.push(head+' | '+line.join(' | '))}
if(!verb)console.log(out.join('\n'));console.log('planning took',ms,'ms for',out.length*4,'trips');
