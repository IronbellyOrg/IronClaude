890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Probe for the failing review r2-1 (review-2.md); written before the repair.

family file-ask-same-decision-counted-as-miss
defect form: a file ask that the settled files record as the same decision as a marker the baseline reports is still counted as not reported
command: grep -n -F -e "same decision" .dev/issues/1298/coverage/summary.md
before: summary.md:25 (sentence "that ask is not shown to be the same decision, so they stay counted as not reported") and summary.md:64 (4.2 header "not proven to be the same decision"); counts that include those rows: summary.md:20-21 (form table rows announced-file-ask 3 and unannounced-write 6, all not reported), summary.md:56-58 (4.1 rows), summary.md:115-116 (failed criteria "3 asks" and "6 asks" undetected), summary.md:33 (route row sweep-marker not reported 1)
coupled sites: the form table (section 2), the route table (section 3), the miss-kind table (section 4), 4.1, 4.2 and the failed criteria of section 7 of summary.md; the row loop and the failed-criteria builder in summary.py; parse_settled in baseline.py (it drops the note column that names the same decision)
after (family file-ask-same-decision-counted-as-miss): summary.md section 2 and 3 count the two file asks (3df3d2b8, 4210e41b) as reported through the marker of the same decision; failed criteria now read 2 of 3 and 5 of 6; the "not shown to be the same decision" sentence is replaced by the rule sentence
