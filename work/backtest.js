// When nothing ahead is in reach, the page may send the driver back. Is that charger really behind them, still working, and does our own arithmetic give the same battery?
const B=require('./load.js')(process.argv[2]||'./stage1.html');let seed=+process.argv[3]||11;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,pick=l=>l[Math.floor(rnd()*l.length)];
const P=[...Object.values(B.PLACES).flat(),...Object.keys(B.PART)],cars=[];for(const m in B.MODELS)B.MODELS[m].forEach((v,i)=>cars.push([m,i]));
let n=0,fails=0,ahead=0,back=0,none=0,noRoad=0,far=[],bad=[],high=[];const N=+process.argv[4]||4000;
while(n<N){const a=pick(P),b=pick(P);if(B.cityOf(a)===B.cityOf(b))continue;const l=B.roadsOf(a,b);if(!l.length)continue;const road=Math.floor(rnd()*l.length),[m,v]=pick(cars),o={from:a,to:b,road,soc:pick([100,80,60]),end:20,ppl:1+Math.floor(rnd()*4),bag:pick([0,30,60]),start:420,goal:'balance',spec:B.specOf(m,v,0)};
 const r=B.trip(o,[]);if(r.fail||!r.items.length)continue;n++;
 const k=Math.floor(rnd()*r.items.length),it=r.items[k],evs=rnd()<.5?[{id:it.c.id}]:[{d:Math.max(1,Math.round(it.d-rnd()*40)),bat:Math.max(3,Math.round(rnd()*25))}];const y=B.trip(o,evs);if(!y.fail)continue;fails++;
 const R=l[road],Q=B.roadsOf(b,a).find(q=>q.via.join()===[...R.via].reverse().join()),c=o.spec,u=100/(c.km*.9)*(1+.0215/100*(70*(o.ppl-1)+o.bag)),lift=(800+16*c.kwh+70*o.ppl+o.bag)*9.8/3.6e6/.85/c.kwh*100;
 if(y.near){ahead++;if(y.back)bad.push('both '+a+'>'+b);continue}if(!Q){noRoad++;continue}
 const d0=Q.D-y.fail.d,gone=evs.filter(e=>e.id).map(e=>e.id.split('-')[0]),arr=x=>y.fail.soc-((x.d-d0+5+((y.fail.x||0)+(x.x||0))/2)*u+(Q.up(x.d)-Q.up(d0))*lift)*(y.f||1),can=Q.chargers.filter(x=>x.d>=d0&&!gone.includes(x.id.split('-')[0])&&arr(x)>=3);
 if(!!can.length!==!!y.back)bad.push(['missing or extra',a,b,m,v,JSON.stringify(evs),can.length].join(' '));
 if(y.back){back++;const x=y.back.c;if(gone.includes(x.id.split('-')[0]))bad.push('broken one '+a+'>'+b);if(Math.abs(arr(x)-y.back.arr)>1)bad.push(['battery',a,b,arr(x).toFixed(1),y.back.arr].join(' '));if(y.back.km<1||y.back.km>y.fail.d+12)bad.push(['km',a,b,y.back.km,y.fail.d].join(' '));if(far.length<6)far.push(`${a}>${b} ${m} at ${Math.round(y.fail.d)} km, ${y.fail.soc}%: back ${y.back.km} km to ${x.name}, ${y.back.arr}%`)}
 else{none++;if(y.fail.soc>=40)high.push(`${a}>${b} ${m} ${Math.round(y.fail.d)} km ${y.fail.soc}%`)}}
console.log({trips:n,cannotFinish:fails,chargerAhead:ahead,sentBack:back,nothing:none,noWayBackOnFile:noRoad},'problems',bad.length,bad.slice(0,5));console.log(far.join('\n'));console.log('nothing, though 40% or more:',high.length,high.slice(0,8));
