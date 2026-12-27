# Builds the site.  python3 build.py test  -> out/test.html      python3 build.py live -> out/index.html
# base.html is the planner with the 35 measured highways. This adds address search, real roads and the chargers in extra.json
# Any start and end: address search, my location, and the real road between them. Reads the page from patch2, writes a test copy
import json,sys,os
KIT=os.path.dirname(os.path.abspath(__file__));LIVE=sys.argv[1:]==['live'];SRC=KIT+'/base.html';OUT=KIT+('/out/index.html' if LIVE else '/out/test.html')
s=open(SRC,encoding='utf8').read();P=json.load(open(KIT+'/pos14.json'))
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
import subprocess,re
# Chargers that aren't on one of our own highways: only a spot, no km. See extra.json. Used for every trip that goes through the route service
EXTRA=json.load(open(KIT+'/extra.json')) if os.path.exists(KIT+'/extra.json') else []
rows=json.loads(subprocess.run(['node','-e',"const B=require('"+KIT+"/load.js')('"+SRC+"');console.log(JSON.stringify(B.REAL.map(r=>[r.id.split('-')[0],r.q])))"],capture_output=True,text=True).stdout)
bare={i:[round(x,4) for x in P['C'][i]] for i,q in rows if not re.match(r'^[\d.]+,[\d.]+$',q or '') and P['C'].get(i)}
r4=lambda v:[round(x,4) for x in v]
where={k:r4(v) for k,v in {**P['T'],**P['P']}.items() if v}
where.update({'Panvel':[18.9894,73.1175],'Krishnagiri':[12.53,78.21],'Suryapet':[17.14,79.62],'Ambala':[30.378,76.777],'Mathura':[27.49,77.67],'Akola':[20.70,77.01],'Amravati':[20.93,77.75],'Tumakuru':[13.34,77.10],'Chitradurga':[14.23,76.40],'Hassan':[13.00,76.10],'Gundlupet':[11.81,76.69],'Palakkad':[10.78,76.65],'Villupuram':[11.94,79.49],'Jalna':[19.84,75.88],'Ongole':[15.50,80.05],'Ahilyanagar':[19.09,74.74],'Kharagpur':[22.33,87.32],'Roorkee':[29.87,77.89],'Nipani':[16.40,74.38],'Gudalur':[11.503,76.492]})
core=r'''
// ---------- Any start and end ----------
// SPOT: places the driver searched for. WHERE: the places and areas we already know. AT: chargers whose link goes to an address
const SPOT={},WHERE=%s,AT=%s;
const rad=Math.PI/180,gap=(a,b)=>{const x=(b[1]-a[1])*Math.cos((a[0]+b[0])/2*rad),y=b[0]-a[0];return Math.hypot(x,y)*111.19};
const xyOf=n=>SPOT[n]||WHERE[n];
// Which way the km numbers of our measured highways run at each charger, and whether that road is an expressway
const EXPWAY=/Samruddhi|Expressway|\bNE-? ?\d|\bME-? ?\d/i,OWNEXP=['Delhi>Bandikui','Delhi>Agra','Agra>Lucknow','Amane>Sinnar','Sinnar>Kopargaon','Kopargaon>Maliwada','Maliwada>Jalna','Jalna>Nagpur','Delhi>Rampur Maniharan','Rampur Maniharan>Dehradun'],EITHER=['Panvel>Lonavala','Lonavala>Pune','Bengaluru>Mysuru'];
const EXTRA=%s;
let SITES=null;
const sites=()=>{if(SITES)return SITES;SITES=[];
 for(const r of ROADS){const k=r[0]+'>'+r[1],b=REALROADS[k];if(b==null)continue;
  const l=REAL.filter(c=>c.km>=b&&c.km<b+r[2]).map(c=>({c,p:/^[\d.]+,[\d.]+$/.test(c.q)?c.q.split(',').map(Number):AT[idOf(c)]})).filter(x=>x.p).sort((x,y)=>x.c.km-y.c.km);
  const ends=[{c:{km:b},p:WHERE[r[0]]},{c:{km:b+r[2]},p:WHERE[r[1]]}].filter(x=>x.p),all=[...l,...ends].sort((x,y)=>x.c.km-y.c.km);
  for(const x of l){const lo=all.findLast(y=>y.c.km<x.c.km-4)||x,hi=all.find(y=>y.c.km>x.c.km+4)||x;
   SITES.push({c:x.c,p:x.p,dir:lo===hi?null:[(hi.p[1]-lo.p[1])*Math.cos(x.p[0]*rad),hi.p[0]-lo.p[0]],road:k})}}
 for(const c of EXTRA)SITES.push({c:{...c,real:1},p:c.q.split(',').map(Number),dir:null,road:''});
 return SITES};
const line=t=>{const o=[];let i=0,la=0,lo=0;while(i<t.length){for(const k of [0,1]){let b,sh=0,v=0;do{b=t.charCodeAt(i++)-63;v|=(b&31)<<sh;sh+=5}while(b>=32);v=v&1?~(v>>1):v>>1;k?lo+=v:la+=v}o.push([la/1e5,lo/1e5])}return o};
const walk=(L,km)=>{const at=[0];for(let i=1;i<L.length;i++)at.push(at[i-1]+gap(L[i-1],L[i]));const f=km/(at.at(-1)||1);return at.map(x=>x*f)};
const spotAt=(L,at,d)=>{let a=0,b=at.length-1;while(b-a>1){const m=a+b>>1;at[m]<d?a=m:b=m}const f=Math.min(1,Math.max(0,(d-at[a])/(at[b]-at[a]||1)));return [L[a][0]+(L[b][0]-L[a][0])*f,L[a][1]+(L[b][1]-L[a][1])*f]};
// Where a spot is closest to the road: km along it, and km off it in a straight line
const nearest=(L,at,p,max)=>{let d=0,off=1e9;const c=Math.cos(p[0]*rad)*111.19;for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i];if(Math.min(Math.abs(a[0]-p[0]),Math.abs(b[0]-p[0]))*111>max+3)continue;
  const x=(b[1]-a[1])*c,y=(b[0]-a[0])*111.19,u=(p[1]-a[1])*c,v=(p[0]-a[0])*111.19,f=Math.min(1,Math.max(0,(u*x+v*y)/(x*x+y*y||1))),e=Math.hypot(u-x*f,v-y*f);if(e<off){off=e;d=at[i-1]+(at[i]-at[i-1])*f}}return {d,off}};
// The road from the route service, in the form the planner uses. g: {L: the line, km, steps: [km, minutes, name], h: heights}
function shape(g,a,b,known){
 const {L,at,km:D,steps}=g,ch=[],ask=[];
 // Which stretches are expressways, and the time so far
 const legs=[];let d=0;for(const [k,m,n] of steps){const e=EXPWAY.test(n)&&k>3;legs.push({a:d,b:d+=k,m,e,n})}
 const isExp=x=>legs.some(l=>l.e&&x>=l.a&&x<=l.b);
 const hts=g.h,hAt=x=>{if(!hts)return 0;const f=x/D*(hts.length-1),i=Math.min(hts.length-2,Math.floor(f));return hts[i]+(hts[i+1]-hts[i])*(f-i)};
 // Climb so far, leaving out bumps under 40 m
 const ups=[0];if(hts){let ref=hts[0],sum=0;const st=D/(hts.length-1)*45;for(let i=1;i<hts.length;i++){const z=Math.min(hts[i],ref+st);if(z>ref+40){sum+=z-ref;ref=z}else if(z<ref-40)ref=z;ups.push(sum)}}
 const upAt=x=>{if(!hts)return 0;const f=x/D*(ups.length-1),i=Math.min(ups.length-2,Math.floor(f));return ups[i]+(ups[i+1]-ups[i])*(f-i)};
 // Chargers along it
 const best={},runs={},own=[];
 for(const z of sites()){const id=idOf(z.c),q=best[id]?.q||nearest(L,at,z.p,6);if(q.off>6)continue;
  const e=isExp(q.d),p0=spotAt(L,at,Math.max(0,q.d-2)),p1=spotAt(L,at,Math.min(D,q.d+2)),v=[(p1[1]-p0[1])*Math.cos(p0[0]*rad),p1[0]-p0[0]],
   cos=z.dir?(v[0]*z.dir[0]+v[1]*z.dir[1])/(Math.hypot(...v)*Math.hypot(...z.dir)||1):0,m=cos>0?z.c.s:z.c.n,same=EITHER.includes(z.road)||e===OWNEXP.includes(z.road);
  // Our own measurement counts if the route really runs along that highway there
  const ok=Math.abs(cos)>.6&&same&&2*q.off<=m+1.5,x=ok?m:known?.[id]??(e?99:2.6*q.off+1);
  if(!best[id]||ok&&!best[id].ok||ok===best[id].ok&&x<best[id].x)best[id]={q,ok,x,c:z.c,p:z.p};
  if(ok&&m<6)(runs[z.road+(cos>0?'+':'-')]??=[]).push([q.d,z.c.km])}
 // Where the route runs along one of our own highways, we know the times, climbs and tolls better than the map service does
 for(const k in runs){const flip=k.endsWith('-'),n=k.slice(0,-1),i=ROADS.findIndex(r=>r[0]+'>'+r[1]===n),[x,y,km]=ROADS[i],z=REALROADS[n],l=runs[k].map(([d,c])=>[d,flip?z+km-c:c-z]),[X,Y]=flip?[y,x]:[x,y];
  for(const [t,u] of [[X,0],[Y,km]])if(WHERE[t]){const q=nearest(L,at,WHERE[t],4);if(q.off<4&&l.some(p=>Math.abs((p[0]-q.d)-(p[1]-u))<8))l.push([q.d,u])}
  l.sort((p,q)=>p[0]-q[0]);const f=l[0],e=l.at(-1);if(e[0]-f[0]<15||Math.abs(e[1]-f[1]-e[0]+f[0])>4+.1*(e[0]-f[0]))continue;
  own.push({a:f[0],b:e[0],R:build([[X,Y,i]],X,Y),u:f[1],v:e[1],toll:tollOf(ROADS[i])*(e[1]-f[1])/km})}
 own.sort((p,q)=>p.a-q.a);for(let i=1;i<own.length;i++)if(own[i].a<own[i-1].b){const o=own[i],s0=(o.v-o.u)/(o.b-o.a);if(o.b<=own[i-1].b){own.splice(i--,1);continue}o.u+=(own[i-1].b-o.a)*s0;o.a=own[i-1].b}
 const ours=x=>own.find(o=>x>o.a&&x<o.b),on=(o,x)=>o.u+(o.v-o.u)*(x-o.a)/(o.b-o.a);
 // The service's times are for an empty road. Set against our own highways, which follow Google Maps: 1.3 times as long, 1.1 on expressways, and more in the hills
 const marks=legs.map(l=>l.b);
 const cut=new Set([0,D]);for(const m of marks)if(m>1&&m<D-1)cut.add(m);for(let x=10;x<D-1;x+=10)cut.add(x);
 const towns=[];for(const n in WHERE){if(PART[n]||n===a||n===b)continue;const q=nearest(L,at,WHERE[n],7);if(q.off<7&&q.d>8&&q.d<D-8)towns.push({n,d:q.d})}
 towns.sort((x,y)=>x.d-y.d);for(const w of towns)cut.add(w.d);for(const o of own){cut.add(o.a);cut.add(o.b)}
 const ks=[...cut].sort((x,y)=>x-y).filter((x,i,l)=>!i||x-l[i-1]>.05),pts=[];let tm=0,um=0;
 const home=n=>{const p=xyOf(n);return PART[n]?.city||(WHERE[n]?n:[...METRO].find(c=>WHERE[c]&&gap(WHERE[c],p)<15))||n};
 ks.forEach((x,i)=>{if(i){const p=ks[i-1],mid=(p+x)/2,o=ours(mid);if(o){tm+=o.R.time(on(o,x))-o.R.time(on(o,p));um+=o.R.up(on(o,x))-o.R.up(on(o,p))}else{um+=upAt(x)-upAt(p);const l=legs.find(l=>mid>=l.a&&mid<=l.b)||legs.at(-1),steep=hts?Math.abs(hAt(x)-hAt(p))/(x-p):0;tm+=(x-p)*l.m/Math.max(.01,l.b-l.a)*(l.e?1.1:1.3)*(steep>12&&x-p>2?1.5:1)}}
  pts.push({at:!i?home(a):i===ks.length-1?home(b):towns.find(w=>Math.abs(w.d-x)<.06)?.n||'',d:x,t:tm,up:um})});
 for(const id in best){const b0=best[id];if(!b0.ok&&!known&&b0.q.off<4)ask.push({id,p:b0.p,d:b0.q.d,off:b0.q.off});if(b0.x<=FAR&&CHECKS[id]?.[0]!=='down')ch.push({...b0.c,d:Math.round(Math.min(D-.2,Math.max(.2,b0.q.d))*10)/10,x:Math.round(b0.x*10)/10,check:CHECKS[id]})}
 ch.sort((x,y)=>x.d-y.d);ch.forEach((c,i)=>{if(i&&c.d<=ch[i-1].d)c.d=Math.round((ch[i-1].d+.1)*10)/10});
 for(const c of ch){c.near=ch.filter(y=>y.x<=NEARBY&&y.d>c.d&&y.d<=c.d+15).length;c.rel=64+6*Math.min(5,c.near)+(c.check?6:0)}
 const f=(k,z)=>{let i=1;while(i<pts.length-1&&pts[i].d<k)i++;const p=pts[i-1],q=pts[i];return p[z]+(q[z]-p[z])*(k-p.d)/(q.d-p.d||1)};
 const big=[['the Samruddhi Expressway',/Samruddhi/i],['the Yamuna Expressway',/Yamuna/i],['the Agra-Lucknow Expressway',/Agra.*Lucknow.*Exp/i],['the Delhi-Dehradun Expressway',/Delhi.*Dehradun.*Exp/i],['the Delhi-Mumbai Expressway',/(Delhi|Vadodara).*Mumbai.*Exp|Mumbai.*Vadodara.*Exp/i],['the Ganga Expressway',/Ganga Exp/i],['the Purvanchal Expressway',/Purvanchal/i]]
  .map(([n,r])=>{const l=legs.filter(l=>r.test(l.n));return l.reduce((q,l)=>q+l.b-l.a,0)>({'the Yamuna Expressway':100,'the Delhi-Dehradun Expressway':110,'the Agra-Lucknow Expressway':200}[n]||60)&&{n,d:l[0].a}}).filter(Boolean);
 let seen=[...towns.filter(w=>!JOINS.includes(w.n)&&w.d>12&&w.d<D-12),...big].sort((x,y)=>x.d-y.d).map(w=>w.n);if(seen.length>7){const m=big.map(x=>x.n),o=seen.filter(n=>!m.includes(n)),z=Math.max(1,7-m.length),k=o.filter((_,i)=>[...Array(z)].some((_,q)=>Math.round((q+.5)*o.length/z-.5)===i));seen=seen.filter(n=>m.includes(n)||k.includes(n))}
 const near2=(p,r)=>{const q=nearest(L,at,p,r);return q.off<r?q.d:null},band=near2([11.70,76.62],4),gud=near2([11.503,76.492],3),oot=near2(WHERE.Ooty,8);
 const toll=own.reduce((q,o)=>q+o.toll,0)+legs.reduce((q,l)=>q+(l.b-l.a-own.reduce((w,o)=>w+Math.max(0,Math.min(o.b,l.b)-Math.max(o.a,l.a)),0))*(/Samruddhi|Mumbai.*Pune.*Exp|Yashwantrao/i.test(l.n)?0:l.e?2.2:/\bNH/.test(l.n)&&l.m&&(l.b-l.a)/l.m*60>=70?1.3:0),0);
 return {D:Math.round(D),pts,forest:band==null?null:[Math.max(0,band-8),band+8],toll:Math.round(toll/5)*5,chargers:ch.filter(c=>c.d<Math.round(D)),gud:gud!=null&&oot!=null&&Math.min(oot,D-oot)<12?gud:null,left:[],via:towns.map(w=>w.n),by:seen,time:k=>f(k,'t'),up:k=>f(k,'up'),any:1,ask,g};
}
const OSRM='https://routing.openstreetmap.de/routed-car/';let turnAt=0;
// The route service allows one question a second
const askRoad=async u=>{const now=Date.now(),t=Math.max(now,turnAt);turnAt=t+1100;if(t>now)await new Promise(r=>setTimeout(r,t-now));const c=new AbortController(),k=setTimeout(()=>c.abort(),25000);
 try{const r=await fetch(OSRM+u,{signal:c.signal}),j=await r.json();if(j.code!=='Ok')throw Error(j.code||r.status);return j}finally{clearTimeout(k)}};
const ll=p=>p[1].toFixed(5)+','+p[0].toFixed(5);
const roadLine=r=>{const L=line(r.geometry),km=r.distance/1000,at=walk(L,km);return {L,km,at,steps:r.legs.flatMap(l=>l.steps).filter(s=>s.distance>0).map(s=>[s.distance/1000,s.duration/60,(s.ref||'')+' '+(s.name||'')])}};
const heights=async g=>{const n=Math.min(100,Math.max(12,Math.round(g.km/2))),l=[...Array(n)].map((_,i)=>spotAt(g.L,g.at,g.km*i/(n-1)));
 try{const c=new AbortController(),k=setTimeout(()=>c.abort(),9000),r=await fetch(`https://api.open-meteo.com/v1/elevation?latitude=${l.map(p=>p[0].toFixed(3))}&longitude=${l.map(p=>p[1].toFixed(3))}`,{signal:c.signal});clearTimeout(k);const j=await r.json();if(j.elevation?.length===n)g.h=j.elevation}catch{}
 if(!g.h)try{const c=new AbortController(),k=setTimeout(()=>c.abort(),9000),r=await fetch('https://valhalla1.openstreetmap.de/height?json='+encodeURIComponent(JSON.stringify({shape:l.map(p=>({lat:+p[0].toFixed(4),lon:+p[1].toFixed(4)}))})),{signal:c.signal});clearTimeout(k);const j=await r.json();if(j.height?.length===n&&j.height.every(x=>x!=null))g.h=j.height}catch{}
 return g};
const flipped=g=>({L:[...g.L].reverse(),km:g.km,at:g.at.map(x=>g.km-x).reverse(),steps:[...g.steps].reverse(),h:g.h&&[...g.h].reverse()});
// How far is it really to chargers we haven't measured for this road? One question for up to 30 of them
const measure=async(g,ask)=>{const g0=g.km;const l=[...ask].sort((x,y)=>x.off-y.off).slice(0,30).sort((x,y)=>x.d-y.d);if(!l.length)return {};const out={},pts=l.flatMap(x=>[spotAt(g.L,g.at,Math.max(0,x.d-12)),x.p,spotAt(g.L,g.at,Math.min(g.km,x.d+12))]);
 try{const j=await askRoad(`route/v1/driving/${pts.map(ll).join(';')}?overview=false`),g=j.routes[0].legs;l.forEach((x,i)=>{out[x.id]=Math.max(.2,(g[3*i].distance+g[3*i+1].distance)/1000-(Math.min(g0,x.d+12)-Math.max(0,x.d-12)))})}catch{}
 return out};
const pending={};
// Look up the real roads between two places and keep them, so the planner can use them like our own
async function findRoads(a,b){
 const key=a+'>'+b;if(cache[key]?.length)return cache[key];if(pending[key])return pending[key];
 return pending[key]=(async()=>{try{
  const A=xyOf(a),B=xyOf(b),get=async(mid=[],n=3)=>(await askRoad(`route/v1/driving/${[A,...mid,B].map(ll).join(';')}?overview=full&geometries=polyline&steps=true${mid.length?'':'&alternatives='+n}`)).routes.map(roadLine);
  let gs=await get();
  // The Kalhatti road to Ooty past Masinagudi is closed or limited for tourist cars, so go through Gudalur
  if(gs.some(g=>nearest(g.L,g.at,[11.568,76.640],2).off<2&&nearest(g.L,g.at,WHERE.Ooty,8).off<8))gs=await get([WHERE.Gudalur]);
  gs=gs.filter((g,i)=>!i||g.km<=gs[0].km*1.3);
  gs=gs.slice(0,2);const mid=ownWay(a,b);if(mid.length&&!gs.some(g=>passes(g,mid)))try{gs.push(await via(a,b,mid))}catch{}
  const out=await Promise.all(gs.map(g=>cook(g,a,b)));
  return store(a,b,out)}finally{delete pending[key]}})();
}
// The way one of our own highways goes, by passing a few of its chargers. The map service doesn't know about traffic or slow hills, so its quickest road isn't always the one people take
const ownWay=(a,b,ok=()=>true)=>{const A=xyOf(a),B=xyOf(b),all=Object.values(PLACES).flat().filter(x=>WHERE[x]),by=P=>all.map(x=>({x,k:gap(WHERE[x],P)})).filter(y=>y.k<130).sort((p,q)=>p.k-q.k).slice(0,4),spot=c=>/^[\d.]+,[\d.]+$/.test(c.q)?c.q.split(',').map(Number):AT[idOf(c)],full=gap(A,B),L=[];
 if(full<60)return [];
 for(const p of by(A))for(const q of by(B))if(p.x!==q.x&&p.k+q.k<full)for(const R of roadsOf(p.x,q.x)){if(R.chargers.some(c=>!c.real)||!ok(p.x,q.x,R))continue;L.push({R,t:R.time(R.D)+(p.k+q.k)*1.35*1.3})}
 L.sort((x,y)=>x.t-y.t);
 for(const {R} of L.slice(0,6)){const l=R.chargers.filter(c=>c.x<=.6&&spot(c)).map(c=>({c,p:spot(c)})).filter(({p})=>{const u=gap(A,p),v=gap(p,B);return u>25&&v>25&&u+v<full*1.35}),n=Math.min(8,Math.max(2,Math.round(R.D/110))),mid=[];
  for(let i=0;i<n;i++){const d=R.D*(i+.5)/n,m=l.reduce((m,c)=>!m||Math.abs(c.c.d-d)<Math.abs(m.c.d-d)?c:m,null);if(m&&!mid.includes(m))mid.push(m)}
  // They must lie in order, without going back
  let back=0,z=A;for(const m of mid.sort((x,y)=>x.c.d-y.c.d)){if(gap(m.p,B)>gap(z,B)+30)back=1;z=m.p}
  if(mid.length&&!back)return mid.map(m=>m.p)}
 return []};
const passes=(g,mid)=>mid.every(p=>nearest(g.L,g.at,p,1).off<.6);
const cook=async(g,a,b)=>{await heights(g);let R=shape(g,a,b);g.known={};if(R.ask.length){g.known=await measure(g,R.ask);R=shape(g,a,b,g.known)}return R};
const via=async(a,b,mid)=>roadLine((await askRoad(`route/v1/driving/${[xyOf(a),...mid,xyOf(b)].map(ll).join(';')}?overview=full&geometries=polyline&steps=true`)).routes[0]);
const store=(a,b,l)=>{const t=R=>R.time(R.D);l.sort((x,y)=>t(x)-t(y));l=l.filter(R=>t(R)<=t(l[0])*1.45&&R.D<=l[0].D*1.5).slice(0,4);l.tried=cache[a+'>'+b]?.tried;cache[a+'>'+b]=l;cache[b+'>'+a]=l.map(R=>shape(flipped(R.g),b,a,R.g.known));return l};
// Still a stop without a backup? Then look once for one of our highways where every stop has one
async function safer(a,b,ok){
 const key=a+'>'+b,out=cache[key];if(!out||out.tried)return false;out.tried=1;
 const mid=ownWay(a,b,ok);if(!mid.length||out.some(R=>passes(R.g,mid)))return false;
 try{store(a,b,[...out,await cook(await via(a,b,mid),a,b)]);return cache[key].length>out.length}catch{return false}}
'''%(json.dumps(where,ensure_ascii=False,separators=(',',':')),json.dumps(bare,separators=(',',':')),json.dumps(EXTRA,ensure_ascii=False,separators=(',',':')))
rep("globalThis.planB={",core+"globalThis.planB={EXTRA,findRoads,safer,ownWay,SPOT,WHERE,")
rep("const key=a+'>'+b;if(cache[key])return cache[key];","const key=a+'>'+b;if(cache[key])return cache[key];if(SPOT[a]||SPOT[b])return [];")
# ---------- the search boxes ----------
TOWNLIST=open(KIT+'/towns.json',encoding='utf8').read()
rep("const search=(id,items,none,extra=[])=>{","// About 3,500 Indian towns from GeoNames (CC BY 4.0), so towns work without the address search. By state, the biggest first\nconst TOWNLIST=Object.entries("+TOWNLIST+").flatMap(([s,l])=>l.split(';').map(x=>{const [n,a,b]=x.split('|');return {n,s,p:[+a,+b]}})).filter(x=>!(STATE[x.n]&&WHERE[x.n]&&gap(WHERE[x.n],x.p)<12));\n"+"""// Address search. Photon knows areas, landmarks and streets. If it doesn't answer, Open-Meteo still knows towns and villages
const clean=t=>String(t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[<>&"'`]/g,'').trim();
const webFind=async t=>{const go=async u=>{const c=new AbortController(),k=setTimeout(()=>c.abort(),7000);try{return await(await fetch(u,{signal:c.signal})).json()}finally{clearTimeout(k)}},v=encodeURIComponent(t);
 const m=t.match(/^\\s*(-?\\d+\\.\\d+)\\s*,\\s*(-?\\d+\\.\\d+)\\s*$/);if(m&&m[1]>6&&m[1]<37.5&&m[2]>68&&m[2]<97.5)return [{n:`Pin at ${(+m[1]).toFixed(4)}, ${(+m[2]).toFixed(4)}`,s:'Your coordinates',p:[+m[1],+m[2]]}];
 let l=[];
 try{const j=await go(`https://photon.komoot.io/api/?q=${v}&limit=12&lang=en&lat=20.5&lon=78.5&bbox=68,6,97.5,37.5`);
  l=j.features.filter(f=>f.properties.countrycode==='IN').map(({properties:q,geometry:g})=>({n:[q.name||[q.housenumber,q.street].filter(Boolean).join(' '),q.district||q.locality,q.city||q.county].map(clean).filter((x,i,a)=>x&&a.indexOf(x)===i).join(', '),s:clean(q.state),k:KIND[q.osm_value]||KIND[q.type]||'',p:[g.coordinates[1],g.coordinates[0]]}))}catch{}
 if(!l.length){const m=()=>go(`https://geocoding-api.open-meteo.com/v1/search?name=${v}&count=10&language=en&countryCode=IN`),j=await m().catch(m);
  l=(j.results||[]).map(q=>({n:[q.name,q.admin3||q.admin2].map(clean).filter((x,i,a)=>x&&a.indexOf(x)===i).join(', '),s:clean(q.admin1),p:[q.latitude,q.longitude]}))}
 return l.filter((x,i,a)=>x.n&&a.findIndex(y=>y.n===x.n&&y.s===x.s&&gap(y.p,x.p)<1.5)===i)};
let BIGS=null;const bigs=()=>{if(BIGS)return BIGS;const k={};BIGS=Object.values(PLACES).flat().filter(n=>WHERE[n]).map(n=>({n:short(n).replace(/ \\(.*/,''),p:WHERE[n]}));for(const x of TOWNLIST)if((k[x.s]=(k[x.s]||0)+1)<=8&&!BIGS.some(b=>gap(b.p,x.p)<12))BIGS.push(x);return BIGS};
const nearTo=x=>x.near??=(()=>{let b=null,d=1e9;for(const c of bigs()){if(c.n===x.n.split(',')[0]&&gap(c.p,x.p)<6)continue;const g=gap(c.p,x.p);if(g<d){d=g;b=c}}return b?{n:b.n,d}:{n:'',d:0}})();
const KIND={apartments:'Apartments',residential:'Residential area',suburb:'Area',neighbourhood:'Area',quarter:'Area',locality:'Area',village:'Village',hamlet:'Village',town:'Town',city:'City',hospital:'Hospital',school:'School',college:'College',university:'University',hotel:'Hotel',station:'Station',bus_station:'Bus stand',house:'Building',building:'Building',yes:'Building',mall:'Mall',district:'District',county:'District'};
const about=x=>{if(!x.p||/^Your/.test(x.s))return x.s;const q=nearTo(x),k=x.k||'';return [k,q.n&&!x.n.split(', ').slice(1).includes(q.n)?q.d<12?'near '+q.n:Math.round(q.d/5)*5+' km from '+q.n:'',x.s].filter(Boolean).join(' · ')};
let TWIN=null;const twins=()=>{if(!TWIN){TWIN={};for(const x of TOWNLIST)TWIN[x.n+x.s]=(TWIN[x.n+x.s]||0)+1}return TWIN};
const addSpot=x=>{let n=x.n;if(!n.includes(',')&&x.s&&!/^(Your|Where)/.test(x.s))n+=twins()[x.n+x.s]>1&&nearTo(x).n?', near '+nearTo(x).n:', '+x.s;if(SPOT[n]&&gap(SPOT[n],x.p)>.3&&!/^(Your|Where)/.test(x.s))n+=' (near '+nearTo(x).n+')';while(PLACES&&(STATE[n]&&!SPOT[n]||SPOT[n]&&gap(SPOT[n],x.p)>.3))n+=' ('+(x.s||'2')+')';SPOT[n]=x.p;STATE[n]=x.s;SHORT[n]=n.split(',')[0];FULL[n]=x.p.map(v=>v.toFixed(5)).join(',');
 for(const i of ['from','to'])if(![...$(i).options].some(o=>o.value===n))$(i).add(new Option(n,n));return n};
Object.assign(globalThis.planB,{webFind,addSpot});
const search=(id,items,none,extra=[])=>{const web=id!=='car';let ask=0,found={};""")
rep("const show=t=>{hits=find(t.trim()?[...items,...extra]:items,t);L.innerHTML=hits.map(","""const show=(t,again)=>{const w=t.trim();hits=find(w?[...items,...extra]:items,t);if(web&&!w)hits=[{n:'Use my location',s:'',me:1},...hits];
  if(web&&w.length>1){const have=hits.length?hits:[];hits=[...have,...TOWNLIST.filter(x=>{if(flat(x.n).startsWith(flat(w)))return true;const v=words(w),m=words(x.n);if(v.length<2||!m[0]?.startsWith(v[0]))return false;const z=[...m,...words(x.s),...words(nearTo(x).n)];return v.every(a=>z.some(b=>b.startsWith(a)))}).slice(0,have.length?6:8)]}
  let wait=false;if(web&&w.length>2){if(found[w])hits=[...hits.slice(0,6),...found[w].filter(x=>!hits.slice(0,6).some(h=>h.p&&gap(h.p,x.p)<4&&x.n.split(',')[0]===h.n||h.n===x.n||WHERE[h.n]&&!PART[h.n]&&x.n.split(',')[0]===h.n&&gap(WHERE[h.n],x.p)<6))];
   else{wait=true;if(!again){const k=++ask;setTimeout(()=>{if(k===ask)webFind(w).then(l=>{found[w]=l;if(k===ask&&!L.hidden&&q.value.trim()===w)show(q.value,1)},()=>{found[w]=[];if(k===ask&&!L.hidden&&q.value.trim()===w){show(q.value,1);if(!hits.length)L.innerHTML=`<li role='presentation' class='no'>The address search isn't answering. Check your internet, or pick a big town from the list.</li>`}delete found[w]})},450)}}}
  const many=new Set(hits.map(x=>x.n.split(',')[0])).size<hits.length;
  L.innerHTML=hits.map(""")
rep("""`<li role="presentation" class="no">${none}</li>`;""","""(wait?'':`<li role="presentation" class="no">${none}</li>`);if(web)hits.forEach((x,i)=>{if(x.p){const m=L.children[i]?.querySelector('small'),t=about(x);if(m)m.textContent=t;else L.children[i].insertAdjacentHTML('beforeend',` <small>${t}</small>`)}});if(web&&w&&many&&!wait)L.insertAdjacentHTML('beforeend','<li role="presentation" class="no">Not the right one? Add the city or district, like "adarsh nagar pune".</li>');if(wait)L.insertAdjacentHTML('beforeend','<li role="presentation" class="no">Searching all of India…</li>');""")
rep("const pick=x=>{const p=PART[x],","""const take=h=>{if(h.me){close();q.value='Finding you…';if(!navigator.geolocation){q.value='';return}
   navigator.geolocation.getCurrentPosition(g=>{const p=[g.coords.latitude,g.coords.longitude];if(p[0]<6||p[0]>37.5||p[1]<68||p[1]>97.5){q.value=S.value;$('msg').innerHTML='<p>Your location is outside India, so type a place instead.</p>';return}
    pick(addSpot({n:'My location',s:'Where you are',p}))},()=>{q.value=S.value;$('msg').innerHTML="<p>We couldn't get your location. Allow it in your browser, or type an address.</p>"},{enableHighAccuracy:true,timeout:15000,maximumAge:60000})}
  else pick(h.p?addSpot(h):h.n)};
 const pick=x=>{ask++;const p=PART[x],""")
rep("pick(hits[on].n);q.blur()","{const h=hits[on];q.blur();take(h)}")
rep("pick(hits[li.dataset.i].n);q.blur()","{const h=hits[li.dataset.i];q.blur();take(h)}")
rep("No match. We cover 98 places, from Srinagar and Siliguri down to Kanyakumari. Try a bigger town nearby.","Nothing found. Check the spelling, or try the area, a landmark or the nearest town.",2)
rep('enterkeyhint="done" placeholder="Type or choose">','enterkeyhint="done" placeholder="Address, area or town">',2)
# ---------- planning ----------
rep(" const both=o.from&&o.to,one="," const both=o.from&&o.to,any=both&&(SPOT[o.from]||SPOT[o.to]),key=o.from+'>'+o.to,wait=any&&!cache[key];\n const one=")
rep("far=both&&!one&&!roadsOf(o.from,o.to).length","far=both&&!one&&!wait&&!roadsOf(o.from,o.to).length")
rep("km=both&&!far?one?0:","km=both&&!far&&!wait?one?0:")
rep(" const msg=$('msg');msg.innerHTML='';",""" const msg=$('msg');msg.innerHTML='';
 if(wait&&!one&&bad!==key){findRoads(o.from,o.to).then(()=>{if(place('from')+'>'+place('to')===key)go()},()=>{if(place('from')+'>'+place('to')===key){bad=key;go();bad=''}})}""")
rep("let evs=[],last=null,o,","let bad='',evs=[],last=null,o,")
rep(" if(far){$('out').hidden=true;",""" if(wait){$('out').hidden=true;
  if(bad===key){msg.innerHTML="<p><b>We couldn't get the road for this trip.</b> The free map service may be busy or your internet may be off. You can also pick the nearest big town from the list, which works without it.</p><button type=\\"button\\" id=\\"again\\">Try again</button>";$('again').onclick=()=>{bad='';go()}}
  else{msg.className='ok';msg.innerHTML='<p><b>Finding the real road…</b> This can take 5 to 15 seconds.</p>'}
  return}
 if(far){$('out').hidden=true;""")
rep("  opts=choices(all,lim,bud);if(chosen>=opts.length)chosen=0}","""  opts=choices(all,lim,bud);if(chosen>=opts.length)chosen=0;
  // No plan, or a stop without a backup? Then look for a safer way too, and plan again if there is one
  if(any&&!cache[key].tried&&(!opts.length||opts[0].r.items.some(i=>!i.safe))){const q={...o};safer(o.from,o.to,(x,y,R)=>{const n=roadsOf(x,y).indexOf(R),t=trip({...q,from:x,to:y,road:n,goal:'balance'},[]);return !t.fail&&t.items.filter(i=>!i.safe).length<(opts[0]?.r.items.filter(i=>!i.safe).length??9)}).then(y=>{if(y&&place('from')+'>'+place('to')===key&&!evs.length)go()})}}""")
rep(":allPlans({...o,soc:100,end:10}).length?",":any?(()=>{const R=routeOf(o.from,o.to,0),c=R.chargers.map(x=>x.d);let w=0,at=0,p=0;for(const d of [...c,R.D]){if(d-p>w){w=d-p;at=p}p=d}return `<p><b>We can't plan this trip yet.</b> It's ${R.D} km, and we know ${c.length||'no'} charger${c.length===1?'':'s'} along the road${w>60?`, with a gap of about ${Math.round(w)} km ${at?`after km ${Math.round(at)}`:'from the start'}`:''}. ${allPlans({...o,soc:100,end:10}).length?'It works if you start with more battery, or arrive with less.':\"Another app may show chargers that we don't have.\"}</p>`})():allPlans({...o,soc:100,end:10}).length?".replace('\\"','"'))
rep("  const sh=shut(r,o.road);","  if(any)$('via').insertAdjacentHTML('beforeend','<span class=\"note\">This road comes from open map data, so times and tolls are rougher than on our own highways. Google Maps will show you the exact way.</span>');\n  const sh=shut(r,o.road);")
# ---------- wording ----------
rep('<p id="needs"></p><p>','<p id="needs"></p><p>New: start and end anywhere in India. Type an address, area, landmark or village, or use your location. We find the real road, but some areas have few chargers on our lists.</p><p>')
# ---------- credits ----------
rep("contributors. Everywhere else, charger names,","contributors (<a href=\"https://www.openstreetmap.org/fixthemap\" target=\"_blank\" rel=\"noopener\">fix the map</a>). When you type an address, what you type goes to <a href=\"https://photon.komoot.io\" target=\"_blank\" rel=\"noopener\">Photon by komoot</a> or <a href=\"https://open-meteo.com\" target=\"_blank\" rel=\"noopener\">Open-Meteo</a> (place names from <a href=\"https://www.geonames.org\" target=\"_blank\" rel=\"noopener\">GeoNames</a>, CC BY 4.0), and your start and end go to the <a href=\"https://routing.openstreetmap.de/about.html\" target=\"_blank\" rel=\"noopener\">FOSSGIS route service</a>. Hills come from Open-Meteo. We don't keep any of it. Everywhere else, charger names,")
if not LIVE:
    rep('<meta name="theme-color"','<meta name="robots" content="noindex"><meta name="theme-color"');rep('<span class="demo">Real','<span class="demo">Test copy: real')
import os;os.makedirs(os.path.dirname(OUT),exist_ok=True);open(OUT,'w',encoding='utf8').write(s);print(OUT,len(s.encode()))
