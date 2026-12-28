# Builds the site.  python3 build.py test  -> out/test.html      python3 build.py live -> out/index.html
# base.html is the planner with the 35 measured highways. This adds address search, real roads and the chargers in extra.json
# Any start and end: address search, my location, and the real road between them. Reads the page from patch2, writes a test copy
import json,sys,os
KIT=os.path.dirname(os.path.abspath(__file__));LIVE=sys.argv[1:]==['live'];SRC=KIT+'/base.html';OUT=KIT+('/out/index.html' if LIVE else '/out/test.html')
s=open(SRC,encoding='utf8').read();P=json.load(open(KIT+'/pos14.json'))
# Nine chargers on our own highways that only had a km number. These spots come from that number and the ones on either side, or from the town in the address, so they are right to a kilometre or so
P['C'].update({'t7m':[17.1502,79.5771],'mnr':[19.6891,72.9087],'j28345':[23.2830,72.7591],'x1':[18.8109,73.2821],'mur':[29.0327,77.0721],'x2':[18.7014,73.6880],'gbr':[19.298,72.893],'h3221':[26.06,82.30],'j17651':[15.812,73.868]})
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
import subprocess,re
# Chargers that aren't on one of our own highways: only a spot, no km. See extra.json. Used for every trip that goes through the route service
EXTRA=json.load(open(KIT+'/extra.json',encoding='utf8')) if os.path.exists(KIT+'/extra.json') else []
# They go into chargers.js, which the planner and the map page both load. One row each, to keep it small
import hashlib
# Today's names for towns that GeoNames lists under an old or misspelled name. Used for the search list and for the places of the chargers
NEW={'Seven Pagodas':'Mahabalipuram','Negapatam':'Nagapattinam','Dohad':'Dahod','Belgaum':'Belagavi','Mysore':'Mysuru','Gulbarga':'Kalaburagi','Bellary':'Ballari','Shimoga':'Shivamogga','Tumkur':'Tumakuru','Hospet':'Hosapete','Hubli':'Hubballi','Mangalore':'Mangaluru','Chikmagalur':'Chikkamagaluru','Allahabad':'Prayagraj','Ahmadnagar':'Ahilyanagar','Osmanabad':'Dharashiv','Palghat':'Palakkad','Amarnath':'Ambarnath','Adur':'Adoor','Kalpatta':'Kalpetta','Vadigenhalli':'Vijayapura (Devanahalli)','Devanhalli':'Devanahalli','Dehra Dun':'Dehradun','Raj-Nandgaon':'Rajnandgaon','Cuddapah':'Kadapa','Dhulia':'Dhule','Chittaurgarh':'Chittorgarh','Gurgaon':'Gurugram','Bhubaneshwar':'Bhubaneswar','Haora':'Howrah','Barddhaman':'Bardhaman','Darjiling':'Darjeeling','Cochin':'Kochi','Savantvadi':'Sawantwadi','Teni':'Theni','Raurkela':'Rourkela','Nowrangapur':'Nabarangpur','Panjim':'Panaji',
 'Dhuburi':'Dhubri','Punch':'Poonch','Rajaori':'Rajouri','Baramula':'Baramulla','Monghyr':'Munger','Dinapore':'Danapur','Saugor':'Sagar','Murwara':'Katni','Tellicherry':'Thalassery','Badagara':'Vadakara','Tanjore':'Thanjavur','Hoshangabad':'Narmadapuram','Shahjanpur':'Shahjahanpur','Dhaulpur':'Dholpur','Kulu':'Kullu','Dharamsala':'Dharamshala','Naini Tal':'Nainital','Maler Kotla':'Malerkotla','Sabrum':'Sabroom','Kyelang':'Keylong','Koch Bihar':'Cooch Behar','Sibsagar':'Sivasagar','Bhadrakh':'Bhadrak','Paradip Garh':'Paradip','Bahraigh':'Bahraich','Ganganagar':'Sri Ganganagar','Alipur Duar':'Alipurduar','Along':'Aalo','Chanda':'Chandrapur'}
def today(a):
    for o,n in NEW.items():
        if o!='Along' and o in a: a=re.sub(r'(^|near |from |, )'+re.escape(o)+r'(?=$|,)',lambda m:m[1]+n,a)
    m=re.match(r'(.+), near (.+)$',a);return m[2] if m and m[1][:6]==m[2][:6] and abs(len(m[1])-len(m[2]))<3 else a
for e in EXTRA: e['area']=today(e['area'])
CO=sorted({e['co'] for e in EXTRA});SN=sorted({e['seen'] for e in EXTRA});num=lambda t:[round(float(x),5) for x in t.split(',')]
def row(e):
    r=[e['id'],e['name'],e['area'],CO.index(e['co']),e['kw'],e['plugs'],0 if e['guess'] else e['price'],*num(e.get('p') or e['q']),e['src'],SN.index(e['seen']),e['q'] if e.get('p') else '',1 if e.get('as') else 0]
    while r[-1] in ('',0) and len(r)>11:r.pop()
    return r
# Chargers along our own 35 highways that came later (tools/own_measure.js): the government's list and ChargeZone's own pages. [row, km on our road, extra km one way, extra km the other way]
AT_ROW={e['id']:i for i,e in enumerate(EXTRA)};OWNNEW=[[AT_ROW[i],*z] for i,*z in (json.load(open(KIT+'/data/own_new.json')) if os.path.exists(KIT+'/data/own_new.json') else []) if i in AT_ROW]
CJS='// Fast chargers in India, apart from the ones that are built into the page. own: the ones of these along our own 35 highways, as [row, km on our road, extra km one way, extra km the other way]. Sources and dates are in README.md\nvar CHARGERS='+json.dumps({'co':CO,'seen':SN,'rows':[row(e) for e in EXTRA],'own':OWNNEW},ensure_ascii=False,separators=(',',':')).replace('],[','],\n[')+';\n'
VER=hashlib.sha1(CJS.encode()).hexdigest()[:8]
rows=json.loads(subprocess.run(['node','-e',"const B=require('"+KIT+"/load.js')('"+SRC+"');console.log(JSON.stringify(B.REAL.map(r=>[r.id.split('-')[0],r.q])))"],capture_output=True,text=True).stdout)
bare={i:[round(x,4) for x in P['C'][i]] for i,q in rows if not re.match(r'^[\d.]+,[\d.]+$',q or '') and P['C'].get(i)}
r4=lambda v:[round(x,4) for x in v]
where={k:r4(v) for k,v in {**P['T'],**P['P']}.items() if v}
where.update({'Panvel':[18.9894,73.1175],'Krishnagiri':[12.53,78.21],'Suryapet':[17.14,79.62],'Ambala':[30.378,76.777],'Mathura':[27.49,77.67],'Akola':[20.70,77.01],'Amravati':[20.93,77.75],'Tumakuru':[13.34,77.10],'Chitradurga':[14.23,76.40],'Hassan':[13.00,76.10],'Gundlupet':[11.81,76.69],'Palakkad':[10.78,76.65],'Villupuram':[11.94,79.49],'Jalna':[19.84,75.88],'Ongole':[15.50,80.05],'Ahilyanagar':[19.09,74.74],'Kharagpur':[22.33,87.32],'Roorkee':[29.87,77.89],'Nipani':[16.40,74.38],'Gudalur':[11.503,76.492]})
# Points on the main roads inside India, near the corners of the border: from the route service's own lines (28 Dec 2026). The number is the direction of the road, None on hill roads
GATES=[[26.4521,84.4605,115],[26.2918,85.1404,155],[25.8104,87.6223,76],[26.0483,87.8943,43],[26.2893,88.2338,58],[26.4504,88.1270,160],[26.2241,87.8008,45],[23.4943,88.4505,10],[24.6906,87.9225,177],[25.1245,88.1511,25],[25.6711,88.0800,149],
 [26.5658,88.9294,59],[26.4763,89.4133,110],[26.4728,89.7966,96],[26.5573,90.3071,98],[26.4166,90.9738,169],[25.9287,91.8741,158],[25.4793,92.2182,None],[24.9266,92.6501,None],[24.5139,92.3264,None],[24.1105,91.8722,None],[24.4346,92.7339,None],[26.1068,90.5722,None],[25.3999,88.4396,None],
 [28.8138,79.8856,None],[26.7976,82.4645,90],[26.8253,82.8313,88],[26.7361,83.6393,90],[24.7856,93.6976,None],[24.3381,93.6888,None],[23.9356,93.2129,None],[23.6658,92.9716,None]]
core=r'''
// ---------- Any start and end ----------
// SPOT: places the driver searched for. WHERE: the places and areas we already know. AT: chargers whose link goes to an address
const SPOT={},WHERE=@WHERE@,AT=@AT@;
const rad=Math.PI/180,gap=(a,b)=>{const x=(b[1]-a[1])*Math.cos((a[0]+b[0])/2*rad),y=b[0]-a[0];return Math.hypot(x,y)*111.19};
const xyOf=n=>SPOT[n]||WHERE[n];
// Which way the km numbers of our measured highways run at each charger, and whether that road is an expressway
const EXPWAY=/Samruddhi|Expressway|\bNE-? ?\d|\bME-? ?\d/i,OWNEXP=['Delhi>Bandikui','Delhi>Agra','Agra>Lucknow','Amane>Sinnar','Sinnar>Kopargaon','Kopargaon>Maliwada','Maliwada>Jalna','Jalna>Nagpur','Delhi>Rampur Maniharan','Rampur Maniharan>Dehradun'],EITHER=['Panvel>Lonavala','Lonavala>Pune','Bengaluru>Mysuru'];
const PACK=globalThis.CHARGERS||{rows:[]},EXTRA=PACK.rows.map(([id,name,area,co,kw,plugs,price,a,b,src,seen,q,as])=>({id,name,area,co:PACK.co[co],kw,plugs,price:price||24,guess:!price,q:q||a.toFixed(5)+','+b.toFixed(5),p:[a,b],src,seen:PACK.seen[seen],as}));
// The chargers along our own highways that came later (the government's list, ChargeZone's own pages), measured like the others: [row in EXTRA, km on our road, extra km one way, extra km the other way]
{const n={};for(const [i,km,s,m] of PACK.own||[]){const e=EXTRA[i],k=n[e.id]=(n[e.id]||0)+1;REAL.push({...e,id:k>1?e.id+'-'+k:e.id,km,s,n:m,real:1})}}
let SITES=null;
const sites=()=>{if(SITES)return SITES;SITES=[];
 for(const r of ROADS){const k=r[0]+'>'+r[1],b=REALROADS[k];if(b==null)continue;
  const l=REAL.filter(c=>c.km>=b&&c.km<b+r[2]).map(c=>({c,p:/^[\d.]+,[\d.]+$/.test(c.q)?c.q.split(',').map(Number):AT[idOf(c)]})).filter(x=>x.p).sort((x,y)=>x.c.km-y.c.km);
  const ends=[{c:{km:b},p:WHERE[r[0]]},{c:{km:b+r[2]},p:WHERE[r[1]]}].filter(x=>x.p),all=[...l,...ends].sort((x,y)=>x.c.km-y.c.km);
  for(const x of l){const lo=all.findLast(y=>y.c.km<x.c.km-4)||x,hi=all.find(y=>y.c.km>x.c.km+4)||x;
   SITES.push({c:x.c,p:x.p,dir:lo===hi?null:[(hi.p[1]-lo.p[1])*Math.cos(x.p[0]*rad),hi.p[0]-lo.p[0]],road:k})}}
 for(const c of EXTRA)SITES.push({c:{...c,real:1},p:c.p,dir:null,road:''});
 return SITES};
// The ones that can be within 6 km of a road, so we don't measure the whole of India each time
const cell=(a,b)=>Math.floor(a*10)*10000+Math.floor(b*10);
const cellsOf=L=>{const k=new Set(),add=(a,b)=>{for(const i of [-1,0,1])for(const j of [-1,0,1])k.add(cell(a+i/10,b+j/10))};
 L.forEach((p,i)=>{add(...p);const o=L[i-1];if(o){const n=Math.floor(gap(o,p)/5);for(let j=1;j<n;j++)add(o[0]+(p[0]-o[0])*j/n,o[1]+(p[1]-o[1])*j/n)}});return k};
// The towns on a road (within 4 km), the biggest of their state first. The page fills ALONG
let ALONG=[];
const townsOn=g=>g.T??=(()=>{const k=cellsOf(g.L);return ALONG.filter(x=>k.has(cell(...x.p))).map(x=>({n:x.n,r:x.r,...nearest(g.L,g.at,x.p,4)})).filter(x=>x.off<4).sort((x,y)=>x.r-y.r)})();
const beside=g=>g.S??=(()=>{const L=g.L,k=cellsOf(L);
 const out=[];for(const z of sites())if(k.has(cell(...z.p))){const id=idOf(z.c),q=(g.N??=new Map()).get(id)||nearest(L,g.at,z.p,6);g.N.set(id,q);if(q.off<=6)out.push({z,id,q})}return out})();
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
 for(const {z,id,q} of beside(g)){
  const e=isExp(q.d),p0=spotAt(L,at,Math.max(0,q.d-2)),p1=spotAt(L,at,Math.min(D,q.d+2)),v=[(p1[1]-p0[1])*Math.cos(p0[0]*rad),p1[0]-p0[0]],
   cos=z.dir?(v[0]*z.dir[0]+v[1]*z.dir[1])/(Math.hypot(...v)*Math.hypot(...z.dir)||1):0,m=cos>0?z.c.s:z.c.n,same=EITHER.includes(z.road)||e===OWNEXP.includes(z.road);
  // Our own measurement counts if the route really runs along that highway there
  const ok=Math.abs(cos)>.6&&same&&2*q.off<=m+1.5,x=ok?m:known?.[id]??(e?99:2.6*q.off+1);
  if(!best[id]||ok&&!best[id].ok||ok===best[id].ok&&x<best[id].x)best[id]={q,ok,x,c:z.c,p:z.p,e};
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
 for(const id in best){const b0=best[id];const soft=!b0.ok&&known?.[id]==null;if(soft&&b0.q.off<5.6)ask.push({id,p:b0.p,d:b0.q.d,off:b0.q.off,e:b0.e});if(b0.x<=FAR&&CHECKS[id]?.[0]!=='down')ch.push({...b0.c,est:soft?1:0,d:Math.round(Math.min(D-.2,Math.max(.2,b0.q.d))*10)/10,x:Math.round(b0.x*10)/10,check:CHECKS[id]})}
 ch.sort((x,y)=>x.d-y.d);ch.forEach((c,i)=>{if(i&&c.d<=ch[i-1].d)c.d=Math.round((ch[i-1].d+.1)*10)/10});
 for(const c of ch){c.near=ch.filter(y=>y.x<=NEARBY&&y.d>c.d&&y.d<=c.d+15).length;c.rel=64+6*Math.min(5,c.near)+(c.check?6:0)-(c.src==='b'?10:0)}
 const f=(k,z)=>{let i=1;while(i<pts.length-1&&pts[i].d<k)i++;const p=pts[i-1],q=pts[i];return p[z]+(q[z]-p[z])*(k-p.d)/(q.d-p.d||1)};
 const big=[['the Samruddhi Expressway',/Samruddhi/i],['the Yamuna Expressway',/Yamuna/i],['the Agra-Lucknow Expressway',/Agra.*Lucknow.*Exp/i],['the Delhi-Dehradun Expressway',/Delhi.*Dehradun.*Exp/i],['the Delhi-Mumbai Expressway',/(Delhi|Vadodara).*Mumbai.*Exp|Mumbai.*Vadodara.*Exp/i],['the Ganga Expressway',/Ganga Exp/i],['the Purvanchal Expressway',/Purvanchal/i]]
  .map(([n,r])=>{const l=legs.filter(l=>r.test(l.n));return l.reduce((q,l)=>q+l.b-l.a,0)>({'the Yamuna Expressway':100,'the Delhi-Dehradun Expressway':110,'the Agra-Lucknow Expressway':200}[n]||60)&&{n,d:l[0].a}}).filter(Boolean);
 const on7=[...towns.filter(w=>!JOINS.includes(w.n)&&w.d>12&&w.d<D-12),...big];
 // Few places that we know on the way? Then also the bigger towns it passes, so that people can tell the roads apart
 if(on7.length<3&&D>60)for(const w of townsOn(g))if(on7.length<5&&w.d>12&&w.d<D-12&&w.n!==a&&w.n!==b&&!on7.some(z=>z.n===w.n||Math.abs(z.d-w.d)<Math.max(20,D/7)))on7.push(w);
 let seen=on7.sort((x,y)=>x.d-y.d).map(w=>w.n);if(seen.length>7){const m=big.map(x=>x.n),o=seen.filter(n=>!m.includes(n)),z=Math.max(1,7-m.length),k=o.filter((_,i)=>[...Array(z)].some((_,q)=>Math.round((q+.5)*o.length/z-.5)===i));seen=seen.filter(n=>m.includes(n)||k.includes(n))}
 const near2=(p,r)=>{const q=nearest(L,at,p,r);return q.off<r?q.d:null},band=near2([11.70,76.62],4),gud=near2([11.503,76.492],3),oot=near2(WHERE.Ooty,8);
 const toll=own.reduce((q,o)=>q+o.toll,0)+legs.reduce((q,l)=>q+(l.b-l.a-own.reduce((w,o)=>w+Math.max(0,Math.min(o.b,l.b)-Math.max(o.a,l.a)),0))*(/Samruddhi|Mumbai.*Pune.*Exp|Yashwantrao/i.test(l.n)?0:l.e?2.2:/\bNH/.test(l.n)&&l.m&&(l.b-l.a)/l.m*60>=70?1.3:0),0);
 return {D:Math.round(D),pts,forest:band==null?null:[Math.max(0,band-8),band+8],toll:Math.round(toll/5)*5,chargers:ch.filter(c=>c.d<Math.round(D)),gud:gud!=null&&oot!=null&&Math.min(oot,D-oot)<12?gud:null,left:[],via:towns.map(w=>w.n),by:seen,time:k=>f(k,'t'),up:k=>f(k,'up'),any:1,own:0,ask,g};
}
// Roads that leave India don't count, and the map service often takes a short cut through Nepal or Bangladesh. LAND: India and the sea around it, about 3 km wider than the border.
// GATES: points on the main roads inside India, near the corners of the border, with the direction of the road there (degrees) if its two sides are apart
const LAND=line(@LAND@),GATES=@GATES@;
const within=p=>{let c=false;for(let i=0,j=LAND.length-1;i<LAND.length;j=i++){const a=LAND[i],b=LAND[j];if((a[0]>p[0])!==(b[0]>p[0])&&p[1]<(b[1]-a[1])*(p[0]-a[0])/(b[0]-a[0])+a[1])c=!c}return c};
const away=(g,a,b)=>{let n=0;for(let d=a;d<b;d+=2)if(!within(spotAt(g.L,g.at,d)))n+=2;return n},abroad=g=>(g.out??=away(g,0,g.km))>6;
// NOWAY: trips without a road, and why. CROSS: trips where the quickest road leaves India. SHUT: hops that go through another country
const NOWAY={},CROSS=new Set(),SHUT=new Set(),hopOf=(p,q)=>[ll(p),ll(q)].sort().join();
const isle=p=>p[1]>91.5&&p[0]<14.6?'the Andaman and Nicobar Islands':p[1]<74.3&&p[0]<12.7?'Lakshadweep':'';
const plain=(p,q)=>{const n=Math.ceil(gap(p,q)/8);let out=0;for(let i=1;i<n;i++)if(!within([p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n])&&++out>1)return false;return true};
// The shortest way from p to q past those points, with every hop inside India
function gates(p,q){const N=[p,...GATES,q],Z=N.length-1,cost=N.map(()=>1e9),way=[],done=[];cost[0]=0;
 for(;;){let i=-1;for(let j=0;j<=Z;j++)if(!done[j]&&cost[j]<1e9&&(i<0||cost[j]<cost[i]))i=j;if(i<0)return [];if(i===Z)break;done[i]=1;
  for(let j=1;j<=Z;j++){const v=cost[i]+gap(N[i],N[j])+40;if(!done[j]&&v<cost[j]&&!SHUT.has(hopOf(N[i],N[j]))&&plain(N[i],N[j])){cost[j]=v;way[j]=i}}}
 const l=[];for(let j=way[Z];j>0;j=way[j])l.unshift(N[j]);return l}
const OSRM='https://routing.openstreetmap.de/routed-car/';let turnAt=0;
// The route service allows one question a second
const askOnce=async u=>{const now=Date.now(),t=Math.max(now,turnAt);turnAt=t+1200;if(t>now)await new Promise(r=>setTimeout(r,t-now));const c=new AbortController(),k=setTimeout(()=>c.abort(),25000);
 try{const r=await fetch(OSRM+u,{signal:c.signal}),j=await r.json();if(j.code!=='Ok')throw Error(j.code||r.status);return j}finally{clearTimeout(k)}};
// It's a free service and it misses a question now and then, so ask up to three times. "No road" is an answer, so that counts at once. missed: questions that stayed open
let missed=0;
const askRoad=async u=>{const t=Date.now();for(let i=0;;i++)try{return await askOnce(u)}catch(e){if(/^(No|Inv|Too)/.test(e.message))throw e;if(i>1||Date.now()-t>12000){missed++;throw e}await new Promise(r=>setTimeout(r,700*(i+1)))}};
const ll=p=>p[1].toFixed(5)+','+p[0].toFixed(5);
const roadLine=r=>{const L=line(r.geometry),km=r.distance/1000,at=walk(L,km);return {L,km,at,steps:r.legs.flatMap(l=>l.steps).filter(s=>s.distance>0).map(s=>[s.distance/1000,s.duration/60,(s.ref||'')+' '+(s.name||'')])}};
const heights=async g=>{const n=Math.min(100,Math.max(12,Math.round(g.km/2))),l=[...Array(n)].map((_,i)=>spotAt(g.L,g.at,g.km*i/(n-1)));
 try{const c=new AbortController(),k=setTimeout(()=>c.abort(),9000),r=await fetch(`https://api.open-meteo.com/v1/elevation?latitude=${l.map(p=>p[0].toFixed(3))}&longitude=${l.map(p=>p[1].toFixed(3))}`,{signal:c.signal});clearTimeout(k);const j=await r.json();if(j.elevation?.length===n)g.h=j.elevation}catch{}
 if(!g.h)try{const c=new AbortController(),k=setTimeout(()=>c.abort(),9000),r=await fetch('https://valhalla1.openstreetmap.de/height?json='+encodeURIComponent(JSON.stringify({shape:l.map(p=>({lat:+p[0].toFixed(4),lon:+p[1].toFixed(4)}))})),{signal:c.signal});clearTimeout(k);const j=await r.json();if(j.height?.length===n&&j.height.every(x=>x!=null))g.h=j.height}catch{}
 return g};
const flipped=g=>({F:g,keep:g.keep,out:g.out,L:[...g.L].reverse(),km:g.km,at:g.at.map(x=>g.km-x).reverse(),steps:[...g.steps].reverse(),h:g.h&&[...g.h].reverse(),known:{},S:g.S?.map(({z,id,q})=>({z,id,q:{d:g.km-q.d,off:q.off}}))});
// How far is it really to chargers we haven't measured for this road? One question for up to 30 of them.
// A pump right beside a divided road can come out too far, because the map often misses the gaps where people turn round. So those count as 8 km at most
const measure=async(g,l)=>{l=[...l].sort((x,y)=>x.d-y.d);const out={};if(!l.length)return out;const pts=l.flatMap(x=>[spotAt(g.L,g.at,Math.max(0,x.d-12)),x.p,spotAt(g.L,g.at,Math.min(g.km,x.d+12))]);
 const j=await askRoad(`route/v1/driving/${pts.map(ll).join(';')}?overview=false`),r=j.routes[0].legs;
 // One spot on a road that's cut off makes the service move the other points far away, and then a leg comes out shorter than the straight line. So those keep a careful estimate
 const far=(i,h)=>r[3*i+h].distance/1000<gap(pts[3*i+h],pts[3*i+h+1])*.98-.6;
 l.forEach((x,i)=>{if(far(i,0)||far(i,1)){out[x.id]=x.e?99:Math.round((2.6*x.off+1)*100)/100;return}const v=Math.max(.2,(r[3*i].distance+r[3*i+1].distance)/1000-(Math.min(g.km,x.d+12)-Math.max(0,x.d-12)));out[x.id]=Math.round((x.off<.3&&!x.e?Math.min(v,8):v)*100)/100});
 return out};
// Which ones to measure first: the closest of every 12 km, so that no part of the road is left out
const spread=(ask,n)=>{const w={},out=[];for(const x of [...ask].sort((x,y)=>x.off-y.off))(w[Math.floor(x.d/12)]??=[]).push(x);
 for(let i=0,more=1;more&&out.length<n;i++){more=0;for(const l of Object.values(w).filter(l=>l[i]).sort((x,y)=>x[i].off-y[i].off)){more=1;if(out.length<n)out.push(l[i])}}return out};
const pending={};
// Look up the real roads between two places and keep them, so the planner can use them like our own
async function findRoads(a,b){
 const key=a+'>'+b;if(pending[key])return pending[key];if(cache[key]?.length)return cache[key];
 return pending[key]=(async()=>{try{
  const A=xyOf(a),B=xyOf(b),two=n=>/^Pin at/.test(n)?n:n.split(',')[0],no=t=>{NOWAY[key]=NOWAY[b+'>'+a]=t;throw Error('NoRoad')};
  if(NOWAY[key])no(NOWAY[key]);
  if(isle(A)!==isle(B))no(`There's no road to ${isle(A)||isle(B)}. You can only get there by ship or by air.`);
  if(!within(A)||!within(B))no(`${two(within(A)?b:a)} isn't in India, and we only plan trips inside India.`);
  const get=async(mid=[],n=3)=>{const j=await askRoad(`route/v1/driving/${[A,...mid,B].map(ll).join(';')}?overview=full&geometries=polyline&steps=true${mid.length?'':'&alternatives='+n}`).catch(e=>{if(/^No/.test(e.message))no(`The map doesn't show a road from ${two(a)} to ${two(b)}.`);throw e}),w=j.waypoints||[];
   // The map service starts from the closest road that it can use. Far away? Then there's no road to that place
   for(const [x,n] of [[w[0],a],[w.at(-1),b]])if(x?.distance>12e3)no(`The map doesn't show a road to ${two(n)}. The closest one it can use is about ${Math.round(x.distance/1000)} km away.`);
   return j.routes.map(roadLine)};
  let gs=await get();
  if(gs.some(abroad)){CROSS.add(key).add(b+'>'+a);gs=gs.filter(g=>!abroad(g));if(!gs.length){SHUT.add(hopOf(A,B));const l=gates(A,B),g=l.length&&await via(a,b,l);if(!g||abroad(g))no(`We couldn't find a road that stays inside India. The quickest one on the map goes through another country.`);gs=[g]}}
  // The Kalhatti road to Ooty past Masinagudi is closed or limited for tourist cars, so go through Gudalur
  if(gs.some(g=>nearest(g.L,g.at,[11.568,76.640],2).off<2&&nearest(g.L,g.at,WHERE.Ooty,8).off<8))gs=await get([WHERE.Gudalur]);
  gs=gs.filter((g,i)=>!i||g.km<=gs[0].km*1.3);
  gs=gs.slice(0,2);const mid=ownWay(a,b);if(mid.length&&!gs.some(g=>passes(g,mid)))try{gs.push(await via(a,b,mid))}catch{}
  const out=await Promise.all(gs.map(g=>cook(g,a,b)));
  store(a,b,out);await warm(a,b);return cache[key]}finally{delete pending[key]}})();
}
// The way one of our own highways goes, by passing a few of its chargers. The map service doesn't know about traffic or slow hills, so its quickest road isn't always the one people take
const ownWay=(a,b,ok=()=>true)=>{const A=xyOf(a),B=xyOf(b),all=Object.values(PLACES).flat().filter(x=>WHERE[x]),by=P=>all.map(x=>({x,k:gap(WHERE[x],P)})).filter(y=>y.k<130).sort((p,q)=>p.k-q.k).slice(0,4),spot=c=>/^[\d.]+,[\d.]+$/.test(c.q)?c.q.split(',').map(Number):AT[idOf(c)],full=gap(A,B),L=[];
 if(full<60)return [];
 for(const p of by(A))for(const q of by(B))if(p.x!==q.x&&p.k+q.k<full)for(const R of ownRoads(p.x,q.x)){if(!R.own||!ok(p.x,q.x,R))continue;L.push({R,t:R.time(R.D)+(p.k+q.k)*1.35*1.3})}
 L.sort((x,y)=>x.t-y.t);
 for(const {R} of L.slice(0,6)){const l=R.chargers.filter(c=>c.x<=.6&&spot(c)).map(c=>({c,p:spot(c)})).filter(({p})=>{const u=gap(A,p),v=gap(p,B);return u>25&&v>25&&u+v<full*1.35}),n=Math.min(8,Math.max(2,Math.round(R.D/110))),mid=[];
  for(let i=0;i<n;i++){const d=R.D*(i+.5)/n,m=l.reduce((m,c)=>!m||Math.abs(c.c.d-d)<Math.abs(m.c.d-d)?c:m,null);if(m&&!mid.includes(m))mid.push(m)}
  // They must lie in order, without going back
  let back=0,z=A;for(const m of mid.sort((x,y)=>x.c.d-y.c.d)){if(gap(m.p,B)>gap(z,B)+30)back=1;z=m.p}
  if(mid.length&&!back)return mid.map(m=>m.p)}
 return []};
const passes=(g,mid)=>mid.every(p=>nearest(g.L,g.at,p,1).off<.6);
const cook=async(g,a,b)=>{g.known={};await heights(g);return shape(g,a,b,g.known)};
// First look at the chargers along the roads from a to b: the closest ones of every 12 km
const warm=async(a,b)=>{let any=0;for(const R of cache[a+'>'+b]||[])if(!R.g.m){R.g.m=1;const l=spread(R.ask,Math.min(90,Math.max(30,Math.ceil(R.g.km/12))));
 try{for(let i=0;i<l.length;i+=30){Object.assign(R.g.known,await measure(R.g,l.slice(i,i+30)));any=1}}catch{R.g.m=0;break}}
 if(any)again(a,b)};
const via=async(a,b,mid,side)=>{let l=[xyOf(a),...mid,xyOf(b)];
 for(let t=0;;t++){
  const turn=l.map((p,i)=>{if(!i||i===l.length-1||p.length>2&&p[2]==null||p.length<3&&!side)return '';const x=l[i-1],y=l[i+1],h=Math.round((Math.atan2((y[1]-x[1])*Math.cos(p[0]*rad),y[0]-x[0])/rad+360)%360);return p.length>2?(Math.cos((p[2]-h)*rad)<0?(p[2]+180)%360:p[2])+',60':h+',75'}),
   r=(await askRoad(`route/v1/driving/${l.map(ll).join(';')}?overview=full&geometries=polyline&steps=true${turn.some(Boolean)?'&bearings='+turn.join(';'):''}`)).routes[0],g=roadLine(r);
  if(t>3||!abroad(g))return g;
  // Some of it leaves India? Then go past points on the main roads inside India there
  const n=[l[0]];let d=0,more=0;r.legs.forEach((x,i)=>{const e=d+x.distance/1000;if(away(g,d,e)>2){SHUT.add(hopOf(l[i],l[i+1]));const w=gates(l[i],l[i+1]);if(w.length){more=1;n.push(...w)}}d=e;n.push(l[i+1])});
  if(!more)return g;l=n}};
const store=(a,b,l)=>{const t=R=>R.time(R.D);if(l.some(R=>!abroad(R.g)))l=l.filter(R=>!abroad(R.g));l.sort((x,y)=>t(x)-t(y));l=l.filter(R=>R.g.keep||t(R)<=t(l[0])*1.45&&R.D<=l[0].D*1.5).filter((R,i)=>i<4||R.g.keep);l.tried=cache[a+'>'+b]?.tried;cache[a+'>'+b]=l;cache[b+'>'+a]=l.map(R=>{const g=R.g.F??=flipped(R.g);return shape(g,b,a,g.known)});return l};
// After measuring more: the same roads, with better distances. The way back is measured on its own, because a charger can be easy to reach from one side only
const again=(a,b)=>{const k=a+'>'+b;cache[k]=Object.assign(cache[k].map(R=>shape(R.g,a,b,R.g.known)),{tried:cache[k].tried})};
// Do we need the route service for this trip? Not if our own measured highways cover the whole way
const looked=(a,b)=>!!(SPOT[a]||SPOT[b]||WIDE.has(a+'>'+b)||!ownRoads(a,b)[0]?.own);
// If the car can't do a trip on our own highways, look at other roads too: the route service then finds them like for any address. back: that didn't work, so our own highways again
const wider=(a,b)=>{const k=a+'>'+b;if(looked(a,b)||WIDE.off?.has(k))return false;for(const x of [k,b+'>'+a]){WIDE.add(x);delete cache[x]}return true};
const back=(a,b)=>{const k=a+'>'+b;if(!WIDE.has(k))return false;for(const x of [k,b+'>'+a]){WIDE.delete(x);(WIDE.off??=new Set()).add(x);delete cache[x]}return true};
// If a trip on our own highways is risky, look at the roads of the route service too, and go back if that isn't better. LOOK: how risky it was
const LOOK={},riskOf=all=>{const p=choices(all,0,0)[0];return p?p.r.items.reduce((t,i)=>t+(i.safe?0:i.one?1:2),0):99};
// Plan a trip on roads from the route service. The chargers that a plan counts on (its stops and their backups) are measured first. If that changes the plan, we look again.
// No plan yet, or a stop without a backup? Then more of the chargers along the road are measured, and once we also look at one of our own highways
async function settle(o){
 const a=o.from,b=o.to,key=a+'>'+b,open=missed;await findRoads(a,b);await warm(a,b);let all,opts,more=0,roads=0;
 const weak=()=>!opts.length||opts[0].r.items.some(i=>!i.safe),count=()=>{all=allPlans(o);opts=choices(all,0,0)};
 for(let n=0;n<16;n++){
  count();const w=weak(),jobs=[];
  cache[key].forEach((R,road)=>{const ids=new Set(opts.filter(p=>p.road===road).flatMap(p=>p.r.items.flatMap(i=>[i.c,i.back,i.next])).filter(c=>c?.est).map(idOf)),l=R.ask.filter(x=>ids.has(x.id));
   if(w&&more<4)l.push(...spread(R.ask.filter(x=>!ids.has(x.id)),Math.max(0,30-l.length)));if(l.length)jobs.push([R,l.slice(0,30)])});
  if(w)more++;
  if(jobs.length){try{for(const [R,l] of jobs)Object.assign(R.g.known,await measure(R.g,l))}catch{break}again(a,b);continue}
  if(!w||!await safer(a,b,(x,y,R)=>{const t=trip({...o,from:x,to:y,R,goal:'balance'},[]);return !t.fail&&t.items.filter(i=>!i.safe).length<(opts[0]?.r.items.filter(i=>!i.safe).length??9)})&&!(roads++<3&&await along(o,opts.length))&&!(!opts.length&&await topUp(o)))break;
  await warm(a,b)}
 return {all,opts,part:missed>open}}
// New expressways often have no chargers where the old highway has plenty. So if there's no good plan on the quickest roads, look for a line of chargers
// from start to end that this car can follow: hops of half a battery if we can, longer ones if we must, and not too far round
function chain(o,calm){
 const A=xyOf(o.from),B=xyOf(o.to),full=gap(A,B),u=useOf(o),c=Math.cos((A[0]+B[0])/2*rad)*111.19,xy=p=>[p[1]*c,p[0]*111.19],a=xy(A),b=xy(B),far=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1]),ids=new Set(),N=[{q:a}],room=Math.max(full*1.5,full+120);
 for(const z of sites()){const id=idOf(z.c);if(ids.has(id)||CHECKS[id]?.[0]==='down')continue;ids.add(id);const q=xy(z.p);if(far(a,q)+far(q,b)<=room&&far(a,q)>3&&far(q,b)>3)N.push({id,p:z.p,q})}
 N.push({q:b});const Z=N.length-1,near=N.map(x=>x.id?Math.min(3,N.reduce((n,y)=>n+(y.id&&y!==x&&far(x.q,y.q)<15?1:0),0)):3);
 for(const share of calm?[.45,.55,.65]:[.5,.62,.74,.84]){
  const hop=share*100/u/1.3,cost=Array(Z+1).fill(1e9),way=Array(Z+1).fill(-1),done=Array(Z+1).fill(0);cost[0]=0;
  for(;;){let i=-1;for(let j=0;j<=Z;j++)if(!done[j]&&cost[j]<1e9&&(i<0||cost[j]+far(N[j].q,b)<cost[i]+far(N[i].q,b)))i=j;if(i<0||i===Z)break;done[i]=1;
   for(let j=1;j<=Z;j++)if(!done[j]){const k=far(N[i].q,N[j].q);if(k>hop*(i?1:(o.soc-12)/78)*(j<Z?1:(90-o.end)/78)||k<8&&j<Z)continue;const v=cost[i]+k+2+(3-near[j])*6;if(v<cost[j]){cost[j]=v;way[j]=i}}}
  if(way[Z]<0)continue;
  const l=[];let km=0;for(let j=Z;j>0;j=way[j]){km+=far(N[j].q,N[way[j]].q);if(way[j]>0)l.unshift(N[way[j]])}
  if(km<=full*(share>.7?1.5:1.35)+40&&!asked.has(o.from+'>'+o.to+l.map(x=>x.id)))return l}
 return []}
const asked=new Set();
// It would work with a full battery? Then go past a charger close to the start and fill up there first
async function topUp(o){
 const a=o.from,b=o.to,key=a+'>'+b,out=cache[key];if(!out||asked.has('full '+key)||!allPlans({...o,soc:100}).length)return false;asked.add('full '+key);
 const A=xyOf(a),B=xyOf(b),l=sites().map(z=>({z,k:gap(A,z.p),far:gap(A,z.p)+gap(z.p,B)-gap(A,B)})).filter(y=>y.k<15&&CHECKS[idOf(y.z.c)]?.[0]!=='down').sort((x,y)=>x.k+x.far-y.k-y.far)[0];
 if(!l)return false;
 try{const g=await via(a,b,[l.z.p],1);g.keep=1;store(a,b,[...out,await cook(g,a,b)]);return true}catch{return false}}
async function along(o,calm){
 const a=o.from,b=o.to,key=a+'>'+b,out=cache[key];let l;if(!out)return false;
 do{l=chain(o,calm);if(!l.length)return false;asked.add(key+l.map(x=>x.id))}while(out.some(R=>passes(R.g,l.map(x=>x.p))));
 // A way over a much higher pass than the quickest road is left out: many of those are closed in winter
 try{const g=await via(a,b,l.map(x=>x.p),1);g.keep=calm?0:1;const R=await cook(g,a,b),top=g=>g.h?Math.max(...g.h):0;if(!(top(g)>1800&&top(g)>Math.min(...out.map(R=>top(R.g)||9e3))+400))store(a,b,[...out,R]);return true}catch{return false}}
// The answer at the top. kmOf: the longest stretch without a charger we can use
const gaps=R=>{const l=[0,...R.chargers.filter(c=>c.x<=FAR).map(c=>c.d),R.D];return Math.max(...l.slice(1).map((d,i)=>d-l[i]))};
const called=c=>c.name+(c.area?' ('+c.area+')':'');
// Where that stretch begins, for the note about the road between Jammu and Srinagar
const bare=R=>{const l=[...R.chargers.filter(c=>c.x<=FAR),{d:R.D}],k=l.slice(1).map((c,i)=>c.d-l[i].d),i=k.indexOf(Math.max(...k));return k[i]>=80?` ${R.any?'We know of no charger you can use':'We haven\'t measured any charger'} for about ${Math.round(k[i])} km after ${called(l[i])}.`:''};
function verdict(o,r,opts){
 const R=routeOf(o.from,o.to,o.road||0),st=r.items,bad=st.filter(i=>!i.safe),n=st.length,far=Math.round(gaps(R)),q=routeOf(o.from,o.to,0),
  long=(far>=40?` The longest stretch without a charger ${R.any?'we know of':'that we\'ve measured on this road'} is ${far} km.`:'')+(o.road&&R.any&&!opts.some(p=>!p.road)?` This isn't the quickest road. That one is ${q.D} km, but this car can't do it, with up to ${Math.round(gaps(q))} km without a charger we know of.`:'');
 if(!n)return {k:'yes',h:'Yes, it\'s possible without charging on the way',t:`You'd arrive with about ${r.arr}%.`};
 const gov=st.filter(i=>i.c.src==='b').length,older=gov?` ${n===1?'It\'s':gov===n?(n===2?'Both are':`All ${n} are`):gov===1?'One of them is':`${gov} of them are`} only on the government's list of October 2025, and some of those aren't switched on.`:'',ask=gov?` So check ${gov===1?'it':'them'} before you leave.`:'';
 if(!bad.length)return {k:'yes',h:'Yes, it\'s possible',t:`${n===1?'The stop is':n===2?'Both stops are':`All ${n} stops are`} at ${n===1?'a real charger':'real chargers'} from public lists, with enough battery to try others if one is down.${older}${ask}${long}`};
 const good=opts.find(p=>p.r.items.every(i=>i.safe)),i=bad.reduce((a,b)=>b.arr<a.arr||b.arr===a.arr&&!b.one&&a.one?b:a),k=Math.round((i.back.dest?R.D:i.back.d)-i.d);
 return {k:'risk',h:'Possible, but risky',t:`Every stop is a real charger from a public list.${older} But at ${n===1?'the only stop':bad.length===1?'1 of the '+n+' stops':bad.length===n?(n===2?'both':'all '+n)+' stops':bad.length+' of the '+n+' stops'} you'd have ${bad.every(i=>i.one)?'only just enough battery for one other charger':'too little battery to reach another one'} if it's down. The hardest is ${called(i.c)}, where you'd arrive with ${i.arr}% and ${i.back.dest?`there's no charger we know of in the last ${k} km`:`the next charger is ${k<1?'less than 1':k} km further`}.${long} ${good?'The plan "'+good.tags[0]+'" below is safer.':'Check them on Google Maps before you leave.'}`}}
// Why it doesn't work: the stretches that this car can't cross, on the road where they are shortest
function whyNot(o){
 const c=o.spec,u=useOf(o),lift=(800+16*c.kwh+70*o.ppl+o.bag)*9.8/3.6e6/.85/c.kwh*100;let best=null;
 for(const R of roadsOf(o.from,o.to)){
  const N=[{d:0,x:0},...R.chargers.filter(x=>x.x<=FAR&&x.d>0&&x.d<R.D),{d:R.D,x:0}],Z=N.length-1,use=(i,j)=>Math.ceil((N[j].d-N[i].d+(N[i].x+N[j].x)/2)*u+(R.up(N[j].d)-R.up(N[i].d))*lift);
  // From everything in reach with a full battery, how far can it get? Then carry on after each stretch it can't cross
  const cuts=[];let from=0;while(from<Z){let far=from,ok=new Set([from]);for(let i=from;i<=far&&far<Z;i++)if(ok.has(i))for(let j=i+1;j<=Z;j++)if(use(i,j)<=97){ok.add(j);far=Math.max(far,j)}else if((N[j].d-N[i].d)*u>97)break;
   if(far>=Z)break;let a=far,b=far+1;for(const i of ok)if(use(i,far+1)<use(a,b))a=i;for(let j=far+2;j<=Z;j++)if(use(a,j)<use(a,b))b=j;cuts.push({a:N[a],b:N[b],km:Math.round(N[b].d-N[a].d),need:use(a,b),up:R.up(N[b].d)-R.up(N[a].d)});from=b}
  const first=N.findIndex((x,i)=>i&&i<=Z&&use(0,i)<=97),score=cuts.reduce((t,x)=>t+x.need,0);if(!best||score<best.score)best={R,N,Z,use,cuts,score}}
 if(!best)return {h:'Not possible with the chargers we know',t:''};
 const {R,N,Z,use,cuts}=best,name=x=>x===N[0]?o.from:x===N[Z]?o.to:called(x),car=100/u,where=x=>`${x.km} km between ${name(x.a)} and ${name(x.b)}${x.a!==N[0]?`, from about km ${Math.round(x.a.d)}`:''}${x.up>700&&x.up/x.km>8?', mostly uphill':''}`;
 if(cuts.length){const big=cuts.reduce((a,b)=>b.km>a.km?b:a),rest=cuts.filter(x=>x!==big);
  return {h:'Not possible with the chargers we know',t:`We know of no fast charger that this car could use for about ${where(big)}. It would need ${Math.round(big.need/5)*5}% of a full battery for that.${rest.length?` ${rest.length===1?'There\'s one more stretch like that':`There are ${rest.length} more stretches like that`}: ${rest.slice(0,3).map(where).join('; ')}${rest.length>3?'; and more':''}.`:''} Another app may show a charger that we don't have.`,cuts}}
 const full=allPlans({...o,soc:100,end:o.end}),low=allPlans({...o,soc:o.soc,end:10}),need=Math.min(...N.slice(1).map((_,i)=>use(0,i+1)))+3;
 if(full.length)return {h:`Not possible if you start with ${o.soc}%`,t:`The chargers are too far apart for that. It works if you start with a full battery.${o.soc<need?` The closest charger we know of needs at least ${need}%.`:''}`};
 if(low.length)return {h:`Not possible if you want to arrive with ${o.end}%`,t:`The last charger we know of is ${Math.round(R.D-N[Z-1].d)} km before ${o.to}. It works if you can arrive with 10%.`};
 if(allPlans({...o,soc:100,end:10}).length)return {h:'Not possible with these battery levels',t:`The chargers are far apart on this road. It works if you start with a full battery and can arrive with 10%.`};
 const ok=new Set([0]);for(let i=0;i<Z;i++)if(ok.has(i))for(let j=i+1;j<Z;j++)if(use(i,j)<=97)ok.add(j);const last=[...ok].reduce((p,i)=>use(i,Z)<use(p,Z)?i:p),km=Math.round(R.D-N[last].d);
 return {h:'Not possible with the chargers we know',t:`${last?`After ${name(N[last])}, there's`:'There\'s'} no charger we know of for the last ${km} km. Even from a full battery, this car would arrive with about ${Math.max(0,100-use(last,Z))}%, which is too close to empty. Another app may show a charger that we don't have.`,cuts:[{a:N[last],b:N[Z],km}]}}
// Still a stop without a backup? Then look once for one of our highways where every stop has one
async function safer(a,b,ok){
 const key=a+'>'+b,out=cache[key];if(!out||out.tried)return false;out.tried=1;
 const mid=ownWay(a,b,ok);if(!mid.length||out.some(R=>passes(R.g,mid)))return false;
 try{store(a,b,[...out,await cook(await via(a,b,mid),a,b)]);return cache[key].length>out.length}catch{return false}}
'''.replace('@WHERE@',json.dumps(where,ensure_ascii=False,separators=(',',':'))).replace('@AT@',json.dumps(bare,separators=(',',':'))).replace('@LAND@',json.dumps(open(KIT+'/data/land.txt').read())).replace('@GATES@',json.dumps(GATES,separators=(',',':')))
# The government's list has two chargers on the Samruddhi Expressway after Jalna, on the side towards Nagpur (the route service: no detour)
rep("Towards Nagpur, we haven't found a charger on the Samruddhi Expressway for 360 km after Jalna. ${at.includes('Akola')?'So this takes the old highway through Akola and Amravati, which is 4 to 5 hours slower. If another app shows you a charger that works there, stay on the expressway.':'Look for one in another app too before you leave.'}",
 "Towards Nagpur, we know of only two chargers on the Samruddhi Expressway after Jalna: BPCL Sindhkhedraja and, about 330 km further on, BPCL Wayfal. Both are only on the government's list of October 2025, so check that they work. ${at.includes('Akola')?'So this takes the old highway through Akola and Amravati, which is 4 to 5 hours slower. If another app shows you a working charger in between, stay on the expressway.':'Look for one in between in another app too before you leave.'}")
# A stop without two backups counts three times if the charger is only on map websites. The same if it's only on the government's list, because some of those aren't switched on
rep("old=i=>!i.safe&&i.c?.src==='m'","old=i=>!i.safe&&(i.c?.src==='m'||i.c?.src==='b')")
# On our own highways too, the planner trusts the government list's chargers 10 points less, because some aren't switched on
rep("c.rel=64+6*Math.min(5,c.near)+(c.check?6:0)}\n const at=","c.rel=64+6*Math.min(5,c.near)+(c.check?6:0)-(c.src==='b'?10:0)}\n const at=")
# Two chargers of one company on the same spot (Jio-bp gives rough spots) could be one charger, so a trip only counts the first one
rep(" let live=R.chargers;",""" const spotOf=c=>c.p||(/^[\\d.]+,[\\d.]+$/.test(c.q)?c.q.split(',').map(Number):AT[idOf(c)]);
 let live=R.chargers.filter((c,i,l)=>!c.real||!c.co||!l.slice(0,i).some(b=>b.co===c.co&&Math.abs(b.d-c.d)<3&&spotOf(b)&&spotOf(c)&&gap(spotOf(b),spotOf(c))<=.03));""")
rep("globalThis.planB={",core+"globalThis.planB={REALROADS,EXTRA,setTowns:l=>{ALONG=l},cook,via,store,warm,shape,line,walk,gap,gaps,beside,within,abroad,gates,NOWAY,CROSS,chain,along,findRoads,safer,settle,looked,wider,back,WIDE,ownRoads,verdict,whyNot,cache,ownWay,SPOT,WHERE,")
# Two of our own places: our measured highways if they cover the whole way, otherwise the route service, like for any address
rep("const cache={};\n","""const cache={},OWN={},WIDE=new Set();
// The roads we offer between two places. Our own highways only count if every part of the quickest way is measured. Anything else comes from the route service, in findRoads
function roadsOf(a,b){const key=a+'>'+b;if(cache[key])return cache[key];if(SPOT[a]||SPOT[b]||WIDE.has(key))return [];const l=ownRoads(a,b);return l.length&&l[0].own?cache[key]=l.filter(R=>R.own):[]}
""")
rep("function roadsOf(a,b){\n const key=a+'>'+b;if(cache[key])return cache[key];\n if(reach(cityOf(a),cityOf(b))===2)return cache[key]=[];","function ownRoads(a,b){\n const key=a+'>'+b;if(OWN[key])return OWN[key];if(SPOT[a]||SPOT[b])return [];\n if(reach(cityOf(a),cityOf(b))===2)return OWN[key]=[];")
rep("if(!first)return cache[key]=[]; // no roads","if(!first)return OWN[key]=[]; // no roads")
rep(" return cache[key]=out;\n}"," return OWN[key]=out;\n}")
rep("||out[0].chargers.some(c=>!c.real)))out.push(R)","||!out[0].own))out.push(R)")
rep(" const add=(name,at)=>ch.push({id:name+at,name,d:at,...sample(name)}),base=i=>"," const base=i=>")
rep("  }else list.forEach(([t,k])=>add(t,d+k));\n","  }\n")
rep("  if(n<legs.length-1&&b0==null&&base(legs[n+1][2])==null)add(y,d);\n","")
rep(" return {D:d,pts,forest,toll:legs"," return {D:d,own:legs.every(l=>base(l[2])!=null)?1:0,pts,forest,toll:legs")
i=s.index("// Sample speed, trust score");j=s.index("// How much longer a road takes than its free-flowing time");s=s[:i]+s[j:]
rep("return {D,via:R.via,by:R.by,items,fail:cur","return {D,any:R.any,via:R.via,by:R.by,items,fail:cur");rep("return {D,via:R.via,by:R.by,items,arr:p.arr","return {D,any:R.any,via:R.via,by:R.by,items,arr:p.arr")
# ---------- the search boxes ----------
# Old names from GeoNames get today's names, and two places that it calls the biggest of their state go last
MOVED={'Canacona|14.996|74.051':'Canacona|14.996|74.051|Goa','Banbasa|28.991|80.076':'Banbasa|28.991|80.076|Uttarakhand','Naraini|25.190|80.475':'Naraini|25.190|80.475|Uttar Pradesh','Sarupathar|26.206|96.810':'Sarupathar|26.206|93.860|Assam','Umarkot|19.665|82.206':'Umerkote|19.665|82.206|Odisha','Khairagarh|26.943|77.819':'Kheragarh|26.943|77.819|Uttar Pradesh','Junagarh|19.860|82.934':'Junagarh|19.860|82.934|Odisha','Kotaparh|19.143|82.325':'Kotpad|19.143|82.325|Odisha'}
TOWNS_=json.load(open(KIT+'/towns.json',encoding='utf8'));put=[]
for st in TOWNS_:
    keep=[]
    for t in TOWNS_[st].split(';'):
        m=MOVED.get(t);put.append(m) if m else keep.append(t)
    TOWNS_[st]=';'.join(keep)
assert len(put)==len(MOVED),put
for m in put: TOWNS_[m.split('|')[3]]+=';'+'|'.join(m.split('|')[:3])
for st,l in TOWNS_.items():
    x=[t.split('|') for t in l.split(';')]
    for t in x: t[0]=('Chhatrapati Sambhajinagar' if t[0]=='Aurangabad' and st=='Maharashtra' else 'Vijayapura' if t[0]=='Bijapur' and st=='Karnataka' else NEW.get(t[0],t[0]))
    late={'Haryana':'Gorakhpur','Odisha':'Nabarangpur'}.get(st);x.sort(key=lambda t:t[0]==late);TOWNS_[st]=';'.join('|'.join(t) for t in x)
TOWNLIST=json.dumps(TOWNS_,ensure_ascii=False,separators=(',',':'))
rep("const search=(id,items,none,extra=[])=>{","// About 3,500 Indian towns from GeoNames (CC BY 4.0), so towns work without the address search. By state, the biggest first\nconst TOWNLIST=Object.entries("+TOWNLIST+").flatMap(([s,l])=>l.split(';').map((x,r)=>{const [n,a,b]=x.split('|');return {n,s,r,p:[+a,+b]}})).filter(x=>!(STATE[x.n]&&WHERE[x.n]&&gap(WHERE[x.n],x.p)<12));ALONG=TOWNLIST;\n"+"""// Address search. Photon knows areas, landmarks and streets. If it doesn't answer, Open-Meteo still knows towns and villages
const clean=t=>String(t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[<>&"'`]/g,'').trim();
const webFind=async t=>{const go=async u=>{const c=new AbortController(),k=setTimeout(()=>c.abort(),7000);try{return await(await fetch(u,{signal:c.signal})).json()}finally{clearTimeout(k)}},v=encodeURIComponent(t);
 const m=t.match(/^\\s*(-?\\d+\\.\\d+)\\s*,\\s*(-?\\d+\\.\\d+)\\s*$/);if(m&&m[1]>6&&m[1]<37.5&&m[2]>68&&m[2]<97.5)return [{n:`Pin at ${(+m[1]).toFixed(4)}, ${(+m[2]).toFixed(4)}`,s:'Your coordinates',p:[+m[1],+m[2]]}];
 let l=[];
 try{const j=await go(`https://photon.komoot.io/api/?q=${v}&limit=12&lang=en&lat=20.5&lon=78.5&bbox=68,6,97.5,37.5`);
  l=j.features.filter(f=>f.properties.countrycode==='IN').map(({properties:q,geometry:g})=>({n:[q.name||[q.housenumber,q.street].filter(Boolean).join(' '),q.district||q.locality,q.city||q.county].map(clean).filter((x,i,a)=>x&&a.indexOf(x)===i).join(', '),s:clean(q.state),k:KIND[q.osm_value]||KIND[q.type]||'',p:[g.coordinates[1],g.coordinates[0]]}));webFind.down=0}catch{webFind.down=1}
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
  if(web&&w.length>1){const have=hits.length?hits:[];hits=[...have,...TOWNLIST.filter(x=>{if(flat(x.n).startsWith(flat(w)))return true;const v=words(w),m=words(x.n);if(v.length<2||!m[0]?.startsWith(v[0]))return false;const z=[...m,...words(x.s),...words(nearTo(x).n)];return v.every(a=>z.some(b=>b.startsWith(a)))}).sort((x,y)=>(flat(y.n)===flat(w))-(flat(x.n)===flat(w))||x.r-y.r).slice(0,have.length?6:8)]}
  let wait=false;if(web&&w.length>2){if(found[w])hits=[...hits.slice(0,6),...found[w].filter(x=>!hits.slice(0,6).some(h=>h.p&&gap(h.p,x.p)<4&&x.n.split(',')[0]===h.n||h.n===x.n||WHERE[h.n]&&!PART[h.n]&&x.n.split(',')[0]===h.n&&gap(WHERE[h.n],x.p)<6))];
   else{wait=true;if(!again){const k=++ask;setTimeout(()=>{if(k===ask)webFind(w).then(l=>{found[w]=l;if(k===ask&&!L.hidden&&q.value.trim()===w)show(q.value,1)},()=>{found[w]=[];if(k===ask&&!L.hidden&&q.value.trim()===w){show(q.value,1);if(!hits.length)L.innerHTML=`<li role='presentation' class='no'>The address search isn't answering. Check your internet, or pick a big town from the list.</li>`}delete found[w]})},450)}}}
  const many=new Set(hits.map(x=>x.n.split(',')[0])).size<hits.length;
  L.innerHTML=hits.map(""")
rep("""`<li role="presentation" class="no">${none}</li>`;""","""(wait?'':`<li role="presentation" class="no">${none}</li>`);if(web)hits.forEach((x,i)=>{if(x.p){const m=L.children[i]?.querySelector('small'),t=about(x);if(m)m.textContent=t;else L.children[i].insertAdjacentHTML('beforeend',` <small>${t}</small>`)}});if(web&&w&&many&&!wait)L.insertAdjacentHTML('beforeend','<li role="presentation" class="no">Not the right one? Add the city or district, like "adarsh nagar pune".</li>');if(wait)L.insertAdjacentHTML('beforeend','<li role="presentation" class="no">Searching all of India…</li>');else if(web&&w.length>2&&webFind.down&&hits.length+found[w]?.length>=0)L.insertAdjacentHTML('beforeend','<li role="presentation" class="no">The address search is down right now, so only towns and villages show. Try the nearest town.</li>');""")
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
rep("  pick('Recommended',other.length?other:l.filter(p=>!p.road),score,()=>false)}","""  let c=other.length?other:l.filter(p=>!p.road);
  // On other roads: if each of those has a stop without a backup, but another kind of plan has none, recommend that one. Up to a quarter longer
  if(c.length&&c[0].r.any&&c.every(risk)){const z=best(c,score).t*1.25+30,safe=all.filter(p=>!risk(p)&&p.t<=z);if(safe.length)c=safe}
  pick('Recommended',c,score,()=>false)}""")
rep(" const both=o.from&&o.to,one="," const both=o.from&&o.to,key=o.from+'>'+o.to,any=both&&cityOf(o.from)!==cityOf(o.to)&&looked(o.from,o.to),wait=any&&!cache[key]?.length;\n const one=")
rep("far=both&&!one&&!roadsOf(o.from,o.to).length","far=both&&!one&&!any&&!roadsOf(o.from,o.to).length")
rep("km=both&&!far?one?0:","km=both&&!far&&!wait?one?0:")
rep(" const msg=$('msg');msg.innerHTML='';",""" const msg=$('msg');msg.innerHTML='';msg.className='';
 if(wait&&bad!==key){findRoads(o.from,o.to).then(()=>{if(place('from')+'>'+place('to')===key)go()},()=>{if(place('from')+'>'+place('to')===key){if(back(o.from,o.to)){leftOpen(key,!NOWAY[key]);go()}else{bad=key;go();bad=''}}})}""")
rep("let evs=[],last=null,o,","""// The road service left a question open, so say that the answer isn't sure. OPEN: trips where we went back to our own highways while it hadn't answered everything about other roads
const OPEN=new Set(),leftOpen=(key,x)=>{for(const k of [key,key.split('>').reverse().join('>')])x?OPEN.add(k+downs()):OPEN.delete(k+downs())},isOpen=key=>OPEN.has(key+downs());
const recheck=(el,yes,own)=>{el.insertAdjacentHTML('beforeend',`<span class="part">The free map service didn't answer all our questions about ${own?'other roads':'this road'}, so ${yes?'some distances to the chargers are only estimates':'this may be too careful'}.</span><button type="button" id="again">Check again</button>`);$('again').onclick=()=>{done={};go()}};
let bad='',done={},busy='',evs=[],last=null,o,""")
rep(" if(far){$('out').hidden=true;",""" if(wait){$('out').hidden=true;
  if(bad===key&&NOWAY[key]){msg.className='no';msg.innerHTML=`<p><b class="big">✕ Not possible by road</b>${NOWAY[key]}</p>`}
  else if(bad===key){msg.innerHTML="<p><b>We couldn't get the road for this trip.</b> The free map service may be busy or your internet may be off.</p><button type=\\"button\\" id=\\"again\\">Try again</button>";$('again').onclick=()=>{bad='';go()}}
  else{msg.className='ok';msg.innerHTML='<p><b>Finding the real road…</b> This can take 5 to 15 seconds.</p>'}
  return}
 // On these roads, the chargers that the plan counts on are measured first
 const sig=any&&JSON.stringify([key,o.car,$('car').value,o.ver,o.age,o.soc,o.end,o.ppl,o.bag,o.start]);
 if(any&&!evs.length&&done.sig!==sig){$('out').hidden=true;msg.className='ok';msg.innerHTML='<p><b>Checking the chargers along the road…</b> This can take 5 to 30 seconds.</p>';
  if(busy!==sig){busy=sig;const q={...o};settle(q).catch(()=>({all:allPlans(q)})).then(r=>{if(busy===sig){busy='';done={sig,all:r.all,part:r.part};const n=LOOK[key];delete LOOK[key];if(n&&riskOf(r.all)>=n)back(o.from,o.to);go()}})}
  return}
 if(far){$('out').hidden=true;""")
rep("  all=allPlans(o);note='';","  all=any?done.all:allPlans(o);note='';\n  // Not possible on our own highways? Then look at other roads before we say so\n  if(!any&&!one&&!all.length&&wider(o.from,o.to))return go();\n  if(!any&&!one&&all.length){const n=riskOf(all);if(n&&wider(o.from,o.to)){LOOK[key]=n;return go()}}")
rep(""" else if(r.fail)msg.innerHTML=evs.length?""",""" else if(r.fail&&!evs.length){const a=whyNot(o);msg.className='no';msg.innerHTML=`<p><b class="big">✕ ${a.h}</b>${a.t}${any&&CROSS.has(key)?' The quickest road on the map goes through another country, so we only looked at roads inside India.':''}</p>`;if(any?done.part:isOpen(key))recheck(msg,0,!any)}
 else if(r.fail)msg.innerHTML=evs.length?""")
i=s.index("allPlans({...o,soc:100,end:10}).length?'<p><b>This trip won");j=s.index(" else{\n  const lk=r.items.findLastIndex");s=s[:i]+"'';\n"+s[j:]
rep(" We know of no charger you can use for about ${sr>ja?'140 km after Tikri, near Udhampur':'105 km after Mir Bazar, near Anantnag'}.</span>`","${bare(routeOf(o.from,o.to,o.road||0))}</span>`")
rep("  const sh=shut(r,o.road);","  if(any&&CROSS.has(key))$('via').insertAdjacentHTML('beforeend','<span class=\"note\">The quickest road on the map goes through another country, so we kept to roads inside India.</span>');\n  if(any)$('via').insertAdjacentHTML('beforeend','<span class=\"note\">This road comes from open map data, so times and tolls are rougher than on our own highways. Google Maps will show you the exact way.</span>');\n  const sh=shut(r,o.road);")
rep("  if(!evs.length){\n   const kind=","  {const a=evs.length?null:verdict(o,r,opts);$('ans').hidden=!a;if(a){$('ans').className=a.k;$('ans').innerHTML=`<b class=\"big\">${a.k==='yes'?'✓':'!'} ${a.h}</b><span>${a.t}</span>`;if((any?done.part:a.k!=='yes'&&isOpen(key))&&r.items.length)recheck($('ans'),a.k==='yes',!any);}}\n  if(!evs.length){\n   const kind=")
rep('<section id="opts">','<div id="ans" role="status" hidden></div>\n<section id="opts">')
rep("main.w{padding-block:24px 40px}\n","main.w{padding-block:24px 40px}\n#ans{border-radius:10px;padding:14px 18px;margin-bottom:26px;max-width:80ch}#ans span{display:block;margin-top:4px}.big{font-size:21px;line-height:1.25;font-weight:800;display:block}#ans.yes{background:light-dark(#dff2e4,#1d4a2c);color:light-dark(#0f4a23,#d3f7dd)}#ans button{margin-top:10px}#ans.risk{background:light-dark(#fff0b8,#54470f);color:light-dark(#453600,#ffefb0)}#msg .big{margin-bottom:4px}.part{display:block;margin:8px 0 0}#msg .part{margin-bottom:10px}\n")
# ---------- wording ----------
N=len({i for i,_ in rows})+len(EXTRA);NN=f'{N:,}'
NB=f"{sum(e['src']=='b' for e in EXTRA):,}" # from the government's list
DESC=f'Plan charging stops, backups, time and cost for EV road trips anywhere in India. It tells you if the trip is possible with the {NN} real fast chargers on its list, or where the gap is.'
rep('Plan charging stops, backups, time and cost for EV road trips across India, from Srinagar, Delhi and Siliguri down to Kanyakumari. Real chargers on 35 highways, samples elsewhere.',DESC,2)
rep('An electric car trip planner for India, from Srinagar and Siliguri down to Kanyakumari, with 98 places to choose from.','An electric car trip planner for India. Start and end at any address, town or village, and it says whether the trip is possible, risky or not possible with the chargers it knows.')
rep('Real chargers on 35 highways, samples elsewhere. Also called an EV route planner.',f'{NN} real fast chargers, also shown on a map by company. Also called an EV route planner.')
rep('<p>Plan your EV trip from Srinagar, Delhi and Kolkata down to Kanyakumari. If a charger is down, we reroute you.</p>','<p>Plan your EV trip anywhere in India, with real chargers at every stop. If one is down, we reroute you.</p>')
rep('>Try a sample trip</button><span class="demo">Real chargers on 35 highways</span>',f'>Try an example trip</button><a class="demo" href="map.html">See all {NN} chargers on a map</a>')
rep('.demo{border:2px solid #17171a;border-radius:6px;padding:4px 10px 2px;font-weight:600;font-size:15px}','.demo{border:2px solid #17171a;border-radius:8px;padding:9px 14px 7px;font-weight:600;font-size:16px;color:#17171a;text-decoration:none}.demo:focus-visible{outline-color:#17171a}')
rep("<p>The chargers are now real on thirty-five highways, from Srinagar and Siliguri down to Kanyakumari. They're all listed at the bottom of this page. Everywhere else they're still samples.</p>",f"<p>Start and end anywhere in India. Type an address, area, landmark or village, or use your location. We find the real road and tell you if the trip is possible, risky or not possible with the {NN} fast chargers on our list.</p>")
rep('<summary>All thirty-five highways with real chargers</summary><p>','<summary>The thirty-five highways we measured ourselves</summary><p>On these, we checked how far each charger is from the road and which side it\'s on. Anywhere else, the planner looks that up when you plan the trip.</p><p>')
# ---------- credits ----------
# The one at km 101 of the Agra-Lucknow Expressway is on the government's list too (b37636)
rep("-Lucknow Expressway is only on map websites (Mappls and CarDekho), without a date.","-Lucknow Expressway comes from map websites (Mappls and CarDekho), without a date, and it's on the government's list too.")
rep("`Only on map websites, with no date, so it may be old. We read them on ${c.seen}.`","`On map websites, with no date, and on the government's list of October 2025, so it may be old. We read the websites on ${c.seen}.`")
rep('<p>Please don\'t rely on it alone for a real drive. On the thirty-five highways in that list, the chargers are real, but we haven\'t confirmed that they work. Their details come from',f'<p>Please don\'t rely on it alone for a real drive. The {NN} chargers are real, but we haven\'t confirmed that they work, and we don\'t know every charger in India. You can <a href="map.html">see them all on a map</a>. {NB} of them come from the list of public charging stations of the <a href="https://beeindia.gov.in/WriteReadData/RTF1984/EV_PCS_Data_29277.pdf" target="_blank" rel="noopener">Bureau of Energy Efficiency (BEE)</a>, Ministry of Power, Government of India, as of 26 October 2025. The government says that <a href="https://www.heavyindustries.gov.in/sites/default/files/2026-03/rsauq3910.pdf" target="_blank" rel="noopener">about 4 in 5 of the oil companies\' chargers</a> were working in March 2026. The other details come from')
rep(":`From company news, ${c.seen}.`;",":c.src==='g'?c.as?`Opened by the Ladakh government, in its news of ${c.seen}. It doesn't give the power, so we've assumed 30 kW a plug.`:`On the Uttarakhand government's list of fast chargers on the Char Dham roads, in the news of ${c.seen}.`:c.src==='b'?`On the government's list of public chargers (BEE), as of ${c.seen}. Some on that list aren't switched on, so check first.`:c.src==='w'?`On ${c.co}'s own page, read on ${c.seen}.`:c.src==='r'?`In a news report of ${c.seen}. It doesn't name the plug, so check that it's CCS2.`:c.src==='s'?`Listed as public, with a CCS2 plug, in Spinny's guide to Sikkim, read on ${c.seen}. It doesn't give the power, so we've assumed 60 kW, or 30 kW a plug.`:`From company news, ${c.seen}.`;")
rep("n = company news, m = map websites","n = company news, g = the governments of Uttarakhand and Ladakh, b = the government's list of public chargers (Bureau of Energy Efficiency, BEE), w = the company's own page, r = a news report that doesn't name the plug, s = Spinny's guide to Sikkim, m = map websites")
rep("station lists, and company news, mainly",'station lists, the Uttarakhand government in <a href="https://garhwalpost.in/25-e-charging-stations-set-up-for-e-vehicles-along-char-dham-yatra-routes/" target="_blank" rel="noopener">Garhwal Post</a>, the <a href="https://ladakh.gov.in/?p=59353" target="_blank" rel="noopener">Ladakh government\'s</a> news, <a href="https://vdyut.in/stations/sinnar" target="_blank" rel="noopener">VDYUT\'s</a> own page, <a href="https://www.indiatodayne.in/tripura/story/agartala-gets-tripuras-first-capex-based-ev-charging-hub-1413091-2026-06-23" target="_blank" rel="noopener">India Today NE</a> for Agartala, <a href="https://www.spinny.com/blog/top-ev-charging-stations-in-sikkim/" target="_blank" rel="noopener">Spinny\'s guide</a> for Gangtok, and company news, mainly')
rep("on the dates shown. The one on the Agra","on the dates shown. Most lists give the spot, but some Jio-bp ones and the two governments' ones are rough and can be a few kilometres off, so for those we link to the address. A few spots, such as malls and hotels with a Tata charger, come from OpenStreetMap. The one on the Agra")
rep("contributors. Everywhere else, charger names, scores and speeds are samples. All distances","contributors (<a href=\"https://www.openstreetmap.org/fixthemap\" target=\"_blank\" rel=\"noopener\">fix the map</a>). When you type an address, what you type goes to <a href=\"https://photon.komoot.io\" target=\"_blank\" rel=\"noopener\">Photon by komoot</a> or <a href=\"https://open-meteo.com\" target=\"_blank\" rel=\"noopener\">Open-Meteo</a> (place names from <a href=\"https://www.geonames.org\" target=\"_blank\" rel=\"noopener\">GeoNames</a>, CC BY 4.0), and for most trips the spots where you start and end go to the <a href=\"https://routing.openstreetmap.de/about.html\" target=\"_blank\" rel=\"noopener\">FOSSGIS route service</a>. Hills come from Open-Meteo. We don't keep any of it. The outline that keeps roads inside India comes from DataMeet (CC BY 4.0). All distances")
rep("Real chargers use their listed price, or ₹24 a unit if we couldn't find a recent one. Samples cost between ₹18 and ₹27. Neither includes the charge you leave home with.","Chargers use their listed price, or ₹24 a unit if we couldn't find a recent one. That doesn't include the charge you leave home with.")
# ---------- names in the search box ----------
# A town that has exactly the name you typed comes before a place that only has it as a later word (Gaya before Bodh Gaya), unless they're the same place (New Delhi).
# Nothing found? Then names one or two letters away, without picking one by itself.
rep(".slice(0,have.length?6:8)]}",""".slice(0,have.length?6:8)];
   const f=flat(w),e=hits.findIndex(x=>x.p&&flat(x.n)===f);if(e>0&&have.length&&!(WHERE[have[0].n]&&gap(WHERE[have[0].n],hits[e].p)<8)&&words(have[0].n)[0]!==words(w)[0]&&!words(AKA[have[0].n]||'').includes(f))hits.unshift(...hits.splice(e,1));
   if(!hits.length){hits=like(w);if(hits.length)guess=1}}""")
rep("const show=(t,again)=>{const w=t.trim();","let guess=0;const show=(t,again)=>{const w=t.trim();guess=0;")
rep("const search=(id,items,none,extra=[])=>{","""// Swapped, missing, extra or wrong letters between two names
const slips=(a,b,max)=>{if(Math.abs(a.length-b.length)>max)return 9;let p=[],q=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){const r=[i];for(let j=1;j<=b.length;j++){const c=a[i-1]===b[j-1]?0:1;r[j]=Math.min(q[j]+1,r[j-1]+1,q[j-1]+c);if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])r[j]=Math.min(r[j],p[j-2]+1)}p=q;q=r}return q[b.length]};
const like=t=>{const f=flat(t);if(f.length<4)return [];const max=f.length>7?2:1,o=[],add=(x,names,big)=>{const d=Math.min(...names.map(n=>slips(f,flat(n),max)));if(d<=max)o.push({x,d:d-(big?.5:0)})};
 for(const x of PL)add(x,[short(x.n),x.n,...(AKA[x.n]||'').split(' ').filter(w=>w.length>4)],1);for(const x of TOWNLIST)if(!PL.some(y=>y.n===x.n))add(x,[x.n]);
 return o.sort((a,b)=>a.d-b.d||(a.x.r??0)-(b.x.r??0)).slice(0,5).map(y=>y.x)};
const search=(id,items,none,extra=[])=>{""")
rep("if(web&&w&&many&&!wait)L.insertAdjacentHTML(","if(guess&&hits.length&&!wait)L.insertAdjacentHTML('beforeend','<li role=\"presentation\" class=\"no\">We don’t know that exact name. Did you mean one of these?</li>');if(web&&w&&many&&!wait&&!guess)L.insertAdjacentHTML(")
rep("mark(t&&hits.length?0:hits.findIndex(x=>x.n===S.value))","mark(guess?-1:t&&hits.length?0:hits.findIndex(x=>x.n===S.value))")
# ---------- check before you leave (its parts are in the folder check) ----------
part=lambda n:open(KIT+'/check/'+n,encoding='utf8').read()
# A charger counts as down if our phone check says so, or the driver
for a,n in (('CHECKS[idOf(y.z.c)]',1),('CHECKS[idOf(c)]',3),('CHECKS[id]',3)):rep(a,a.replace('CHECKS[','checkOf(')[:-1]+')',n)
rep("const CHECKS={},idOf=c=>c.id.split('-')[0];","const CHECKS={},idOf=c=>c.id.split('-')[0];\n"+part('plan.js').strip())
rep("SPOT,WHERE,REAL,CHECKS,","SPOT,WHERE,REAL,CHECKS,MINE,mark,")
# Chargers left out along the road: with the reason, so the page can tell our own check from the driver's
rep("left:left.filter(c=>c.x<=NEARBY)","left:left.filter(c=>c.x<=NEARBY||c.check[2])")
rep("const best={},runs={},own=[];","const best={},runs={},own=[],gone=[];")
rep("if(b0.x<=FAR&&checkOf(id)?.[0]!=='down')ch.push(","if(b0.x<=FAR&&checkOf(id)?.[0]==='down')gone.push({...b0.c,x:b0.x,check:checkOf(id)});else if(b0.x<=FAR)ch.push(")
rep("gud:gud!=null&&oot!=null&&Math.min(oot,D-oot)<12?gud:null,left:[],","gud:gud!=null&&oot!=null&&Math.min(oot,D-oot)<12?gud:null,left:gone,")
rep("+(c.check?6:0)-(c.src==='b'?10:0)","+(c.check&&!c.check[2]?6:0)-(c.src==='b'?10:0)",2)
# Stay with the chargers that the driver has checked already: they count as fully trusted, and as 9 minutes quicker. A stop still never comes for free, so there are no extra ones
rep("const cost=(s,n,arr,t)=>s.cost+g.t*(STOP+chargeMin(arr,t,c,n.kw)","const seen=n=>n.check?.[2]&&n.check[0]==='ok',cost=(s,n,arr,t)=>s.cost+g.t*((seen(n)?1:STOP)+chargeMin(arr,t,c,n.kw)")
rep("+g.r*(100-n.rel)+(g.s||0)","+g.r*(seen(n)?0:100-n.rel)+(g.s||0)")
# The answer at the top leads to the checks now, so it needn't ask for them as well
rep("${older}${ask}${long}","${older}${long}");rep(",ask=gov?` So check ${gov===1?'it':'them'} before you leave.`:'';",";")
rep('''below is safer.':'Check them on Google Maps before you leave.'}`''','''below is safer.':''}`''')
# The page: its look, the section, and what it does
i=s.index('</style>\n<main class="w">');s=s[:i]+part('style.css')+s[i:]
rep('<section id="go">\n<h2>Ready to go?</h2>\n',part('section.html')+'<section id="go">\n<h2>Ready to go?</h2>\n<p id="ckGo" hidden></p>\n')
rep("function go(){\n",part('page.js').replace('@UNSEEN@',' '.join(json.load(open(KIT+'/data/looked.json'))['pump']))+"function go(){\n keepTrip();\n")
# On looked-up roads, a mark means new plans: the chargers they count on are measured first
rep("o.soc,o.end,o.ppl,o.bag,o.start]);","o.soc,o.end,o.ppl,o.bag,o.start,downs()]);")
rep("opts=choices(all,lim,bud);if(chosen>=opts.length)chosen=0}","opts=choices(all,lim,bud);if(keep){chosen=Math.max(0,opts.findIndex(p=>p.tags.includes(keep)));keep=''}if(chosen>=opts.length)chosen=0}")
rep(" if(any&&!evs.length&&done.sig!==sig){"," {const d=any&&!evs.length&&done.sig!==sig&&did(key,sig);if(d)done={sig,all:allPlans(o),part:d.part}}\n if(any&&!evs.length&&done.sig!==sig){")
rep("settle(q).catch(()=>({all:allPlans(q)})).then(","settle(q).catch(()=>({all:allPlans(q),failed:1})).then(")
rep("if(n&&riskOf(r.all)>=n)back(o.from,o.to);go()","if(n&&riskOf(r.all)>=n&&back(o.from,o.to))leftOpen(key,r.part||r.failed);if(!r.failed){setDid(key,sig,r.part);keepRoads(key,sig,r.part)}go()")
rep("$('again').onclick=()=>{done={};go()}","$('again').onclick=()=>{done={};const k=o.from+'>'+o.to;for(const R of cache[k]||[])if(R.g)R.g.did={};if(own){leftOpen(k,0);for(const x of [k,o.to+'>'+o.from])WIDE.off?.delete(x)}go()}")
rep(" const r=last=trip(o,evs);"," if(later&&!evs.length){const x=later;later=null;if(opts.length&&trip(o,x).items.some(i=>i.ev===x.length-1))evs=x}\n const r=last=trip(o,evs);")
rep("if(any?done.part:isOpen(key))recheck(msg,0,!any)}\n","if(any?done.part:isOpen(key))recheck(msg,0,!any);without(msg)}\n")
rep("'No time lost.'}${low}</p>${undo}`;\n   else{","'No time lost.'}${low}</p>${undo}${evs.length===1?'<button type=\"button\" id=\"notYet\">I haven\\'t left yet</button>':''}`;\n   else{")
rep("  draw();\n }\n}\n","  draw();checks();\n }\n}\n")
rep("""<span class="tag ${c.check?'':'mid'}">${c.check?'Confirmed by phone, '+c.check[1]:'Not confirmed yet'}</span>""","""<span class="tag ${c.check&&!c.check[2]?'':'mid'}" data-tag="${idOf(c)}"${c.check&&!c.check[2]?' data-phone="1"':''}>${c.check&&!c.check[2]?'Confirmed by phone, '+c.check[1]:'Not confirmed yet'}</span>""")
rep("${st.some(i=>i.c.check)?', apart from","${st.some(i=>i.c.check&&!i.c.check[2])?', apart from")
rep("""Check them on Google Maps before you leave, and if one is down, tap "It's down" to reroute.`""","""Check them before you leave, right below this list. If one turns out to be down when you get there, tap "I'm here, it's down" and we'll reroute you.`""")
# Two buttons with one name would be confusing: the one in the list of stops is for when you're standing there
rep("""${c.name}: it's down">It's down</button></li>`""","""${c.name}: I'm here, it's down">I'm here, it's down</button></li>`""")
rep("const lf=routeOf(o.from,o.to,o.road||0).left;","const lf=routeOf(o.from,o.to,o.road||0).left.filter(c=>!c.check[2]);")
# A change in the form starts afresh, but what the driver knows about a charger stays
rep("setPart(e.target.id);evs=[];go()});","setPart(e.target.id);evs=[];later=cut=null;keep=readAt=land='';go()});")
rep("setPart('from','');setPart('to','');evs=[];chosen=lim=bud=0;go();","setPart('from','');setPart('to','');evs=[];later=cut=null;keep=readAt=land='';chosen=lim=bud=0;go();")
rep("evs=d.evs||[];chosen=d.chosen||0;if(evs.length){const x=evs;evs=[];go();evs=x}}go()};","evs=[];later=d.evs?.length?d.evs:null;chosen=d.chosen||0}go()};")
rep("hot?.ready?hot.ready(start):start(hot?.data);","""// A kept trip that can't be drawn mustn't come back on every load
const begin=()=>{const d=keptTrip();if(!d)return start();try{start(d)}catch{noKeep=1;try{sessionStorage.removeItem(TRIP)}catch{}location.reload()}};
hot?.ready?hot.ready(start):hot?.data?start(hot.data):begin();""")
rep("We don't keep any of it.","We don't keep any of it. Your trip and your checks only stay in this tab, on your own device.")
# ---------- the chargers from the separate file ----------
i=s.rindex('<script>\n{');s=s[:i]+f'<script src="chargers.js?v={VER}"></script>\n'+s[i:]
rep("const both=o.from&&o.to,key=","$('late').hidden=!!globalThis.CHARGERS;const both=o.from&&o.to,key=")
rep('<div id="msg" role="status"></div>','<div id="msg" role="status"></div>\n<p id="late" class="low" hidden>Most of our charger list didn\'t load, so trips may look worse than they are. Check your internet and reload the page.</p>')
if not LIVE:
    rep('<meta name="theme-color"','<meta name="robots" content="noindex"><meta name="theme-color"');rep('<h1>Plan B</h1>','<h1>Plan B, test copy</h1>')
os.makedirs(os.path.dirname(OUT),exist_ok=True);open(OUT,'w',encoding='utf8').write(s);open(KIT+'/out/chargers.js','w',encoding='utf8').write(CJS)
if os.path.exists(KIT+'/map.html'):
    # The map page: the chargers on our own highways are built in, the rest come from chargers.js
    own={}
    for l in json.loads(subprocess.run(['node','-e',"const B=require('"+KIT+"/load.js')('"+SRC+"');console.log(JSON.stringify(B.REAL.map(r=>[r.id.split('-')[0],r.name,r.area,r.co,r.kw,r.plugs,r.guess?0:r.price,r.q,r.src,r.seen])))"],capture_output=True,text=True).stdout):
        p=num(l[7]) if re.match(r'^[\d.]+,[\d.]+$',l[7] or '') else P['C'].get(l[0])
        if l[0] in own or not p: continue
        own[l[0]]=[*l[:3],{'ChargeZone and Tata.ev':'ChargeZone','Statiq and Jio-bp':'Statiq'}.get(l[3],l[3]),*l[4:7],*[round(x,5) for x in p],l[8],l[9],'' if re.match(r'^[\d.]+,[\d.]+$',l[7]) else l[7]]
    lost=[i for i in {i for i,_ in rows} if i not in own];print('chargers without a spot for the map:',lost)
    m=open(KIT+'/map.html',encoding='utf8').read();m=m.replace('@OWN@',json.dumps(list(own.values()),ensure_ascii=False,separators=(',',':'))).replace('@VER@',VER).replace('@N@',NN).replace('@NB@',NB).replace('@STATES@',open(KIT+'/states.json').read()).replace('@TOWNS@',TOWNLIST)
    open(KIT+'/out/map.html','w',encoding='utf8').write(m)
print(OUT,len(s.encode()),'chargers.js',len(CJS.encode()),'chargers',N)
