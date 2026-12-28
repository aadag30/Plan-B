// ---------- What drivers say about a charger ----------
// DB: the address of our free database (Google Firebase). It holds one line for each phone and charger: the charger's code and a random number, then 'ok', 'down' or 'no' (taken back) and the time. No name, no car, no trip. The random number is a new one for each charger, so nobody can see that two lines came from the same phone.
// WORD: the answers of the last 60 days, by charger, the newest first. MYWORD: what this phone said: [its random number for this charger, the answer, the time, 1 if it still has to be sent]
const DB='@DB@',WORDDAYS=60,WORD={},MYWORD={};
try{Object.assign(MYWORD,JSON.parse(localStorage.getItem('plan-b-word')||'{}'))}catch{}
const wordKeep=()=>{try{localStorage.setItem('plan-b-word',JSON.stringify(MYWORD))}catch{}};
const wordAsk=async(u,x={})=>{const c=new AbortController(),k=setTimeout(()=>c.abort(),9000);try{const r=await fetch(DB+u,{...x,signal:c.signal});if(!r.ok)throw Object.assign(Error(r.status),{no:r.status>399&&r.status<500});return await r.json()}finally{clearTimeout(k)}};
// What couldn't be sent stays on the phone, and goes out when there's a signal again
let wordBusy=0,wordAt=0;
const wordSend=async()=>{if(!DB||wordBusy)return;wordBusy=1;try{for(const id in MYWORD){const m=MYWORD[id];while(m[3]){const v=m[1];try{await wordAsk(`/r/${id}_${m[0]}.json`,{method:'PUT',body:JSON.stringify({v:v||'no',t:{'.sv':'timestamp'}})})}catch(e){if(!e.no)throw e}if(m[1]===v)m[3]=0}}}catch{}wordBusy=0;wordKeep()};
const wordSay=(id,v)=>{const m=MYWORD[id]??=[[...crypto.getRandomValues(new Uint8Array(8))].map(x=>x.toString(16).padStart(2,'0')).join('')];m[1]=v;m[2]=Date.now();m[3]=1;wordKeep();return wordSend()};
const wordGet=async()=>{if(!DB||Date.now()-wordAt<3e5)return false;wordAt=Date.now();try{const j=await wordAsk(`/r.json?orderBy=%22t%22&startAt=${Date.now()-WORDDAYS*864e5}&limitToLast=5000`)||{};for(const k in WORD)delete WORD[k];
 for(const k in j){const [id,who]=k.split('_'),x=j[k];if(x&&(x.v==='ok'||x.v==='down')&&x.t>0&&MYWORD[id]?.[0]!==who)(WORD[id]??=[]).push([x.v,x.t])}
 for(const k in WORD)WORD[k].sort((p,q)=>q[1]-p[1]);return true}catch{wordAt=0;return false}};
const wordDay=t=>{const d=Math.round((new Date().setHours(0,0,0,0)-new Date(t).setHours(0,0,0,0))/864e5);return d<1?'today':d===1?'yesterday':d<15?d+' days ago':'on '+new Date(t).toLocaleDateString('en-GB',{day:'numeric',month:'long'})};
const wordLine=id=>{if(!DB)return '';const l=WORD[id]||[],m=MYWORD[id],mine=m?.[1]&&Date.now()-m[2]<WORDDAYS*864e5,n=l.length,ok=l.filter(x=>x[0]==='ok').length;
 return (mine?`<p class="word ${m[1]}">You said it ${m[1]==='ok'?'worked':'was down'} ${wordDay(m[2])}. ${m[3]?"Other drivers will see that when you have a signal.":'Other drivers can see that.'}</p>`:'')+
 (n?`<p class="word ${l[0][0]}">${l[0][0]==='ok'?'✓ It worked for a driver':'✕ A driver said it was down'} ${wordDay(l[0][1])}.${n>1?` It worked for ${ok} of ${n} drivers in the last ${WORDDAYS} days.`:''}</p>`:'')};
addEventListener('online',()=>wordSend());
