# Round 1: Advocate for Variant A (analyzer persona)

Shorthand: plan = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; src = `source.md` in the same folder; req = `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; script = `scripts/worktree_cleanup.py`. I re-read the lines cited below in this round. The executor runs tasks in file order and ignores Depends-on lines.

## Position summary

Variant A is the only card that finds a contradiction inside a task's own acceptance text that blocks a required behaviour (C-007), and it is the only one that checks M-8 end to end (C-008). It also gives the best account of the unwritten `retire_copy` (C-001). A is not complete. It missed C-014, which is a real blocker, and it under-graded the loose `repair` exit check (C-004). The honest merged verdict takes A's C-007, C-001, C-008, C-006 and C-012-silence, B's C-014 and C-004, and C's C-002, C-003, C-009 and C-010.

## Steelman of Variant B

B reads the acceptance lines the way the executor does: literally, task by task, with no help from Depends-on. Under that reading an acceptance clause that a correct build cannot meet is the worst defect a plan can carry. Plan:48 asks for "a torn first, interior and final line each produce the `torn_tail` flag". But plan:43 and src:204 allow `torn_tail` only for a final fragment without LF, and req:404-408 treats a malformed terminated line as damage that makes `asks outstanding` exit 3. An implementer who satisfies plan:48 hides interior corruption, which breaks req:404 ("Do not silently ... skip interior corruption"). B alone saw this. B is also right that plan:251 ("runs and exits 0, 2 or 3") is weaker than src:333 ("checks exit 0, 2 and 3"), and B ties both points to named requirement lines. B's coverage walk over the inferred rows gives a spec-to-task trace that A and C lack.

What B gets right: C-014 (A01) and the C-004 grade. What B gets wrong: C-012 is graded Blocking. src:173 describes what the coordinator already does, and req:656 says the answer returns "through its already-authorized reply route". The ledger command meets "never waits for Decide, scoring or mirror" by its shape: it writes one line (plan:294), calls no Decide code and no mirror code. B read no script or test code, so it missed C-001, C-002, C-003 and C-007.

## Steelman of Variant C

C read the most code (script 4101-4220 and 4370-4398, `test_callsite_static.py`, `module.py:101-103`). Its three best finds need that reading. First, the hook runs before `remove_worktree`, whose save, terminal close and re-check come later (script:4143-4220, 4370-4379). Second, `_read_back` can return `failed` after the worktree is already gone (script:4393-4396), so "confirmed removal" in plan:244 is undefined and the annotation can be skipped. Third, the cycle between `relay.send` and `decision_ingest`, which `module.py:101-103` already works around. C's fix for C-002, `--mirror <name>`, also handles the hash-suffixed mirror name (plan:217), which A's "read from the mirror by worktree name" does not. C is internally consistent: it grades everything Medium because it believes each defect is caught by a stated acceptance check.

What C gets right: C-002, C-003, C-009 and C-010. What C gets wrong: "no blocking findings" fails for plan:48 and plan:294, because there the acceptance line is the defect. C grades the unstated reserve Medium, but src:334 already fixes the floor at 5 s, so it is a Note. R3-8 (split Task 17) is style.

## Strengths claimed

- C-007 (only A): plan:294 says "no Orca call, no git call". Plan:287 requires the command to run in the checkout `coordinator_checkout()` returns, and plan:57 builds that from `git worktree list` through a new `-C <root>` template. A fake runner that records argv fails the acceptance as written. The same sentence is in the superseded plan, so the first review missed it. Plan:294 and plan:287 together decide what Task 20 must do.
- C-008 (only A): src:339 says the new token is "listed in `docs/reference/decision-ledger.md` and in the command help". Plan:287 orders it, but the acceptance list at plan:292-296 checks neither.
- C-001: A found the missing function (grep: `retire_copy` appears only on plan:244) and a hazard C missed. Plan:217 makes `copy_mirror` skip a source when time is short and record `mirror_pending`. A `retire-copy` that reuses it with the module budget would exit 2 for a large source, and the retire would be refused. `retire_copy` needs its own large budget.
- C-006 and X-002: Note is the right grade, since src:334 fixes the floor at 5 s and plan:217 repeats it.
- `fixes_checked` gives line-level proof for M-1 to M-8. B and C give only a summary.

## Weaknesses identified in B and C

- B C-012: over-graded as shown above (req:656, plan:294). At most a Note on docs.
- B C-013: src section 14 never defines the ids N-1 to N-3 (grep of source.md finds none). Only the Depends-on notes at src:349 exist, and the plan has those. The finding is form only.
- C R3-3: the hook placement is the text of src:336 (M-5), and Revision 1 wins (plan:19). The finding is valid but is a design flaw carried faithfully, and the window is narrow: the save at script:4152 already copies `.dev` files, and the digest re-check at script:4214-4221 catches later appends.
- C R3-6: any run of the Task 14 tests exposes an import cycle at once. The defect is real but self-revealing.
- C R3-8: Task 17 size is style and does not change what is built.

## Concessions

- A missed C-014. A's `checked` line says only part of the requirements was read, and A never compared plan:48 with req:404-408.
- A graded the `repair` exit check (R1-4) Medium. A's own text says a strict reading is Blocking (Missing). The weakened line does not check src:333's three exits, so B's grade is the better fit.
- A missed C-003 (window before removal), C-009 (cycle) and C-010 (`misfits` branch at `test_callsite_static.py:61-62`).
- A's R1-3 fix reads the mirror "by worktree name". That fails for a reused name, which gets a hash-suffixed mirror (plan:217). C's `--mirror <name>` is more complete.
- `fixes_checked` covers only M-1 to M-8, not M-9 to M-11 or N-1 to N-6. A's labels "Necessary deviation" for R1-3 and R1-7 are loose. R1-7 matches src:144 and is no deviation at all.
- A's confidence of 0.8 is fair. A ran nothing.

## Shared assumptions

A-001: ACCEPT. The reviewed artifact is the plan the executor will run, not the change from the last plan. A defect in plan:48 or plan:294 harms the build no matter which revision wrote it. That the first review missed it is a fact about the first review. One QUALIFY on form only: the merged report should mark carried defects ("also in the superseded plan") so they are not counted as faults of the Revision 1 fixes. All 17 earlier fixes were found present by all three cards.

## Stance table

| ID | Winner | Confidence | Disposition and evidence |
|----|--------|-----------|--------------------------|
| S-001 | A | 55 | NOTE: form only; A's per-fix lines at plan:244 and plan:287 give traceable proof, though A stops at M-8. |
| S-002 | TIE | 50 | NOTE: A's two labels are loose (R1-7 matches src:144); C's all-Drift is blunt; B uses none; wording only. |
| C-001 | A | 60 | MEDIUM: `retire_copy` appears only at plan:244 while src:121 lists it; A adds the `mirror_pending` skip at plan:217 that makes exit 2 for ever. |
| C-002 | C | 60 | MEDIUM: annotate runs after removal (plan:244); `_read_back` can return failed after the worktree is gone (script:4393-4396); C's `--mirror <name>` also covers the hash-suffixed name (plan:217). |
| C-003 | C | 60 | MEDIUM: hook sits before the save and re-check (script:4143-4220) per src:336; a tick append in that window leaves source and mirror unequal (req:193). |
| C-004 | B | 58 | BLOCKING: src:333 requires a check of exits 0, 2 and 3 (M-2); plan:251 "exits 0, 2 or 3" passes an always-0 build; A graded it Medium and said a strict reading is Blocking. |
| C-005 | TIE | 55 | MEDIUM: plan:217 and plan:225 test the mirror tokens only in `test_decision_rollup.py`; plan:176 and plan:184 never reach `mirror_pending` through `reason`; A and C agree. |
| C-006 | A | 65 | NOTE: src:334 sets the 5 s floor and plan:217 repeats it; the missing constant name is wording only; C's Medium is over-graded. |
| C-007 | A | 62 | BLOCKING: plan:294 "no git call" contradicts plan:287 and plan:57 (`coordinator_checkout()` runs `git worktree list`), so a correct build fails its own acceptance. |
| C-008 | A | 70 | MEDIUM: src:339 requires docs and help listing of `not_coordinator_transcript`; plan:287 orders it but plan:292-296 checks neither. |
| C-009 | C | 55 | MEDIUM: plan:201 makes `relay.send` call `decision_ingest`, which reuses relay (plan:137); `module.py:101-103` shows the same hazard; a test run shows it at once. |
| C-010 | C | 70 | NOTE: `tests/engine/test_callsite_static.py:61-62` and `:70-72` also fit-check asks git literals; plan:57 names only 101 to 111; `tests/engine -q` catches it. |
| C-011 | C | 55 | NOTE: plan:244 bundles a module, two commands, two pins, a script hook and tests; a size remark that changes nothing the task builds. |
| C-012 | A | 60 | NOTE: B's Blocking is over-graded; req:656 and req:495 make the reply step existing coordinator behaviour and plan:294 shows the command writes one line; A and C silence is right. |
| C-013 | B | 55 | NOTE: src:328 asks for finding ids in task text, but source.md defines no N-1 to N-3 (only src:349); form only. |
| C-014 | B | 72 | BLOCKING: plan:48 requires `torn_tail` for a first, interior and final line, against plan:43, src:204 and req:404-408; a correct build cannot pass and a literal one hides damage. |
| X-001 | B | 58 | BLOCKING: same defect as C-004 (src:333 against plan:251); the missing check is itself a required item of M-2. |
| X-002 | A | 65 | NOTE: src:334 fixes the 5 s floor; the constant name is wording only. |
| X-003 | A | 60 | NOTE: plan:294 and req:656 show the answer never waits by design; the reply step is coordinator behaviour, not plan code; A and C silence is right. |
| A-001 | TIE | 80 | NOTE: ACCEPT, the plan the executor runs is the artifact, so carried defects (plan:48, plan:294) count by merit; label their origin. |
