# Without a signal, from the home screen, food and toilets. It serves the live build from this computer, as phones only keep a page that comes from a server. usage: python3 ui_app.py
import re,sys,os,json,shutil,threading,tempfile,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from ui_lib import *
K=os.path.dirname(os.path.abspath(__file__));ok=0;bad=[]
def t(n,c,i=''):
    global ok
    if c:ok+=1
    else:bad.append((n,str(i)[:500]))
D=tempfile.mkdtemp();S=D+'/Plan-B';os.mkdir(S)
for x in ('index.html','map.html','about.html','chargers.js','hi.js','sw.js'):shutil.copy(f'{K}/out/{x}',S)
for x in os.listdir(K+'/app'):
    if x!='sw.js':shutil.copy(f'{K}/app/{x}',S)
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=D));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://localhost:{srv.server_port}/Plan-B/'
m=json.load(open(S+'/manifest.webmanifest'));t('the app description',all(os.path.exists(f"{S}/{i['src']}") for i in m['icons']) and m['display']=='standalone' and any(i.get('purpose')=='maskable' for i in m['icons']))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    cx=b.new_context(viewport={'width':390,'height':844},geolocation={'latitude':16.85,'longitude':74.35},permissions=['geolocation']);cx.set_default_timeout(8000);er=[];st={'food':1,'n':0};ph=[]
    def net(r):
        u=r.request.url
        if u.startswith(U):return r.continue_()
        if 'photon.komoot.io/reverse' in u:
            ph.append(u)
            if not st['food']:return r.abort()
            q=[float(re.search(k+r'=([\d.]+)',u)[1]) for k in ('lon','lat')];f=lambda n,v,d:{'geometry':{'coordinates':[q[0]+d,q[1]]},'properties':{'name':n,'osm_value':v}}
            return r.fulfill(status=200,headers={'access-control-allow-origin':'*'},content_type='application/json',body=json.dumps({'features':[f('Kamat <img src=x onerror=window.hit=1>','restaurant',.001),f('','toilets',.0005),f('','cafe',.001),f('Far Away','cafe',.02)]}))
        r.abort()
    cx.route('**/*',net)
    def page(u=U):g=cx.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(u,wait_until='domcontentloaded');return g
    def pick(g,i,v):g.click(f'#{i}Q');g.fill(f'#{i}Q',v);g.press(f'#{i}Q','Enter')
    seen=lambda g,q:g.locator(q).is_visible()
    g=page();t('nothing about the internet',not seen(g,'#off'));pick(g,'car','nexon');g.select_option('#ver','0');pick(g,'from','mumbai');pick(g,'to','bengaluru');g.wait_for_timeout(300);z=big(g)
    # food and toilets: only asked when it's opened, once for each stop
    t('nothing asked yet',not ph);x=g.locator('#list [data-food]').first;x.locator('summary').click();g.wait_for_timeout(400);v=x.inner_text();t('food and toilets','Within 600 m on the open map: toilets (50 m), Kamat' in v and '(restaurant, 110 m)' in v and 'Far Away' not in v and 'food, toilets' in v and g.evaluate('window.hit') is None and len(ph)==1,(v,ph))
    a=x.locator('a').evaluate_all('l=>l.map(a=>a.href)');t('links to the map there',all(re.search(r'/maps/search/.+/@\d+\.\d+,\d+\.\d+,16z',q) for q in a) and len(a)==2,a);x.locator('summary').click();x.locator('summary').click();g.wait_for_timeout(200);t('asked once',len(ph)==1);st['food']=0;x=g.locator('#list [data-food]').nth(1);x.locator('summary').click();g.wait_for_timeout(400);t('no answer: still the links',"isn't answering" in x.inner_text() and x.locator('a').count()==2,x.inner_text())
    # the phone keeps the pages
    g.wait_for_function("navigator.serviceWorker.controller!==null",timeout=20000);g.wait_for_timeout(1500);k=g.evaluate("caches.keys().then(async l=>[l,(await(await caches.open(l.find(k=>k!=='plan-b-fonts'))).keys()).map(r=>new URL(r.url).pathname)])");t('kept on the phone',len(k[1])==8 and '/Plan-B/chargers.js' in k[1] and '/Plan-B/hi.js' in k[1],k)
    cx.set_offline(True);g.reload(wait_until='domcontentloaded');g.wait_for_timeout(500);t('opens without internet',big(g)==z and seen(g,'#off') and not seen(g,'#late'),(big(g),z));g.click('#talk');g.wait_for_function('document.documentElement.lang==="hi"');g.reload(wait_until='domcontentloaded');g.wait_for_timeout(300);t('in Hindi too','इंटरनेट नहीं है' in g.inner_text('#off') and 'संभव' in g.inner_text('#ans'),g.inner_text('#off'));g.click('#talk');g.wait_for_function('document.documentElement.lang==="en"');g.goto(U+'map.html');g.wait_for_timeout(400);t('the map too','chargers in view' in g.inner_text('#now'),g.inner_text('#now'));g.goto(U+'about.html');t('and the about page','Without a signal' in g.inner_text('main'));g.close()
    g=page();g.wait_for_timeout(500);t('a new page without internet: the last trip is there',big(g)==z and g.input_value('#fromQ')=='Mumbai',big(g));pick(g,'to','kolhapur');g.wait_for_timeout(300);t('a new trip on our highways',seen(g,'#ans') and 'to Kolhapur' in g.inner_text('#via'),g.inner_text('#via'));g.click('#low');g.click('#lowGo');g.wait_for_timeout(300);t('low battery without internet',g.locator('#lowL li').count()==6,g.inner_text('#lowR'))
    g.evaluate("()=>{const n=planB.addSpot({n:'12 Secret Lane, Karad',s:'Maharashtra',p:[17.289,74.182]});const f=document.getElementById('from');f.value=n;f.dispatchEvent(new Event('input',{bubbles:true}))}");g.wait_for_function("!/Finding/.test(document.querySelector('#msg').innerText)",timeout=60000);t('another road: says why not',"You're offline" in g.inner_text('#msg'),g.inner_text('#msg'));cx.set_offline(False);g.wait_for_timeout(200);t('back online',not seen(g,'#off'));g.close()
    # with internet, a new tab offers the last trip instead of opening it
    g=page();g.wait_for_timeout(300);t('offers the last trip',seen(g,'#goLast') and g.inner_text('#goLast')=='Go on with your last trip, Mumbai to Kolhapur' and not seen(g,'#out'),g.inner_text('#lastP'));g.click('#goLast');g.wait_for_timeout(1500);t('and opens it',seen(g,'#ans') and 'to Kolhapur' in g.inner_text('#via') and not seen(g,'#goLast'),(seen(g,'#ans'),g.text_content('#via'),seen(g,'#goLast'),g.inner_text('#need')));g.close()
    # a new version of the site
    s=open(S+'/index.html',encoding='utf8').read().replace('<h1>Plan B</h1>','<h1>Plan B new</h1>');open(S+'/index.html','w',encoding='utf8').write(s);w=open(S+'/sw.js').read();open(S+'/sw.js','w').write(re.sub("KEEP='plan-b-[^']+'","KEEP='plan-b-new'",w))
    g=page();t('the newest page when there is internet',g.inner_text('h1')=='Plan B new',g.inner_text('h1'));g.wait_for_timeout(4500);k=g.evaluate('caches.keys()');t('and the old one is gone from the phone','plan-b-new' in k and sum(x!='plan-b-fonts' for x in k)==1,k);cx.set_offline(True);g.reload(wait_until='domcontentloaded');t('the new one without internet',g.inner_text('h1')=='Plan B new');cx.set_offline(False);g.close()
    # the home screen: Android's button and the iPhone's text
    g=page();t('no button until the browser can',not seen(g,'#app'));g.evaluate("()=>{const e=new Event('beforeinstallprompt');e.prompt=()=>{window.asked=1};e.userChoice=Promise.resolve({outcome:'accepted'});dispatchEvent(e)}");t('Android: a button',seen(g,'#addApp'));g.click('#addApp');g.wait_for_timeout(100);t('it asks',g.evaluate('window.asked')==1 and not seen(g,'#app'));g.close()
    c2=b.new_context(viewport={'width':390,'height':844},user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1');c2.route('**/*',net);g=c2.new_page();g.goto(U,wait_until='domcontentloaded');t('iPhone: how to',seen(g,'#appHow') and 'Add to Home Screen' in g.inner_text('#app') and not seen(g,'#addApp') and g.evaluate('document.documentElement.scrollWidth')<=390);c2.close()
    g=page(U+'#low');t('the shortcut opens "I\'m low"',seen(g,'#lowSoc'));t('no errors',not er,er);b.close()
srv.shutdown();shutil.rmtree(D);print(f'checks passed {ok} failed {len(bad)}');[print('FAILED',*x,sep=' | ') for x in bad];sys.exit(1 if bad else 0)
