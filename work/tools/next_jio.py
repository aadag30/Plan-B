# The next Jio-bp stations to read: prints the page addresses. python3 next_jio.py [how many]. Places without a charger close by first; done ones are skipped
import re,sys,json,collections
D='/home/claude/plan-b/work/data/'
have=set(re.findall(r'^(\d{5}) ',open(D+'jio_a.txt').read()+open(D+'jio_b.txt').read(),re.M))
have|={'72156','17797','45800','95950','68018','56020','34764','71933','43751','55622','50038','92200','46534','94312','20273','68007','81522','29267','12881','10655','64700','34100','46754','20271','80052','92064','44415','31687','33121','67163','31596','69231','24813','58980','78089','31982','67611','19137','38646','64560','24089','46476','63730','52361','66201','89165','39110','74988','23844','47811','63447','41358','86754','78137','79084','30627','57741','71518','93497','63560','97206','40229','43946','58806','92578','20702','94370','14687','92335','50557','17902','42150','22159','75754','86232','93357','33150'} # read, but left out
have|={k[1:] for k in json.load(open(D+'site.json')) if re.match(r'j\d{5}$',k)} # on the site from the start
rows=[]
for l in open(D+'todo_jio.txt'):
    if l[0]=='#' or not l.strip(): continue
    st,*xs=l.split();rows+=[(st,x) for x in xs if x[-5:] not in have]
O=json.load(open(D+'order.json'));rows.sort(key=lambda r:-O.get(r[1][-5:],12)) # the ones far from every charger that we have come first (order.py)
print(len(rows),'left')
for st,x in rows[:int(sys.argv[1]) if len(sys.argv)>1 else 30]: print(O.get(x[-5:],'?'),'km',st,f'https://pulse.jiobp.com/jiobp-pulse-in-{x}.md')
