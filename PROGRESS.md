# Plan B charger work: progress

Branch: `charger-work`. Live site: `main` (index.html, chargers.js, map.html, test.html, README.md). Working files: `work/` on this branch, copied from the kit.
The task: finish the charger locations for all of India, following the handoff PDF of 27 December 2026 (attached in the chat).

## How to restart
1. Read this file. The working copy is this branch, folder `work/` (`/home/claude/plan-b/work`). `git worktree` of main: `/home/claude/plan-b-main`.
   The scripts in `work/tools` also need `/home/claude/build` (the unzipped kit, for notes/) and `/home/claude/src/ref` (GeoNames IN.txt PIN codes, DataMeet state and 2011 district outlines).
2. Carry on from **Exact next step** below.
3. Top the check-ins back up to 10 (see **Check-ins**).

## Status, 27 December 2026, 20:40 IST
Live: 4,525 chargers (2,597 HP, 1,339 Open Charge Map, 485 Jio-bp, 85 ChargeZone, 19 others). Any trip on real roads, clear answers, map page, no samples. All tests of section 8 passed on it.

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
A check-in run may use at most 100 web calls (WebFetch + WebSearch), a normal reply 20. The cloud browser isn't counted, but ChargeZone refuses it, so don't use it there. When WebFetch says a site is limited for now, go on with another site and try that page once more later. Batches of about 10 pages per site work.
1. **ChargeZone, 236 stations left:** `python3 work/tools/next_cz.py 40` prints the next ones with the address of each page (gaps and highways first). WebFetch each one with: "Write only the value of the geo.position meta tag, exactly as written." Add to `work/data/cz_a.txt`: `code lat,lon ST Name, area` (a MegaCharger: `code lat,lon ST TATA.ev MegaCharger Place, area`). The state pages show about 25 stations each, so big states have more. https://ev-stations.chargezone.co.in/llms.txt (628,000 characters) lists them all, without spots.
2. **Jio-bp:** `python3 work/tools/next_jio.py 40` prints the next pages (small places first, from the lists per state in `work/data/todo_jio.txt`). Prompt: "Write one line only: coordinates exactly as written|address." Add to `work/data/jio_b.txt`. Sitemaps of 15 states are still unread (listed at the top of that file).
3. **Tata MegaChargers, Voltran, Tata Power hubs** (Suryapet, Narketpalle, Sangli, Yamuna Expressway were named in the news of 2026), **and GO EC, ChargeMOD, Zeon, KSEB, BPCL, Indian Oil, government lists:** find them with a search first (WebFetch asks for that), read the terms, take what fits the gaps. Single ones go to `work/data/more.json`.
   One search for each of the longest gaps in `work/gaps.md` too (for example "EV charging station Srinagar Garhwal Pipalkoti", "Ramban Banihal EV charging", "Sikkim EV charging Rangpo", "Keonjhar EV charging station"): news or a company page with the place is enough for `more.json`, if it says that it's open and fast (CCS2).
4. Check the spots: `cd work/tools && python3 chk_jio.py jio_b.txt` and `python3 chk_jio.py 'cz_*.txt'` show addresses that don't name a place near the spot.
5. Build: `python3 merge.py && cd .. && python3 build.py test && python3 build.py live`, run the tests, `python3 publish.py /home/claude/plan-b-main`, commit and push main.
6. Plan the listed routes again: `python3 probe3.py` (starts from the saved roads, only measures new chargers), push the branch, open `https://raw.githack.com/aadag30/Plan-B/<full commit>/work/run/probe.html` in the cloud browser at 500 x 600, wait for FINISHED (4 to 6 minutes), take a png screenshot right after it, then in work/: `python3 tools/unclip.py data/roads/all.json` (reads the newest png). `python3 table.py` prints the table for the last message, `node gapends.js out/test.html 90` where the longest gaps are. Update `work/gaps.md`, publish again.
7. When everything is read: the last message with the table (what he wants in it is in the handoff and the chat), then cancel the check-ins that are left.

## Tests (section 8)
`node a5.js out/index.html 9 ./ref.html`, `node big.js out/index.html 47 1500`, `node backtest.js out/index.html 11 1500`, `node extratest.js out/index.html`, `python3 run_ui.py out/test.html` (1,011 checks, 5 minutes), `python3 ui_any.py out/test.html` (60 checks), and `node offline.js out/test.html` (the listed routes on saved roads).
Spot against address: HP by PIN code and district (all), Open Charge Map by PIN, district and town (all), Jio-bp by place names near the spot (all). What didn't fit was read by hand, and left out if it stayed unclear.

## Sources read
- HP: whole list, rows 1 to 3,442 (row 2,740 missing). Only 30, 60 and 120 kW rows with a CCS2 plug
- Open Charge Map export of 27 Dec 2026: all 2,020 entries. Left out: 370 with a Google Place ID, closed, planned, private, no CCS2, spot and address in different places
- Jio-bp https://pulse.jiobp.com/llms.txt: page 1 of 3 (500 stations). Pages 2 and 3 can't be opened (?page=2, ?page_no=2 and ?p=2 give page 1 again). 11 of the 26 state sitemaps, and 32 station pages near the gaps
- ChargeZone: all 23 state pages (names, addresses, no spots) and 23 station pages
- Tata and Voltran pages: WebFetch wants them found by a search first. News of 2025 and 2026 found, not read yet: autocarpro.in (Tata Power hubs, 14 Voltran sites in Andhra Pradesh and Telangana)

## Small decisions (for the last message)
- Only CCS2 chargers. HP's 15 kW units have the older Bharat DC-001 plug, so they're out
- A trip that our own measured highways don't cover from end to end goes to the route service. The measured highways themselves are unchanged (test a5: 1,410 trips the same, 0 different)
- Pumps right beside a divided road count as 8 km of detour at most, because the route service overstates it
- "Possible" means enough battery for two other chargers (or one and the destination) at every stop, and at least 15%. "Risky" is less than that
- If the quickest roads have no safe plan, the page looks for a line of chargers that the car can follow, and asks for the road along it (at most three more roads). Roads over a much higher pass are left out. The answer says when a plan takes a longer road
- If a car can't do a trip on our own measured highways, other roads are tried before the site says it's not possible. If it's risky there, a button looks for a road with more chargers
- The map page uses its own outline of India (DataMeet), not OpenStreetMap's map, because the borders of Jammu and Kashmir differ there
- V-Green, dealers for one brand (BMW, Audi, Mercedes) and fleet chargers are left out

## Check-ins
Only 10 can be scheduled at once. Wanted: every 3 hours for 2 days from 27 Dec 2026 16:00 IST, then one a day for 10 days (to 8 Jan 2027). Top up to 10 at every restart, and cancel what's left when finished.
Booked now (UTC): 27 Dec 16:27, 19:27, 22:27; 28 Dec 01:27, 04:27, 07:27, 10:27; 30 Dec 10:27; 1 Jan 10:27; 4 Jan 10:27. Next ones to add, in this order: 28 Dec 13:27, 16:27, 19:27, 22:27; 29 Dec 01:27, 04:27, 07:27, 10:27; then daily at 10:27 for the days that are missing up to 8 Jan.
