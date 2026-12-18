# Round 1: Advocate for Variant C (refactorer persona)

## Position summary
Short names: `plan` = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; `source` = `source.md` in the same folder; `req` = `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; `script` = `scripts/worktree_cleanup.py`. All re-read this round.

C is the only card that read the retire path down to the script's removal steps, and that is where most new Task 17 defects live: the function no task creates (C-001), the annotate call that runs after its source is gone (C-002), and the window between the hook and the real removal (C-003). C also found the one structural hazard the regeneration added to Task 14, an import cycle (C-009). C's weakness is real: it graded everything "no blocking" and missed the three acceptance-line contradictions A and B found (C-004, C-007, C-014). On re-reading those lines I concede all three, and I concede C over-graded the unstated reserve (C-006). The merged verdict should carry three blocking findings, none from C, plus C's retire-path findings as Medium.

## Steelman of Variant A
A is the only card that checks the 8 earlier blocking fixes one by one (`fixes_checked`, variant-1:67-74), which a review of a regenerated plan must prove first. It found the sharpest new contradiction: Task 20's acceptance says "no Orca call, no git call" (plan:294), while the same task makes the command run in the checkout `coordinator_checkout()` returns (plan:287), and that lookup reads `git worktree list` (plan:57). A correct implementation cannot pass that line. A alone caught that the M-8 token listing in docs and help (source:339; plan:287) has no acceptance line (plan:292-296), and its retire_copy fix rightly says the final copy must never be skipped for time. A's grades are calibrated, and it already notes that a strict reading of the repair exits is Blocking (variant-1:39-42).

## Steelman of Variant B
B read the acceptance lines against the requirements, not just the task bodies, and found the one check that pushes an implementer toward unsafe behaviour. Task 2 requires "a torn first, interior and final line each produce the `torn_tail` flag" (plan:48), but a torn tail is only a trailing fragment without LF (req:408; source:204), and a malformed terminated interior line must stay damage that fails `asks outstanding` until repair (req:404, "Do not ... skip interior corruption"). Flagging an interior line `torn_tail` would hide damage. B also holds the plan to the letter of Revision 1 on M-2: source:333 "checks exit 0, 2 and 3" against plan:251 "runs and exits 0, 2 or 3", so an always-0 command passes. B alone traced coverage rows, which surfaced the Dispatch-reply order (source:173; req:495, req:656) that no task and no held patch carries.

## Strengths claimed
1. C-001 (retire_copy): same Medium as A, but C's fix is the more complete one. It gives the signature from source:121, the lock (byte compare under the source lock) and an acceptance line for all three exits; plan:244 states the exits but nothing tests equal, differ and failure apart.
2. C-002 (annotate after removal): C goes past A on two code facts. The mirror of a reused name is found only through the hash of the source's first line (plan:217), which is gone after removal; and the script reports `failed` after the folder is already removed when the read-back fails (script:4387 "removed the worktree", then 4394-4396 return `failed`), so "confirmed removal" (plan:244) is undefined and the annotation can be skipped for a worktree that no longer exists.
3. C-003 (hook window), raised by C alone and confirmed in code: `_apply_removal` calls `remove_worktree` at script:4862; inside it the save runs at 4143-4158, Orca terminals are closed only at 4172-4188, the re-check at 4193-4221 compares only digests taken by the save, and the folder goes at 4370-4379. A hook placed before `remove_worktree` (plan:244) runs while the worker's terminals are still live, so an ask written between the hook and the save is digested by the save and passes the re-check. That retires a worktree with source and mirror unequal, the falsifier at req:193 (the requirements win on behaviour, plan:19). The bytes survive in the save archive, so this is not data loss: Medium, not Blocking.
4. C-009 (import cycle), raised by C alone: plan:201 makes `relay.send` call a lookup in `decision_ingest.py`, and plan:137 makes `decision_ingest` use `relay.own_project_asks`. The code already guards one such cycle with a local import (src/superclaude/cli/asks/module.py:101-103). A `from .relay import ...` in decision_ingest would fail at import time.
5. C-010 (Note): plan:57 names test_callsite_static.py lines 101-111 but not the asks branch at tests/engine/test_callsite_static.py:61-62, which also rejects any git literal outside `GIT`.

## Weaknesses identified in A and B
- A, C-001: "exit 2 for ever" (variant-1:25) overstates. The time skip is a property of the tick's budget argument (plan:217); the CLI command sets its own budget. The hazard is real only if the implementer reuses the tick budget.
- A, S-002: labels an unstated constant "Necessary deviation" (variant-1:61). A necessary deviation is a justified departure forced by facts; an omission is drift.
- A and B both missed the retire window (C-003) and the Task 14 cycle (C-009), though A re-read script lines 4840-4870 (variant-1:75), one call away from the steps that decide C-003.
- B, C-012: graded Blocking (Missing), but nothing rests on it. The answer command makes no Orca call (plan:294), so the "never waits" half is met in code; the "record, then reply" order is coordinator behaviour in the held contract (plan:22, plan:355). The real gap is that Task 25's five edits come from req:548-556 and none carries req:495, so the fix is one more line in the held patch: Medium.
- B, S-001: no per-fix check of M-1 to M-8, so B cannot show the regeneration kept the earlier fixes.

## Concessions
- C-007: C missed it. plan:294 against plan:287 and plan:57 is a true contradiction; it became one when M-8 (source:339) added the checkout lookup to Task 20. Blocking.
- C-014: C missed it. plan:48 asks for an interior torn line, which req:404 and req:408 forbid treating as a torn tail. Blocking.
- C-004: C missed it. M-2 is one of the eight fixes this plan exists to carry, and plan:251 weakens its named check (source:333). Blocking.
- C-006: C over-graded. The 5-second floor is stated (plan:217) and the controlled-clock check (plan:225) does not depend on the value; A's Note is right.
- C-008: C missed it; A is right (source:339, plan:292-296).
- C's summary line "No blocking findings" (variant-3:9) is wrong on all three counts above.
- C-011 is form only; the plan has no task-size rule, so it stays a Note.

## Shared assumptions
A-001 (defects carried over unchanged from the superseded plan are in scope): **ACCEPT.** The executor runs every task of this plan in document order (~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115), so a carried defect breaks the run as surely as a new one. A missed finding in the first review does not make a defect acceptable. C-007 is not purely carried anyway: the archive plan has the same "no git call" sentence (archive plan:285), but it became contradictory only after M-8 added `coordinator_checkout()` to Task 20 (plan:287).

## Stance table
| ID | Winner | Confidence | Disposition and evidence |
|---|---|---|---|
| S-001 | A | 65 | NOTE: per-fix lines prove the regeneration kept M-1 to M-8, variant-1:67-74 |
| S-002 | C | 55 | NOTE: an omission is drift, not necessary deviation, variant-1:61 |
| C-001 | C | 60 | MEDIUM: behaviour is stated in Task 17, only the function's creator is missing, plan:244 |
| C-002 | C | 65 | MEDIUM: read-back can fail after removal, script:4387-4396 |
| C-003 | C | 65 | MEDIUM: terminals close after the hook, before the save digests, script:4172-4188 |
| C-004 | B | 65 | BLOCKING: M-2 names three exit checks, source:333 against plan:251 |
| C-005 | TIE | 60 | MEDIUM: Task 15 acceptance runs the roll-up tests only, plan:222-225 |
| C-006 | A | 65 | NOTE: the 5 s floor is stated, plan:217 |
| C-007 | A | 70 | BLOCKING: the checkout lookup is a git read, plan:57 against plan:294 |
| C-008 | A | 75 | MEDIUM: M-8 listing has no check, source:339 against plan:292-296 |
| C-009 | C | 65 | MEDIUM: relay and decision_ingest import each other, plan:137 and plan:201 |
| C-010 | C | 70 | NOTE: asks git branch also rejects the new literal, tests/engine/test_callsite_static.py:61-62 |
| C-011 | C | 55 | NOTE: form only, Task 17 bundles two runtimes, plan:244 |
| C-012 | TIE | 60 | MEDIUM: held patch lacks the record-then-reply order, req:495 and plan:355 |
| C-013 | B | 80 | NOTE: finding ids missing from tasks, source:328 |
| C-014 | B | 70 | BLOCKING: interior damage must not become torn_tail, req:404 against plan:48 |
| X-001 | B | 65 | BLOCKING: same point as C-004, source:333 |
| X-002 | A | 65 | NOTE: same point as C-006, plan:217 |
| X-003 | TIE | 60 | MEDIUM: plan gap in the held patch only, not Blocking, plan:22 and req:495 |
| A-001 | TIE | 80 | NOTE: accepted; the executor runs every task in order, SKILL.md:115 |
