// Trips with stops on the way, on our own highways: every plan is driven again, step by step, with its own sums. usage: node midtest.js page.html seed how-many
const B=require('./load.js')(process.argv[2]);let seed=+process.argv[3]||1,N=+process.argv[4]||150;const rnd=()=>(seed=seed*16807%2147483647)/2147483647,of=l=>l[Math.floor(rnd()*l.length)];
const towns=Object.values(B.PLACES).flat().filter(n=>n!=='Peint'&&n!=='Kaprada'),cars=Object.keys(B.MODELS);let done=0,plans=0,bad=0,none=0,tries=0;const say=(...x)=>{if(bad++<12)console.log('BAD',...x)};
while(done<N&&tries++<N*60){
 const n=rnd()<.3?2:1,P=[of(towns),...Array(n).fill(0).map(()=>of(towns)),of(towns)],k=P.map(B.cityOf);if(k.some((x,i)=>i&&x===k[i-1]))continue;
 let legs;try{legs=P.slice(1).map((x,i)=>B.roadsOf(P[i],x))}catch{continue}if(legs.some(l=>!l.length)||P.slice(1).some((x,i)=>B.looked(P[i],x)))continue;
 const l=P.slice(1,-1).map(x=>({n:x,min:of([0,30,60,240,600]),to:of([0,0,80,100])})),car=of(cars),ver=Math.floor(rnd()*B.MODELS[car].length),age=of(B.agesOf(car,ver).concat(0).slice(0,3)),o={from:P[0],to:P.at(-1),spec:B.specOf(car,ver,age),ppl:of([1,2,4]),bag:30,soc:of([60,80,90,100]),end:20,start:of([300,420,900,1300])};
 B.setMid({a:o.from,b:o.to,l});done++;const R=B.roadsOf(o.from,o.to);
 if(!R.length){say('no road',P.join('>'));continue}
 const want=legs.reduce((t,x)=>t+x[0].time(x[0].D),0),km=legs.reduce((t,x)=>t+x[0].D,0);if(Math.abs(R[0].time(R[0].D)-want)>1||Math.abs(R[0].D-km)>.01)say('road',P.join('>'),R[0].D,km);
 for(const r of R){if(r.rest.length!==l.length||r.rest.some((x,i)=>x.n!==l[i].n))say('stops',P.join('>'));if(r.chargers.some((c,i)=>i&&c.d<=r.chargers[i-1].d))say('order',P.join('>'));if(new Set(r.chargers.map(c=>c.id.split('-')[0])).size!==r.chargers.length)say('twice',P.join('>'))}
 const all=B.allPlans(o);if(!all.length){none++;continue}
 for(const p of all){plans++;const r=R[p.road],u=B.useOf(o),lift=(800+16*o.spec.kwh+70*o.ppl+o.bag)*9.8/3.6e6/.85/o.spec.kwh*100,use=(a,b)=>(b-a)*u+(r.up(b)-r.up(a))*lift;
  // Everything on the road, in order: the chargers and the places where you stay
  const q=[...p.r.items.map(i=>({d:i.d,x:i.c.x||0,arr:i.arr,dep:i.dep,at:i.at,min:10+i.min})),...p.r.stays.map(s=>({d:s.d,x:0,arr:s.arr,dep:s.dep,at:s.at,min:s.min,stay:1,to:s.to}))].sort((a,b)=>a.d-b.d||a.at-b.at);
  let d=0,soc=o.soc,t=0,x=0,name=P.join('>')+' '+car;
  if(p.r.stays.length!==l.length)say('stays',name);
  for(const s of [...q,{d:r.D,x:0,arr:p.r.arr,at:p.r.t,end:1}]){const a=soc-use(d,s.d)-(x+s.x)/2*u;if(s.arr>a+.6||s.arr<a-2.6)say('battery',name,'km',s.d,'page',s.arr,'here',a.toFixed(1));if(a<2)say('empty',name,s.d,a);
   const m=B.driveMin(r,d,s.d,o.start+t)+(x+s.x)/2*1.5;if(Math.abs(t+m-s.at)>1.6)say('clock',name,'km',s.d,s.at,t+m);t=s.at+(s.min||0);
   if(s.stay&&s.to&&s.dep!==Math.max(s.arr,s.to))say('charge',name,s);if(s.stay&&!s.to&&s.dep!==s.arr)say('no charge',name,s);
   // A stay without charging doesn't start a new count of the battery
   if(s.stay&&!s.to){soc=soc-use(d,s.d)-x/2*u;x=0}else{soc=s.dep;x=s.x}d=s.d}
  if(p.r.arr<o.end)say('arrives with too little',name,p.r.arr);if(Math.abs(p.r.cost-p.r.items.reduce((a,i)=>a+i.rs,0)-r.toll)>.01)say('cost',name)}
 B.setMid(null);
}
console.log(`trips ${done}, plans ${plans}, without a plan ${none}, bad ${bad}`);process.exit(bad?1:0);
