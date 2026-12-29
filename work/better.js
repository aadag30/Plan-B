// Trips on our own highways, with the live page and with a new build: the roads must be the same, and no trip may get worse.  usage: node better.js out/index.html [every n-th trip] [live index.html]
const load=require('./load.js'),A=load(process.argv[4]||'/home/claude/plan-b-main/_live/index.html'),B=load(process.argv[2]),step=+process.argv[3]||9;
const P=[...Object.values(A.PLACES).flat(),...Object.keys(A.PART)],cars=[['Tata Nexon EV',0,1],['Tata Tiago EV',0,1],['Mahindra XEV 9e',0,0]];
const risk=(X,all)=>{const p=X.choices(all,0,0)[0];return p?p.r.items.reduce((t,i)=>t+(i.safe?0:i.one?1:2),0):99};
let k=0,n=0,roads=0,same=0,safer=0,riskier=[],quicker=0,slower=[],tA=0,tB=0,sA=0,sB=0,no=[0,0],safe=[0,0],gov=0,stops=0,bad=[],tot=0;
for(const a of P)for(const b of P)if(A.cityOf(a)!==A.cityOf(b)&&k++%step===0){
 const ra=A.roadsOf(a,b),rb=B.roadsOf(a,b);if(!ra.length&&!rb.length)continue;
 if(JSON.stringify(ra.map(r=>[Math.round(r.D),r.via]))!==JSON.stringify(rb.map(r=>[Math.round(r.D),r.via]))){roads++;bad.push(['other roads',a,b]);continue}
 const [m,v,age]=cars[Math.floor(k/step)%3],q={from:a,to:b,soc:90,end:20,ppl:2,bag:30,start:420,lim:0,bud:0,spec:A.specOf(m,v,age)},x=A.allPlans({...q}),y=B.allPlans({...q}),ka=risk(A,x),kb=risk(B,y);n++;
 for(const p of y)for(const i of p.r.items)if(!(i.arr>=0&&i.dep<=100&&i.d>0&&i.c.x<=12))bad.push(['odd stop',a,b,m,i.c.id,i.d,i.arr,i.dep]);
 no[0]+=ka===99;no[1]+=kb===99;safe[0]+=!ka;safe[1]+=!kb;const pa=A.choices(x,0,0)[0],pb=B.choices(y,0,0)[0];if(pb)for(const i of pb.r.items){stops++;gov+=i.c.src==='b'}
 if(kb<ka)safer++;else if(kb>ka)riskier.push([a,b,m,ka,kb,pa&&Math.round(pa.t),pb&&Math.round(pb.t),pb&&pb.r.items.map(i=>i.c.id+(i.safe?'':'!')).join(' ')]);else same++;
 if(!ka&&!kb){tot++;tA+=pa.t;tB+=pb.t;sA+=pa.n;sB+=pb.n;const d=pb.t-pa.t;if(d<-5)quicker++;else if(d>10)slower.push([a,b,m,Math.round(pa.t),Math.round(pb.t),pa.r.items.map(i=>i.c.id).join(' '),pb.r.items.map(i=>i.c.id).join(' ')])}}
console.log({trips:n,otherRoads:roads,saferNow:safer,sameSafety:same,riskier:riskier.length,backupsAtEveryStop:safe,notPossible:no,quickerBy5:quicker,slowerBy10:slower.length,minutes:[Math.round(tA/tot),Math.round(tB/tot)],stops:[+(sA/tot).toFixed(2),+(sB/tot).toFixed(2)],fromGovernmentList:Math.round(gov/stops*100)+'%'});
bad.slice(0,8).forEach(x=>console.log('BAD',x.join(' | ')));riskier.slice(0,12).forEach(x=>console.log('riskier',x.join(' | ')));slower.sort((p,q)=>q[4]-q[3]-p[4]+p[3]).slice(0,8).forEach(x=>console.log('slower',x.join(' | ')));
process.exit(roads||bad.length?1:0);
