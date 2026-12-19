### Variant 1 rebuttal (sonnet class)

Replies: concedes C-003 (Plan:332 asks for a `--base` case that Design:927 puts in I-3; Design:864 also lists it, so the design contradicts itself), C-006 (Task 28's list at Plan:332 and Design:864 omit the key/count/name rule; only Design:547 has it), C-005, C-012 and C-013 (all three re-checked and confirmed), and partly C-011 (Plan:201, 204, 332 already cover the error code, the cap refusal and the four waits ending in `DECISION NEEDED:`). Rejects V2's Blocking grades on C-007 and C-014.

Settled points:
- X-001 / C-004: withdraws "no I-1 task could write a move row" (Task 6 accepts the kind; Task 23 reads rulings). The `move` kind (Plan:85) and the `moved` selection reason (Plan:223) are clearly I-1. The Iteration-row clauses in Plan:276 and Plan:279 are contested (request and Design:927 say I-3; Design:883 says I-1). Verdict: a scope question that needs a person's ruling; Blocking (Decision) for those two clauses only, about 60%.
- C-006: V3's grade stands (the rule is present only as an acceptance line in Task 16, which names the wrong task).
- C-007: `test_turn_end_marker.py` scans whatever files exist (tests/skills/test_turn_end_marker.py:25, 128-149) and passes with the command absent; the fault is only the wording "with the new skill and command present" (Plan:337).
- C-009: trivially true in I-1 because Plan:25 and Plan:101 say unbuilt-wave verbs are not registered.
- C-013: `ALLOWED_STATUSES` is at `predicates.py:435`; `launch.py` has only `READY_STATUS`, `STAGE_OF_STATUS`, `PIPELINE_ARGS` (lines 72, 81, 99); Plan:287 puts all four in `launch.py`; Design:886 and Plan:33 name `predicates.py`.
- X-002 / C-014: the request's own clause ties the rule to the pull request base; `issue-12-words` is match-test data for a configured pattern.
- C-017: design ambiguity (Design:927 lists "--status reports" under I-3, Design:925 lists "wave 13 with the status verb" under I-1); the plan follows Design:110 and 459.

Forced L1: S-001 review-record defect only (read the grade, not the label); S-002 neither; S-003 review-record defect (counts unauditable, no plan grade changes); C-015 review-record defect that does not matter (the matrix is auto-inferred; INF-002 is unmapped although Tasks 10 and 11 cover it).

Final grades proposed: C-003 Blocking (Decision); C-004 Blocking (Decision) for the Iteration-row clauses only; C-005 Blocking (Missing); C-006 Blocking (Missing) (Medium if Plan:205 is counted as stating it); C-007 Note; C-009 Note; C-011 Medium; C-013 Medium; C-014 Note; C-017 Note.

Not checked: the cards themselves (S-001 to S-003 rest on the diff analysis); the design-sample branch names; whether the driver gates verbs by wave.

