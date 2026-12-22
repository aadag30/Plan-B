# Plan B

An EV trip planner for South India, Goa and Maharashtra that gives every charging stop a backup. If a charger is down when you arrive, it reroutes you.

**This is a demo.** Charger names, trust scores and speeds are sample data. Don't plan a real drive with it.

## Try it

**Live site:** https://aadag30.github.io/Plan-B/

It works in any browser. There is nothing to install.

1. Pick one of 20 cars, its version and age, then your start, destination, battery level and load.
2. Set a time limit or budget if you have one, then choose a plan, such as fastest, cheapest or most trusted chargers.
3. Check the stops: how long to charge, what percentage to charge to, the trust score and the backup.
4. Tap **It's down** on any stop to see the trip reroute.
5. Tap **See the whole route** to check it in Google Maps, then use the **Drive to** buttons to go stop by stop.

## How it works

- **Range:** uses Autocar India road-test range where available, or an estimate from the maker's claimed range. It then cuts 10% for highway driving and adjusts for passengers and luggage.
- **Battery age:** assumes 2.3% of capacity is lost each year, the average in Geotab's 2026 study.
- **Cars:** based on the 20 best-selling electric cars of October 2026. The MG Comet is swapped for the MG ZS EV because the Comet can't use DC fast chargers.
- **Driving time:** changes with the leaving time. Road speeds and time-of-day traffic were set against typical weekday times on Google Maps for eleven routes. These are estimates, not live traffic, so each plan links to Google Maps to check.
- **Roads:** 59 places linked by a network of main roads. Distances and speeds are approximate, and it picks the quickest way through.
- **Climbs:** adds battery for the height difference between places, such as the climb to Ooty or Munnar.
- **Stops:** compares combinations of chargers and charge levels, and picks the best mix of time and charger trust.
- **Choice of plans:** tries several roads with several goals, then shows the best of each kind and whether it fits your limits.
- **Cost:** adds up sample charging prices and rough toll estimates. EVs are counted as toll-free on the Mumbai-Pune and Samruddhi expressways.
- **Backups:** where possible, you reach each stop with enough battery to get to the next charger, plus 5% spare. The app warns you about any stop where you can't.
- **Google Maps:** uses plain Google Maps links, so no API key is needed. One link shows the whole route with every stop, and separate buttons drive to one stop at a time from your current location. Stops are set to towns, with a link on each to search for real chargers nearby.
- **Rerouting:** replans from the broken charger using the battery you have left.

## Not included yet

- Live charger data and driver reports
- Live traffic, weather, every small hill, and rest breaks
- Night closures on forest roads, apart from a warning for Bandipur
- Exact toll prices
- Comparing actual battery with the plan
- Round trips, food, overnight stays and sightseeing

## Built with

Plain HTML, CSS and JavaScript, built with Claude.
