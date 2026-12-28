# Plan B

An EV trip planner for India. Type any start and end, and it finds the real road, says whether the trip is possible, risky or not possible with the chargers it knows, and gives the stops, times, costs and backups. If a charger is down when you arrive, it reroutes you.

**It uses 5,098 real fast chargers from public lists.** [See them all on a map](https://aadag30.github.io/Plan-B/map.html), by company. There are no sample chargers any more. 2,597 come from HP's list, 1,338 from Open Charge Map, 958 from Jio-bp's list, 150 from ChargeZone's and 55 from Voltran, Tata Motors, VDYUT, the governments of Uttarakhand and Ladakh, a guide, and the news.

We haven't confirmed yet that they work, and we don't know every charger in India, so please don't rely on it alone for a real drive.

**On thirty-five highways, we measured how far each charger is from the road and which side it's on:**

- **South:** Bengaluru to Mumbai (through Hubballi, Kolhapur and Pune), to Chennai (through Krishnagiri and Vellore), to Hyderabad (through Anantapur and Kurnool), to Ooty (through Mysuru and Gudalur), to Coorg (through Mysuru), to Kochi (through Salem, Coimbatore and Thrissur) and to Kanyakumari and Thiruvananthapuram (through Salem, Madurai and Tirunelveli), Kochi to Thiruvananthapuram (through Alappuzha and Kollam), Chennai to Madurai (through Villupuram and Tiruchirappalli) with the road to Salem, Chennai to Vijayawada (through Nellore and Ongole), Hyderabad to Vijayawada (through Suryapet), and Vijayawada to Visakhapatnam (through Rajahmundry)
- **West and centre:** Mumbai to Goa (through Ratnagiri, or through Kolhapur and Amboli), to Ahmedabad (through Surat and Vadodara) and to Nagpur (the Samruddhi Expressway, or the old highway through Akola and Amravati, with Nashik, Shirdi and Chhatrapati Sambhajinagar on the way), Pune to Hyderabad (through Solapur), Ahmedabad to Jaipur (through Udaipur, then Ajmer, or Chittorgarh and Bhilwara), Nashik to Bhopal (through Dhule and Indore), and Hyderabad to Agra (through Nagpur, Jhansi and Gwalior)
- **North:** Delhi to Jaipur (the Delhi-Mumbai Expressway, or NH 48), to Agra (the Yamuna Expressway, or NH 44 through Mathura), to Chandigarh (through Panipat, Karnal and Ambala) and to Haridwar, Rishikesh and Dehradun (the Delhi-Dehradun Expressway, or NH 334 through Meerut), Chandigarh and Ambala to Amritsar (through Ropar or Ludhiana, then Jalandhar), Jalandhar and Amritsar to Jammu (through Pathankot), Jammu to Srinagar (NH 44), Agra to Jaipur (through Bharatpur and Dausa) and to Lucknow (the Agra-Lucknow Expressway, or NH 19 and NH 27 through Kanpur), Lucknow to Varanasi (through Sultanpur and Jaunpur) and to Gorakhpur (through Ayodhya), and Kanpur to Varanasi (through Prayagraj)
- **East:** Visakhapatnam to Kolkata (through Bhubaneswar and Kharagpur, with the road to Puri), Varanasi to Kolkata (through Dhanbad and Durgapur, with the road to Bodh Gaya), Nagpur to Kolkata (through Raipur and Sambalpur), and Kolkata to Siliguri (through Malda)

Anywhere else, the planner asks a free route service when you plan the trip.

## Try it

**Live site:** https://aadag30.github.io/Plan-B/

It works in any browser. There is nothing to install.

1. Pick one of 20 cars, its version and age, then your start, destination, battery level and load. You can type an address, area, landmark or village anywhere in India, or use your location. In Mumbai, Pune, Bengaluru, Hyderabad, Chennai, Delhi and Kolkata you can also say which part of the city you're in.
2. Read the answer at the top: possible, possible but risky, or not possible with the chargers we know, with the km and place of the gap.
3. Set a time limit or budget if you have one, then choose a plan, such as fastest, cheapest or most backups nearby.
4. Check the stops: how long to charge, what percentage to charge to, and the backups.
5. Tap **It's down** on any stop to see the trip reroute.
6. Already driving? Type the battery level your car really shows, and the rest of the trip is replanned from there.
7. Tap **See the whole route** to check it in Google Maps, then use the **Drive to** buttons to go stop by stop.

## How it works

- **Chargers:** fast ones only, with a CCS2 plug, from Open Charge Map, the station lists of HP, Jio-bp, ChargeZone, Voltran and Tata Motors, the stations of the Uttarakhand government on the Char Dham roads and of the Ladakh government, VDYUT's own page, a news report for Agartala, a guide for Gangtok, and company news, mainly Tata Power's. We left out the ones marked closed, planned or private, and the ones whose spot didn't fit their address. Two entries of one company within 150 metres count as one. Each charger shows where it's listed and when that was last checked. ChargeZone and Jio-bp don't list the power, so there we assume 60 kW, or 30 kW a plug, and the app says so. Some of their spots, and those of the two governments' stations, are only right to about a kilometre, so those link to the address. We haven't confirmed that any of them work.
- **The answer at the top:** a trip is possible if the car reaches every stop with enough battery for two other chargers, or one and the destination, and with at least 15%. It's risky if a stop has less than that. It's not possible if there's a stretch that the car can't cross even with a full battery, and then the app names that stretch. If the free map service leaves a question open, the app says that the answer isn't sure and offers to check again.
- **Side of the highway:** each charger has the extra distance to reach it, worked out separately for each direction. On our thirty-five highways that's built in. On other roads, the app asks the route service about the chargers that the plan counts on, up to 30 in one question. The service can overstate the way to a pump across a divided road, so for pumps right beside the road we count 8 km at most.
- **Parts of a city:** 67 areas in seven cities, each with its own distance and time to every road out of the city.
- **Range:** uses Autocar India road-test range where available, or an estimate from the maker's claimed range. It then cuts 10% for highway driving and adjusts for passengers and luggage.
- **Battery age:** assumes 2.3% of capacity is lost each year, the average in Geotab's 2026 study.
- **Cars:** based on the 20 best-selling electric cars of October 2026. The MG Comet is swapped for the MG ZS EV because the Comet can't use DC fast chargers.
- **Driving time:** changes with the leaving time. Road speeds and time-of-day traffic were set against typical weekday times on Google Maps, for eleven routes at first and then, in December 2026, for the highways added since. These are estimates, not live traffic, so each plan links to Google Maps to check.
- **Any start and end:** for typed addresses, and for places that our thirty-five highways don't connect, the page asks a free route service for the real road, compares it with our own highways, and picks chargers within about 5.5 km of it. Where it follows our highways, it uses our own times, climbs and tolls. Elsewhere those are rougher. The free services only suit light use.
- **Inside India only:** the route service often takes a short cut through Nepal or Bangladesh, for example from Kolkata to Guwahati. The page leaves out every road that leaves India. If that leaves none, it asks for one that passes points on the main roads inside India, and it tells you. For an island, or a spot without a road, it says so.
- **Roads:** the thirty-five highways link the biggest of 98 places on a network of main roads. Distances and speeds are approximate, and it picks the quickest way through. Where the highway goes around a town, such as Thrissur or Surat, driving straight past counts as shorter.
- **When the quickest road has too few chargers:** new expressways often have none where the old highway has plenty. So if there's no safe plan on the quickest roads, the page looks for a line of chargers from start to end that your car can follow, and asks for the road along it (up to three times). It leaves out ways over a much higher mountain pass, because many of those close in winter. If only a longer road works, the answer says so. The same happens when a car can't do a trip on our own highways.
- **North to south:** the two are linked by NH 48, through Mumbai, Ahmedabad, Udaipur and Jaipur, and by NH 44, through Hyderabad, Nagpur, Jhansi and Agra. We compared every such trip with the quickest road there (OSRM). Where that uses a road we don't have yet, the app says so, and where ours would be a long way round, such as Nashik to Delhi, it uses the route service instead.
- **Salem:** trips from Bengaluru use the newer highway from Hosur to Dharmapuri, about 20 km shorter than going through Krishnagiri. None of the lists we use has a charger on about 80 km of it, so the planner also tries the way through Krishnagiri.
- **Delhi to Jaipur and Agra:** a new expressway with few chargers runs next to an older highway with many. If a stop on the expressway has no safe backup, the recommended plan uses the older highway, as long as that takes at most an hour longer, or a tenth of a long trip. The way from Udaipur to Jaipur works the same: there's a long stretch with few chargers after Nathdwara, so some cars are sent through Chittorgarh and Bhilwara instead. The quicker plan is still there to pick.
- **Delhi to Dehradun:** we know of one charger on the new expressway that opened in April 2026, near Baraut. A car that would get there with under 20% and no backup is sent through Meerut instead, even if that takes up to two and a half hours longer. That road has chargers every 30 to 40 km.
- **Agra to Lucknow:** we found only one charger on the expressway, 101 km from its start and only on the side towards Lucknow. It's on map websites without a date, so it may be old, and the app says so. If a car would have to count on it, or would reach the next charger almost empty, the recommended plan goes through Kanpur instead, even if that takes up to two and a half hours longer.
- **Mumbai to Nagpur:** the Samruddhi Expressway takes about ten hours, but its chargers can only be reached from their own side. Towards Nagpur, we haven't found one for 360 km after Jalna. So unless a car can drive that far, the recommended plan takes the old highway through Akola and Amravati, 4 to 5 hours longer. Towards Mumbai they're over 130 km apart, so some cars with a small battery are sent the old way too. The app explains this, because another list may have a charger that ours don't.
- **The east:** NH 16 follows the coast from Visakhapatnam to Kolkata, NH 19 goes from there to Varanasi, and the road from Nagpur goes through Raipur and Sambalpur. Our lists have gaps of 110 to 135 km around Brahmapur, between Barun in Bihar and Chandauli, from Prayagraj to Varanasi, and on each part of the road from Nagpur to Kharagpur. A car with a small battery may have no safe backup there, and the app warns about it.
- **Jammu to Srinagar:** we know of no charger on this road for about 140 km going up, from Tikri near Udhampur to Anantnag, and for about 105 km coming down. Cars with the smallest batteries can't climb that far, so the app has no plan for them and says why. The road can also close after snow or a landslide, and the app reminds you to check.
- **Nagpur to Jhansi:** the longest road here with the fewest chargers. Going north, the last 190 km have only one, near Talbehat, so a car with a small battery can get stuck there if it's down. The app warns about it.
- **Ooty:** trips from Mysuru go through Gudalur. The shorter Kalhatti road past Masinagudi is closed or limited for tourist cars, and Google Maps may still suggest it, so the app says so and its links go through Gudalur.
- **Climbs:** adds battery for the height difference between places, such as the climb to Ooty or Munnar, and for the hills on the way, such as those near Seoni, Keonjhar and Banihal.
- **Stops:** compares combinations of chargers and charge levels, and picks the best mix of time and charger trust.
- **Choice of plans:** tries several roads with several goals, then shows the best of each kind and whether it fits your limits.
- **Cost:** adds up charging prices and rough toll estimates. Chargers use their listed price, or ₹24 a unit if there's none from 2026. EVs are counted as toll-free on the Mumbai-Pune and Samruddhi expressways.
- **Backups:** where possible, you reach each stop with enough battery to get to the next charger, plus 5% spare. It's enough to be able to try two backups in a row, and to arrive with at least 15%. If no plan is that safe, it picks the least risky one, and may use chargers up to 12 km off the highway instead of 5. The app warns you about any stop where you can't.
- **Google Maps:** uses plain Google Maps links, so no API key is needed. One link shows the whole route with every stop, and separate buttons drive to one stop at a time from your current location. Chargers open at their exact spot, or at their address if their list only gives a rough spot.
- **Rerouting:** replans from the broken charger using the battery you have left. If no charger ahead is in reach, it sends you back to the closest one behind you. If your real battery is lower or higher than planned, it also learns how much your car is using.

## Where the gaps still are

We planned 57 routes both ways on 28 December 2026, and a few more in the hills and the Northeast, with a Tata Nexon EV (45 kWh) and a Tata Tiago EV (24 kWh), from 90% to 20%. If the quickest road has too few chargers, the site also looks for a road that has more. These are the longest stretches where we know of no fast charger, on the best road we found:

- **Srinagar to Leh:** about 320 km, from Srinagar to Khaltsi
- **Shillong to Silchar and Agartala:** about 225 km, between Shillong and Badarpur, and then 215 km from Karimganj to Agartala
- **Mumbai to Nagpur:** about 140 km, between Bhiwandi and Sinnar on the new expressway, or between Jalna and Khamgaon on the old road. Through Jalgaon it's about 105 km, but that way is over 100 km longer
- **Jammu to Srinagar:** about 120 km going up, between Udhampur and Kokernag, and 110 km coming down
- **Sambalpur to Kharagpur (for Kolkata):** about 130 km, between Keonjhar and Baharagora
- **Dehradun to Uttarkashi:** about 110 km, from Mussoorie to Uttarkashi
- **Siliguri to Gangtok:** about 110 km. We know of one charger near Gangtok, on the Rumtek road, but it's a detour of about 14 km, so the planner doesn't count on it
- **Jodhpur to Jaisalmer:** about 110 km
- **Raipur to Visakhapatnam:** about 110 km, between Charama and Kondagaon
- **Bhopal to Jhansi:** about 110 km, between Khurai and Talbehat
- **Guwahati to Dibrugarh:** about 110 km, between Nagaon and Bokakhat
- **Nagpur to Raipur:** about 105 km, between Sadak Arjuni and Rajnandgaon

On the quickest road the gap is longer on Patna to Siliguri (140 km), Udaipur to Jodhpur (150 km), Hyderabad to Srisailam (145 km), Jaipur to Indore through Kota (140 km) and Varanasi to Patna (130 km).

## Not included yet

- Which chargers really work, live charger data and driver reports
- Live traffic, weather, every small hill, and rest breaks
- Night closures on forest roads, apart from a warning for Bandipur
- Exact toll prices
- Round trips, food, overnight stays and sightseeing

## Data credits

- Charger details: [Open Charge Map](https://openchargemap.org) contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [HP's charger list](https://www.hindustanpetroleum.com/pages/ev-charging), and the station lists of [ChargeZone](https://ev-stations.chargezone.co.in/location/maharashtra) and [Jio-bp](https://pulse.jiobp.com/location/maharashtra), read on 25 to 28 December 2026. HP's list was read in full on 27 December 2026 and all 1,112 stations on Jio-bp's by 28 December 2026. Open Charge Map's [export](https://github.com/openchargemap/ocm-export) is from 27 December 2026. Also those of [Voltran](https://www.voltran.in/) and [Tata Motors](https://ev.tata.cars/tata-ev-mega-chargers.html), read on 27 and 28 December 2026, Tata Power's news of [March 2026](https://www.pv-magazine-india.com/press-releases/tata-power-accelerates-intercity-e-mobility-with-180-kw-fast-charger-on-mumbai-ahmedabad-highway), [May 2026](https://www.tatapower.com/news-and-media/media-releases/ultra-fast-ev-charging-network), [July 2026](https://www.tatapower.com/news-and-media/media-releases/ev-charging-telangana), [September 2026](https://www.tatapower.com/news-and-media/media-releases/tata-power-and-tata-passenger-electric-mobility-ltd-expand-fast--charging-footprint-across-10-locations-in-india-clock-70000--charging-sessions) and [December 2026](https://www.uniindia.com/north-india/transport-haryana-ev-charging-station/283191), and Tata.ev's [news of May 2025](https://www.automotiveworld.com/news-releases/tata-ev-accelerates-indias-ev-journey-with-launch-of-10-tata-ev-megachargers/) and [November 2025](https://www.electrive.com/2025/11/15/india-tata-motors-opens-manned-public-charging-stations-in-india). The Uttarakhand government's stations at its tourist rest houses come from the [Garhwal Post of 17 May 2025](https://garhwalpost.in/25-e-charging-stations-set-up-for-e-vehicles-along-char-dham-yatra-routes/), which gives the towns and the power, and their spots are the towns' in GeoNames and Wikipedia, or worked out from the distance along the road. The Ladakh government's come from its [news of 10 July 2026](https://ladakh.gov.in/?p=59353), which doesn't give the power. [VDYUT's station near Sinnar](https://vdyut.in/stations/sinnar) comes from its own page, read on 28 December 2026. The one in Agartala is in [India Today NE of 23 June 2026](https://www.indiatodayne.in/tripura/story/agartala-gets-tripuras-first-capex-based-ev-charging-hub-1413091-2026-06-23), which gives the power but not the plug, and the one in Gangtok in [Spinny's guide to Sikkim](https://www.spinny.com/blog/top-ev-charging-stations-in-sikkim/), which gives the plug but not the power. Its spot is from [Tata's page of the building](https://dealer-locator.cars.tatamotors.com/tata-cars-service-centre-rangeet-auto-rumtek-road-auto-accessories-stores-adampool-gangtok-171218/Home). The spots of Agartala's Power House, The Leela in Mumbai, iLabs in Hyderabad, Hotel Sai International on NH 48, Taksh Galaxy Mall in Vadodara, SS Plaza in Gurugram, Hotel Dalvi at Shirol and Achampeta Junction in Kakinada are from © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors. One charger, on the Agra-Lucknow Expressway, is only on [Mappls](https://www.mappls.com/8pb7ko) and [CarDekho](https://www.cardekho.com/electric-charging-station/mainpuri), without a date
- Road distances: © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, measured with [OSRM](https://project-osrm.org). Routes between typed addresses come from the [FOSSGIS route service](https://routing.openstreetmap.de/about.html)
- Address search: [Photon by komoot](https://github.com/komoot/photon) and [Open-Meteo](https://open-meteo.com), which also gives the heights. Town names and PIN codes, used to check each address: [GeoNames](https://www.geonames.org), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- State and district outlines, for the map page, to check each spot and to keep roads inside India: [DataMeet](https://projects.datameet.org/maps/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Built with

Plain HTML, CSS and JavaScript, built with Claude.
