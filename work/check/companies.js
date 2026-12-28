// ---------- Charging companies ----------
// CO: the ones that the driver wants to use. '' = all of them, 'only:A|B' or 'not:A|B'. The small ones count together as "Others"
const COMPANIES=['BPCL','HP','Jio-bp','Tata Power','Indian Oil','ChargeZone','ChargeMOD','Statiq','GO EC','Zeon','EESL','GLIDA','MSEDCL','Shell Recharge','Relux'];
let CO='',coSet=new Set(),coMode='';const coKey=c=>{const k=(c.co||'').split(' and ')[0];return COMPANIES.includes(k)?k:'Others'};
const coOk=c=>!CO||c.real===undefined&&!c.co&&!c.src||(coMode==='only')===coSet.has(coKey(c));
const setCo=v=>{const was=downs(),[m,l]=(v||'').split(':'),x=(l||'').split('|').filter(k=>k==='Others'||COMPANIES.includes(k));coMode=m==='only'||m==='not'?m:'';if(!coMode||coMode==='not'&&!x.length)CO=coMode='';else CO=coMode+':'+x.join('|');coSet=new Set(CO?x:[]);const now=downs();if(was!==now)fresh(was,now)};
