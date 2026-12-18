# Round 2: Rebuttal of Advocate A

Shorthand: plan = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; src = `source.md` in the same folder; req = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; script = `/home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py`; contract = `/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/core/WORKER-CONTRACT.md`. I re-read every line cited below in this round. The executor runs tasks in file order and ignores Depends-on lines. Nothing was run.

Result of this round: I move on C-012 and X-003 (NOTE to MEDIUM) and on C-009 (MEDIUM to NOTE). I hold C-003 at MEDIUM. The other 16 rows are unchanged.

## Responses to criticisms

**B on C-012 and X-003 (my silence was wrong, Blocking is too high).** B is right that I misread req:656. "Already-authorized reply route" covers the route, not the order. req:495 says "The coordinator records the owner's chat words with `superclaude asks answer --channel chat` before it sends the Dispatch reply." That is a new order, and nothing carries it: contract:144 says a `question` is "answered with `reply --id` or forwarded" with no record step; req:548-556 lists five contract edits and none is this order; plan:355 and plan:360 carry exactly those five. So the sequence is absent from the held patch, and my round 1 NOTE (wording only) was too low.
B is wrong that it blocks. (1) The half of src:173 that is code, "never waits for Decide, scoring or the mirror copy", is met by construction: plan:287 appends one line to `Coordinator.jsonl` and plan:294 says it writes only that line; no Decide or mirror code is called. (2) The order itself is coordinator behaviour, which plan:22 holds back until the owner's go (req:550, O-3). (3) If a coordinator skips the record, the ask stays open and shows in the list again (req:455, `chat` row); nothing is lost and no boundary breaks. (4) The fix is one sentence in held edit 5 (closing table and binding rules, req:556), so no count, number or named decision changes. Medium fits: a real omission, nothing named rests on it.

**C on C-012 and X-003 (Medium, one line in the held patch).** C is right, and this is where I land. C's "Task 25's five edits come from req:548-556 and none carries req:495" is confirmed above.

**B and C on C-003 (B: Blocking; C: Medium).** B is right on two facts and I concede both. The re-check at script:4214-4221 compares only digests taken by the save (script:4157-4158), so an append between the hook and the save at script:4152 is digested and passes. And "copy again" does not prove the interval safe. I hold MEDIUM, not Blocking, for four reasons.
1. At the hook time the plan meets req:414 (copy once more, refuse while different). What remains is a race after the check.
2. The writers that touch a worktree source are tick-side: Task 9 appends `asked` to the ask's worktree source (plan:137) and the forward reader writes `answered` and flags (src:165-167); req:247 lists no worker writer. The tick copies in the same `output()` call right after the forward reader (plan:217), so an append is normally mirrored within the same tick. The unequal retire needs the in-tick copy to be skipped (`mirror_pending`, `lock_timeout`) or to lose a race against removal.
3. The bytes are not lost. The save archives the `.dev` files (script:4147-4158, `_has_dev_files`), so the event survives in the evidence copy; it is missing from the Coordinator folder and from the open list.
4. The cleanest fix is not "move the hook". Moving it after the terminal close (script:4173-4188) means a refusal would come after the worker's terminals are already closed. A second `retire-copy` compare just before step 5 (script:4370) keeps the M-5 placement (src:336) and closes the window. That is a design choice, so no named decision is wrong as written.
What would move me to BLOCKING: a writer to a worktree source that no tick copy follows. req:247 lists `decide:<config>`; I did not check which source `decided` appends to (Task 21, plan:302 does not say), so I flag it as unchecked.

**B on C-009 (reject).** B is partly right and I move. plan:206 runs `tests/asks tests/engine`, which imports both modules, so a cycle fails inside Task 14 itself. relay.py imports nothing from `decision_ingest` today (relay.py:14-33), `send` is a function (relay.py:424), and `module.py:101-103` is the existing function-local pattern. The plan forces no cycle. It still differs from plan:89, where the author names the cycle caution for coord_watch, and src:96 lists `relay.py` helpers as a dependency of `decision_ingest`. So not REJECT: a missing one-clause hint ("import inside `send`"). That is NOTE. My round 1 Medium contradicted my own "a test run shows it at once".

**C on A's C-001 ("exit 2 for ever" overstated).** Correct. plan:217 passes the remaining module time in as an argument, so the skip applies only if `retire_copy` reuses the tick budget. The risk is real only then. I keep MEDIUM because the function itself has no creating task (grep: `retire_copy` only at plan:244 and src:121; plan:244 says Task 15's `copy_mirror` "supports" it, and plan:217 does not create it).

**C on A's labels.** Correct: R1-7 matches src:144 and an omission is drift. This touches only S-002, wording.

## Concessions

- C-012 and X-003: NOTE was wrong; MEDIUM (above).
- C-009: Medium was wrong; NOTE (above).
- C-003: B's reading of script:4214-4221 is right; "narrow window" alone was not an argument.
- C-002: C's `--mirror <name>` fix beats my "read from the mirror by worktree name", because a reused name gets a hash-suffixed mirror (plan:217) and a read-back can return `failed` after removal (script:4387-4396).
- C-004 and X-001: BLOCKING (src:333 "checks exit 0, 2 and 3" against plan:251 "exits 0, 2 or 3"). C-014: BLOCKING (plan:48 against req:404, req:408, src:204). I missed it in round 1.
- `fixes_checked` covers only M-1 to M-8; I missed C-003 and C-009 in round 1.

## Positions held

- C-007 BLOCKING: plan:294 "no Orca call, no git call" contradicts plan:287 and plan:57 (`coordinator_checkout()` runs `git worktree list`). All three agree.
- C-003 MEDIUM, C-001 MEDIUM, C-002 MEDIUM, C-005 MEDIUM, C-008 MEDIUM (src:339 against plan:292-296).
- C-006 and X-002 NOTE: src:334 and plan:217 fix the 5 s floor; C and B (in round 1) both accepted this.
- C-013 NOTE: src section 14 never defines N-1 to N-3 as separate labels beyond src:349; form only.
- A-001 NOTE: accept; carried defects count by merit, but the merged report should mark them "also in the superseded plan".

## Revised stance table

| ID | Winner | Confidence | Disposition and evidence |
|---|---|---|---|
| S-001 | A | 60 | NOTE: per-fix lines prove the earlier fixes are present (variant-1:67-74); form only |
| S-002 | TIE | 55 | NOTE: A's two labels are loose (R1-7 matches src:144), C's all-Drift is blunt; wording only |
| C-001 | A | 62 | MEDIUM: `retire_copy` named only at plan:244 and src:121, no task creates it; behaviour is stated (exits at plan:244) |
| C-002 | C | 70 | MEDIUM: annotate runs after removal (plan:244); read-back can fail after removal (script:4387-4396); hash-suffixed mirror (plan:217) |
| C-003 | C | 65 | MEDIUM: hook before save and re-check (script:4152, 4214-4221); same-tick copy follows ingest (plan:217, plan:137); bytes kept in the save (script:4157-4158) |
| C-004 | B | 85 | BLOCKING: src:333 names three exit checks, plan:251 weakens it to "0, 2 or 3" |
| C-005 | TIE | 58 | MEDIUM: mirror tokens tested only in the roll-up tests (plan:217-225), `reason` and `ledger_reasons` unchecked (plan:184) |
| C-006 | A | 70 | NOTE: 5 s floor fixed at src:334 and plan:217; constant name is wording |
| C-007 | A | 80 | BLOCKING: plan:294 "no git call" against plan:287 and plan:57 |
| C-008 | A | 72 | MEDIUM: src:339 requires docs and help listing; plan:287 orders it, plan:292-296 checks neither |
| C-009 | B | 58 | NOTE: no forced cycle (relay.py:14-33, 424; module.py:101-103), Task 14 tests catch it (plan:206); missing import hint (plan:201, src:96) |
| C-010 | C | 70 | NOTE: asks git branch at tests/engine/test_callsite_static.py:61-62 omitted at plan:57; `tests/engine -q` catches it |
| C-011 | C | 55 | NOTE: Task 17 bundles module, hook and pins (plan:244); size remark only |
| C-012 | C | 62 | MEDIUM: req:495 order is in no held edit (req:548-556, plan:355); contract:144 has no record step; command side meets "never waits" (plan:287, 294); fix is one line in edit 5 |
| C-013 | B | 60 | NOTE: finding ids missing from task text (src:328); form only |
| C-014 | B | 85 | BLOCKING: plan:48 requires `torn_tail` for interior and first lines against req:404-408 and src:204 |
| X-001 | B | 85 | BLOCKING: same point as C-004, src:333 against plan:251 |
| X-002 | A | 70 | NOTE: same point as C-006, plan:217 and src:334 |
| X-003 | C | 62 | MEDIUM: plan gap in the held patch only, not Blocking; plan:22, plan:355, req:495, req:656 |
| A-001 | TIE | 85 | NOTE: accept; the executor runs every task in order, so carried defects (plan:48, plan:294) count |
