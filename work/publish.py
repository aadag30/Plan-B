# Copies the tested build and the README to a checkout of main. usage: python3 publish.py /home/claude/plan-b-main
import sys,json,re,shutil,collections,subprocess
T=sys.argv[1];K='/home/claude/plan-b/work/';L=T+'/_live/' # _live goes to evplanb.web.app (firebase.json and .github/workflows/publish.yml on main). The files beside it are the old github.io address, which only forwards: work/old
site=json.load(open(K+'data/site.json'));ex=json.load(open(K+'extra.json',encoding='utf8'))
c=collections.Counter([v['src'] for v in site.values()]+[e['src'] for e in ex]);n=sum(c.values())
rest=n-c['h']-c['o']-c['j']-c['c']-c['b'];f=lambda x:f'{x:,}'
mix=f"{f(c['b'])} come from the government's list of public charging stations by the [Bureau of Energy Efficiency (BEE)](https://beeindia.gov.in/WriteReadData/RTF1984/EV_PCS_Data_29277.pdf), as of 26 October 2025. {f(c['h'])} come from HP's list, {f(c['o'])} from Open Charge Map, {f(c['j'])} from Jio-bp's list, {f(c['c'])} from ChargeZone's and {rest} from Voltran, Tata Motors, VDYUT, the governments of Uttarakhand and Ladakh, a guide, and the news."
s=open(K+'README.tpl.md',encoding='utf8').read().replace('@N@',f(n)).replace('@MIX@',mix).replace('@GAPS@',open(K+'gaps.md',encoding='utf8').read().strip())
assert '@' not in re.sub(r'https?://\S+','',s),'a gap in the README is not filled in'
open(T+'/README.md','w',encoding='utf8').write(s)
for x in ('index.html','chargers.js','map.html','about.html','test.html','hi.js'): shutil.copy(K+'out/'+x,L+x)
for x in ('manifest.webmanifest','icon-192.png','icon-512.png','icon-mask.png','icon-180.png'): shutil.copy(K+'app/'+x,L+x)
shutil.copy(K+'out/sw.js',L+'sw.js')
for x in ('index.html','map.html','about.html','sw.js'): shutil.copy(K+'old/'+x,T+'/'+x)
# The pages for popular trips, their pictures, and what search engines read first
import os
for x in [t['slug'] for t in json.load(open(K+'data/trips.json',encoding='utf8'))['trips']]: shutil.copy(K+'out/'+x+'.html',L+x+'.html');shutil.copy(K+'pics/'+x+'.png',L+x+'.png')
shutil.copy(K+'pics/share.png',L+'share.png')
for x in ('sitemap.xml','robots.txt'): shutil.copy(K+'out/'+x,L+x)
live=json.dumps([open(L+x,encoding='utf8').read().count('plan-b-test.') for x in ('index.html','map.html')]);assert live=='[0, 0]','a live page has the pretend database: '+live
print(f(n),mix)
