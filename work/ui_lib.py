# Shared by the page tests
import re
# Everything that opens with a tap is open in the tests, so they can read it and fill it in. ui_new.py tests the page as a driver sees it, with those parts closed
OPEN="addEventListener('DOMContentLoaded',()=>{const f=()=>document.querySelectorAll('details:not([open])').forEach(d=>d.open=true);f();new MutationObserver(f).observe(document.body,{childList:true,subtree:true})})"
stops=lambda g:g.locator('#list li[id^=ck-]').count()
red=lambda g:g.locator('#list p.low',has_text='battery').count()
real=lambda g:stops(g)>0 and g.locator('#list [data-ask]').count()+g.locator('#list .ckb>[data-id]').count()==stops(g) and "We haven't confirmed" in g.inner_text('#srcNote')
def here(g,n=0,li=None): # the charger at the n-th stop is down, and the driver is there
    q=(li or g.locator('#list')).locator('[data-ask]')
    if q.count():(q.nth(n) if n>=0 else q.last).click();g.locator('#list .ask [data-id]').click()
    else:
        q=(li or g.locator('#list')).locator('[data-id]');(q.nth(n) if n>=0 else q.last).click()
big=lambda g:g.eval_on_selector_all('#sum b','l=>l.map(e=>e.innerText)')
# What a plan says, read from the old page (ref.html) or from the new one: for each stop its name, arrival, km, charge, minutes and rupees
def facts(g):
    o=[]
    for x in g.eval_on_selector_all('#list li:not(.end)','l=>l.map(e=>[e.querySelector("h3").innerText,e.innerText])'):
        m=re.search(r'Arrive ([\d:]+ [ap]m[a-z0-9 ]*), (\d+) km',x[1]);c=re.search(r'Charge from (\d+)% to (\d+)%, about (\d+) min',x[1]);r=re.search(r'₹([\d,]+)',x[1])
        o.append((x[0],m and m.groups(),c and c.groups(),r and r[1]))
    e=g.eval_on_selector_all('#list li.end','l=>l.map(e=>e.querySelector("p").innerText)')
    return o,e,big(g)
plans=lambda g:g.eval_on_selector_all('#cards button','l=>l.map(e=>e.textContent)')
def prices(g): # time, cost and number of stops of each plan
    return [(re.search(r'\d+ h \d+ min',x)[0],re.search(r'₹[\d,]*\d',x)[0],int((re.search(r'(\d+) stop',x) or [0,0])[1])) for x in plans(g)]
# A pretend route service: straight roads between the points, at 72 km/h
import math
def enc(L):
    o='';pa=pb=0
    for a,b in L:
        a=round(a*1e5);b=round(b*1e5)
        for v in (a-pa,b-pb):
            v=~(v<<1) if v<0 else v<<1
            while v>=32:o+=chr((32|v&31)+63);v>>=5
            o+=chr(v+63)
        pa,pb=a,b
    return o
def road(url):
    c=[tuple(map(float,x.split(',')))[::-1] for x in re.search(r'driving/([^?]+)',url).group(1).split(';')];legs=[];line=[];tot=0
    for a,b in zip(c,c[1:]):
        line+=[(a[0]+(b[0]-a[0])*i/60,a[1]+(b[1]-a[1])*i/60) for i in range(61)];km=math.hypot((b[1]-a[1])*math.cos(math.radians(a[0])),b[0]-a[0])*111.19;tot+=km
        legs.append({'distance':km*1000,'duration':km*50,'steps':[{'distance':km*1000,'duration':km*50,'name':'Test Road','ref':'NH 48'}]})
    return {'code':'Ok','routes':[{'distance':tot*1000,'duration':tot*50,'geometry':enc(line),'legs':legs}]}
