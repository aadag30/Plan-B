// What new car figures do to the plans: the same trips on the same page, with the figures of the old and the new build.  usage: node tools/cars_effect.js old.html new.html [every n-th trip]
const load=require('../load.js'),A=load(process.argv[2]),B=load(process.argv[3]),step=+process.argv[4]||900;
const P=[...Object.values(B.PLACES).flat(),...Object.keys(B.PART)],pairs=[];let k=0;
for(const a of P)for(const b of P)if(B.cityOf(a)!==B.cityOf(b)&&k++%step===0&&B.roadsOf(a,b).length)pairs.push([a,b]);
const run=(a,b,spec)=>{const c=B.choices(B.allPlans({from:a,to:b,soc:90,end:20,ppl:2,bag:30,start:420,lim:0,bud:0,spec}),0,0)[0];return c?{n:c.n,t:c.t,bad:c.r.items.some(i=>!(i.arr>=0&&i.dep<=100))}:null};
console.log(pairs.length+' trips each. Car | range km | speed kW | not possible | stops | minutes');let same=0,odd=0;
for(const [m,v] of Object.entries(B.MODELS))v.forEach((x,i)=>{const o=A.MODELS[m][i];if(o[0]!==x[0]||o[1]!==x[1])console.log('OTHER VERSION',m,o[0],x[0]);
 if(o[2]===x[2]&&o[3]===x[3]){same++;return}
 const r=[0,0].map(()=>({no:0,n:0,t:0}));let c=0;
 for(const [a,b] of pairs){const p=run(a,b,A.specOf(m,i,0)),q=run(a,b,B.specOf(m,i,0));odd+=!!(q&&q.bad);r[0].no+=!p;r[1].no+=!q;if(p&&q){c++;r[0].n+=p.n;r[1].n+=q.n;r[0].t+=p.t;r[1].t+=q.t}}
 const f=(g,d)=>r.map(z=>(z[g]/(g==='no'?1:c)).toFixed(d)).join(' -> ');console.log([m+' '+x[0],o[2]+' -> '+x[2],o[3]+' -> '+x[3],f('no',0),f('n',2),f('t',0)].join(' | '))});
console.log('versions with the same figures: '+same+', odd stops: '+odd);
