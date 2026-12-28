# Numbers 5 to 8 of the list: drivers' reports, share and save, stops on the way, the way back. build.py runs this last, on the finished page
MIDS=['m1','m2','m3']
stay=[(0,'Just drive through'),(15,'15 minutes'),(30,'30 minutes'),(60,'1 hour'),(120,'2 hours'),(180,'3 hours'),(240,'4 hours'),(360,'6 hours'),(480,'8 hours'),(600,'A night (10 h)'),(1440,'1 day'),(2880,'2 days')]
box=lambda i,label:f'''<div class="cb"><label for="{i}Q">{label}</label>
<input id="{i}Q" type="text" role="combobox" aria-expanded="false" aria-controls="{i}L" aria-autocomplete="list" autocomplete="off" autocorrect="off" spellcheck="false" enterkeyhint="done" placeholder="Address, area or town">
<ul id="{i}L" role="listbox" aria-label="{label}" hidden></ul><p id="{i}N" class="sr" role="status"></p><select id="{i}" hidden></select></div>'''
mids=''.join(f'''<div class="mid" id="{i}B" hidden>{box(i,'Stop on the way')}
<label id="{i}AL" hidden><span></span><select id="{i}A"></select></label>
<label>Stay for<select id="{i}S">{''.join(f'<option value="{v}"{" selected" if v==60 else ""}>{t}</option>' for v,t in stay)}</select></label>
<label>Charge there<select id="{i}C"><option value="0">No</option><option value="80">Yes, to 80%</option><option value="100">Yes, to 100%</option></select></label>
<button type="button" class="x" data-mid="{i}">Remove</button></div>
''' for i in MIDS)
rep('<div class="car">\n','<details id="saved" hidden><summary><span id="savedN"></span><i><span class="o">Show</span><span class="c">Close</span></i></summary><ul id="savedL"></ul></details>\n<div class="car">\n')
rep('<details id="rest">','<div id="mids">'+mids+'<div class="acts"><button type="button" id="addMid">+ Add a stop on the way</button><button type="button" id="swap">Swap start and end</button></div></div>\n<details id="rest">')
rep('<p id="spotNote"></p>\n','''<p id="spotNote"></p>
<div id="keepIt"><button type="button" id="share">Share this trip</button><button type="button" id="save">Save this trip</button><button type="button" id="wayBack">Plan the way back</button><p id="linkNote"></p><p id="keepNote" role="status"></p></div>
''')
i=s.rindex('</style>');s=s[:i]+part('more.css')+s[i:]
# ---------- the engine: a trip through other places ----------
rep("function roadsOf(a,b){const key=","function roadsOf(a,b){const l=midOf(a,b);return l?joined(a,b,l):legRoads(a,b)}\nfunction legRoads(a,b){const key=")
rep("const cache={},OWN={},WIDE=new Set();",part('stops.js')+"const cache={},OWN={},WIDE=new Set();")
rep("function plan(cur,chargers,D,end,c,use,mode,g){\n const N=[cur,...chargers.filter(x=>x.d>cur.d&&x.d<D),{d:D,dest:1}]","function plan(cur,chargers,D,end,c,use,mode,g,to){\n const N=[cur,...chargers.filter(x=>x.d>cur.d&&x.d<D),{d:D,dest:1,n:to}]")
rep(" let cur={d:0,soc:o.soc,t:0},items=[],paid=0,drive=0;const start=o.start??420;\n",""" let cur={d:0,soc:o.soc,t:0},items=[],paid=0,drive=0;const start=o.start??420,stays=[],rest=R.rest||[];
 // On to km "to", with the places on the way where you stay a while: [minutes at the wheel, minutes in all]
 const ride=to=>{let a=cur.d,t=cur.t,w=0;for(const r of rest)if(r.d>cur.d&&r.d<=to){const m=driveMin(R,a,r.d,start+t),arr=Math.max(0,Math.round(cur.soc-(use(r.d)-use(cur.d))-(cur.x||0)/2*use.km));w+=m;t+=m;stays.push({...r,at:t+off(cur),arr,dep:arr});t+=r.min;a=r.d}const m=driveMin(R,a,to,start+t);return [w+m,t+m-cur.t]};
""")
rep(""" for(let n=0;n<=evs.length;n++){
  // Prefer safe plans.""",""" for(let n=0;n<=evs.length;n++)for(;;){
  // If you charge at a place where you stay, the plan goes that far, and then on from there with a fresh battery
  const hub=rest.find(r=>r.to&&r.d>cur.d),Z=hub?hub.d:D,least=hub?15:o.end;
  // Prefer safe plans.""")
rep("for(const end of n?[o.end,5,3]:[o.end])for(const mode of [0,1,2,3,4])if(!p){\n   p=plan(cur,mode===4?wide:near,D,end,c,use,mode,g);","for(const end of n?[least,5,3]:[least])for(const mode of [0,1,2,3,4])if(!p){\n   p=plan(cur,mode===4?wide:near,Z,end,c,use,mode,g,hub?.n);")
rep("p=plan(cur,wide,D,end,c,use,4,g)||p}}","p=plan(cur,wide,Z,end,c,use,4,g,hub?.n)||p}}")
rep("const Q=!near&&n&&roadsOf(o.to,o.from).find(","const Q=!near&&n&&backRoads(o).find(")
rep("return {D,any:R.any,via:R.via,by:R.by,items,fail:cur,near,back,f}}","return {D,any:R.any,via:R.via,by:R.by,items,stays,fail:cur,near,back,f}}")
rep("const onRoad=()=>{const dm=driveMin(R,cur.d,ev.d,start+cur.t)+off(cur);drive+=dm;hit=true;\n   reading(ev,n,ev.d,cur.t+dm,","const onRoad=()=>{const [w,z]=ride(ev.d);drive+=w+off(cur);hit=true;\n   reading(ev,n,ev.d,cur.t+z+off(cur),")
rep("const dm=s.here?0:driveMin(R,cur.d,s.c.d,start+cur.t)+off(cur)+off(s.c),at=cur.t+dm;drive+=dm;","const [w,z]=s.here?[0,0]:ride(s.c.d),x=s.here?0:off(cur)+off(s.c),at=cur.t+z+x;drive+=w+x;")
rep("""  if(road(D))onRoad();
  if(!hit){const dm=driveMin(R,cur.d,D,start+cur.t)+off(cur);drive+=dm;return {D,any:R.any,via:R.via,by:R.by,items,arr:p.arr,drive,t:cur.t+dm,charge:paid,toll:R.toll,cost:paid+R.toll,f}}
 }""","""  if(!hit&&road(Z))onRoad();
  if(hit)break;
  const [w,z]=ride(Z),x=off(cur);drive+=w+x;
  if(!hub)return {D,any:R.any,via:R.via,by:R.by,items,stays,arr:p.arr,drive,t:cur.t+z+x,charge:paid,toll:R.toll,cost:paid+R.toll,f};
  const soc=Math.max(p.arr,hub.to);Object.assign(stays.at(-1),{arr:p.arr,dep:soc});cur={d:Z,soc,t:cur.t+z+x};
 }""")
rep("async function settle(o){",part('stops2.js')+"async function settle(o){")
rep("globalThis.planB={","globalThis.planB={legsOf,settleAll,setMid:m=>{MID=m},joinRoads,")
rep("t:`You'd arrive with about ${r.arr}%.`};","t:`You'd arrive with about ${r.arr}%.`,...(r.stays.some(x=>x.dep>x.arr)?{h:`Yes, it's possible if you charge where you stop`}:{})};")
rep("k=Math.round((i.back.dest?R.D:i.back.d)-i.d);","k=Math.round(i.back.d-i.d);")
rep("there's no charger we know of in the last ${k} km`","there's no charger we know of in the last ${k} km${i.back.n?' before '+short(i.back.n):''}`")
# ---------- the form ----------
rep("ids=['car','ver','age','from','fromA','to','toA','dep','soc','end','ppl','bag','lim','bud'];","MIDS=['m1','m2','m3'],ENDS=['from','to',...MIDS],ids=['car','ver','age','from','fromA','to','toA','dep','soc','end','ppl','bag','lim','bud',...MIDS.flatMap(i=>[i,i+'A',i+'S',i+'C'])];")
rep("$('from').innerHTML=$('to').innerHTML='<option value=\"\">Choose</option>'","for(const i of ENDS)$(i).innerHTML='<option value=\"\">Choose</option>'")
rep("for(const i of ['from','to'])if(![...$(i).options].some(o=>o.value===n))$(i).add(new Option(n,n));return n};","for(const i of ENDS)if(![...$(i).options].some(o=>o.value===n))$(i).add(new Option(n,n));return n};")
rep("search('to',PL,'Nothing found. Check the spelling, or try the area, a landmark or the nearest town.',PARTS);","for(const i of ['to',...MIDS])search(i,PL,'Nothing found. Check the spelling, or try the area, a landmark or the nearest town.',PARTS);")
rep("spots:['from','to'].map(i=>$(i).value)","spots:ENDS.map(i=>$(i).value)")
rep("if(i==='from'||i==='to')setPart(i)});for(const i of ['car','from','to'])$(i+'Q').value=$(i).value;","if(ENDS.includes(i))setPart(i)});for(const i of ['car',...ENDS])$(i+'Q').value=$(i).value;for(const i of MIDS)$(i+'B').hidden=!$(i).value;showMids();")
rep("if(e.target.id==='from'||e.target.id==='to')setPart(e.target.id);evs=[];","if(ENDS.includes(e.target.id))setPart(e.target.id);hello='';evs=[];")
rep("setPart('from','');setPart('to','');evs=[];","setPart('from','');setPart('to','');for(const i of MIDS){$(i).value=$(i+'Q').value='';setPart(i,'');$(i+'B').hidden=true}showMids();hello='';evs=[];")
rep("o=Object.fromEntries(ids.map(i=>[i,i==='from'||i==='to'?place(i):+$(i).value]));","o=Object.fromEntries(ids.map(i=>[i,i==='from'||i==='to'?place(i):+$(i).value]));o.mid=MIDS.map(i=>({n:place(i),min:+$(i+'S').value,to:+$(i+'C').value})).filter(m=>m.n);")
# ---------- planning ----------
rep("key=o.from+'>'+o.to,any=both&&cityOf(o.from)!==cityOf(o.to)&&looked(o.from,o.to),wait=any&&!cache[key]?.length;\n const one=cityOf(o.from)===cityOf(o.to),far=","legs=(MID=both&&o.mid.length?{a:o.from,b:o.to,l:o.mid}:null,legsOf(o.from,o.to)),key=keyOf(o.from,o.to),one=legs.some(([x,y])=>cityOf(x)===cityOf(y)),any=both&&!one&&legs.some(([x,y])=>looked(x,y)),wait=any&&legs.some(([x,y])=>looked(x,y)&&!cache[x+'>'+y]?.length);\n const keyNow=()=>{const m=MIDS.map(place).filter(Boolean);return [place('from'),...m,place('to')].join('>')},cross=both&&any&&crosses(o.from,o.to),far=")
rep("findRoads(o.from,o.to).then(()=>{if(place('from')+'>'+place('to')===key)go()},()=>{if(place('from')+'>'+place('to')===key){if(back(o.from,o.to)){leftOpen(key,!NOWAY[key]);go()}","findAll(o.from,o.to).then(()=>{if(keyNow()===key)go()},()=>{if(keyNow()===key){if(narrow(o.from,o.to)){leftOpen(key,!noWay(o.from,o.to));go()}")
rep("msg.innerHTML=`<p>${o.from===o.to?","msg.innerHTML=`<p>${o.mid.length?'A stop on the way has to be in another town than the places before and after it. Pick another one, or remove it.':o.from===o.to?")
rep("if(bad===key&&NOWAY[key]){msg.className='no';msg.innerHTML=`<p><b class=\"big\">✕ Not possible by road</b>${NOWAY[key]}</p>`}","if(bad===key&&noWay(o.from,o.to)){msg.className='no';msg.innerHTML=`<p><b class=\"big\">✕ Not possible by road</b>${noWay(o.from,o.to)}</p>`}")
rep("o.ppl,o.bag,o.start,downs()]);","o.ppl,o.bag,o.start,downs(),...o.mid.map(m=>m.min+'/'+m.to)]);")
rep("settle(q).catch(","settleAll(q).catch(")
rep("if(n&&riskOf(r.all)>=n&&back(o.from,o.to))leftOpen(key,r.part||r.failed);if(!r.failed){setDid(key,sig,r.part);keepRoads(key,sig,r.part)}go()","if(n&&riskOf(r.all)>=n&&narrow(o.from,o.to))leftOpen(key,r.part||r.failed);if(!r.failed){for(const [x,y] of legsOf(o.from,o.to))setDid(x+'>'+y,sig,r.part);keepRoads(sig,r.part)}go()")
rep("&&did(key,sig);if(d)","&&didAll(sig);if(d)")
rep("if(!any&&!one&&!all.length&&wider(o.from,o.to))return go();","if(!any&&!one&&!all.length&&widen(o.from,o.to))return go();")
rep("if(n&&wider(o.from,o.to)){LOOK[key]=n;return go()}","if(n&&widen(o.from,o.to)){LOOK[key]=n;return go()}")
rep("any&&CROSS.has(key)","cross",2)
rep("reach(cityOf(o.from),cityOf(o.to))===1","legs.some(([x,y])=>reach(cityOf(x),cityOf(y))===1)")
rep("const k=o.from+'>'+o.to;for(const R of cache[k]||[])if(R.g)R.g.did={};if(own){leftOpen(k,0);for(const x of [k,o.to+'>'+o.from])WIDE.off?.delete(x)}go()","for(const [x,y] of legsOf(o.from,o.to)){for(const R of cache[x+'>'+y]||[])if(R.g)R.g.did={};if(own)for(const k of [x+'>'+y,y+'>'+x])WIDE.off?.delete(k)}if(own)leftOpen(keyOf(o.from,o.to),0);go()")
rep("name,key,WIDE.has(key)?1:0,Date.now(),keep);","name,key,legsOf(o.from,o.to).some(([x,y])=>WIDE.has(x+'>'+y))?1:0,Date.now(),keep);")
rep("if(!v&&!m[5])for(const k of [key,o.to+'>'+o.from])if(WIDE.has(k))","if(!v&&!m[5])for(const k of legsOf(o.from,o.to).flatMap(([x,y])=>[x+'>'+y,y+'>'+x]))if(WIDE.has(k))")
# The roads of each part are kept with the trip
rep("const keepRoads=(key,sig,part)=>{if(!noKeep)try{const l=(cache[key]||[]).filter(R=>R.g);sessionStorage.setItem(TRIPROADS,JSON.stringify({key,","const didAll=sig=>{const l=legsOf(o.from,o.to).filter(([x,y])=>looked(x,y)).map(([x,y])=>did(x+'>'+y,sig));return l.length&&l.every(Boolean)?{part:l.some(x=>x.part)}:null};\nconst keepRoads=(sig,part)=>{if(!noKeep)try{const full=keyOf(o.from,o.to);sessionStorage.setItem(TRIPROADS,JSON.stringify(legsOf(o.from,o.to).map(([a,b])=>{const key=a+'>'+b,l=(cache[key]||[]).filter(R=>R.g);return {full,key,")
rep("open:isOpen(key),cross:CROSS.has(key),tried:cache[key]?.tried,l:l.map(","open:isOpen(full),cross:CROSS.has(key),tried:cache[key]?.tried,l:l.map(")
rep("b:g.F?.known,did:{[sig]:!!part}}))}))}catch{try{sessionStorage.removeItem(TRIPROADS)}catch{}}};","b:g.F?.known,did:{[sig]:!!part}}))}})))}catch{try{sessionStorage.removeItem(TRIPROADS)}catch{}}};")
rep("const keptRoads=()=>{try{const d=JSON.parse(sessionStorage.getItem(TRIPROADS));if(!d?.key)return;const [a,b]=","const keptRoads=()=>{try{for(const d of [].concat(JSON.parse(sessionStorage.getItem(TRIPROADS))||[]))keptRoad(d)}catch{}};\nconst keptRoad=d=>{try{if(!d?.key)return;const [a,b]=")
rep("for(const k of two){if(d.off)(WIDE.off??=new Set()).add(k);if(d.open)OPEN.add(k+downs());","if(d.open)leftOpen(d.full||d.key,1);for(const k of two){if(d.off)(WIDE.off??=new Set()).add(k);")
# ---------- the results ----------
rep("${r.D.toLocaleString('en-IN')} km from ${o.from} to ${o.to}${r.by.length?","${r.D.toLocaleString('en-IN')} km from ${o.from} to ${o.to}${o.mid.length?`, with ${o.mid.length>1?'stops':'a stop'} in ${andList(o.mid.map(m=>short(m.n)))}`:''}${r.by.length?")
rep("[hm(r.t),r.t>600?'total, without rest breaks':'total']","[hm(r.t),still?`total, with ${still<60?still+' min':hm(still)} where you stop`:r.t>600?'total, without rest breaks':'total']")
rep("  {const next=clock(r.t).match(","  {const still=r.stays.reduce((a,x)=>a+x.min,0),next=clock(r.t).match(")
rep("<a href=\"https://www.google.com/maps/dir/${encodeURIComponent(addr(o.from))}/${encodeURIComponent(addr(o.to))}/data=!4m6!4m5!2m3!6e0!7e2!8j${sec}!3e0\"","<a href=\"https://www.google.com/maps/dir/${[o.from,...o.mid.map(m=>m.n),o.to].map(n=>encodeURIComponent(addr(n))).join('/')}/${o.mid.length?'':`data=!4m6!4m5!2m3!6e0!7e2!8j${sec}!3e0`}\"")
rep("  const ahead=r.items.slice(lk+1).filter(i=>!i.here).map(i=>spot(i.c));\n","  const go2=[...r.items.slice(lk+1).filter(i=>!i.here).map(i=>({d:i.d,s:spot(i.c)})),...r.stays.filter(x=>x.d>(le?.d||0)).map(x=>({d:x.d,s:x.n}))].sort((a,b)=>a.d-b.d),ahead=go2.map(x=>x.s);\n")
rep("ahead.splice(r.items.slice(lk+1).filter(i=>!i.here&&i.d<gud).length,0,","ahead.splice(go2.filter(x=>x.d<gud).length,0,")
rep("to=i.back.dest?`carry on to ${short(o.to)}`","to=i.back.dest?`carry on to ${short(i.back.n||o.to)}`")
rep("(r.items.map(row).join('')||'<li><i>✓</i><div><h3>No charging needed</h3><p>Your battery covers the whole trip.</p></div></li>')","(rows()||'<li><i>✓</i><div><h3>No charging needed</h3><p>Your battery covers the whole trip.</p></div></li>')")
rep("  $('list').innerHTML=cap(short(o.from),","""  // A place where you stop on the way, between the chargers
  const need=x=>x.min?(x.dep-x.arr)/100*o.spec.kwh/x.min*60:1e3,speed=x=>{const k=need(x);return k>o.spec.kw?"Your stop is too short for that, as this car can't charge that fast.":k<=3?'A 15 amp socket is fast enough for that.':k<=7?'For that you need a home charger of about 7 kW.':`For that you need a charger of at least ${Math.ceil(k)} kW.`};
  const stayAt=x=>`<li class="mid"><i>•</i><div><h3>${short(x.n)}</h3><p>${x.min?`Your stop. Arrive ${clock(x.at)} with ${x.arr}%, leave ${clock(x.at+x.min)}`:`On your way, ${clock(x.at)}, with ${x.arr}%`}</p>${x.dep>x.arr?`<p${need(x)>o.spec.kw?' class="low"':''}>Charge there from ${x.arr}% to <b>${x.dep}%</b>. ${speed(x)} We don't count its cost.</p>`:x.to?'<p>You arrive with enough, so you don\\'t have to charge there.</p>':''}</div></li>`;
  const rows=()=>{const z=[...r.stays],l=[];r.items.forEach((i,k)=>{while(z.length&&z[0].d<=i.d)l.push(stayAt(z.shift()));l.push(row(i,k))});return [...l,...z.map(stayAt)].join('')};
  $('list').innerHTML=cap(short(o.from),""")
rep("  draw();checks();\n }\n}\n","  draw();checks();showKeep();keepSay('');wordGet().then(x=>{if(x)wordShow()});\n }\n greet();\n}\n")
rep(" pts.push([last.D,last.arr]);\n"," for(const x of last.stays)if(x.dep>x.arr)pts.push([x.d,x.arr],[x.d,x.dep]);\n pts.push([last.D,last.arr]);pts.sort((a,b)=>a[0]-b[0]);\n")
rep(" for(const d of R.forest){let t=0,at=0;for(const i of p.items)if(i.d<d){t+=driveMin(R,at,i.d,o.start+t)+(i.bat?0:i.down?5:10+i.min);at=i.d}"," const halts=[...p.items.map(i=>[i.d,i.bat?0:i.down?5:10+i.min]),...(p.stays||[]).map(x=>[x.d,x.min])].sort((a,b)=>a[0]-b[0]);\n for(const d of R.forest){let t=0,at=0;for(const [k,m] of halts)if(k<d){t+=driveMin(R,at,k,o.start+t)+m;at=k}")
rep("o.from&&o.to&&`Trip: ${where(o.from)} to ${where(o.to)}`","o.from&&o.to&&`Trip: ${where(o.from)} to ${where(o.to)}${o.mid.length?', through '+o.mid.map(m=>where(m.n)).join(', '):''}`")
# ---------- share, save and the way back ----------
rep("function go(){\n keepTrip();",part('share.js')+"function go(){\n keepTrip();")
rep("const begin=()=>{const d=keptTrip();","const begin=()=>{showSaved();if(location.hash.includes('from=')){const h=location.hash;history.replaceState(null,'',location.pathname+location.search);if(openTrip(h,'Someone shared this trip with you. Change anything you like above.'))return}const d=keptTrip();")
# ---------- drivers' reports ----------
DRV=open(KIT+'/drivers.js',encoding='utf8').read().strip().replace('@DB@',DB)
rep("// ---------- Check before you leave ----------\n// keep: the kind of plan",DRV+"\n// ---------- Check before you leave ----------\n// keep: the kind of plan")
rep(" return `<div class=\"ckb\" role=\"group\" aria-label=\"Stop ${n}, ${c.name}\">"," return `${wordLine(id)}<div class=\"ckb${DB?' four':''}\" role=\"group\" aria-label=\"Stop ${n}, ${c.name}\">")
rep("<button type=\"button\" data-ask=\"${id}\" aria-expanded=\"${ask}\">It's down</button>","${worked(id)}<button type=\"button\" data-ask=\"${id}\" aria-expanded=\"${ask}\">It's down</button>")
rep("let asks='';\nconst tools=","""let asks='';
// "It worked" is for a driver who charged there. "Looks fine" only means that the reviews look good
const worked=id=>DB?`<button type="button" data-word="${id}" aria-pressed="${MYWORD[id]?.[1]==='ok'}">${MYWORD[id]?.[1]==='ok'?'✓ It worked':'It worked'}</button>`:'';
const onWay=c=>{const id=idOf(c);return `${wordLine(id)}<div class="ckb${DB?'':' two'}"><a href="${seeUrl(c)}" target="_blank" rel="noopener" aria-label="See reviews of ${c.name} on Google Maps">Reviews</a>${worked(id)}<button type="button" data-id="${c.id}" aria-label="${c.name}: I'm here, it's down">I'm here, it's down</button></div>`};
const wordShow=id=>{if(!last||last.fail)return;last.items.filter(i=>!i.down&&!i.bat).forEach((i,k)=>{const b=idOf(i.c),e=$('ck-'+b)?.querySelector('.ckw');if(e&&(!id||id===b))e.innerHTML=evs.length?onWay(i.c):tools(i,k+1)})};
const tools=""")
j=s.index('<div class="ckw">${evs.length?`<div class="ckb two">');k=s.index("`:tools(i,n)}</div>",j);s=s[:j]+'<div class="ckw">${evs.length?onWay(c)'+s[k+1:]
rep(" else if(b?.dataset.ck)tell(b.dataset.ck,b.dataset.v);"," else if(b?.dataset.word){const id=b.dataset.word,on=MYWORD[id]?.[1]==='ok';wordSay(id,on?'':'ok').then(()=>wordShow(id));if(!on&&!evs.length&&MINE[id]?.[0]!=='ok')tell(id,'ok');wordShow(id);$('list').querySelector(`[data-word=\"${id}\"]`)?.focus({preventScroll:true})}\n else if(b?.dataset.ck)tell(b.dataset.ck,b.dataset.v);")
rep("const id=evs[0].id.split('-')[0];evs=[];last=trip(o,[]);tell(id,'down')","const id=evs[0].id.split('-')[0];if(DB&&MYWORD[id]?.[1]==='down')wordSay(id,'');evs=[];last=trip(o,[]);tell(id,'down')")
rep(" if(b.id==='undo')evs.pop();"," if(b.id==='undo'){const e=evs.pop(),id=e?.id&&e.bat==null&&e.id.split('-')[0];if(DB&&id&&MYWORD[id]?.[1]==='down')wordSay(id,'')}")
rep("evs=[...told(x=>x.d<=i.d),{id}]}","evs=[...told(x=>x.d<=i.d),{id}];if(DB)wordSay(idOf(i.c),'down')}")
rep("is down. You're rerouted.</b> ","is down. You're rerouted.</b> ${DB?'We\\'ve told other drivers too. ':''}")
