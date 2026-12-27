// loads the planner out of a page
module.exports=f=>{const h=require('fs').readFileSync(f,'utf8');delete globalThis.planB;new Function([...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].pop()[1])();const p=globalThis.planB;delete globalThis.planB;return p};
