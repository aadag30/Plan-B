// ---------- Breaks and nights ----------
// o.brk: 0 = not counted, 1 = 15 minutes after two and a half hours at the wheel, 2 = lunch and dinner too. A stop at a charger is a break as well
// o.ngt: the hour from which you don't want to drive (0 = you drive on), o.mor: the hour when you leave again, o.bed: 1 = you can charge where you sleep
const MEAL=45,MEALS=[['lunch',720,900,765],['dinner',1170,1320,1200]],dark=(o,c)=>{const h=c%1440;return h>=o.ngt*60||h<o.mor*60};
function trip(o,evs){
 const c=o.spec,R=o.R||routeOf(o.from,o.to,o.road||0),g=GOALS[o.goal||'balance'],D=R.D,u=useOf(o);
 // Climbing: weight (car guessed from battery size, plus load) x height, at 85% efficiency, as % of battery
 const lift=(800+16*c.kwh+70*o.ppl+o.bag)*9.8/3.6e6/.85/c.kwh*100;
 // f: how much battery the car really uses compared with our estimate, learned from the driver's readings
 let f=1,use;const setUse=()=>{const v=f;use=k=>(k*u+R.up(k)*lift)*v;use.km=u*v};setUse();
 const spotOf=c=>c.p||(/^[\d.]+,[\d.]+$/.test(c.q)?c.q.split(',').map(Number):AT[idOf(c)]);
 let live=R.chargers.filter((c,i,l)=>!c.real||!c.co||!l.slice(0,i).some(b=>b.co===c.co&&Math.abs(b.d-c.d)<3&&spotOf(b)&&spotOf(c)&&gap(spotOf(b),spotOf(c))<=.03));
 let cur={d:0,soc:o.soc,t:0},items=[],paid=0,drive=0;const start=o.start??420,stays=[],rest=R.rest||[];
 const off=n=>(n.x||0)/2*1.5; // minutes to leave the highway for a charger, or come back, at 40 km/h
 // awake: minutes at the wheel since the last break. fed: the meals we had. owl: you left in the night yourself, so that night doesn't count
 let awake=0,owl=o.ngt&&dark(o,start),slept=0;const fed=new Set(),meal=(c,min)=>{for(const [k,a,b] of MEALS)if(o.brk>1&&!fed.has(k+(c/1440|0))&&c%1440+min>a&&c%1440<b){fed.add(k+(c/1440|0));return k}return ''};
 // On to km "to", with the places on the way where you stay a while, the breaks and the nights: [minutes at the wheel, minutes standing still]. slept: you charged overnight on the way, so the plan starts afresh from there
 const ride=to=>{
  if(!rest.length&&!o.brk&&!o.ngt)return [driveMin(R,cur.d,to,start+cur.t),0];
  let a=cur.d,t=cur.t,w=0;const left=d=>Math.max(0,Math.round(cur.soc-(use(d)-use(cur.d))-(cur.x||0)/2*use.km)),halt=(d,x)=>{const arr=left(d);stays.push({d,at:t+off(cur),arr,dep:arr,...x});t+=x.min;if(x.min>9)awake=0};
  for(const r of [...rest.filter(r=>r.d>cur.d&&r.d<=to),{d:to}]){if(!r.n&&r.d-a<.05)break; // you're there already: whatever is due now comes before the next drive
   for(let i=0;i<40;i++){
    const m=driveMin(R,a,r.d,start+t),c=start+t+off(cur),day=c/1440|0,h=c%1440,due=[];if(owl&&!dark(o,c))owl=0;let end=m;
    if(o.ngt&&!owl){const L=(o.ngt*60-h+1440)%1440;// Less than an hour past that to the end of the trip, or to a place where you stop anyway? Then you drive on
     if((r.d===D||r.n)&&m-(dark(o,c)?0:L)<=60);else if(dark(o,c))due.push([0,'night']);else if(L<m){due.push([L<60&&a===cur.d&&a>0?0:L,'night']);end=L}}
    if(o.brk>1)for(const [k,x,y,z] of MEALS)if(!fed.has(k+day)&&h<y&&h+end>y-15)due.push([Math.max(0,z-h),k]);
    if(o.brk&&end>150-awake+20)due.push([Math.max(0,150-awake),'rest']);
    if(!due.length){w+=m;t+=m;awake+=m;a=r.d;break}
    const [x,k]=due.reduce((p,q)=>q[0]<p[0]?q:p);let lo=a,hi=r.d;if(x>0){for(let j=0;j<14;j++){const mid=(lo+hi)/2;driveMin(R,a,mid,start+t)<x?lo=mid:hi=mid}hi=Math.min(r.d,Math.round(hi*10)/10)}else hi=a;
    w+=x;t+=x;awake+=x;a=hi;
    if(k==='night'){const q=start+t+off(cur),min=((o.mor*60-q)%1440+1440)%1440||1440,f=(q-240)/1440|0;fed.add('dinner'+f);
     if(o.bed){const arr=left(a);stays.push({d:a,at:t+off(cur),arr,dep:Math.max(arr,100),min,k,to:100});awake=0;const z=t-w-cur.t+min;t+=min;slept={d:a,soc:100,t:t+off(cur)};return [w,z]}
     halt(a,{k,min})}
    else{if(k!=='rest')fed.add(k+day);halt(a,{k,min:k==='rest'?15:MEAL})}}
   if(r.n){meal(start+t,r.min>29?r.min:-9e9);halt(r.d,r)}}
  return [w,t-w-cur.t]};
 const reading=(ev,n,d,at,want,c)=>{
  const used=cur.soc-want,was=f;
  // After less than 8% used, a reading says too little about the car
  if(used>=8&&ev.bat<=cur.soc){f=Math.min(1.7,Math.max(.7,f*(cur.soc-ev.bat)/used));setUse()}
  items.push({bat:1,ev:n,c,d,at,want,arr:ev.bat,more:Math.round((f/was-1)*100)});
  cur={d,x:c?.x,soc:ev.bat,t:at,at:c};
 };
 for(let n=0;n<=evs.length;n++)for(;;){
  // If you charge at a place where you stay, the plan goes that far, and then on from there with a fresh battery
  slept=0;const hub=rest.find(r=>r.to&&r.d>cur.d),Z=hub?hub.d:D,least=hub?15:o.end;
  // Prefer safe plans. If there are none, or after a surprise, also look further off the highway. After a surprise, accept arriving with less than asked too.
  let p=null;const ev=evs[n];
  for(const far of n?[NEARBY,FAR]:[NEARBY]){const near=live.filter(x=>!(x.x>far)),wide=live.filter(x=>!(x.x>FAR));for(const end of n?[least,5,3]:[least])for(const mode of [0,1,2,3,4])if(!p){
   p=plan(cur,mode===4?wide:near,Z,end,c,use,mode,g,hub?.n);
   // If staying that safe means stopping with a nearly full battery, or pulling in with under 10%, weigh the risk instead
   if(p&&mode<4&&live.every(x=>x.real)&&p.stops.some(s=>!s.here&&(s.arr>=75||!n&&s.arr<10)))p=plan(cur,wide,Z,end,c,use,4,g,hub?.n)||p}}
  if(!p){// Can't finish the trip. Is any charger still in reach?
   let near=null;for(const x of live)if(x.d>cur.d&&x.d<D){const arr=cur.soc-Math.ceil(use(x.d)-use(cur.d)+((cur.x||0)+(x.x||0))/2*use.km);if(arr>=3&&(!near||x.x<=NEARBY&&near.c.x>NEARBY))near={c:x,arr}}
   // Nothing ahead? Then the closest one behind, among those you can use on the way back, with 5 km more to turn round
   let back=null;const Q=!near&&n&&backRoads(o).find(r=>r.via.length===R.via.length&&r.via.every((v,i)=>v===R.via.at(-1-i)));
   if(Q){const id=x=>x.id.split('-')[0],gone=evs.filter(e=>e.id&&e.bat==null).map(id),d0=Q.D-cur.d;
    for(const x of Q.chargers)if(x.d>=d0&&!gone.includes(id(x))){const arr=cur.soc-Math.ceil(((x.d-d0+5+((cur.x||0)+(x.x||0))/2)*u+(Q.up(x.d)-Q.up(d0))*lift)*f);if(arr>=3&&(!back||x.x<=NEARBY&&back.c.x>NEARBY))back={c:x,arr,km:Math.max(1,Math.round(x.d-d0))}}}
   return {D,any:R.any,via:R.via,by:R.by,items,stays,fail:cur,near,back,f}}
  let hit=false;
  const road=to=>!hit&&ev?.bat!=null&&!ev.id&&ev.d>=cur.d&&ev.d<to; // a reading taken before the next place
  const onRoad=()=>{const [w,z]=ride(ev.d),dm=w+off(cur);drive+=dm;if(slept)return;hit=true;
   reading(ev,n,ev.d,cur.t+dm+z,Math.max(0,Math.round(cur.soc-(use(ev.d)-use(cur.d))-(cur.x||0)/2*use.km)))};
  for(const s of p.stops){
   if(!s.here&&road(s.c.d)){onRoad();break}
   const [w,z]=s.here?[0,0]:ride(s.c.d),dm=s.here?0:w+off(cur)+(slept?0:off(s.c)),at=cur.t+dm+z;drive+=dm;if(slept)break;
   if(ev&&ev.id===s.c.id&&!(s.here&&ev.bat!=null)){hit=true;
    if(ev.bat!=null){reading(ev,n,s.c.d,at,s.arr,s.c);break}
    items.push({...s,d:s.c.d,at,down:1,ev:n});cur={d:s.c.d,x:s.c.x,soc:s.arr,t:at+5};live=live.filter(x=>x.id!==s.c.id);break}
   const min=chargeMin(s.arr,s.dep,c,s.c.kw);const rs=(s.dep-s.arr)/100*c.kwh*s.c.price;paid+=rs;
   // Lunch or dinner at the charger, if it's time for that
   const eat=o.brk>1?meal(start+at,STOP+min):'',hold=eat?Math.max(0,MEAL-STOP-min):0;awake=0;
   items.push({...s,d:s.c.d,at,min,rs,...(eat&&{eat,hold})});cur={d:s.c.d,x:s.c.x,soc:s.dep,t:at+STOP+min+hold};
  }
  if(!hit&&!slept&&road(Z))onRoad();
  if(hit)break;
  if(!slept){const [w,z]=ride(Z),dm=w+off(cur);drive+=dm;
  if(!slept&&!hub)return {D,any:R.any,via:R.via,by:R.by,items,stays,arr:p.arr,drive,t:cur.t+dm+z,charge:paid,toll:R.toll,cost:paid+R.toll,f};
  if(!slept){const soc=Math.max(p.arr,hub.to);Object.assign(stays.findLast(x=>x.n),{arr:p.arr,dep:soc});cur={d:Z,soc,t:cur.t+dm+z};continue}}
  // Slept and charged on the way: on from there
  cur=slept;
 }
}
