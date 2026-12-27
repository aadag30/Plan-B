# Like probe2.py, but for the trips in routes_border.py -> run/border.html. With routes_random as the first argument: one car, one way, and the full text of the answer. After FINISHED: screenshot (png, 500 x 600) -> python3 tools/unclip.py /tmp/border.json
import sys,runpy,shutil,os
import importlib;name=sys.argv.pop(1) if len(sys.argv)>1 and sys.argv[1].startswith('routes') else 'routes_border';sys.modules['routes']=importlib.import_module(name)
keep=open('run/probe.html',encoding='utf8').read() if os.path.exists('run/probe.html') else None
sys.argv=['probe2.py']+sys.argv[1:];runpy.run_path('probe2.py')
shutil.move('run/probe.html','run/border.html');shutil.copy('out/chargers.js','run/chargers.js')
if name=='routes_random':
    h=open('run/border.html',encoding='utf8').read()
    for a,b in (("for(const [x,y] of [[a,b],[b,a]])for(const [c,m,v] of CARS)","for(const [x,y] of [[a,b]])for(const [c,m,v] of CARS.slice(0,1))"),("out.push(w+V.k+' '","out.push(w+V.k+' ['+V.h+'. '+V.t+'] '"),("out.push(w+'NO '+","out.push(w+'NO ['+V.h+'. '+V.t+'] '+")):
        assert h.count(a)==1,a;h=h.replace(a,b)
    open('run/border.html','w',encoding='utf8').write(h)
if keep is not None: open('run/probe.html','w',encoding='utf8').write(keep)
print('run/border.html')
