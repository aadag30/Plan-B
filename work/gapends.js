// Where the longest stretches without a charger are, for the listed routes, on the road with the shortest one. usage: node gapends.js out/test.html [km] [answers.json] [routes module, such as routes_border]
const fs=require('fs'),B=require('./load.js')(process.argv[2]),min=+process.argv[3]||90;
const {execSync}=require('child_process'),[R,SP]=JSON.parse(execSync(`python3 -c "import json;from ${process.argv[5]||'routes'} import R,SPOTS;print(json.dumps([R,SPOTS]))"`).toString());
for(const n in SP)if(!B.WHERE[n]||!B.STATE[n]){B.SPOT[n]=SP[n];B.STATE[n]??='India'}
const raw=JSON.parse(fs.readFileSync(process.argv[4]||'data/roads/all.json')).raw,out=[];
for(const [ar,a,mid,b] of R){const k=a+'>'+b,z=b+'>'+a;
 if(raw[k]?.[0]?.s){B.store(a,b,raw[k].map(r=>{const L=B.line(r.s);return {L,km:r.km,at:B.walk(L,r.km),steps:r.t,h:r.h||undefined,known:{...r.k},m:1,keep:1}}).map(g=>B.shape(g,a,b,g.known)));B.cache[z]=B.cache[z].map((R,i)=>{Object.assign(R.g.known,raw[z]?.[i]?.k||{});return B.shape(R.g,b,a,R.g.known)})}
 for(const [x,y] of [[a,b],[b,a]]){const l=(B.cache[x+'>'+y]||B.ownRoads(x,y)).map(R=>{const c=[{d:0,name:x},...R.chargers.filter(c=>c.x<=12),{d:R.D,name:y}];let m=1;for(let i=1;i<c.length;i++)if(c[i].d-c[i-1].d>c[m].d-c[m-1].d)m=i;const n=c=>c.name+(c.area?' ('+c.area+')':'');return {km:c[m].d-c[m-1].d,t:`${Math.round(c[m].d-c[m-1].d)} km: ${n(c[m-1])} -> ${n(c[m])}`,D:R.D}}).filter(r=>r.D);
  if(!l.length)continue; // no road, like to an island
  const q=l[0],best=l.reduce((p,r)=>r.km<p.km?r:p);out.push([best.km,`${x} to ${y}: best road ${best.D} km, ${best.t}${best!==q?`  | quickest road ${q.D} km, ${q.t}`:''}`])}}
out.sort((p,q)=>q[0]-p[0]);for(const [k,t] of out)if(k>=min)console.log(t);
