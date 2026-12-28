// ---------- A car that isn't on the list ----------
const OWN_CAR="My car isn't listed";MODELS[OWN_CAR]=[['',45,330,45,YEAR,0,0]];
// The range that the driver types is the one on a highway, so we don't take the 10% for highways off again
const ownCar=()=>{const [km,kwh,min]=['ownKm','ownKwh','ownMin'].map(i=>+$(i).value),on=$('car').value===OWN_CAR,ok=km>=60&&km<=900&&kwh>=10&&kwh<=250&&min>=8&&min<=240&&km/kwh<14&&km/kwh>2;$('own').hidden=!on;if(on&&ok)MODELS[OWN_CAR][0]=['',kwh,km/.9,Math.min(250,Math.round(kwh*.7/min*60)),YEAR,0,0];
 $('ownE').textContent=!on||ok||!km||!kwh||!min?'':km<60||km>900?'The range should be 60 to 900 km.':kwh<10||kwh>250?'The battery should be 10 to 250 kWh.':min<8||min>240?'The charging time should be 8 to 240 minutes.':`${km} km from ${kwh} kWh can't be right. Please check both.`;return !on||ok};
const carName=()=>$('car').value===OWN_CAR?`my own car (${$('ownKm').value} km range)`:$('car').value;
