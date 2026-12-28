// Steps 2 and 3 of measuring new chargers on our own 35 highways.
// Step 2: node tools/own_measure.js ask  -> /tmp/own/legs_q.json (which chargers of the government's list lie along which road, 30 in a question: 12 km before it, the charger, 12 km after it)
// Step 3: node tools/own_measure.js rows -> data/own_new.json: [id, km on our road, extra km one way, extra km the other way]
// The same for ChargeZone's stations: node tools/own_measure.js ask e cz, then rows e cz. It takes the chargers of the last build, keeps the other rows of own_new.json, and measures the stations of data/fix_cz.txt again (exact spots for rows of base.html)
// 'est' instead of 'rows' guesses the extra km from the distance to the road (only to try the page out)
const fs=require('fs'),CZ=process.argv[4]==='cz',B=require('../load.js')(__dirname+'/../out/test.html',CZ?{...new Function(fs.readFileSync(__dirname+'/../out/chargers.js','utf8')+';return CHARGERS')(),own:[]}:JSON.parse(fs.readFileSync('/tmp/own/chargers0.json')));
const FIX=CZ?Object.fromEntries(fs.readFileSync(__dirname+'/../data/fix_cz.txt','utf8').split('\n').filter(l=>l&&l[0]!=='#').map(l=>l.split(' ')).map(([i,p])=>['c'+i,p.split(',').map(Number)])):{},OLD=CZ?JSON.parse(fs.readFileSync(__dirname+'/../data/own_new.json')).filter(r=>r[0][0]!=='c'):[];
const mode=process.argv[2],rad=Math.PI/180,Q=JSON.parse(fs.readFileSync('/tmp/own/lines_q.json')),A=JSON.parse(fs.readFileSync(__dirname+'/../data/own_lines.json')),gap=B.gap,batch=process.argv[3]||'';
// The second batch: lines that were asked again
const F2=__dirname+'/../data/own_lines2.json';if(fs.existsSync(F2)){const q2=JSON.parse(fs.readFileSync('/tmp/own/lines_q2.json')),a2=JSON.parse(fs.readFileSync(F2));q2.forEach((q,i)=>{if(q.at!=null)A[q.at]=a2[i];else if(!q.look){Q.push(q);A.push(a2[i])}})}
const F3=__dirname+'/../data/own_lines3.json';if(fs.existsSync(F3)){Q.push(...JSON.parse(fs.readFileSync('/tmp/own/lines_q3.json')));A.push(...JSON.parse(fs.readFileSync(F3)));
 // The route service has a gap on the way down from Srinagar and goes over the Mughal Road instead (324 km). So there: the line of the way up, turned round, and points that face down
 const i=Q.findLastIndex(q=>q.n==='Srinagar,Jammu'),u=A[i-1];A[i]={km:u.km,s:u.s,L:B.line(u.s).reverse(),bear:1}}
const LAST=/^(Krishnagiri>Salem|Salem>Coimbatore)|^Jammu>Srinagar<$/;
const LATE=/^(Krishnagiri>Salem|Bengaluru>Salem|Salem>Madurai|Salem>Coimbatore)|^(Amravati>Nagpur|Akola>Amravati|Khamgaon>Akola|Jalna>Khamgaon|Chhatrapati Sambhajinagar>Jalna|Maliwada>Chhatrapati Sambhajinagar|Jammu>Srinagar|Pathankot>Jammu)<$/;
const row=t=>fs.readFileSync(__dirname+'/../base.html','utf8').split('\n').find(l=>l.startsWith(t)),{WAYS,TURN}=Function(row('const WAYS=').split(' // ')[0]+';return {WAYS,TURN}')(),ZONE=Function(row('const ZONE=')+';return ZONE')();
const id=c=>c.id.split('-')[0],spot=c=>/^[\d.]+,[\d.]+$/.test(c.q)?c.q.split(',').map(Number):null,len=k=>B.ROADS.find(r=>r[0]+'>'+r[1]===k)[2];
const REAL=B.REAL.filter(c=>c.src!=='b'),have=new Set(JSON.parse(fs.readFileSync(__dirname+'/../extra.json')).map(e=>e.id)),NEW=B.EXTRA.filter(e=>e.src===(CZ?'c':'b')&&have.has(e.id));
const spotAt=(L,at,d)=>{let a=0,b=at.length-1;while(b-a>1){const m=a+b>>1;at[m]<d?a=m:b=m}const f=Math.min(1,Math.max(0,(d-at[a])/(at[b]-at[a]||1)));return [L[a][0]+(L[b][0]-L[a][0])*f,L[a][1]+(L[b][1]-L[a][1])*f]};
const nearest=(L,at,p,max)=>{let d=0,off=1e9;const c=Math.cos(p[0]*rad)*111.19;for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i];if(Math.min(Math.abs(a[0]-p[0]),Math.abs(b[0]-p[0]))*111>max+3&&(a[0]-p[0])*(b[0]-p[0])>0)continue;
 const x=(b[1]-a[1])*c,y=(b[0]-a[0])*111.19,u=(p[1]-a[1])*c,v=(p[0]-a[0])*111.19,f=Math.min(1,Math.max(0,(u*x+v*y)/(x*x+y*y||1))),e=Math.hypot(u-x*f,v-y*f);if(e<off){off=e;d=at[i-1]+(at[i]-at[i-1])*f}}return {d,off}};
// How far from the town the special distances for driving past it reach, on this road
const zoneKm=(town,k,first)=>{const b=B.REALROADS[k],l=len(k),on=c=>c.km>=b&&c.km<b+l,o=c=>first?c.km-b:b+l-c.km;
 if(ZONE[town]){const z=ZONE[town].split(' ').map(x=>x.split('-')[0]);return Math.min(35,Math.max(18,...REAL.filter(c=>on(c)&&z.includes(id(c))).map(o).filter(x=>x<45)))+1}
 if(WAYS[town])return Math.min(30,Math.max(8,...REAL.filter(c=>on(c)&&TURN[id(c)]?.[0]===town).map(o).filter(x=>x<40)))+1;
 return 0};
const best={},W={},notes=[]; // W[road>charger]={k,id,km:[..],s,n}
const jobs=[]; // {n: name, dir, key, p, d, L, at, km}
const all=[];for(let c=0;c<Q.length;c+=2)for(const h of [0,1])all.push([c,h]);
for(const pass1 of [1,0])for(const [c,h] of all){{const q=Q[c+h],a=A[c+h];if(!a||a.err||!a.s){notes.push('no line: '+q.n);continue}
  const L=a.L||B.line(a.s),at=B.walk(L,a.km),N=q.n.split(',');
  // our own chargers right on this line tell where our km are on it
  const P=[];for(let i=1;i<N.length;i++){const f=N[i-1]+'>'+N[i],r=N[i]+'>'+N[i-1],k=B.REALROADS[f]!=null?f:r,flip=k===r,b=B.REALROADS[k],l=len(k);
   let an=REAL.filter(x=>x.km>=b&&x.km<b+l&&spot(x)).map(x=>({u:flip?b+l-x.km:x.km-b,...nearest(L,at,spot(x),2)})).filter(x=>x.off<.5).sort((x,y)=>x.d-y.d);
   if(an.length){const m=an.map(x=>x.d-x.u).sort((x,y)=>x-y)[an.length>>1];an=an.filter(x=>Math.abs(x.d-x.u-m)<=6+.04*l);const o=[];for(const x of an)if(!o.length||x.u>o.at(-1).u&&x.d>o.at(-1).d)o.push(x);an=o}
   P.push({k,flip,b,l,an,A:N[i-1],B:N[i]})}
  // where each part starts and ends on the line
  const cut=[0];for(let i=0;i<P.length-1;i++){const p=P[i],z=P[i+1],e=p.an.length?p.an.at(-1).d+p.l-p.an.at(-1).u:null,s=z.an.length?z.an[0].d-z.an[0].u:null;cut.push(e!=null&&s!=null?(e+s)/2:e??s??null)}cut.push(a.km);
  for(let i=1;i<cut.length-1;i++)if(cut[i]==null){let j=i;while(cut[j]==null)j++;const t0=P.slice(i-1,j).reduce((t,p)=>t+p.l,0);cut[i]=cut[i-1]+(cut[j]-cut[i-1])*P[i-1].l/t0}
  const good=REAL.filter(x=>P.some(p=>x.km>=p.b&&x.km<p.b+p.l&&(p.flip?x.n:x.s)<=1)&&spot(x)&&!TURN[id(x)]),on=good.filter(x=>nearest(L,at,spot(x),3).off<.4).length;notes.push(`${N[0]}-${N.at(-1)} ${Math.round(a.km)}/${q.km} km, on the line ${on}/${good.length}, parts ${P.map((p,i)=>Math.round(cut[i+1]-cut[i])+'/'+p.l+'('+p.an.length+')').join(' ')}`);
  if(pass1){P.forEach((p,i)=>{const f=p.k+(p.flip?'<':'>'),r=(cut[i+1]-cut[i])/p.l,v=p.an.length-(r<.75||r>1.3?50:0);if(!best[f]||v>best[f][0])best[f]=[v,c+h]});continue}
  P.forEach((p,i)=>{const f=p.k+(p.flip?'<':'>');if(best[f][1]!==c+h||best[f][0]<-9||batch==='a'&&LATE.test(f)||batch==='b'&&!LATE.test(f)||batch==='c'&&!LAST.test(f))return;
   const kmOf=d=>{const n=p.an;let u;if(!n.length)u=(d-cut[i])/(cut[i+1]-cut[i])*p.l;else if(d<=n[0].d)u=n[0].u-(n[0].d-d);else if(d>=n.at(-1).d)u=n.at(-1).u+d-n.at(-1).d;else{let j=1;while(n[j].d<d)j++;u=n[j-1].u+(n[j].u-n[j-1].u)*(d-n[j-1].d)/(n[j].d-n[j-1].d)}return Math.min(p.l-.3,Math.max(.3,u))};
   const pass=(t,o)=>WAYS[t]&&!ZONE[t]&&WAYS[t].length===2&&o, z0=pass(p.A,i>0)?0:zoneKm(p.A,p.k,!p.flip),z1=pass(p.B,i<P.length-1)?0:zoneKm(p.B,p.k,p.flip);
   const test=mode==='est'?[]:CZ?REAL.filter(x=>FIX[id(x)]&&x.km>=p.b&&x.km<p.b+p.l).map(x=>({id:'='+x.id,p:FIX[id(x)]})):REAL.filter((x,j)=>x.km>=p.b&&x.km<p.b+p.l&&spot(x)&&!TURN[id(x)]&&j%19===0).map(x=>({id:'='+x.id,p:spot(x)}));
   for(const e of [...NEW,...test]){const r=nearest(L,at,e.p,5.6);if(r.off>5.6||r.d<cut[i]||r.d>=cut[i+1])continue;const u=kmOf(r.d);if(e.id[0]!=='='&&(u<z0||p.l-u<z1))continue;
    const w=W[p.k+' '+e.id]??={k:p.k,id:e.id,km:[],off:[]};w.km.push(p.b+(p.flip?p.l-u:u));w.off.push(r.off);jobs.push({w,side:p.flip?'n':'s',e,d:r.d,off:r.off,L,at,D:a.km,bear:a.bear})}})}}
if(mode==='notes')console.log(notes.slice(notes.length/2).join('\n'));console.log('no good line for',Object.entries(best).filter(([,v])=>v[0]<-9).map(x=>x[0]).join(', ')||'none');
const list=Object.values(W);console.log('chargers along our roads',list.filter(w=>w.id[0]!=='=').length,'different',new Set(list.filter(w=>w.id[0]!=='=').map(w=>w.id)).size,'to measure',jobs.length);
// Right beside the road always; further off only where there are few others
const crowd={};for(const j of jobs)if(Math.min(...j.w.off)<=2.2&&j.e.id[0]!=='=')(crowd[j.w.k]??=[]).push(j.w.km[0]);for(const c of REAL)for(const k in B.REALROADS)if(c.km>=B.REALROADS[k]&&c.km<B.REALROADS[k]+len(k)&&Math.min(c.s,c.n)<=5)(crowd[k]??=[]).push(c.km);
for(const r of OLD)for(const k in B.REALROADS)if(r[1]>=B.REALROADS[k]&&r[1]<B.REALROADS[k]+len(k)&&Math.min(r[2],r[3])<=5)(crowd[k]??=[]).push(r[1]);
const pick=jobs.filter(j=>j.e.id[0]==='='||Math.min(...j.w.off)<=2.2||(crowd[j.w.k]||[]).filter(k=>Math.abs(k-j.w.km[0])<=15).length<4);
const face=(j,d)=>{const p=spotAt(j.L,j.at,Math.max(0,d-.15)),q=spotAt(j.L,j.at,Math.min(j.D,d+.15));return Math.round((Math.atan2((q[1]-p[1])*Math.cos(p[0]*rad),q[0]-p[0])/rad+360)%360)+',60'};
if(mode==='ask'){const out=[],by=new Map();for(const j of pick){const k=j.L;(by.get(k)||by.set(k,[]).get(k)).push(j)}let cur=[];const flush=()=>{if(cur.length)out.push({n:String(out.length),kind:'legs',p:cur.flatMap(j=>[spotAt(j.L,j.at,Math.max(0,j.d-12)),j.e.p,spotAt(j.L,j.at,Math.min(j.D,j.d+12))]),...(cur[0].bear?{b:cur.flatMap(j=>[face(j,Math.max(.1,j.d-12)),'',face(j,Math.min(j.D-.1,j.d+12))]).join(';')}:{}),of:cur.map(j=>[j.w.k,j.w.id,j.side,+(Math.min(j.D,j.d+12)-Math.max(0,j.d-12)).toFixed(3)])});cur=[]};
 for(const l of by.values()){l.sort((x,y)=>x.d-y.d);if(l[0].bear)flush();for(const j of l){cur.push(j);if(cur.length===30)flush()}if(l[0].bear)flush()}flush();fs.writeFileSync(`/tmp/own/legs_q${batch}.json`,JSON.stringify(out));console.log(out.length,'questions for',pick.length,'distances')}
if(mode==='rows'||mode==='est'){const M={};if(mode==='rows'){let miss=0,wrong=0;const q=[],r=[];for(const f of CZ?[batch]:['a','b','d','c'])if(fs.existsSync(`/tmp/own/legs_q${f}.json`)&&fs.existsSync(__dirname+`/../data/own_legs_${f}.json`)){const x=JSON.parse(fs.readFileSync(`/tmp/own/legs_q${f}.json`));q.push(...x);r.push(...JSON.parse(fs.readFileSync(__dirname+`/../data/own_legs_${f}.json`)).filter(z=>/^\d+$/.test(z.n)))}q.forEach((z,i)=>{const l=r[i]?.l;if(!l){miss+=z.of.length;return}z.of.forEach(([k,n,s,base],j)=>{const p=z.p.slice(3*j,3*j+3),good=[0,1].every(h=>l[3*j+h]/1000>=gap(p[h],p[h+1])*.98-.6);if(good)M[k+' '+n+' '+s]=Math.max(0,(l[3*j]+l[3*j+1])/1000-base);else{delete M[k+' '+n+' '+s];wrong++}})});console.log('without an answer',miss,'impossible answers left out',wrong)}
 const out=[],chk=[];for(const j of pick){const m=mode==='est'?2.6*j.off+(j.off<.25?0:1):M[j.w.k+' '+j.w.id+' '+j.side];if(m!=null)j.w[j.side]=Math.round(m*10)/10}
 for(const w of list){const km=Math.round(w.km.reduce((a,b)=>a+b,0)/w.km.length*10)/10;if(w.id[0]==='='){const c=REAL.find(c=>c.id===w.id.slice(1));chk.push([w.id,w.k,'km',+(km-c.km).toFixed(1),'s',c.s,w.s,'n',c.n,w.n]);continue}
  if(Math.min(w.s??99,w.n??99)<=12)out.push([w.id,km,w.s??99,w.n??99])}
 // On two of our roads? Then the two where it's easiest to reach
 const per={};for(const r of out)(per[r[0]]??=[]).push(r);const keep=Object.values(per).flatMap(l=>l.sort((a,b)=>Math.min(a[2],a[3])-Math.min(b[2],b[3])).slice(0,3)).sort((a,b)=>a[1]-b[1]);if(CZ)console.log(keep.map(r=>r.join(' ')).join('\n'));
 fs.writeFileSync(__dirname+'/../data/own_new.json',JSON.stringify([...OLD,...keep].sort((a,b)=>a[1]-b[1])).replace(/\],\[/g,'],\n['));console.log('rows',keep.length,'chargers',Object.keys(per).length,'easy (up to 5 km) one way',keep.filter(r=>r[2]<=5).length,'the other way',keep.filter(r=>r[3]<=5).length);
 if(chk.length){fs.writeFileSync('/tmp/own/check.json',JSON.stringify(chk));const e=chk.filter(c=>c[6]!=null&&c[9]!=null);console.log('our own rows measured again:',e.length,'km off by more than 3:',e.filter(c=>Math.abs(c[3])>3).length,'extra km within 1:',e.filter(c=>Math.abs(c[5]-c[6])<=1).length,e.filter(c=>Math.abs(c[8]-c[9])<=1).length);console.log(e.filter(c=>Math.abs(c[5]-c[6])>1||Math.abs(c[8]-c[9])>1||Math.abs(c[3])>3).slice(0,25).map(c=>c.join(' ')).join('\n'))}}
// A charger off the road can't have a detour that's much shorter than twice its distance to the road: then the service moved it to the highway itself
if(CZ&&mode==='rows')for(const c of chk)console.log('exact spot',c.join(' '),'km',REAL.find(x=>'='+x.id===c[0]).km);
if(mode==='rows'){const odd=[];for(const w of list){if(w.id[0]==='=')continue;const o=Math.min(...w.off),m=Math.min(w.s??99,w.n??99);if(o>.35&&m<1.6*o)odd.push([w.id,w.k,'off '+o.toFixed(2),w.s,w.n])}
 const ids=[...new Set(odd.map(x=>x[0]))],at=new Map(NEW.map(e=>[e.id,e.p])),l=ids.map(i=>[i,at.get(i)]).sort((a,b)=>a[1][0]-b[1][0]),out=[];for(let i=0;i<l.length;i+=40)out.push({n:l.slice(i,i+40).map(x=>x[0]).join(','),kind:'legs',p:l.slice(i,i+40).map(x=>x[1])});fs.writeFileSync('/tmp/own/snap_q.json',JSON.stringify(out));console.log('odd:',odd.length);console.log(odd.sort((a,b)=>parseFloat(b[2].slice(4))-parseFloat(a[2].slice(4))).slice(0,40).map(x=>x.join(' ')).join('\n'))}
