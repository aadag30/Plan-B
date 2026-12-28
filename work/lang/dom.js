// ---------- Putting the translation on the page ----------
const INL=new Set(['B','I','A','SPAN','SMALL','BR','U','EM','STRONG']),SKIP=new Set(['SCRIPT','STYLE','INPUT','TEXTAREA','CANVAS','NOSCRIPT']),ATTR=['placeholder','aria-label','title','label'];
const leaf=e=>{for(const c of e.children)if(!INL.has(c.tagName)||c.hidden||!leaf(c))return false;return true};
const keyOfNode=(e,tags)=>[...e.childNodes].map(c=>c.nodeType===3?c.data.replace(/</g,'\u2039'):c.nodeType===1?(tags.push(c),(n=>`<${n}>`+keyOfNode(c,tags)+`</${n}>`)(tags.length)):'').join('');
// Puts the translation in, and keeps the links and buttons that were there
const put=(e,s,tags)=>{const f=document.createDocumentFragment(),stack=[f];for(const c of tags)c.textContent='';for(const p of s.split(/(<\/?\d+>)/)){const m=p.match(/^<(\/?)(\d+)>$/);if(!m){if(p)stack.at(-1).append(p)}else if(m[1])stack.pop();else{const c=tags[m[2]-1];stack.at(-1).append(c);stack.push(c)}}e.textContent='';e.append(f)};
const tell=e=>{if(e.nodeType===3){const s=say(e.data)[0];if(s!==e.data)e.data=s;return}
 if(e.nodeType!==1||e.id==='talk')return;
 for(const a of ATTR){const v=e.getAttribute(a);if(v){const s=say(v)[0];if(s!==v)e.setAttribute(a,s)}}
 if(SKIP.has(e.tagName))return;if(e.tagName==='OPTION'&&!e.hasAttribute('value'))e.value=e.text;
 if(leaf(e)){const tags=[],k=keyOfNode(e,tags),s=say(k)[0];if(s!==k&&s!==k.replace(/\s+/g,' '))put(e,s,tags);return}
 for(const c of [...e.childNodes])tell(c)};
const watch=new MutationObserver(l=>{const s=new Set();for(const m of l){let e=m.target.nodeType===1?m.target:m.target.parentElement;while(e&&INL.has(e.tagName)&&e.parentElement)e=e.parentElement;if(e)s.add(e)}
 for(const e of s)if(e.isConnected&&![...s].some(p=>p!==e&&p.contains(e)))tell(e);watch.takeRecords()});
let shown=0;
globalThis.sayIt=x=>say(x)[0];
globalThis.sayPage=()=>{tell(document.body);const h=document.documentElement;h.lang=LANG.code;h.classList.remove('wait');document.title=say(document.title)[0];const b=document.getElementById('talk');if(b){b.textContent='English';b.lang='en'}
 if(!shown++)watch.observe(document.body,{childList:true,characterData:true,subtree:true,attributes:true,attributeFilter:ATTR})};
// While the page loads it stays hidden until the words are in, so it doesn't jump from English to the other language
if(document.readyState==='loading'){document.documentElement.classList.add('wait');document.addEventListener('DOMContentLoaded',()=>shown||sayPage());setTimeout(()=>shown||sayPage(),4000)}
