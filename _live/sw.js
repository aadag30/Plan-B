// Plan B without a signal: the pages and the charger list stay on the phone. Made by work/build.py from work/app/sw.js
const KEEP='plan-b-c20bd585b2',FONTS='plan-b-fonts',FILES=["./", "map.html", "about.html", "chargers.js?v=d1bdeee6", "hi.js?v=4565bb9f", "manifest.webmanifest", "icon-192.png", "icon-180.png"];
addEventListener('install',e=>e.waitUntil(caches.open(KEEP).then(c=>c.addAll(FILES.map(u=>new Request(u,{cache:'no-cache'})))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(l=>Promise.all(l.filter(k=>k.startsWith('plan-b-')&&k!==KEEP&&k!==FONTS).map(k=>caches.delete(k)))).then(()=>clients.claim())));
// A page comes from the internet if that answers within three seconds, so it's the newest one. Otherwise it's the one we kept
const page=async r=>{const n=new URL(r.url).pathname.split('/').pop(),c=await caches.open(KEEP),kept=await c.match(!n||n==='index.html'?'./':n);let t;
 try{const x=await(kept?Promise.race([fetch(r),new Promise((_,no)=>{t=setTimeout(()=>no(Error('slow')),3000)})]):fetch(r));return kept&&x.status>499?kept:x}catch(x){if(kept)return kept;throw x}finally{clearTimeout(t)}};
addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET')return;
 if(u.origin===location.origin)e.respondWith(r.mode==='navigate'?page(r):caches.open(KEEP).then(c=>c.match(r)).then(x=>x||fetch(r)));
 else if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))e.respondWith(caches.open(FONTS).then(async c=>{const k=await c.match(r);if(k)return k;const x=await fetch(r);if(x.ok||x.type==='opaque')c.put(r,x.clone());return x}))});
