# Collects every sentence that the page can show, while the page tests run. usage: python3 strings.py test.py [arguments] >> /tmp/seen.txt
import sys,os,runpy,json,re
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');sys.path.insert(0,K)
import playwright.sync_api as P
s=open(K+'/out/test.html',encoding='utf8').read();tr=open(K+'/lang/tr.js',encoding='utf8').read()
S='''<script>(()=>{'''+tr+'''
const seen=new Set(),note=k=>{const s=k.replace(/\\s+/g,' ').trim();if(/[A-Za-z]{2}/.test(s)&&!seen.has(s)){seen.add(s);console.log('\\u00a7'+s)}};
const go=e=>{if(e.nodeType===3){note(e.data);return}if(e.nodeType!==1)return;for(const a of ATTR){const v=e.getAttribute(a);if(v)note(v)}if(SKIP.has(e.tagName))return;if(leaf(e)){note(keyOfNode(e,[]));return}for(const c of e.childNodes)go(c)};
const f=()=>go(document.body);document.addEventListener('DOMContentLoaded',()=>{f();new MutationObserver(l=>{const s=new Set();for(const m of l){let e=m.target.nodeType===1?m.target:m.target.parentElement;while(e&&INL.has(e.tagName))e=e.parentElement;if(e)s.add(e)}for(const e of s)if(e.isConnected)go(e)}).observe(document.body,{childList:true,characterData:true,subtree:true,attributes:true,attributeFilter:ATTR})})})()</script>'''
i=s.rindex('<script src="chargers.js');open(K+'/out/collect.html','w',encoding='utf8').write(s[:i]+S+s[i:])
out=open('/tmp/seen.txt','a',encoding='utf8');orig=P.Browser.new_context
def nc(self,*a,**k):
    c=orig(self,*a,**k);c.on('console',lambda m:out.write(m.text[1:]+'\n') if m.text.startswith('\u00a7') else None);return c
P.Browser.new_context=nc
t=sys.argv[1];sys.argv=[t]+[x.replace('out/test.html','out/collect.html') for x in sys.argv[2:]]
try:runpy.run_path(K+'/'+t,run_name='__main__')
finally:out.close()
