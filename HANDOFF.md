# Plan B handoff, 28 December 2026

Plan B is an EV road trip planner for India. This file says where things stand, what to build next, and the rules. The technical notes are in PROGRESS.md. That file is long, so search it for what a task needs instead of reading all of it.

## Where things stand
- Live site: https://aadag30.github.io/Plan-B/ and the map: https://aadag30.github.io/Plan-B/map.html
- Repo: https://github.com/aadag30/Plan-B. The branch `main` is the live site, `charger-work` has the working files.
- 10,814 chargers, 20 cars in 50 versions, and trips between any two places in India on real roads.
- The charger lists are finished and the doubles are out. Don't repeat those searches.
- "Check before you leave" went live today. Nothing is half done.

## The list, in order
Aadi approved this order on 28 December. The times include testing and are rough.

1. Double-check the range and charging speed of the 20 cars (1 hour)
2. Tidy up the page (1.5 to 2 hours)
3. "Report a problem" link (40 min)
4. Works with weak signal (1 to 1.5 hours)
5. Shared "It worked" and "It's down" buttons (1.5 to 2 hours). Aadi has to make a free database account first
6. Share or save a trip (1 hour)
7. Add a stop on the way (1.5 to 2 hours)
8. Return trip with one tap (45 min)
9. Pick your charging companies (1 hour)
10. Show which app you need at each stop (1 hour)
11. More cars, plus "my car isn't listed" (1 to 1.5 hours)
12. Meal and rest breaks (1 hour)
13. Overnight stops for long trips (2 hours, if there is a good free source)
14. "I'm low, find a charger now" (1 hour)
15. EV against petrol savings (45 min)
16. Newer highways, such as the Ganga Expressway (1 hour)
17. Food and toilets near stops (2 hours, if there is a good free source)
18. Add to home screen, like an app (30 to 40 min)
19. Hindi, then other languages (2 to 3 hours)
20. Charger updates every few months (1 to 2 hours each time)
21. Dark mode (45 min)
22. Live charger status, only if the companies agree to share it

**Taken off the list by Aadi:** counting weather and driving speed, the e-mails to the charging companies, and electric scooters and bikes. Don't bring them back unless he asks.

## Notes for number 1, the cars
- The figures are in `work/base.html`, in `CARS` (search for "Cars by brand"). The comment above it explains each number.
- The range there is the real-world range of a new car. The page itself takes 10% off for highway driving and more for age, so don't take those off again.
- 18 of the 50 versions use an Autocar India road test. The other 32 are estimates: the maker's claim times 0.7, or times what the same model reached in its test. Look at those first.
- Compare battery size, range and fast-charging speed with the maker's page and road tests. A range that is too high is the dangerous mistake. If sources differ, use the lower one.
- Run the tests before changing any figure. Afterwards `a5.js` and `better.js` will show differences for the changed cars. Check that each one comes from the new figures.
- Keep a table of what was checked, with the source, in `work/data/cars.md`.

## Notes for number 2, the page
- Results: the answer, the stops and "Check before you leave" come first. The battery chart and extra details open with a tap.
- Move "Already driving?" below the list of stops.
- Form: start with car, from and to. Fill in sensible values for the rest, which the driver can change.
- Shorten the notes under each stop, and don't say things twice.
- Footer: keep the safety warning and the map credits visible. Sources and method go on an "About" page. BEE must stay named as a source.
- Ask Aadi what bothered him on his phone before starting.

## Working with Aadi
- He supervises, Claude does the work. Short, simple, honest replies with the answer first. He is often on his phone.
- A question from him is not a go-ahead. Start building only when he says so.
- Make small decisions yourself and tell him at the end. Stop only for something that costs money, needs a password or a new account, or can't be undone.
- Update the live site only after all the tests pass, then look at the live page once.
- No scheduled check-ins. Keep usage low. Only one chat works on the site at a time.
- Give him github.io links. The preview site raw.githack.com fails in his Safari.
- Don't push phone calls to chargers, don't promise real test drivers, and don't remind him about the Student Builds form.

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
4. Test: copy `work` to `/tmp/t/work` and `/tmp/t2/work`, then run `work/tools/lane1.sh` and `work/tools/lane2.sh` side by side in the background. About 25 minutes. The results are in `/tmp/lane1.txt` and `/tmp/lane2.txt`.
5. Publish: `python3 publish.py /home/claude/plan-b-main`, then commit there and `git push origin HEAD:main`. GitHub needs 1 to 3 minutes. The shell can't open github.io, so look at it in the cloud browser with `?v=` and the commit number.
6. At the end, update PROGRESS.md and this list, and push `charger-work`.
