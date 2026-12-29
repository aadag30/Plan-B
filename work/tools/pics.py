# The pictures that messages and social sites show with a link: out of the drawing at the top of the page. One for each trip in data/trips.json and share.png for the first page. They go into pics.
# usage: python3 tools/pics.py <folder with the Overpass files of the npm package @fontsource/overpass>. Only needed when a trip is added or its length changes
import sys,json,re,os,base64
from playwright.sync_api import sync_playwright
from PIL import Image
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';F=sys.argv[1].rstrip('/')+'/'
font=''.join(f"@font-face{{font-family:Overpass;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(F+f'overpass-latin-{w}-normal.woff2','rb').read()).decode()})}}" for w in (400,600,800))
T=json.load(open(K+'data/trips.json',encoding='utf8'));name=lambda p:T['names'].get(p,[p])[0];os.makedirs(K+'pics',exist_ok=True)
scene=re.search(r'<svg id="scene"[\s\S]*?</svg>',open(K+'out/index.html',encoding='utf8').read()).group(0)
def card(big,small,svg): return f'''<!DOCTYPE html><meta charset="utf-8"><style>{font}*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#ffd021;color:#17171a;font-family:Overpass;overflow:hidden;position:relative}}
b{{position:absolute;left:56px;top:44px;font-size:34px;font-weight:800;display:flex;align-items:center;gap:14px}}b svg{{width:46px;height:46px}}h1{{position:absolute;left:56px;top:114px;font-size:92px;white-space:nowrap;line-height:1.02;font-weight:800;letter-spacing:-1px}}p{{position:absolute;left:56px;top:222px;font-size:36px;font-weight:600}}#scene{{position:absolute;left:0;right:0;bottom:0;width:1200px;height:330px}}#scene text{{font-family:Overpass;fill:#17171a}}</style>
<b><svg viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#17171a"/><path d="M18 3 7 18h7l-2 11 12-16h-8z" fill="#ffd021"/></svg>{'evplanb.web.app' if big=='Plan B' else 'Plan B'}</b><h1>{big}</h1><p>{small}</p>{svg}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1200,'height':630})
    def shot(n,h): g.set_content(h);g.evaluate('document.fonts.ready');g.wait_for_timeout(150);g.evaluate("()=>{const h=document.querySelector('h1');let z=92;while(h.offsetWidth>1088)h.style.fontSize=--z+'px';for(const t of document.querySelectorAll('#scene text')){if(t.getAttribute('y')==='50'){const w=t.getComputedTextLength();if(w>84)t.setAttribute('font-size',22*84/w)}}}");f=K+f'pics/{n}.png';g.screenshot(path=f);Image.open(f).convert('RGB').quantize(96,dither=0).save(f,optimize=True);print(n,os.path.getsize(f))
    shot('share',card('Plan B','EV road trips in India, with real charging stops',scene))
    for t in T['trips']:
        km=re.search(r'milestone: .*? ([\d,]+) km"',open(K+f"out/{t['slug']}.html",encoding='utf8').read()).group(1);z=name(t['to'])
        s=scene.replace('>Where to?<',f'>{z}<').replace('>?<',f'>{km}<')
        shot(t['slug'],card(f"{name(t['from'])} to {z} by EV",'Charging stops, time and cost',s))
    b.close()
