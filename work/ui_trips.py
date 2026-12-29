# The pages for popular trips: what's on them, how they fit on a phone, and that every link opens a plan with the same figures as on the page. The planner behind the links is the test page, which has the pretend database. usage: python3 ui_trips.py
import re,os,json,shutil,threading,tempfile,functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image
K=os.path.dirname(os.path.abspath(__file__));ok=0;bad=[]
def t(n,c,i=''):
    global ok
    if c:ok+=1
    else:bad.append((n,str(i)[:400]))
T=json.load(open(K+'/data/trips.json',encoding='utf8'));SL=[x['slug'] for x in T['trips']];nm=lambda p:T['names'].get(p,[p])[0]
D=tempfile.mkdtemp();SITE='https://evplanb.web.app/'
for x in ['map.html','about.html','chargers.js','hi.js','sitemap.xml','robots.txt']+[s+'.html' for s in SL]:shutil.copy(f'{K}/out/{x}',D)
shutil.copy(K+'/out/test.html',D+'/index.html')
for s in SL+['share']:shutil.copy(f'{K}/pics/{s}.png',D)
for x in ('manifest.webmanifest','icon-180.png'):shutil.copy(f'{K}/app/{x}',D)
class H(SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=D));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/'
# ---------- the files ----------
t('ten trips',len(SL)==10 and len(set(SL))==10)
live=open(K+'/out/index.html',encoding='utf8').read();m=open(D+'/sitemap.xml').read();locs=re.findall(r'<loc>(.*?)</loc>',m)
t('the sitemap',set(locs)=={SITE}|{SITE+x+'.html' for x in SL+['map','about']},locs);t('robots.txt','Allow: /' in open(D+'/robots.txt').read() and 'Sitemap: '+SITE+'sitemap.xml' in open(D+'/robots.txt').read())
t('main address: first page',f'<link rel="canonical" href="{SITE}">' in live and 'noindex' not in live and f'{SITE}share.png' in live)
for x in ('map','about'):t('main address: '+x,f'<link rel="canonical" href="{SITE}{x}.html">' in open(f'{D}/{x}.html',encoding='utf8').read())
ids={x.split('"')[0] for x in re.findall(r'data-id="([^>]*)',''.join(open(f'{D}/{s}.html',encoding='utf8').read() for s in SL))}
known=set(re.findall(r'"([A-Za-z0-9]+)"',open(K+'/out/chargers.js',encoding='utf8').read()))|set(re.findall(r"id:'([A-Za-z0-9]+)",live))|set(re.findall(r"'([A-Za-z0-9]+)'",live))
t('every stop is on our list of chargers',ids<=known,ids-known)
titles=set();descs=set()
for s in SL:
    x=open(f'{D}/{s}.html',encoding='utf8').read();ti=re.search('<title>(.*?)</title>',x)[1];de=re.search('<meta name="description" content="(.*?)">',x)[1];titles.add(ti);descs.add(de)
    t(s+' title and description',30<len(ti)<65 and 70<len(de)<180,(len(ti),len(de)));t(s+' address and picture',f'<link rel="canonical" href="{SITE}{s}.html">' in x and f'content="{SITE}{s}.png"' in x and Image.open(f'{D}/{s}.png').size==(1200,630))
    t(s+' one heading, nothing missing',x.count('<h1>')==1 and not re.search(r'undefined|NaN|\{\{|@[A-Z]+@|\[object',x) and 'noindex' not in x);t(s+' credits and warning',all(w in x for w in ('Bureau of Energy Efficiency (BEE)','Open Charge Map','CC BY 4.0','OpenStreetMap',"Please don't rely on Plan B alone",T['day'])))
    l=[a for a in re.findall(r'href="([^"]+)"',x) if not re.match('https?:|data:',a)];t(s+' links to pages that exist',all(os.path.exists(D+'/'+(re.split('[?#]',a)[0] if re.split('[?#]',a)[0] not in ('','./') else 'index.html')) for a in l),l[:5]);t(s+' links to the other nine',sum(f'href="{o}.html"' in x for o in SL if o!=s)==9)
t('no two pages the same',len(titles)==len(descs)==10)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[];asked=set()
    def net(r):
        u=r.request.url
        if u.startswith(U):r.continue_()
        else:asked.add(re.sub(r'^https?://([^/]+).*',r'\1',u));r.abort()
    def ctx(w,dark=0):
        c=b.new_context(viewport={'width':w,'height':844},color_scheme='dark' if dark else 'light');c.set_default_timeout(15000);c.route('**/*',net);return c
    def page(c,u):g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(u,wait_until='load');return g
    # ---------- on small and big screens ----------
    for w in (320,360,390,1000):
        c=ctx(w,w==390);g=page(c,U+SL[0]+'.html')
        for s in SL:
            g.goto(U+s+'.html',wait_until='load');g.click('summary');t(f'{s} fits on {w}',g.evaluate('document.documentElement.scrollWidth')<=w and g.evaluate("[...document.querySelectorAll('main *,header *,footer *')].filter(e=>!e.closest('svg')&&e.getClientRects().length&&(e.getBoundingClientRect().right>innerWidth+1||e.getBoundingClientRect().left<-1)).map(e=>e.outerHTML.slice(0,80))")==[],g.evaluate("[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).map(e=>e.outerHTML.slice(0,80))"))
            if w!=390:continue
            n=g.locator('.all li').count();km=[int(x) for x in re.findall(r'km (\d+)',' '.join(g.locator('.all li>span').all_inner_texts()))];D0=int(g.evaluate("document.querySelector('header svg').getAttribute('aria-label')").split()[-2].replace(',',''))
            t(s+' the list of chargers',n>9 and f'All {n} fast chargers' in g.inner_text('main') and km==sorted(km) and km[-1]<=D0,(n,km[-3:],D0));names=' | '.join(g.locator('.all b').all_inner_texts());st=g.locator('.stops li:not(.end) h3').all_inner_texts();t(s+' the stops are on it',st and all(x in names for x in st),st)
            t(s+' links are easy to tap',g.evaluate("[...document.querySelectorAll('.btn,.more a')].every(e=>e.getBoundingClientRect().height>=44)"))
        c.close()
    t('asks nobody else but Google for the letters',asked<={'fonts.googleapis.com','fonts.gstatic.com'},asked)
    # ---------- the links open the same trip in the planner ----------
    c=ctx(390);q=page(c,U);nums=lambda s:re.sub(r'\s+',' ',s)
    def plan(h):
        q.evaluate("h=>{location.hash=h}",h);q.wait_for_function("document.querySelector('#out')&&!document.querySelector('#out').hidden&&!location.hash");s=nums(q.inner_text('#sum'));time=re.match(r'(\d+ h \d+ min)',s)[1];st=q.locator('#list li:not(.end) h3').all_inner_texts();st=[] if st==['No charging needed'] else st
        return {'time':time,'stops':st,'charge':(re.search(r'(₹[\d,]+) charging',s) or [0,'₹0'])[1],'arr':re.search(r'arrive with (\d+%)',s)[1],'msg':q.inner_text('#msg'),'tag':q.inner_text('#cards [aria-pressed=true]') if q.locator('#cards [aria-pressed=true]').count() else '','ans':q.inner_text('#ans'),'car':q.input_value('#car'),'sum':s}
    g=page(c,U+SL[0]+'.html');n=0
    for x in T['trips']:
        s=x['slug'];g.goto(U+s+'.html',wait_until='load');box=[nums(v) for v in g.locator('.sum div').all_inner_texts()];h=lambda q0:g.locator(q0).first.get_attribute('href').split('#')[1]
        r=plan(h('.btn'));stops=g.locator('.stops').first.locator('li:not(.end) h3').all_inner_texts() if not box[1].startswith('0') else [];n+=1
        t(s+' the same plan as in the planner',box[0]==r['time']+' in total' and stops==r['stops'] and int(box[1].split()[0])==len(r['stops']) and (box[2]==r['charge']+' charging on the way' if r['stops'] else box[2]==r['arr']+' left when you arrive'),(box,r));t(s+' recommended',r['tag'].startswith('Recommended') or not r['tag'],r['tag']);t(s+' the line above it','Choose your own car above' in r['msg'],r['msg']);t(s+' the car',r['car']==T['main'][0])
        said=g.locator('main h2 + p').first.inner_text();a=nums(r['ans']);t(s+' says what the planner says',(said.split('. ',1)[1] in a) if r['stops'] else 'without charging on the way' in said and 'without charging on the way' in a,(said,a))
        t(s+' every charger stop says check first',"haven't confirmed" in g.inner_text('.go'));arr=re.search(r'arrives with (\d+%)',g.inner_text('header'));t(s+' the top says the same',r['time'] in g.inner_text('header') and (not arr or arr[1]==r['arr']))
        if not r['stops']:
            r2=plan(g.locator('tr[data-car="Tata Tiago EV"] a').get_attribute('href').split('#')[1]);t(s+' the small battery',g.locator('.stops').first.locator('li:not(.end) h3').all_inner_texts()==r2['stops'],r2)
        rows=g.locator('tbody tr').count();t(s+' eight cars',rows==8)
        for i in range(rows):
            R=g.locator('tbody tr').nth(i);v=R.locator('td').all_inner_texts();r=plan(R.locator('a').get_attribute('href').split('#')[1]);n+=1
            t(f"{s} {R.get_attribute('data-car')}",v==[str(len(r['stops']) or 'None'),r['time'],r['charge']] and r['car']==R.get_attribute('data-car'),(v,r['stops'],r['time'],r['charge']))
        a=g.locator('main a',has_text='Open the way back');r=plan(a.get_attribute('href').split('#')[1]);tx=a.locator('xpath=../preceding-sibling::p[1]').inner_text();n+=1
        t(s+' the way back',r['time'] in tx and all(y in tx for y in r['stops']) and (f"{len(r['stops'])} charging stop" in tx if r['stops'] else 'no charging' in tx and r['arr'] in tx),(tx,r))
    t('links tried',n==100,n)
    # ---------- from a page to the planner and back ----------
    g.goto(U+SL[0]+'.html',wait_until='load');g.click('.btn');g.wait_for_selector('#out',state='visible');t('a tap on the button opens the trip',g.input_value('#from')=='Mumbai' and g.input_value('#to')=='Goa (Panaji)' and '#' not in g.url and 'Choose your own car above' in g.inner_text('#msg'),g.url)
    g.click('#share') if 0 else None;t('the popular trips are gone then',not g.locator('#pop').is_visible())
    q2=page(ctx(390),U);l=q2.locator('#pop a');t('popular trips on the first page',l.count()==10 and [l.nth(i).get_attribute('href') for i in range(10)]==[s+'.html' for s in SL] and l.nth(3).inner_text()=='Delhi to Jaipur' and l.first.is_visible());t('they can be tapped',q2.evaluate("[...document.querySelectorAll('#pop a')].every(e=>e.getBoundingClientRect().height>=44)"))
    q2.click('#talk');q2.wait_for_function('document.documentElement.lang==="hi"');x=q2.inner_text('#pop');t('in Hindi','लोकप्रिय यात्राएँ' in x and 'Mumbai से Goa' in x and ' to ' not in x,x)
    q2.evaluate("h=>{location.hash=h}",re.search(r'class="btn" href="\./#([^"]+)"',open(f'{D}/{SL[3]}.html',encoding='utf8').read())[1].replace('&amp;','&'));q2.wait_for_selector('#out',state='visible');q2.wait_for_timeout(300);t('the line above the trip in Hindi','अपनी कार' in q2.inner_text('#msg') and not re.search('[a-z]{4}',q2.inner_text('#msg')),q2.inner_text('#msg'))
    q3=page(ctx(390),U+'#from=Mumbai&to=Pune&car=Tata+Nexon+EV&ver=45+kWh&age=1');q3.wait_for_selector('#out',state='visible');t('a link from a friend still says so','Someone shared this trip' in q3.inner_text('#msg'),q3.inner_text('#msg'))
    # The colours that were chosen on the first page
    g.evaluate("localStorage.setItem('plan-b-look','dark')");g.goto(U+SL[1]+'.html',wait_until='load');t('the chosen colours',g.evaluate("getComputedStyle(document.body).backgroundColor")=='rgb(34, 34, 38)')
    t('no errors',not er,er);b.close()
shutil.rmtree(D);print('checks passed',ok,'failed',len(bad))
for x in bad:print('  ✗',*x)
