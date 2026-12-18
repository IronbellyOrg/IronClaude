890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Probe for the failing review r1-1 (review-1.md); written before the fix.

family miss-definition-narrowed
defect form: a miss column or table that counts only one of the Task 1 miss kinds (labelled ask not reported)
command: grep -n -F -e "baseline missed" .dev/issues/1298/coverage/summary.md
before: summary.md:15 (per-form header "baseline missed"), summary.md:29 (per-route header "baseline missed"); the 4.1 table at summary.md:44 prints 0
coupled sites: sections 2, 3, 4.1, 4.3, 4.4 and 7 of summary.md; the functions that print them in summary.py (the `missed` list, the per-form loop, the per-route loop, section 4.3 and 4.4 blocks)

family route-table-not-measured
defect form: a route row that shows the readers' tag count as if it were measured
command: grep -n -F -e "hook-heuristic" .dev/issues/1298/coverage/summary.md
before: summary.md:35 (route row "15 ... measured in section 5") and summary.md:97 (form table "recall 12 of 129 records")
coupled sites: section 5 (precision and recall) and section 7 of summary.md; the route loop of summary.py

family t8-denominator
defect form: a T8 share whose denominator leaves out real asks without saying how many
command: grep -n -F -e "flagged by T8" .dev/issues/1298/coverage/summary.md
before: summary.md:86 "Asks with extracted text: 95; flagged by T8: 17 = 0.18"
coupled sites: section 6 of summary.md; the T8 computation in baseline.py (per detected ask) and the section 6 block of summary.py
after (family miss-definition-narrowed): section 2 and 3 tables now carry not reported, invented and wrongly settled columns; section 4 lists every miss kind with its status; 4.1 covers every form
after (family route-table-not-measured): the route table has a measured heuristic hits column; hook-heuristic row shows hits 7, route none row 5 (messages with a marker line excluded)
after (family t8-denominator): section 6 measures 233 of 233 real asks (detected 95, unmarked-chat 129, file 9)
