# Plan B charger work: progress

Branch: `charger-work`. Live site: `main` (index.html, chargers.js, map.html, test.html, README.md). Working files: `work/` on this branch, copied from the kit.
The task: finish the charger locations for all of India, following the handoff PDF of 27 December 2026 (attached in the chat).

## How to restart
1. Read this file. The working copy is this branch, folder `work/` (`/home/claude/plan-b/work`). `git worktree` of main: `/home/claude/plan-b-main`.
   The scripts in `work/tools` also need `/home/claude/build` (the unzipped kit, for notes/) and `/home/claude/src/ref` (GeoNames IN.txt PIN codes, DataMeet state and 2011 district outlines).
2. Carry on from **Exact next step** below.
3. No check-ins any more (see **Check-ins**).

## Status, 28 December 2026, 02:50 IST
Live: 4,770 chargers (2,597 HP, 1,338 Open Charge Map, 652 Jio-bp, 138 ChargeZone, 16 of the Uttarakhand government, 2 of the Ladakh government, 27 others). Any trip on real roads, clear answers, map page, no samples. All tests of section 8 passed on it. The 57 routes were planned again with these chargers (`work/data/roads/all.json`, `python3 table.py`).
He got the full table on 27 December. What's left is only reading more station pages. The last 28 lines of `work/data/jio_b.txt` are read but not on the site yet, they go in with the next build.

| Area | HP | Open Charge Map | Jio-bp | ChargeZone | Checked | Live |
|---|---|---|---|---|---|---|
| 1. Coastal Karnataka and Kerala | yes | yes | 1st list | part | yes | yes |
| 2. Rest of the south | yes | yes | 1st list | part | yes | yes |
| 3. Maharashtra, Goa, Gujarat | yes | yes | 1st list | part | yes | yes |
| 4. Rajasthan and the centre | yes | yes | 1st list + gaps | part | yes | yes |
| 5. North | yes | yes | 1st list + gaps | part | yes | yes |
| 6. East | yes | yes | 1st list + gaps | part | yes | yes |
| 7. Northeast and Sikkim | yes | yes | 1st list + gaps | part | yes | yes |

"1st list" is the 500 of 1,112 stations on the first page of Jio-bp's llms.txt.

## Exact next step
A reply may use 20 web calls (WebFetch + WebSearch). When 20 ChargeZone pages are asked for at once, about a third come back as "limited for now": ask for about 10 at a time. Only read what `next_cz.py` and `next_jio.py` print, they skip what is in already (on 27 Dec eight calls went to stations that we had, picked from the todo list by hand). The cloud browser isn't counted, but ChargeZone refuses it, so don't use it there. When WebFetch says a site is limited for now, go on with another site and try that page once more later. Batches of about 10 pages per site work.
0. **Order (since 27 Dec):** `python3 work/tools/order.py` works out how far each unread station is from the chargers we have (from its PIN code or place name, so roughly), and `next_cz.py` and `next_jio.py` then print the far ones first. Run it again after every merge. On 28 Dec (02:45) every Jio-bp station that is left lies within about 5 km of a charger that we have, so they change few trips. Of the ChargeZone ones 5 are 10 to 20 km away and 25 are 5 to 10 km away: read those first.
0b. **Uttarakhand government (GMVN rest houses):** the Garhwal Post of 17 May 2025 (https://garhwalpost.in/?p=82778) lists 25 running stations on the Char Dham roads, 60 kW with two 30 kW plugs each. 16 are in (`more.json`, src `g`), with the town's position (GeoNames, Wikipedia) or worked out from the distance along the road (`tools/onroad.py`; Kaudiyala: 40 km from Rishikesh on NH 7 says https://gmvnonline.com/property/kaudiyala-resort). Still out, because the spot isn't clear: Kaleshwar (only "near Karnprayag"), Syalsaur, Syanachatti, Phoolchatti, Janakichatti, and Haridwar, Rishikesh, Roorkee and Manglaur (no place in the town given). The rest houses' pages (addresses in https://gmvnonline.com/sitemap.xml) give no coordinates.
0c. **Ladakh government:** https://ladakh.gov.in/?p=59353, five stations opened on 10 July 2026, two fast plugs each, no power given. In: Leh main bus stand and Khaltsi. Out, no clear spot: Tia Rong, Solar Colony (Leh), Chuchot Shamma. A sixth near Magnetic Hill wasn't open yet.
0d. **Gangtok:** listing sites (ElectricPe, CarDekho, Spinny) name two Tata Power stations: TML Rangeet Auto, R.P. Alley Complex, Adampool, Rumtek Road (DC, CCS2) and Orange Village Resort, Ranipool, NH 10 (plug not clear). No spot yet, and those sites' terms aren't read. Without them the Tiago can't do Siliguri - Gangtok.
1. **ChargeZone, 172 stations left (we couldn't place 12 of them)** (about half of them in big cities; about 1 in 5 turns out to be in already through Open Charge Map): `python3 work/tools/next_cz.py 40` prints the next ones with the address of each page. WebFetch each one with: "Write only the value of the geo.position meta tag, exactly as written." Add to `work/data/cz_a.txt`: `code lat,lon ST Name, area` (a MegaCharger: `code lat,lon ST TATA.ev MegaCharger Place, area`). The state pages show about 25 stations each, so big states have more. https://ev-stations.chargezone.co.in/llms.txt (628,000 characters) lists them all, without spots.
2. **Jio-bp, about 360 left (345 known by name; only Delhi, Chandigarh, Puducherry, Daman and most of Goa have no names yet):** `python3 work/tools/next_jio.py 40` prints the next pages (from the lists per state in `work/data/todo_jio.txt`). Fastest way (28 Dec): the cloud browser, `browser_batch` with 11 to 12 `browser_navigate` steps on the .md pages (about 30 seconds a batch, about 1,400 tokens a page), not counted as web calls. With WebFetch the prompt is: "Write one line only: coordinates exactly as written|address." Add to `work/data/jio_b.txt`. The names in a state's sitemap run roughly from north to south. Long sitemaps are cut at 100,000 characters: WebFetch goes on with offset 100000 and 200000.
3. **Tata:** the whole list of 74 Mega Chargers is in `work/data/tata_list.txt` (names only, no spots; the page is https://ev.tata.cars/tata-ev-mega-chargers.html, the cloud browser can open it). Not on our list yet: Jayneela Sangola, Good Luck Kondhapuri, Burger King Channapatna, Bhure Da Dhaba Rupnagar, Anand Pure Veg and Sri Datta Digambar Ahilyanagar, Mashoor Chotiwala Meerut, Akash Misal House Rajgurunagar, SS Plaza Gurugram, Asli Pappu Behror (Hamzapur), Old Rao Kapriwas, Highway King Shahpura, VV Srini Chikkaballapur, Old Rao Garhmukteshwar, Mittran Da Dhaba Fatehgarh Sahib, ShivSurya Hassan, Elante Chandigarh, Celebration Mall Udaipur, Onyx Pune, Car Mall Nashik, Select Citywalk Delhi, Times Square and The Leela Mumbai, Whiteland Urban Cubes Bengaluru, Taksh Galaxy Vadodara, Avadh Food Mall Dwarka, NH-10 Factory Outlets Hansi. ChargeZone's own pages give some of them: 3iAenj (Dalvi Darbar, Shirol), 6cfs4K (FoodXpress, Navsari), 5V3Hmu (Ahmedabad). For the others, look the name up in OpenStreetMap: `https://photon.komoot.io/api/?q=<name town>&limit=3&lang=en&bbox=<west,south,east,north>` in the cloud browser, several in one batch. On 27 Dec (tried twice) the cloud browser couldn't reach Photon, and overpass-api.de neither (the same "upstream connect error"), so that is its own connection (Open-Meteo failed the same way for a minute). WebFetch may not read Photon either (its robots.txt says no), so leave Photon alone. Nominatim refuses the cloud browser, so leave it. Only add one if the spot is clear; 60 kW a plug, src `t`, to `work/data/more.json`.
   **Voltran:** the whole list is read (https://www.voltran.in/, cloud browser). In: those with a plus code (`work/tools/olc.py`). Still without a spot: Beechupalli (NH 44, next to Udupi Sri Vihar), Anantapur (Rudrampeta bypass, NH 44), Tirupati (Tirumala Bypass Road), Miryalaguda bypass, Kakinada (Achampeta Junction), Gollapudi (NH 65, Vijayawada), Chittoor (Gandlakothur, NH 4), Ramoji Film City (NH 65), Madhapur parking hub. They need a page of the company that gives the spot. Vizag, Khammam, Guntur, Dornala and Aziz Nagar are "coming soon", so they're out.
   **Tata Power hubs** (their release of September 2026): Sai International Sangli, Retreat Restro on the Bengaluru - Tirupati road, iLabs Hyderabad, The Leela Mumbai. Without a spot yet.
   **GO EC (172), ChargeMOD (275), Zeon (137), KSEB (34):** they're in through Open Charge Map. A search on 27 Dec found no list of their own with spots. BPCL and Indian Oil have no public list either (only apps; the government's EV Yatra lists of January 2023 give no power or plug). So nothing more to do there.
   One search for each of the longest gaps in `work/gaps.md` too (done: Joshimath, Sikkim, Ladakh; next for example "Ramban Banihal EV charging", "Sikkim EV charging Rangpo", "Keonjhar EV charging station"): news or a company page with the place is enough for `more.json`, if it says that it's open and fast (CCS2).
4. Check the spots: `cd work/tools && python3 chk_jio.py jio_b.txt` and `python3 chk_jio.py 'cz_*.txt'` show addresses that don't name a place near the spot.
5. Build: `python3 merge.py && cd .. && python3 build.py test && python3 build.py live`, run the tests, `python3 publish.py /home/claude/plan-b-main`, commit and push main.
6. Plan the listed routes again: `python3 probe3.py` (starts from the saved roads, only measures new chargers), push the branch, open `https://raw.githack.com/aadag30/Plan-B/<full commit>/work/run/probe.html` in the cloud browser at 500 x 600, wait for FINISHED (4 to 6 minutes), take a png screenshot right after it, then in work/: `python3 tools/unclip.py data/roads/all.json` (reads the newest png). `python3 table.py` prints the table for the last message, `node gapends.js out/test.html 90` where the longest gaps are. Update `work/gaps.md`, publish again.
7. When everything is read: the last message with the table (what he wants in it is in the handoff and the chat).

## Tests (section 8)
`node a5.js out/index.html 9 ./ref.html`, `node big.js out/index.html 47 1500`, `node backtest.js out/index.html 11 1500`, `node extratest.js out/index.html`, `python3 run_ui.py out/test.html` (1,011 checks, 5 minutes), `python3 ui_any.py out/test.html` (70 checks), and `node offline.js out/test.html` (the listed routes on saved roads).
Spot against address: HP by PIN code and district (all), Open Charge Map by PIN, district and town (all), Jio-bp by place names near the spot (all). What didn't fit was read by hand, and left out if it stayed unclear.

## Sources read
- HP: whole list, rows 1 to 3,442 (row 2,740 missing). Only 30, 60 and 120 kW rows with a CCS2 plug
- Open Charge Map export of 27 Dec 2026: all 2,020 entries. Left out: 370 with a Google Place ID, closed, planned, private, no CCS2, spot and address in different places
- Jio-bp https://pulse.jiobp.com/llms.txt: page 1 of 3 (500 stations). Pages 2 and 3 can't be opened (?page=2, ?page_no=2 and ?p=2 give page 1 again). 21 of the 26 state sitemaps, and about 61 station pages, places without a charger first
- ChargeZone: all 23 state pages (names, addresses, no spots) and 72 station pages
- Garhwal Post, 17 May 2025: the Uttarakhand government's 25 stations on the Char Dham roads (towns and power)
- Ladakh government, 10 July 2026: five stations
- Jio-bp's own state pages (https://pulse.jiobp.com/location/goa) show six stations at a time without spots, so they don't help
- Voltran https://www.voltran.in/ (whole list) and Tata's Mega Charger page (74 names), both on 27 Dec 2026
- BPCL: https://www.bharatpetroleum.in/our-businesses/fuels-and-services/edrive has no list of stations

## Small decisions (for the last message)
- Only CCS2 chargers. HP's 15 kW units have the older Bharat DC-001 plug, so they're out
- A trip that our own measured highways don't cover from end to end goes to the route service. The measured highways themselves are unchanged (test a5: 1,410 trips the same, 0 different)
- Pumps right beside a divided road count as 8 km of detour at most, because the route service overstates it
- "Possible" means enough battery for two other chargers (or one and the destination) at every stop, and at least 15%. "Risky" is less than that
- If the quickest roads have no safe plan, the page looks for a line of chargers that the car can follow, and asks for the road along it (at most three more roads). Roads over a much higher pass are left out. The answer says when a plan takes a longer road
- If a car can't do a trip on our own measured highways, other roads are tried before the site says it's not possible. If it's risky there, a button looks for a road with more chargers
- The route service sometimes misses a question. The page now asks up to three times (`askRoad` in build.py). If a question still stays open, the answer says that it isn't sure, with a button "Check again" (`recheck`). If the trip only works with a full battery, the page goes past a charger within 15 km of the start to fill up there (`topUp`). And on roads from the map service, "Recommended" is a plan with backups at every stop when there is one, up to a quarter longer (28 Dec; before, it could recommend a risky plan and name the safe one only below it)
- The map page uses its own outline of India (DataMeet), not OpenStreetMap's map, because the borders of Jammu and Kashmir differ there
- The note about the road between Jammu and Srinagar now takes the stretch without a charger from the road on the screen (it was a fixed 140 km)
- Left out because the address and the spot don't fit: Jio-bp 72156, 17797, 45800 (Gowraram), 95950 (East Champaran), 68018 (Toopran), 56020 (Majalgaon, spot in Latur)
- V-Green, dealers for one brand (BMW, Audi, Mercedes) and fleet chargers are left out

## Check-ins
None. On 27 December he asked to stop them: work only when he sends a message. Don't schedule new ones. A reply may use 20 web calls (WebFetch + WebSearch), so about 20 more stations each time.
