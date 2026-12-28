# Newer highways. usage: python3 ui_more3.py out/test.html
import re,sys,os,json
from playwright.sync_api import sync_playwright
from ui_lib import *
P=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'out/test.html');F='file://'+P;ok=0;bad=[]
def t(n,c,i=''):
    global ok
    if c:ok+=1
    else:bad.append((n,str(i)[:500]))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in ((360,740),(1000,800)):
        T=f'{w} ';er=[];st={'q':[],'kmh':100,'name':'Ganga Expressway','at':None,'up':1,'slow':.6};cx=b.new_context(viewport={'width':w,'height':h});cx.set_default_timeout(6000)
        def net(r):
            u=r.request.url;H={'access-control-allow-origin':'*'};js=lambda o:r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps(o))
            if 'firebasedatabase' in u:return js(None)
            if 'routed-car' in u:
                st['q'].append(u)
                if not st['up']:return r.abort()
                x=road(u)
                if 'overview=false&steps=true' in u:
                    for l in x['routes'][0]['legs']:
                        k=l['distance']/1000;l['steps']=[{'distance':20e3,'duration':1500,'name':'City Road','ref':'','maneuver':{'location':st['at'] or [77.2,28.6]}},{'distance':(k-20)*1000,'duration':(k-20)/st['kmh']*3600,'name':st['name'],'ref':'','maneuver':{'location':[78,28.4]}}]
                else:
                    for l in x['routes'][0]['legs']:
                        l['duration']*=st['slow']
                        for q in l['steps']:q['duration']*=st['slow']
                    x['routes'][0]['duration']*=st['slow']
                return js(x)
            if 'elevation' in u:return js({'elevation':[200]*len(re.search('latitude=([^&]+)',u).group(1).split(','))})
            r.abort()
        cx.route(lambda u:u.startswith('http'),net)
        def page():g=cx.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(F,wait_until='domcontentloaded');g.evaluate('sessionStorage.clear()');return g
        def pick(g,i,v):g.click(f'#{i}Q');g.fill(f'#{i}Q',v);g.press(f'#{i}Q','Enter')
        def wait(g):g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);g.wait_for_timeout(300)
        seen=lambda g,q:g.locator(q).is_visible();light=lambda:sum('overview=false&steps=true' in u for u in st['q'])
        g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','delhi');pick(g,'to','prayagraj');wait(g);x=g.inner_text('#newer');z=big(g)
        t(T+'offers the new road',seen(g,'#newer') and 'There may be a quicker road, on the Ganga Expressway.' in x and re.search(r"It's \d+ km, and about \d+ h \d+ min quicker to drive",x) is not None and light()==1 and g.evaluate('document.documentElement.scrollWidth')<=w,x)
        g.select_option('#ver','1') if 0 else None;pick(g,'to','kanpur');wait(g);pick(g,'to','prayagraj');wait(g);n=light();t(T+'asks once for a trip',n<=2 and seen(g,'#newer'),st['q'][-3:])
        g.click('#goNew');wait(g);t(T+'plans on it','open map data' in g.text_content('#costNote') and not seen(g,'#newer') and seen(g,'#out') and big(g)!=z,(g.inner_text('#msg'),big(g),z));g.close()
        # its chargers are looked up, and it isn't better: the plan from before comes back, with the reason
        st['slow']=2;g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','delhi');pick(g,'to','prayagraj');wait(g);z=big(g);t(T+'one note at a time',not g.evaluate("[...document.querySelectorAll('#via .note')].some(e=>!e.hidden&&/quicker way for part/.test(e.textContent))"),g.inner_text('#via'));g.click('#goNew');wait(g);x=g.inner_text('#newer')
        t(T+'not quicker: back to the old plan',big(g)==z and seen(g,'#newer') and 'We looked up the chargers on the Ganga Expressway.' in x and "it isn't quicker. So this is your plan from before." in x and not seen(g,'#goNew') and 'open map data' not in g.text_content('#costNote'),(x,big(g),z));n=len(st['q']);g.select_option('#ver','1');wait(g);g.select_option('#ver','0');wait(g);t(T+'and it stays that way',big(g)==z and not seen(g,'#goNew'),big(g));n=light();g.reload(wait_until='domcontentloaded');wait(g);t(T+'after a reload too, without asking again',big(g)==z and 'So this is your plan from before.' in g.inner_text('#newer') and seen(g,'#newer') and light()==n,(g.inner_text('#newer'),light(),n));g.close()
        g=page();pick(g,'car','tiago ev');g.select_option('#ver',index=2);pick(g,'from','hyderabad');pick(g,'to','raipur');wait(g);z=big(g);g.click('#goNew');wait(g);x=g.inner_text('#newer');t(T+'too far apart: back, and it says how far',big(g)==z and re.search(r"There's none that we know of on up to \d+ km of it, too far for this car\. So this is your plan from before\.",x) is not None,(x,big(g),z));g.close();st['slow']=.6
        # not quicker, another country, or no answer: nothing to offer
        st['kmh']=45;g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','delhi');pick(g,'to','prayagraj');wait(g);t(T+'not quicker: no offer',not seen(g,'#newer') and seen(g,'#out'),g.inner_text('#newer'));g.close()
        st.update(kmh=100,at=[85.3,27.7]);g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','delhi');pick(g,'to','prayagraj');wait(g);t(T+'through Nepal: no offer',not seen(g,'#newer'));g.close()
        st.update(at=None,up=0);g=page();pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','delhi');pick(g,'to','prayagraj');wait(g);t(T+'no answer: no offer, and the plan stays',not seen(g,'#newer') and seen(g,'#out'));g.close()
        t(T+'no errors',not er,er);cx.close()
    b.close()
print(f'checks passed {ok} failed {len(bad)}');[print('FAILED',*x,sep=' | ') for x in bad];sys.exit(1 if bad else 0)
