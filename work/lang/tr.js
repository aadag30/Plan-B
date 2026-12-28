// ---------- Other languages ----------
// The page writes itself in English. In another language, every sentence that appears on it is looked up in that language's list and replaced. A sentence that isn't on the list stays in English.
// LANG.list: [English, translation]. In the English one {n} is a number, {o} a number that says which one, {t} a clock time, {d} a length of time, {m} an amount of money, {w} a day, {k} how far ahead, {l} a list with "and", {p} the name of a place, {x} any other text. {0}, {1}... in the translation are these, in order. <1>...</1> is the first link or bold part, and so on
const TYPES={n:'(-?[\\d,.]*\\d)',o:'(\\d+)',t:'(\\d+:\\d\\d [ap]m(?: next day| on day \\d+)?)',d:'(\\d+ h \\d+ min|\\d+ min(?:utes)?|\\d+ hours?)',m:'((?:about )?₹[\\d,.]*\\d)',w:'(today|yesterday|\\d+ days ago|on \\d+ [A-Z][a-z]+)',k:'((?:less than 1|[\\d,.]+) km ahead)',l:'(.+?)',p:'((?:[A-Z0-9(][^ ]*|and|of)(?: (?:[A-Z0-9(][^ ]*|and|of))*?)',x:'(.+?)'};
const HOW={o:'nth',t:'time',d:'span',m:'money',w:'when',k:'ahead',l:'and',x:'any'};
let EXACT=new Map(),RULES=new Map(),DONE=new Map(),LANG=null;
const learn=L=>{LANG=L;EXACT=new Map();RULES=new Map();DONE=new Map();
 for(const [a,b] of L.list){if(!/\{[a-z]\}/.test(a)){EXACT.set(a,b);continue}
  const kinds=[],r=a.replace(/[.*+?^$()|[\]\\]/g,'\\$&').replace(/\{([a-z])\}/g,(_,k)=>(kinds.push(k),TYPES[k])),k=a[0]==='{'?'':a[0];if(!RULES.has(k))RULES.set(k,[]);RULES.get(k).push([RegExp('^'+r+'$'),b,kinds,a.replace(/\{[a-z]\}/g,'').length])}
 for(const l of RULES.values())l.sort((p,q)=>q[3]-p[3])};
const letters=s=>(s.replace(/<\/?\d+>/g,'').match(/[A-Za-z]/g)||[]).length;
// One sentence, or null if it isn't on the list
const one=s=>{const x=EXACT.get(s);if(x!=null)return x;
 for(const k of [s[0],''])for(const [r,b,kinds] of RULES.get(k)||[]){const m=s.match(r);if(m&&m.slice(1).every((v,i)=>kinds[i]==='l'?bal(v):!v.includes('<')))return b.replace(/\{(\d)\}/g,(_,i)=>{const v=m[+i+1],h=HOW[kinds[i]];return h?LANG[h](v):v})}
 const l=s.split(', ');return l.length>1&&l.every(x=>EXACT.has(x))?l.map(x=>EXACT.get(x)).join(', '):null};
const bal=v=>{const st=[];for(const m of v.matchAll(/<(\/?)(\d+)>/g))if(!m[1])st.push(m[2]);else if(st.pop()!==m[2])return false;return !st.length};
// The links and bold parts of a piece are counted from 1, whatever their place in the paragraph
const count=s=>{const ids=[];return [s.replace(/<(\/?)(\d+)>/g,(_,c,i)=>{let k=ids.indexOf(i);if(k<0)k=ids.push(i)-1;return `<${c}${k+1}>`}),t=>t.replace(/<(\/?)(\d+)>/g,(_,c,i)=>`<${c}${ids[i-1]}>`)]};
// A whole paragraph: cut into sentences so that as little as possible stays in English
const say=k=>{const s=k.replace(/\s+/g,' ');if(!letters(s))return [k,0];const d=DONE.get(s);if(d)return d;const r=cut(s);if(DONE.size>4000)DONE.clear();DONE.set(s,r);return r};
const cut=s=>{
 const a=s.match(/^ */)[0],z=s.length>a.length?s.match(/ *$/)[0]:'',t=s.slice(a.length,s.length-z.length),[p,back]=count(t),w=one(p);
 const m=p.match(/^<1>(.*)<\/1>$/),inside=w==null&&m&&bal(m[1])?say(m[1]):null;
 // where a sentence can end: after . ? ! … : ; or at the edge of a link or bold part, but not inside one
 const at=[0];let depth=0;for(let i=0;i<p.length;i++){const g=p.slice(i).match(/^<(\/?)\d+>/);if(g){if(!g[1]){if(!depth&&i&&at.at(-1)!==i)at.push(i);depth++}else depth--;i+=g[0].length-1;if(!depth&&i+1<p.length)at.push(p[i+1]===' '?i+2:i+1);continue}if(!depth&&/[.?!…:;।]/.test(p[i])&&p[i+1]===' ')at.push(i+2)}
 if(EXACT.has(p))return [a+back(w)+z,0];
 let best=w!=null?[w,0,1]:inside?['<1>'+inside[0]+'</1>',inside[1],1]:[p,letters(p),0];
 if(at.length>1&&at.length<40){at.push(p.length);const n=at.length,F=Array(n);F[n-1]=['',0,0];
  for(let i=n-2;i>=0;i--)for(let j=i+1;j<n;j++){const q=p.slice(at[i],at[j]);if(!i&&j===n-1||!bal(q))continue;const e=q.match(/ *$/)[0],[c,b2]=count(q.slice(0,q.length-e.length));let v=one(c),r=0;
    if(v==null){const g=c.match(/^<1>(.*)<\/1>$/);if(g&&bal(g[1])){const y=say(g[1]);v='<1>'+y[0]+'</1>';r=y[1]}else if(j===i+1){v=c;r=letters(c)}else continue}
    const f=[b2(v)+e+F[j][0],r+F[j][1],(EXACT.has(c)?j-i:1)+F[j][2]];if(!F[i]||f[1]<F[i][1]||f[1]===F[i][1]&&f[2]>F[i][2])F[i]=f}
  if(F[0]&&(F[0][1]<best[1]||F[0][1]===best[1]&&F[0][2]>best[2]))best=F[0]}
 return [a+back(best[0])+z,best[1]]};
