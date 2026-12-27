# Makes work/run/probe.html: plans the routes in routes.py on the real roads, both ways, with two cars. Prints a short line for each and draws the road data as a picture, so it can be kept
# usage: python3 probe2.py [first] [last]   (numbers in the list)
import json,sys,re
from routes import R,SPOTS
a=int(sys.argv[1]) if len(sys.argv)>1 else 0;z=int(sys.argv[2]) if len(sys.argv)>2 else len(R)
s=open('out/test.html',encoding='utf8').read()
js=r'''<style>body>*{display:none!important}body>#pp,body>#pc{display:block!important}html,body{overflow:hidden}#pp{white-space:pre-wrap;font:12px/1.3 monospace;background:#fff;color:#000;margin:0;height:50px;overflow:hidden}</style><canvas id=pc width=500 height=540></canvas><pre id=pp>working</pre><button id=pn style="display:block!important">next page</button><script>
{const L=@L@,SP=@S@,B=globalThis.planB,o=[],W=500,H=540,CAP=W*H*3-16;let Z=new Uint8Array(0),pg=0;
const crc=b=>{let c=~0;for(let i=0;i<b.length;i++){c^=b[i];for(let k=0;k<8;k++)c=c&1?c>>>1^0xEDB88320:c>>>1}return ~c>>>0};
const draw=()=>{const part=Z.subarray(pg*CAP,(pg+1)*CAP),h=new DataView(new ArrayBuffer(16)),g=pc.getContext('2d'),I=g.createImageData(W,H);h.setUint32(0,0x504C4E42);h.setUint32(4,part.length);h.setUint16(8,pg);h.setUint16(10,Math.ceil(Z.length/CAP)||1);h.setUint32(12,crc(part));
 const all=new Uint8Array(16+part.length);all.set(new Uint8Array(h.buffer));all.set(part,16);for(let i=0,j=0;i<W*H;i++){I.data[i*4]=all[j++]||0;I.data[i*4+1]=all[j++]||0;I.data[i*4+2]=all[j++]||0;I.data[i*4+3]=255}g.putImageData(I,0,0)};
const enc=L=>{let o='',p=[0,0];for(const q of L)for(const i of [0,1]){const w=Math.round(q[i]*1e5);let v=w-p[i];p[i]=w;v=v<0?~(v<<1):v<<1;while(v>=32){o+=String.fromCharCode((32|v&31)+63);v>>=5}o+=String.fromCharCode(v+63)}return o};
// Leaves out points that are within 12 m of the line
const thin=L=>{const k=new Uint8Array(L.length);k[0]=k[L.length-1]=1;const st=[[0,L.length-1]];while(st.length){const [i,j]=st.pop(),a=L[i],b=L[j],c=Math.cos(a[0]*Math.PI/180)*111190,x=(b[1]-a[1])*c,y=(b[0]-a[0])*111190,n=x*x+y*y||1;let m=0,q=-1;for(let t=i+1;t<j;t++){const u=(L[t][1]-a[1])*c,v=(L[t][0]-a[0])*111190,f=Math.min(1,Math.max(0,(u*x+v*y)/n)),e=Math.hypot(u-x*f,v-y*f);if(e>m){m=e;q=t}}if(m>12){k[q]=1;st.push([i,q],[q,j])}}return L.filter((_,i)=>k[i])};
const CARS=[['N','Tata Nexon EV',0],['T','Tata Tiago EV',0]];
window.addEventListener('load',async()=>{for(const n in SP)if(!B.WHERE[n]||!B.STATE[n]){B.SPOT[n]=SP[n];B.STATE[n]??='India'}const RAW={};let calls=0;const f0=window.fetch;window.fetch=(...a)=>{if(String(a[0]).includes('routed-car'))calls++;return f0(...a)};
 for(const [ar,a,mid,b] of L){const head=ar+' '+[a,...mid,b].join('-');try{const t0=Date.now();
  if(mid.length){const g=await B.via(a,b,mid.map(m=>B.SPOT[m]||B.WHERE[m]));B.store(a,b,[await B.cook(g,a,b)])}
  const out=[];for(const [x,y] of [[a,b],[b,a]])for(const [c,m,v] of CARS){const q={from:x,to:y,soc:90,end:20,ppl:2,bag:30,start:420,lim:0,bud:0,spec:B.specOf(m,v,1)};let all,opts;
   if(B.looked(x,y)||mid.length){const r=await B.settle(q);all=r.all}else{all=B.allPlans(q);if(!all.length&&B.wider(x,y)){const r=await B.settle(q);all=r.all}}opts=B.choices(all,0,0);const w=c+(x===a?'>':'<');
   if(opts.length){const p=opts[0],R=B.routeOf(x,y,p.road);q.road=p.road;q.goal=p.goal;const V=B.verdict(q,p.r,opts);out.push(w+V.k+' '+p.n+'st '+p.r.items.map(i=>i.arr+(i.safe?'':'!')).join(',')+' g'+Math.round(B.gaps(R)))}
   else{const V=B.whyNot(q);out.push(w+'NO '+(V.cuts?V.cuts.map(k=>k.km+'km@'+Math.round(k.a.d)).join(','):V.h.slice(13)))}}
  const rs=B.cache[a+'>'+b]||[];o.push(head+' '+(rs.length?rs.map(R=>R.D+'km c'+R.chargers.filter(c=>c.x<=5).length+'/'+(R.ask||[]).length).join('|'):'OWN')+' | '+out.join(' | ')+' '+Math.round((Date.now()-t0)/1000)+'s');
  for(const [x,y] of [[a,b],[b,a]]){const l=B.cache[x+'>'+y];if(l?.[0]?.g)RAW[x+'>'+y]=l.map(R=>x===a?{km:R.g.km,s:enc(thin(R.g.L)),t:R.g.steps.map(s=>[+s[0].toFixed(3),+s[1].toFixed(2),s[2]]),h:R.g.h||null,k:R.g.known}:{k:R.g.known})}
 }catch(e){o.push(head+' ERROR '+(e.stack||e).slice(0,200))}pp.textContent=o.length+' of '+L.length+' done, '+calls+' questions'}
 const text=JSON.stringify({made:new Date().toISOString(),lines:o,raw:RAW}),s=new Blob([text]).stream().pipeThrough(new CompressionStream('deflate-raw'));Z=new Uint8Array(await new Response(s).arrayBuffer());draw();
 pp.textContent='FINISHED '+o.length+' trips, '+calls+' questions, '+Z.length+' bytes, page 1 of '+(Math.ceil(Z.length/CAP)||1);pn.onclick=()=>{pg++;draw();pp.textContent='page '+(pg+1)}})}
</script>'''.replace('@L@',json.dumps(R[a:z],ensure_ascii=False)).replace('@S@',json.dumps(SPOTS,ensure_ascii=False))
i=s.rindex('</body>');s=s[:i]+js+s[i:]
open('run/probe.html','w',encoding='utf8').write(s);print('run/probe.html',len(s),'trips',z-a)
