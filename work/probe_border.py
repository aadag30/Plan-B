# Like probe2.py, but for the trips in routes_border.py -> run/border.html. After FINISHED: screenshot (png, 500 x 600) -> python3 tools/unclip.py /tmp/border.json
import sys,runpy,shutil,os
import routes_border;sys.modules['routes']=routes_border
keep=open('run/probe.html',encoding='utf8').read() if os.path.exists('run/probe.html') else None
sys.argv=['probe2.py']+sys.argv[1:];runpy.run_path('probe2.py')
shutil.move('run/probe.html','run/border.html');shutil.copy('out/chargers.js','run/chargers.js')
if keep is not None: open('run/probe.html','w',encoding='utf8').write(keep)
print('run/border.html')
