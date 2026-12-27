Plan B working files, 27 December 2026. Unzip in /home/claude, so this folder is /home/claude/build (some tests use that path).
build.py        python3 build.py test  or  python3 build.py live. Writes to out/
base.html       the planner with the 35 measured highways. build.py adds everything else
extra.json      NEW chargers go here (now empty). One object each:
  {"id":"o123","name":"...","area":"...","co":"Tata Power","kw":30,"plugs":2,"price":24,"guess":true,"q":"12.97160,77.59460","src":"o","seen":"27 Dec 2026"}
  src: o Open Charge Map, h HP, c ChargeZone, j Jio-bp, v Voltran, t Tata Motors, n company news. guess:true = the price is our Rs 24 guess
ocm_unused.json 1,001 Open Charge Map fast chargers in India not on the site yet (not vetted: check status, duplicates, power, spot)
pos14.json, towns.json   spots of our places and chargers, and 3,500 Indian towns (GeoNames, CC BY 4.0)
ref.html        the live site when this kit was made. Tests compare with it
notes/          old handoff and project plan (background, out of date where the PDF differs), and notes on HP, Jio-bp and ChargeZone stations
Real trips: python3 probe.py "Kochi>Goa (Panaji)" makes out/probe.html, to open on the site in the cloud browser
Tests: node extratest.js out/index.html | python3 ui_any.py | python3 ui_all.py out/test.html (1,011 checks, about 6 minutes, run it in the background)
       node a5.js out/index.html 9 ./ref.html (old trips must stay the same) | node big.js out/index.html 47 1500 | node backtest.js out/index.html 11 1500
