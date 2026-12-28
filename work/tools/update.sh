#!/bin/sh
# Number 20 of the list: the part of a charger update that needs no web lookups. sh work/tools/update.sh
# Gets Open Charge Map's newest export (about 5 minutes), makes its list again and says what changed. The site stays as it is until you build, test and publish. work/UPDATE.md has the other lists
set -e
S=/home/claude/src/ocm-export; W=/home/claude/plan-b/work
if [ -e "$S/.git" ]; then git -C "$S" pull -q --depth 1; else mkdir -p "$S"; git clone -q --depth 1 --filter=blob:none --sparse https://github.com/openchargemap/ocm-export "$S"; git -C "$S" sparse-checkout set --no-cone '/data/IN/' '/data/referencedata.json'; fi
git -C "$S" log -1 --format='export of %cd'
cp "$W/data/new_ocm.json" /tmp/new_ocm_before.json; cp "$W/data/ocm_all.json" /tmp/ocm_all_before.json; cp "$W/data/ocm_checked.json" /tmp/ocm_checked_before.json
cd "$W/tools"; python3 ocm2.py > /tmp/ocm2.txt; python3 mk_ocm.py > /tmp/mk_ocm.txt; python3 fin_ocm.py > /tmp/fin_ocm.txt
python3 ocm_diff.py /tmp/new_ocm_before.json
