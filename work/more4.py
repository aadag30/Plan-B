# Numbers 4, 17 and 18 of the list: without a signal, food and toilets, the home screen. build.py runs this after more3.py
APPHEAD='<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><meta name="apple-mobile-web-app-title" content="Plan B">\n'
# Only the live site keeps itself on the phone. The test page must always be the one from the internet
KEEPJS="if('serviceWorker' in navigator&&/^https:$|^localhost$/.test(location.protocol==='https:'?location.protocol:location.hostname))addEventListener('load',()=>setTimeout(()=>navigator.serviceWorker.register('sw.js').catch(()=>{}),2500));\n" if LIVE else ''
rep('<link rel="stylesheet" href="https://fonts.googleapis.com',APPHEAD+'<link rel="stylesheet" href="https://fonts.googleapis.com')
rep('</header>\n<section id="lowP" hidden>','</header>\n<p id="off" role="status" hidden>No internet. Your last trip, trips on the main highways and "I\'m low" still work.</p>\n<section id="lowP" hidden>')
rep('<details id="saved" hidden>','<p id="lastP" hidden><button type="button" id="goLast"></button></p>\n<details id="saved" hidden>')
rep('<p class="look"><b>Colours</b>','<p id="app" hidden><button type="button" id="addApp" hidden>Add Plan B to your home screen</button><span id="appHow" hidden>Use Plan B like an app: tap the Share button of your browser (it may be behind the three dots), then "Add to Home Screen". It then opens without a signal too.</span></p>\n<p class="look"><b>Colours</b>')
rep("</style>\n<main class=\"w\">",part('more4.css')+"</style>\n<main class=\"w\">")
rep("function go(){\n keepTrip();",part('food.js')+part('app.js')+"function go(){\n keepTrip();")
rep("draw();checks();showKeep();","draw();checks();showKeep();$('lastP').hidden=true;keepTrip();keepLast();")
rep("document.addEventListener('visibilitychange',()=>{if(document.hidden)keepTrip()});","document.addEventListener('visibilitychange',()=>{if(document.hidden){keepTrip();if(!$('out').hidden)keepLast()}});")
rep("const d=keptTrip();if(!d)return start();","let d=keptTrip();if(!d&&(asApp()||offline())&&openLast())d=keptTrip();if(!d){const x=lastTrip();$('lastP').hidden=!x;if(x)$('goLast').textContent='Go on with your last trip, '+clean(x.n);start();if(location.hash==='#low')$('low').click();return}")
rep("The free map service may be busy or your internet may be off.</p>","${offline()?\"You're offline. Without internet we can only plan trips on the main highways.\":'The free map service may be busy or your internet may be off.'}</p>")
j=s.index("msg.innerHTML=\"<p><b>We couldn't get the road for this trip.</b>");k=s.index("</button>\"",j);s=s[:j]+"msg.innerHTML=`<p><b>We couldn't get the road for this trip.</b>"+s[j+len("msg.innerHTML=\"<p><b>We couldn't get the road for this trip.</b>"):k].replace('\\"','"')+"</button>`"+s[k+len("</button>\""):]
rep('<details class="st"><summary>Charger details</summary>','<div class="more"><details class="st"><summary>Charger details</summary>')
j=s.index('target="_blank" rel="noopener">Something wrong here?');k=s.index('</p></details></div></li>`};',j);s=s[:k]+'</p></details><details class="st" data-food="${idOf(c)}"><summary>Food and toilets</summary><p class="s"></p></details></div></div></li>`};'+s[k+len('</p></details></div></li>`};'):]
if KEEPJS: rep("const ro=new ResizeObserver(draw);",KEEPJS+"const ro=new ResizeObserver(draw);")
