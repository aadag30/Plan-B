# Plan B

An EV trip planner for India, from Srinagar, Delhi and Siliguri down to Kanyakumari, that gives every charging stop a backup. If a charger is down when you arrive, it reroutes you.

**It uses 1,362 real chargers on thirty-five highways:**

- **South:** Bengaluru to Mumbai (through Hubballi, Kolhapur and Pune), to Chennai (through Krishnagiri and Vellore), to Hyderabad (through Anantapur and Kurnool), to Ooty (through Mysuru and Gudalur), to Coorg (through Mysuru), to Kochi (through Salem, Coimbatore and Thrissur) and to Kanyakumari and Thiruvananthapuram (through Salem, Madurai and Tirunelveli), Kochi to Thiruvananthapuram (through Alappuzha and Kollam), Chennai to Madurai (through Villupuram and Tiruchirappalli) with the road to Salem, Chennai to Vijayawada (through Nellore and Ongole), Hyderabad to Vijayawada (through Suryapet), and Vijayawada to Visakhapatnam (through Rajahmundry)
- **West and centre:** Mumbai to Goa (through Ratnagiri, or through Kolhapur and Amboli), to Ahmedabad (through Surat and Vadodara) and to Nagpur (the Samruddhi Expressway, or the old highway through Akola and Amravati, with Nashik, Shirdi and Chhatrapati Sambhajinagar on the way), Pune to Hyderabad (through Solapur), Ahmedabad to Jaipur (through Udaipur, then Ajmer, or Chittorgarh and Bhilwara), Nashik to Bhopal (through Dhule and Indore), and Hyderabad to Agra (through Nagpur, Jhansi and Gwalior)
- **North:** Delhi to Jaipur (the Delhi-Mumbai Expressway, or NH 48), to Agra (the Yamuna Expressway, or NH 44 through Mathura), to Chandigarh (through Panipat, Karnal and Ambala) and to Haridwar, Rishikesh and Dehradun (the Delhi-Dehradun Expressway, or NH 334 through Meerut), Chandigarh and Ambala to Amritsar (through Ropar or Ludhiana, then Jalandhar), Jalandhar and Amritsar to Jammu (through Pathankot), Jammu to Srinagar (NH 44), Agra to Jaipur (through Bharatpur and Dausa) and to Lucknow (the Agra-Lucknow Expressway, or NH 19 and NH 27 through Kanpur), Lucknow to Varanasi (through Sultanpur and Jaunpur) and to Gorakhpur (through Ayodhya), and Kanpur to Varanasi (through Prayagraj)
- **East:** Visakhapatnam to Kolkata (through Bhubaneswar and Kharagpur, with the road to Puri), Varanasi to Kolkata (through Dhanbad and Durgapur, with the road to Bodh Gaya), Nagpur to Kolkata (through Raipur and Sambalpur), and Kolkata to Siliguri (through Malda)

We haven't confirmed yet that they work, so please don't rely on it alone for a real drive. Everywhere else, charger names, trust scores and speeds are still sample data.

## Try it

**Live site:** https://aadag30.github.io/Plan-B/

It works in any browser. There is nothing to install.

1. Pick one of 20 cars, its version and age, then your start, destination, battery level and load. You can type an address, area, landmark or village anywhere in India, or use your location. In Mumbai, Pune, Bengaluru, Hyderabad, Chennai, Delhi and Kolkata you can also say which part of the city you're in.
2. Set a time limit or budget if you have one, then choose a plan, such as fastest, cheapest or most backups nearby.
3. Check the stops: how long to charge, what percentage to charge to, and the backups.
4. Tap **It's down** on any stop to see the trip reroute.
5. Already driving? Type the battery level your car really shows, and the rest of the trip is replanned from there.
6. Tap **See the whole route** to check it in Google Maps, then use the **Drive to** buttons to go stop by stop.

## How it works

- **Real chargers:** taken from Open Charge Map, the station lists of HP, ChargeZone, Jio-bp, Voltran and Tata Motors, and company news, mainly Tata Power's. Each one shows where it's listed and when that was last checked. ChargeZone and Jio-bp don't list the power, so there it's our own careful guess, and the app says so. They have no trust score, because we haven't confirmed them yet.
- **Side of the highway:** each real charger has the extra distance to reach it, worked out separately for each direction.
- **Parts of a city:** 67 areas in seven cities, each with its own distance and time to every road out of the city.
- **Range:** uses Autocar India road-test range where available, or an estimate from the maker's claimed range. It then cuts 10% for highway driving and adjusts for passengers and luggage.
- **Battery age:** assumes 2.3% of capacity is lost each year, the average in Geotab's 2026 study.
- **Cars:** based on the 20 best-selling electric cars of October 2026. The MG Comet is swapped for the MG ZS EV because the Comet can't use DC fast chargers.
- **Driving time:** changes with the leaving time. Road speeds and time-of-day traffic were set against typical weekday times on Google Maps, for eleven routes at first and then, in December 2026, for the highways added since. These are estimates, not live traffic, so each plan links to Google Maps to check.
- **Any start and end:** the page asks a free route service for the real road, compares it with our own highways, and picks chargers close to it. Where it follows our highways, it uses our own times, climbs and tolls. Elsewhere those are rougher. Only real chargers are used, so where our lists have too few, it says so instead of making a plan. The free services only suit light use.
- **Roads:** 98 places on a network of main roads. Distances and speeds are approximate, and it picks the quickest way through. Where the highway goes around a town, such as Thrissur or Surat, driving straight past counts as shorter.
- **North to south:** the two are linked by NH 48, through Mumbai, Ahmedabad, Udaipur and Jaipur, and by NH 44, through Hyderabad, Nagpur, Jhansi and Agra. We compared every such trip with the quickest road there (OSRM). Where that uses a road we don't have yet, the app says so, and where ours would be a long way round, such as Nashik to Delhi, it doesn't offer the trip.
- **Salem:** trips from Bengaluru use the newer highway from Hosur to Dharmapuri, about 20 km shorter than going through Krishnagiri. None of the lists we use has a charger on about 80 km of it, so the planner also tries the way through Krishnagiri.
- **Delhi to Jaipur and Agra:** a new expressway with few chargers runs next to an older highway with many. If a stop on the expressway has no safe backup, the recommended plan uses the older highway, as long as that takes at most an hour longer, or a tenth of a long trip. The way from Udaipur to Jaipur works the same: there's a long stretch with few chargers after Nathdwara, so some cars are sent through Chittorgarh and Bhilwara instead. The quicker plan is still there to pick.
- **Delhi to Dehradun:** we know of one charger on the new expressway that opened in April 2026, near Baraut. A car that would get there with under 20% and no backup is sent through Meerut instead, even if that takes up to two and a half hours longer. That road has chargers every 30 to 40 km.
- **Agra to Lucknow:** we found only one charger on the expressway, 101 km from its start and only on the side towards Lucknow. It's on map websites without a date, so it may be old, and the app says so. If a car would have to count on it, or would reach the next charger almost empty, the recommended plan goes through Kanpur instead, even if that takes up to two and a half hours longer.
- **Mumbai to Nagpur:** the Samruddhi Expressway takes about ten hours, but its chargers can only be reached from their own side. Towards Nagpur, we haven't found one for 360 km after Jalna. So unless a car can drive that far, the recommended plan takes the old highway through Akola and Amravati, 4 to 5 hours longer. Towards Mumbai they're over 130 km apart, so some cars with a small battery are sent the old way too. The app explains this, because another list may have a charger that ours don't.
- **Hyderabad to Visakhapatnam:** the quickest way goes through Khammam, which still has sample chargers. We looked for real ones there in December 2026 and found none we could trust. So if a car would have to charge there, the recommended plan goes through Vijayawada, where they're all real. That's about two hours more driving.
- **The east:** NH 16 follows the coast from Visakhapatnam to Kolkata, NH 19 goes from there to Varanasi, and the road from Nagpur goes through Raipur and Sambalpur. Our lists have gaps of 110 to 135 km around Brahmapur, between Barun in Bihar and Chandauli, from Prayagraj to Varanasi, and on each part of the road from Nagpur to Kharagpur. A car with a small battery may have no safe backup there, and the app warns about it. From Odisha to Durgapur, Dhanbad and Bodh Gaya, the usual road leaves NH 16 at Kharagpur. We don't have it yet, so most of those trips aren't offered.
- **Jammu to Srinagar:** we know of no charger on this road for about 140 km going up, from Tikri near Udhampur to Anantnag, and for about 105 km coming down. Cars with the smallest batteries can't climb that far, so the app has no plan for them and says why. The road can also close after snow or a landslide, and the app reminds you to check.
- **Nagpur to Jhansi:** the longest road here with the fewest chargers. Going north, the last 190 km have only one, near Talbehat, so a car with a small battery can get stuck there if it's down. The app warns about it.
- **Ooty:** trips from Mysuru go through Gudalur. The shorter Kalhatti road past Masinagudi is closed or limited for tourist cars, and Google Maps may still suggest it, so the app says so and its links go through Gudalur.
- **Climbs:** adds battery for the height difference between places, such as the climb to Ooty or Munnar, and for the hills on the way, such as those near Seoni, Keonjhar and Banihal.
- **Stops:** compares combinations of chargers and charge levels, and picks the best mix of time and charger trust.
- **Choice of plans:** tries several roads with several goals, then shows the best of each kind and whether it fits your limits.
- **Cost:** adds up charging prices and rough toll estimates. Real chargers use their listed price, or ₹24 a unit if there's no recent one. EVs are counted as toll-free on the Mumbai-Pune and Samruddhi expressways.
- **Backups:** where possible, you reach each stop with enough battery to get to the next charger, plus 5% spare. At real chargers it's enough to try two backups in a row, and at least 15%. If no plan is that safe, it picks the least risky one, and may use chargers up to 12 km off the highway instead of 5. The app warns you about any stop where you can't.
- **Google Maps:** uses plain Google Maps links, so no API key is needed. One link shows the whole route with every stop, and separate buttons drive to one stop at a time from your current location. Real chargers open at their exact spot. Sample stops are set to the town, with a link to search for real chargers nearby.
- **Rerouting:** replans from the broken charger using the battery you have left. If no charger ahead is in reach, it sends you back to the closest one behind you. If your real battery is lower or higher than planned, it also learns how much your car is using.

## Not included yet

- Real chargers on the other roads, live charger data and driver reports
- The Delhi-Mumbai Expressway south of Dausa, now the quickest way from Mumbai to Delhi, and its Surat to Vadodara part, about 20 minutes quicker than NH 48
- The Ganga Expressway, now the quickest way from Delhi to Lucknow and Kolkata, and the new expressway from Kanpur to Lucknow
- The Delhi-Katra Expressway, a little quicker from Delhi to Amritsar than NH 44
- The Purvanchal Expressway, about 50 minutes quicker from Lucknow to Gorakhpur than the road through Ayodhya
- Real chargers on the way through Khammam
- The road from Kharagpur through Durgapur to Malda, and the ones north from Indore and Bhopal
- Siliguri to Guwahati, and Chandigarh to Shimla and Manali. For Shimla and Manali, our lists had too few chargers in December 2026
- The new Bengaluru-Chennai expressway (NE 7). Trips to Chennai use the older highway through Krishnagiri and Vellore, where these chargers are
- More chargers on the coast road to Goa (NH 66). There are few in the lists we use, so a car with a small battery often can't keep two backups in reach there
- Live traffic, weather, every small hill, and rest breaks
- Night closures on forest roads, apart from a warning for Bandipur
- Exact toll prices
- Round trips, food, overnight stays and sightseeing

## Data credits

- Charger details: [Open Charge Map](https://openchargemap.org) contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [HP's charger list](https://www.hindustanpetroleum.com/pages/ev-charging), and the station lists of [ChargeZone](https://ev-stations.chargezone.co.in/location/maharashtra) and [Jio-bp](https://pulse.jiobp.com/location/maharashtra), read on 25 to 27 December 2026, those of [Voltran](https://www.voltran.in/) and [Tata Motors](https://ev.tata.cars/tata-ev-mega-chargers.html), read on 27 December 2026, Tata Power's news of [March 2026](https://www.pv-magazine-india.com/press-releases/tata-power-accelerates-intercity-e-mobility-with-180-kw-fast-charger-on-mumbai-ahmedabad-highway), [May 2026](https://www.tatapower.com/news-and-media/media-releases/ultra-fast-ev-charging-network), [July 2026](https://www.tatapower.com/news-and-media/media-releases/ev-charging-telangana), [September 2026](https://www.tatapower.com/news-and-media/media-releases/tata-power-and-tata-passenger-electric-mobility-ltd-expand-fast--charging-footprint-across-10-locations-in-india-clock-70000--charging-sessions) and [December 2026](https://www.uniindia.com/north-india/transport-haryana-ev-charging-station/283191), and Tata.ev's [news of May 2025](https://www.automotiveworld.com/news-releases/tata-ev-accelerates-indias-ev-journey-with-launch-of-10-tata-ev-megachargers/) and [November 2025](https://www.electrive.com/2025/11/15/india-tata-motors-opens-manned-public-charging-stations-in-india). One charger, on the Agra-Lucknow Expressway, is only on [Mappls](https://www.mappls.com/8pb7ko) and [CarDekho](https://www.cardekho.com/electric-charging-station/mainpuri), without a date
- Road distances: © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, measured with [OSRM](https://project-osrm.org). Routes between typed addresses come from the [FOSSGIS route service](https://routing.openstreetmap.de/about.html)
- Address search: [Photon by komoot](https://github.com/komoot/photon) and [Open-Meteo](https://open-meteo.com), which also gives the heights. Town names: [GeoNames](https://www.geonames.org), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Built with

Plain HTML, CSS and JavaScript, built with Claude.
