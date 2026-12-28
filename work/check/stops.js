// ---------- Stops on the way ----------
// MID: the places that the trip on the page goes through, in order: {n: name, min: minutes you stay there, to: the battery you leave with if you charge there, or 0}. a and b: where the trip starts and ends
let MID=null;
const midOf=(a,b)=>!MID?null:MID.a===a&&MID.b===b?MID.l:MID.a===b&&MID.b===a?[...MID.l].reverse():null;
const legsOf=(a,b)=>{const P=[a,...(midOf(a,b)||[]).map(x=>x.n),b];return P.slice(1).map((x,i)=>[P[i],x])},keyOf=(a,b)=>[a,...(midOf(a,b)||[]).map(x=>x.n),b].join('>');
// One road out of a road for each part. The same charger can be on two parts. It's still only one charger
function joinRoads(Rs,l){
 const pts=[],ch=[],left=[],by=[],via=[],rest=[];let d=0,t=0,up=0,toll=0,forest=null,gud=null;
 Rs.forEach((R,i)=>{
  R.pts.forEach((p,j)=>{if(!i||j)pts.push({...p,d:p.d+d,t:p.t+t,up:p.up+up})});
  for(const c of R.chargers)if(!c.real||!ch.some(e=>idOf(e)===idOf(c)))ch.push({...c,d:Math.round((c.d+d)*10)/10});
  left.push(...R.left);by.push(...R.by);via.push(...R.via);toll+=R.toll;if(R.forest)forest??=R.forest.map(x=>x+d);if(R.gud!=null)gud??=R.gud+d;
  d+=R.D;t+=R.time(R.D);up+=R.up(R.D);if(l[i]){rest.push({...l[i],d});via.push(l[i].n)}});
 ch.sort((x,y)=>x.d-y.d).forEach((c,i)=>{if(i&&c.d<=ch[i-1].d)c.d=Math.round((ch[i-1].d+.1)*10)/10});
 for(const c of ch)if(c.real){c.near=ch.filter(y=>y.real&&y.x<=NEARBY&&y.d>c.d&&y.d<=c.d+15).length;c.rel=64+6*Math.min(5,c.near)+(c.check&&!c.check[2]?6:0)-(c.src==='b'?10:0)}
 const f=(k,z)=>{let i=1;while(i<pts.length-1&&pts[i].d<k)i++;const p=pts[i-1],q=pts[i];return p[z]+(q[z]-p[z])*(k-p.d)/(q.d-p.d||1)};
 return {D:d,own:Rs.every(R=>R.own)?1:0,any:Rs.some(R=>R.any)?1:undefined,pts,forest,toll,chargers:ch,gud,left:left.filter((c,i)=>left.findIndex(e=>idOf(e)===idOf(c))===i),via,by:by.filter((x,i)=>by.indexOf(x)===i),rest,time:k=>f(k,'t'),up:k=>f(k,'up')};
}
// The quickest road of each part, and then the same with another road on one of the parts
const JOIN={},joined=(a,b,l)=>{const P=[a,...l.map(x=>x.n),b],sets=P.slice(1).map((x,i)=>legRoads(P[i],x)),key=P.join('>')+JSON.stringify(l),j=JOIN[key];
 if(j&&j.sets.every((s,i)=>s===sets[i]&&s.length===j.n[i]))return j.out;
 let out=[];if(sets.every(s=>s.length)){const first=sets.map(()=>0),list=[first];sets.forEach((s,i)=>s.forEach((_,r)=>{if(r)list.push(first.map((x,k)=>k===i?r:x))}));
  out=list.map(x=>joinRoads(x.map((r,i)=>sets[i][r]),l));out=[out[0],...out.slice(1).sort((p,q)=>p.time(p.D)-q.time(q.D)).slice(0,6)]}
 const old=Object.keys(JOIN);if(old.length>5)delete JOIN[old[0]];JOIN[key]={sets,n:sets.map(s=>s.length),out};return out};
// Where you'd come from if you turned round
const backRoads=o=>MID&&MID.a===o.from&&MID.b===o.to?joined(o.to,o.from,[...MID.l].reverse()):roadsOf(o.to,o.from);
