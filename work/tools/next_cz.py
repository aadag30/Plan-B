# The next ChargeZone stations to read: prints full page addresses. python3 next_cz.py [how many]. Stations already in data/cz_a.txt are skipped
import json,sys,re
D='/home/claude/plan-b/work/data/';J=json.load(open(D+'todo_cz.json'))
done={l.split()[0] for l in open(D+'cz_a.txt') if l.strip() and l[0]!='#'}|{k[1:] for k in json.load(open(D+'site.json')) if k[0]=='c'}|{'6DA2Tr','2X3ykE','6vvSyr','2Wo4Ed','2mNCQH'} # the second part was on the site from the start. Left out: no spot on the page (6DA2Tr, 2X3ykE Ambur, 2Wo4Ed Moinabad, 2mNCQH Belagavi), or the spot is somewhere else (6vvSyr Kolgaon in Raigad, spot near Sangli)
left=[c for c in J if c not in done];print(len(left),'left')
O=json.load(open(D+'order.json'));left.sort(key=lambda c:-O.get(c,12)) # the ones far from every charger that we have come first (order.py)
for c in left[:int(sys.argv[1]) if len(sys.argv)>1 else 20]: print(O.get(c,'?'),'km',c,J[c]['state'],'T' if J[c]['mega'] else '-',J[c]['hint'],'https://ev-stations.chargezone.co.in/near-me/'+J[c]['url'])
