# The next Jio-bp stations to read: prints the page addresses. python3 next_jio.py [how many]. Small places first (they're on highways), big cities last; done ones are skipped
import re,sys,json,collections
D='/home/claude/plan-b/work/data/'
have=set(re.findall(r'^(\d{5}) ',open(D+'jio_a.txt').read()+open(D+'jio_b.txt').read(),re.M))
have|={'72156','17797'} # read, but left out
have|={k[1:] for k in json.load(open(D+'site.json')) if re.match(r'j\d{5}$',k)} # on the site from the start
rows=[]
for l in open(D+'todo_jio.txt'):
    if l[0]=='#' or not l.strip(): continue
    st,*xs=l.split();rows+=[(st,x) for x in xs if x[-5:] not in have]
n=collections.Counter(re.sub(r'-\d{5}$','',x) for _,x in rows)
FIRST='HP UK JK BR JH OD AS CG WB MP RJ TG AP UP TN KA MH GJ PB HR KL GA DL CH PY DD'.split()
rows.sort(key=lambda r:(n[re.sub(r'-\d{5}$','',r[1])]>3,FIRST.index(r[0]) if r[0] in FIRST else 99))
print(len(rows),'left')
for st,x in rows[:int(sys.argv[1]) if len(sys.argv)>1 else 30]: print(st,f'https://pulse.jiobp.com/jiobp-pulse-in-{x}.md')
