#!/bin/sh
# The government's list of public chargers (BEE) -> data/bee.json, which tools/merge.py reads.   sh bee/make.sh <EV_PCS_Data_29277.pdf>
# BEE said yes on 28 December 2026 (their mail went to Tanishk), as long as they are named as the source
set -e
mkdir -p /tmp/bee
D=$(dirname "$0")
[ -n "$1" ] && python3 -I "$D/read_pdf.py" "$1"
python3 "$D/vet.py" > /tmp/bee/vet.log
python3 "$D/stations.py" > /tmp/bee/stations.log
python3 "$D/name_them.py" > /tmp/bee/names.log
tail -1 /tmp/bee/names.log
