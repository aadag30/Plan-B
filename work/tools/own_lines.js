// Step 1 of measuring new chargers on our own 35 highways: which questions to ask for the line of each road, both ways, past chargers that are right beside it.
// usage: node tools/own_lines.js /tmp/own/lines_q.json   -> python3 ask2.py /tmp/own/lines_q.json
const fs=require('fs'),B=require('../load.js')(__dirname+'/../out/test.html');
const C=`Mumbai,Panvel,Lonavala,Pune,Satara,Kolhapur,Nipani,Belagavi,Hubballi,Chitradurga,Tumakuru,Bengaluru
Bengaluru,Krishnagiri,Vellore,Chennai
Hyderabad,Kurnool,Anantapur,Bengaluru
Mumbai,Panvel,Ratnagiri,Goa (Panaji)
Kolhapur,Nipani,Goa (Panaji)
Bengaluru,Mysuru,Gundlupet,Ooty
Bengaluru,Mysuru,Coorg (Madikeri)
Bengaluru,Krishnagiri,Salem,Coimbatore,Palakkad,Thrissur,Kochi,Alappuzha,Thiruvananthapuram
Bengaluru,Salem,Madurai,Tirunelveli,Kanyakumari
Madurai,Tirunelveli,Thiruvananthapuram
Kanyakumari,Thiruvananthapuram
Delhi,Jaipur
Delhi,Bandikui,Jaipur
Agra,Dausa,Jaipur
Delhi,Agra
Delhi,Mathura,Agra
Mumbai,Vasai,Pardi,Surat,Vadodara,Ahmedabad,Udaipur,Ajmer,Kishangarh,Jaipur
Panvel,Vasai,Pardi,Surat
Ahmedabad,Udaipur,Kishangarh,Jaipur
Delhi,Ambala,Chandigarh
Hyderabad,Dichpally,Armoor,Nagpur
Vijayawada,Guntur,Ongole,Nellore,Naidupeta,Chennai
Nagpur,Jhansi,Gwalior,Agra
Agra,Lucknow
Agra,Kanpur,Lucknow
Jhansi,Kanpur
Mumbai,Amane,Nashik
Mumbai,Amane,Sinnar,Kopargaon,Maliwada,Jalna,Nagpur
Nashik,Sinnar,Kopargaon,Maliwada,Chhatrapati Sambhajinagar,Jalna,Khamgaon,Akola,Amravati,Nagpur
Hyderabad,Suryapet,Vijayawada,Rajahmundry,Visakhapatnam
Visakhapatnam,Brahmapur,Bhubaneswar,Kharagpur,Kolkata
Bhubaneswar,Puri
Delhi,Ambala,Ludhiana,Phagwara,Jalandhar,Amritsar
Chandigarh,Ludhiana,Phagwara,Jalandhar
Chandigarh,Phagwara,Jalandhar
Lucknow,Varanasi
Kolkata,Durgapur,Dhanbad,Dobhi,Varanasi
Pune,Solapur,Humnabad,Hyderabad
Chennai,Villupuram,Ulundurpet,Tiruchirappalli,Madurai
Chennai,Villupuram,Ulundurpet,Salem
Nagpur,Raipur,Sambalpur,Kharagpur,Kolkata
Delhi,Roorkee,Haridwar,Rishikesh
Delhi,Roorkee,Dehradun
Haridwar,Dehradun
Rishikesh,Dehradun
Delhi,Rampur Maniharan,Dehradun
Jalandhar,Pathankot,Jammu,Srinagar
Amritsar,Pathankot
Kanpur,Prayagraj,Varanasi
Lucknow,Ayodhya,Gorakhpur
Kolkata,Malda,Siliguri
Nashik,Indore,Bhopal`.split('\n').map(l=>l.split(','));
const row=t=>fs.readFileSync(__dirname+'/../base.html','utf8').split('\n').find(l=>l.startsWith(t)),{WAYS,TURN}=Function(row('const WAYS=').split(' // ')[0]+';return {WAYS,TURN}')(),ZONE=Function(row('const ZONE=')+';return ZONE')();
const spot=c=>/^[\d.]+,[\d.]+$/.test(c.q)?c.q.split(',').map(Number):null,id=c=>c.id.split('-')[0],len=k=>B.ROADS.find(r=>r[0]+'>'+r[1]===k)[2],zone=new Set(Object.values(ZONE).join(' ').split(' ').map(x=>x.split('-')[0]));
const Q=[];let bad=0;
for(const N of C)for(const dir of [1,-1]){
 const L=dir>0?N:[...N].reverse(),via=[];let d0=0;
 for(let i=1;i<L.length;i++){const f=L[i-1]+'>'+L[i],r=L[i]+'>'+L[i-1],k=B.REALROADS[f]!=null?f:r,flip=k===r;if(B.REALROADS[k]==null){console.log('no road',k);bad=1;continue}
  const b=B.REALROADS[k],km=len(k);
  for(const c of B.REAL)if(c.km>=b&&c.km<b+km&&spot(c)&&!TURN[id(c)]&&!zone.has(id(c))){const x=flip?c.n:c.s,k2=flip?b+km-c.km:c.km-b;if(x<=1.3&&(k2>9||i===1)&&(km-k2>9||i===L.length-1)&&k2>4&&km-k2>4)via.push({d:d0+k2,p:spot(c),x})}
  d0+=km}
 via.sort((a,b)=>a.d-b.d);const pick=[];for(const v of via){const l=pick.at(-1);if(!l||v.d-l.d>=28)pick.push(v);else if(v.x<l.x-.2&&(pick.length<2||v.d-pick.at(-2).d>=28))pick[pick.length-1]=v}
 for(const n of [L[0],L.at(-1)])if(!B.WHERE[n]){console.log('no spot for',n);bad=1}
 Q.push({n:L.join(','),kind:'line',p:[B.WHERE[L[0]],...pick.map(v=>v.p),B.WHERE[L.at(-1)]],km:d0,big:Math.round(Math.max(...[0,...pick.map(v=>v.d),d0].map((x,i,l)=>i?x-l[i-1]:0)))})}
fs.writeFileSync(process.argv[2],JSON.stringify(Q));
const used=new Set(C.flatMap(N=>N.slice(1).flatMap((x,i)=>[N[i]+'>'+x,x+'>'+N[i]])));console.log(Q.length,'questions, km',Q.reduce((t,q)=>t+q.km,0),'| not covered:',Object.keys(B.REALROADS).filter(k=>!used.has(k)).join(', '));
console.log(Q.map(q=>q.n.split(',')[0]+'-'+q.n.split(',').at(-1)+' '+q.km+'km '+(q.p.length-2)+'via max '+q.big).join(' | '));
