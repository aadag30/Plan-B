# Random trips on the Hindi page: which sentences are still in English? usage: python3 hi_random.py [how many] [seed]
import re,sys,os,json,random
from playwright.sync_api import sync_playwright
from ui_lib import *
N=int(sys.argv[1]) if len(sys.argv)>1 else 60;random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
src=open('ui_hi.py',encoding='utf8').read();LEFT=re.search(r"LEFT='''(.*?)'''",src,re.S)[1].replace('\\\\b','\\b');F='file://'+os.path.abspath('out/test.html');out={};er=[]
def note(g,what):
    for x in g.evaluate(LEFT):
        if x not in out:out[x]=what
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');cx=b.new_context(viewport={'width':900,'height':800},geolocation={'latitude':25.6,'longitude':85.1},permissions=['geolocation']);cx.set_default_timeout(8000);st={'up':1,'high':300}
    def net(r):
        u=r.request.url;H={'access-control-allow-origin':'*'};js=lambda o:r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps(o))
        if 'firebasedatabase' in u:return js(None)
        if 'routed-car' in u:
            if not st['up']:return r.abort()
            x=road(u)
            if 'overview=false&steps=true' in u:
                for l in x['routes'][0]['legs']:l['steps']=[dict(l['steps'][0],duration=l['distance']/100000*3600,name=random.choice(('Ganga Expressway','Some Road','Bundelkhand Expressway')),maneuver={'location':[78.5,25.1]})]
            return js(x)
        if 'elevation' in u:return js({'elevation':[st['high']+random.choice((0,0,900,2500))*(i%7>3) for i in range(len(re.search('latitude=([^&]+)',u).group(1).split(',')))]})
        r.abort()
    cx.route(lambda u:u.startswith('http'),net);cx.add_init_script("try{localStorage.setItem('plan-b-talk','hi')}catch{}")
    g=cx.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(F,wait_until='domcontentloaded');P=g.evaluate("Object.values(planB.PLACES).flat()");C=g.evaluate("[...document.querySelectorAll('#car option')].map(x=>x.value).filter(Boolean)")
    print(len(P),'places',len(C),'cars')
    T=g.evaluate("(CHARGERS.rows.map(r=>r[1]).length)")
    for i in range(N):
        try:
            g.evaluate("sessionStorage.clear();localStorage.removeItem('plan-b-companies')");g.close();g=cx.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(F,wait_until='domcontentloaded')
            if random.random()<.7:g.evaluate("planB.WIDE.off={has:()=>true,add(){},delete(){}}")
            st['up']=random.random()>.08;a,z=random.sample(P,2);c=random.choice(C);d={'soc':random.choice(('90','90','60','30','15')),'end':random.choice(('20','20','10','50','80')),'dep':random.choice(('07:00','20:00','23:30','13:00')),'brk':random.choice(('','','1','2')),'ngt':random.choice((0,0,1,3,5)),'ppl':random.choice('1245')}
            what=f'{a} > {z}, {c}, {d}'
            g.evaluate("""([a,z,c,d])=>{const $=i=>document.getElementById(i);document.querySelector('#rest').open=true;const put=(i,v)=>{const e=$(i);if(!e)return;if(typeof v==='number')e.selectedIndex=v;else if([...e.options].some(o=>o.value===v))e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))};put('car',c);$('ver').selectedIndex=1;$('ver').dispatchEvent(new Event('change',{bubbles:true}));put('from',a);put('to',z);for(const k in d)put(k,d[k])}""",[a,z,c,d])
            g.wait_for_function("!/ढूँढ रहे|जाँच रहे|Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=60000);g.wait_for_timeout(60);g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");g.wait_for_timeout(60);note(g,what)
            if g.locator('#goNew').is_visible() and random.random()<.6:
                g.click('#goNew');g.wait_for_timeout(60);note(g,what+' newer road: looking');g.wait_for_function("!/ढूँढ रहे|जाँच रहे/.test(document.querySelector('#msg').innerText)",timeout=60000);g.wait_for_timeout(120);note(g,what+' newer road')
            for q in ('lim','bud'):
                if random.random()<.3 and g.evaluate(f"document.getElementById('{q}').options.length")>2:g.evaluate(f"(()=>{{const e=document.getElementById('{q}');e.selectedIndex=1+Math.floor(Math.random()*(e.options.length-1));e.dispatchEvent(new Event('change',{{bubbles:true}}))}})()");g.wait_for_timeout(150);note(g,what+' '+q)
            for _ in range(random.randint(0,3)):
                k=g.locator('#list li[id^=ck-]').count()
                if not k:break
                s=g.locator('#list li[id^=ck-]').nth(random.randrange(k));w=random.random()
                if w<.35:s.get_by_role('button',name=re.compile('ठीक लगता है')).first.click() if s.get_by_role('button',name=re.compile('ठीक लगता है')).count() else None
                elif s.locator('[data-ask]').count():
                    s.locator('[data-ask]').click();g.wait_for_timeout(50);note(g,what+' asks')
                    s.locator('.ask button').nth(0 if w<.65 else 1).click()
                elif s.locator('[data-id]').count():s.locator('[data-id]').first.click()
                g.wait_for_function("!/ढूँढ रहे|जाँच रहे/.test(document.querySelector('#msg').innerText)",timeout=60000);g.wait_for_timeout(80);note(g,what+' after a tap')
            if random.random()<.5 and g.evaluate("!document.querySelector('#now').hidden&&document.querySelector('#nowAt').options.length>0&&!document.querySelector('#out').hidden"):
                g.evaluate("document.querySelector('#now').open=true");n=g.evaluate("document.querySelector('#nowAt').options.length");g.select_option('#nowAt',index=random.randrange(n))
                if g.locator('#nowKm').is_visible():g.fill('#nowKm',str(random.randint(1,700)))
                g.fill('#nowSoc',str(random.randint(3,95)));g.click('#nowGo');g.wait_for_timeout(200);note(g,what+' on the way')
        except Exception as e:print('broke',what,str(e).split('\n')[0][:160])
    b.close()
print('errors',er[:3]);print(len(out),'sentences with English');[print('-',k,'\n     ',v[:150]) for k,v in out.items()]
