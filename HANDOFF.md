# Plan B handoff, 29 December 2026

Plan B is an EV road trip planner for India. This file says where things stand, what to build next, and the rules. The technical notes are in PROGRESS.md. That file is long, so search it for what a task needs instead of reading all of it.

## Where things stand
- Live site: https://evplanb.web.app/, the map: https://evplanb.web.app/map.html, and the sources: https://evplanb.web.app/about.html
- **The address (since 29 December 2026):** evplanb.web.app is Firebase Hosting, free plan, site `evplanb` in his project `plan-b-97314`. On `main`, the site is in `_live/`; a push there runs `.github/workflows/publish.yml`, which uses the GitHub secret `FIREBASE_SERVICE_ACCOUNT` (he made it; never ask for it). The free limit is 10 GB a month, about 15,000 new visitors; over it the site is switched off until the next month or until he pays. The old address, aadag30.github.io/Plan-B/, only forwards and keeps the trip in the link: `work/old/`. Saved trips stay with the old address.
- Repo: https://github.com/aadag30/Plan-B. The branch `main` is the live site, `charger-work` has the working files.
- 10,814 chargers, 37 cars in 74 versions, and trips between any two places in India on real roads. In English and Hindi.
- **Numbers 1 to 21 of the list are built and live** (29 December). Number 22 can't be built until the companies share their live status. Nothing is half done.
- **Pages for ten popular trips** (29 December, he said yes): `mumbai-to-goa-by-ev.html`, Mumbai to Pune and Ahmedabad, Delhi to Jaipur, Agra and Chandigarh, Bengaluru to Mysuru, Chennai, Hyderabad and Coorg. For people who search on Google. The first page links to them ("Popular trips"). They're in English only. Another trip on our own highways: one line in `work/data/trips.json`, then `tools/pics.py` for its picture. Trips on other roads (Delhi to Manali) can't have a page yet, because pages.js only plans on our own highways.
- **Google Search Console:** not set up. It needs his Google account: he adds https://evplanb.web.app/ as "URL prefix" and sends the code of the HTML tag (it isn't a secret). It goes into the live page's head (`more7.py`) and has to stay there. Then he presses Verify and adds `sitemap.xml` under Sitemaps.
- **Waiting for him:** which language comes after Hindi, an e-mail address for problem reports (until then they go to GitHub), somebody who reads the Hindi, and "update the chargers" around the end of March 2027.

## The list
The owner approved this order on 28 December. All of it is live unless it says something else.

1. The range and charging speed of the 20 cars
2. A tidier page
3. "Report a problem"
4. Works without a signal: the pages, the chargers and the last trip stay on the phone
5. "It worked" and "It's down", shared with other drivers
6. Share or save a trip
7. Stops on the way (up to three)
8. The way back with one tap
9. Pick your charging companies
10. The app for each stop
11. 17 more cars, and "My car isn't listed"
12. Breaks and meals
13. Nights on long trips
14. "I'm low, find a charger"
15. Savings against petrol
16. Newer highways, such as the Ganga Expressway: offered when they're much quicker
17. Food and toilets near stops
18. Home screen, like an app
19. Hindi. DONE. **Other languages: one list of sentences each. He has to say which one is next**
20. Charger updates every few months: `work/UPDATE.md` is the recipe. The next one is due around the end of March 2027, when he says "update the chargers"
21. Light and dark
22. Live charger status: **not built, only if the companies agree to share it.** The government's Unified Bharat e-Charge (live since 15 August 2026 in the BHIM app, first in five states) may open such data later. Look again when he asks

**Taken off the list by the owner:** counting weather and driving speed, the e-mails to the charging companies, and electric scooters and bikes. Don't bring them back unless he asks.

## Small decisions that he was told about
- **Own car:** asks for the highway range, the battery size and the minutes from 10 to 80%.
- **Breaks:** 15 minutes after two and a half hours at the wheel, 45 minutes for lunch (12 to 3 pm) and dinner (7:30 to 10 pm), eaten at a charger if it fits. Nights: stop by 7 to 11 pm, go on at 5 to 10 am. Off until he asks for them; on long drives the page offers them.
- **"I'm low":** the six closest chargers in reach, by air plus a third for the road. If there is none, the national highway helpline 1033.
- **Petrol:** 15 km a litre, ₹109 a litre, electricity at home ₹8 a unit. All three can be changed.
- **Companies:** 15 names and "All others". A link brings its own choice, but doesn't change the phone's.
- **Newer highways:** one question to the route service after a plan on our own highways. Offered if it's more than 45 minutes and 8% quicker and stays in India. It isn't chosen by itself, because its chargers are only looked up when the driver taps "Plan on that road". If this car can't do that road, or isn't at least 10 minutes quicker with its stops, the plan from before comes back and the page says why. On 29 December the Ganga Expressway had none of our chargers on up to 319 km, too far for a Nexon.
- **Hindi:** the button at the top, never by itself. Names stay in English letters. `about.html` stays in English.
- **Drivers' answers** from the last 60 days show at the charger, here and on the map. They don't change anyone else's plan. Each answer has its own random number, so two answers can't be linked to one phone.

## The database (Firebase, his own free account)
- Address (not a secret): https://plan-b-97314-default-rtdb.asia-southeast1.firebasedatabase.app. It's `DB` in `work/build.py`. The rules are in `work/data/firebase-rules.json`, and he published them himself.
- One line for each phone and charger under `/r`: ok, down or no (taken back), and the time. Nobody can delete or read anything else through the page.
- To clear wrong reports, he opens the Firebase console, Realtime Database, Data, and deletes the lines under `r` that start with the charger's number. Or everything under `r`.
- **Tests never write to it.** The test page has a pretend address. `publish.py` stops if a live page has the pretend one.

## Working with the owner
- He supervises, Claude does the work. Short, simple, honest replies with the answer first. He is often on his phone.
- A question from him is not a go-ahead. Start building only when he says so.
- Make small decisions yourself and tell him at the end. Stop only for something that costs money, needs a password or a new account, or can't be undone.
- Update the live site only after all the tests pass, then look at the live page once.
- No scheduled check-ins. Keep usage low. Only one chat works on the site at a time.
- Give him evplanb.web.app links. The preview site raw.githack.com fails in his Safari.
- Don't push phone calls to chargers, and don't promise real test drivers.

## Rules for data
- Read a new site's terms first. If a site refuses, note it and move on. Don't work around it.
- Don't open or use statiq.in, not even its search results. Statiq chargers on Open Charge Map are fine.
- Don't copy from ChargeDekho, PlugShare, Reliable Charge, A Plus Charge or Tata Power's station finder. Leave out V-Green.
- Google Maps is for checking only. Never store its names, reviews or coordinates.
- Leave the repo SK963/indian-household-travel-survey alone.
- ChargeZone: WebFetch only, 8 to 10 pages at a time. A reply can do about 20 web lookups.
- Route service (routing.openstreetmap.de): one question every 1.2 seconds, save each answer, don't ask twice.
- Chargers: fast ones with a CCS2 plug, not closed, planned or private. Each needs a named source, a date and a clear spot. Two of one company within about 150 m are one. Never fill a gap with a guess.
- Use a price only from a 2026 listing, otherwise 24 rupees a unit with `guess: true`.
- "Possible" only when real listed chargers are at every stop. Every road stays inside India.

## Setting up a new chat
1. Add the repo with push access and clone `charger-work` into `/home/claude/plan-b`.
2. Run `sh /home/claude/plan-b/work/setup.sh`. It also puts `main` into `/home/claude/plan-b-main`.
3. Build: `cd /home/claude/plan-b/work/tools && python3 merge.py && cd .. && python3 build.py test && python3 build.py live`. Without changes, `out/index.html` is the same as the live one.
4. Test: copy `work` to `/tmp/t/work` and `/tmp/t2/work`, then run `work/tools/lane1.sh` and `work/tools/lane2.sh` side by side in the background. About 45 minutes, with nothing else running. The results are in `/tmp/lane1.txt` and `/tmp/lane2.txt`: read "passed N failed M", because `run_ui.py` always ends with exit 0. If one check fails with "Checking the chargers along the road…", the machine was slow: run that test again on its own.
5. Publish: `python3 publish.py /home/claude/plan-b-main`, then commit there and `git push origin HEAD:main`. GitHub needs 1 to 3 minutes. The shell can't open web.app or github.io, so look at it in the cloud browser with `?v=` and the commit number.
6. At the end, update PROGRESS.md and this list, and push `charger-work`.
7. A new sentence on the page needs its Hindi in `work/lang/hi.txt` (English, a tab, Hindi). `node work/lang/check.js` checks that file, and `ui_hi.py` finds English that is left on the Hindi page.
