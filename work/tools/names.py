# Clean names and areas for the site
import re,sys
sys.path.insert(0,'/home/claude/plan-b/work/tools')
from geo import towns
NEW={'Seven Pagodas':'Mahabalipuram','Negapatam':'Nagapattinam','Dohad':'Dahod','Bijapur':'Vijayapura','Belgaum':'Belagavi','Mysore':'Mysuru','Gulbarga':'Kalaburagi','Bellary':'Ballari','Shimoga':'Shivamogga','Tumkur':'Tumakuru','Hospet':'Hosapete','Hubli':'Hubballi','Mangalore':'Mangaluru','Chikmagalur':'Chikkamagaluru','Allahabad':'Prayagraj','Ahmadnagar':'Ahilyanagar','Osmanabad':'Dharashiv','Palghat':'Palakkad','Amarnath':'Ambarnath','Adur':'Adoor','Kalpatta':'Kalpetta','Vadigenhalli':'Vijayapura, Devanahalli','Devanhalli':'Devanahalli','Dehra Dun':'Dehradun','Raj-Nandgaon':'Rajnandgaon','Cuddapah':'Kadapa','Dhulia':'Dhule','Chittaurgarh':'Chittorgarh','Gurgaon':'Gurugram','Bhubaneshwar':'Bhubaneswar','Haora':'Howrah','Barddhaman':'Bardhaman','Darjiling':'Darjeeling'}
def modern(n,state=''):
    if n=='Aurangabad' and state=='Maharashtra': return 'Chhatrapati Sambhajinagar'
    return NEW.get(n,n)
def near(lat,lon):
    """'Moga' within 3 km of the town, else 'near Moga', else 'about 25 km from Moga'"""
    T=towns(lat,lon,70)
    if not T: return ''
    big=[t for t in T if t[3]<60 and t[0]<9]        # a well-known town close by reads better than a suburb
    t=big[0] if big and big[0][0]<T[0][0]+4 else T[0]
    n=modern(t[1],t[2]);d=t[0]
    return n if d<3.5 else f'near {n}' if d<13 else f'{round(d)} km from {n}'
def tidy(s):
    s=re.sub(r'[^\x20-\x7e\u00c0-\u024f–’]','',s);s=re.sub(r'\s+',' ',s).strip(' -|,–.;')
    s=re.sub(r'^([A-Z]{2,})-([A-Z]{3,})',r'\\1 \\2',s);w=s.split(' ')
    if s.upper()==s and re.search('[A-Z]{5}',s) or s.lower()==s: w=[x if re.fullmatch(r'(NH|SH|EV|HP|BP|GL|DLF|KSEB|BPCL|IOCL|TVS|KTM|II|III|IV|LHS|RHS|[A-Z]\.?)',x) or re.search(r'\d',x) else x[:1].upper()+x[1:].lower() for x in w]
    return ' '.join(w)
