# The new search box with a pretend internet: real reply formats, slow or broken services, odd names
import json,re,sys
from playwright.sync_api import sync_playwright
from ui_lib import *
F='file://'+__import__('os').path.abspath(sys.argv[1] if len(sys.argv)>1 else 'out/test.html');ok=0;bad=[]
def t(n,c,i=''):
    global ok
    if c:ok+=1
    else:bad.append((n,str(i)[:500]))
def enc(L):
    o='';pa=pb=0
    for a,b in L:
        a=round(a*1e5);b=round(b*1e5)
        for v in(a-pa,b-pb):
            v=~(v<<1) if v<0 else v<<1
            while v>=32:o+=chr((32|v&31)+63);v>>=5
            o+=chr(v+63)
        pa,pb=a,b
    return o
import math
def route(url,mode):
    c=[tuple(map(float,x.split(',')))[::-1] for x in re.search(r'driving/([^?]+)',url).group(1).split(';')]
    legs=[];line=[];tot=0
    for a,b in zip(c,c[1:]):
        n=60;seg=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n+1)];line+=seg
        km=math.hypot((b[1]-a[1])*math.cos(math.radians(a[0])),b[0]-a[0])*111.19;tot+=km;legs.append({'distance':km*1000,'duration':km*50,'steps':[{'distance':km*1000,'duration':km*50,'name':'Test Road','ref':'NH 48'}]})
    return {'code':'Ok','routes':[{'distance':tot*1000,'duration':tot*50,'geometry':enc(line),'legs':legs}]}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(360,1000):
        st={'photon':1,'meteo':1,'osrm':1,'n':0};cx=b.new_context(viewport={'width':w,'height':780},geolocation={'latitude':17.29,'longitude':74.18},permissions=['geolocation']);cx.add_init_script('try{sessionStorage.clear()}catch{}');cx.add_init_script(OPEN);g=cx.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
        def h(r):
            u=r.request.url;H={'access-control-allow-origin':'*'}
            js=lambda o:r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps(o))
            if 'photon' in u:
                if not st['photon']:return r.abort()
                st['n']+=1
                return js({'features':[{'geometry':{'coordinates':[74.1818,17.2894]},'properties':{'name':'Karad <img src=x onerror=alert(1)>','county':'Satara','state':'Maharashtra','countrycode':'IN'}},{'geometry':{'coordinates':[74.19,17.28]},'properties':{'name':'Krishna Hospital','street':'NH 48','district':'Malkapur','city':'Karad','state':'Maharashtra','countrycode':'IN','osm_value':'hospital'}},{'geometry':{'coordinates':[73.81,18.50]},'properties':{'name':'Adarsh Nagar','county':'Haveli','state':'Maharashtra','countrycode':'IN','osm_value':'suburb'}},{'geometry':{'coordinates':[74.30,16.72]},'properties':{'name':'Adarsh Nagar','county':'Karvir','state':'Maharashtra','countrycode':'IN','osm_value':'apartments'}},{'geometry':{'coordinates':[67,24.8]},'properties':{'name':'Karachi','countrycode':'PK'}}]})
            if 'geocoding' in u:return js({'results':[{'name':'Karād','latitude':17.289,'longitude':74.182,'admin1':'Maharashtra','admin2':'Satara'}]}) if st['meteo'] else r.abort()
            if 'elevation' in u:return js({'elevation':[500]*len(re.search('latitude=([^&]+)',u).group(1).split(','))})
            if 'routed-car' in u:
                # osrm: 0 down, 1 fine, 2 gives roads but no distances to chargers, 3 misses every second question
                st['q']=st.get('q',0)+1;return js(route(u,0)) if st['osrm']==1 or st['osrm']==2 and 'overview=false' not in u or st['osrm']==3 and st['q']%2==0 else r.abort()
            if u.startswith('file:'):return r.continue_()
            r.abort()
        g.route('**/*',h);g.goto(F,wait_until='domcontentloaded')
        def typ(i,x):g.keyboard.press('Escape');g.focus(f'#{i}Q');g.fill(f'#{i}Q',x)
        g.click('#carQ');g.fill('#carQ','nexon');g.press('#carQ','Enter')
        for k,v in dict(ver='0',age='1',dep='07:00',ppl='2',bag='30',soc='90',end='20').items():g.select_option('#'+k,v)
        g.click('#fromQ');t('my location first','Use my location' in g.inner_text('#fromL li >> nth=0'))
        typ('from','karad');t('built-in town','Karad 45 km from Satara' in g.inner_text('#fromL').replace('\n',' '),g.inner_text('#fromL'));t('says searching','Searching all of India' in g.inner_text('#fromL'));g.wait_for_timeout(900)
        x=g.inner_text('#fromL');t('results',"Krishna Hospital, Malkapur, Karad" in x and 'Karachi' not in x,x);t('no html from outside',g.locator('#fromL img').count()==0)
        t('same name told apart','Area · near Pune · Maharashtra' in x and 'Apartments · near Kolhapur · Maharashtra' in x and 'Hospital ·' in x and 'Not the right one?' in x,x);g.screenshot(path=f'/tmp/list{w}.png');g.locator('#fromL li',has_text='Krishna Hospital').click();t('picked',g.input_value('#from').startswith('Krishna Hospital'),g.input_value('#from'))
        typ('to','mumbai');g.press('#toQ','Enter');t('finding note','Finding the real road' in g.inner_text('#msg'),g.inner_text('#msg'))
        g.wait_for_selector('#out:not([hidden])',timeout=30000);v=g.inner_text('#via');t('plans it','from Krishna Hospital' in v and 'to Mumbai' in v and 'open map data' in g.inner_text('#costNote'),v)
        m=g.eval_on_selector_all('#maps a','l=>l.map(a=>a.href)');t('link uses the exact spot','/dir/17.28000%2C74.19000/' in m[0] and 'Mumbai' in m[-1],m)
        t('real chargers only','Sample' not in g.inner_text('#list'));t('no sideways scroll',g.evaluate('document.documentElement.scrollWidth')==w,g.evaluate('document.documentElement.scrollWidth'));g.screenshot(path=f'/tmp/any{w}.png',full_page=True)
        if stops(g):
            here(g);y=g.inner_text('#msg');t('its down',"rerouted" in y or "can't get you" in y or 'No safe charger' in y,y);g.click('#undo')
        typ('from','');g.locator('#fromL li').first.click();g.wait_for_timeout(500);t('my location',g.input_value('#from').startswith('My location'),g.input_value('#from'));g.wait_for_selector('#out:not([hidden])',timeout=30000)
        typ('from','17.05, 74.26');g.wait_for_timeout(800);t('coordinates','Pin at 17.0500' in g.inner_text('#fromL'),g.inner_text('#fromL'));g.press('#fromQ','Enter')
        g.wait_for_selector('#out:not([hidden])',timeout=30000)
        st['photon']=0;typ('from','karaad');g.wait_for_timeout(1200);t('second search service','Karad' in g.inner_text('#fromL'),g.inner_text('#fromL'));t('says the address search is down','address search is down' in g.inner_text('#fromL'),g.inner_text('#fromL'))
        st['meteo']=0;typ('from','baramati');g.wait_for_timeout(1500);t('town works with search down','Baramati' in g.inner_text('#fromL') and "isn't" not in g.inner_text('#fromL'),g.inner_text('#fromL'));typ('from','zzqqx');g.wait_for_timeout(1500);t('search down',"isn't answering" in g.inner_text('#fromL'),g.inner_text('#fromL'))
        st.update(photon=1,meteo=1,osrm=0);typ('from','krishna hos');g.wait_for_timeout(900);typ('to','satara');g.press('#toQ','Enter');typ('from','krishna hos');g.wait_for_timeout(900);g.locator('#fromL li',has_text='Krishna Hospital').click();g.wait_for_timeout(300);g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000)
        t('road service down',"couldn't get the road" in g.inner_text('#msg'),g.inner_text('#msg'));st['osrm']=1;g.click('#again');g.wait_for_selector('#out:not([hidden])',timeout=30000);t('try again works','to Satara' in g.inner_text('#via'))
        n0=st['n'];typ('from','pune');g.press('#fromQ','Enter');typ('to','kolhapur');g.press('#toQ','Enter');t('known towns as before','from Pune to Kolhapur' in g.inner_text('#via') and 'open map data' not in g.inner_text('#costNote'),g.inner_text('#via'))
        # a small car on our own highways: other roads are tried before it says no, and if that service is down the answer from our own highways stays
        g.reload(wait_until='domcontentloaded')
        def car(n):
            g.click('#carQ');g.fill('#carQ',n);g.press('#carQ','Enter')
            for k,v in dict(ver='0',age='1',dep='07:00',ppl='2',bag='30',soc='90',end='20').items():
                if g.locator('#'+k).is_visible():g.select_option('#'+k,v)
        car('tiago')
        st['osrm']=0;g.select_option('#ver','3');g.select_option('#age','1');typ('from','sambalpur');g.press('#fromQ','Enter');typ('to','kolkata');g.press('#toQ','Enter');g.wait_for_timeout(300);g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);y=g.inner_text('#msg');t('no road service: our own answer','Not possible' in y and "couldn't" not in y,y)
        g.reload(wait_until='domcontentloaded');st['osrm']=1;car('tiago')
        typ('from','jammu');g.press('#fromQ','Enter');typ('to','srinagar');g.press('#toQ','Enter');y=g.inner_text('#msg');t('looks at other roads',"Finding the real road" in y,y)
        g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=60000);y=g.inner_text('#msg')+g.inner_text('#via')+g.inner_text('#costNote');t('then answers','Not possible' in y or 'open map data' in y,y)
        t('no sideways scroll on that answer',g.evaluate('document.documentElement.scrollWidth')==w)
        # the road service leaves questions open: say so, and check again on request. One missed question is simply asked again
        def both():
            g.press('#fromQ','Enter');typ('to','srinagar');g.press('#toQ','Enter');g.wait_for_timeout(300);g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);return g.inner_text('#msg')+(g.inner_text('#ans') if g.locator('#ans').is_visible() else '')
        g.reload(wait_until='domcontentloaded');st['osrm']=2;car('tiago');typ('from','jammu');y=both();t('says that questions stayed open',"didn't answer all our questions about other roads" in y and 'risky' in y and g.locator('#again').count()==1,y);t('no sideways scroll with that note',g.evaluate('document.documentElement.scrollWidth')==w);g.screenshot(path=f'/tmp/open{w}.png')
        st['osrm']=1;g.click('#again');g.wait_for_timeout(300);g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);y=g.inner_text('#msg')+(g.inner_text('#ans') if g.locator('#ans').is_visible() else '');t('check again',"didn't answer" not in y and len(y)>20,y)
        def again():
            st['osrm']=1;g.click('#again');g.wait_for_timeout(300);g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);return g.inner_text('#msg')+(g.inner_text('#ans') if g.locator('#ans').is_visible() else '')
        g.reload(wait_until='domcontentloaded');st['osrm']=2;car('punch');g.select_option('#ver','1');typ('from','jammu');y=both();t('a looked-up road with open questions',"about this road" in y and 'only estimates' in y and g.locator('#again').count()==1,y);y=again();t('check that road again',"didn't answer" not in y and len(y)>20,y)
        g.reload(wait_until='domcontentloaded');st['osrm']=0;car('tiago');typ('from','jammu');y=both();t('no road service: our own risky answer says so','risky' in y and 'about other roads' in y and "couldn't" not in y,y);y=again();t('and looks again on request',"didn't answer" not in y and 'possible' in y,y)
        g.reload(wait_until='domcontentloaded');st['osrm']=3;car('tiago');typ('from','jammu');y=both();t('a missed question is asked again',"didn't answer" not in y and "couldn't" not in y and len(y)>20,y);st['osrm']=1
        # risky on our own highways: it looks further by itself, and keeps the better answer
        r=g.evaluate("""()=>{const l=[];for(const a of ['Mumbai','Nagpur','Jaipur','Udaipur','Hyderabad','Lucknow','Delhi','Kolkata','Ranchi','Chennai'])for(const b of ['Nagpur','Mumbai','Udaipur','Ahmedabad','Indore','Delhi','Varanasi','Ranchi','Kolkata','Hyderabad']){if(a===b||!planB.STATE[a]||!planB.STATE[b]||!planB.ownRoads(a,b)[0]?.own)continue;const o={from:a,to:b,soc:90,end:20,ppl:2,bag:30,start:420,lim:0,bud:0,spec:planB.specOf('Tata Tiago EV',0,1)},all=planB.allPlans(o);if(all.length){const p=planB.choices(all,0,0)[0];o.road=p.road;if(p.r.items.some(i=>!i.safe))l.push([a,b])}}return l}""");t('some are risky',len(r)>0,r)
        if r:
            g.reload(wait_until='domcontentloaded');car('tiago')
            typ('from',r[0][0]);g.press('#fromQ','Enter');typ('to',r[0][1]);g.press('#toQ','Enter');g.wait_for_timeout(300)
            if g.locator('#fromA').is_visible():g.select_option('#fromA','')
            t('it looks further by itself',re.search('Finding the real road|Checking the chargers',g.inner_text('#msg'))!=None or g.locator('#ans').is_visible(),(r[0],g.inner_text('#msg')))
            g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);y=g.inner_text('#msg')+(g.inner_text('#ans')+g.inner_text('#via') if g.locator('#ans').is_visible() else '');t('and answers',len(y)>40 and ('possible' in y or 'Possible' in y),y);t('no button any more',g.locator('#more').count()==0)
        # the quickest road goes through another country, there's only a ship, or the spot isn't in India
        g.reload(wait_until='domcontentloaded');st['osrm']=1;car('nexon');typ('from','kolkata');g.press('#fromQ','Enter')
        def go(x):
            typ('to',x);g.wait_for_timeout(800);g.press('#toQ','Enter');g.wait_for_timeout(300);g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);return g.inner_text('#msg')+(g.inner_text('#ans')+g.inner_text('#via') if g.locator('#ans').is_visible() else '')
        y=go('23.836, 91.279');t('says that it keeps to roads inside India','roads inside India' in y,y)
        r=g.evaluate("()=>{const k=Object.keys(planB.cache).find(k=>k.startsWith('Kolkata>Pin'));return k?planB.cache[k].map(R=>[planB.abroad(R.g),R.D]):[]}");t('no road through another country',len(r)>0 and not any(x[0] for x in r) and r[0][1]>900,r)
        y=go('11.6683, 92.7378');t('an island','Not possible by road' in y and 'Andaman and Nicobar Islands' in y,y);t('no sideways scroll there',g.evaluate('document.documentElement.scrollWidth')==w);g.screenshot(path=f'/tmp/isle{w}.png')
        y=go('23.81, 90.41');t('outside India',"isn't in India" in y,y)
        typ('to','durgapur');g.press('#toQ','Enter');t('and then a normal trip again','to Durgapur' in g.inner_text('#via'),g.inner_text('#via'))
        t('no errors',not er,er);cx.close()
print(ok,'passed',len(bad),'failed');[print(x) for x in bad]
