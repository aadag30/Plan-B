# Number 16 of the list: newer highways. build.py runs this after more4.py
rep('<section id="opts" aria-label="Choose your plan">','<div id="newer" hidden></div>\n<section id="opts" aria-label="Choose your plan">')
rep("function go(){\n keepTrip();",part('newer.js')+"function go(){\n keepTrip();")
rep("draw();checks();showKeep();","draw();checks();showKeep();newer();")
rep("globalThis.planB={setCo,","globalThis.planB={askOnce,setCo,")
# the names of the newest expressways, on any road that we look up
rep("['the Ganga Expressway',/Ganga Exp/i],['the Purvanchal Expressway',/Purvanchal/i]]","['the Ganga Expressway',/Ganga.*Exp/i],['the Purvanchal Expressway',/Purvanchal/i],['the Bengaluru-Chennai Expressway',/Bengaluru.*Chennai.*Exp|Chennai.*Bengaluru.*Exp|\\bNE-? ?7\\b/i],['the Delhi-Amritsar-Katra Expressway',/Katra.*Exp|Delhi.*Amritsar.*Exp|\\bNE-? ?5A?\\b/i],['the Amritsar-Jamnagar Expressway',/Amritsar.*Jamnagar/i],['the Trans-Haryana Expressway',/Trans.?Haryana|Ambala.*Kotputli/i],['the Bundelkhand Expressway',/Bundelkhand/i],['the Raipur-Visakhapatnam Expressway',/Raipur.*(Visakhapatnam|Vizag)/i]]")
rep("</style>\n<main class=\"w\">","#newer{border:2px solid var(--y);border-radius:10px;padding:14px 16px;margin-bottom:22px;max-width:80ch}#newer button{margin-top:10px}\n</style>\n<main class=\"w\">")

rep("const n=LOOK[key];delete LOOK[key];if(n&&","const n=LOOK[key],q2=TRYNEW;delete LOOK[key];TRYNEW=null;if(newNoGood(q2,key,r));else if(n&&")
rep("""<span class="note">There's a quicker way for part of this trip""","""<span class="note" id="partN">There's a quicker way for part of this trip""")
