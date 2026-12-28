# "Check before you leave", pressed like a driver would, with a pretend route service. usage: python3 check_test.py out/test.html
import sys,json
src=open('ui_any.py',encoding='utf8').read();exec(src[:src.index('with sync_playwright()')])
H={'access-control-allow-origin':'*'};st={'osrm':1}
def net(r):
    u=r.request.url
    if 'routed-car' in u and 'overview=false&steps=true' not in u:st['n']=st.get('n',0)+1 # the one about newer roads isn't counted here: ui_more3.py does that
    if 'routed-car' in u:return r.fulfill(json=route(u,1),headers=H) if st['osrm']==1 or st['osrm']==2 and 'overview=false' not in u else r.abort() # 2: roads, but no distances to chargers
    if 'elevation' in u:return r.fulfill(json={'elevation':[300]*len(re.search('latitude=([^&]+)',u)[1].split(','))},headers=H)
    return r.abort()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,dark in ((360,0),(1000,0),(390,1)):
        cx=b.new_context(viewport={'width':w,'height':800},color_scheme='dark' if dark else 'light',has_touch=w<700);cx.set_default_timeout(6000);cx.add_init_script(OPEN);cx.route(lambda u:u.startswith('http'),net);er=[]
        def page(init=''):
            g=cx.new_page();g.on('pageerror',lambda e:er.append(str(e)))
            if init:g.add_init_script(init)
            g.goto(F,wait_until='domcontentloaded');return g
        def own(g):g.evaluate("planB.WIDE.off={has:()=>true,add(){}}") # stay on our own highways
        def ready(g):
            g.wait_for_timeout(60)
            for _ in range(400):
                if not re.search('Finding the real road|Checking the chargers',g.inner_text('#msg')):return
                g.wait_for_timeout(150)
        def trip(g,a,z,car='nexon',ver='0',soc='90',end='20',dep='07:00'):
            for i,v in (('car',car),('from',a),('to',z)):g.click(f'#{i}Q');g.fill(f'#{i}Q',v);g.press(f'#{i}Q','Enter')
            if g.locator('#verL').is_visible():g.select_option('#ver',ver)
            if g.locator('#ageL').is_visible():g.select_option('#age',index=1)
            for k,v in dict(dep=dep,ppl='2',bag='0',soc=soc,end=end).items():g.select_option('#'+k,v)
            ready(g)
        rows=lambda g:g.eval_on_selector_all('#list li:has([data-ask])','l=>l.map(e=>e.id.slice(3))');lst=lambda g:g.eval_on_selector_all('#list li[id^=ck-]','l=>l.map(e=>e.id.slice(3))')
        def press(g,v,n=0):
            g.wait_for_timeout(720)
            if v=='ok':g.locator('#list [data-v=ok]').nth(n).click()
            else:g.locator('#list [data-ask]').nth(n).click();g.click('#list .ask [data-v=down]');ready(g)
        food=lambda x:re.sub(r"Looking at the map… |The map service isn't answering right now\. ",'',x) # that part answers when it likes
        whole=lambda g:[food(g.inner_text(x)) for x in ('#sum','#list','#cards','#via','#ans')]
        T=f'{w} '
        g=page();t(T+'nothing before a plan',not g.locator('#ckP').is_visible())
        own(g);trip(g,'bengaluru','hyderabad');a=whole(g);n=len(rows(g))
        t(T+'a row for each stop',rows(g)==lst(g) and n>1 and g.locator('#ckP').is_visible(),(rows(g),lst(g)))
        z=g.eval_on_selector_all('#list a[data-at]','l=>l.map(a=>[a.href,a.target,a.rel])');t(T+'links to the reviews',len(z)==n and all(re.match(r'https://www\.google\.com/maps/search/(EV\+charging\+station/@[\d.]+,[\d.]+,17z|\?api=1&query=)',x[0]) and x[1:]==['_blank','noopener'] for x in z),z)
        t(T+'count at first',g.inner_text('#ckP')==f'0 of {n} checked' and f'Check your {n} stops before you leave' in g.inner_text('#ans') and "haven't checked your" in g.inner_text('#ckGo'),(g.inner_text('#ckP'),g.inner_text('#ans'),g.inner_text('#ckGo')))
        t(T+'the link at the top leads there',g.get_attribute('#ckTop','href')=='#ck' and g.get_attribute('#ckGo a','href')=='#ck')
        # buttons: big enough for a thumb, on one line, and they don't move
        z=g.eval_on_selector_all('#list .ckb','l=>l.map(e=>[...e.children].map(c=>{const r=c.getBoundingClientRect();return [r.top,r.height,r.width,c.scrollWidth-c.clientWidth]}))');t(T+'buttons fit',all(len({round(y[0]) for y in x})==(2 if w<700 and len(x)==4 else 1) and all(y[1]>=44 and y[2]>=80 and y[3]<=0 for y in x) for x in z),z)
        g.locator('#list [data-v=ok]').first.scroll_into_view_if_needed();y0=g.evaluate("document.querySelector('#list [data-v=ok]').getBoundingClientRect().top");press(g,'ok');g.wait_for_timeout(120);y1=g.evaluate("document.querySelector('#list [data-v=ok]').getBoundingClientRect().top");t(T+'nothing jumps on a tick',abs(y1-y0)<1.5,(y0,y1))
        t(T+'ticked',g.get_attribute('#list [data-v=ok]','aria-pressed')=='true' and g.inner_text('#ckP')==f'1 of {n} checked' and g.locator('#list [data-v=ok]').first.inner_text()=='✓ Fine' and g.evaluate('document.activeElement.dataset.v')=='ok',g.inner_text('#ckP'))
        t(T+'a tick keeps the plan',whole(g)[0]==a[0] and whole(g)[2:4]==a[2:4]);press(g,'ok');t(T+'a second tap takes it back',g.inner_text('#ckP')==f'0 of {n} checked' and whole(g)==a)
        for j in range(n):press(g,'ok',j)
        t(T+'all checked',"You're ready to go" in g.inner_text('#ckP') and "You've checked" in g.inner_text('#ans') and "✓ You've checked" in g.inner_text('#ckGo'),(g.inner_text('#ckP'),g.inner_text('#ckGo')))
        # one is down
        r0=rows(g);nm=g.locator('#list h3').nth(n).inner_text();press(g,'down',n-1);m=g.inner_text('#ckMsg')
        t(T+'says what changed',m.startswith(nm+' is out.') and 'new plan from Bengaluru' in m and re.search(r'It takes|about as long',m) is not None,m)
        t(T+'gone from the plan',r0[-1] not in rows(g)+lst(g) and rows(g)==lst(g) and nm not in g.inner_text('#list') and nm in g.inner_text('#ckOut'),(r0,rows(g)))
        t(T+'the checked ones stay',set(r0[:-1])<=set(rows(g)) and g.locator('#list [aria-pressed=true]').count()==n-1,(r0,rows(g)))
        t(T+'it stays in view',abs(g.evaluate("document.getElementById('ck').getBoundingClientRect().top"))<30 and g.evaluate('document.activeElement.id')=='ckMsg',g.evaluate("document.getElementById('ck').getBoundingClientRect().top"))
        g.wait_for_timeout(720);g.click('#ckMsg button');ready(g);t(T+'undo',rows(g)==r0 and g.inner_text('#sum')==a[0] and g.inner_text('#via')==a[3] and 'counts again' in g.inner_text('#ckMsg') and not g.locator('#ckOut').is_visible(),g.inner_text('#ckMsg'))
        # a double tap only counts once
        g.wait_for_timeout(720);x=g.evaluate("""()=>{for(let i=0;i<2;i++){document.querySelector('#list [data-ask]')?.click();document.querySelector('#list .ask [data-v=down]')?.click()}return Object.values(planB.MINE).filter(m=>m[0]==='down').length}""");t(T+'a double tap counts once',x==1,x)
        g.wait_for_timeout(720);g.locator('#ckOut button').first.click();ready(g);t(T+'put it back from the list',rows(g)==r0,(r0,rows(g)))
        # the kind of plan stays
        k=g.eval_on_selector_all('#cards .tg','l=>l.map(e=>e.textContent)');i=next((i for i,x in enumerate(k) if 'Cheapest' in x),None);g.locator('#cards button').nth(i).click();t(T+'rows follow the plan',rows(g)==lst(g));press(g,'down');t(T+'still the cheapest','Cheapest' in g.inner_text('#cards [aria-pressed=true]'),g.inner_text('#cards'));g.wait_for_timeout(720);g.click('#ckMsg button');ready(g)
        # a time limit that no longer works is dropped, and that's said
        o=g.locator('#lim option').nth(1).get_attribute('value');g.select_option('#lim',o);x=0
        for _ in range(4):
            press(g,'down')
            if 'limit was removed' in g.inner_text('#ckMsg'):x=1;break
        t(T+'a limit',x==1 or g.input_value('#lim')==o,g.inner_text('#ckMsg'));g.wait_for_timeout(720)
        while g.locator('#ckOut button').count():g.locator('#ckOut button').first.click();ready(g);g.wait_for_timeout(720)
        g.select_option('#lim','0');g.select_option('#soc','85');g.select_option('#soc','90');t(T+'a change in the form clears the message',g.inner_text('#ckMsg')=='' and g.inner_text('#sum')==a[0],g.inner_text('#sum'))
        # on the way
        z=whole(g);g.fill('#nowSoc','45');g.click('#nowGo');t(T+'hidden on the way',not g.locator('#ckP').is_visible() and not g.locator('#ckGo').is_visible() and not g.locator('#ans').is_visible());here(g,-1);t(T+'no such button after a battery reading',g.locator('#notYet').count()==0);g.click('#undo');g.click('#undo');t(T+'back again',g.locator('#ckP').is_visible() and whole(g)[0]==z[0])
        id0=lst(g)[0];here(g);x=g.inner_text('#msg');t(T+'two names for two buttons',g.locator('#list [data-id]').first.inner_text()=="I'm here, it's down" and g.locator('#list [data-ask]').count()==0);t(T+'down on the way as before','rerouted' in x and "I haven't left yet" in x,x);g.click('#notYet');ready(g);t(T+'not left yet: planned from the start',g.inner_text('#msg')=='' and id0 not in rows(g) and 'is out' in g.inner_text('#ckMsg') and g.locator('#opts').is_visible(),g.inner_text('#ckMsg'))
        g.wait_for_timeout(720);g.click('#ckMsg button');ready(g);t(T+'and back',whole(g)[0]==z[0]);t(T+'no sideways scroll',g.evaluate('document.documentElement.scrollWidth')<=w,g.evaluate('document.documentElement.scrollWidth'))
        # loaded again by the phone
        press(g,'ok');press(g,'down',1);s0=whole(g);r1=rows(g);g.evaluate("document.querySelectorAll('#list a[data-at]')[1].addEventListener('click',e=>e.preventDefault())");g.locator('#list a[data-at]').nth(1).click()
        g.reload(wait_until='domcontentloaded');ready(g);t(T+'after a reload: same trip and marks',whole(g)==s0 and rows(g)==r1 and g.inner_text('#ckP').startswith('1 of') and g.locator('#ckOut button').count()==1,(s0[0],whole(g)[0],r1,rows(g)))
        g.fill('#nowSoc','50');g.click('#nowGo');s1=[food(g.inner_text(x)) for x in ('#msg','#sum','#list')];g.reload(wait_until='domcontentloaded');ready(g);t(T+'also on the way',[food(g.inner_text(x)) for x in ('#msg','#sum','#list')]==s1,(s1[0],g.inner_text('#msg')));g.click('#undo');t(T+'undo still works after that',whole(g)[0]==s0[0] and g.locator('#ckP').is_visible())
        # no stops, and a new trip: what's known about a charger stays
        trip(g,'mumbai','pune');t(T+'no stops, nothing to check',not g.locator('#ckP').is_visible() and not g.locator('#ckGo').is_visible() and g.locator('#ckTop').count()==0);trip(g,'bengaluru','hyderabad');t(T+'the marks are still there',g.locator('#ckOut button').count()==1 and '1 of' in g.inner_text('#ckP'),g.inner_text('#ckP'))
        g.close()
        # no plan without it
        g=page();own(g);trip(g,'jaipur','ajmer',car='tiago',ver='3',soc='20',end='80');n=0
        while g.locator('#ckP').is_visible() and n<40:press(g,'down');n+=1
        x=g.inner_text('#msg');t(T+'not possible without them','Not possible' in x and "That's without" in x and g.locator('#msg [data-ck]').count()>0,(n,x));t(T+'no sideways scroll there',g.evaluate('document.documentElement.scrollWidth')<=w)
        if g.locator('#msg [data-ck]').count():
            g.locator('#msg [data-ck]').last.click();ready(g);t(T+'put one back',g.locator('#ckP').is_visible() or 'Not possible' in g.inner_text('#msg'),g.inner_text('#msg'))
            for _ in range(60):
                q=g.locator('#msg [data-ck], #ckOut [data-ck]')
                if not q.count():break
                g.wait_for_timeout(720);q.first.click();ready(g)
            t(T+'all back',g.locator('#out').is_visible() and not g.evaluate('Object.keys(planB.MINE).length'),g.inner_text('#msg'))
        g.close()
        # a road from the route service
        g=page();trip(g,'darjeeling','patna',car='windsor',ver='0');z=whole(g);r0=rows(g);t(T+'looked-up road',len(r0)>0 and 'open map data' in g.inner_text('#costNote'),z[3])
        press(g,'down');t(T+'new plan there',r0[0] not in rows(g) and 'is out' in g.inner_text('#ckMsg') and 'Darjeeling' in g.inner_text('#ckMsg') and abs(g.evaluate("document.getElementById('ck').getBoundingClientRect().top"))<30,g.inner_text('#ckMsg'))
        s0=whole(g);st['osrm']=0;g.reload(wait_until='domcontentloaded');t(T+'back at once, without asking the service',g.locator('#ckP').is_visible() and g.inner_text('#msg')=='',g.inner_text('#msg'));ready(g);st['osrm']=1;t(T+'kept with a searched place',whole(g)==s0 and g.input_value('#from').startswith('Darjeeling'),(s0[0],whole(g)[0]));g.wait_for_timeout(720);g.locator('#ckOut button').first.click();ready(g);t(T+'and undone after a reload',rows(g)==r0 and whole(g)[0]==z[0],(r0,rows(g)))
        press(g,'down');q=st['n'];g.wait_for_timeout(720);g.click('#ckMsg button');ready(g);t(T+'undo asks nothing twice',st['n']==q and rows(g)==r0 and whole(g)[0]==z[0],(q,st['n'],r0,rows(g)))
        # our own highways first, other roads when a charger is missing, and back
        g.close();g=page();trip(g,'jammu','srinagar',car='nexon',soc='70');z=whole(g);r0=rows(g)
        if r0:
            press(g,'down');y=g.inner_text('#msg')+g.inner_text('#via');t(T+'answers after leaving one out',len(y)>30,y);g.wait_for_timeout(720);g.locator('#ckMsg button, #msg [data-ck]').first.click();ready(g);t(T+'back on our own highway',whole(g)[3]==z[3] and whole(g)[0]==z[0],(z[3],whole(g)[3]))
        # a small car that needs other roads than our own: the same after a reload, without asking again
        for x,y in (('jammu','srinagar'),('raipur','visakhapatnam'),('sambalpur','kolkata')):
            g.close();g=page();trip(g,x,y,car='tiago',ver='3');z=[g.inner_text('#msg')]+(whole(g) if g.locator('#out').is_visible() else []);st['osrm']=0;g.reload(wait_until='domcontentloaded');g.wait_for_timeout(150);z1=[g.inner_text('#msg')]+(whole(g) if g.locator('#out').is_visible() else []);st['osrm']=1;t(T+f'{x} to {y} after a reload',z==z1,(z[0][:200],z1[0][:200],z[1:2],z1[1:2]))
            if g.locator('#list [data-ask]').count():
                r1=rows(g);press(g,'down');q=st['n'];g.wait_for_timeout(720);g.locator('#ckMsg button, #msg [data-ck]').first.click();ready(g);t(T+f'{x} to {y}: undo asks nothing twice',st['n']==q and rows(g)==r1,(q,st['n'],r1,rows(g)))
        # checked the evening before
        g.close();g=page();own(g);trip(g,'bengaluru','hyderabad');press(g,'ok');g.evaluate("()=>{const d=JSON.parse(sessionStorage.getItem('plan-b-trip'));for(const k in d.mine){d.mine[k][1]='27 Dec 2026';d.mine[k][6]-=5e7}sessionStorage.setItem('plan-b-trip',JSON.stringify(d));Object.defineProperty(document,'hidden',{get:()=>false})}");g.reload(wait_until='domcontentloaded');t(T+'says when it was checked','You checked it on 27 Dec 2026' in g.inner_text('#list') and '1 of' in g.inner_text('#ckP'),g.inner_text('#list'))
        # the route service stops answering halfway
        g.close();g=page();trip(g,'darjeeling','patna',car='windsor',ver='0');st['osrm']=0;press(g,'down');t(T+'no answer from the service: still a plan',rows(g)==lst(g) and g.locator('#ckP').is_visible() or 'Not possible' in g.inner_text('#msg'),g.inner_text('#msg'));st['osrm']=1;g.close()
        # it left questions about other roads open: the answer from our own highways says so, also after a reload, until it's checked again
        g=page();st['osrm']=2;trip(g,'jammu','srinagar',car='tiago',ver='0');z=whole(g);q=st['n'];g.reload(wait_until='domcontentloaded');g.wait_for_timeout(150);t(T+'open questions: still there after a reload','about other roads' in z[4] and whole(g)==z and g.locator('#again').count()==1 and st['n']==q,(z[4],g.inner_text('#ans'),q,st['n']))
        st['osrm']=1;g.click('#again');ready(g);y=g.inner_text('#ans');t(T+'open questions: checked again',"didn't answer" not in y and st['n']>q and len(y)>20,y);g.close()
        # no storage, broken or old storage
        g=page("Object.defineProperty(window,'sessionStorage',{get(){throw new Error('blocked')}})");own(g);trip(g,'bengaluru','hyderabad');press(g,'ok');press(g,'down',1);t(T+'works without storage','is out' in g.inner_text('#ckMsg'));g.close()
        for nn,v in (('broken','{"t":'),('empty','{}'),('odd',json.dumps({'t':4e12,'v':{'car':5,'from':'Nowhere'},'spots':None,'mine':7})),('odd events',json.dumps({'t':4e12,'v':{'car':'Tata Nexon EV','ver':'0','age':'1','from':'Pune','to':'Kolhapur','dep':'07:00','ppl':'2','bag':'0','soc':'90','end':'20'},'spots':[],'evs':[{'id':'zzz','bat':40}],'tag':'x','mine':{}}))):
            g=page();g.evaluate("v=>{sessionStorage.setItem('plan-b-trip',v);Object.defineProperty(document,'hidden',{get:()=>false})}",v);g.reload(wait_until='domcontentloaded');g.wait_for_timeout(300);t(T+nn+' storage',g.locator('#carQ').is_visible() and (g.locator('#need').is_visible() or g.locator('#out').is_visible()) and (nn!='odd events' or g.locator('#opts').is_visible()));g.close()
        g=page();own(g);trip(g,'bengaluru','hyderabad');g.evaluate("()=>{const d=JSON.parse(sessionStorage.getItem('plan-b-trip'));d.t-=9e7;sessionStorage.setItem('plan-b-trip',JSON.stringify(d));Object.defineProperty(document,'hidden',{get:()=>false})}");g.reload(wait_until='domcontentloaded');t(T+'a trip of two days ago is gone',g.input_value('#carQ')=='' and g.locator('#need').is_visible());g.close()
        # the example trip, keyboard only
        g=page();g.click('#sample');g.wait_for_timeout(300);g.focus('#list [data-v=ok]');g.keyboard.press('Enter');t(T+'keyboard',"ready to go" in g.inner_text('#ckP'),g.inner_text('#ckP'));g.keyboard.press('Tab');g.keyboard.press('Tab');g.keyboard.press('Space');t(T+'asks where you are','Where are you now?' in g.inner_text('#list'));g.keyboard.press('Tab');g.keyboard.press('Space');ready(g);t(T+'keyboard down','is out' in g.inner_text('#ckMsg'),g.inner_text('#ckMsg'));g.close()
        t(T+'no errors',not er,er[:3]);cx.close()
print(ok,'passed',len(bad),'failed');[print(x) for x in bad];sys.exit(1 if bad else 0)
