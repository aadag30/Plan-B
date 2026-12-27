#!/bin/sh
# Sets up a new chat. Clone the charger-work branch into /home/claude/plan-b first, then: sh /home/claude/plan-b/work/setup.sh
set -e
R=${ROOT:-/home/claude}; P=$R/plan-b; S=$R/src/ref
mkdir -p "$S"; [ -e "$R/build" ] || ln -s "$P/work" "$R/build"
# the live site, next to the working branch
if [ ! -e "$R/plan-b-main" ]; then git -C "$P" fetch -q --depth 1 origin main:refs/remotes/origin/main; git -C "$P" worktree add -q -B main "$R/plan-b-main" origin/main; fi
# reference files: PIN codes (GeoNames) and outlines (DataMeet)
T=$(mktemp -d)
git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/symerio/postal-codes-data "$T/p"
git -C "$T/p" show HEAD:data/geonames/IN.txt > "$S/IN.txt"
git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/datameet/maps "$T/m"
git -C "$T/m" show HEAD:docs/data/geojson/states.geojson > "$S/docs_data_geojson_states.geojson"
for x in shp dbf shx; do git -C "$T/m" show HEAD:Districts/Census_2011/2011_Dist.$x > "$S/dist2011.$x"; done
rm -rf "$T"
python3 -c "import shapely" 2>/dev/null || pip install -q --break-system-packages shapely
python3 -c "import playwright" 2>/dev/null || pip install -q --break-system-packages playwright
[ -e /usr/bin/google-chrome ] || echo "The page tests need Chrome at /usr/bin/google-chrome: change executable_path in run_ui.py and ui_any.py"
echo "Ready. Open Charge Map's raw export isn't needed for the work that's left."
