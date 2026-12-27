// Does a charger with only a spot get used? Pretend straight road from Bengaluru to Udupi, first without extra chargers, then with some every 45 km
const fs=require('fs'),load=require('./load.js'),src=fs.readFileSync(process.argv[2],'utf8');
const enc=L=>{let o='',p=[0,0];for(const q of L)for(const i of [0,1]){let v=Math.round(q[i]*1e5)-p[i];p[i]+=v;v=v<0?~(v<<1):v<<1;while(v>=32){o+=String.fromCharCode((32|v&31)+63);v>>=5}o+=String.fromCharCode(v+63)}return o};
const km=(a,b)=>Math.hypot((b[1]-a[1])*Math.cos(a[0]*Math.PI/180),b[0]-a[0])*111.19;
globalThis.fetch=async u=>({status:200,json:async()=>{if(u.includes('elevation'))return {elevation:u.match(/latitude=([^&]+)/)[1].split(',').map(()=>500)};
 const c=u.match(/driving\/([^?]+)/)[1].split(';').map(x=>x.split(',').map(Number).reverse()),line=[],legs=[];let t=0;for(let i=1;i<c.length;i++){const k=km(c[i-1],c[i]);t+=k;for(let j=0;j<=60;j++)line.push([0,1].map(z=>c[i-1][z]+(c[i][z]-c[i-1][z])*j/60));legs.push({distance:k*1e3,duration:k*50,steps:[{distance:k*1e3,duration:k*50,name:'Test Road',ref:'NH 75'}]})}
 return {code:'Ok',routes:[{distance:t*1e3,duration:t*50,geometry:enc(line),legs}]}}});
(async()=>{const A=[12.97,77.59],Z=[13.34,74.75];for(const add of [0,1]){
 const X=add?[...Array(6)].map((_,i)=>{const f=(i+1)/7;return {id:'z'+i,name:'Test '+i,area:'x',co:'',kw:30,plugs:2,price:24,guess:true,q:[0,1].map(k=>(A[k]+(Z[k]-A[k])*f+.004).toFixed(5)).join(','),src:'o',seen:'27 Dec 2026'}}):[];
 fs.writeFileSync('/tmp/x.html',src);const B=load('/tmp/x.html',{co:[''],seen:['27 Dec 2026'],rows:X.map(e=>[e.id,e.name,e.area,0,e.kw,e.plugs,0,...e.q.split(',').map(Number),'o',0])});B.SPOT.S=A;B.SPOT.E=Z;await B.findRoads('S','E');
 const all=B.allPlans({from:'S',to:'E',soc:90,end:20,ppl:2,bag:30,start:420,spec:B.specOf('Tata Tiago EV',0,0)});const c=all.length?B.choices(all,0,0)[0]:null;
 console.log(add?'with extra chargers:':'without:',c?c.r.D+' km, stops '+c.r.items.map(i=>i.c.name+' '+i.arr+'>'+i.dep).join('; '):'no plan')}})();
