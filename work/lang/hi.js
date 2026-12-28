// ---------- Hindi ----------
const MON={Jan:'जनवरी',Feb:'फ़रवरी',Mar:'मार्च',Apr:'अप्रैल',May:'मई',Jun:'जून',Jul:'जुलाई',Aug:'अगस्त',Sep:'सितंबर',Oct:'अक्टूबर',Nov:'नवंबर',Dec:'दिसंबर'};
const FOODW={restaurant:'रेस्टोरेंट','fast food':'फ़ास्ट फ़ूड',cafe:'कैफ़े','food court':'फ़ूड कोर्ट',toilets:'टॉयलेट'};
const NTH=['','पहले','दूसरे','तीसरे','चौथे','पाँचवें','छठे','सातवें','आठवें','नौवें','दसवें'];
const HI={code:'hi',
 nth:v=>NTH[v]||v+'वें',
 time:v=>{const m=v.match(/^(\d+):(\d\d) ([ap])m(?: (next day)| on day (\d+))?$/),h=m[1]%12+(m[3]==='p'?12:0),p=h<4?'रात':h<12?'सुबह':h<16?'दोपहर':h<20?'शाम':'रात';return `${m[4]?'अगले दिन ':m[5]?HI.nth(m[5])+' दिन ':''}${p} ${m[1]}:${m[2]} बजे`},
 span:v=>{const m=v.match(/^(?:(\d+) h(?:ours?)?)? ?(?:(\d+) min(?:utes)?)?$/),h=+m[1]||0,n=m[2];return [h&&h+(h===1?' घंटा':' घंटे'),n!=null&&(+n||!h)&&n+' मिनट'].filter(Boolean).join(' ')},
 money:v=>v.replace('about ','लगभग '),
 when:v=>v==='today'?'आज':v==='yesterday'?'कल':v.replace(/^(\d+) days ago$/,'$1 दिन पहले').replace(/^on (\d+) ([A-Z][a-z]{2})[a-z]*$/,(_,d,m)=>d+' '+(MON[m]||m)+' को'),
 ahead:v=>v==='less than 1 km ahead'?'1 किमी से कम आगे':v.replace(' km ahead',' किमी आगे'),
 any:v=>{const s=say(v);if(!s[1])return s[0];return v.replace(/^the (?=[A-Z])/,'').replace(/\b(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\b/g,(_,d,m)=>d+' '+MON[m]).replace(/\b(restaurant|fast food|cafe|food court|toilets)(, | \()(\d+) m\)/g,(_,w,z,n)=>FOODW[w]+z+n+' मीटर)')},
 and:v=>{const i=v.lastIndexOf(' and '),l=i<0?[v]:[...v.slice(0,i).split(', '),v.slice(i+5)];return (l.length>1?l.slice(0,-1).map(HI.any).join(', ')+' और ':'')+HI.any(l.at(-1))},
 list:@LIST@};
learn(HI);
