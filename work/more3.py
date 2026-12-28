# Numbers 11 to 15 and 21 of the list: a car that isn't listed, breaks and meals, nights, "I'm low", petrol savings, light and dark. build.py runs this after more2.py
opt=lambda l,on:''.join(f'<option value="{v}"{" selected" if v==on else ""}>{t}</option>' for v,t in l)
hr=lambda h:f'{h%12 or 12} {"am" if h<12 else "pm"}'
num_=lambda i,label,unit,more='':f'<label>{label}<span><input id="{i}" type="number" inputmode="decimal" step="any" {more}><b>{unit}</b></span></label>'
# ---------- the page ----------
rep('<a class="demo" href="map.html">Charger map</a></div>','<a class="demo" href="map.html">Charger map</a><button type="button" id="low" aria-expanded="false" aria-controls="lowP">I\'m low, find a charger</button></div>')
rep('</header>\n<section id="trip">','</header>\n<section id="lowP" hidden><div class="w"><h2>Find a charger near you</h2><div class="nums">'+num_('lowSoc','My battery is at','%','min="1" max="100" value="15"')+'<button type="button" id="lowGo">Use my location</button></div><div id="lowR" hidden><p id="lowT" role="status"></p><ol id="lowL"></ol></div></div></section>\n<section id="trip">')
rep('<p id="spec" aria-live="polite"></p>','<div id="own" hidden><div class="nums">'+num_('ownKm','Highway range, from full','km')+num_('ownKwh','Battery size','kWh')+num_('ownMin','Fast charge, 10 to 80%','min')+'''</div><p id="ownE" role="alert"></p><p>Not sure of the range? Take 65% of what the maker claims. The car needs a CCS2 socket for fast charging. The MG Comet, for example, doesn't have one.</p></div>
<p id="spec" aria-live="polite"></p>''')
rep('<div class="cos" role="group"','<label class="q">Breaks and meals<select id="brk">'+opt([(0,"Don't count them"),(1,'Short breaks'),(2,'Breaks, lunch, dinner')],0)+'</select></label>\n<label class="q">Stop for the night<select id="ngt">'+opt([(0,'No, drive on')]+[(h,'By '+hr(h)) for h in (19,20,21,22,23)],0)+'</select></label>\n<label class="q" id="morL" hidden>Drive on at<select id="mor">'+opt([(h,hr(h)) for h in (5,6,7,8,9,10)],7)+'</select></label>\n<label class="q" id="bedL" hidden>Charge overnight<select id="bed">'+opt([(0,'No'),(1,'Yes, to 100%')],0)+'</select></label>\n<div class="cos" role="group"')
rep('<div id="sum"></div>','<div id="sum"></div>\n<div id="tired" hidden></div>\n<p id="saved2"></p>')
rep('<p id="costNote"></p>\n</details>','<p id="costNote"></p>\n<h3>Against a petrol car</h3><p id="petN"></p><div class="nums">'+num_('pet','Petrol','₹ a litre')+num_('kml','Petrol car','km a litre')+num_('home','Electricity at home','₹ a unit')+'</div>\n</details>')
LOOKS='<p class="look"><b>Colours</b> <button type="button" data-look="">Like my phone</button><button type="button" data-look="light">Light</button><button type="button" data-look="dark">Dark</button></p>'
rep('<p><a href="about.html">About Plan B: sources, method and privacy</a></p>','<p><a href="about.html">About Plan B: sources, method and privacy</a></p>\n'+LOOKS)
# The driver's own choice of colours, before anything is drawn
EARLY="<script>try{const t=localStorage.getItem('plan-b-look');if(t)document.documentElement.dataset.theme=t}catch{}</script>\n"
rep('<link rel="stylesheet" href="https://fonts.googleapis.com',EARLY+'<link rel="stylesheet" href="https://fonts.googleapis.com')
rep("</style>\n<main class=\"w\">",part('more3.css')+"</style>\n<main class=\"w\">")
LOOKJS="""const looks=()=>{const v=document.documentElement.dataset.theme||'';for(const b of document.querySelectorAll('[data-look]'))b.setAttribute('aria-pressed',b.dataset.look===v)};
document.addEventListener('click',e=>{const b=e.target.closest('[data-look]');if(!b)return;const v=b.dataset.look;if(v)document.documentElement.dataset.theme=v;else delete document.documentElement.dataset.theme;try{v?localStorage.setItem('plan-b-look',v):localStorage.removeItem('plan-b-look')}catch{}looks()});looks();
"""
# ---------- the form ----------
rep("...MIDS.flatMap(i=>[i,i+'A',i+'S',i+'C'])];","...MIDS.flatMap(i=>[i,i+'A',i+'S',i+'C']),'brk','ngt','mor','bed','ownKm','ownKwh','ownMin'];\n"+part('own.js').strip())
rep("$('car').innerHTML='<option value=\"\">Choose your car</option>'+","$('car').innerHTML=`<option value=\"\">Choose your car</option><option value=\"${OWN_CAR}\">${OWN_CAR}</option>`+")
rep("'No match. We cover 20 popular EVs, so try another name.'","'We don\\'t have that one. Pick \"My car isn\\'t listed\" and tell us its range.'")
rep("let guess=0;const show=(t,again)=>{const w=t.trim();guess=0;hits=find(w?[...items,...extra]:items,t);","let guess=0;const show=(t,again)=>{const w=t.trim();guess=0;hits=find(w?[...items,...extra]:items,t);if(!web&&!hits.length)hits=items.slice(-1);")
rep("const sp=$('car').value&&ready('ver')&&ready('age')?","const ownOk=ownCar(),sp=$('car').value&&ready('ver')&&ready('age')&&ownOk?")
rep("${sp.tested?'From a road test':'An estimate'}.","${$('car').value===OWN_CAR?'From what you typed':sp.tested?'From a road test':'An estimate'}.")
rep("to:'where you\\'re going'};","to:'where you\\'re going',own:'your car\\'s range, battery size and charging time'};")
rep("const miss=Object.keys(NEED).filter(i=>blank(i)&&","const miss=Object.keys(NEED).filter(i=>i==='own'?!ownOk:blank(i)&&")
rep("$('f').addEventListener('input',e=>{","$('f').addEventListener('change',e=>{if(/^own/.test(e.target.id)){done={};evs=[];later=cut=null;hello='';chosen=0;go()}});\n$('f').addEventListener('input',e=>{if(/^own/.test(e.target.id))return;")
rep("dep:'07:00',ppl:4,bag:30,soc:90,end:20};","dep:'07:00',ppl:4,bag:30,soc:90,end:20,brk:0,ngt:0};")
rep("$('spec').hidden=!sp;","$('spec').hidden=!sp;$('morL').hidden=$('bedL').hidden=!o.ngt;")
rep("${CO?' '+coSay()+'.':''}`};sumUp();","${o.brk?o.brk>1?' With breaks and meals.':' With short breaks.':''}${o.ngt?` No driving after ${o.ngt-12} pm.`:''}${CO?' '+coSay()+'.':''}`};sumUp();")
rep("...o.mid.map(m=>m.min+'/'+m.to)]);","...o.mid.map(m=>m.min+'/'+m.to),o.brk,o.ngt,o.mor,o.bed,$('car').value===OWN_CAR?[o.ownKm,o.ownKwh,o.ownMin].join():'']);")
# ---------- the results ----------
rep("function go(){\n keepTrip();",part('breaks.js')+part('low.js')+part('petrol.js')+"function go(){\n keepTrip();")
j=s.index("[hm(r.t),still?`total, with");k=s.index("'total']",j)+8;s=s[:j]+"[hm(r.t),haltText(r)]"+s[k:]
rep("{const still=r.stays.reduce((a,x)=>a+x.min,0),next=","{const next=")
rep("  const stayAt=x=>`<li","  const stayAt=x=>x.k?restAt(x):`<li")
rep("...r.stays.filter(x=>x.d>(le?.d||0)).map(x=>({d:x.d,s:x.n}))]","...r.stays.filter(x=>x.n&&x.d>(le?.d||0)).map(x=>({d:x.d,s:x.n}))]")
rep("${c.guess?'about ':''}₹${Math.round(i.rs)}</p>\n","${c.guess?'about ':''}₹${Math.round(i.rs)}</p>\n  ${i.eat?`<p><b>${i.eat==='lunch'?'Lunch':'Dinner'} here</b>${i.hold?`, so stay until ${clock(i.at+10+i.min+i.hold)}`:' while you charge'}</p>`:''}")
rep("i.bat?0:i.down?5:10+i.min]","i.bat?0:i.down?5:10+i.min+(i.hold||0)]")
rep("  draw();checks();showKeep();","  tired(r);petrol();draw();checks();showKeep();")
rep("wordGet().then(x=>{if(x)wordShow()});","wordGet().then(x=>{if(x&&Object.keys(WORD).length)wordShow()});")
# ---------- share, save, report ----------
rep("for(const i of ['age','soc','end','ppl','bag'])q.set(i,$(i).value);","for(const i of ['age','soc','end','ppl','bag'])q.set(i,$(i).value);if(o.brk)q.set('brk',o.brk);if(o.ngt)for(const i of ['ngt','mor','bed'])q.set(i,o[i]);if(c===OWN_CAR)q.set('own',[o.ownKm,o.ownKwh,o.ownMin].join('*'));")
rep("for(const i of ['age','soc','end','ppl','bag','dep','lim','bud']){","Object.assign(v,{brk:'0',ngt:'0',mor:'7',bed:'0'});(q.get('own')||'').split('*').forEach((x,i)=>{if(+x>0&&i<3)v[['ownKm','ownKwh','ownMin'][i]]=String(+x)});for(const i of ['age','soc','end','ppl','bag','dep','lim','bud','brk','ngt','mor','bed']){")
rep("t:`Stop in ${short(s.n)}: arrive ${clock(s.at)}${s.min?', leave '+clock(s.at+s.min):''}`","t:s.k?`${REST[s.k]}${placeAt(s.d)?' near '+placeAt(s.d):''}: ${clock(s.at)}${s.k==='night'?', leave '+clock(s.at+s.min):`, ${s.min} min`}`:`Stop in ${short(s.n)}: arrive ${clock(s.at)}${s.min?', leave '+clock(s.at+s.min):''}`")
rep("`${tripName()} in a ${$('car').value}: ${tripSum()}.`","`${tripName()} in ${$('car').value===OWN_CAR?'':'a '}${carName()}: ${tripSum()}.`")
rep("`${$('car').value}, ${tripSum()}`","`${carName()}, ${tripSum()}`")
rep("return [c&&`Car: ${c}${v?' '+v[0]:''},","return [c&&`Car: ${carName()}${v?' '+v[0]:''},")
rep("const ro=new ResizeObserver(draw);",LOOKJS+"const ro=new ResizeObserver(draw);")
# the map page and the about page follow the same choice; build.py puts these in
LOOKCSS=':root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}'
