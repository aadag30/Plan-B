# Like probe3.py, but only for the routes that weren't fully fine before (or the numbers given), in parts, so that little is lost if the browser closes.
# On our own highways it does what the site does: first our own measurements, and if that's risky, the roads of the route service.
# usage: python3 probe4.py [11,14,17]  -> run/probe.html and run/chargers.js. Open run/probe.html?0,8 then ?8,16 and so on. After each FINISHED: screenshot (png, 500 x 600)
#        -> python3 tools/unclip.py data/roads/part_1.json. At the end: python3 tools/join_roads.py puts the parts into data/roads/all.json
import json,re,sys,subprocess,types
import routes
if len(sys.argv)>1: ids=[int(x) for x in sys.argv[1].split(',')]
else:
    ids=[]
    for i,l in enumerate(json.load(open('data/roads/all.json'))['lines']):
        if any(re.match(r'..(yes|risk|NO)',x)[1]!='yes' for x in l.split(' | ')[1:]): ids.append(i)
json.dump(ids,open('run/probe_ids.json','w'))
subprocess.run([sys.executable,'probe3.py'],check=True)
s=open('run/probe.html',encoding='utf8').read()
def rep(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
i=s.index(';const L=[[')+len(';const L=');j=s.index(',SP={',i)
part=[list(routes.R[k]) for k in ids]
s=s[:i]+json.dumps(part,ensure_ascii=False)+".slice(...(location.search.match(/\\d+/g)||[0,999]).map(Number))"+s[j:]
# only the saved roads of these routes
m=re.search(r'\{const SAVED=(.*?);const L=',s,re.S);sv=json.loads(m[1].replace('<\\/','</'));want={k for _,x,_,y in part for k in (x+'>'+y,y+'>'+x)}
s=s[:m.start(1)]+json.dumps({k:v for k,v in sv.items() if k in want},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+s[m.end(1):]
a=s.index("let all,opts;\n   if(B.looked(x,y)");b=s.index("  const rs=B.cache[a+'>'+b]||[];o.push(head")
s=s[:a]+r"""const w=c+(x===a?'>':'<'),risk=all=>{const p=B.choices(all,0,0)[0];return p?p.r.items.reduce((t,i)=>t+(i.safe?0:i.one?1:2),0):99};
   const say=all=>{const opts=B.choices(all,0,0);if(opts.length){const p=opts[0],R=B.routeOf(x,y,p.road);q.road=p.road;q.goal=p.goal;const V=B.verdict(q,p.r,opts);return w+V.k+' '+p.n+'st '+p.r.items.map(i=>i.arr+(i.safe?'':'!')).join(',')+' g'+Math.round(B.gaps(R))+(opts.some(z=>z.r.items.every(i=>i.safe))?'':' u')}
    const V=B.whyNot(q);return w+'NO '+(V.cuts?V.cuts.map(k=>k.km+'km@'+Math.round(k.a.d)).join(','):V.h.slice(13))};
   const K=[x+'>'+y,y+'>'+x],own=!mid.length&&B.ownRoads(x,y)[0]?.own;
   if(own){const sv=K.map(k=>[k,B.WIDE.has(k),B.cache[k]]);for(const k of K){B.WIDE.delete(k);delete B.cache[k]}
    const a0=B.allPlans(q),n0=a0.length?risk(a0):99,t0=say(a0);for(const [k,h,l] of sv){if(h)B.WIDE.add(k);else B.WIDE.delete(k);if(l)B.cache[k]=l;else delete B.cache[k]}
    if(!n0){out.push(t0+' own');continue}
    for(const k of K)B.WIDE.add(k);delete q.road;q.goal='balance';const r=await B.settle(q);out.push(n0<99&&risk(r.all)>=n0?t0+' own':say(r.all));continue}
   if(B.looked(x,y)||mid.length)out.push(say((await B.settle(q)).all));else out.push(say(B.allPlans(q)))}
"""+s[b:]
rep("goal='balance';const r=await","goal=undefined;delete q.goal;const r=await")
open('run/probe.html','w',encoding='utf8').write(s);print('run/probe.html',len(s),len(ids),'routes',ids)
