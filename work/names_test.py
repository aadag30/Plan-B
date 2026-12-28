# The search box: a town's own name must pick that town, old names and close spellings must be found. usage: python3 names_test.py out/test.html
import sys,os
from playwright.sync_api import sync_playwright
OK={'New Delhi':'Delhi','Bagdogra':'Bagdogra, West Bengal','Darjeeling':'Darjeeling, West Bengal','Ujjain':'Ujjain, Madhya Pradesh','Cuttack':'Cuttack, Odisha','Mussoorie':'Mussoorie, Uttarakhand','Gaya':'Gaya, Bihar','Mohali':'Mohali, Punjab','Katra':'Katra, Jammu and Kashmir','Gandhinagar':'Gandhinagar, Gujarat','Pushkar':'Pushkar, Rajasthan','Bhilai':'Bhilai, Chhattisgarh','Aurangabad':'Chhatrapati Sambhajinagar','Mysore':'Mysuru','Bangalore':'Bengaluru','Leh':'Leh, Ladakh','Salem':'Salem','Hampi':'Hampi'}
LIKE={'Banglore':'Bengaluru','Hydrabad':'Hyderabad','Nasik':'Nashik','Kolhapoor':'Kolhapur','Chandigard':'Chandigarh','Vishakapatnam':'Visakhapatnam','Trivendrum':'Thiruvananthapuram','Lucknw':'Lucknow','Pondichery':'Puducherry','Udaypur':'Udaipur','Manglore':'Mangaluru'}
bad=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:bad.append(str(e)));g.route(lambda u:u.startswith('http'),lambda r:r.abort());g.goto('file://'+os.path.abspath(sys.argv[1]))
    for w,want in {**OK,**LIKE,'Xyzzyq':None}.items():
        g.click('#toQ');g.fill('#toQ',w);g.wait_for_timeout(80);l=g.locator('#toL [data-i]').all_inner_texts();first=l[0].split('\n')[0] if l else '';g.keyboard.press('Enter');v=g.input_value('#toQ')
        if w in OK and v!=want or w in LIKE and (not first.startswith(want) or v!=w) or not want and l: bad.append((w,want,v,l[:3]))
        g.click('h1')
print('names',len(OK)+len(LIKE)+1,'wrong',bad);sys.exit(1 if bad else 0)
