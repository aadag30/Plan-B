// ---------- Share or save a trip, and the way back ----------
// A trip as a link. It's all behind the #, a part that browsers don't send to any website. A place that was typed goes in with its spot on the map
const spotText=n=>SPOT[n]?`${/^My location/.test(n)?'A place near '+nearTo({n,p:SPOT[n],s:STATE[n]}).n:n}@${SPOT[n].map(x=>+x.toFixed(5))}@${/^(Your|Where)/.test(STATE[n]||'')?'':STATE[n]||''}`:n;
const tripLink=keepNow=>{const q=new URLSearchParams(),c=$('car').value;q.set('from',spotText(o.from));q.set('to',spotText(o.to));for(const m of o.mid)q.append('stop',[spotText(m.n),m.min,m.to].join('*'));
 q.set('car',c);q.set('ver',MODELS[c]?.[o.ver]?.[0]||'');for(const i of ['age','soc','end','ppl','bag'])q.set(i,$(i).value);
 let d=$('dep').value;if(d==='now'&&!keepNow){const h=[...$('dep').options].map(x=>x.value).filter(x=>x.includes(':')),m=x=>+x.slice(0,2)*60+ +x.slice(3),far=x=>{const y=Math.abs(m(x)-o.start);return Math.min(y,1440-y)};d=h.reduce((a,b)=>far(b)<far(a)?b:a)}q.set('dep',d);
 if(lim)q.set('lim',lim);if(bud)q.set('bud',bud);const t=opts[chosen]?.tags[0];if(t&&t!=='Recommended')q.set('plan',t);const x=outs().map(([id])=>id);if(x.length)q.set('out',x.join());return q.toString()};
// Back from a link to a trip. It can come from anyone, so only what we know gets in, and names lose every sign that could be code
const readLink=h=>{let q;try{q=new URLSearchParams(h.replace(/^#/,''))}catch{return}
 const spot=t=>{const [n,p,s]=(t||'').split('@');if(p==null)return PART[n]||STATE[n]&&!SPOT[n]?n:'';const [a,b]=p.split(',').map(Number),m=clean(n).slice(0,120);return m&&a>6&&a<37.5&&b>68&&b<97.5?addSpot({n:m,s:clean(s).slice(0,40),p:[a,b]}):''};
 const from=spot(q.get('from')),to=spot(q.get('to')),car=q.get('car')||'';if(!from||!to||!MODELS[car])return;
 const v={car,ver:String(Math.max(0,MODELS[car].findIndex(x=>x[0]===q.get('ver'))))},put=(i,n)=>{v[i]=PART[n]?PART[n].city:n;v[i+'A']=PART[n]?.area||''};put('from',from);put('to',to);
 for(const i of ['age','soc','end','ppl','bag','dep','lim','bud']){const x=q.get(i);if(x!=null&&/^[\d:.]+$|^now$/.test(x))v[i]=x}
 q.getAll('stop').slice(0,MIDS.length).forEach((t,i)=>{const [n,min,to]=t.split('*'),x=spot(n);if(x){put(MIDS[i],x);v[MIDS[i]+'S']=min;v[MIDS[i]+'C']=to}});
 for(const id of (q.get('out')||'').split(',').slice(0,40)){const c=/^\w+$/.test(id)&&(REAL.find(c=>idOf(c)===id)||EXTRA.find(c=>c.id===id));if(c)MINE[id]=['down',day(),1,c.name,from+'>'+to,0,Date.now(),'']}
 return {v,tag:clean(q.get('plan')||'')}};
// hello: a line above the plan, until the driver changes something
let hello='';const greet=()=>{if(hello&&!evs.length&&!$('msg').innerHTML&&!$('out').hidden){$('msg').className='ok';$('msg').innerHTML=`<p>${hello}</p>`}};
const openTrip=(h,text)=>{for(const id in MINE)delete MINE[id];for(const k in cache)delete cache[k];for(const k in OWN)delete OWN[k];const d=readLink(h);if(!d)return false;hello=text;evs=[];later=cut=null;readAt=land='';chosen=0;for(const i of MIDS)if(d.v[i]==null)d.v[i]=d.v[i+'A']='';lim=bud=0;keep=d.tag;start(d);greet();return true};
const tripName=()=>{const n=x=>short(PART[x]?x:cityOf(x));return `${n(o.from)} to ${n(o.to)}`},tripSum=()=>{const n=last.items.filter(i=>i.c&&!i.down&&!i.bat).length;return `${last.D.toLocaleString('en-IN')} km, ${n?n+` charging stop${n>1?'s':''}`:'no charging stops'}, ${hm(last.t)}`};
const tripText=()=>{const st=last.items.filter(i=>i.c&&!i.down&&!i.bat),all=[...st.map(i=>({d:i.d,t:`${i.c.name}: arrive ${clock(i.at)} with ${i.arr}%, charge to ${i.dep}%`})),...last.stays.map(s=>({d:s.d,t:`Stop in ${short(s.n)}: arrive ${clock(s.at)}${s.min?', leave '+clock(s.at+s.min):''}`}))].sort((a,b)=>a.d-b.d);
 return [`${tripName()} in a ${$('car').value}: ${tripSum()}.`,`Leave ${clock(0)} with ${o.soc}%.`,...all.map((x,i)=>`${i+1}. ${x.t}`),`Arrive ${clock(last.t)} with ${last.arr}%.`].join('\n')};
// Trips saved on this phone: [the link, name, car and length, day]
const SAVED='plan-b-saved',savedList=()=>{try{const l=JSON.parse(localStorage.getItem(SAVED)||'[]');return Array.isArray(l)?l.filter(x=>Array.isArray(x)&&typeof x[0]==='string'):[]}catch{return []}},putSaved=l=>{try{localStorage.setItem(SAVED,JSON.stringify(l));return true}catch{return false}};
const isSaved=()=>last&&!last.fail&&savedList().some(x=>x[0]===tripLink(1));
const showSaved=()=>{const l=savedList();$('saved').hidden=!l.length;$('savedN').textContent=`Your saved trips (${l.length})`;$('savedL').innerHTML=l.map((x,i)=>`<li><button type="button" data-open="${i}"><b>${clean(x[1])}</b><span>${clean(x[2])}</span></button><button type="button" class="x" data-drop="${i}" aria-label="Remove ${clean(x[1])}">Remove</button></li>`).join('')};
const showKeep=()=>{const on=isSaved();$('save').textContent=on?'✓ Saved':'Save this trip';$('save').setAttribute('aria-pressed',on);$('wayBack').textContent=`Plan the way back`;$('linkNote').textContent=[o.from,o.to,...o.mid.map(m=>m.n)].some(n=>SPOT[n])?'The link shows the exact places you typed, so only send it to people you trust.':''};
const keepSay=t=>{$('keepNote').innerHTML=t};
const swap=()=>{const get=i=>[$(i).value,$(i+'A').value],put=(i,[n,a])=>{$(i).value=n;$(i+'Q').value=n;setPart(i,a||'')},f=get('from'),t=get('to'),on=MIDS.filter(i=>$(i).value),m=on.map(i=>[get(i),$(i+'S').value,$(i+'C').value]).reverse();put('from',t);put('to',f);on.forEach((i,k)=>{put(i,m[k][0]);$(i+'S').value=m[k][1];$(i+'C').value=m[k][2]});evs=[];later=cut=null;keep=readAt=land='';chosen=0};
document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;
 if(b.id==='share'){keepSay('');const u=location.href.split(/[?#]/)[0]+'#'+tripLink(),text=tripText();
  if(navigator.share)try{await navigator.share({title:'Plan B: '+tripName(),text,url:u});return}catch(x){if(x.name==='AbortError')return}
  try{await navigator.clipboard.writeText(text+'\n'+u);keepSay('Copied. Paste it into a message.')}catch{keepSay(`Copy this link:<input id="linkBox" readonly aria-label="Link to this trip">`);$('linkBox').value=u;$('linkBox').select()}}
 else if(b.id==='save'){const h=tripLink(1),l=savedList(),was=l.length,rest=l.filter(x=>x[0]!==h),on=rest.length<was;if(!on)rest.unshift([h,tripName()+(o.mid.length?' with '+(o.mid.length>1?o.mid.length+' stops on the way':'a stop in '+short(cityOf(o.mid[0].n))):''),`${$('car').value}, ${tripSum()}`,day()]);
  keepSay(!putSaved(rest.slice(0,40))?"This browser doesn't let us save anything.":on?'Removed from your saved trips.':'Saved on this phone. You\'ll find it at the top of the page.'+(/iP(hone|ad|od)/.test(navigator.userAgent)&&!navigator.standalone?' Safari may delete it if you don\'t open Plan B for a week, so also send yourself the link.':''));showSaved();showKeep()}
 else if(b.id==='wayBack'||b.id==='swap'){hello=b.id==='wayBack'?`This is the way back, starting with ${$('soc').value}% battery. If you'll have less, change that above.`:'';swap();go();greet();if(b.id==='wayBack'){const x=$('out').hidden?$('msg'):$('msg').innerHTML?$('msg'):$('out');x.scrollIntoView({block:'start'})}}
 else if(b.dataset.open){const x=savedList()[+b.dataset.open];if(x&&openTrip(x[0],''))($('out').hidden?$('msg'):$('out')).scrollIntoView({block:'start'})}
 else if(b.dataset.drop){const l=savedList();l.splice(+b.dataset.drop,1);putSaved(l);showSaved();if(last&&!last.fail)showKeep()}
 else if(b.id==='addMid'){const i=MIDS.find(i=>$(i+'B').hidden);if(i){$(i+'B').hidden=false;showMids();$(i+'Q').focus()}}
 else if(b.dataset.mid){const i=b.dataset.mid,had=$(i).value;
  // The ones after it move up
  const k=MIDS.indexOf(i);for(let j=k;j<MIDS.length;j++){const a=MIDS[j],n=MIDS[j+1],on=n&&!$(n+'B').hidden;$(a).value=on?$(n).value:'';$(a+'Q').value=$(a).value;setPart(a,on?$(n+'A').value:'');$(a+'S').value=on?$(n+'S').value:'60';$(a+'C').value=on?$(n+'C').value:'0';$(a+'B').hidden=!on;if(!on)break}
  showMids();$('addMid').focus();if(had){evs=[];later=cut=null;keep=readAt=land=hello='';chosen=0;go()}}});
addEventListener('hashchange',()=>{if(location.hash.includes('from=')&&openTrip(location.hash,'Someone shared this trip with you. Change anything you like above.'))history.replaceState(null,'',location.pathname+location.search)});
const showMids=()=>{const n=MIDS.filter(i=>!$(i+'B').hidden).length;$('addMid').hidden=n===MIDS.length;$('addMid').textContent=n?'+ Add another stop':'+ Add a stop on the way'};
