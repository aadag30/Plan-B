# Plan B charger work: progress

Branch: `charger-work`. Live site: `main` (index.html, test.html, README.md). Working files: `work/` on this branch, copied from the kit.
The task: finish the charger locations for all of India, following the handoff PDF of 27 December 2026 (attached in the chat).

## How to restart
1. Read this file. If `/home/claude/build` is gone, copy `work/` from this branch to `/home/claude/build`.
2. Carry on from **Exact next step** below.
3. Top the check-ins back up to 10 (see **Check-ins**).

## Exact next step
Read base.html's code, then collect all sources in bulk (Open Charge Map export, HP, Jio-bp, ChargeZone, Tata, Voltran, news, and new ones whose terms allow it).

## Areas
| Area | Chargers collected | Checked | Live |
|---|---|---|---|
| 1. Coastal Karnataka and Kerala | no | no | no |
| 2. Rest of the south | no | no | no |
| 3. Maharashtra, Goa, Gujarat | no | no | no |
| 4. Rajasthan and the centre | no | no | no |
| 5. North | no | no | no |
| 6. East | no | no | no |
| 7. Northeast and Sikkim | no | no | no |

## Code changes
- [ ] Trips between our own 98 places use the real-road path too (35 measured highways stay as they are)
- [ ] measure() checks every charger that matters, in batches
- [ ] Skip chargers far from the route; separate data file if the page gets heavy
- [ ] Clear answer at the top: possible, risky, not possible with the chargers we know
- [ ] Map page with every charger
- [ ] Wording: no samples, no "35 highways"

## Check-ins
Only 10 can be scheduled at once. Wanted: every 3 hours for 2 days from 27 Dec 2026 16:00 IST, then one a day for 10 days (to 8 Jan 2027). Top up to 10 at every restart, and cancel what's left when finished.

## Decisions so far
(none yet)
