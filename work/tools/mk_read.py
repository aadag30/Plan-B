# Builds run/read.html: reads the Jio-bp station pages that are left (their .md pages, which their robots.txt offers to AI readers), one at a time with a pause, and shows one short line for each.
# usage: python3 tools/mk_read.py [how many] [skip]. Open it in the cloud browser. If their site doesn't let another page read it, it stops at once and says so.
import subprocess,sys,re,json
n=sys.argv[1] if len(sys.argv)>1 else '400';skip=int(sys.argv[2]) if len(sys.argv)>2 else 0
o=subprocess.run([sys.executable,'tools/next_jio.py',n],capture_output=True,text=True).stdout
ids=re.findall(r'km (\w\w) https://pulse\.jiobp\.com/jiobp-pulse-in-(\S+)\.md',o)[skip:]
page='''<!doctype html><meta charset=utf-8><title>Reading</title><body style="margin:0;font:12px monospace"><p id=s>starting</p><pre id=o></pre><script>
const L=__L__,s=document.getElementById('s'),o=document.getElementById('o');
const g=(t,k)=>{const m=t.match(new RegExp('\\\\*\\\\*'+k+':\\\\*\\\\* *([^\\\\n]*)'));return m?m[1].trim():''};
(async()=>{let i=0,bad=0;for(const [st,x] of L){let r='';
  try{const q=await fetch('https://pulse.jiobp.com/jiobp-pulse-in-'+x+'.md',{credentials:'omit'});
    if(!q.ok)r='HTTP '+q.status;else{const t=await q.text();r=[g(t,'Latitude')+','+g(t,'Longitude'),g(t,'Address Lines'),g(t,'Locality'),g(t,'City'),g(t,'State / Region'),g(t,'Postal Code'),g(t,'Is Closed')=='No'?'':'CLOSED '+g(t,'Is Closed'),g(t,'Status').replace('OPEN','')].join('|')}bad=0}
  catch(e){r='refused '+e.message;bad++}
  i++;o.textContent+=x.slice(-5)+' '+st+' '+r+'\\n';s.textContent=i+' of '+L.length;if(bad>1){s.textContent='STOPPED: their site does not allow it';return}
  await new Promise(f=>setTimeout(f,1000))}
 s.textContent='FINISHED '+i})()
</script>'''
open('run/read.html','w',encoding='utf8').write(page.replace('__L__',json.dumps(ids)));print(len(ids),'pages')
