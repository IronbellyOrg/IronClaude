# Open findings of Task 10 (accepted by ruling; written 2026-12-02T03:47:52Z)

Task 10 ended after attempt 2: its last fresh review (tree e7b0d4c3160293802fe622181f1f06240bbed712) left the two findings below open. F1.1 (register rows and read times) and F4.1 (minor) were fixed and checked by that review.

## F2.1 (blocking at the review, open; routed to Task 11)
- Where: old Task 18 criterion "`grep -c 'slot: S'` of the draft equals the number of entries that need a slot": the unanchored count prints 22, not 18, because four log lines of the `end` section quote the label (draft lines about 2905, 2906, 2911 and 2912).
- What stands: the summary defines the check as the anchored pattern (count 18, total 18, read 2026-12-02T03:28:11Z) and says the unanchored count is not the check; the 18 slots S1 to S18 are unique and contiguous.
- What to do: Task 11 rewords those four log lines when it rebuilds the change-log block, so that the unanchored count is 18 too (queue record in the feed).

## F3.1 (blocking at the review, open; recorded, not reverted)
- Where: the sections `gap-13` (Task 6's Writes), `gap-14` (Task 4's... see the feed) and `gap-16` (Task 5's Writes) were edited by Task 10 although earlier tasks list them in their Writes; `gap-14` and `gap-17` are the sections the `unowned` queue records at feed lines 773 and 776 name.
- Why it was done: each edit applies an `unowned: <section>` queue record that the plan's MC-01 route sends to Task 10 (feed lines 773, 776, 1231, 1232 and 1233), and each rests on a source read in this plan (for example #1013's owner decision on the daily cap, read in Task 8; step H5 of the Handoff duty at the contract line 339 at pin 2). Nothing was reverted: the plan has no other route for a fact found after the owning task finished.
- Also: for this pass only the `register` section was extended inside Task 10 (rows S-61, S-62, S-208, S-265 extended, S-269 appended, 10 cell pipes each) under the same route; the other `unowned: register` records stay for Task 11.
- What to do: Task 11's independent review sees the whole draft against the plan; the orchestrator lists this in the final summary.
