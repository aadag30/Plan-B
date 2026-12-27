// Shows the line of chargers that chain() finds for the listed routes (or the ones that match the words)
const B=require('./load.js')(process.argv[2]),want=process.argv[3]||'';
const {execSync}=require('child_process'),[R,SP]=JSON.parse(execSync('python3 -c "import json;from routes import R,SPOTS;print(json.dumps([R,SPOTS]))"').toString());
for(const n in SP)if(!B.WHERE[n]||!B.STATE[n]){B.SPOT[n]=SP[n];B.STATE[n]??='India'}
let ms=0,n=0;
for(const [ar,a,mid,b] of R){if(want&&!(a+' '+b).includes(want))continue;for(const [c,m,v] of [['N','Tata Nexon EV',0],['T','Tata Tiago EV',0]])for(const calm of [0,1]){const o={from:a,to:b,soc:90,end:20,ppl:2,bag:30,spec:B.specOf(m,v,1)},t=Date.now(),l=B.chain(o,calm);ms+=Date.now()-t;n++;
 let km=0,p=B.SPOT[a]||B.WHERE[a];for(const x of [...l.map(x=>x.p),B.SPOT[b]||B.WHERE[b]]){km+=B.gap(p,x);p=x}
 if(c==='T'||want)console.log(c+(calm?' calm':''),a,b,'straight',Math.round(B.gap(B.SPOT[a]||B.WHERE[a],B.SPOT[b]||B.WHERE[b])),'chain',l.length?Math.round(km):'none',want?l.map(x=>x.id+' '+x.p.map(v=>v.toFixed(2))).join(' | '):l.length+' chargers')}}
console.log('average',Math.round(ms/n),'ms')
