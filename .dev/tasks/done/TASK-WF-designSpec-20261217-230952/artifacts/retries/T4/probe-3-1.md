890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Probe for the failing review r3-1 (review-3.md); written before the repair.

family incorrect-merge-undercount
defect form: a same-decision group rule that links only the notes worded "same decision as" or "same ask as" with an id, so restatements worded another way or named without an id are left out of the incorrect-merge count
command: grep -n -E -e "same|repeat|restat" .dev/issues/1298/coverage/batch-5-settled.md .dev/issues/1298/coverage/batch-1-settled.md .dev/issues/1298/coverage/batch-3-settled.md
before: batch-5-settled.md:14 (note "chat restatement of the same plan-approval decision as 1092bdff"), batch-1-settled.md:19 and :22 (notes "Repeat of the gate question above in the same wait segment" and "Repeat of the go request above in the same wait segment"), batch-3-settled.md:31-34 (notes already linked); summary.md:47 prints 5 splits from 7 groups
coupled sites: the SAME_ALL pattern and the group builder in summary.py; the section 4 rows, section 4.5 table and failed-criteria lines of summary.md; the sentence at summary.md:82 that says what a group joins
after (family incorrect-merge-undercount): summary.py links a row whose note says same, repeat or restate and names another labelled record by id, and links an id-less "Repeat of ... above" note to the nearest earlier labelled marker, selection or dispatch record of the same log; summary.md section 4 now counts 8 splits in 11 groups (was 5 in 7), 85e95b13 joins 1092bdff, bdbff955 joins a1eeffa0 and da897806 joins a2a6ba3b
