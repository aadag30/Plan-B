# Hindi: the button, every state of the page, the map, and back to English. usage: python3 ui_hi.py out/test.html [folder for pictures]
import re,sys,os,json
from playwright.sync_api import sync_playwright
from ui_lib import *
P=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'out/test.html');F='file://'+P;PIC=sys.argv[2] if len(sys.argv)>2 else '';ok=0;bad=[]
def t(n,c,i=''):
    global ok
    if c:ok+=1
    else:bad.append((n,str(i)[:900]))
# English words that are still on the page, next to the names of places, chargers, companies, apps and cars
LEFT='''()=>{const N=new Set(['Bureau of Energy Efficiency (BEE)','Government of India','Jammu and Kashmir','Andaman and Nicobar Islands','Dadra and Nagar Haveli','Add to Home Screen','Garhwal Post','Charge_iN by Mahindra']);for(const c of globalThis.planB?.REAL||[]){N.add(c.name);N.add(c.area)}for(const r of CHARGERS.rows){N.add(r[1]);N.add(r[2]);N.add(r[11])}for(const c of globalThis.planB?.CARS||[])N.add(c);
const names=[...N].filter(x=>x&&/ (?:the|is|are|an?|to|at|with|of|and|in|on|or|by|near|between|towards|from|off|side|before|town|city|stop) |^(?:on|in|near|between|at|the|by|roadside|north|south|east|west) | (?:side|toll|stop|exit)$/i.test(' '+x+' ')).sort((a,b)=>b.length-a.length);
const W=/\\b(?:the|is|are|an|to|your|you|we|for|at|with|of|and|in|on|or|if|it|its|this|that|stops?|charg(?:e|er|ers|ing)|km|min|leave|leaving|arriv(?:e|ing)|battery|from|not|no|yes|now|change|close|show|remove|about|by|app|apps|hours?|days?|ago|today|yesterday|people|price|road|trip|plan|near|then|ahead|unit|year|years|total|open|here|there|down|fine|check(?:ed)?|find|use|pick|type|address|part|optional|night|break|lunch|dinner|food|toilets|reviews|details|company|companies|next|am|pm)\\b/;
const out=new Set(),see=(s,w)=>{if(!s||!/[a-z]{2}/.test(s))return;let x=s;for(const n of names)if(x.includes(n))x=x.split(n).join('#');if(W.test(x))out.add(w+x.replace(/\\s+/g,' ').trim().slice(0,160))};
const go=e=>{if(e.nodeType===3){see(e.data,'');return}if(e.nodeType!==1||e.id==='talk'||/^(SCRIPT|STYLE)$/.test(e.tagName))return;for(const a of ['aria-label','placeholder','title'])see(e.getAttribute(a),a+': ');for(const c of e.childNodes)go(c)};go(document.body);return [...out]}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in ((360,740),(1000,800)):
        T=f'{w} ';er=[];st={'hi':1,'word':None};cx=b.new_context(viewport={'width':w,'height':h},geolocation={'latitude':16.85,'longitude':74.35},permissions=['geolocation']);cx.set_default_timeout(6000)
        def net(r):
            u=r.request.url;H={'access-control-allow-origin':'*'};js=lambda o:r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps(o))
            if 'firebasedatabase' in u:return js(st['word'])
            if 'routed-car' in u:return js(road(u))
            if 'elevation' in u:return js({'elevation':[500]*len(re.search('latitude=([^&]+)',u).group(1).split(','))})
            if 'photon' in u and '/reverse' in u:return js({'features':[{'properties':{'name':'Hotel Sagar','osm_value':'restaurant'},'geometry':{'coordinates':[74.2782,16.7824]}}]})
            r.abort()
        cx.route(lambda u:u.startswith('http'),net)
        def page(f=F,off=True):
            g=cx.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(f,wait_until='domcontentloaded')
            if off:g.evaluate("planB.WIDE.off={has:()=>true,add(){},delete(){}}")
            return g
        def pick(g,i,v):g.click(f'#{i}Q');g.fill(f'#{i}Q',v);g.press(f'#{i}Q','Enter')
        def wait(g):g.wait_for_function("!/ढूँढ रहे|जाँच रहे|Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);g.wait_for_timeout(80)
        nums=lambda g,q:re.findall(r'\d[\d,.:]*',g.inner_text(q));seen=lambda g,q:g.locator(q).is_visible()
        def clean(g,n):
            x=g.evaluate(LEFT);t(T+n+': all in Hindi',not x,x);t(T+n+': fits the screen',g.evaluate('document.documentElement.scrollWidth')<=w,g.evaluate('document.documentElement.scrollWidth'))
            if PIC:g.screenshot(path=f'{PIC}/{w}_{n.replace(" ","_")}.png',full_page=True)
        def s0(): # the button, first without and then with a trip
            g=page();g.evaluate('localStorage.clear();sessionStorage.clear()');g.reload();t(T+'starts in English',g.inner_text('#talk')=='हिन्दी' and 'Plan your EV trip' in g.inner_text('header'),g.inner_text('header'))
            g.click('#talk');g.wait_for_function('document.documentElement.lang==="hi"');t(T+'to Hindi',g.inner_text('#talk')=='English' and 'भारत में कहीं भी' in g.inner_text('header') and 'कहाँ जाना है?' in g.inner_text('#need'),g.inner_text('header'));clean(g,'empty page')
            g.click('#talk');g.wait_for_function('document.documentElement.lang==="en"');t(T+'and back',g.inner_text('#talk')=='हिन्दी' and 'Where are you going?' in g.inner_text('#need'),g.inner_text('#need'));g.close()
            g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','mumbai');pick(g,'to','bengaluru');wait(g);en={q:nums(g,q) for q in ('#sum','#cards','#list','#legList','#via')}
            g.click('#talk');g.wait_for_function('document.documentElement.lang==="hi"');g.wait_for_timeout(100);x=g.inner_text('#ans');t(T+'the answer',re.search('हाँ, यह संभव है|संभव है, पर जोखिम है',x) is not None,x);g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");g.wait_for_timeout(150);clean(g,'a trip')
            g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=false)")
            for q in ('#sum','#via'):t(T+'same numbers in '+q,sorted(nums(g,q))==sorted(en[q]),(nums(g,q),en[q]))
            t(T+'as many plans, stops and links',len(nums(g,'#cards'))==len(en['#cards']) and len(nums(g,'#legList'))==len(en['#legList']),(nums(g,'#cards'),en['#cards']))
            # it stays after a new visit, with the same trip
            g.reload();g.wait_for_function('document.documentElement.lang==="hi"');wait(g);t(T+'stays Hindi, same trip',sorted(nums(g,'#sum'))==sorted(en['#sum']) and not g.evaluate("document.documentElement.classList.contains('wait')"),(nums(g,'#sum'),en['#sum']));g.evaluate("planB.WIDE.off={has:()=>true,add(){},delete(){}}")
            # the buttons still do their work
            s=g.locator('#list li[id^=ck-]').first;s.get_by_role('button',name='ठीक लगता है').click();t(T+'looks fine','ठीक है' in s.inner_text() and 'जाँचे' in g.inner_text('#ckP'),(s.inner_text(),g.inner_text('#ckP')))
            k=stops(g);s=g.locator('#list li[id^=ck-]').nth(1);s.locator('[data-ask]').click();g.wait_for_timeout(60);x=s.inner_text();t(T+'asks where you are','अभी आप कहाँ हैं?' in x and 'इसी चार्जर पर' in x,x);s.locator('.ask [data-ck]').first.click();wait(g);t(T+"it's down: left out",'नया प्लान' in g.inner_text('#ckMsg') or 'हटा दिया' in g.inner_text('#ckMsg'),g.inner_text('#ckMsg'));clean(g,'a stop left out')
            g.evaluate("document.querySelector('#now').open=true");g.select_option('#nowAt',index=1);g.fill('#nowSoc','31');g.click('#nowGo');wait(g);x=g.inner_text('#msg')+g.inner_text('#ans');t(T+'on the way','प्लान बदल दिया' in x or '31%' in x,x);clean(g,'on the way')
            g.evaluate("sessionStorage.clear()");g.close()
        def s3(): # a longer trip with a stop on the way, breaks and nights
            g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','pune');pick(g,'to','goa');g.evaluate("document.querySelector('#rest').open=true");g.click('#addMid');pick(g,'m1','kolhapur');wait(g);g.select_option('#m1S','120')
            g.select_option('#brk','2');wait(g);clean(g,'a stop on the way');x=g.inner_text('#list');t(T+'your stop','आपका पड़ाव' in x,x)
            g.evaluate("navigator.share=async d=>{window.sent=d}");g.click('#share');g.wait_for_timeout(120);d=g.evaluate('window.sent');t(T+'the shared message',d and 'पहुँचेंगे' in d['text'] and not re.search(r'\b(arrive|Leave|stops|charge)\b',d['text']) and '#from=' in d['url'],d);g.click('#save');t(T+'save','सेव हो गई' in g.inner_text('#keepIt'),g.inner_text('#keepIt'));clean(g,'saved')
            g.click('#wayBack');wait(g);t(T+'the way back','वापसी' in g.inner_text('#msg'),g.inner_text('#msg'));clean(g,'way back');g.close()
            g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','delhi');pick(g,'to','bengaluru');wait(g);g.evaluate("document.querySelector('#rest').open=true");g.select_option('#ngt',index=2);wait(g);t(T+'nights','रात ' in g.inner_text('#list'),g.inner_text('#list'));clean(g,'nights');g.close()
        def s4(): # one company only, and a car that can't do it
            g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','mumbai');pick(g,'to','bengaluru');wait(g);g.evaluate("document.querySelector('#rest').open=true");g.click('#coL [data-co="-"]');g.click('#coL [data-co="Zeon"]');g.wait_for_timeout(1500);wait(g);x=g.inner_text('#msg');t(T+'not possible','संभव नहीं' in x and 'Zeon' in x,x);clean(g,'not possible');g.evaluate("localStorage.removeItem('plan-b-companies');sessionStorage.clear()");g.close()
        def s5(): # low battery
            g=page();g.click('#low');g.fill('#lowSoc','18');g.wait_for_timeout(100);g.click('#lowGo');g.wait_for_timeout(700);x=g.inner_text('#lowP');t(T+'low battery','बैटरी बचेगी' in x or 'नहीं पता' in x,x);clean(g,'low battery');g.close()
        def s6(): # what drivers said
            g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','mumbai');pick(g,'to','bengaluru');wait(g);i=g.evaluate("document.querySelector('#list li[id^=ck-] [data-word]')?.dataset.word||''")
            t(T+'a word button',i!='',i);g.close()
        def s7(): # the words don't load: English, and it all works
            cx.route(re.compile(r'hi\.js'),lambda r:r.abort());g=page();g.wait_for_timeout(200);t(T+'no words: English',g.evaluate("getComputedStyle(document.body).visibility")=='visible' and 'Plan your EV trip' in g.inner_text('header'),g.inner_text('header'));g.close();cx.unroute(re.compile(r'hi\.js'))
        def s8(): # the map
            M=F.replace('test.html','map_test.html');g=page(M,False);g.wait_for_timeout(500);t(T+'map in Hindi','सभी चार्जर' in g.inner_text('h1') and g.inner_text('#talk')=='English',g.inner_text('h1'));clean(g,'map')
            g.click('#talk');g.wait_for_function('document.documentElement.lang==="en"');t(T+'map in English','Every charger we know' in g.inner_text('h1'),g.inner_text('h1'));g.close()
        for f in (s0,s3,s4,s5,s6,s7,s8):
            try:f()
            except Exception as e:bad.append((T+f.__name__+' broke',str(e)[:400]))
            for g in cx.pages:g.close()
        t(T+'no errors',not er,er);cx.close()
    b.close()
print(f'checks passed {ok} failed {len(bad)}');[print('FAILED',*x,sep=' | ') for x in bad];sys.exit(1 if bad else 0)
