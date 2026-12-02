# Open findings of Task 2 (accepted by operator ruling; written 2026-12-01T13:00:02Z)

Task 2 ended with these findings of its last fresh review (review 4 of attempt 4, tree b25b025a016399b63271ad79b66b3833895c7544) still open. The operator accepted Task 2 with them listed by name (see the `T2: Ruling:` line of `../progress.md`). Every later task treats the rows named here as UNVERIFIED: it reads the primary source at pin 2 itself before it cites or acts on them, and never copies their wording into the draft unchecked.

## F9.1 (blocking at the review; accepted open)
- Where: `./artifacts/evidence-moved.md` rows :2395, :2404, :2443, :2465, :2483 and :2484 and the list lines :2706, :2708, :2714, :2718, :2722 and :2723.
- What: their "Correct:" and "Later task:" sentences tell Tasks 4 and 5 to replace baseline quotes (S-04 line 297 at :2395, :2404 and :2483; S-13 line 7 at :2484; the `brief.py` docstring lines 4 and 5 at :2443) and the pin 1 sentence "being unchanged (premise, S-253)" at :2465.
- What to do instead: the Constraints keep every baseline or pin 1 citation as dated (they are not rewritten): keep the old quote with its line number and add the pin 2 text beside it, cited "at pin 2". The rows added by the later fixes already say so.

## F9.2 (minor, open)
- The read-time cell of the feed's queue records for gap-3, gap-9 and gap-10 (feed lines 762, 768, 769) ends at 12:46:19Z. No register row and no evidence line holds that time. A later task must not write it as a read time of a register row; the facts those records carry were read at the earlier times the evidence states.

## F9.3 (minor, open)
- The gap-9 queue record (feed line 768) words the level-full chain as "one launched agent"; row :2468 of the evidence file says "the work agent the coordinator starts from the claim's handoff record". Use the row's wording.

## Routing
- Task 8: list rows F9.1 above as UNVERIFIED in the `search-scope` section's UNVERIFIED list.
- Task 9: list them in the `end` section's not-fully-re-read list, by name.
