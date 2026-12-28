# The page as a driver sees it, with everything closed that opens with a tap. usage: python3 ui_new.py out/test.html
import re,sys,os
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
from ui_lib import *
F='file://'+os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'out/test.html');ok=0;bad=[]
def t(n,c,i=''):
    global ok
    if c:ok+=1
    else:bad.append((n,str(i)[:400]))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h,dark in ((360,740,0),(390,844,1),(1000,800,0)):
        cx=b.new_context(viewport={'width':w,'height':h},color_scheme='dark' if dark else 'light');cx.set_default_timeout(5000);cx.route(lambda u:u.startswith('http'),lambda r:r.abort());er=[];T=f'{w} '
        def page():
            g=cx.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto(F,wait_until='domcontentloaded');g.evaluate("planB.WIDE.off={has:()=>true,add(){}}");return g
        def pick(g,i,v):g.click(f'#{i}Q');g.fill(f'#{i}Q',v);g.press(f'#{i}Q','Enter')
        seen=lambda g,q:g.locator(q).is_visible();wide=lambda g:g.evaluate('document.documentElement.scrollWidth')<=w
        g=page()
        # three questions, and the rest filled in already
        t(T+'starts with car, from and to',[i for i in ('carQ','ver','age','fromQ','toQ','dep','ppl','bag','soc','end','lim','bud') if seen(g,'#'+i)]==['carQ','fromQ','toQ'])
        if w<700:g.evaluate("document.querySelector('h1').textContent='Plan B'");t(T+'all three on the first screen',g.evaluate("document.querySelector('#toQ').getBoundingClientRect().bottom")<=h,g.evaluate("document.querySelector('#toQ').getBoundingClientRect().bottom"))
        t(T+'says what it assumes',g.inner_text('#restS')=='Leaving at 7:00 am with 90% battery, arriving with 20%. 2 people, 30 kg of luggage.',g.inner_text('#restS'))
        pick(g,'car','xuv 3xo');t(T+'one version: nothing to choose',not seen(g,'#ver') and not seen(g,'#age') and 'Still needed: where you start and where you\'re going.' in g.inner_text('#need'),g.inner_text('#need'))
        pick(g,'from','mumbai');pick(g,'to','kolhapur');t(T+'a plan after three answers',seen(g,'#ans') and seen(g,'#list'),g.inner_text('body')[:200])
        pick(g,'car','nexon');t(T+'asks for the version, as it changes the range',not seen(g,'#out') and 'Still needed: its version.' in g.inner_text('#need'),g.inner_text('#need'));g.select_option('#ver','0')
        t(T+'a sensible age',g.input_value('#age')=='1' and 'after 1 year of wear' in g.inner_text('#spec'),g.inner_text('#spec'));t(T+'plans again',seen(g,'#ans'))
        # the answer and the stops first
        y=[g.evaluate("q=>{const e=document.querySelector(q);return e.offsetParent?e.getBoundingClientRect().top:-1}",q) for q in ('#ans','#cards','#via','#sum','#list','#go','#now','#dt','footer')];t(T+'the order',all(v>0 for v in y) and y==sorted(y),y)
        t(T+'chart, notes and "Already driving?" are closed',not seen(g,'#ch') and not seen(g,'#nowSoc') and not seen(g,'#chk') and not seen(g,'.st p >> nth=0'))
        x=g.inner_text('#out');t(T+'few words',len(x.split())<420,len(x.split()));t(T+'no sideways scroll',wide(g))
        g.click('#dt summary');g.wait_for_timeout(120);q=g.get_attribute('#ch polyline','points') or '';t(T+'the chart opens',seen(g,'#ch') and len(q.split())>3 and max(float(v.split(',')[0]) for v in q.split())>200 and 'of driving' in g.inner_text('#chk'),q);t(T+'no sideways scroll with it',wide(g))
        g.click('.st summary >> nth=0');x=g.inner_text('.st p >> nth=0');t(T+'charger details',re.search(r'charges at about \d+ kW here',x) is not None and ('₹' in x) and re.search(r'read on|last checked|as of',x) is not None,x)
        # changing what it assumed
        z=big(g);g.click('#rest summary');t(T+'the rest of the form opens',all(seen(g,'#'+i) for i in ('dep','ppl','bag','soc','end','lim','bud')) and wide(g));g.select_option('#soc','60');g.select_option('#ppl','1');g.select_option('#bag','0');g.select_option('#dep','now')
        x=g.inner_text('#restS');t(T+'and says so',x=='Leaving now with 60% battery, arriving with 20%. 1 person, no luggage.',x);g.select_option('#dep','07:00');t(T+'a new plan',big(g)!=z and 'with 60%' in g.inner_text('#list'))
        g.select_option('#lim',g.locator('#lim option').nth(1).get_attribute('value'));t(T+'a limit',re.search(r'At most \d+ h',g.inner_text('#restS')) is not None and re.search(r'\d of \d plans? fits? your limits',g.inner_text('#fit')) is not None and 'Fits your limits' in g.inner_text('#cards'),(g.inner_text('#restS'),g.inner_text('#fit')));g.select_option('#lim','0')
        for i,v in (('soc','90'),('ppl','2'),('bag','30')):g.select_option('#'+i,v)
        t(T+'back to the first plan',big(g)==z,(z,big(g)));g.click('#rest summary');t(T+'closed again',not seen(g,'#soc'))
        # a charger that's down: planning from the start and rerouting on the way are two different things
        a=g.locator('#list [data-ask]').first;a.click();t(T+'asks where you are',g.inner_text('#list .ask')=='Not left yet\nAt this charger' and big(g)==z and a.get_attribute('aria-expanded')=='true',g.inner_text('#list .ckb >> nth=0'))
        v=g.eval_on_selector_all('#list .ask button','l=>l.map(e=>{const r=e.getBoundingClientRect();return [r.height,r.width,e.scrollWidth-e.clientWidth]})');t(T+'its buttons fit',all(r[0]>=44 and r[1]>=100 and r[2]<=0 for r in v) and wide(g),v)
        g.locator('#list [data-ask]').first.click();t(T+'a second tap closes that',g.locator('#list .ask').count()==0)
        nm=g.inner_text('#list h3 >> nth=1');here(g);t(T+'at this charger: rerouted from there',f'{nm} is down' in g.inner_text('#msg') and "You're rerouted" in g.inner_text('#msg') and seen(g,'#nowSoc') and not seen(g,'#ans') and wide(g),g.inner_text('#msg'))
        g.click('#undo');t(T+'undo',big(g)==z and seen(g,'#ans'));g.locator('#list [data-ask]').first.click();g.click('#list .ask [data-v=down]');t(T+'not left yet: a new plan from the start',f'{nm} is out' in g.inner_text('#ckMsg') and nm not in g.inner_text('#list') and g.inner_text('#msg')=='',g.inner_text('#ckMsg'));g.wait_for_timeout(720);g.click('#ckMsg button');t(T+'undo that',big(g)==z)
        # reviews opened, and the phone loads the page again: back at that stop, with the same plan
        g.wait_for_timeout(720);pick(g,'from','bengaluru');pick(g,'to','mumbai');z=big(g);i=g.get_attribute('#list li[id^=ck-] >> nth=2','id');g.locator('#list li[id^=ck-]').nth(1).locator('[data-v=ok]').click();g.evaluate("window.addEventListener('click',e=>e.preventDefault(),{once:true})");g.locator('#'+i).locator('a[data-at]').click();g.reload(wait_until='domcontentloaded');g.wait_for_timeout(400)
        v=g.evaluate("i=>document.getElementById(i).getBoundingClientRect().top",i);t(T+'back at that stop after a reload',-5<=v<h-80 and big(g)==z and '1 of' in g.inner_text('#ckP') and not seen(g,'#soc'),(v,big(g),z,g.inner_text('#ckP')));pick(g,'from','mumbai')
        # a trip without stops, and one with a single plan
        pick(g,'to','pune');t(T+'no stops','without charging on the way' in g.inner_text('#ans') and 'No charging needed' in g.inner_text('#list') and not seen(g,'#ckP') and wide(g),g.inner_text('#ans'))
        n=g.locator('#cards button').count();t(T+'one plan: nothing to choose',n>1 or not seen(g,'#opts'),n)
        g.close();g=page();g.click('#sample');g.wait_for_timeout(300);t(T+'the example still works',seen(g,'#ans') and not seen(g,'#soc') and '4 people' in g.inner_text('#restS'),g.inner_text('#restS'))
        # report a problem: the message has the details in it, and no typed address
        def msg(g,q,n=0):
            g.evaluate("window.addEventListener('click',e=>e.preventDefault(),{once:true})");g.locator(q).nth(n).click();u=g.locator(q).nth(n).get_attribute('href');m=re.match(r'https://github\.com/aadag30/Plan-B/issues/new\?title=([^&]*)&body=(.*)$',u);return (unquote(m[1]),unquote(m[2])) if m else (u,'')
        x=msg(g,'footer [data-report]');t(T+'report',x[0]=='Plan B: a problem' and all(y in x[1] for y in ('What is wrong?','Everyone can read this page','Car: Tata Nexon EV 45 kWh, 1 year old','Trip: Mumbai to Kolhapur','Battery: 90% now, 20% on arrival. 4 people, 30 kg','Stops: 1. ',"Answer: ✓ Yes, it's possible",f'Page: ',f'{w} px wide')) and len(x[1])<1800,x)
        g.click('.st summary >> nth=0');nm=g.inner_text('#list h3 >> nth=1');x=msg(g,'.st [data-report]');i=g.get_attribute('#list li[id^=ck-]','id')[3:];t(T+'report a charger',x[0]=='Plan B: '+nm and f'Charger: {nm}' in x[1] and f'({i})' in x[1],x);t(T+'its link fits',wide(g))
        pick(g,'car','tiago');g.select_option('#ver','1');pick(g,'from','sambalpur');pick(g,'to','kolkata');t(T+'not possible: asks for a charger there','Not possible' in g.inner_text('#msg') and g.locator('#msg [data-report=missing]').count()==1 and wide(g),g.inner_text('#msg'));x=msg(g,'#msg [data-report=missing]');t(T+'report a missing one',x[0]=='Plan B: a charger is missing' and 'Trip: Sambalpur to Kolkata' in x[1] and 'Answer: ✕ Not possible' in x[1] and 'Stops' not in x[1],x)
        g.evaluate("()=>{const n=planB.addSpot({n:'12 Secret Lane, Karad',s:'Maharashtra',p:[17.289,74.182]});const f=document.getElementById('from');f.value=n;f.dispatchEvent(new Event('input',{bubbles:true}))}");x=msg(g,'footer [data-report]');t(T+'no typed address in it','Secret' not in x[1] and re.search('Trip: a typed place near [A-Z][a-z]+ to Kolkata',x[1]) is not None,x)
        for f,q in (('map.html','#list [data-report]'),('map.html','footer [data-report]'),('about.html','main [data-report]')):
            g.goto(F.rsplit('/',1)[0]+'/'+f,wait_until='domcontentloaded');g.wait_for_timeout(700);x=msg(g,q);t(T+f'report from {f} {q}',x[0].startswith('Plan B: ') and 'What is wrong?' in x[1] and ('#list' not in q or re.search(r'Charger: .+ \(\w+\)',x[1]) is not None) and wide(g),x)
        t(T+'no errors',not er,er);cx.close()
    b.close()
print(ok,'passed',len(bad),'failed');[print(x) for x in bad];sys.exit(1 if bad else 0)
