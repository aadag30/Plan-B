// ---------- I'm low, find a charger now ----------
let lowAt=null,lowName='';
const lowCar=()=>o?.spec?o.spec:{km:300,kwh:45,kw:50},lowUse=()=>useOf({spec:lowCar(),ppl:o?.ppl||2,bag:o?.bag||0});
const lowList=stay=>{const s=Math.min(100,Math.max(1,Math.round(+$('lowSoc').value)||15)),L=$('lowL'),u=lowUse(),seen=new Set();if(!lowAt)return;
 // By air first. A real road is about a third longer, so we count with that until you open the way in Google Maps
 const l=sites().map(z=>({c:z.c,p:z.p,id:idOf(z.c),k:gap(lowAt,z.p)})).filter(x=>x.k<120&&!seen.has(x.id)&&seen.add(x.id)&&MINE[x.id]?.[0]!=='down').sort((a,b)=>a.k-b.k).slice(0,40).map(x=>{const km=Math.max(.3,x.k*1.35),w=WORD[x.id]?.[0];return {...x,km,left:Math.floor(s-km*u),bad:w?.[0]==='down'&&Date.now()-w[1]<14*DAY?1:0}});
 const ok=l.filter(x=>x.left>=3).sort((a,b)=>a.bad-b.bad||a.km-b.km).slice(0,6),far=!ok.length&&l[0];
 $('lowT').textContent=`${lowName?`Near ${lowName}. `:''}${o?.spec&&$('car').value?'':'We count with a car that goes about 270 km on the highway. Choose yours below for a better guess. '}Distances are guesses, so open the way in Google Maps to see the real one.`;
 L.innerHTML=ok.map(x=>`<li><div><h3>${x.c.name}</h3><p>${[x.c.co,x.c.area].filter(Boolean).join(', ')}</p><p>About <b>${x.km<10?Math.round(x.km*10)/10:Math.round(x.km)} km</b>. You'd get there with about ${x.left}%.</p>${wordLine(x.id)}${appOf(x.c)?`<p class="app">App: ${appLink(appOf(x.c))}</p>`:''}<a class="map" href="${legUrl(spot({...x.c,real:1}))}" target="_blank" rel="noopener">Go there in Google Maps</a></div></li>`).join('')||
 `<li><div><h3>We know of no fast charger that you can reach with ${s}%</h3><p>${far?`The closest one is ${far.c.name}, about ${Math.round(far.km)} km away.`:'There\'s none within 100 km or so.'} Look for any socket nearby: a hotel, dhaba or petrol pump may let you charge from a 15 amp socket. On a national highway you can call 1033 for help.</p></div></li>`;
 $('lowR').hidden=false;if(!stay)$('lowR').scrollIntoView({block:'nearest'})};
const lowGo=()=>{if(!navigator.geolocation){$('lowT').textContent="This browser can't tell us where you are. Choose your place under From, and tap the button below.";$('lowR').hidden=false;return}
 $('lowT').textContent='Finding you…';$('lowL').innerHTML='';$('lowR').hidden=false;
 navigator.geolocation.getCurrentPosition(g=>{const p=[g.coords.latitude,g.coords.longitude];if(!within(p)){$('lowT').textContent='You\'re outside India, and we only know chargers in India.';return}lowAt=p;lowName=nearTo({n:'',p}).n;lowList()},()=>{$('lowT').textContent="We couldn't get your location. Allow it for this site in your browser, or choose your place under From below and tap the button again.";const n=o?.from,p=n&&xyOf(n);if(p){lowAt=p;lowName=short(n);lowList()}},{enableHighAccuracy:true,timeout:12000,maximumAge:120000})};
document.addEventListener('click',e=>{const b=e.target.closest('button');if(b?.id==='low'){const p=$('lowP');p.hidden=!p.hidden;b.setAttribute('aria-expanded',!p.hidden);if(!p.hidden){wordGet().then(x=>{if(x&&lowAt)lowList(1)});$('lowSoc').focus();$('lowP').scrollIntoView({block:'nearest'})}}else if(b?.id==='lowGo')lowGo()});
$('lowSoc').addEventListener('keydown',e=>{if(e.key==='Enter')lowGo()});// Without moving the page, or a tap on the button next to it would miss
$('lowSoc').addEventListener('change',()=>{if(lowAt)lowList(1)});
