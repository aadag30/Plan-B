# Plan B charger work: progress

Branch: `charger-work`. Live site: `main` (index.html, chargers.js, map.html, test.html, README.md). Working files: `work/` on this branch, copied from the kit.
The task: finish the charger locations for all of India, following the handoff PDF of 27 December 2026 (attached in the chat).

## How to restart
1. Read this file. The working copy is this branch, folder `work/` (`/home/claude/plan-b/work`). `git worktree` of main: `/home/claude/plan-b-main`.
   The scripts in `work/tools` also need `/home/claude/build` (the unzipped kit, for notes/) and `/home/claude/src/ref` (GeoNames IN.txt PIN codes, DataMeet state and 2011 district outlines).
2. Carry on from **Exact next step** below.
3. Top the check-ins back up to 10 (see **Check-ins**).

## Status, 27 December 2026, 19:00 IST
First full version is **live**: 4,473 chargers (2,597 HP, 1,339 Open Charge Map, 453 Jio-bp, 65 ChargeZone, 19 others), any trip on real roads, clear answers, map page, no samples. All tests of section 8 passed on it.

| Area | HP | Open Charge Map | Jio-bp (500 of 1,112) | ChargeZone | Checked | Live |
|---|---|---|---|---|---|---|
| 1. Coastal Karnataka and Kerala | yes | yes | yes | no | yes | yes |
| 2. Rest of the south | yes | yes | yes | no | yes | yes |
| 3. Maharashtra, Goa, Gujarat | yes | yes | yes | no | yes | yes |
| 4. Rajasthan and the centre | yes | yes | yes | started | yes | yes |
| 5. North | yes | yes | yes | no | yes | yes |
| 6. East | yes | yes | yes | no | yes | yes |
| 7. Northeast and Sikkim | yes | yes | yes | no | yes | yes |

## Exact next step
1. **ChargeZone** (WebFetch only; at most 20 web calls in a normal reply, 100 in a check-in). State pages read so far: Kerala, Madhya Pradesh, Rajasthan, Bihar, Uttarakhand, Odisha, Assam. The stations still to look up are in `work/data/cz_todo.txt`. Read each one's own page and take `geo.position` from its meta tags. Then read the other state pages (https://ev-stations.chargezone.co.in/location/<state>: gujarat, maharashtra, karnataka, tamil-nadu, andhra-pradesh, telangana, uttar-pradesh, haryana, punjab, himachal-pradesh, delhi, west-bengal, jharkhand, chhattisgarh, goa, jammu-and-kashmir), highways first. Leave out VinFast and BMW ones. Write them to `work/data/cz_a.txt`, one a line: `code lat,lon ST Name, area`.
2. **Jio-bp, the other 612 stations:** the sitemap (https://pulse.jiobp.com/sitemap.xml) should list every station with its town. Each one's page with `.md` at the end has its spot. Open only the ones in towns near the gaps (see `work/gaps.md`). Write them to `work/data/jio_b.txt`, same format as jio_a.txt.
3. **Tata MegaChargers, Voltran, Tata Power news, and GO EC, ChargeMOD, Zeon, KSEB, BPCL, Indian Oil, government lists:** find them with a search first (WebFetch asks for that), read the terms, take what fits the gaps. Single ones go to `work/data/more.json`.
4. Then `cd work/tools && python3 merge.py && cd .. && python3 build.py test && python3 build.py live`, run the tests, `python3 publish.py /home/claude/plan-b-main`, commit and push main, open the live page once.
5. Plan the listed routes again: `python3 probe2.py 0 31`, copy out/chargers.js to run/, push the branch, open `https://raw.githack.com/aadag30/Plan-B/<commit>/work/run/probe.html` in the cloud browser at 500 x 600, wait for FINISHED (about 7 minutes), take a png screenshot, `python3 /home/claude/unclip.py work/data/roads/a.json`. The same with `31 63` for b.json. Update `work/gaps.md`, publish, and send the last message with the table.

## Tests (section 8)
`node a5.js out/index.html 9 ./ref.html`, `node big.js out/index.html 47 1500`, `node backtest.js out/index.html 11 1500`, `node extratest.js out/index.html`, `python3 run_ui.py out/test.html` (1,011 checks, 5 minutes), `python3 ui_any.py out/test.html`, and `node offline.js out/test.html` (the listed routes on saved roads).
Spot against address: HP by PIN code and district (all), Open Charge Map by PIN, district and town (all), Jio-bp by place names near the spot (all). What didn't fit was read by hand, and left out if it stayed unclear.

## Sources read
- HP: whole list, rows 1 to 3,442 (row 2,740 missing). Only 30, 60 and 120 kW rows with a CCS2 plug
- Open Charge Map export of 27 Dec 2026: all 2,020 entries. Left out: 370 with a Google Place ID, closed, planned, private, no CCS2, spot and address in different places
- Jio-bp https://pulse.jiobp.com/llms.txt: page 1 of 3 (500 stations). Pages 2 and 3 can't be opened (?page=2 gives page 1 again). The state pages show 6 stations at a time, without spots
- ChargeZone: Kerala and Madhya Pradesh lists read (names and addresses), one station page
- Tata and Voltran pages: WebFetch wants them found by a search first

## Small decisions (for the last message)
- Only CCS2 chargers. HP's 15 kW units have the older Bharat DC-001 plug, so they're out
- A trip that our own measured highways don't cover from end to end goes to the route service. The measured highways themselves are unchanged (test a5: 1,410 trips the same, 0 different)
- Pumps right beside a divided road count as 8 km of detour at most, because the route service overstates it
- "Possible" means enough battery for two other chargers (or one and the destination) at every stop, and at least 15%. "Risky" is less than that
- The map page uses its own outline of India (DataMeet), not OpenStreetMap's map, because the borders of Jammu and Kashmir differ there
- V-Green, dealers for one brand (BMW, Audi, Mercedes) and fleet chargers are left out

## Check-ins
Only 10 can be scheduled at once. Wanted: every 3 hours for 2 days from 27 Dec 2026 16:00 IST, then one a day for 10 days (to 8 Jan 2027). Top up to 10 at every restart, and cancel what's left when finished.
