// ---------- Other languages ----------
// The page writes itself in English. In another language, every sentence that appears on it is looked up in that language's list and replaced. A sentence that isn't on the list stays in English.
// LANG.list: [English, translation]. In the English one, {n} is a number, {t} a clock time, {d} a length of time, {m} an amount of money, {l} a list with "and", {x} any other text. {0}, {1}... in the translation are these, in order. <1>...</1> is the first link or bold part, and so on
const INL=new Set(['B','I','A','SPAN','SMALL','BR','U','EM','STRONG']),SKIP=new Set(['SCRIPT','STYLE','INPUT','TEXTAREA','CANVAS','NOSCRIPT']);
const leaf=e=>{for(const c of e.children)if(!INL.has(c.tagName)||c.hidden||!leaf(c))return false;return true};
const keyOfNode=(e,tags)=>[...e.childNodes].map(c=>c.nodeType===3?c.data:c.nodeType===1?(tags.push(c),`<${tags.length}>`+(k=>keyOfNode(c,tags)+`</${k}>`)(tags.length)):'').join('');
const TYPES={n:'(-?[\\d,.]*\\d)',t:'(\\d+:\\d\\d [ap]m(?: next day| on day \\d+)?)',d:'(\\d+ h \\d+ min|\\d+ min(?:utes)?|\\d+ hours?)',m:'((?:about )?₹[\\d,.]*\\d)',l:'(.+?)',x:'(.+?)'};
let EXACT=new Map(),RULES=[],LANG=null;
const learn=L=>{LANG=L;EXACT=new Map();RULES=[];for(const [a,b] of L.list){if(!/\{[ntdmlx]\}/.test(a)){EXACT.set(a,b);continue}const kinds=[],r=a.replace(/[.*+?^$()|[\]\\]/g,'\\$&').replace(/\{([ntdmlx])\}/g,(_,k)=>(kinds.push(k),TYPES[k]));RULES.push([RegExp('^'+r+'$'),b,kinds,a.length])}RULES.sort((p,q)=>q[3]-p[3])};
const sayIn=k=>{const s=k.replace(/\s+/g,' ').trim();if(!s||!/[A-Za-z]/.test(s))return null;const x=EXACT.get(s);if(x!=null)return x;
 for(const [r,b,kinds] of RULES){const m=s.match(r);if(m)return b.replace(/\{(\d)\}/g,(_,i)=>{const v=m[+i+1];return kinds[i]==='t'?LANG.time(v):kinds[i]==='d'?LANG.span(v):kinds[i]==='m'?LANG.money(v):kinds[i]==='l'?LANG.and(v):v})}return null};
// Puts the translation in, and keeps the links and buttons that were there
const put=(e,s,tags)=>{const f=document.createDocumentFragment(),stack=[f];for(const p of s.split(/(<\/?\d+>)/)){const m=p.match(/^<(\/?)(\d+)>$/);if(!m){if(p)stack.at(-1).append(p)}else if(m[1])stack.pop();else{const c=tags[m[2]-1];if(!c)continue;c.textContent='';stack.at(-1).append(c);stack.push(c)}}e.textContent='';e.append(f)};
const ATTR=['placeholder','aria-label','title','label'];
const tell2=e=>{if(e.nodeType===3){const s=sayIn(e.data);if(s!=null){const l=e.data.match(/^\s*/)[0],r=e.data.match(/\s*$/)[0];e.data=l+s+r}return}
 if(e.nodeType!==1||SKIP.has(e.tagName)){if(e.nodeType===1)for(const a of ATTR){const v=e.getAttribute(a),s=v&&sayIn(v);if(s!=null)e.setAttribute(a,s)}return}
 for(const a of ATTR){const v=e.getAttribute(a),s=v&&sayIn(v);if(s!=null)e.setAttribute(a,s)}
 if(leaf(e)){const tags=[],s=sayIn(keyOfNode(e,tags));if(s!=null){put(e,s,tags);return}}
 for(const c of [...e.childNodes])tell2(c)};
