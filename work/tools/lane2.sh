cd /tmp/t2/work
{ for w in 360 1000 390; do echo "== run_ui $w"; python3 run_ui.py out/test.html $w; echo "exit $?"; done; echo "== ui_any"; python3 ui_any.py out/test.html; echo "exit $?"; echo "== check_test"; python3 check_test.py out/test.html; echo "exit $?"; echo "== names"; python3 names_test.py out/test.html; echo "exit $?"; echo LANE2 DONE; } > /tmp/lane2.txt 2>&1
