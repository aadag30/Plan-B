// The lines that went another way the first time: in smaller pieces, or past points of the line of the other direction, facing the right way
const fs=require('fs'),B=require('../load.js')(__dirname+'/../out/test.html'),Q=JSON.parse(fs.readFileSync('/tmp/own/lines_q.json')),A=JSON.parse(fs.readFileSync(__dirname+'/../data/own_lines.json')),rad=Math.PI/180;
const src=fs.readFileSync(__dirname+'/own_lines.js','utf8');fs.writeFileSync('/tmp/own/lines3.js',src.replace(/const C=`[\s\S]*?`/,'const C=`Krishnagiri,Salem,Coimbatore,Palakkad,Thrissur,Kochi\nBengaluru,Salem,Madurai`').replace(/__dirname/g,"'"+__dirname+"'").replace("require('../load.js')","require('"+__dirname+"/../load.js')").replace(/if\(x<=1\.3&&/,'if(x<=1.3&&'));
require('child_process').execSync('node /tmp/own/lines3.js /tmp/own/l3.json');const out=JSON.parse(fs.readFileSync('/tmp/own/l3.json'));
const spotAt=(L,at,d)=>{let i=1;while(i<at.length-1&&at[i]<d)i++;const f=(d-at[i-1])/(at[i]-at[i-1]||1);return [L[i-1][0]+(L[i][0]-L[i-1][0])*f,L[i-1][1]+(L[i][1]-L[i-1][1])*f,Math.atan2((L[i][1]-L[i-1][1])*Math.cos(L[i][0]*rad),L[i][0]-L[i-1][0])/rad]};
for(const [n,skip] of [['Nagpur,Amravati',[[0,18],[660,700]]],['Srinagar,Jammu',[[0,8],[440,470]]]]){const i=Q.findIndex(q=>q.n.startsWith(n)),L=B.line(A[i-1].s),at=B.walk(L,A[i-1].km),D=A[i-1].km,p=[B.WHERE[Q[i].n.split(',')[0]]],b=[''];
 const towns=['Amravati','Akola','Khamgaon','Jalna','Chhatrapati Sambhajinagar','Jammu','Pathankot'].map(t=>B.WHERE[t]).filter(Boolean);
 for(let d=D-25;d>20;d-=35){const z=spotAt(L,at,d);if(towns.some(t=>B.gap(t,z)<9))continue;p.push([z[0],z[1]]);b.push(Math.round((z[2]+180+360)%360)+',60')}
 p.push(B.WHERE[Q[i].n.split(',').at(-1)]);b.push('');out.push({n:Q[i].n,kind:'line',p,b:b.join(';'),at:i,km:Q[i].km})}
// Does the service also lose the way between the far south and the rest of India for a plain trip?
for(const [a,b] of [['Kanyakumari','Bengaluru'],['Thiruvananthapuram','Coimbatore'],['Tirunelveli','Ooty']])out.push({n:a+','+b,kind:'line',p:[B.WHERE[a],B.WHERE[b]],look:1,km:0});
fs.writeFileSync('/tmp/own/lines_q2.json',JSON.stringify(out));console.log(out.map(o=>o.n+' '+o.p.length+' points').join(' | '));
