// Drives thousands of trips on the real-charger highway, breaks chargers, enters wrong batteries, and checks every plan with separate arithmetic
let NEW;const load=require('./load.js'),A=load('./ref.html'),B=load(process.argv[2]||'/home/claude/planb-real/index.html');
const P=Object.values(B.PLACES).flat(),PN=Object.keys(B.PART),part=c=>{const l=PN.filter(n=>B.PART[n].city===c);return l.length&&rnd()<.6?pickOne(l):c},RR=new Set(['Mumbai>Panvel','Panvel>Lonavala','Lonavala>Pune','Pune>Satara','Satara>Kolhapur','Kolhapur>Nipani','Nipani>Belagavi','Belagavi>Hubballi','Hubballi>Chitradurga','Chitradurga>Tumakuru','Tumakuru>Bengaluru','Bengaluru>Krishnagiri','Krishnagiri>Vellore','Vellore>Chennai','Krishnagiri>Salem','Salem>Coimbatore','Coimbatore>Palakkad','Palakkad>Thrissur','Thrissur>Kochi','Kochi>Alappuzha','Alappuzha>Thiruvananthapuram','Bengaluru>Salem','Hyderabad>Kurnool','Kurnool>Anantapur','Anantapur>Bengaluru','Panvel>Ratnagiri','Ratnagiri>Goa (Panaji)','Nipani>Goa (Panaji)','Bengaluru>Mysuru','Mysuru>Gundlupet','Gundlupet>Ooty','Mysuru>Coorg (Madikeri)'].concat(['Salem>Madurai','Madurai>Tirunelveli','Tirunelveli>Kanyakumari','Tirunelveli>Thiruvananthapuram','Kanyakumari>Thiruvananthapuram','Delhi>Jaipur','Delhi>Bandikui','Bandikui>Jaipur','Bandikui>Dausa','Dausa>Jaipur','Agra>Dausa','Delhi>Agra','Delhi>Mathura','Mathura>Agra'],['Mumbai>Vasai','Panvel>Vasai','Vasai>Pardi','Pardi>Surat','Surat>Vadodara','Vadodara>Ahmedabad','Ahmedabad>Udaipur','Udaipur>Ajmer','Ajmer>Kishangarh','Udaipur>Kishangarh','Kishangarh>Jaipur','Delhi>Chandigarh'],['Hyderabad>Dichpally','Dichpally>Armoor','Armoor>Nagpur','Dichpally>Nizamabad','Armoor>Nizamabad','Vijayawada>Guntur','Guntur>Ongole','Ongole>Nellore','Nellore>Naidupeta','Naidupeta>Chennai','Nagpur>Jhansi','Jhansi>Gwalior','Gwalior>Agra','Agra>Lucknow','Agra>Kanpur','Kanpur>Lucknow','Jhansi>Kanpur'],['Mumbai>Amane','Amane>Nashik','Amane>Sinnar','Sinnar>Kopargaon','Kopargaon>Maliwada','Maliwada>Jalna','Jalna>Nagpur','Kopargaon>Shirdi','Maliwada>Chhatrapati Sambhajinagar','Chhatrapati Sambhajinagar>Jalna','Jalna>Khamgaon','Khamgaon>Akola','Akola>Amravati','Amravati>Nagpur','Nashik>Sinnar','Hyderabad>Suryapet','Suryapet>Vijayawada','Vijayawada>Rajahmundry','Rajahmundry>Visakhapatnam','Delhi>Ambala','Ambala>Chandigarh','Ambala>Ludhiana','Ludhiana>Phagwara','Phagwara>Jalandhar','Jalandhar>Amritsar','Chandigarh>Ludhiana','Chandigarh>Phagwara','Lucknow>Varanasi'],['Visakhapatnam>Brahmapur','Brahmapur>Bhubaneswar','Bhubaneswar>Kolkata','Bhubaneswar>Puri','Kolkata>Durgapur','Durgapur>Dhanbad','Dhanbad>Dobhi','Dobhi>Varanasi','Dobhi>Bodh Gaya'],NEW=['Pune>Solapur','Solapur>Hyderabad','Solapur>Humnabad','Humnabad>Hyderabad','Humnabad>Kalaburagi','Hyderabad>Kalaburagi','Chennai>Villupuram','Villupuram>Ulundurpet','Ulundurpet>Tiruchirappalli','Tiruchirappalli>Madurai','Ulundurpet>Salem','Bhubaneswar>Kolkata','Bhubaneswar>Kharagpur','Kharagpur>Kolkata','Nagpur>Raipur','Raipur>Sambalpur','Sambalpur>Kharagpur','Delhi>Rampur Maniharan','Rampur Maniharan>Dehradun','Rampur Maniharan>Roorkee','Delhi>Roorkee','Roorkee>Haridwar','Haridwar>Rishikesh','Roorkee>Dehradun','Haridwar>Dehradun','Rishikesh>Dehradun','Jalandhar>Pathankot','Amritsar>Pathankot','Pathankot>Jammu','Jammu>Srinagar','Kanpur>Prayagraj','Prayagraj>Varanasi','Lucknow>Ayodhya','Ayodhya>Gorakhpur','Kolkata>Malda','Malda>Siliguri','Nashik>Indore','Indore>Bhopal'])),USE=process.argv[5]==='new'?new Set(NEW):RR; // 'new': only trips on the newest roads
let seed=+process.argv[3]||7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,pickOne=l=>l[Math.floor(rnd()*l.length)];
const onHwy=(R,a,b)=>{const n=[B.cityOf(a),...R.via,B.cityOf(b)];for(let i=1;i<n.length;i++)if(USE.has(n[i-1]+'>'+n[i])||USE.has(n[i]+'>'+n[i-1]))return true};
const cars=[];for(const m in B.MODELS)B.MODELS[m].forEach((v,i)=>cars.push([m,i,Math.max(0,...B.agesOf(m,i))]));
const bad={},note=(k,x)=>{(bad[k]??=[]).push(x)};
let withPart=0,trips=0,plans=0,stops=0,downs=0,reads=0,fails=0,withNear=0,none=0,liveOnly=[],same=0;
// separate arithmetic for battery used between two places
const used=(o,R,a,b,xa,xb,f)=>{const c=o.spec,u=100/(c.km*.9)*(1+.0215/100*(70*(o.ppl-1)+o.bag)),lift=(800+16*c.kwh+70*o.ppl+o.bag)*9.8/3.6e6/.85/c.kwh*100;return f*((b-a)*u+(R.up(b)-R.up(a))*lift+(xa+xb)/2*u)};
// Is there really no good plan with only the chargers near the highway?
const hard=(o,R)=>{const c=o.spec,u=100/(c.km*.9)*(1+.0215/100*(70*(o.ppl-1)+o.bag)),lift=(800+16*c.kwh+70*o.ppl+o.bag)*9.8/3.6e6/.85/c.kwh*100,use=k=>k*u+R.up(k)*lift;use.km=u;
 for(const m of [0,1,2,3]){const p=B.plan({d:0,soc:o.soc,t:0},R.chargers.filter(x=>!(x.x>5)),R.D,o.end,c,use,m,B.GOALS[o.goal||'balance']);if(p)return p.stops.some(s=>s.arr>=75||s.arr<10)}return true};
function check(o,evs,r,tag){
 plans++;const R=B.routeOf(o.from,o.to,o.road||0);{const l=R.chargers.filter(c=>c.real).map(c=>c.id.split('-')[0]);if(new Set(l).size<l.length)note('one charger listed twice',o.from+' '+o.to)}const id=JSON.stringify([o.from,o.to,o.m,o.soc,o.end,o.ppl,o.bag,evs]);
 let d=0,x=0,soc=o.soc,t=0,f=1,down=new Set(),k=0;
 for(const i of r.items){
  if(!(i.d>=d)||!(i.at>=t-1e-9)||!Number.isFinite(i.at))note('order',id);
  const xi=i.c?.x||0,u=i.here?0:used(o,R,d,i.d,x,i.c?xi:0,f);
  if(i.bat){k++;const want=Math.max(0,Math.round(soc-u)),w2=Math.max(0,soc-Math.ceil(u-1e-9));if(Math.abs(i.want-(i.c?w2:want))>1)note('want',id+' '+i.want+' vs '+want);
   const us=soc-i.want;if(us>=8&&i.arr<=soc)f=Math.min(1.7,Math.max(.7,f*(soc-i.arr)/us));soc=i.arr;d=i.d;x=xi;t=i.at;continue}
  const arr=i.here?soc:soc-Math.ceil(u-1e-9);if(Math.abs(arr-i.arr)>1)note('arrival battery',id+' '+i.arr+' vs '+arr);
  if(i.arr<(i.here?1:3))note('arrives under 3%',id);
  if(down.has(i.c.id))note('uses a broken charger',id);
  if(i.c.real&&(xi>12||xi>5&&!evs.length&&!hard(o,R)))note('too far off the highway',id);
  if(!evs.length&&i.c.real&&i.safe&&i.arr<15)note('safe under 15%',id);
  if(i.down){k++;down.add(i.c.id);soc=i.arr;d=i.d;x=xi;t=i.at+5;continue}
  stops++;if(!(i.dep>i.arr&&i.dep<=100))note('charge',id);
  if(i.c.real&&!i.back.dest&&!(i.back.d>i.d))note('backup behind you',id);
  soc=i.dep;d=i.d;x=xi;t=i.at+10+i.min}
 if(r.fail){fails++;return}
 const end=soc-Math.ceil(used(o,R,d,R.D,x,0,f)-1e-9);if(Math.abs(end-r.arr)>1)note('final battery',id+' '+r.arr+' vs '+end);
 if(!(r.arr>=(evs.length?3:o.end)))note('arrives below target',id);
 if(!(r.t>=t)||!(r.cost>=0))note('totals',id);
 if(evs.length&&k!==evs.length)note('lost what the driver told us',id+' '+k);
}
const T0=Date.now(),N=+process.argv[4]||6000;
while(trips<N){
 let a=pickOne(P),b=pickOne(P);if(a===b)continue;a=part(a);b=part(b);const live=!B.PART[a]&&!B.PART[b];if(!live)withPart++;const roads=B.roadsOf(a,b);if(!roads.length)continue;const road=Math.floor(rnd()*roads.length);if(!onHwy(roads[road],a,b))continue;
 const [m,v,mx]=pickOne(cars),age=mx?Math.floor(rnd()*(mx+1)):0;
 const o={from:a,to:b,road,m:m+' '+v+' '+age,soc:pickOne([100,90,80,70,60,50,40,30]),end:pickOne([10,20,30,50]),ppl:1+Math.floor(rnd()*5),bag:pickOne([0,15,30,50,75,100]),start:Math.floor(rnd()*48)*30,spec:B.specOf(m,v,age),goal:pickOne(Object.keys(B.GOALS))};
 trips++;const r=B.trip(o,[]),ro=live&&A.STATE[a]&&A.STATE[b]?A.roadsOf(a,b).findIndex(x=>x.via.join()===roads[road].via.join()):-1,l=ro>=0?A.trip({...o,road:ro},[]):{fail:1};check(o,[],r);
 if(r.fail&&!l.fail)liveOnly.push([a,b,o.m,o.soc,o.end]);
 if(r.fail)continue;
 let evs=[],cur=r;
 for(let n=0;n<6&&!cur.fail;n++){
  const last=cur.items.findLastIndex(i=>i.ev!=null),next=cur.items.slice(last+1),lo=last<0?0:cur.items[last].d,kind=rnd();
  const stop=next.length?pickOne(next):null;
  if(stop&&kind<.5){evs=[...evs.filter((e,k)=>{const i=cur.items.find(x=>x.ev===k);return i&&i.d<=stop.d}),{id:stop.c.id}];downs++}
  else if(stop&&!stop.here&&kind<.8){evs=[...evs.filter((e,k)=>{const i=cur.items.find(x=>x.ev===k);return i&&(i.d<stop.d||i.d===stop.d&&i.down)}),{id:stop.c.id,bat:Math.max(1,Math.min(100,stop.arr+Math.round((rnd()-.65)*30)))}];reads++}
  else{const d=Math.round((lo+rnd()*(cur.D-lo-1))*10)/10;if(!(d>=Math.max(1,lo)&&d<cur.D))continue;evs=[...evs,{d,bat:Math.max(1,Math.round(rnd()*80+5))}];reads++}
  cur=B.trip(o,evs);check(o,evs,cur);
  if(cur.fail){ // whenever a charger is still in reach, it must name one, with the right battery on arrival
   const R=B.routeOf(o.from,o.to,road),gone=new Set(evs.filter(e=>e.bat==null).map(e=>e.id)),c=cur.fail,arr=x=>c.soc-Math.ceil(used(o,R,c.d,x.d,c.x||0,x.x||0,cur.f)-1e-9);
   const can=R.chargers.filter(x=>x.d>c.d&&!gone.has(x.id)&&arr(x)>=3);if(can.length)withNear++;else none++;
   if(!!can.length!==!!cur.near)note('nearest charger missing',JSON.stringify([o.from,o.to,o.m,evs]));
   if(cur.near&&globalThis.EX===undefined){globalThis.EX=1;console.log('example',JSON.stringify({a:o.from,b:o.to,m:o.m,soc:o.soc,end:o.end,ppl:o.ppl,bag:o.bag,start:o.start,road,goal:o.goal,evs}),cur.near.c.name,cur.near.arr)}
   if(cur.near&&(Math.abs(arr(cur.near.c)-cur.near.arr)>1||gone.has(cur.near.c.id)))note('nearest charger wrong',JSON.stringify([o.from,o.to,o.m,evs]))}
 }
}
console.log({trips,plans,stops,downs,reads,fails,seconds:((Date.now()-T0)/1000).toFixed(0)});
console.log('problems:',Object.keys(bad).length?Object.fromEntries(Object.entries(bad).map(([k,v])=>[k,v.length])):'none');for(const k in bad)console.log(k,bad[k].slice(0,3));
console.log('worked on the live site but not in the copy:',liveOnly.length,liveOnly.slice(0,12).map(x=>x.join(' ')));
console.log('could not finish the trip:',withNear+none,'- sent to the nearest charger',withNear,', nothing in reach',none);
