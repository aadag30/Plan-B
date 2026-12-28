// ---------- Breaks and nights on the page ----------
// The town at km d of the trip, for a place where no charger is
const placeAt=d=>{const R=routeOf(o.from,o.to,o.road||0),by=(a,b)=>Math.abs(a.d-d)-Math.abs(b.d-d),p=R.pts.filter(p=>p.at&&!JOINS.includes(p.at)&&Math.abs(p.d-d)<=12).sort(by)[0];if(p)return short(p.at);
 const c=R.chargers.filter(c=>Math.abs(c.d-d)<=30).sort(by)[0],q=c&&(c.p||(/^[\d.]+,[\d.]+$/.test(c.q)?c.q.split(',').map(Number):AT[idOf(c)]));return q?nearTo({n:'',p:q}).n:''};
const lookAt=(t,n)=>`<a href="https://www.google.com/maps/search/${encodeURIComponent(t+' near '+n)}" target="_blank" rel="noopener">See ${t} near ${n}</a>`;
const REST={rest:'Short break',lunch:'Lunch',dinner:'Dinner',night:'Night'};
const restAt=x=>{const n=placeAt(x.d),at=n?`near ${n}`:`at km ${Math.round(x.d)}`;
 if(x.k==='night')return `<li class="mid"><i>☾</i><div><h3>Night ${at}</h3><p>Arrive ${clock(x.at)} with ${x.arr}%, leave ${clock(x.at+x.min)}</p>${x.to?`<p>Charge overnight from ${x.arr}% to <b>${x.dep}%</b>. We don't count its cost, so ask the hotel first.</p>`:''}${n?`<p class="app">${lookAt(x.to?'hotels with EV charging':'hotels',n)}</p>`:''}</div></li>`;
 return `<li class="mid"><i>•</i><div><h3>${REST[x.k]}</h3><p>${clock(x.at)}, ${x.min} minutes, ${at}</p>${x.k!=='rest'&&n?`<p class="app">${lookAt('restaurants',n)}</p>`:''}</div></li>`};
// What the total time has in it, apart from driving and charging
const haltText=r=>{const n=r.stays.filter(x=>x.k==='night').length,b=r.stays.filter(x=>x.k&&x.k!=='night').reduce((a,x)=>a+x.min,0)+r.items.reduce((a,i)=>a+(i.hold||0),0),m=r.stays.filter(x=>!x.k).reduce((a,x)=>a+x.min,0),t=x=>x<60?Math.round(x)+' min':hm(x),l=[m&&t(m)+' where you stop',b&&t(b)+' of breaks',n&&(n===1?'a night':n+' nights')].filter(Boolean);return l.length?'total, with '+andList(l):r.t>600&&!o.brk?'total, without rest breaks':'total'};
// A long drive with no breaks: offer them
const tired=r=>{const e=$('tired'),long=r.drive>300&&!o.brk,far=r.t>840&&!o.ngt||!o.ngt&&(o.start+r.t)%1440<360&&r.t>480;e.hidden=evs.length||!long&&!far;if(!e.hidden)e.innerHTML=`<p>That's ${hm(r.drive)} at the wheel${far&&(o.start+r.t)/1440>=1?', and through the night':''}.</p>${long?'<button type="button" data-set="brk:2">Add breaks and meals</button>':''}${far?'<button type="button" data-set="ngt:21">Stop for the night</button>':''}`};
document.addEventListener('click',e=>{const b=e.target.closest('[data-set]');if(!b)return;const [i,v]=b.dataset.set.split(':');keep=opts[chosen]?.tags[0]||'';$(i).value=v;evs=[];later=cut=null;hello='';go()});
