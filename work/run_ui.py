# Runs ui_all.py step by step with a pretend route service, so one step that breaks doesn't stop the rest. usage: python3 run_ui.py out/test.html [only this width]
import ast,sys,re,math,time
src=open('ui_all.py',encoding='utf8').read();any_=open('ui_any.py',encoding='utf8').read();ns={'__name__':'x'};sys.argv=['ui_all.py']+sys.argv[1:]
only=sys.argv[2] if len(sys.argv)>2 else ''
exec(any_[any_.index('def enc(L)'):any_.index('with sync_playwright()')],ns)
# These steps check our own highways, so the page shouldn't look at other roads when a car can't do a trip on them (ui_any.py checks that part)
src=src.replace("g.goto(F,wait_until='domcontentloaded')","(g.goto(F,wait_until='domcontentloaded'),g.evaluate('planB.WIDE.off={has:()=>true,add(){}}'))")
T=ast.parse(src);W=[n for n in T.body if isinstance(n,ast.With)][0];F=[n for n in W.body if isinstance(n,ast.For)][0]
for n in T.body:
    if n is W: break
    exec(compile(ast.Module([n],[]),'ui_all.py','exec'),ns)
def mock(r):
    u=r.request.url
    if u.startswith('file:') or u.startswith('data:') or u.startswith('blob:'): return r.continue_()
    if 'routed-car' in u: return r.fulfill(json=ns['route'](u,1),headers={'access-control-allow-origin':'*'})
    if 'elevation' in u: n=len(re.search(r'latitude=([^&]+)',u)[1].split(','));return r.fulfill(json={'elevation':[300]*n},headers={'access-control-allow-origin':'*'})
    return r.abort()
ns['mock']=mock;broke=[]
with ns['sync_playwright']() as p:
    ns['p']=p
    for n in W.body:
        if n is not F: exec(compile(ast.Module([n],[]),'ui_all.py','exec'),ns);continue
        for v in ast.literal_eval(F.iter):
            for a,x in zip(F.target.elts,v): ns[a.id]=x
            if only and str(ns['w'])!=only: continue
            for st in F.body:
                try: exec(compile(ast.Module([st],[]),'ui_all.py','exec'),ns)
                except SystemExit: raise
                except Exception as e: broke.append((ns.get('tag'),st.lineno,str(e).split('\n')[0][:140]))
print('steps that broke:',len(broke));[print(' ',*x) for x in broke]
print('checks passed',ns['ok'],'failed',len(ns['bad']))
for n,i in ns['bad']: print('  FAILED',n,'|',str(i)[:260].replace('\n',' / '))
