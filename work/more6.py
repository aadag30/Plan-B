# Number 19 of the list: Hindi, then other languages. build.py runs this after more5.py
# The words are in lang/hi.txt, one sentence on a line: English, a tab, Hindi. lang/check.js checks that file. out/hi.js holds all of it, and phones only load it when the driver wants Hindi
lang=lambda f:open(KIT+'/lang/'+f,encoding='utf8').read()
HILIST=[l.split('\t') for l in lang('hi.txt').strip().split('\n')]
HIJS='(()=>{\n'+lang('tr.js')+lang('hi.js').replace('@LIST@',json.dumps(HILIST,ensure_ascii=False,separators=(',',':')))+lang('dom.js')+'})();\n'
HV=hashlib.sha1(HIJS.encode()).hexdigest()[:8];open(KIT+'/out/hi.js','w',encoding='utf8').write(HIJS)
TALKCSS='html.wait body{visibility:hidden}header #talk{float:right;min-height:44px;margin:0 0 6px 12px;padding:0 16px;background:none;border:2px solid #17171a;border-radius:8px;color:#17171a;font:600 16px Overpass,system-ui,sans-serif;cursor:pointer}html:lang(hi) body{line-height:1.6}\n'
TALKHEAD="<script>try{if(localStorage.getItem('plan-b-talk')==='hi')document.write('<script src=\"hi.js?v="+HV+"\"><\\/script>')}catch{}</script>\n"
TALKB='<button type="button" id="talk" lang="hi">हिन्दी</button>'
TALKNOW='<script>globalThis.sayPage&&sayPage()</script>\n'
TALKJS="""// ---------- Hindi ----------
// The choice stays on this phone. To Hindi: the words are loaded and put in. Back to English: the page is loaded again, with the same trip
document.addEventListener('click',e=>{if(e.target.closest('button')?.id!=='talk')return;const on=!!globalThis.sayPage;try{on?localStorage.removeItem('plan-b-talk'):localStorage.setItem('plan-b-talk','hi')}catch{}
 if(on){location.reload();return}const x=document.createElement('script');x.src='hi.js?v="""+HV+"""';x.onload=()=>sayPage();document.head.append(x)});
"""
rep('<title>',TALKHEAD+'<title>')
rep('</style>\n<main class="w">',TALKCSS+'</style>\n<main class="w">')
rep('<header>\n<div class="w"><h1>','<header>\n<div class="w">'+TALKB+'<h1>')
rep('<script src="chargers.js?v=',TALKNOW+'<script src="chargers.js?v=')
rep("function go(){\n keepTrip();",TALKJS+"function go(){\n keepTrip();")
# what goes into a shared message
rep("text=tripText();","say=x=>globalThis.sayIt?sayIt(x):x,text=tripText().split('\\n').map(say).join('\\n');")
rep("title:'Plan B: '+tripName()","title:'Plan B: '+say(tripName())")
