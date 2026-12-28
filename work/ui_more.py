# Drivers' reports, share and save, stops on the way, the way back. With a pretend database and a pretend route service. usage: python3 ui_more.py out/test.html
import re,sys,os,json,time
from urllib.parse import unquote,unquote_plus
from playwright.sync_api import sync_playwright
from ui_lib import *
P=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'out/test.html');F='file://'+P;ok=0;bad=[]
def t(n,c,i=''):
    global ok
    if c:ok+=1
    else:bad.append((n,str(i)[:500]))
KEY=re.compile(r'^[A-Za-z0-9]+_[a-f0-9]+$')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h,dark in ((360,740,0),(1000,800,1)):
        T=f'{w} ';now=int(time.time()*1000);DAY=86400000;db={};st={'db':1,'osrm':1,'q':0,'put':[],'get':0};er=[]
        cx=b.new_context(viewport={'width':w,'height':h},color_scheme='dark' if dark else 'light',permissions=['clipboard-read','clipboard-write'] if 0 else []);cx.set_default_timeout(6000)
        def net(r):
            u=r.request.url;H={'access-control-allow-origin':'*','access-control-allow-methods':'GET,PUT'};js=lambda o,s=200:r.fulfill(status=s,headers=H,content_type='application/json',body=json.dumps(o))
            if 'firebasedatabase' in u:
                assert 'plan-b-test' in u,u
                if st['db']==0:return r.abort()
                if st['db']==2:return js({'error':'Permission denied'},401)
                if r.request.method=='OPTIONS':return r.fulfill(status=200,headers=H)
                if r.request.method=='GET':
                    st['get']+=1;m=re.search(r'/r\.json\?orderBy=%22t%22&startAt=(\d+)&limitToLast=5000$',u);assert m,u;return js({k:v for k,v in db.items() if v['t']>=int(m[1])} or None)
                k=re.search(r'/r/([^/]+)\.json$',u)[1];v=json.loads(r.request.post_data) # the same rules as data/firebase-rules.json
                good=r.request.method=='PUT' and KEY.match(k) and 17<len(k)<32 and set(v)=={'v','t'} and v['v'] in ('ok','down','no') and v['t']=={'.sv':'timestamp'}
                st['put'].append((k,v['v'],good))
                if not good:return js({'error':'Permission denied'},401)
                db[k]={'v':v['v'],'t':int(time.time()*1000)};return js(db[k])
            if 'routed-car' in u:st['q']+=1;return js(road(u)) if st['osrm'] else r.abort()
            if 'elevation' in u:return js({'elevation':[500]*len(re.search('latitude=([^&]+)',u).group(1).split(','))})
            r.abort()
        cx.route(lambda u:u.startswith('http'),net)
        def page(f=F,off=True):
            g=cx.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto(f,wait_until='domcontentloaded')
            if off:g.evaluate("planB.WIDE.off={has:()=>true,add(){},delete(){}}")
            return g
        def pick(g,i,v):g.click(f'#{i}Q');g.fill(f'#{i}Q',v);g.press(f'#{i}Q','Enter')
        def wait(g):g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);g.wait_for_timeout(60)
        seen=lambda g,q:g.locator(q).is_visible();wide=lambda g:g.evaluate('document.documentElement.scrollWidth')<=w
        def trip(g,a,z,car='nexon'):pick(g,'car',car);g.select_option('#ver','0');pick(g,'from',a);pick(g,'to',z);wait(g)
        ids=lambda g:g.eval_on_selector_all('#list li[id^=ck-]','l=>l.map(e=>e.id.slice(3))')
        lines=lambda g:g.locator('#list li:not(.end)').all_inner_texts()
        # ---------- 5. what drivers say ----------
        g=page();trip(g,'mumbai','bengaluru');A=ids(g);z=big(g);t(T+'no reports, no lines',g.locator('.word').count()==0 and st['get']==1,(g.locator('.word').count(),st['get']))
        x=g.locator('#list .ckb').first;t(T+'four buttons',x.locator('a,button').all_inner_texts()==['Reviews','Looks fine','It worked',"It's down"] and all(r[0]>=44 and r[1]<=0 for r in x.locator('a,button').evaluate_all('l=>l.map(e=>[e.getBoundingClientRect().height,e.scrollWidth-e.clientWidth])')) and wide(g),x.inner_text())
        db.update({f'{A[0]}_{"a"*16}':{'v':'ok','t':now-2*DAY},f'{A[0]}_{"b"*16}':{'v':'down','t':now-9*DAY},f'{A[0]}_{"c"*16}':{'v':'no','t':now},f'{A[0]}_{"d"*16}':{'v':'down','t':now-70*DAY},f'{A[1]}_{"a"*16}':{'v':'down','t':now-1*DAY},f'{A[2]}_{"f"*16}':{'v':'<img src=x onerror=alert(1)>','t':now},'zz9_'+'1'*16:{'v':'ok','t':now}})
        g.reload(wait_until='domcontentloaded');g.wait_for_timeout(500);x=g.locator('#list li[id^=ck-]');t(T+'it worked for a driver','✓ It worked for a driver 2 days ago. It worked for 1 of 2 drivers in the last 60 days.' in x.nth(0).inner_text(),x.nth(0).inner_text())
        t(T+'a driver said it was down','✕ A driver said it was down yesterday.' in x.nth(1).inner_text() and x.nth(1).locator('.word.down').count()==1,x.nth(1).inner_text());t(T+'nothing else gets in',g.locator('.word').count()==2 and g.locator('#list img').count()==0);t(T+'the plan stays the same',big(g)==z and ids(g)==A)
        x.nth(2).locator('[data-word]').click();g.wait_for_timeout(200);k=st['put'][-1];t(T+'it worked: sent',k[2] and k[1]=='ok' and k[0].startswith(A[2]+'_') and len(st['put'])==1,st['put']);v=x.nth(2).inner_text();t(T+'and shown','You said it worked today. Other drivers can see that.' in v and '✓ It worked' in v and '✓ Fine' in v and '1 of 4 checked' in g.inner_text('#ckP'),v+g.inner_text('#ckP'));t(T+'buttons still fit',wide(g))
        x.nth(3).locator('[data-word]').click();g.wait_for_timeout(200);t(T+'another number for another charger',st['put'][-1][0].split('_')[1]!=k[0].split('_')[1])
        x.nth(2).locator('[data-word]').click();g.wait_for_timeout(200);t(T+'taken back',st['put'][-1][:2]==(k[0],'no') and 'You said' not in x.nth(2).inner_text(),st['put'][-1])
        # no signal: it waits
        st['db']=0;n=len(st['put']);x.nth(2).locator('[data-word]').click();g.wait_for_timeout(200);t(T+'no signal: it waits','Other drivers will see that when you have a signal.' in x.nth(2).inner_text() and len(st['put'])==n,x.nth(2).inner_text())
        st['db']=1;g.evaluate("dispatchEvent(new Event('online'))");g.wait_for_timeout(300);t(T+'sent when the signal is back',st['put'][-1][:2]==(k[0],'ok') and len(st['put'])==n+1,st['put'][-1])
        # down when you're there: shared. Not left yet: only a new plan
        n=len(st['put']);here(g);g.wait_for_timeout(200);t(T+'down at the charger: sent',st['put'][-1][:2]==(st['put'][-1][0],'down') and st['put'][-1][0].startswith(A[0]+'_') and len(st['put'])==n+1 and "We've told other drivers too." in g.inner_text('#msg'),(st['put'][-1],g.inner_text('#msg')))
        y=g.locator('#list .ckb').first;t(T+'three buttons on the way',y.locator('a,button').all_inner_texts()==['Reviews','It worked',"I'm here, it's down"] and wide(g),y.inner_text());y.locator('[data-word]').click();g.wait_for_timeout(200);t(T+'it worked, on the way',st['put'][-1][1]=='ok' and '✓ It worked' in y.inner_text(),st['put'][-1])
        g.click('#undo');g.wait_for_timeout(200);t(T+'undo takes the report back',st['put'][-1][:2]==([q for q in st['put'] if q[1]=='down'][-1][0],'no') and big(g)==z,st['put'][-1])
        n=len(st['put']);g.locator('#list [data-ask]').first.click();g.click('#list .ask [data-v=down]');g.wait_for_timeout(200);t(T+'not left yet: not sent',len(st['put'])==n and A[0] not in ids(g),st['put'][n:])
        t(T+'every line passes the rules',all(q[2] for q in st['put']),[q for q in st['put'] if not q[2]])
        # refused, or broken: the page works on
        st['db']=2;g.locator('#list [data-word]').first.click();g.wait_for_timeout(300);t(T+'refused: not tried for ever',g.evaluate("Object.values(JSON.parse(localStorage.getItem('plan-b-word'))).every(m=>!m[3])"));st['db']=1;g.close()
        # the map page
        g=page('file://'+os.path.dirname(P)+'/map_test.html',False);g.wait_for_timeout(600);nm=g.evaluate("i=>C.find(c=>c.id===i).name",A[1]);g.evaluate("i=>{const c=C.find(c=>c.id===i);k=kMin()*2**9;ox=W/2-c.x*k;oy=H/2-c.y*k;move()}",A[1]);g.wait_for_timeout(500)
        x=g.locator(f'#list li:has([data-word="{A[1]}"])');t(T+'map: a driver said it was down','✕ A driver said it was down yesterday.' in x.inner_text() and nm in x.inner_text() and wide(g),x.inner_text());x.locator('[data-v=down]').click();g.wait_for_timeout(250);t(T+'map: sent',st['put'][-1][1]=='down' and st['put'][-1][2] and st['put'][-1][0].startswith(A[1]+'_') and 'You said it was down today' in x.inner_text() and x.locator('[data-v=down]').get_attribute('aria-pressed')=='true',(st['put'][-1],x.inner_text()))
        x.locator('[data-v=ok]').click();g.wait_for_timeout(250);t(T+'map: changed my mind',st['put'][-1][1]=='ok' and st['put'][-1][0]==st['put'][-2][0] and 'You said it worked today' in x.inner_text());x.locator('[data-v=ok]').click();g.wait_for_timeout(200);t(T+'map: taken back',st['put'][-1][1]=='no');g.close()
        # ---------- 6. share and save ----------
        g=page();g.evaluate("localStorage.clear()");g.evaluate("navigator.share=async d=>{window.sent=d}");trip(g,'mumbai','bengaluru');g.click('#cards button >> nth=1');z=big(g);A=ids(g);g.click('#share');g.wait_for_timeout(100);d=g.evaluate('window.sent')
        t(T+'share: what goes out',d['title']=='Plan B: Mumbai to Bengaluru' and d['text'].startswith('Mumbai to Bengaluru in a Tata Nexon EV: 1,') and '\n1. ' in d['text'] and 'Leave 7:00 am with 90%.' in d['text'] and 'from=Mumbai&to=Bengaluru&car=Tata+Nexon+EV' in d['url'],d);u=d['url'].split('#')[1];t(T+'nothing about places typed',g.inner_text('#linkNote')=='')
        q=page(F+'#'+u,False);q.wait_for_timeout(500);t(T+'the link opens the same plan',big(q)==z and ids(q)==A and q.input_value('#fromQ')=='Mumbai' and 'Someone shared this trip with you' in q.inner_text('#msg') and '#' not in q.url and wide(q),(big(q),z,q.inner_text('#msg')))
        q.click('#rest summary');q.select_option('#ppl','4');t(T+'the line goes when you change something',q.inner_text('#msg')=='');q.close()
        # with a charger taken out, a limit and a part of the city
        g.locator('#list [data-ask]').first.click();g.click('#list .ask [data-v=down]');g.wait_for_timeout(800);g.select_option('#fromA','Thane');g.click('#share');g.wait_for_timeout(100);z=big(g);d=g.evaluate('window.sent');q=page(F+'#'+d['url'].split('#')[1],False);q.wait_for_timeout(500);t(T+'left-out chargers and the part of the city go along',big(q)==z and q.input_value('#fromA')=='Thane' and A[0] in d['url'] and A[0] not in ids(q) and 'Left out, because you marked' in q.inner_text('#ckOut'),(big(q),z,d['url'],q.inner_text('#ckOut')));q.close()
        # no share sheet: copy, and without that a box to copy from
        g.evaluate("navigator.share=undefined;Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async t=>{window.copied=t}}})");g.click('#share');g.wait_for_timeout(100);t(T+'copied','Copied' in g.inner_text('#keepNote') and '#from=' in g.evaluate('window.copied'));g.evaluate("Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async()=>{throw 1}}})");g.click('#share');g.wait_for_timeout(100);t(T+'a box to copy from','#from=' in g.input_value('#linkBox') and wide(g))
        # saved
        t(T+'no saved trips yet',not seen(g,'#saved'));g.click('#save');t(T+'saved',seen(g,'#saved') and g.inner_text('#savedN')=='Your saved trips (1)' and g.inner_text('#save')=='✓ Saved' and 'Saved on this phone' in g.inner_text('#keepNote'),g.inner_text('#keepNote'));g.click('#wayBack');g.wait_for_timeout(100)
        t(T+'the way back',g.input_value('#fromQ')=='Bengaluru' and g.input_value('#toQ')=='Mumbai' and g.input_value('#toA')=='Thane' and 'from Bengaluru to Thane, Mumbai' in g.inner_text('#via') and 'This is the way back, starting with 90% battery' in g.inner_text('#msg') and g.inner_text('#save')=='Save this trip',(g.inner_text('#via'),g.inner_text('#msg')))
        g.click('#save');g.close();g=page();t(T+'still there after closing the page',g.inner_text('#savedN')=='Your saved trips (2)');g.click('#saved summary');x=g.locator('#savedL li');t(T+'the list',['Bengaluru to Thane' in x.nth(0).inner_text(),'Thane to Bengaluru' in x.nth(1).inner_text(),'Tata Nexon EV, 1,' in x.nth(1).inner_text()]==[True]*3 and wide(g),x.all_inner_texts())
        x.nth(1).locator('[data-open]').click();g.wait_for_timeout(200);t(T+'opens a saved trip',big(g)==z and g.inner_text('#save')=='✓ Saved' and g.inner_text('#msg')=='',(big(g),z,g.inner_text('#msg')));g.locator('#savedL .x').nth(0).click();t(T+'removes one',g.inner_text('#savedN')=='Your saved trips (1)');g.click('#save');t(T+'and the last one',not seen(g,'#saved') and g.inner_text('#save')=='Save this trip')
        # a typed place, and a bad link
        g.evaluate("()=>{const n=planB.addSpot({n:'12 Secret Lane, Karad',s:'Maharashtra',p:[17.289,74.182]});const f=document.getElementById('from');f.value=n;f.dispatchEvent(new Event('input',{bubbles:true}))}");wait(g);t(T+'warns about the exact place','only send it to people you trust' in g.inner_text('#linkNote'),g.inner_text('#linkNote'));g.evaluate("navigator.share=async d=>{window.sent=d}");g.click('#share');g.wait_for_timeout(100);d=g.evaluate('window.sent');z=big(g);u=d['url'].split('#')[1];q=page(F+'#'+u,False);wait(q);t(T+'a typed place opens at the same spot',big(q)==z and '12 Secret Lane, Karad' in q.inner_text('#via') and q.evaluate("planB.SPOT['12 Secret Lane, Karad']")==[17.289,74.182],(big(q),z,q.inner_text('#via')))
        q.evaluate("location.hash='from=Pune&to=Mumbai<img src=x onerror=window.hit=1>&car=Tata+Nexon+EV'");q.wait_for_timeout(300);t(T+'a bad link changes nothing','12 Secret Lane' in q.inner_text('#via'));q.evaluate("location.hash='from='+encodeURIComponent('<img src=x onerror=window.hit=1>\"@18.5@73.8')+'&to='+encodeURIComponent('<b>X</b>@17.2,74.1@<img src=x onerror=window.hit=1>')+'&car=Tata+Nexon+EV&ver=zzz&soc=9e9&out=<b>,h1733&plan=<img src=x onerror=window.hit=1>'");q.wait_for_timeout(400)
        q.evaluate("location.hash='from='+encodeURIComponent('<img src=x onerror=window.hit=1>@18.5,73.8@<i>')+'&to=Mumbai&car=Tata+Nexon+EV&soc=9e9&plan=<img src=x onerror=window.hit=1>'");wait(q);t(T+'no code from a link',q.evaluate('window.hit')is None and q.locator('main img,main b b,#via i').count()==0 and q.input_value('#soc')=='90',(q.inner_text('#via'),q.input_value('#soc')));q.close();g.close()
        # ---------- 7. a stop on the way ----------
        g=page();trip(g,'mumbai','bengaluru');z=big(g);t(T+'no stop yet',not seen(g,'#m1B') and g.inner_text('#addMid')=='+ Add a stop on the way');g.click('#addMid');t(T+'the box opens',seen(g,'#m1Q') and big(g)==z and wide(g));pick(g,'m1','kolhapur');x=g.locator('#list li.mid');t(T+'with a stop',x.count()==1 and re.search(r'Your stop\. Arrive [\d:]+ [ap]m with \d+%, leave [\d:]+ [ap]m',x.inner_text()) is not None and 'with a stop in Kolhapur' in g.inner_text('#via') and 'total, with 1 h 0 min where you stop' in g.inner_text('#sum') and wide(g),(x.all_inner_texts(),g.inner_text('#sum')))
        q=[int(a[0]*60+a[1]) for a in [tuple(map(int,re.findall(r'\d+',v)[:2])) for v in (z[0],big(g)[0])]];t(T+'an hour longer, give or take a charge',30<=q[1]-q[0]<=100,(z,big(g)))
        g.select_option('#m1S','0');t(T+'just driving through','On your way, ' in x.inner_text() and 'where you stop' not in g.inner_text('#sum'),x.inner_text());g.select_option('#m1S','600');g.select_option('#m1C','100');t(T+'charging there',re.search(r'Charge there from \d+% to 100%\. For that you need a home charger of about 7 kW\.',x.inner_text()) is not None,x.inner_text());g.select_option('#m1S','30');t(T+'too short for that',x.locator('.low').count()==1 and "can't charge that fast" in x.inner_text(),x.inner_text());g.select_option('#m1S','600')
        m=[unquote(v) for v in g.eval_on_selector_all('#maps a,#legList a','l=>l.map(a=>a.href)')];t(T+'the stop is in the links',any('/Kolhapur, Maharashtra/' in v for v in m) and any('destination=Kolhapur, Maharashtra' in v for v in m),m);t(T+'and in the driving time link','/Mumbai, Maharashtra/Kolhapur, Maharashtra/Bengaluru, Karnataka/' in unquote(g.locator('#chk a').get_attribute('href')),g.locator('#chk a').get_attribute('href'))
        z=big(g);L=lines(g);g.reload(wait_until='domcontentloaded');g.wait_for_timeout(300);t(T+'stays after a reload',big(g)==z and lines(g)==L and seen(g,'#m1Q') and g.input_value('#m1Q')=='Kolhapur',(big(g),z));g.evaluate("planB.WIDE.off={has:()=>true,add(){},delete(){}}")
        g.evaluate("navigator.share=async d=>{window.sent=d}");g.click('#share');g.wait_for_timeout(100);d=g.evaluate('window.sent');t(T+'shared with the stop','Stop in Kolhapur: arrive' in d['text'] and 'stop=Kolhapur*600*100' in unquote(d['url']),d);q=page(F+'#'+d['url'].split('#')[1],False);q.wait_for_timeout(300);t(T+'and opened with it',big(q)==z and lines(q)==L,(big(q),z));q.close()
        # down on the way, and a battery reading, before and after the stop
        n=g.inner_text('#list h3 >> nth=1');here(g);t(T+'rerouted, and the stop stays',f'{n} is down' in g.inner_text('#msg') and x.count()==1 and wide(g),g.inner_text('#msg'));g.click('#undo');t(T+'undo',big(g)==z)
        g.evaluate("document.querySelector('#now').open=true");g.select_option('#nowAt','road');g.fill('#nowKm','600');g.fill('#nowSoc','70');g.click('#nowGo');v=g.inner_text('#msg');t(T+'a reading after the stop','Plan updated from 70%' in v and 'Kolhapur' not in ' '.join(g.eval_on_selector_all('#legList a','l=>l.map(a=>a.textContent)')) and x.count()==1,(v,g.inner_text('#legList')));g.click('#undo');t(T+'undo that',big(g)==z)
        # more stops, and taking them out again
        g.click('#addMid');pick(g,'m2','hubballi');t(T+'two stops',x.count()==2 and 'with stops in Kolhapur and Hubballi' in g.inner_text('#via') and g.inner_text('#addMid')=='+ Add another stop',g.inner_text('#via'));g.click('#wayBack');g.wait_for_timeout(100);t(T+'the way back has them the other way round',g.input_value('#m1Q')=='Hubballi' and g.input_value('#m2Q')=='Kolhapur' and g.input_value('#m2C')=='100' and 'with stops in Hubballi and Kolhapur' in g.inner_text('#via'),g.inner_text('#via'));g.click('#swap');g.click('#addMid');t(T+'three at most',seen(g,'#m3Q') and not seen(g,'#addMid'));g.press('#m3Q','Escape');g.click('#m3B .x');g.click('#m1B .x');t(T+'the next one moves up',g.input_value('#m1Q')=='Hubballi' and not seen(g,'#m2B') and x.count()==1 and 'with a stop in Hubballi' in g.inner_text('#via'),g.inner_text('#via'));g.click('#m1B .x');t(T+'back to the plain trip',x.count()==0 and 'with a stop' not in g.inner_text('#via') and g.inner_text('#addMid')=='+ Add a stop on the way')
        # the same town, and a round trip
        g.click('#addMid');pick(g,'m1','mumbai');t(T+'a stop in the same town','has to be in another town' in g.inner_text('#msg') and not seen(g,'#out'),g.inner_text('#msg'));pick(g,'m1','pune');pick(g,'to','mumbai');t(T+'there and back again',seen(g,'#out') and 'from Mumbai to Mumbai, with a stop in Pune' in g.inner_text('#via'),g.inner_text('#via')+g.inner_text('#msg'))
        # a stop off our own highways: looked-up roads for both parts, and the same plan after a reload without asking again
        pick(g,'to','bengaluru');pick(g,'m1','guhagar');wait(g);t(T+'a stop off our highways',seen(g,'#out') and 'with a stop in Guhagar' in g.inner_text('#via') and 'open map data' in g.text_content('#costNote'),g.inner_text('#via')+g.inner_text('#msg'));z=big(g);L=lines(g);n=st['q'];g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);t(T+'the same after a reload, with no new questions',big(g)==z and lines(g)==L and st['q']==n,(big(g),z,st['q']-n))
        st['osrm']=0;pick(g,'m1','harnai');g.wait_for_function("!/Finding|Checking/.test(document.querySelector('#msg').innerText)",timeout=90000);t(T+'no road service',"couldn't get the road" in g.inner_text('#msg'),g.inner_text('#msg'));st['osrm']=1;g.click('#again');wait(g);t(T+'try again','with a stop in Harnai' in g.inner_text('#via'),g.inner_text('#via'));g.evaluate("()=>{const n=planB.addSpot({n:'Port Blair Jetty, Port Blair',s:'Andaman and Nicobar Islands',p:[11.67,92.74]});const f=document.getElementById('m1');f.value=n;f.dispatchEvent(new Event('input',{bubbles:true}))}");wait(g);t(T+'no road there','Not possible by road' in g.inner_text('#msg') and "There's no road to the Andaman" in g.inner_text('#msg'),g.inner_text('#msg'))
        t(T+'no sideways scroll at the end',wide(g));t(T+'no errors',not er,er);cx.close()
    b.close()
print(f'checks passed {ok} failed {len(bad)}');[print('FAILED',*x,sep=' | ') for x in bad];sys.exit(1 if bad else 0)
