# The next ChargeZone stations to read: prints full page addresses. python3 next_cz.py [how many]. Stations already in data/cz_a.txt are skipped
import json,sys,re
D='/home/claude/plan-b/work/data/';J=json.load(open(D+'todo_cz.json'))
done={l.split()[0] for l in open(D+'cz_a.txt') if l.strip() and l[0]!='#'}|{k[1:] for k in json.load(open(D+'site.json')) if k[0]=='c'}|{'6DA2Tr','2X3ykE','6vvSyr','2Wo4Ed','2mNCQH','6jqq6C','C2Lh30','2tPIZj','77Ebra','4x0kSt'} # the second part was on the site from the start. Left out: no spot on the page (6DA2Tr, 2X3ykE Ambur, 2Wo4Ed Moinabad, 2mNCQH Belagavi, 6jqq6C Umri near Kurukshetra, C2Lh30 Bhagyalaxmi Nagar in Hyderabad, 2tPIZj and 77Ebra Aerocity in Delhi, 4x0kSt Sector 58 in Noida), or the spot is somewhere else (6vvSyr Kolgaon in Raigad, spot near Sangli)
left=[c for c in J if c not in done];print(len(left),'left')
# On the site already, but only with a rough spot: their own page has the exact one. It goes in data/fix_cz.txt as: code lat,lon
import os
FIX={'5PP4Ix':'narketpalle/narketpalle/chargezone-charging-station-in-narketpalle-narketpalle--5PP4Ix/home','5lnz3l':'suryapet/rayangudem/chargezone-charging-station-in-rayangudem-suryapet--5lnz3l/home','3sMUgI':'agra/jawaharnagar-colony/chargezone-charging-station-in-jawaharnagar-colony-agra--3sMUgI/home'}
fixed={l.split()[0] for l in open(D+'fix_cz.txt') if l.strip() and l[0]!='#'} if os.path.exists(D+'fix_cz.txt') else set()
for c in FIX:
    if c not in fixed: print('exact spot for',c,'https://ev-stations.chargezone.co.in/near-me/'+FIX[c])
O=json.load(open(D+'order.json'));left.sort(key=lambda c:-O.get(c,12)) # the ones far from every charger that we have come first (order.py)
for c in left[:int(sys.argv[1]) if len(sys.argv)>1 else 20]: print(O.get(c,'?'),'km',c,J[c]['state'],'T' if J[c]['mega'] else '-',J[c]['hint'],'https://ev-stations.chargezone.co.in/near-me/'+J[c]['url'])
