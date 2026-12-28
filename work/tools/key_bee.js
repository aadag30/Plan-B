// The chargers of the government's list that matter most on our own 35 highways: they stand in a stretch of 80 km or more where no other list has a charger you can reach with up to 12 extra km.
// usage: node tools/key_bee.js out/index.html [80] [json]   One line each: id, road, direction, stretch, spot
const B=require('../load.js')(process.argv[2]),min=+process.argv[3]||80,out={};
for(const k in B.REALROADS){const b=B.REALROADS[k],l=B.ROADS.find(r=>r[0]+'>'+r[1]===k)[2];
 for(const dir of ['s','n']){const on=B.REAL.filter(c=>c.km>=b&&c.km<b+l&&c[dir]<=12),other=[b,...on.filter(c=>c.src!=='b').map(c=>c.km),b+l].sort((x,y)=>x-y);
  for(const c of on)if(c.src==='b'){let i=1;while(i<other.length-1&&other[i]<c.km)i++;const gap=other[i]-other[i-1];if(gap<min)continue;const id=c.id.split('-')[0],o=out[id]??={id,name:c.name,area:c.area,co:c.co,p:c.p||c.q.split(',').map(Number),on:[]};o.on.push([k,dir==='s'?'':'back',Math.round(gap),Math.round(c.km-b),c.s,c.n])}}}
const L=Object.values(out).sort((a,b)=>Math.max(...b.on.map(x=>x[2]))-Math.max(...a.on.map(x=>x[2])));
if(process.argv[4]==='json')console.log(JSON.stringify(L));else{console.log(L.length+' chargers');for(const o of L)console.log(o.id,o.name,'|',o.area,'|',o.p.join(','),'|',o.on.map(x=>x[0]+(x[1]?' (back)':'')+' '+x[2]+' km, at '+x[3]).join('; '))}
