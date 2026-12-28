// ---------- Check before you leave ----------
// What the driver found out before leaving, by charger id: ['ok' or 'down', the day, 1, its name, the trip it was for, 1 if that trip already used looked-up roads, the time, the kind of plan]. It only stays in this tab
const MINE={},checkOf=id=>MINE[id]||CHECKS[id];
const downs=()=>Object.keys(MINE).filter(id=>MINE[id][0]==='down').sort().join();
// A charger that's down is left out of every road, as a stop and as a backup, so the roads are built again. The distances we measured stay.
// OFFS: the trips where other roads turned out no better, for each set of marks. A new mark can change that, and taking it back brings the old answer back
const OFFS={},fresh=(was,now)=>{for(const k in OWN)delete OWN[k];for(const k in cache)if(cache[k][0]?.g){const [a,b]=k.split('>');again(a,b);cache[k].tried=0}else delete cache[k];
 if(!WIDE.off||WIDE.off.clear){OFFS[was]=WIDE.off;WIDE.off=new Set(OFFS[now])}};
const mark=(id,v,...more)=>{const was=downs();if(v)MINE[id]=[v,...more];else delete MINE[id];const now=downs();if(was!==now)fresh(was,now)};
