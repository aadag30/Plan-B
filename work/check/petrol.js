// ---------- Against a petrol car ----------
// The driver can change these, and we remember them: petrol per litre (the average in India on 28 December 2026), km per litre, and electricity at home per unit
const PETROL={pet:109,kml:15,home:8},PKEEP='plan-b-petrol';try{const x=JSON.parse(localStorage.getItem(PKEEP)||'{}');for(const k in PETROL)if(x[k]>0)PETROL[k]=+x[k]}catch{}
for(const k in PETROL){$(k).value=PETROL[k];$(k).addEventListener('change',()=>{const v=+$(k).value;if(v>0&&v<1000)PETROL[k]=v;$(k).value=PETROL[k];try{localStorage.setItem(PKEEP,JSON.stringify(PETROL))}catch{}petrol()})}
// The electric car also uses what it left home with, so that counts at the price of electricity at home, with 10% lost while charging
const petrol=()=>{const r=last;if(!r||r.fail)return;const left=r.arr-o.soc,home=Math.max(0,-left)/100*o.spec.kwh*1.1*PETROL.home,ev=Math.max(0,r.charge+home-Math.max(0,left)/100*o.spec.kwh*PETROL.home),pet=r.D/PETROL.kml*PETROL.pet,d=Math.round((pet-ev)/10)*10;
 $('saved2').innerHTML=Math.abs(d)<50?`A petrol car would cost about the same, <b>${rs(Math.round(pet/10)*10)}</b> of petrol.`:`A petrol car would burn about <b>${rs(Math.round(pet/10)*10)}</b> of petrol. You ${d>0?`save about <b>${rs(d)}</b>`:`pay about <b>${rs(-d)}</b> more`}.`;
 $('petN').textContent=`This trip's electricity costs about ${rs(ev)}: ${rs(r.charge)} on the way${home>5?`, and ${rs(home)} for the charge you leave home with`:''}${left>1?`, less what's left in the battery at the end`:''}. Tolls aren't in either figure.`};
