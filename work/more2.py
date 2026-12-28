# Numbers 9 and 10 of the list: pick your charging companies, and the app for each stop. build.py runs this after more.py
APPS=json.load(open(KIT+'/data/apps.json',encoding='utf8'));APPS.pop('note')
# ---------- 9. only the companies that the driver wants ----------
rep("const NEARBY=5,FAR=12;",part('companies.js')+"const NEARBY=5,FAR=12;")
rep("const downs=()=>Object.keys(MINE).filter(id=>MINE[id][0]==='down').sort().join();","const downs=()=>Object.keys(MINE).filter(id=>MINE[id][0]==='down').sort().join()+(CO&&'|'+CO);")
rep("}).filter(c=>c&&c.x<=FAR).sort((a,z)=>a.d-z.d)","}).filter(c=>c&&c.x<=FAR&&coOk(c)).sort((a,z)=>a.d-z.d)")
rep("const c=REAL.filter(c=>Math.abs(c.km-k)<=8&&","const c=REAL.filter(c=>Math.abs(c.km-k)<=8&&coOk(c)&&")
rep("for(const id in best){const b0=best[id];","for(const id in best){const b0=best[id];if(!coOk(b0.c))continue;")
rep("if(ids.has(id)||checkOf(id)?.[0]==='down')continue;","if(ids.has(id)||checkOf(id)?.[0]==='down'||!coOk(z.c))continue;")
rep(".filter(y=>y.k<15&&checkOf(idOf(y.z.c))?.[0]!=='down')",".filter(y=>y.k<15&&coOk(y.z.c)&&checkOf(idOf(y.z.c))?.[0]!=='down')")
rep("globalThis.planB={legsOf,","globalThis.planB={setCo,coKey,COMPANIES,legsOf,")
# in the form
rep("</div></details>\n</form>","""<div class="cos" role="group" aria-label="Charging companies"><b>Charging companies</b><p id="coS"></p><div id="coL"></div></div>
</div></details>
</form>""")
rep("const sumUp=()=>{","const sumUp=()=>{showCo();")
rep("${bud?` At most ${rs(bud)}.`:''}`};sumUp();","${bud?` At most ${rs(bud)}.`:''}${CO?' '+coSay()+'.':''}`};sumUp();")
rep("function go(){\n keepTrip();","""// The driver's choice of companies stays on this phone, for the next trip too. coWant: what's ticked, until the driver stops tapping for a moment
const COKEEP='plan-b-companies',COS=[...COMPANIES,'Others'],coName=k=>k==='Others'?'all the others':k;let coWant=null,coTimer=0;
const coOn=()=>coWant||COS.filter(k=>!CO||(coMode==='only')===coSet.has(k)),coText=l=>l.length===COS.length?'':l.length*2<=COS.length+1?'only:'+l.join('|'):'not:'+COS.filter(k=>!l.includes(k)).join('|');
const coSay=()=>!CO?'':(coMode==='only'?'Only ':'Without ')+andList([...coSet].map(coName));
const showCo=()=>{const l=coOn();$('coS').textContent=!l.length?'Pick at least one.':l.length===COS.length?'We use all of them. Tap one to leave it out.':`${l.length} of ${COS.length} picked. We remember this for your next trip.`;
 const h=COS.map(k=>`<button type="button" data-co="${k}" aria-pressed="${l.includes(k)}">${k==='Others'?'All others':k}</button>`).join('')+`<button type="button" class="q" data-co="${l.length===COS.length?'-':'+'}">${l.length===COS.length?'Untick all':'Use all'}</button>`;if(coH!==h)$('coL').innerHTML=coH=h};let coH='';
const coKeep=()=>{try{CO?localStorage.setItem(COKEEP,CO):localStorage.removeItem(COKEEP)}catch{}};
const coDone=()=>{clearTimeout(coTimer);const l=coWant;coWant=null;if(!l?.length)return;setCo(coText(l));coKeep();evs=[];later=cut=null;hello='';keep=opts[chosen]?.tags[0]||'';go()};
document.addEventListener('click',e=>{const b=e.target.closest('[data-co]');if(!b)return;const k=b.dataset.co;let l=coOn();
 if(k==='all'){coWant=COS;coDone();return}
 coWant=k==='+'?[...COS]:k==='-'?[]:l.includes(k)?l.filter(x=>x!==k):COS.filter(x=>x===k||l.includes(x));showCo();$('coL').querySelector(`[data-co="${k==='+'?'-':k==='-'?'+':k}"]`)?.focus({preventScroll:true});clearTimeout(coTimer);if(coWant.length)coTimer=setTimeout(coDone,1100)});
try{setCo(localStorage.getItem(COKEEP)||'')}catch{}
// Some companies are left out, and the trip is risky or not possible: say so
const fewer=el=>{if(CO)el.insertAdjacentHTML('beforeend',`<span class="part">You're planning ${coMode==='only'?'with '+andList([...coSet].map(coName))+' only':'without '+andList([...coSet].map(coName))}. Other companies' chargers may help.</span><button type="button" data-co="all">Use all companies</button>`)};
function go(){
 keepTrip();""")
rep("recheck(msg,0,!any);without(msg)}","recheck(msg,0,!any);without(msg);fewer(msg)}")
rep("recheck($('ans'),a.k==='yes',!any);}}","recheck($('ans'),a.k==='yes',!any);if(a.k!=='yes')fewer($('ans'))}}")
rep("const a=whyNot(o);msg.className='no';","const a=whyNot(o);if(CO){a.h=ofThem(a.h);a.t=ofThem(a.t)}msg.className='no';")
rep("const a=evs.length?null:verdict(o,r,opts);","const a=evs.length?null:verdict(o,r,opts);if(a&&CO)a.t=ofThem(a.t);")
rep("const fewer=el=>","const ofThem=t=>t.replace('with the chargers we know','with the companies you picked').replace('We know of no fast charger that this car could use','These companies have no fast charger we know of').replace(/without a charger we know of/g,'without a charger from these companies').replace(/no charger we know of/g,'no charger from these companies');\nconst fewer=el=>")
# with a shared or a saved trip, and in a report
rep("if(t&&t!=='Recommended')q.set('plan',t);","if(t&&t!=='Recommended')q.set('plan',t);if(CO)q.set('co',CO);")
rep(" return {v,out,tag:clean(q.get('plan')||'')}};"," return {v,out,co:q.get('co')||'',tag:clean(q.get('plan')||'')}};")
rep("keep=d.tag;start(d);","keep=d.tag;clearTimeout(coTimer);coWant=null;setCo(d.co);start(d);")
rep("mine:MINE,at:readAt}))}catch{}};","mine:MINE,at:readAt,co:CO}))}catch{}};")
rep("keep=d.tag||'';land=readAt=d.at||'';keptRoads();return d","keep=d.tag||'';land=readAt=d.at||'';if(d.co!=null)setCo(d.co);keptRoads();return d")
rep("`Battery: ${o.soc}% now, ${o.end}% on arrival. ${o.ppl} ${o.ppl===1?'person':'people'}, ${o.bag} kg`,","`Battery: ${o.soc}% now, ${o.end}% on arrival. ${o.ppl} ${o.ppl===1?'person':'people'}, ${o.bag} kg`,CO&&`Companies: ${coSay()}`,")
# ---------- 10. the app for each stop ----------
rep("function go(){\n keepTrip();","""// The app of each company: [its name, its number in Apple's App Store, its name in Google Play]. Without one we link to a web search
const APPS="""+json.dumps(APPS,ensure_ascii=False,separators=(',',':'))+""";
const appOf=c=>APPS[(c.co||'').split(' and ')[0]],appUrl=a=>/iP(hone|ad|od)|Macintosh/.test(navigator.userAgent)&&a[1]?'https://apps.apple.com/in/app/id'+a[1]:!/iP(hone|ad|od)/.test(navigator.userAgent)&&a[2]?'https://play.google.com/store/apps/details?id='+a[2]:'https://www.google.com/search?q='+encodeURIComponent(a[0]+' EV charging app'),appLink=a=>`<a href="${appUrl(a)}" target="_blank" rel="noopener">${a[0]}</a>`;
function go(){
 keepTrip();""")
rep("  ${back(i)}${UNSEEN.has(idOf(c))?","  <p class=\"s app\">${appOf(c)?'App: '+appLink(appOf(c)):`We don't know this one's app. Look for a QR code on the charger.`}</p>${back(i)}${UNSEEN.has(idOf(c))?")
rep('<div id="maps"></div>\n','<p id="apps"></p>\n<div id="maps"></div>\n')
rep("  draw();checks();showKeep();","  {const l=st.map(i=>appOf(i.c)),u=[...new Set(l.filter(Boolean))],n=l.filter(a=>!a).length;$('apps').innerHTML=!st.length?'':(u.length?`<b>${u.length>1?`The ${u.length} apps`:'The app'} you need:</b> ${andList(u.map(appLink))}. Install ${u.length>1?'them':'it'} and log in before you leave, as the signal can be weak at a charger.`:'')+(n?` For ${n===st.length?n===1?'your stop':'your stops':n===1?'one stop':n+' stops'} we don't know the app.`:'')}\n  draw();checks();showKeep();")
rep("</style>\n<main class=\"w\">",part('more2.css')+"</style>\n<main class=\"w\">")
