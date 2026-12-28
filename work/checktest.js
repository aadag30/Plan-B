// "Check before you leave" on many trips: mark one stop as down and the others as fine, plan again, take it all back.  usage: node checktest.js out/index.html [every n-th trip]
// The marked charger must be gone everywhere, the new plan must be sound, the checked stops should stay, and after taking it back the plan must be the old one
const B=require('./load.js')(process.argv[2]),step=+process.argv[3]||47,id=c=>c.id.split('-')[0];
const P=[...Object.values(B.PLACES).flat(),...Object.keys(B.PART)],cars=[['Tata Nexon EV',0,1],['Tata Tiago EV',0,0],['Mahindra XEV 9e',0,0],['MG Windsor EV',0,0]];
let k=0,trips=0,marks=0,none=0,riskier=0,kept=0,keepable=0,add=0,longer=[],bad=[],opts=0;const t0=Date.now();
const pick=(q,tag)=>{const o=B.choices(B.allPlans(q),0,0);opts=o.length;return o.find(p=>p.tags.includes(tag))||o[0]},sig=p=>p?p.r.items.map(i=>[i.c.id,i.arr,i.dep].join()).join(' ')+Math.round(p.t):'';
for(const a of P)for(const b of P){if(B.cityOf(a)===B.cityOf(b)||k++%step)continue;if(!B.roadsOf(a,b).length)continue;
 const [m,v,age]=cars[Math.floor(k/step)%4],q={from:a,to:b,soc:[90,70,100][k%3],end:[20,15,40][k%3],ppl:2,bag:30,start:420,lim:0,bud:0,spec:B.specOf(m,v,age)},tag=['Recommended','Fastest','Cheapest'][k%3],p=pick(q,tag);if(!p||!p.r.items.length)continue;trips++;
 const was=sig(p),st=p.r.items.map(i=>id(i.c));
 for(const x of st.length>4?[st[0],st[Math.floor(st.length/2)],st.at(-1)]:st){marks++;
  for(const y of st)if(y!==x)B.mark(y,'ok','28 Dec 2026',1,y,'',0,Date.now());
  B.mark(x,'down','28 Dec 2026',1,x,'',0,Date.now());
  const all=B.allPlans(q),n=pick(q,tag);
  for(const R of B.roadsOf(a,b)){if(R.chargers.some(c=>id(c)===x))bad.push(['still on the road',a,b,x]);if(R.left.some(c=>id(c)!==x))bad.push(['wrong one left out',a,b,x])}
  for(const z of all)for(const i of z.r.items){for(const c of [i.c,i.back,i.next])if(c&&c.id&&id(c)===x)bad.push(['still in a plan',a,b,x]);if(!(i.arr>=0&&i.dep<=100&&i.d>0&&i.c.x<=12&&i.dep>i.arr))bad.push(['odd stop',a,b,m,i.c.id,i.arr,i.dep])}
  if(!n)none++;else{const l=n.r.items.map(i=>id(i.c));keepable+=st.length-1;kept+=st.filter(y=>y!==x&&l.includes(y)).length;add+=l.filter(y=>!st.includes(y)).length;longer.push(n.t-p.t);riskier+=n.r.items.filter(i=>!i.safe).length>p.r.items.filter(i=>!i.safe).length}
  // The same with "mark" taken back, in the other order
  B.mark(x,'');for(const y of st)B.mark(y,'');if(Object.keys(B.MINE).length)bad.push(['marks left',a,b]);
  const o=pick(q,tag);if(sig(o)!==was)bad.push(['not the old plan',a,b,m,was,sig(o)])}}
longer.sort((a,b)=>a-b);const at=f=>Math.round(longer[Math.floor(longer.length*f)]);
console.log({trips,marked:marks,noPlanWithoutIt:none,riskier,checkedStopsKept:Math.round(kept/keepable*100)+'%',newStopsToCheck:+(add/(marks-none)).toFixed(2),minutesLonger:{least:at(0),half:at(.5),most9in10:at(.9),most:at(.999)},seconds:Math.round((Date.now()-t0)/1000)});
console.log('problems',bad.length,JSON.stringify(bad.slice(0,6)).slice(0,900));process.exit(bad.length?1:0);
