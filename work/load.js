// loads the planner out of a page, with the chargers.js next to it if the page uses one
const fs=require('fs'),path=require('path');
module.exports=(f,chargers)=>{const h=fs.readFileSync(f,'utf8');delete globalThis.planB;delete globalThis.CHARGERS;const c=path.join(path.dirname(f),'chargers.js');
 if(chargers)globalThis.CHARGERS=chargers;else if(h.includes('chargers.js?v=')&&fs.existsSync(c))globalThis.CHARGERS=new Function(fs.readFileSync(c,'utf8')+';return CHARGERS')();
 new Function([...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].pop()[1])();const p=globalThis.planB;delete globalThis.planB;return p};
