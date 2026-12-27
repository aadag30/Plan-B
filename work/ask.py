# Asks the route service about a list of trips, one question every 1.3 seconds, and draws the answers as a picture (like probe2.py). Used to see which roads leave India.
# usage: python3 ask.py trips.json   (a list of [name, [[lat,lon],...], steps 0/1, more for the address])  -> run/ask.html. After FINISHED: screenshot (png, 500 x 600) -> python3 tools/unclip.py answers.json
import json,sys
L=json.load(open(sys.argv[1]))
js=r'''<!doctype html><meta charset=utf-8><title>Plan B road check</title><style>html,body{margin:0;overflow:hidden}#pp{white-space:pre-wrap;font:12px/1.3 monospace;margin:0;height:50px;overflow:hidden}canvas{display:block}</style><canvas id=pc width=500 height=540></canvas><pre id=pp>working</pre><button id=pn>next page</button><script>
const L=@L@,W=500,H=540,CAP=W*H*3-16;let Z=new Uint8Array(0),pg=0;const pp=document.getElementById('pp'),pc=document.getElementById('pc'),pn=document.getElementById('pn');
const crc=b=>{let c=~0;for(let i=0;i<b.length;i++){c^=b[i];for(let k=0;k<8;k++)c=c&1?c>>>1^0xEDB88320:c>>>1}return ~c>>>0};
const draw=()=>{const part=Z.subarray(pg*CAP,(pg+1)*CAP),h=new DataView(new ArrayBuffer(16)),g=pc.getContext('2d'),I=g.createImageData(W,H);h.setUint32(0,0x504C4E42);h.setUint32(4,part.length);h.setUint16(8,pg);h.setUint16(10,Math.ceil(Z.length/CAP)||1);h.setUint32(12,crc(part));
 const all=new Uint8Array(16+part.length);all.set(new Uint8Array(h.buffer));all.set(part,16);for(let i=0,j=0;i<W*H;i++){I.data[i*4]=all[j++]||0;I.data[i*4+1]=all[j++]||0;I.data[i*4+2]=all[j++]||0;I.data[i*4+3]=255}g.putImageData(I,0,0)};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{const out=[];for(const [n,P,st,more=''] of L){const u='https://routing.openstreetmap.de/routed-car/route/v1/driving/'+P.map(p=>p[1].toFixed(5)+','+p[0].toFixed(5)).join(';')+'?overview='+(st?'full':'simplified')+'&geometries=polyline'+(st?'&steps=true':'')+more;let r={n,P};
 for(let i=0;i<2;i++){try{const j=await(await fetch(u)).json();if(j.code!=='Ok'){r.err=j.code;break}const x=j.routes[0];delete r.err;r.km=x.distance/1000;r.min=x.duration/60;r.s=x.geometry;r.snap=j.waypoints.map(w=>Math.round(w.distance));if(st)r.t=x.legs.flatMap(l=>l.steps).filter(s=>s.distance>0).map(s=>[+(s.distance/1000).toFixed(2),+(s.duration/60).toFixed(1),(s.ref||'')+' '+(s.name||''),s.mode]);break}catch(e){r.err=String(e).slice(0,80);await wait(2500)}}
 out.push(r);pp.textContent=out.length+' of '+L.length+' done';await wait(1300)}
 const s=new Blob([JSON.stringify(out)]).stream().pipeThrough(new CompressionStream('deflate-raw'));Z=new Uint8Array(await new Response(s).arrayBuffer());draw();
 pp.textContent='FINISHED '+out.length+' trips, '+out.filter(r=>r.err).length+' without an answer, '+Z.length+' bytes, page 1 of '+(Math.ceil(Z.length/CAP)||1);pn.onclick=()=>{pg++;draw();pp.textContent='page '+(pg+1)}})();
</script>'''.replace('@L@',json.dumps(L,ensure_ascii=False,separators=(',',':')))
open('run/ask.html','w',encoding='utf8').write(js);print('run/ask.html',len(js),len(L),'trips')
