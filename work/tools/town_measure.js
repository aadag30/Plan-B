// A charger in or near a town that got an exact spot: measure its special distances again (TURN: driving past the town, HOME: from a part of the city), at the old spot and at the new one, so the two can be compared.
// node tools/town_measure.js ask  -> /tmp/own/legs_qm.json, then ask2.py, open the page, unclip.py data/own_legs_m.json (see PROGRESS.md)
// node tools/town_measure.js rows -> prints old number, measured at the old spot, measured at the new spot
const fs=require('fs'),W=__dirname+'/../',B=require(W+'load.js')(W+'out/test.html',{...new Function(fs.readFileSync(W+'out/chargers.js','utf8')+';return CHARGERS')(),own:[]});
const Q=JSON.parse(fs.readFileSync('/tmp/own/lines_q.json')),A=JSON.parse(fs.readFileSync(W+'data/own_lines.json')),src=fs.readFileSync(W+'base.html','utf8').split('\n');
const {WAYS,TURN}=Function(src.find(l=>l.startsWith('const WAYS=')).split(' // ')[0]+';return {WAYS,TURN}')();
const i0=src.findIndex(l=>l.startsWith('const HOME={')),i1=src.findIndex((l,i)=>i>i0&&l.startsWith('const ZONE='));const HOME=Function(src.slice(i0,i1).join('\n')+';return HOME')();
const site=JSON.parse(fs.readFileSync(W+'data/site.json')),FIX=Object.fromEntries(fs.readFileSync(W+'data/fix_cz.txt','utf8').split('\n').filter(l=>l&&l[0]!=='#').map(l=>l.split(' ')).map(([i,p])=>['c'+i,p.split(',').map(Number)]));
const near=(L,p)=>{let o=1e9,k=0;L.forEach((x,i)=>{const d=B.gap(x,p);if(d<o){o=d;k=i}});return k};
// the point of a road line that is `far` km from the town, in the direction of the end of the line (1) or its start (-1)
const off=(name,town,far,dir)=>{const i=Q.findIndex(q=>q.n===name);if(i<0||!A[i]?.s)throw Error('no line '+name);const L=B.line(A[i].s),at=B.walk(L,A[i].km);let k=near(L,town);const goal=at[k]+far*dir;while(k>0&&k<L.length-1&&(dir>0?at[k]<goal:at[k]>goal))k+=dir;return L[k]};
const C={Bhubaneswar:[20.2961,85.8245],Kolkata:[22.5726,88.3639],Ayodhya:[26.7922,82.1998],Indore:[22.7196,75.8577]};
const ANCH={
 Bhubaneswar:()=>({Brahmapur:off('Visakhapatnam,Brahmapur,Bhubaneswar,Kharagpur,Kolkata',C.Bhubaneswar,50,-1),Kharagpur:off('Visakhapatnam,Brahmapur,Bhubaneswar,Kharagpur,Kolkata',C.Bhubaneswar,60,1),Puri:[19.8135,85.8312]}),
 Kolkata:()=>({Kharagpur:off('Kolkata,Kharagpur,Bhubaneswar,Brahmapur,Visakhapatnam',C.Kolkata,70,1),Durgapur:off('Kolkata,Durgapur,Dhanbad,Dobhi,Varanasi',C.Kolkata,80,1),Malda:off('Kolkata,Malda,Siliguri',C.Kolkata,90,1)}),
 Haridwar:()=>({Roorkee:[29.8543,77.888],Rishikesh:[30.1087,78.2916]}),
 Ayodhya:()=>({Lucknow:off(Q.find(q=>/Lucknow.*,Ayodhya,Gorakhpur/.test(q.n)).n,C.Ayodhya,45,-1),Gorakhpur:off(Q.find(q=>/Lucknow.*,Ayodhya,Gorakhpur/.test(q.n)).n,C.Ayodhya,45,1)}),
 Indore:()=>({Nashik:off('Nashik,Indore,Bhopal',C.Indore,45,-1),Bhopal:off('Nashik,Indore,Bhopal',C.Indore,45,1)})};
const AREA={'Barrackpore, Kolkata':[22.765,88.37],'Behala, Kolkata':[22.498,88.31],'Dum Dum, Kolkata':[22.622,88.42],'Garia, Kolkata':[22.466,88.378],'Howrah, Kolkata':[22.585,88.329],'Jadavpur, Kolkata':[22.4955,88.3709],'New Town, Kolkata':[22.58,88.46],'Park Street, Kolkata':[22.553,88.352],'Salt Lake, Kolkata':[22.58,88.42]};
const ids=(process.argv[4]||'').split(',').filter(Boolean),jobs=[];const add=(id,what,was,a,b,p=FIX[id],o=site[id].p,brg)=>jobs.push({id,what,was,a,b,p,o,brg});
for(const id of ids){if(TURN[id]){const [t,...v]=TURN[id],K=ANCH[t]();WAYS[t].forEach((w,i)=>{const [x,y]=w.split('>');add(id,'past '+t+' '+w,v[i],K[x],K[y])})}
 for(const area in HOME)for(const r in HOME[area])for(const e of HOME[area][r].split(' ')){const [i,km,s,n]=e.split(',');if(i.split('-')[0]!==id)continue;if(!AREA[area])throw Error('no point for '+area);const K=ANCH[area.split(', ')[1]]()[r];add(id,area+' - '+r+' out (km '+km+')',s,AREA[area],K);add(id,area+' - '+r+' home',n,K,AREA[area])}}
// rows on the road itself that the road lines don't reach: id|name|old s or n|from|to[|spot|bearing]
for(const l0 of fs.existsSync('/tmp/own/more_m.json')?JSON.parse(fs.readFileSync('/tmp/own/more_m.json')):[]){const l=l0.map(x=>x??undefined);add(...l)}
const qs=[];for(let i=0;i<jobs.length;i+=11){const part=jobs.slice(i,i+11);qs.push({n:String(qs.length),kind:'legs',p:part.flatMap(j=>[j.a,j.o,j.b,j.a,j.p,j.b,j.a,j.b]),...(part.some(j=>j.brg)?{b:part.flatMap(j=>['','','','',j.brg||'','','','']).join(';')}:{})})}
if(process.argv[2]==='ask'){fs.writeFileSync('/tmp/own/legs_qm.json',JSON.stringify(qs));console.log(jobs.length,'distances in',qs.length,'questions')}
else{const r=JSON.parse(fs.readFileSync(W+'data/own_legs_m.json')).filter(z=>/^\d+$/.test(z.n));jobs.forEach((j,i)=>{const l=r[Math.floor(i/11)]?.l,k=(i%11)*8;if(!l){console.log(j.id,j.what,'NO ANSWER');return}const base=l[k+6],f=x=>(Math.max(-1,(x-base)/1000)).toFixed(1),pos=(a,b)=>((a-b+base)/2000).toFixed(1);
  console.log([j.id,j.what,'was '+j.was,'| old spot '+f(l[k]+l[k+1]),'| exact '+f(l[k+3]+l[k+4]),'| base '+(base/1000).toFixed(1),'| at '+pos(l[k],l[k+1])+' -> '+pos(l[k+3],l[k+4]),'snap '+(r[Math.floor(i/11)].snap?.[k+4]??'?')].join(' '))})}
