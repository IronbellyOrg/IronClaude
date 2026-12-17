# Follow-up candidates from the Gate P review (review 1 of 3, verdict: PASS)

Medium or note items. None blocks and none triggered a revision. No issue was opened; the owner decides.

From the merged report (`spec-panel-review-1.md`, ledger row L1):
- L1 (MAJOR label, Medium): the approval checkpoint for adopting v2's optional fields is unclear (section 8 "RP-5 may follow C1 to C3 or record why not").

From the first-round seat reports, whose text reached the coordinator cut off (the seats were re-run; these items come from the visible part only, not from a merged ledger):
- Contract 1 (counts): "derivable counts" from ledger rows are not the same measure as stoprule's per-claim owner counts (one MAJOR plus one MINOR claim on one defect versus two MAJOR claims both give severity_max MAJOR). Name the metrics kept. (seat t5b-1, Medium)
- Contract 2 (fail-closed parsing): "No port" plus a refusal test for uncovered cases has no disposition if the test fails; `ledger.py:111` and `:150` tolerate one invalid block when another reviewer's block is valid. (seats t5a-1 and t5c-1, Medium)
- Convergence wording "RP-5 may follow C1 to C3 or record why not" can weaken the owner's D1 condition. (seat t5a-1, Medium)
- The Gate P bullet claimed a grep "prints nothing" while its own text contained the searched phrase. (three seats, note; fixed in the file after the review, see section 7.1)
- OQ-7 "date" is a trigger, not a calendar date. (seat t5a-1, note)
