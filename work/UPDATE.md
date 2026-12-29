# Updating the chargers (number 20 of the list)

**When:** every three months or so. The lists were read on 25 to 28 December 2026, so the next time is around the end of March 2027. No scheduled check-ins: the owner says "update the chargers". Plan 1 to 2 hours and most of the 20 web lookups of a reply. Do the sources in this order, push after each one, and put the new date in `seen`.

1. **What drivers said.** Open `https://plan-b-97314-default-rtdb.asia-southeast1.firebasedatabase.app/r.json` in the cloud browser, save the text to /tmp/r.json, then `python3 work/tools/reports.py /tmp/r.json`. It lists the chargers that drivers called down. Look at those first on Google Maps (only looking). Not there or closed: a line in `data/off.json`. Also read the open issues: `gh issue list -R aadag30/Plan-B`.
2. **Open Charge Map, no web lookups:** `sh work/tools/update.sh` gets the newest export, makes `data/new_ocm.json` again and says what is new, gone, moved or has other power. Read the new ones by hand: company, name, spot. A wrong one: its number in BAD in `tools/mk_ocm.py`. On 29 December 2026 it found no changes. It points at o313503 Grand Hyundai, Palakkad (its plug is marked "planned"), but that one is on ChargeZone's own list too (2qlpPg), so it stays.
3. **ChargeZone:** https://ev-stations.chargezone.co.in/llms.txt lists all stations. The codes that aren't in `data/todo_cz.json` are new: add them there, `python3 tools/next_cz.py`, and go on as in PROGRESS.md ("ChargeZone: finished"). WebFetch only, 8 to 10 pages at a time. Codes that are gone from the list: `data/off.json`.
4. **Jio-bp:** the 26 state lists (https://pulse.jiobp.com/sitemaps/location/<state>.xml), new numbers into `data/todo_jio.txt`, `python3 tools/next_jio.py`, the .md pages in the cloud browser (PROGRESS.md, "Jio-bp: finished"). Lines go into `data/jio_b.txt`.
5. **HP:** the public table on https://www.hindustanpetroleum.com/pages/ev-charging had 3,442 rows. Only the rows after the last number are new, if HP adds them at the end. Lines like those in `data/hp_n.txt`, then `python3 tools/hp1.py`, `hp2.py`, `hp3.py`, `mk_hp.py`.
6. **The government's list (BEE):** is there a newer PDF than 26 October 2025 on https://beeindia.gov.in? Then `sh work/bee/make.sh <the PDF>`, and change the date in `build.py`, `map.html`, `about.html`, `README.tpl.md` and `publish.py`.
7. **Tata's MegaChargers** (https://ev.tata.cars/tata-ev-mega-chargers.html) and **Voltran** (https://www.voltran.in/): compare with `data/tata_list.txt` and the `v` rows of `data/more.json`. Only with a clear spot.
8. **Prices:** a price counts if its listing is less than a year old, otherwise it's 24 rupees with `guess: true`. The petrol price and the date in `about.html` too.
9. **Newer cars and their figures:** `data/cars.md` has the rules and sources.
10. **Put it together:** `cd work/tools && python3 merge.py && cd .. && python3 build.py test && python3 build.py live`, the full tests (HANDOFF.md, step 4), `python3 publish.py /home/claude/plan-b-main`. New ones on our own 35 highways only count there once they're measured (`tools/own_measure.js`, PROGRESS.md: "How they were measured"). Everywhere else they count at once.

The pages for popular trips (`mumbai-to-goa-by-ev.html` and nine more) are worked out again with every live build. Change `day` and `iso` in `data/trips.json`, and check the note about tolls for Mumbai to Pune there.

The date of the last update stands in `about.html` ("We last read these lists in ..."). Change it.
