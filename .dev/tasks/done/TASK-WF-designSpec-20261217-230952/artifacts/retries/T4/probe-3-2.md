890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Probe for the failing review r3-2 (review-3.md); written before the ladder step.

family dropped-option-not-measured
defect form: a miss kind the baseline can measure is printed as "not measured" and left to a later task
command: grep -n -F -e "not measured" .dev/issues/1298/coverage/summary.md
before: summary.md:49 (row "dropped option or required field | not measured"), summary.md:51 (row "incomplete coverage reported as complete | not measured")
coupled sites: section 2 and 3 tables, section 4 miss-kind table and failed criteria of summary.md; the miss-kind rows in summary.py; the per-record fields of baseline.py (it keeps no `--options` text)

family t8-file-ask-truncated
defect form: a T8 measurement run on text cut at 6,000 characters while the summary says it measured the whole text
command: grep -n -F -e "6000" .dev/issues/1298/coverage/baseline.py
before: baseline.py:58 (slim cuts each input string at 6000) and baseline.py:174 (T8 text cut again at 6000); summary.md:109 says "the content of its `Write`"; summary.md:115 prints the file-ask row 8 of 9
coupled sites: section 6 of summary.md and its T8 table; the t8_rec fields in baseline.py and the T8 rows in summary.py
