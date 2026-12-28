// The same for a trip with stops on the way: every part gets its own roads, and the plan is made for all of it together
const lookFor=(a,b)=>legsOf(a,b).filter(([x,y])=>looked(x,y)),findAll=async(a,b)=>{for(const [x,y] of lookFor(a,b))await findRoads(x,y)};
const noWay=(a,b)=>legsOf(a,b).map(([x,y])=>NOWAY[x+'>'+y]).find(Boolean),crosses=(a,b)=>legsOf(a,b).some(([x,y])=>CROSS.has(x+'>'+y));
const widen=(a,b)=>legsOf(a,b).map(([x,y])=>wider(x,y)).some(Boolean),narrow=(a,b)=>legsOf(a,b).map(([x,y])=>back(x,y)).some(Boolean);
async function settleAll(o){
 const a=o.from,b=o.to;if(!midOf(a,b))return settle(o);
 const open=missed,plans=()=>{all=allPlans(o);opts=choices(all,0,0)},ready=async()=>{for(const [x,y] of lookFor(a,b)){await findRoads(x,y);await warm(x,y)}};let all,opts,more=0,tries=0,wide=[],was=0;
 await ready();plans();
 for(let n=0;n<14;n++){
  const w=riskOf(all),ids=new Set(opts.flatMap(p=>p.r.items.flatMap(i=>[i.c,i.back,i.next])).filter(c=>c?.est).map(idOf)),jobs=[];
  for(const [x,y] of lookFor(a,b))for(const R of cache[x+'>'+y]||[]){const l=R.ask.filter(q=>ids.has(q.id));if(w&&more<3)l.push(...spread(R.ask.filter(q=>!ids.has(q.id)),Math.max(0,30-l.length)));if(l.length)jobs.push([x,y,R,l.slice(0,30)])}
  if(w)more++;
  if(jobs.length){try{for(const [,,R,l] of jobs)Object.assign(R.g.known,await measure(R.g,l))}catch{break}for(const [x,y] of lookFor(a,b))again(x,y);plans();continue}
  if(!w||tries++>2)break;
  // Still a stop without a backup, or no plan at all? Then look for other roads on the parts where that is
  const P=legsOf(a,b),top=opts[0],R=roadsOf(a,b)[top?.road||0],ends=[...R.rest.map(x=>x.d),R.D],weak=P.map((_,i)=>!top||top.r.items.some(q=>!q.safe&&q.d<=ends[i]&&q.d>(ends[i-1]||0)));let did=0;
  for(const [i,[x,y]] of P.entries())if(weak[i]){const q={...o,from:x,to:y,soc:i?Math.max(30,R.rest[i-1].to||60):o.soc,end:i<P.length-1?15:o.end};
   try{if(!looked(x,y)){if(wider(x,y)){if(!wide.length)was=w;wide.push([x,y]);await findRoads(x,y);await warm(x,y);did=1}}else if(await safer(x,y,()=>true)||await along(q,1)){await warm(x,y);did=1}}catch{}}
  if(!did)break;plans()}
 // Other roads instead of our own highways, and no better? Then back to those
 if(wide.length&&riskOf(all)>=was){for(const [x,y] of wide)back(x,y);plans()}
 return {all,opts,part:missed>open}}
