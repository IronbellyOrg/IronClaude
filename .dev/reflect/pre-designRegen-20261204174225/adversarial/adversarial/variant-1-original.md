persona: analyzer
model_class: opus
model: claude-gw-tier1a (opus alias)

(Persisted by the orchestrator from the reflect-reviewer agent's returned card. PLAN = .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/TASK-WF-designRegen-20261204-174057.md, SPEC = .dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md, CONTRACT = src/superclaude/core/WORKER-CONTRACT.md, TESTS = tests/skills/test_worker_contract.py, FIRST = .dev/reflect/pre-design-20261204171036/adversarial/adversarial/merged-output.md.)

## Verdict
FAIL: the plan fixes most of Revision 1, but two blocking gaps remain: the O9 test row does not have to pin the words that name the line 446 clause (F1), and the new Never entry forbids the release that a person's own order authorizes (F10).

## Findings

A1. Blocking (Missing). Affected action: the Task 4 test row and the acceptance criteria of Tasks 3 and 4.
- Claim: F1 requires the ninth row's limits to include "the words that name the line 446 clause". Task 4 only says "(<limit clauses from the O9 bullet>,)". Task 3 says the bullet names that clause, but neither task requires those words to be one of the pinned limits and no acceptance criterion checks for them; Task 4 can pass with an O9 row that never pins the link to line 446. SPEC says O9 "must name the line 446 clause". Constraint for the executor: Task 3 says each limit occurs exactly once in the whole contract, so the limit cannot quote the clause text word for word (that text is also on line 446); it has to be a paraphrase.
- Citations: SPEC:442, SPEC:19; PLAN:64, PLAN:68, PLAN:75.
- If corrected: Task 4's row and acceptance name a limit that pins O9's reference to the line 446 clause, occurring only in the O9 bullet.

A2. Blocking (Decision). Affected action: the Never entry Task 3 adds and the text Task 8's `test_never_bullet_carries_the_settlement_limit` pins.
- Claim: the new Never entry reads "release a worker terminal except under the standing order of the Terminal settlement sub-bullet". Task 1's last item, following F10, makes the person's own order "itself the authority to release", and that release skips the order's three conditions, so it is not "under the standing order". The late order after the worktree is deleted is the same case. A coordinator following the Never list would refuse a release F10 requires. The first review raised this as INV-006 (its merged F10); Revision 1 fixed only the state and authority part.
- Citations: PLAN:39, :64, :120; SPEC:454; FIRST:78.
- If corrected: the Never entry and its pinned test string also allow "or on the person's own order under the Terminal settlement sub-bullet", or O9 covers that order; the text pinned by Tasks 3 and 8 changes.

A3. Medium. Task 1 dropped the rule from the section 6 draft that "a row Orca shows `retained` gets `not-releasable`". Task 1 sets `not-releasable` only for results that are not done. A done-closeout row that Orca shows `retained` is never releasable and gets no final mark; it stays `terminal-pending`/`waiting`, so the whole Run's worker list is read at every wake (8 pages for 769 rows) and the row is counted as "waiting" indefinitely. Citations: PLAN:36-37; SPEC:88, :145, :195. If corrected: Task 1 adds one clause and Task 6 pins it.

A4. Medium. Task 9 says paper-run row B (`person-kept`) names "the owner's-order case". The only owner's-order case in Task 7 reopens a `release-failed` mark and releases once; no walkthrough case covers `person-kept` set by the person's own message. Citations: PLAN:110, :132, :135. If corrected: Task 7 gains a `person-kept` case and row B cites it.

A5. Note. Task 3's acceptance requires "standing order of 2026-12-04" in the Terminal settlement sub-bullet and Task 6 pins it in `_post_merge_block()`, which also contains line 446 that gains the same words; removing the words from the sub-bullet only would still pass. Citations: PLAN:64, :67, :100; TESTS:5225-5236.
A6. Note. If an O9 limit is a substring of the O9 key phrase it can still occur "exactly once", but `text.replace(limit, "")` then also removes the key phrase, so the limit-deletion test fails; Task 4's pytest acceptance would catch it but Task 3 does not forbid the overlap. Citations: TESTS:4585-4591, :4612-4618; PLAN:64.
A7. Note. Task 3's acceptance says "the colon clause is covered", which no test can check; Task 8's test checks only the text before the colon, and line 446 has other colons (in `/sc:closeout`), so the test should anchor on ": every step below". Citations: PLAN:67, :120; CONTRACT:446.
A8. Note. F8 asks for the rows and the totals in the pull request description; Task 9 puts the rows in `./artifacts/paper-run.md` and copies only the totals. Citations: SPEC:452; PLAN:136.
A9. Note (consumer-unknown). WC-10 says the coordinator "stops, retries or releases only on Orca's stall proofs or the person's recorded stop under WC-6"; the O9 release is neither. The sentence is about liveness and line 116 already releases after `worker_done`, so this is probably fine, but the plan does not reconcile it. Citations: CONTRACT:48, :116.
A10. Note. Task 4 says the zip with `strict=True` is at TESTS:4583-4588 (copied from F1); the zip is at 4585-4587, 4583 is the `bullets` line.

## Coverage assessment
Section 0 covered except the retained-row rule (A3) and the Never-entry conflict (A2). Revision 1: F1 partly covered (the 446-naming limit is missing, A1); F2, F3, F4 (the 15 paths match exactly), F5, F7, F9, F11, F12 covered; F6 covered, weakly verified (A7); F8 covered with A8; F10 covered in Task 1 but contradicted by the Never entry (A2). Task order matches the Revision 1 note. No task edits closeout.md or sc-closeout-protocol; Task 10 only reads closeout.md:76 and the line is present. Best-practice grade: 3 of 5.

## What I checked
Read in full: the brief, the plan, the spec (sections 0 to 11 and Revision 1). In part: CONTRACT 296-331, 434-461, 112-141, 46-48, 238-248 and every "releas" hit; TESTS 4470-4690 and 5215-5530; docs/designs/issue-closeout-coordinator-route.md 1-6 and headings; a grep of tests for pins on standing orders, line 446 and the Never bullet (only tests/skills/test_coordinator_protocol.py:524-596, which pins O5); closeout.md:76; FIRST, to avoid re-raising fixed findings (A2 is the only repeat). Confirmed plan line numbers: 446, 451, 457, 316, 318, 439, 139, 4485-4568, 4584, 4601-4618, 4666-4679, 5239, 5248, 5413, 5475. No test was run.

reviewer_model_self_report: Claude Opus 4.x family (served through the claude-gw-tier1a gateway alias)
