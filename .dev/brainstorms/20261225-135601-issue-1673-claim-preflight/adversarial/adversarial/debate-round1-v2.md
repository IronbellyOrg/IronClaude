# Round 1 statement: V2 (sonnet, refactorer)

Terms: T is the moment a past claim is replayed. Side A is today's claim checks. Side B is the new script. A "hold" is the answer "needs a look" or "unknown".

## Position summary
V2 is the best base because it answers the question with the fewest moving parts: one collection, one pure function for both sides, and a pass rule where "unknown" on a good start counts against the script. It should still borrow V1's claim time, merged-cover rule, label order, hold limit, cap on wasted cases and handling of edited issue text.

## Steelman of V1
V1's strongest case: a replay is only worth something if later knowledge cannot help the script and the sample cannot hide its mistakes, and V1 guards both. It moves T back to the claimer's assignment so a pull request opened during the claim is not credited (2.5). It draws good starts from all claims, because "Drawing only from unflagged claims would hide the good starts that side B is most likely to refuse" (2.6 step 3). It refuses "close as fixed" on a branch name alone, "because one issue can need several pull requests" (2.4). It sees that a script holding nearly every good issue could still pass, and closes that gap (section 5, line 4). All four are right, and my variant misses or weakens three of them.

## Steelman of V3
V3's strongest case: an experiment that rebuilds the past from today's records will flatter the script, so any fact that cannot be proven dated must count as missing. It is correct that "Commit dates alone do not prove when a commit arrived on a branch" (decision 5). Its pass rule is internally even: a hold with a matching reason can earn a catch, and a hold on a good start always costs a refusal. Its scorer boundary tests (deliverable 5: "59.999 versus 60 seconds", "zero missed waste") are the most thorough of the three.

## Strengths claimed
1. It says up front what the experiment can show: "whether the script beats doing nothing without refusing good issues" (section 0).
2. Refusals are counted strictly where it matters: "skip", "close as fixed" or "unknown" on a good start all count (section 6). This matches the brief's rule that "unknown" is never permission to claim.
3. Holds earn no catch (section 6), so the script cannot win by flagging everything.
4. One pure function serves both sides, so the four stops exist once: separate scripts were rejected as "duplicated stops that could drift apart" (2.8).
5. The text-reading rules are admitted to be part of side B, so `collect.py` is frozen with it (section 4). V1 and V3 also hash the collector, but only V2 says why.
6. Reader cost is small and tested first: a 5-case trial with a stated failure action, and a person checks every "wasted" label and every split (2.6).
7. The filter has a zero-tolerance fallback: "If even one is labelled wasted, the filter is dropped and every claim is read" (2.6).
8. The time rule uses real read time, because "Time on saved data is close to zero and proves nothing" (section 6).
9. Every code deliverable names its failing-first tests, and rollback is one folder delete (sections 7 and 8).

## Weaknesses identified in the others
1. V1: unknown from lost history on a good start is free. Line 3 counts only stops, and line 4 excepts "holds caused only by lost history" (section 5). Such a start is blocked in practice and counted by neither line.
2. V1: it reads files from local git, and "files that local git no longer has are lost" (2.5). Pull requests closed without a merge are the likeliest to be missing, so the abandoned work it should find turns into "unknown".
3. V1: two collection rounds and a second collector command (deliverables 2 and 6), so two waits on the coordinator.
4. V1: a versioned state record and an ordered check list (2.8 "Room to extend"), plus three repeat runs of a function it calls free of randomness (section 5). Neither helps answer PASS or FAIL.
5. V3: the outcome is close to fixed in advance. An issue naming no path makes the overlap check "unknown" (decision 2), any answer but "claim" on a good start is a refusal, and only one is allowed (pass rule). Two good issues that name no file are enough to fail.
6. V3: shared source hubs are not excluded (decision 3), so busy files also produce holds that count as refusals.
7. V3: it needs a trusted old text snapshot and proof of each branch head (decision 5). Its own risk list says "Historical gaps can dominate the result". The run would mostly measure missing records.
8. V3: two humans label every claim in batches of 60 at up to 8 hours a batch (deliverable 3). With the brief's 385 claim comments that is 7 batches, up to 56 hours, before any code is scored. The brief says efficiency matters as much as testing.
9. V3: one `runner.py` holds both sides, scorer and hash checks, so "only one person edits the shared runner at a time" (deliverable 4). It also makes it harder to keep the decision builder away from the scorer's inputs.

## Concessions
1. V2 is wrong to drop cases whose issue text was edited after T (2.5). The issue text only supplies paths (2.2), paths only produce "needs a look" (2.3), and that changes no pass number. V2's own test for exclusion is therefore not met. V1 is right to keep them.
2. V2 returns "close as fixed" for a merged pull request known only by its branch name (2.4). That risks the single allowed refusal. V1's rule is better.
3. V2 sets no limit on holds on good starts. V1's gap is real. The one-quarter figure is unmeasured and needs the owner's agreement.
4. V2 takes T from the comment and only lists late catches afterwards (section 8). V1 prevents the leak.
5. V2's label questions ask "wasted" first (section 3), while its filter presumes good when the claim's own branch merged (2.6). Those two disagree. V1's order (own work delivered first) matches the filter.
6. V2 has no cap on wasted cases. With 60 or more, no good start is left and the refusal limit tests nothing. Take V1's cap of 30.
7. V2 does not say that side A keeps the live "warn and continue" when a blocker read fails. Its "A failed read ... turns into unknown" (2.8) could change side A. V1 and V3 state it.
8. V2 says "about 22" hours, but its seven deliverables add to 24. Its scorer (D6) is also not held back until the early stop passes. V1 gates it.

## Shared assumptions
- A-001 (files of every open pull request can be obtained): **QUALIFY**. V2 collects dated commit file lists from GitHub into `prs.jsonl` (2.5, section 4), so it does not depend on local git, and an unreadable list gives "needs a look" (2.4). That GitHub still returns these for closed, unmerged pull requests is not verified by me or by any variant. The hand check in the collection step should include one such pull request.
- A-002 (every claim comment marks a worker start): **QUALIFY**. The claim is a fair unit, since the check would run before a claim. It does not prove a worker ran. A claim with no sign of work must not count as a good start. V1's "neither" label with a one-line reason handles this best (section 3, question 5).
- A-003 (later history says clearly why a start was wasted): **QUALIFY**. It may not. All three demand dated evidence, so thin records lower the count. V2 makes the result say whether fewer than 6 means "too rare or not measurable" (section 6, line 1).

## Per-point positions
| Point | Best approach | One-line reason |
|---|---|---|
| S-001 | V2 | Words list, then each decision with reason and rejected option, then work and risks. |
| S-002 | V2 | One collection and a separate collector proof; borrow V1's hold on the scorer until labels pass. |
| S-003 | V2 | Three files with clear jobs; no extra rules file and no mixed runner. |
| C-001 | V2 | The extra `out_of_date` number decides nothing. |
| C-002 | V2 | Simplest rule; a loose match can only cause a hold, which earns nothing. |
| C-003 | V2 | `.claude/` is gitignored here apart from settings and cache, so excluding it adds little and hides settings changes. |
| C-004 | V1 | A branch name alone does not prove the whole issue was fixed. |
| C-005 | V2 | Force-push gaps stay out of the pass numbers; its edited-text exclusion should be dropped as V1 does. |
| C-006 | V1 | Using the assignment time stops the script being credited with later pull requests. |
| C-007 | V2 | One case per issue keeps cases independent (same as V1). |
| C-008 | V2 | Outcome-based shortcut, checked by 30 cases, with a full-read fallback on one miss. |
| C-009 | V1 | "Did the claim deliver" first is simpler and stricter on side B. |
| C-010 | V1 | It closes the flag-everything gap, provided the owner accepts the number. |
| C-011 | V2 | One measured current list read is simpler than timing every past pull request. |
| C-012 | V2 | Plan hash is recorded before any data, then one standard manifest. |
| C-013 | V2 | One round means one coordinator run and no second collector command. |
| C-014 | V2 | The trial has a stated pass mark and what happens if it is missed. |
| C-015 | V2 | Repeating a pure function adds nothing; test it instead. |
| C-016 | V2 | One file fewer; boundary tests (V3's list is the fullest) guard the numbers. |
| C-017 | V2 | It puts the owner's acceptance of "not measured" into the first deliverable. |
| X-001 | V2 | Unknown stops real work, so it must count as a refusal. |
| X-002 | V2 | The branch name is fixed at opening; requiring a mention as well misses pull requests that never write `#N`. |
| X-003 | V2 | A hold does not stop a wasted start, and matching reasons would need judgement. |
| X-004 | V2 | Small models with no tools cannot wander into the rules or labels, and a person checks the results. |
| X-005 | V2 | No named file is a known fact, not a failed read (same as V1). |
| X-006 | V2 | Usable from records we have; the date weakness can only cause a hold. |
| A-001 | V2 | It does not depend on local git holding unmerged commits. |
| A-002 | V1 | Its "neither" label records a claim that led to no work. |
| A-003 | V2 | The early-stop result names "not measurable" as its own outcome. |
