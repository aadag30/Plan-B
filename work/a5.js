// Every trip that doesn't use the new roads (the ten of 27 December 2026) must come out exactly the same as on the live page, also with a charger down or a real battery level
const load=require('./load.js'),fs=require('fs'),OLD=process.argv[4]||'/home/claude/plan-b/index.html',A=load(OLD),NEWF=process.argv[2]||'./stage1.html';
// The new build, but with the old distances past a town and from the parts of Kolkata for the chargers that got their exact spot on 28 December 2026 (see MOVED)
const TMP=require('path').join(require('path').dirname(NEWF),'a5_tmp.html'),OLDT=fs.readFileSync(OLD,'utf8');let NEWT=fs.readFileSync(NEWF,'utf8');
for(const id of ['c3sMUgI','cmReNyr','cr67POW','c2vWVWO','c1a2JCZ','c47gvma','c4bBIJg','c7Oqa8X','c4UA1Tl','c7MUdNs','c4P731F','c78Kcbl','c2hzuJh','c7GACo7','c7jAMrg','c5JLqN5','c164k0m','c6ORSOe','c4lBSKb','c1blWYQ','c7lgQWF','c1kz3MN','c3ye3mB','cYqOudt','c7O6Bru','c3Vwwww','csOoLBE','c1FlM0g','c7etQHI']){const r=new RegExp(id+':\\["[^"]*",[^\\]]*\\]'),o=OLDT.match(r);if(o)NEWT=NEWT.replace(r,()=>o[0])}
for(const l of OLDT.split('\n'))if(/^ '[^',]+, (Kolkata|Chennai)':\{/.test(l)&&/c2vWVWO|c4P731F|c7GACo7/.test(l)){const k=l.slice(0,l.indexOf(':{')+2);NEWT=NEWT.split('\n').map(x=>x.startsWith(k)?l:x).join('\n')}
fs.writeFileSync(TMP,NEWT);const B=load(TMP);fs.unlinkSync(TMP);
// The government list's chargers on our own highways (28 December 2026) are left out here. better.js checks that no trip gets worse with them
// So are ChargeZone's own stations that were measured later on the same day: everything in own of chargers.js
const LATER=new Set(B.EXTRA.map(c=>c.id));B.REAL.splice(0,1e9,...B.REAL.filter(c=>!LATER.has(c.id.split('-')[0])));
// These chargers got their exact spot on 28 December 2026. For the comparison they go back to where they were
const MOVED=new Set('c5PP4Ix c5lnz3l c3sMUgI tvv ale cmReNyr c2NvDlJ cr67POW c3V58QQ c2vWVWO c5DlVZ8 c5VcR7n c45iEdM c5DN68Y c53AOd3 c3X4f4S c1a2JCZ c30NuCI c2MlV91 c47gvma c54IDVy c4sXFNA c4bBIJg c1FLG2N o306973 c7Oqa8X c4UA1Tl c7MUdNs c4P731F c78Kcbl c2hzuJh c7GACo7 c7jAMrg c5JLqN5 c164k0m c6ORSOe c4lBSKb c1blWYQ c7lgQWF c1kz3MN c3ye3mB cYqOudt c7O6Bru c3Vwwww csOoLBE c1FlM0g c7etQHI'.split(' '));B.REAL.splice(0,1e9,...B.REAL.filter(c=>c.id!=='c3V58QQ-k'));
for(const c of B.REAL)if(MOVED.has(c.id.split('-')[0])){const o=A.REAL.find(x=>x.id===c.id);if(o)Object.assign(c,{km:o.km,s:o.s,n:o.n,q:o.q})}
const P=[...Object.values(A.PLACES).flat(),...Object.keys(A.PART)],NEW=new Set(['Pune>Solapur','Solapur>Hyderabad','Solapur>Humnabad','Humnabad>Hyderabad','Humnabad>Kalaburagi','Hyderabad>Kalaburagi','Chennai>Villupuram','Villupuram>Ulundurpet','Ulundurpet>Tiruchirappalli','Tiruchirappalli>Madurai','Ulundurpet>Salem','Bhubaneswar>Kolkata','Bhubaneswar>Kharagpur','Kharagpur>Kolkata','Nagpur>Raipur','Raipur>Sambalpur','Sambalpur>Kharagpur','Delhi>Rampur Maniharan','Rampur Maniharan>Dehradun','Rampur Maniharan>Roorkee','Delhi>Roorkee','Roorkee>Haridwar','Haridwar>Rishikesh','Roorkee>Dehradun','Haridwar>Dehradun','Rishikesh>Dehradun','Jalandhar>Pathankot','Amritsar>Pathankot','Pathankot>Jammu','Jammu>Srinagar','Kanpur>Prayagraj','Prayagraj>Varanasi','Lucknow>Ayodhya','Ayodhya>Gorakhpur','Kolkata>Malda','Malda>Siliguri','Nashik>Indore','Indore>Bhopal']);
// Since 27 December 2026, ways over roads that we haven't measured come from the route service instead, so only the ways that are measured from end to end are compared
const own=(R,a,b)=>{const n=[A.cityOf(a),...R.via,A.cityOf(b)];return n.every((x,i)=>!i||B.REALROADS[n[i-1]+'>'+x]!=null||B.REALROADS[x+'>'+n[i-1]]!=null)};let looked=0;
const off=new Set();let same=0,diff=0,skip=0,chg=0,gone=0,alt=0,ex=[],k=0;
const strip=r=>r.fail?'fail '+JSON.stringify([r.fail.d,r.fail.soc,r.near?.c.id]):JSON.stringify([r.D,r.arr,r.t,r.cost,r.items.map(i=>[i.c?.id,i.d,i.arr,i.dep,i.at,i.back?.name,i.next?.name,!!i.safe,!!i.one,!!i.down,i.want])]);
const step=+process.argv[3]||3,cars=[['Tata Nexon EV',0,1],['Tata Tiago EV',3,3],['Mahindra XEV 9e',0,0]];
for(const a of P)for(const b of P)if(A.cityOf(a)!==A.cityOf(b)&&k++%step===0){
 const [m,v,age]=cars[Math.floor(k/step)%3],o={from:a,to:b,soc:85,end:20,ppl:3,bag:30,start:420,spec:A.specOf(m,v,age)},r0=A.roadsOf(a,b);if(!r0.length||!own(r0[0],a,b)){looked++;if(B.roadsOf(a,b).length)diff++,ex.push(['should be looked up',a,b]);continue}
 const ra=r0.filter(R=>own(R,a,b)),rb=B.roadsOf(a,b);
 const isNew=R=>{const n=[A.cityOf(a),...R.via,A.cityOf(b)];return n.some((x,i)=>i&&(NEW.has(n[i-1]+'>'+x)||NEW.has(x+'>'+n[i-1])))};
 if(!ra.length!==!rb.length){off.add(A.cityOf(a)+'>'+A.cityOf(b));continue}
 if(JSON.stringify(ra.map(r=>[r.D,r.via]))!==JSON.stringify(rb.map(r=>[r.D,r.via]))){ // fine only if one of the choices is the new road, as its times changed for some areas
  if(ra.some(isNew)||rb.some(isNew))chg++;else{ // the other changes: only the last choices, one more or one fewer
   const f=l=>l.map(r=>r.via.join()),x=f(ra),y=f(rb),d=x.filter(v=>!y.includes(v)).length+y.filter(v=>!x.includes(v)).length;if(x[0]===y[0]&&d<=2)alt++;else{diff++;ex.push(['roads',a,b,x,y]);continue}}}
 ra.forEach((R,road)=>{
  const n=[A.cityOf(a),...R.via,A.cityOf(b)];if(n.some((x,i)=>i&&(NEW.has(n[i-1]+'>'+x)||NEW.has(x+'>'+n[i-1])))){skip++;return}
  const r2=rb.findIndex(r=>r.D===R.D&&r.via.join()===R.via.join());if(r2<0){gone++;return}
  const goal=['balance','time','cost','trust','stops'][(a.length+b.length+road)%5],q={...o,road:r0.indexOf(R),goal},q2={...o,road:r2,goal},x=A.trip(q,[]),y=B.trip(q2,[]);let ok=strip(x)===strip(y);
  if(ok&&!x.fail&&x.items.length){const s=x.items[(a.length*7+b.length)%x.items.length];for(const e of [{id:s.c.id},{id:s.c.id,bat:Math.max(3,s.arr-7)}])ok=ok&&strip(A.trip(q,[e]))===strip(B.trip(q2,[e]))}
  ok?same++:(diff++,ex.length<4&&ex.push([m,a,b,road,goal,strip(x).slice(0,300),strip(y).slice(0,300)]))})}
console.log({places:P.length,lookedUpInstead:looked,same,diff,usesTheNewRoad:skip,otherChoicesBecauseOfIt:chg,noLongerOffered:gone,oneChoiceMoreOrFewer:alt});ex.slice(0,12).forEach(e=>console.log(JSON.stringify(e)));console.log('offered on only one of the two pages:',[...off].join(', '));
