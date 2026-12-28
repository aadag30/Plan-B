// ---------- Food and toilets near a stop ----------
const spotP=c=>c.p||(/^[\d.]+,[\d.]+$/.test(c.q)?c.q.split(',').map(Number):AT[idOf(c)]);
const PUMPS=['BPCL','HP','Jio-bp','Indian Oil','Shell Recharge'],EATS=/\b(hotels?|restaurants?|dhaba|food|caf[eé]|kitchen|mall|resort|mcdonald'?s?|kfc|burger|kamat|paakashala|bhavan|canteen|bakery)\b/i,FOOD={restaurant:'restaurant',fast_food:'fast food',cafe:'cafe',food_court:'food court',toilets:'toilets'},NEARF={};
// Only when the driver opens it, and only once for each stop. It's the same service that finds addresses, and it has the open map's places
const foodAsk=async c=>{const id=idOf(c),p=spotP(c);if(!p||NEARF[id])return;NEARF[id]='…';const k=new AbortController(),t=setTimeout(()=>k.abort(),8000);
 try{const r=await fetch(`https://photon.komoot.io/reverse?lon=${p[1]}&lat=${p[0]}&radius=0.5&limit=8&lang=en${Object.keys(FOOD).map(v=>'&osm_tag=amenity:'+v).join('')}`,{signal:k.signal}),j=await r.json();
  NEARF[id]=j.features.map(({properties:q,geometry:g})=>({n:clean(q.name),v:FOOD[q.osm_value],m:Math.round(gap(p,[g.coordinates[1],g.coordinates[0]])*100)*10})).filter(x=>x.v&&x.m<=600&&(x.n||x.v==='toilets')).sort((a,b)=>a.m-b.m).slice(0,5)}catch{delete NEARF[id];return 'no'}finally{clearTimeout(t)}};
const foodText=(c,no)=>{const id=idOf(c),l=NEARF[id],p=spotP(c),at=p?`/@${p[0]},${p[1]},16z`:` near ${encodeURIComponent(c.q)}`,link=(t,n)=>`<a href="https://www.google.com/maps/search/${encodeURIComponent(t)}${at}" target="_blank" rel="noopener">${n}</a>`;
 return [PUMPS.includes(coKey(c))?"It's at a petrol pump, so there's usually a toilet.":EATS.test(c.name+' '+c.area)?'By its name, there may be food right here.':'',
  l==='…'?'Looking at the map…':Array.isArray(l)?l.length?`Within 600 m on the open map: ${l.map(x=>`${x.n||'toilets'} (${x.n?x.v+', ':''}${x.m} m)`).join(', ')}.`:'The open map shows no place to eat or toilet within 600 m, but it misses many.':no?"The map service isn't answering right now.":'',
  `On Google Maps: ${link('restaurants','food')}, ${link('public toilets','toilets')}.`].filter(Boolean).join(' ')};
document.addEventListener('toggle',e=>{const d=e.target;if(!d.dataset?.food||!d.open)return;const c=last?.items.find(i=>i.c&&idOf(i.c)===d.dataset.food)?.c,p=d.querySelector('p');if(!c)return;const q=foodAsk(c);p.innerHTML=foodText(c);q.then(no=>{p.innerHTML=foodText(c,no)})},true);
