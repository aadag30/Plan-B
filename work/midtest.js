// Trips with stops on the way, on our own highways: every plan is driven again, step by step, with its own sums. usage: node midtest.js page.html seed how-many
const B=require('./load.js')(process.argv[2]);let seed=+process.argv[3]||1,N=+process.argv[4]||150;const rnd=()=>(seed=seed*16807%2147483647)/2147483647,of=l=>l[Math.floor(rnd()*l.length)];
const towns=Object.values(B.PLACES).flat().filter(n=>n!=='Peint'&&n!=='Kaprada'),cars=Object.keys(B.MODELS);let done=0,plans=0,bad=0,none=0,tries=0;const say=(...x)=>{if(bad++<12)console.log('BAD',...x)};
while(done<N&&tries++<N*60){
 const n=rnd()<.3?2:1,P=[of(towns),...Array(n).fill(0).map(()=>of(towns)),of(towns)],k=P.map(B.cityOf);if(k.some((x,i)=>i&&x===k[i-1]))continue;
 let legs;try{legs=P.slice(1).map((x,i)=>B.roadsOf(P[i],x))}catch{continue}if(legs.some(l=>!l.length)||P.slice(1).some((x,i)=>B.looked(P[i],x)))continue;
 const l=P.slice(1,-1).map(x=>({n:x,min:of([0,30,60,240,600]),to:of([0,0,80,100])})),car=of(cars),ver=Math.floor(rnd()*B.MODELS[car].length),age=of(B.agesOf(car,ver).concat(0).slice(0,3)),o={from:P[0],to:P.at(-1),spec:B.specOf(car,ver,age),ppl:of([1,2,4]),bag:30,soc:of([60,80,90,100]),end:20,start:of([300,420,900,1300]),brk:of([0,0,1,2]),ngt:of([0,0,20,21,22]),mor:of([5,7,9]),bed:of([0,1])};if(process.argv[5]==='plain')o.brk=o.ngt=0;
 B.setMid({a:o.from,b:o.to,l});done++;const R=B.roadsOf(o.from,o.to);
 if(!R.length){say('no road',P.join('>'));continue}
 const want=legs.reduce((t,x)=>t+x[0].time(x[0].D),0),km=legs.reduce((t,x)=>t+x[0].D,0);if(Math.abs(R[0].time(R[0].D)-want)>1||Math.abs(R[0].D-km)>.01)say('road',P.join('>'),R[0].D,km);
 for(const r of R){if(r.rest.length!==l.length||r.rest.some((x,i)=>x.n!==l[i].n))say('stops',P.join('>'));if(r.chargers.some((c,i)=>i&&c.d<=r.chargers[i-1].d))say('order',P.join('>'));if(new Set(r.chargers.map(c=>c.id.split('-')[0])).size!==r.chargers.length)say('twice',P.join('>'))}
 const all=B.allPlans(o);if(!all.length){none++;continue}
 for(const p of all){plans++;const r=R[p.road],u=B.useOf(o),lift=(800+16*o.spec.kwh+70*o.ppl+o.bag)*9.8/3.6e6/.85/o.spec.kwh*100,use=(a,b)=>(b-a)*u+(r.up(b)-r.up(a))*lift;
  // Everything on the road, in order: the chargers and the places where you stay
  const q=[...p.r.items.map(i=>({d:i.d,x:i.c.x||0,arr:i.arr,dep:i.dep,at:i.at,min:10+i.min+(i.hold||0),eat:i.eat})),...p.r.stays.map(s=>({d:s.d,x:0,arr:s.arr,dep:s.dep,at:s.at,min:s.min,stay:1,to:s.to,k:s.k,n:s.n}))].sort((a,b)=>a.d-b.d||(Math.abs(a.at-b.at)<.01?0:a.at-b.at)); // two at the same place and time stay in the page's order
  let d=0,soc=o.soc,t=0,x=0,wheel=0,fed=[],name=[P.join('>'),car,'brk',o.brk,'ngt',o.ngt,o.mor,'bed',o.bed,'start',o.start,p.goal,p.road].join(' ');const dark=c=>c%1440>=o.ngt*60||c%1440<o.mor*60;
  if(p.r.stays.filter(s=>s.n).length!==l.length)say('stays',name);
  for(const s of [...q,{d:r.D,x:0,arr:p.r.arr,at:p.r.t,end:1}]){const a=soc-use(d,s.d)-(x+s.x)/2*u;if(s.arr>a+.6||s.arr<a-2.6)say('battery',name,'km',s.d,'page',s.arr,'here',a.toFixed(1));if(a<2)say('empty',name,s.d,a);
   const m=B.driveMin(r,d,s.d,o.start+t)+(x+s.x)/2*1.5;if(Math.abs(t+m-s.at)>(o.brk||o.ngt?2.5:1.6))say('clock',name,'km',s.d,s.at,t+m);
   // No more than 2 h 50 min at the wheel without a break, and none in the night, apart from the last hour and a night in which you left yourself
   wheel+=m;if(o.brk&&wheel>182)say('no break',name,'km',s.d,wheel);const c0=o.start+t,c1=o.start+s.at;if(o.ngt&&!(dark(o.start)&&c0-o.start<=(o.mor*60-o.start%1440+1440)%1440))for(let c=c0+2;c<c1-15;c+=3)if(dark(c)&&![p.r.t,...p.r.stays.filter(s=>s.n).map(s=>s.at)].some(e=>o.start+e>=c-2&&o.start+e-c<=80)){say('drives at night',name,'km',s.d,c%1440/60);if(process.env.SHOW)console.log(q.filter(z=>Math.abs(z.d-s.d)<400).map(z=>z.d+' '+(z.k||z.n||'charge')+' '+((o.start+z.at)%1440/60).toFixed(2)+' '+Math.round(z.min)).join(' | '),JSON.stringify({...o,spec:0}));break}
   if((s.min||0)>9)wheel=0;if(s.k==='lunch'||s.k==='dinner')fed.push([s.k,c1]);if(s.eat){fed.push([s.eat,c1]);const h=c1%1440,z=h+s.min;if(s.eat==='lunch'?z<720||h>900:z<1170||h>1320)say('odd time to eat',name,s.eat,h/60)}if(s.k==='night'&&Math.abs((c1+s.min)%1440-o.mor*60)>1)say('morning',name,(c1+s.min)%1440/60);t=s.at+(s.min||0);
   if(s.stay&&s.to&&s.dep!==Math.max(s.arr,s.to))say('charge',name,s);if(s.stay&&!s.to&&s.dep!==s.arr)say('no charge',name,s);
   // A stay without charging doesn't start a new count of the battery
   if(s.stay&&!s.to){soc=soc-use(d,s.d)-x/2*u;x=0}else{soc=s.dep;x=s.x}d=s.d}
  if(new Set(fed.map(([k,c])=>k+((c-180)/1440|0))).size!==fed.length)say('ate twice',name,JSON.stringify(fed));for(const [k,c] of fed){const h=c%1440/60;if(k==='lunch'?h>15.1:h>22.1)say('too late to eat',name,k,h)}
  if(o.brk<2&&fed.length)say('ate unasked',name);if(o.brk>1&&!o.ngt)for(let day=0;day<4;day++)for(const [k,a,b] of [['lunch',700,900],['dinner',1150,1320]])if(o.start<a+day*1440&&o.start+p.r.t>b+day*1440+5&&!l.some(x=>x.min>29)&&!fed.some(([q,c])=>q===k&&(c-0)/1440>=day&&(c-0)/1440<day+1))say('no '+k,name,day,JSON.stringify(fed));
  if(p.r.arr<o.end)say('arrives with too little',name,p.r.arr);if(Math.abs(p.r.cost-p.r.items.reduce((a,i)=>a+i.rs,0)-r.toll)>.01)say('cost',name)}
 B.setMid(null);
}
if(process.argv[5]!=='plain')console.log('with breaks and nights');console.log(`trips ${done}, plans ${plans}, without a plan ${none}, bad ${bad}`);process.exit(bad?1:0);
