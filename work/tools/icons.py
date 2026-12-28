# Makes the app icons in work/app from the bolt that is also the page's small icon. usage: python3 icons.py
import os
from playwright.sync_api import sync_playwright
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','app')
# k: how much of the square the bolt's own 32 by 32 drawing takes. r: round corners. Phones cut a maskable icon into their own shape, so its bolt is smaller and it has no corners
def svg(n,k,r): m=(1-k)/2*n;return f'<svg xmlns="http://www.w3.org/2000/svg" width="{n}" height="{n}"><rect width="{n}" height="{n}" rx="{r*n}" fill="#ffd021"/><g transform="translate({m} {m}) scale({k*n/32})"><path d="M18 3 7 18h7l-2 11 12-16h-8z" fill="#17171a"/></g></svg>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for f,n,k,r in (('icon-192.png',192,.86,.2),('icon-512.png',512,.86,.2),('icon-mask.png',512,.62,0),('icon-180.png',180,.78,0)):
        g=b.new_page(viewport={'width':n,'height':n});g.set_content(f'<style>*{{margin:0}}svg{{display:block}}</style>{svg(n,k,r)}');g.screenshot(path=os.path.join(O,f),omit_background=True);g.close()
    b.close()
