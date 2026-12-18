# Round 2: Rebuttal of Advocate C

Shorthand: plan = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; src = `source.md` in the same folder; req = `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; script = `scripts/worktree_cleanup.py`; contract = `src/superclaude/core/WORKER-CONTRACT.md`. I re-read every line cited below in this round (plan:19, 22, 217, 244, 249, 251, 294, 355, 360; req:193, 362, 414, 495, 550-556, 656; script:4143-4221, 4370-4398; contract:144; relay.py:14-33; module.py:101-103; Makefile:399-421). Nothing was run.

Result: I move C-003 from MEDIUM to BLOCKING (B's case, on the rubric) and C-009 from MEDIUM to NOTE (A's case). I hold C-012 and X-003 at MEDIUM. The other 16 rows keep their round 1 dispositions.

## Responses to criticisms

**B on C-003 (my Medium too low).** B is right, and the fault was in my own reasoning. In round 1 I granted that the window "retires a worktree with source and mirror unequal, the falsifier at req:193" and then graded Medium only because the bytes survive in the save archive. "No data loss" is not the test. The rubric makes a finding Blocking when following the plan breaks a safety boundary or when correcting it changes a required behaviour or an acceptance check. Both hold here:
1. The window is real in code. The hook sits before `remove_worktree` (plan:244). The save then digests the worktree's `.dev` files (script:4147-4158). The re-check compares only those save-time digests (script:4214-4221), and removal follows at script:4370-4379. An append between the hook and the save is digested, passes the re-check, and is removed.
2. A's reply, that the tick copies right after it appends, is not a guarantee. The plan explicitly lets the tick skip a source for lack of time and record `mirror_pending` (plan:217). After removal the source is gone, so "the next tick copies it" (plan:217) can never happen. The newer event exists only in the archive, not in the Coordinator folder that `asks outstanding` reads. An open question disappears from the list. That is the loss D3 forbids for retire (req:193), unlike the one-tick loss D3 tolerates when there is no retire (req:191).
3. Requirements win on behaviour (plan:19), and req:414 says retire "refuses to retire while source and mirror differ". The plan's acceptance line (plan:249) tests the equal and different cases, but only when nothing changes during the retire. It cannot catch this race, so the check the plan rests on passes while the requirement fails.
4. Any fix changes required behaviour and an acceptance check. A's second compare just before step 5 (script:4370) is a good fix, but it is a second hook, against M-5's "the hook goes once into `_apply_removal`" (src:336). It also needs a new test that injects an append inside the window.
I keep A's point 4 as the preferred repair: do not move the hook after the terminal close at script:4172-4188. Unchecked: which source `decided` appends to (plan:302 does not say). It would add a non-tick writer, but my grade does not depend on it.

**B and A on C-009 (my Medium too high).** A is right, and my round 1 claim "a `from .relay import ...` in decision_ingest would fail at import time" was wrong as stated. It fails only if both modules import each other at the top of the file. plan:201 puts the lookup inside `send` and does not say where the import goes. relay.py imports nothing from `decision_ingest` today (relay.py:25-33). The codebase already shows the local-import pattern with a comment explaining it (module.py:101-103). `make lint` adds no protection: lint-architecture checks command and skill links (Makefile:399-421), not import cycles. Only the Task 14 tests would show a bad choice, and they would show it at once. I do not go to REJECT. The two modules really do depend on each other: src:96 lists `relay.py` helpers as a dependency of `decision_ingest`, and plan:201 makes `relay.send` call into `decision_ingest`. The plan names this kind of caution elsewhere (plan:89) but not here. A missing one-clause hint is a NOTE.

**B on C-012 and X-003 (Blocking, "required item absent in substance").** I accept B's facts. req:495 requires the order "record, then send the Dispatch reply". src:173 repeats it. No task and no held edit carries it (plan:355 copies the five edits of req:550-556, and edit 5 carries sections 7.1 and 7.5, not 7.7). I hold MEDIUM for three reasons.
1. B's new failure case does not come from this gap. The case is: the answer is recorded, the reply is never sent, the entry drops out of the outstanding list (req:362), and the worker waits. The duty to reply already exists in force: "a `question` is answered with `reply --id` or forwarded" (contract:144). The missing line sets the order of the record and the reply. It would not stop a coordinator from skipping the reply. So correcting the plan would not remove B's scenario. That is a coordinator breaking an existing rule, not something the plan causes.
2. The substance is coordinator conduct, and the plan holds back every change to coordinator conduct until the owner gives the go (plan:22, req:550, O-3). Adding the sentence to the held artifact changes no behaviour that the executor produces, no acceptance check (plan:360 still lists five edits if the sentence goes into edit 5), and no number.
3. The plan follows the requirements' own list of contract edits exactly (req:550-556). The gap starts in that list. The command side of req:656 ("without waiting for Decide, scoring or the Coordinator mirror copy") is met by construction (plan:294: one line written, nothing sent). Fix size does not decide severity, as B says. What decides it is that nothing named rests on this line. Medium.

**A and B on my round 1 card.** I accept both corrections: C's "no blocking findings" line was wrong on C-004, C-007 and C-014, and now also on C-003.

## Concessions

- C-003: BLOCKING, not MEDIUM. "The bytes survive in the archive" was the wrong test. The plan lets the decision that defines this check (D3, req:193) be broken, while its acceptance check (plan:249) still passes.
- C-009: NOTE, not MEDIUM. Nothing forces the cycle (relay.py:25-33, module.py:101-103). I overstated it as a certain import failure.
- C-004, C-007, C-014 (and X-001) BLOCKING, as conceded in round 1. C-006 and X-002 NOTE. C-008 MEDIUM is A's finding.

## Positions held

- C-012 and X-003 MEDIUM: a real gap in the held patch. B's skipped-reply case is already governed by contract:144 and is not cured by the missing order line.
- C-009 not REJECT: the two modules depend on each other (src:96, plan:201), and the plan says nothing about it.
- C-001 MEDIUM: no task creates `retire_copy`. The name appears only at plan:244 and src:121.
- C-002 MEDIUM: annotate runs after removal (plan:244), and the read-back can fail after removal (script:4387-4396).
- A-001 ACCEPT (NOTE): the executor runs every task in file order, so defects carried over from the earlier plan count.

## Revised stance table

| ID | Winner | Confidence | Disposition and evidence |
|---|---|---|---|
| S-001 | A | 65 | NOTE: per-fix checks of M-1 to M-8 at variant-1:67-74; presentation only |
| S-002 | TIE | 55 | NOTE: A's R1-7 label matches src:144, an omission is drift; wording only, variant-1:61 |
| C-001 | C | 62 | MEDIUM: `retire_copy` called with no creating task, plan:244 and src:121; its exits are stated |
| C-002 | C | 68 | MEDIUM: annotate after removal plan:244; read-back fails after removal script:4387-4396; hashed mirror name plan:217 |
| C-003 | C | 66 | BLOCKING: append between hook (plan:244) and save passes re-check script:4214-4221; skip allowed plan:217; falsifies req:193, req:414 |
| C-004 | B | 85 | BLOCKING: src:333 requires checks of exits 0, 2 and 3; plan:251 accepts any one of them |
| C-005 | TIE | 60 | MEDIUM: mirror tokens tested only in roll-up tests plan:217; `ledger_reasons` unchecked |
| C-006 | A | 70 | NOTE: 5 s floor stated at plan:217 and src:334; constant name is wording |
| C-007 | A | 85 | BLOCKING: plan:294 "no git call" against plan:287 and plan:57 `coordinator_checkout()` |
| C-008 | A | 75 | MEDIUM: src:339 requires the docs and help listing; plan:292-296 checks neither |
| C-009 | C | 60 | NOTE: real mutual dependency src:96, plan:201, but no forced cycle relay.py:25-33, module.py:101-103 |
| C-010 | C | 70 | NOTE: asks git branch tests/engine/test_callsite_static.py:61-62 omitted; engine tests catch it |
| C-011 | C | 55 | NOTE: Task 17 bundles command, hook and pins plan:244; size only |
| C-012 | TIE | 62 | MEDIUM: req:495 order is in no held edit req:550-556, plan:355; reply duty already at contract:144 |
| C-013 | B | 80 | NOTE: finding ids absent from task text src:328; traceability only |
| C-014 | B | 85 | BLOCKING: plan:48 requires `torn_tail` for interior lines, against req:404-408 and src:204 |
| X-001 | B | 85 | BLOCKING: same point as C-004, src:333 against plan:251 |
| X-002 | A | 70 | NOTE: same point as C-006, plan:217 and src:334 |
| X-003 | TIE | 62 | MEDIUM: same gap as C-012; held patch only plan:22, plan:360; command side met plan:294, req:656 |
| A-001 | TIE | 85 | NOTE: accept; carried defects count, the executor runs every task in order, plan:19 |
