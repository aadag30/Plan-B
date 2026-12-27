# Plan B charger work: progress

Branch: `charger-work`. Live site: `main` (index.html, chargers.js, map.html, test.html, README.md). Working files: `work/` on this branch, copied from the kit.
The task: finish the charger locations for all of India, following the handoff PDF of 27 December 2026 (attached in the chat).

## How to restart
0. New chat: clone this branch into `/home/claude/plan-b` with `--depth 1`, then `sh /home/claude/plan-b/work/setup.sh` (fetches main and the reference files).
1. Read this file. The working copy is this branch, folder `work/` (`/home/claude/plan-b/work`). `git worktree` of main: `/home/claude/plan-b-main`.
   The scripts in `work/tools` also need `/home/claude/build` (the unzipped kit, for notes/) and `/home/claude/src/ref` (GeoNames IN.txt PIN codes, DataMeet state and 2011 district outlines).
2. Carry on from **Exact next step** below.
3. No check-ins any more (see **Check-ins**).

## Status, 28 December 2026, 04:03 IST
Live: 5,087 chargers (2,597 HP, 1,338 Open Charge Map, 958 Jio-bp, 148 ChargeZone, 16 of the Uttarakhand government, 2 of the Ladakh government, 28 others). Any trip on real roads that stay inside India, clear answers, map page, no samples. All tests of section 8 passed on it. The 57 routes were planned again with these chargers (`work/data/roads/all.json`, `python3 table.py`).
He got the full table on 27 December and on 28 December. What's left is only reading more ChargeZone pages, nearly all of them in cities within 5 km of a charger that we have, and the exact spot of a few Tata and Voltran hubs.

| Area | HP | Open Charge Map | Jio-bp | ChargeZone | Checked | Live |
|---|---|---|---|---|---|---|
| 1. Coastal Karnataka and Kerala | yes | yes | yes | part | yes | yes |
| 2. Rest of the south | yes | yes | yes | part | yes | yes |
| 3. Maharashtra, Goa, Gujarat | yes | yes | yes | part | yes | yes |
| 4. Rajasthan and the centre | yes | yes | yes | part | yes | yes |
| 5. North | yes | yes | yes | part | yes | yes |
| 6. East | yes | yes | yes | part | yes | yes |
| 7. Northeast and Sikkim | yes | yes | yes | part | yes | yes |

## Exact next step
A reply may use 20 web calls (WebFetch + WebSearch). When 20 ChargeZone pages are asked for at once, about a third come back as "limited for now": ask for 8 to 10 at a time. Only read what `next_cz.py` prints, it skips what is in already. The cloud browser isn't counted, but ChargeZone refuses it, so don't use it there. When WebFetch says a site is limited for now, go on with something else and try that page once more later.
0. **What helps trips most:** not the ChargeZone pages (they're in cities that we cover), but a charger in one of the long gaps of `work/gaps.md`. So spend part of the 20 calls on searches like "Keonjhar EV charging station", "Angul EV charging", "Pokhran EV charging", "Ramban Banihal EV charging", "Kondagaon EV charging", "Rangpo EV charging". A company or government page that names the place and says it's open and fast (CCS2) is enough for `more.json`.
0b. **Uttarakhand government (GMVN rest houses):** the Garhwal Post of 17 May 2025 (https://garhwalpost.in/?p=82778) lists 25 running stations on the Char Dham roads, 60 kW with two 30 kW plugs each. 16 are in (`more.json`, src `g`), with the town's position (GeoNames, Wikipedia) or worked out from the distance along the road (`tools/onroad.py`; Kaudiyala: 40 km from Rishikesh on NH 7 says https://gmvnonline.com/property/kaudiyala-resort). Still out, because the spot isn't clear: Kaleshwar (only "near Karnprayag"), Syalsaur, Syanachatti, Phoolchatti, Janakichatti, and Haridwar, Rishikesh, Roorkee and Manglaur (no place in the town given). The rest houses' pages (addresses in https://gmvnonline.com/sitemap.xml) give no coordinates.
0c. **Ladakh government:** https://ladakh.gov.in/?p=59353, five stations opened on 10 July 2026, two fast plugs each, no power given. In: Leh main bus stand and Khaltsi. Out, no clear spot: Tia Rong, Solar Colony (Leh), Chuchot Shamma. A sixth near Magnetic Hill wasn't open yet.
0a. **Searches on 28 Dec, 04:12 (he stopped them to move to a new chat; nothing was added):**
   - Agartala: Banamalipur Power House, state power company TSECL, 30 kW fast and 7.4 kW slow, open since 23 June 2026 (https://www.indiatodayne.in/tripura/story/agartala-gets-tripuras-first-capex-based-ev-charging-hub-1413091-2026-06-23). Needs its spot. Terra Charge also has one at Agartala airport (power and plug not checked)
   - Gangtok: the Spinny article (https://www.spinny.com/blog/top-ev-charging-stations-in-sikkim/) lists the Adampool charger as public, with CCS2. Needs its spot and power
   - Samruddhi Expressway: 38 stations only planned (The Hitavada, 2 April 2026)
   - Banihal and Ramban, Kargil and Drass, Keonjhar: nothing we may use (the hits were statiq.in, or slow chargers)
   - Not searched yet: Jowai and Khliehriat, Kaziranga, Keshkal and Kondagaon, Pokhran, Lalitpur and Bina, Uttarkashi, and all the Tata and Voltran hubs
0d. **Gangtok:** listing sites (ElectricPe, CarDekho, Spinny) name two Tata Power stations: TML Rangeet Auto, R.P. Alley Complex, Adampool, Rumtek Road (DC, CCS2) and Orange Village Resort, Ranipool, NH 10 (plug not clear). No spot yet, and those sites' terms aren't read. Without them the Tiago can't do Siliguri - Gangtok.
1. **ChargeZone, 152 stations left** (we couldn't place 10 of them, so `next_cz.py` prints those first with "?"; about 10 others are 5 to 7 km from a charger that we have, the rest closer; 1 in 5 turns out to be in already through Open Charge Map): `python3 work/tools/next_cz.py 40` prints the next ones with the address of each page. WebFetch each one with: "Write only the value of the geo.position meta tag, exactly as written." Add to `work/data/cz_a.txt`: `code lat,lon ST Name, area` (a MegaCharger: `code lat,lon ST TATA.ev MegaCharger Place, area`). The state pages show about 25 stations each, so big states have more. https://ev-stations.chargezone.co.in/llms.txt (628,000 characters) lists them all, without spots.
2. **Jio-bp: finished.** All 26 state lists (https://pulse.jiobp.com/sitemaps/location/<state>.xml) and all 1,109 numbers on them are read. Three numbers have two stations (41554, 33231, 70399: the second one has a "b" in `jio_b.txt`), which makes the 1,112 that Jio-bp counts. 77 are left out (closed, not open to everyone, twice on the list, or the spot and the address are in different places): the numbers are in `work/tools/next_jio.py`. How it was read: the cloud browser, `browser_batch` with 10 `browser_navigate` steps on the .md pages, which the site's robots.txt allows.
3. **Tata:** the whole list of 74 Mega Chargers is in `work/data/tata_list.txt` (names only, no spots; the page is https://ev.tata.cars/tata-ev-mega-chargers.html, the cloud browser can open it). Highway King Shahpura and ShivSurya Hassan are in as Statiq's (Open Charge Map), Elante Chandigarh and Celebration Mall Udaipur as Jio-bp's (same mall, so maybe the same chargers), Select City Walk Delhi as Tata's (the spot of the mall is from Wikipedia). Not on our list yet: Jayneela Sangola, Good Luck Kondhapuri, Burger King Channapatna, Bhure Da Dhaba Rupnagar, Anand Pure Veg and Sri Datta Digambar Ahilyanagar, Mashoor Chotiwala Meerut, Akash Misal House Rajgurunagar, SS Plaza Gurugram, Asli Pappu Behror (Hamzapur), Old Rao Kapriwas, VV Srini Chikkaballapur, Old Rao Garhmukteshwar, Mittran Da Dhaba Fatehgarh Sahib, Onyx Pune, Car Mall Nashik, Times Square and The Leela Mumbai, Whiteland Urban Cubes Bengaluru, Taksh Galaxy Vadodara, Avadh Food Mall Dwarka, NH-10 Factory Outlets Hansi. ChargeZone's own pages give some of them: 3iAenj (Dalvi Darbar, Shirol), 6cfs4K (FoodXpress, Navsari), 5V3Hmu (Ahmedabad). For the others, look the name up in OpenStreetMap: `https://photon.komoot.io/api/?q=<name town>&limit=3&lang=en&bbox=<west,south,east,north>` in the cloud browser, several in one batch. On 27 Dec (tried twice) the cloud browser couldn't reach Photon, and overpass-api.de neither (the same "upstream connect error"), so that is its own connection (Open-Meteo failed the same way for a minute). WebFetch may not read Photon either (its robots.txt says no), so leave Photon alone. Nominatim refuses the cloud browser, so leave it. Only add one if the spot is clear; 60 kW a plug, src `t`, to `work/data/more.json`.
   **Voltran:** the whole list is read (https://www.voltran.in/, cloud browser). In: those with a plus code (`work/tools/olc.py`). Still without a spot: Beechupalli (NH 44, next to Udupi Sri Vihar), Anantapur (Rudrampeta bypass, NH 44), Tirupati (Tirumala Bypass Road), Miryalaguda bypass, Kakinada (Achampeta Junction), Gollapudi (NH 65, Vijayawada), Chittoor (Gandlakothur, NH 4), Ramoji Film City (NH 65), Madhapur parking hub. They need a page of the company that gives the spot. Vizag, Khammam, Guntur, Dornala and Aziz Nagar are "coming soon", so they're out.
   **Tata Power hubs** (their release of September 2026): Sai International Sangli, Retreat Restro on the Bengaluru - Tirupati road, iLabs Hyderabad, The Leela Mumbai. Without a spot yet.
   **GO EC (172), ChargeMOD (275), Zeon (137), KSEB (34):** they're in through Open Charge Map. A search on 27 Dec found no list of their own with spots. BPCL and Indian Oil have no public list either (only apps; the government's EV Yatra lists of January 2023 give no power or plug). So nothing more to do there.
   One search for each of the longest gaps in `work/gaps.md` too (done: Joshimath, Sikkim, Ladakh; next for example "Ramban Banihal EV charging", "Sikkim EV charging Rangpo", "Keonjhar EV charging station"): news or a company page with the place is enough for `more.json`, if it says that it's open and fast (CCS2).
4. Check the spots: `cd work/tools && python3 chk_jio.py jio_b.txt` and `python3 chk_jio.py 'cz_*.txt'` show addresses that don't name a place near the spot.
5. Build: `python3 merge.py && cd .. && python3 build.py test && python3 build.py live`, run the tests, `python3 publish.py /home/claude/plan-b-main`, commit and push main.
6. Plan the listed routes again: `python3 probe3.py` (starts from the saved roads, only measures new chargers), push the branch, open `https://raw.githack.com/aadag30/Plan-B/<full commit>/work/run/probe.html` in the cloud browser at 500 x 600, wait for FINISHED (4 to 6 minutes), take a png screenshot right after it, then in work/: `python3 tools/unclip.py data/roads/all.json` (reads the newest png). `python3 table.py` prints the table for the last message, `node gapends.js out/test.html 90` where the longest gaps are. Update `work/gaps.md`, publish again.
   **Borders:** `python3 probe_border.py` makes `run/border.html` in the same way: 25 trips near the borders and to the islands (`routes_border.py`). Every road must stay inside India (`python3 tools/in_india.py /tmp/border.json`). `python3 probe_border.py routes_random` does 16 trips between random towns and keeps the full text of the answers. `python3 ask.py trips.json` makes `run/ask.html` for single questions to the route service.
7. When everything is read: the last message with the table (what he wants in it is in the handoff and the chat).

## Tests (section 8)
`node a5.js out/index.html 9 ./ref.html`, `node big.js out/index.html 47 1500`, `node backtest.js out/index.html 11 1500`, `node extratest.js out/index.html`, `python3 run_ui.py out/test.html` (1,011 checks, 6 minutes), `python3 ui_any.py out/test.html` (82 checks), and `node offline.js out/test.html` (the listed routes on saved roads).
Spot against address: HP by PIN code and district (all), Open Charge Map by PIN, district and town (all), Jio-bp by place names near the spot (all). What didn't fit was read by hand, and left out if it stayed unclear.

## Sources read
- HP: whole list, rows 1 to 3,442 (row 2,740 missing). Only 30, 60 and 120 kW rows with a CCS2 plug
- Open Charge Map export of 27 Dec 2026: all 2,020 entries. Left out: 370 with a Google Place ID, closed, planned, private, no CCS2, spot and address in different places
- Jio-bp: the whole list (all 26 state sitemaps, 1,109 numbers, 1,112 stations), the page of every station
- ChargeZone: all 23 state pages (names, addresses, no spots) and about 91 station pages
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
- **Roads stay inside India (28 Dec):** the route service took short cuts through Nepal and Bangladesh (Kolkata - Guwahati, Lucknow - Siliguri, and Patna - Siliguri in our own table). Now a road with more than 6 km outside India is left out. If none is left, the page asks for a road past points on the main roads inside India (`GATES` in build.py), and says so. The outline is `data/land.txt` (`tools/mk_land.py`: DataMeet's outline, about 3 km wider than the border, the sea counts as inside; roughly without the areas beyond the Line of Control and the Line of Actual Control, where nobody can drive from India). It's never drawn on the page
- Trips to the Andaman and Nicobar Islands or Lakshadweep, to a spot more than 12 km from any road, or to a spot outside India get "Not possible by road" with the reason
- Eight towns of the search list were in the wrong state or place (Khairagarh, Sarupathar and six near a state border), and about 28 had an old or misspelled name (`MOVED` and `NEW` in build.py). The places in the charger texts use today's names too, and a risky answer now says to check the chargers on Google Maps, not to call them
- V-Green, dealers for one brand (BMW, Audi, Mercedes) and fleet chargers are left out

## Check-ins
None. On 27 December he asked to stop them: work only when he sends a message. Don't schedule new ones. A reply may use 20 web calls (WebFetch + WebSearch), so about 20 more stations each time.
