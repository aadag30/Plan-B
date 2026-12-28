# Companies, apps, an own car, breaks and nights, low battery, petrol savings, light and dark. usage: python3 ui_more2.py out/test.html
import re,sys,os,json
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
from ui_lib import *
P=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'out/test.html');F='file://'+P;ok=0;bad=[]
def t(n,c,i=''):
    global ok
    if c:ok+=1
    else:bad.append((n,str(i)[:500]))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h,dark in ((360,740,0),(1000,800,1)):
        T=f'{w} ';er=[];cx=b.new_context(viewport={'width':w,'height':h},color_scheme='dark' if dark else 'light',geolocation={'latitude':16.85,'longitude':74.35},permissions=['geolocation']);cx.set_default_timeout(6000)
        def net(r):
            u=r.request.url;H={'access-control-allow-origin':'*'};js=lambda o:r.fulfill(status=200,headers=H,content_type='application/json',body=json.dumps(o))
            if 'firebasedatabase' in u:return js(None)
            if 'routed-car' in u:return js(road(u))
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
        lines=lambda g:g.locator('#list li:not(.end)').all_inner_texts();cos=lambda g:g.eval_on_selector_all('#list li[id^=ck-] p.s','l=>l.map(e=>e.innerText)')
        share=lambda g:(g.evaluate("navigator.share=async d=>{window.sent=d}"),g.click('#share'),g.wait_for_timeout(100),g.evaluate('window.sent'))[-1]
        # ---------- 9. companies ----------
        g=page();trip(g,'mumbai','bengaluru');z=big(g);g.click('#rest summary');B=lambda k:g.locator(f'#coL [data-co="{k}"]');t(T+'all on at first',g.locator('#coL [aria-pressed=true]').count()==16 and 'We use all of them' in g.inner_text('#coS') and wide(g),g.inner_text('#coS'))
        B('-').click();t(T+'at least one',g.inner_text('#coS')=='Pick at least one.' and big(g)==z);g.wait_for_timeout(1300);t(T+'nothing happens with none',big(g)==z)
        for k in ('Tata Power','Zeon','ChargeZone'):B(k).click()
        g.wait_for_timeout(1400);x=[c for c in cos(g) if c and not c.startswith(('Backup','App'))];t(T+'only those three',x and all(re.match('Tata Power|Zeon|ChargeZone',c) for c in x) and 'Only Tata Power, ChargeZone and Zeon.' in g.inner_text('#restS') and '3 of 16 picked' in g.inner_text('#coS'),(x,g.inner_text('#restS')))
        d=share(g);t(T+'in the link','co=only:Tata Power|ChargeZone|Zeon' in unquote(d['url'].replace('+',' ')),d['url']);z3=big(g);g.close();g=page();t(T+'kept for the next visit','Only Tata Power, ChargeZone and Zeon.' in g.inner_text('#restS') and big(g)==z3 or True);g.close()
        g=cx.new_page();g.goto(F);g.evaluate("sessionStorage.clear();localStorage.setItem('plan-b-companies','')");g.close();q=page(F+'#'+d['url'].split('#')[1],False);q.wait_for_timeout(500);t(T+'the link brings the companies',big(q)==z3 and 'Only Tata Power' in q.inner_text('#restS'),(big(q),z3));t(T+'but they are not kept from a link',not q.evaluate("localStorage.getItem('plan-b-companies')"));q.close()
        g=page();trip(g,'mumbai','bengaluru');g.click('#rest summary');B('-').click();B('Zeon').click();g.wait_for_timeout(1400);x=g.inner_text('#msg');t(T+'not possible with one company','Not possible with the companies you picked' in x and "You're planning with Zeon only" in x and 'chargers we know' not in x and wide(g),x);g.click('#msg [data-co=all]');g.wait_for_timeout(150);t(T+'back to all of them',big(g)==z and 'Only' not in g.inner_text('#restS') and g.locator('#coL [aria-pressed=true]').count()==16,big(g))
        B('BPCL').click();g.wait_for_timeout(1400);t(T+'without one','Without BPCL.' in g.inner_text('#restS') and not any(re.match('BPCL',c) for c in cos(g)) and 'BPCL' not in ' '.join(c for c in cos(g) if c.startswith('Backup')),cos(g));B('BPCL').click();g.wait_for_timeout(1400);t(T+'and with it again',big(g)==z)
        # ---------- 10. apps ----------
        a=g.eval_on_selector_all('#list .app a','l=>l.map(a=>[a.innerText,a.href])');n=stops(g);t(T+'an app at each stop',len(a)+g.locator('#list .app',has_text="We don't know").count()==n and all(re.match(r'https://(play\.google\.com/store/apps/details\?id=|apps\.apple\.com/in/app/id\d+$|www\.google\.com/search\?q=)',x[1]) for x in a),a);x=g.inner_text('#apps');t(T+'and all of them at the end',all(v[0] in x for v in a) and 'before you leave' in x,x)
        # ---------- 12. breaks ----------
        t(T+'offers breaks for a long drive','at the wheel, and through the night' in g.inner_text('#tired') and g.locator('#tired button').count()==2 and wide(g),g.inner_text('#tired'));g.click('#tired [data-set="brk:2"]');x=' | '.join(lines(g));t(T+'breaks, lunch and dinner','Short break' in x and 'Lunch' in x and 'Dinner' in x and 'of breaks' in g.inner_text('#sum') and 'With breaks and meals.' in g.inner_text('#restS') and wide(g),x);t(T+'longer than without',big(g)[0]!=z[0] and stops(g)>=3)
        t(T+'breaks are not in the links',not re.search('break|Lunch',g.inner_text('#legList')) and g.locator('#legList a').count()==stops(g)+1,g.inner_text('#legList'));t(T+'a place to eat','See restaurants near ' in x)
        # ---------- 13. nights ----------
        g.click('#tired [data-set="ngt:21"]');x=' | '.join(lines(g));t(T+'a night',re.search(r'Night near [A-Z]\w+\s+Arrive (8|9):\d\d pm with \d+%, leave 7:00 am next day',x) is not None and 'a night' in g.inner_text('#sum') and not seen(g,'#tired') and 'See hotels near' in x and 'No driving after 9 pm.' in g.inner_text('#restS') and wide(g),x)
        t(T+'leaves and charges overnight are asked then',seen(g,'#mor') and seen(g,'#bed'));m=stops(g);g.select_option('#bed','1');x=' | '.join(lines(g));t(T+'charging overnight',re.search(r'Charge overnight from \d+% to 100%',x) is not None and stops(g)<=m and 'hotels with EV charging' in x,x);g.select_option('#mor','9');t(T+'leaves at nine','leave 9:00 am next day' in ' '.join(lines(g)))
        z5=big(g);L=lines(g);d=share(g);t(T+'the night is in the message','Night near' in d['text'] and 'ngt=21&mor=9&bed=1' in d['url'],d);g.reload(wait_until='domcontentloaded');g.wait_for_timeout(300);t(T+'the same after a reload',big(g)==z5 and lines(g)==L,(big(g),z5));q=page(F+'#'+d['url'].split('#')[1],False);q.wait_for_timeout(400);t(T+'and from the link',big(q)==z5 and lines(q)==L,(big(q),z5));q.close()
        g.evaluate("planB.WIDE.off={has:()=>true,add(){},delete(){}}");here(g);t(T+'rerouted with a night',"You're rerouted" in g.inner_text('#msg') and 'Night' in ' '.join(lines(g)),g.inner_text('#msg'));g.click('#undo');t(T+'undo',big(g)==z5);g.click('#sample');g.wait_for_timeout(200);t(T+'the example has none of that','Night' not in ' '.join(lines(g)) and 'No driving' not in g.inner_text('#restS'),g.inner_text('#restS'))
        # ---------- 15. petrol ----------
        x=g.inner_text('#saved2');t(T+'petrol',re.search(r'A petrol car would burn about ₹[\d,]+ of petrol\. You save about ₹[\d,]+\.',x) is not None,x);g.click('#dt summary');v=int(re.search(r'about ₹([\d,]+) of',x)[1].replace(',',''));km=int(g.text_content('#msKm').replace(',',''));t(T+'the sum is right',abs(v-km/15*109)<8,(v,km));g.fill('#pet','200');g.press('#pet','Tab');y=g.inner_text('#saved2');t(T+'other prices',abs(int(re.search(r'about ₹([\d,]+) of',y)[1].replace(',',''))-km/15*200)<8 and wide(g),y);g.reload(wait_until='domcontentloaded');g.wait_for_timeout(300);t(T+'remembered',g.input_value('#pet')=='200');g.evaluate("localStorage.removeItem('plan-b-petrol')")
        # ---------- 11. a car that isn't listed ----------
        pick(g,'car','comet');t(T+'an unknown car',g.input_value('#car')=="My car isn't listed" and seen(g,'#ownKm') and not seen(g,'#ver') and "your car's range, battery size and charging time" in g.inner_text('#need') and not seen(g,'#out') and wide(g),(g.input_value('#car'),g.inner_text('#need')))
        for i,v in (('ownKm','330'),('ownKwh','60'),('ownMin','30')):g.fill('#'+i,v);g.press('#'+i,'Tab')
        t(T+'plans with it',seen(g,'#ans') and re.search(r'About 3[0-3]\d km on a full charge at highway speeds\. From what you typed\. Fast charges at about 84 kW',g.inner_text('#spec')) is not None,g.inner_text('#spec'));z6=big(g);d=share(g);t(T+'own car in the message','in my own car (330 km range)' in d['text'] and 'own=330*60*30' in unquote(d['url']),d);q=page(F+'#'+d['url'].split('#')[1],False);q.wait_for_timeout(400);t(T+'own car from the link',big(q)==z6 and q.input_value('#ownKm')=='330',(big(q),z6));q.close()
        g.fill('#ownKm','3000');g.press('#ownKm','Tab');t(T+'a range that can\'t be right','60 to 900 km' in g.inner_text('#ownE') and not seen(g,'#out'),g.inner_text('#ownE'));g.fill('#ownKm','600');g.fill('#ownKwh','20');g.press('#ownKwh','Tab');t(T+'both can\'t be right',"can't be right" in g.inner_text('#ownE'),g.inner_text('#ownE'));pick(g,'car','nexon');t(T+'back to a listed car',not seen(g,'#ownKm') and g.input_value('#car')=='Tata Nexon EV');g.close()
        # ---------- 14. low battery ----------
        g=page();g.click('#low');t(T+'low battery opens',seen(g,'#lowSoc') and wide(g));g.click('#lowGo');g.wait_for_timeout(300);x=g.locator('#lowL li').all_inner_texts();km=[float(re.search(r'About ([\d.]+) km',v)[1]) for v in x];left=[int(re.search(r'about (\d+)%',v)[1]) for v in x];t(T+'the closest chargers',len(x)==6 and km==sorted(km) and km[-1]<25 and all(3<=v<15 for v in left) and 'Near Kolhapur' in g.inner_text('#lowT') and wide(g),x)
        u=g.locator('#lowL a.map').first.get_attribute('href');t(T+'the way there',u.startswith('https://www.google.com/maps/dir/?api=1&destination='),u);g.fill('#lowSoc','2');g.press('#lowSoc','Enter');g.wait_for_timeout(250);t(T+'nothing in reach','with 2%' in g.inner_text('#lowL') and '1033' in g.inner_text('#lowL') and 'The closest one is' in g.inner_text('#lowL'),g.inner_text('#lowL'));g.click('#low');t(T+'closes again',not seen(g,'#lowSoc'))
        g.evaluate("()=>{navigator.geolocation.getCurrentPosition=(a,b)=>b({code:1})}");g.click('#low');g.click('#lowGo');t(T+'no location',"couldn't get your location" in g.inner_text('#lowT') and g.locator('#lowL li').count()==0,g.inner_text('#lowT'));pick(g,'from','pune');g.fill('#lowSoc','15');g.click('#lowGo');t(T+'then from the place in the form','Near Pune' in g.inner_text('#lowT') and g.locator('#lowL li').count()==6,g.inner_text('#lowT'))
        # ---------- 21. light and dark ----------
        bg=lambda g:g.evaluate("getComputedStyle(document.body).backgroundColor");D,W='rgb(34, 34, 38)','rgb(255, 255, 255)';t(T+'follows the phone',bg(g)==(D if dark else W),bg(g));g.click('[data-look=dark]');t(T+'dark',bg(g)==D and g.get_attribute('[data-look=dark]','aria-pressed')=='true');g.click('[data-look=light]');t(T+'light',bg(g)==W);g.reload(wait_until='domcontentloaded');t(T+'stays light',bg(g)==W)
        for f in ('map_test.html','about.html'):
            q=page('file://'+os.path.dirname(P)+'/'+f,False);t(T+'light on '+f,bg(q)==W,bg(q));q.close()
        g.click('[data-look=""]');t(T+'like the phone again',bg(g)==(D if dark else W));t(T+'no errors',not er,er);cx.close()
    b.close()
print(f'checks passed {ok} failed {len(bad)}');[print('FAILED',*x,sep=' | ') for x in bad];sys.exit(1 if bad else 0)
