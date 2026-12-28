// Which sentences of a file stay in English? usage: node check.js seen.txt [names.txt]
const fs=require('fs'),D=__dirname+'/',rd=f=>fs.readFileSync(D+f,'utf8');
const list=rd('hi.txt').trim().split('\n').map(l=>l.split('\t'));let bad=0;const err=m=>{bad++;console.log('LIST: '+m)};
const seen=new Set();for(const [a,b,c] of list){if(!b||c)err('not two parts: '+a);if(seen.has(a))err('twice: '+a);seen.add(a);
 const n=(a.match(/\{[a-z]\}/g)||[]).length,u=new Set([...b.matchAll(/\{(\d)\}/g)].map(m=>+m[1]));for(let i=0;i<n;i++)if(!u.has(i)&&!/^\{x\}$/.test(a))err(`{${i}} is missing in: ${a}`);for(const i of u)if(i>=n)err(`{${i}} is too much in: ${a}`);
 const g=s=>(s.match(/<\/?\d+>/g)||[]).sort().join('');if(g(a)!==g(b))err('other links: '+a)}
eval(rd('tr.js')+rd('hi.js').replace('@LIST@',()=>JSON.stringify(list))+';globalThis.say=say');
if(process.argv[2]){const L=[...new Set(fs.readFileSync(process.argv[2],'utf8').split('\n'))].filter(Boolean),out=[];for(const l of L){const [t,n]=say(l);if(n)out.push([t,l])}
 console.log(L.length,'sentences,',out.length,'with English left');fs.writeFileSync('/tmp/left.txt',out.map(x=>x[0]).join('\n'));fs.writeFileSync('/tmp/hi_all.txt',L.map(l=>say(l)[0]+'\t'+l).join('\n'))}
process.exit(bad?1:0);
