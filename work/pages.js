// A page for each popular trip, such as mumbai-to-goa-by-ev.html, for people who come from a search. build.py runs this after the live build. usage: node pages.js
// Every figure comes from the planner itself (out/index.html and chargers.js) and every sentence about a stop says what the planner says. data/trips.json lists the trips, trip.html is the page around them. ui_trips.py checks them
const fs=require('fs'),K=__dirname+'/',SITE='https://evplanb.web.app/',rd=f=>fs.readFileSync(K+f,'utf8');
const B=require('./load.js')(K+'out/index.html'),T=JSON.parse(rd('data/trips.json')),APPS=JSON.parse(rd('data/apps.json')),UNSEEN=new Set(JSON.parse(rd('data/looked.json')).pump);
const HOMEPAGE=rd('out/index.html'),TPL=rd('out/trip.tpl.html'),SCENE=HOMEPAGE.match(/<svg id="scene"[\s\S]*?<\/svg>/)[0];
const E=t=>String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const START=420,hm=m=>{m=Math.round(m);return `${m/60|0} h ${m%60} min`},rs=n=>'₹'+Math.round(n).toLocaleString('en-IN'),n0=n=>n.toLocaleString('en-IN'),andList=l=>l.length>1?l.slice(0,-1).join(', ')+' and '+l.at(-1):l[0];
const clock=m=>{const x=Math.round(START+m),d=x/1440|0,H=(x/60|0)%24;return `${H%12||12}:${String(x%60).padStart(2,'0')} ${H<12?'am':'pm'}${d===1?' next day':d?' on day '+(d+1):''}`};
const name=p=>T.names[p]?.[0]||p,full=p=>T.names[p]?.[1]||p,both=p=>T.names[p]?.[2]||name(p),idOf=c=>c.id.split('-')[0],stopsOf=n=>n?`${n} charging stop${n>1?'s':''}`:'no charging stops',up=s=>s[0].toUpperCase()+s.slice(1);
const appOf=c=>APPS[(c.co||'').split(' and ')[0]]?.[0],carOf=([m,v])=>`${m} (${v.replace(/,? 2026 model| Long Range/,'')})`,short=m=>m.replace(/^(Tata|MG|Maruti Suzuki|Hyundai|Mahindra) /,'');
// The same trip in the planner. guide=1 only changes the line above the plan
const link=(from,to,[car,ver])=>'./#'+new URLSearchParams({from,to,car,ver,age:0,soc:90,end:20,ppl:2,bag:30,dep:'07:00',guide:1});
const ask=(from,to,[m,v])=>{const i=B.MODELS[m].findIndex(x=>x[0]===v);if(i<0)throw Error('no such car: '+m+' '+v);return {from,to,soc:90,end:20,ppl:2,bag:30,start:START,lim:0,bud:0,spec:B.specOf(m,i,0)}};
// The plan that the planner recommends, or null
const best=(from,to,car)=>{const q=ask(from,to,car),o=B.choices(B.allPlans(q),0,0);if(!o.length)return null;const p=o[0];q.road=p.road;q.goal=p.goal;return {...p,q,v:B.verdict(q,p.r,o),R:B.routeOf(from,to,p.road)}};
const onRoad=(from,to,car,road)=>{const q={...ask(from,to,car),road,goal:'balance'},r=B.trip(q,[]);return r.fail?null:{r,q,n:r.items.length,t:r.t}};
const petrol=(q,r)=>{const left=r.arr-q.soc,home=Math.max(0,-left)/100*q.spec.kwh*1.1*8,ev=Math.max(0,r.charge+home-Math.max(0,left)/100*q.spec.kwh*8),pet=r.D/15*109;return {pet:Math.round(pet/10)*10,save:Math.round((pet-ev)/10)*10}};
const kmTo=(a,b)=>{const k=Math.round(b.d-a.d);return k<1?'less than 1 km ahead':k+' km ahead'};
const seeUrl=c=>/^[\d.,]+$/.test(c.q)?'https://www.google.com/maps/search/EV+charging+station/@'+c.q+',17z':'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(c.q);
const stopList=(from,to,p)=>{let n=0;const end=(h,t)=>`<li class="end"><i></i><div><h3>${E(h)}</h3><p>${t}</p></div></li>`;
 const back=i=>{const two=!i.back.dest&&i.next&&!i.next.dest,t=i.back.dest?`carry on to ${name(to)}`:`${i.back.name}, ${kmTo(i,i.back)}`;
  return i.safe?`<p class="s">Backup${two?'s':''}: ${E(t)}${two?`, then ${E(i.next.name===i.back.name?'another one':i.next.name)}, ${kmTo(i,i.next)}`:''}</p>`:`<p class="low">${i.one?'Only just enough battery for a backup':'Not enough battery to reach the backup'}: ${E(t)}. Check this stop before you count on it.</p>`};
 return `<ol class="stops">\n${end(name(from),`Leave ${clock(0)} with 90%`)}\n${p.r.items.map(i=>{const c=i.c;n++;return `<li data-id="${idOf(c)}"><i>${n}</i><div><h3>${E(c.name)}</h3><p class="s">${E([c.co,c.area].filter(Boolean).join(', '))}</p>
<p>Arrive ${clock(i.at)}, ${Math.round(i.d)} km from ${E(name(from))}</p><div class="bar" aria-hidden="true"><b style="width:${i.arr}%"></b><u style="width:${i.dep-i.arr}%"></u></div>
<p>Charge from ${i.arr}% to <b>${i.dep}%</b>, about ${Math.round(i.min)} min, ${c.guess?'about ':''}${rs(i.rs)}</p>
<p class="s">${appOf(c)?'App: '+E(appOf(c)):"We don't know this one's app. Look for a QR code on the charger."}</p>${back(i)}${UNSEEN.has(idOf(c))?'<p class="low">Google Maps shows this pump, but no charger there (28 December 2026). Check it before you count on it.</p>':''}
<p class="s"><a href="${E(seeUrl(c))}" target="_blank" rel="noopener">See its reviews on Google Maps</a></p></div></li>`}).join('\n')}
${end(name(to),`Arrive ${clock(p.r.t)} with ${p.r.arr}%`)}\n</ol>`};
const appsOf=p=>{const l=[...new Set(p.r.items.map(i=>appOf(i.c)).filter(Boolean))];return l.length?` You need ${l.length>1?'these apps':'this app'}: ${E(andList(l))}. Install ${l.length>1?'them':'it'} and log in at home, as the signal can be weak at a charger.`:''};
const check=n=>`<p class="go"><b>Before you leave,</b> open ${n>1?"each charger's":"the charger's"} newest reviews on Google Maps. We haven't confirmed that ${n>1?'these chargers work':'this charger works'}.`;
const out={};
for(const t of T.trips){
 const {from,to}=t,A=name(from),Z=name(to),roads=B.roadsOf(from,to),label=(R,back)=>{const k=(back?[...R.via].reverse():R.via).join('>');if(t.roads[k]==null)throw Error(t.slug+': no name for the road '+k);return t.roads[k]};
 const p=best(from,to,T.main),w=best(to,from,T.main);if(!p||!w)throw Error(t.slug+': no plan');
 const D=p.r.D,main=carOf(T.main),nick=short(T.main[0]),list=p.R.chargers,far=Math.round(B.gaps(p.R)),url=SITE+t.slug+'.html',own=T.trips.filter(x=>x!==t);
 const title=`${A} to ${Z} by EV: charging stops, time and cost`;
 const desc=`${both(from)} to ${both(to)} is ${n0(D)} km. A ${T.main[0]} needs ${p.n?stopsOf(p.n):'no charging on the way'} and about ${hm(p.t)}. Stops and costs for ${T.cars.length} cars, and all ${list.length} fast chargers.`;
 const lead=`${p.v.k==='yes'?'Yes, an electric car can do it':'An electric car can do it, but with few backups'}${p.n?'':', often without charging on the way'}. A ${E(main)} ${p.n?'takes':'needs'} about ${hm(p.t)} for the ${n0(D)} km from ${E(full(from))} to ${E(full(to))}${p.n?`, with ${stopsOf(p.n)}`:` and arrives with ${p.r.arr}%`}.`;
 const h=[];const plug=Math.round(p.r.items.reduce((s,i)=>s+i.min,0)),toll=r=>r.toll?rs(r.toll):'None',money=petrol(p.q,p.r);
 h.push(`<h2>The plan in a ${E(nick)}</h2>`,`<p>On ${E(label(p.R))}${p.n?'. '+E(p.v.t):', without charging on the way.'}</p>`,
  `<div class="sum"><div><b>${hm(p.t)}</b><span>in total</span></div><div><b>${p.n}</b><span>${p.n===1?'charging stop':'charging stops'}${p.n?`, ${plug} min plugged in`:''}</span></div><div>${p.n?`<b>${rs(p.r.charge)}</b><span>charging on the way</span>`:`<b>${p.r.arr}%</b><span>left when you arrive</span>`}</div><div><b>${toll(p.r)}</b><span>${p.r.toll?'tolls, roughly':'tolls'}</span></div></div>`);
 if(t.note)h.push(`<p>${E(t.note)}</p>`);
 const save=`A petrol car would burn about ${rs(money.pet)} of petrol, at 15 km a litre and ₹109 a litre. You save about ${rs(money.save)}, before tolls.`;
 if(p.n)h.push(stopList(from,to,p),check(p.n)+appsOf(p)+'</p>',`<p>${save}</p>`);
 else{h.push(`<p>${save}</p>`);
  const s=best(from,to,T.small);if(s&&s.n)h.push(`<h2>With a small battery: a ${E(short(T.small[0]))}</h2>`,`<p>A ${E(carOf(T.small))} needs ${stopsOf(s.n)} and about ${hm(s.t)}.${s.road!==p.road?` It takes ${E(label(s.R))}.`:''} ${E(s.v.t)}</p>`,stopList(from,to,s),check(s.n)+appsOf(s)+'</p>')}
 // The other cars, by their range on a highway
 const rows=T.cars.map(c=>({c,x:best(from,to,c),km:Math.round(ask(from,to,c).spec.km*.9/5)*5})).sort((a,b)=>a.km-b.km);
 h.push(`<h2>${A} to ${Z} in other cars</h2>`,`<table><thead><tr><th scope="col">Car</th><th scope="col">Stops</th><th scope="col">Time</th><th scope="col">Charging</th></tr></thead><tbody>\n${rows.map(({c,x,km})=>`<tr data-car="${E(c[0])}"><th scope="row"><a href="${E(link(from,to,c))}">${E(c[0])}</a><small>${E(c[1].replace(/,? 2026 model| Long Range/,''))}, ${km} km${x&&x.v.k==='risk'?'. Few backups':''}</small></th>${x?`<td>${x.n||'None'}</td><td>${hm(x.t)}</td><td>${rs(x.r.charge)}</td>`:'<td colspan="3">Not possible with the chargers we know</td>'}</tr>`).join('\n')}\n</tbody></table>`,
  `<p class="s">New cars that leave at 7 am with 90% battery, 2 people and 30 kg of luggage, and arrive with at least 20%. Under each car: its battery and roughly how far that goes on a highway. The charge you leave home with isn't in the cost. Tap a car to open its plan and change anything.</p>`);
 // The ways to go, with the plan of the same car on each. The one in the plan comes first
 if(roads.length>1){const l=roads.map((R,i)=>({R,i,x:i===p.road?p:onRoad(from,to,T.main,i)})).sort((a,b)=>(b.i===p.road)-(a.i===p.road));
  h.push(`<h2>Which road is better?</h2>`,`<p>The plan above takes the best mix of time, cost and backups. This is how the roads compare for a ${E(nick)}:</p>`,`<ul class="roads">\n${l.map(({R,i,x})=>{const bad=x?.r.items.filter(s=>!s.safe).length;
   return `<li><b>${E(up(label(R)))}</b>${i===p.road?' (the plan above)':''}: ${n0(R.D)} km. ${x?`About ${hm(x.t)} with ${stopsOf(x.n)}, and ${R.toll?'about '+rs(R.toll)+' in tolls':'no tolls'}.`:'Not possible with the chargers we know.'} It has ${R.chargers.length} fast chargers, and the longest stretch without one is ${Math.round(B.gaps(R))} km.${bad?` If ${bad>1?'one of your stops':x.n>1?'one of the stops':'the stop'} is down, you may not reach another charger.`:''}</li>`}).join('\n')}\n</ul>`)}
 h.push(`<h2>${Z} to ${A}, the way back</h2>`,`<p>${w.n?`A ${E(nick)} takes about ${hm(w.t)} with ${stopsOf(w.n)}: ${E(andList(w.r.items.map((i,k)=>`${i.c.name} (${Math.round(i.d)} km${k?'':' from '+Z})`)))}.`:`A ${E(nick)} needs no charging on the way back${p.n?'':' either'}. It takes about ${hm(w.t)} and arrives with ${w.r.arr}%.`}${roads.length>1?` That's on ${E(label(w.R,1))}.`:''}${w.v.k==='risk'?' '+E(w.v.t):''}</p>`,
  `<p><a href="${E(link(to,from,T.main))}">Open the way back in Plan B</a></p>`);
 const co={};for(const c of list){const k=c.co||'';co[k]=(co[k]||0)+1}
 const cos=Object.entries(co).filter(([k])=>k).sort((a,b)=>b[1]-a[1]||(a[0]<b[0]?-1:1)),top=cos.slice(0,6),rest=list.length-top.reduce((s,x)=>s+x[1],0);
 h.push(`<h2>All ${list.length} fast chargers we know on this road</h2>`,`<p>${E(andList([...top.map(([k,n])=>k+' '+n),...(rest?[rest+(rest>1?' others':' other')]:[])]))}. The longest stretch without one is ${far} km. You can also see them <a href="map.html">on a map</a>.</p>`,
  `<details><summary>Show the list, from ${E(A)} to ${E(Z)}</summary><ol class="all">\n${list.map(c=>`<li><span>km ${Math.round(c.d)}</span><div><b>${E(c.name)}</b><span>${E([c.area,c.co&&!c.name.includes(c.co)?c.co:'',c.as||c.src==='c'||c.src==='j'?'':c.kw+' kW',c.x>=3?`adds ${Math.round(c.x)} km`:''].filter(Boolean).join(', '))}</span></div></li>`).join('\n')}\n</ol><p class="s">Where no power is shown, the charger's list doesn't give it.</p></details>`);
 h.push(`<h2>More trips by EV</h2>`,`<ul class="more">\n${own.map(x=>`<li><a href="${x.slug}.html">${E(name(x.from))} to ${E(name(x.to))}</a></li>`).join('\n')}\n</ul>`,`<p class="s">Worked out on ${T.day}. Chargers, prices and roads change, so <a href="${E(link(from,to,T.main))}">open this trip in Plan B</a> for the newest plan.</p>`);
 const scene=SCENE.replace('id="scene" ','').replace(/ id="ms(To|Km)"/g,'').replace('>Where to?<',`>${E(Z)}<`).replace('>?<',`>${n0(D)}<`).replace('font-size="22"',`font-size="${Math.min(22,Math.round(1380/Z.length)/10)}"`).replace('role="img" aria-label="An electric car on a hill road beside a milestone"',`role="img" aria-label="An electric car on a hill road beside a milestone: ${E(Z)} ${n0(D)} km"`);
 const f={TITLE:E(title),DESC:E(desc),URL:url,PIC:SITE+t.slug+'.png',H1:`${E(A)} to ${E(Z)} by EV`,LEAD:lead,PLAN:E(link(from,to,T.main)),SCENE:scene,MAIN:h.join('\n')};
 const x=TPL.replace(/\{\{([A-Z0-9]+)\}\}/g,(_,k)=>{if(f[k]==null)throw Error('nothing for '+k);return f[k]});
 if(/undefined|NaN|\{\{|\[object/.test(x))throw Error(t.slug+': something is missing on the page');
 out[t.slug+'.html']=x;
 console.log(t.slug,D+' km,',p.n,'stops,',hm(p.t)+',',list.length,'chargers,',Buffer.byteLength(x),'bytes, title',title.length,'description',desc.length)}
// What search engines read first
out['sitemap.xml']=`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${['','map.html',...T.trips.map(t=>t.slug+'.html'),'about.html'].map(u=>`<url><loc>${SITE}${u}</loc><lastmod>${T.iso}</lastmod></url>`).join('\n')}\n</urlset>\n`;
out['robots.txt']=`User-agent: *\nAllow: /\nSitemap: ${SITE}sitemap.xml\n`;
for(const n in out)fs.writeFileSync(K+'out/'+n,out[n]);
fs.unlinkSync(K+'out/trip.tpl.html');
