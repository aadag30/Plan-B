// Plan B moved to evplanb.web.app. This clears the copy that a phone kept of the old address, so that it forwards
addEventListener('install',()=>skipWaiting());
addEventListener('activate',e=>e.waitUntil(caches.keys().then(l=>Promise.all(l.filter(k=>k.startsWith('plan-b-')).map(k=>caches.delete(k)))).then(()=>registration.unregister())));
