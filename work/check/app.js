// ---------- Without a signal, and from the home screen ----------
// The last trip with its roads stays on this phone for three days, so it opens again without internet, or from the home screen
const LAST='plan-b-last',keepLast=()=>{if(last&&!last.fail&&!noKeep)try{const t=sessionStorage.getItem(TRIP);if(t)localStorage.setItem(LAST,JSON.stringify({t:Date.now(),n:tripName(),trip:t,roads:sessionStorage.getItem(TRIPROADS)}))}catch{try{localStorage.removeItem(LAST)}catch{}}};
const lastTrip=()=>{try{const d=JSON.parse(localStorage.getItem(LAST)||'null');return d?.trip&&Date.now()-d.t<3*DAY?d:null}catch{return null}};
const openLast=()=>{const d=lastTrip();if(!d)return false;try{const x=JSON.parse(d.trip);x.t=Date.now();sessionStorage.setItem(TRIP,JSON.stringify(x));d.roads?sessionStorage.setItem(TRIPROADS,d.roads):sessionStorage.removeItem(TRIPROADS);return true}catch{return false}};
const asApp=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone===true,offline=()=>navigator.onLine===false;
const showOff=()=>{$('off').hidden=!offline()};addEventListener('online',showOff);addEventListener('offline',showOff);
// "Add to home screen": Android's browsers tell us when they can, on an iPhone the driver does it from the Share button
let ask=null;const appHow=()=>{const ios=/iP(hone|ad|od)/.test(navigator.userAgent)||/Macintosh/.test(navigator.userAgent)&&navigator.maxTouchPoints>1;$('app').hidden=asApp()||!ask&&!ios;$('addApp').hidden=!ask;$('appHow').hidden=!!ask||!ios};
addEventListener('beforeinstallprompt',e=>{e.preventDefault();ask=e;appHow()});addEventListener('appinstalled',()=>{ask=null;$('app').hidden=true});
document.addEventListener('click',e=>{const b=e.target.closest('button');if(b?.id==='addApp'&&ask){ask.prompt();ask.userChoice?.finally(()=>{ask=null;appHow()})}else if(b?.id==='goLast'&&openLast()){noKeep=1;location.reload()}}); // noKeep: the empty form mustn't be kept over it on the way out
appHow();showOff();
