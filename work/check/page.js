// ---------- Check before you leave ----------
// keep: the kind of plan to stay with when the plan changes. cut: the charger the driver just marked, until we've said what changed. later: what the driver told us on the way, while the roads of a kept trip load.
// readAt: the stop whose reviews were opened last. land: go back to that stop after the page was loaded again
// quiet: until when a tap doesn't count, because the list has just changed under the finger
let keep='',cut=null,later=null,readAt='',land='',noKeep=0,quiet=0;
// Pumps of the government's list where Google Maps showed the pump but no charger, when we looked on 28 December 2026
const UNSEEN=new Set('@UNSEEN@'.split(' '));
const day=()=>new Date().toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}),DAY=864e5;
const fine=i=>MINE[idOf(i.c)]?.[0]==='ok',some=(n,one)=>n===1?one:n===2?'both your stops':`all ${n} of your stops`;
// The chargers that the driver left out of this trip
const outs=()=>{const k=[o.from+'>'+o.to,o.to+'>'+o.from],on=new Set(roadsOf(o.from,o.to).flatMap(R=>R.left.map(idOf)));return Object.entries(MINE).filter(([id,m])=>m[0]==='down'&&(k.includes(m[4])||on.has(id)))};
const andList=l=>l.length>1?l.slice(0,-1).join(', ')+' and '+l.at(-1):l[0],putBack=([id,m])=>`<button type="button" data-ck="${id}" data-v="">Put ${m[3]} back</button>`;
// What changed after a charger was taken out or put back
const said=(c,st)=>{const n=st.length,d=Math.round(last.t-c.t),long=m=>m<60?m+' min':hm(m),stops=n?`${n} stop${n===1?'':'s'}`:'no stops';
 if(c.back)return `<p><b>${c.name} counts again.</b> Your plan has ${stops} and takes ${hm(last.t)}.</p>`;
 const add=st.filter(i=>!c.ids.includes(idOf(i.c))&&!fine(i)).length,way=last.by.join(),m=Math.round((last.cost-c.cost)/10)*10;
 const does=['takes '+(d>1?long(d)+' longer':d<-1?long(-d)+' less':'about as long'),m&&`costs about ${rs(Math.abs(m))} ${m>0?'more':'less'}`,way!==c.by&&`goes another way${way?', through '+andList(last.by.map(short)):''}`].filter(Boolean);
 return `<p><b>${c.name} is out.</b> Here's a new plan from ${short(o.from)}, with ${stops}. It ${andList(does)}.${$('ans').className==='risk'&&c.k!=='risk'?' <b>Careful, this one is riskier.</b> <a href="#ans">See why</a>.':''}${add?` ${add===1?n===1?'The stop':'One stop':n===add?'The stops':add+' stops'} ${add===1?'is':'are'} new, so check ${add===1?'it':'them'} too.`:''}${note?' '+note.trim():''}</p><button type="button" data-ck="${c.id}" data-v="">Undo</button>`};
// The three buttons at a stop. asks: the stop where "It's down" was tapped, until the driver says where they are: planning from the start and rerouting on the way are two different things
let asks='';
const tools=(i,n)=>{const c=i.c,id=idOf(c),ok=fine(i),ask=asks===id;
 return `<div class="ckb" role="group" aria-label="Stop ${n}, ${c.name}"><a href="${seeUrl(c)}" target="_blank" rel="noopener" data-at="${id}" aria-label="See reviews of ${c.name} on Google Maps">Reviews</a><button type="button" data-ck="${id}" data-v="ok" aria-pressed="${ok}">${ok?'✓ Fine':'Looks fine'}</button><button type="button" data-ask="${id}" aria-expanded="${ask}">It's down</button>${ask?`<p>Where are you now?</p><div class="ask"><button type="button" data-ck="${id}" data-v="down">Not left yet</button><button type="button" data-id="${c.id}">At this charger</button></div>`:''}</div>${ok&&MINE[id][1]!==day()?`<p class="s">You checked it on ${MINE[id][1]}.</p>`:''}`};
// What the driver checked so far. same: only something at this one stop changed, so the message above the list stays and nothing moves
function checks(same){
 const top=()=>(same&&$('ck-'+same)||$('list')).getBoundingClientRect().top,y=same?top():0;
 const st=evs.length||!last||last.fail?[]:last.items.filter(i=>!i.down&&!i.bat),L=evs.length?[]:outs(),n=st.length,k=st.filter(fine).length,all=n&&k===n;
 const c=cut;if(!same){cut=null;$('ckMsg').innerHTML=c?said(c,st):''}else st.forEach((i,j)=>{$('ck-'+idOf(i.c)).querySelector('.ckw').innerHTML=tools(i,j+1)});
 $('ckP').textContent=!n?'':all?`✓ ${n===1?'Checked':n===2?'Both checked':`All ${n} checked`}. You're ready to go.`:`${k} of ${n} checked`;
 $('ckOut').innerHTML=L.length?`<p class="s">Left out, because you marked ${L.length===1?'it':'them'} as down: ${andList(L.map(([,m])=>m[3]))}.</p>${L.map(putBack).join('')}`:'';
 // The same news in the answer at the top and in "Ready to go?"
 $('ckTop')?.remove();if(n)$('ans').insertAdjacentHTML('beforeend',`<a id="ckTop" href="#ck">${all?`✓ You've checked ${some(n,'your stop')}`:`Check ${k?'the other '+(n-k===1?'stop':n-k+' stops'):'your '+(n===1?'stop':n+' stops')} before you leave`}</a>`);
 $('ckGo').hidden=!n;$('ckGo').innerHTML=!n?'':all?`✓ You've checked ${some(n,'your stop')}.`:`You haven't checked ${k?`${n-k} of your ${n} stops`:n===1?'your stop':`your ${n} stops`} yet. <a href="#ck">Check before you leave</a>`;
 if(same){const d=top()-y;if(Math.abs(d)>.5)scrollBy(0,d);return}
 if(c){quiet=Date.now()+700;$('ck').scrollIntoView({block:'start'});$('ckMsg').focus({preventScroll:true})}
 else if(land){const e=$('ck-'+land);land='';e?.scrollIntoView({block:'start'})}
}
// No plan without the chargers that the driver marked: say so, with a way to put them back
const without=msg=>{const L=outs();if(L.length)msg.insertAdjacentHTML('beforeend',`<p class="out">That's without ${andList(L.map(([,m])=>m[3]))}, because you marked ${L.length===1?'it':'them'} as down.</p>${L.map(putBack).join('')}`);land='';if(cut){cut=null;quiet=Date.now()+700;msg.scrollIntoView({block:'nearest'});msg.querySelector('[data-ck]')?.focus({preventScroll:true})}};
// The driver looked at a charger. v: 'ok', 'down', or '' to take that back
const tell=(id,v)=>{if(Date.now()<quiet)return;const key=o.from+'>'+o.to,m=MINE[id],i=last?.items.find(i=>i.c&&idOf(i.c)===id),name=i?.c.name||m?.[3];
 if(v==='ok'&&m?.[0]==='ok')v='';
 if(v!=='down'&&m?.[0]!=='down'){asks='';mark(id,v,day(),1,name,key,0,Date.now());checks(id);$('list').querySelector(`[data-ck="${id}"][data-v=ok]`)?.focus({preventScroll:true});readAt='';keepTrip();return}
 keep=opts[chosen]?.tags[0]||m?.[7]||'';readAt='';cut={id,name,back:!v,t:last.t,cost:last.cost,by:last.by.join(),k:$('ans').className,ids:last.items.filter(i=>i.c).map(i=>idOf(i.c))};
 mark(id,v,day(),1,name,key,WIDE.has(key)?1:0,Date.now(),keep);
 // Put back? Then start from our own highways again, if that's what the trip was on
 if(!v&&!m[5])for(const k of [key,o.to+'>'+o.from])if(WIDE.has(k)){WIDE.delete(k);delete cache[k]}
 evs=[];go();if($('out').hidden)$('msg').scrollIntoView({block:'nearest'})};
document.addEventListener('click',e=>{const a=e.target.closest('#list a[data-at]'),b=e.target.closest('button');
 if(a){readAt=a.dataset.at;keepTrip()}
 else if(b?.dataset.ask){if(Date.now()<quiet)return;const id=b.dataset.ask;asks=asks===id?'':id;checks(id);$('list').querySelector(`[data-ask="${id}"]`)?.focus({preventScroll:true})}
 else if(b?.dataset.ck)tell(b.dataset.ck,b.dataset.v);
 // "It's down" in the list of stops means that you're there. Not left yet? Then plan around it from the start instead
 else if(b?.id==='notYet'){const id=evs[0].id.split('-')[0];evs=[];last=trip(o,[]);tell(id,'down')}});
// Phones often load a page again after you've been in another app. So the trip and the checks stay in this tab, on this device, for a day
const TRIP='plan-b-trip';
const keepTrip=()=>{if(!noKeep)try{sessionStorage.setItem(TRIP,JSON.stringify({t:Date.now(),v:Object.fromEntries(ids.map(i=>[i,$(i).value])),spots:['from','to'].map(i=>$(i).value).filter(n=>SPOT[n]).map(n=>({n,p:SPOT[n],s:STATE[n]})),evs:later||evs,tag:keep||opts[chosen]?.tags[0]||'',mine:MINE,at:readAt}))}catch{}};
// The roads from the route service too, with everything we measured. Otherwise the plan could come back with other stops, and only after half a minute, or not at all without a signal
const TRIPROADS='plan-b-roads';
// did: the settings that these roads were fully looked at for. Going back to one of them, with Undo for example, needs no new questions
const setDid=(key,sig,part)=>cache[key]?.forEach(R=>{if(R.g)(R.g.did??={})[sig]=!!part}),did=(key,sig)=>{const l=cache[key];return l?.length&&l.every(R=>R.g?.did&&sig in R.g.did)?{part:l[0].g.did[sig]}:null};
const poly=L=>{let o='',a=0,b=0;const put=v=>{v=v<0?~(v<<1):v<<1;while(v>=32){o+=String.fromCharCode((32|v&31)+63);v>>=5}o+=String.fromCharCode(v+63)};for(const p of L){const x=Math.round(p[0]*1e5),y=Math.round(p[1]*1e5);put(x-a);put(y-b);a=x;b=y}return o};
const keepRoads=(key,sig,part)=>{if(!noKeep)try{const l=(cache[key]||[]).filter(R=>R.g);sessionStorage.setItem(TRIPROADS,JSON.stringify({key,wide:WIDE.has(key),off:!!WIDE.off?.has(key),open:isOpen(key),cross:CROSS.has(key),tried:cache[key]?.tried,l:l.map(({g})=>({s:poly(g.L),km:g.km,t:g.steps,h:g.h,k:g.known,m:g.m,keep:g.keep,out:g.out,b:g.F?.known,did:{[sig]:!!part}}))}))}catch{try{sessionStorage.removeItem(TRIPROADS)}catch{}}};
const keptRoads=()=>{try{const d=JSON.parse(sessionStorage.getItem(TRIPROADS));if(!d?.key)return;const [a,b]=d.key.split('>'),two=[d.key,b+'>'+a];for(const k of two){if(d.off)(WIDE.off??=new Set()).add(k);if(d.open)OPEN.add(k+downs());if(d.wide)WIDE.add(k);if(d.cross)CROSS.add(k)}
 if(!d.l.length)return;const gs=d.l.map(r=>{const L=line(r.s),g={L,km:r.km,at:walk(L,r.km),steps:r.t,h:r.h,known:r.k||{},m:r.m,keep:r.keep,out:r.out,did:r.did};g.F=flipped(g);Object.assign(g.F.known,r.b);return g});
 cache[two[0]]=Object.assign(gs.map(g=>shape(g,a,b,g.known)),{tried:d.tried});cache[two[1]]=gs.map(g=>shape(g.F,b,a,g.F.known))}catch{}};
const keptTrip=()=>{try{const d=JSON.parse(sessionStorage.getItem(TRIP));if(!d?.v||Date.now()-d.t>DAY)return;d.spots.forEach(addSpot);for(const id in d.mine)if(Date.now()-d.mine[id][6]<DAY)MINE[id]=d.mine[id];keep=d.tag||'';land=readAt=d.at||'';keptRoads();return d}catch{}};
document.addEventListener('visibilitychange',()=>{if(document.hidden)keepTrip()});
