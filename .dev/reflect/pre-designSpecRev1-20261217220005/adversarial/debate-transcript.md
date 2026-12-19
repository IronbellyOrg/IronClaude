# Adversarial Debate Transcript

## Metadata
- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe) plus one forced Round 3 to close the HIGH invariant findings
- Rounds completed: 4 (Round 1 statements in parallel, Round 2 rebuttals in sequence A, B, C, Round 2.5 probe, Round 3 final positions run in parallel)
- Convergence achieved: 1.000 on disposition after Round 2 (0.900 after Round 1)
- Convergence threshold: 0.80 (default); the reflect caller routes on 0.75 for PASS
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (Variant A = reviewer-1 card, B = reviewer-2 card, C = reviewer-3 card; not blind)
- Agreement rule used: a diff point is agreed when at least 2 of 3 advocates give the same disposition word (BLOCKING, MEDIUM, NOTE, REJECT). Reason: these variants are findings lists, so on a point that only one card raised the other two advocates correctly vote TIE on the winner and a winner-only count cannot reach agreement. The winner-vote figure is kept for comparison: 15 of 20 = 0.750
- Taxonomy coverage (AD-5): L1 4 points, L2 12 points, L3 4 points; all levels covered after Round 1
- Invariant gate (AD-1): 2 HIGH UNADDRESSED after Round 2.5 (INV-001, INV-002); closed in Round 3 (see invariant-probe.md and the Round 3 section)
- Process notes: advocates ran as general-purpose agents on sonnet (A), haiku (B) and opus (C); the Round 3 forced round ran its three advocates in parallel, not in sequence; reviewer 2 self-reported an OpenAI model on a haiku launch, reviewer 1 reported claude-gw-tier1b and reviewer 3 claude-gw-tier1a (identity_source requested-pinned); the Round 2.5 probe ran on sonnet

## Round 1: Advocate Statements

### Variant A Advocate

## Round 1: Advocate for Variant A (analyzer persona)

Shorthand: plan = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; src = `source.md` in the same folder; req = `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; script = `scripts/worktree_cleanup.py`. I re-read the lines cited below in this round. The executor runs tasks in file order and ignores Depends-on lines.

### Position summary

Variant A is the only card that finds a contradiction inside a task's own acceptance text that blocks a required behaviour (C-007), and it is the only one that checks M-8 end to end (C-008). It also gives the best account of the unwritten `retire_copy` (C-001). A is not complete. It missed C-014, which is a real blocker, and it under-graded the loose `repair` exit check (C-004). The honest merged verdict takes A's C-007, C-001, C-008, C-006 and C-012-silence, B's C-014 and C-004, and C's C-002, C-003, C-009 and C-010.

### Steelman of Variant B

B reads the acceptance lines the way the executor does: literally, task by task, with no help from Depends-on. Under that reading an acceptance clause that a correct build cannot meet is the worst defect a plan can carry. Plan:48 asks for "a torn first, interior and final line each produce the `torn_tail` flag". But plan:43 and src:204 allow `torn_tail` only for a final fragment without LF, and req:404-408 treats a malformed terminated line as damage that makes `asks outstanding` exit 3. An implementer who satisfies plan:48 hides interior corruption, which breaks req:404 ("Do not silently ... skip interior corruption"). B alone saw this. B is also right that plan:251 ("runs and exits 0, 2 or 3") is weaker than src:333 ("checks exit 0, 2 and 3"), and B ties both points to named requirement lines. B's coverage walk over the inferred rows gives a spec-to-task trace that A and C lack.

What B gets right: C-014 (A01) and the C-004 grade. What B gets wrong: C-012 is graded Blocking. src:173 describes what the coordinator already does, and req:656 says the answer returns "through its already-authorized reply route". The ledger command meets "never waits for Decide, scoring or mirror" by its shape: it writes one line (plan:294), calls no Decide code and no mirror code. B read no script or test code, so it missed C-001, C-002, C-003 and C-007.

### Steelman of Variant C

C read the most code (script 4101-4220 and 4370-4398, `test_callsite_static.py`, `module.py:101-103`). Its three best finds need that reading. First, the hook runs before `remove_worktree`, whose save, terminal close and re-check come later (script:4143-4220, 4370-4379). Second, `_read_back` can return `failed` after the worktree is already gone (script:4393-4396), so "confirmed removal" in plan:244 is undefined and the annotation can be skipped. Third, the cycle between `relay.send` and `decision_ingest`, which `module.py:101-103` already works around. C's fix for C-002, `--mirror <name>`, also handles the hash-suffixed mirror name (plan:217), which A's "read from the mirror by worktree name" does not. C is internally consistent: it grades everything Medium because it believes each defect is caught by a stated acceptance check.

What C gets right: C-002, C-003, C-009 and C-010. What C gets wrong: "no blocking findings" fails for plan:48 and plan:294, because there the acceptance line is the defect. C grades the unstated reserve Medium, but src:334 already fixes the floor at 5 s, so it is a Note. R3-8 (split Task 17) is style.

### Strengths claimed

- C-007 (only A): plan:294 says "no Orca call, no git call". Plan:287 requires the command to run in the checkout `coordinator_checkout()` returns, and plan:57 builds that from `git worktree list` through a new `-C <root>` template. A fake runner that records argv fails the acceptance as written. The same sentence is in the superseded plan, so the first review missed it. Plan:294 and plan:287 together decide what Task 20 must do.
- C-008 (only A): src:339 says the new token is "listed in `docs/reference/decision-ledger.md` and in the command help". Plan:287 orders it, but the acceptance list at plan:292-296 checks neither.
- C-001: A found the missing function (grep: `retire_copy` appears only on plan:244) and a hazard C missed. Plan:217 makes `copy_mirror` skip a source when time is short and record `mirror_pending`. A `retire-copy` that reuses it with the module budget would exit 2 for a large source, and the retire would be refused. `retire_copy` needs its own large budget.
- C-006 and X-002: Note is the right grade, since src:334 fixes the floor at 5 s and plan:217 repeats it.
- `fixes_checked` gives line-level proof for M-1 to M-8. B and C give only a summary.

### Weaknesses identified in B and C

- B C-012: over-graded as shown above (req:656, plan:294). At most a Note on docs.
- B C-013: src section 14 never defines the ids N-1 to N-3 (grep of source.md finds none). Only the Depends-on notes at src:349 exist, and the plan has those. The finding is form only.
- C R3-3: the hook placement is the text of src:336 (M-5), and Revision 1 wins (plan:19). The finding is valid but is a design flaw carried faithfully, and the window is narrow: the save at script:4152 already copies `.dev` files, and the digest re-check at script:4214-4221 catches later appends.
- C R3-6: any run of the Task 14 tests exposes an import cycle at once. The defect is real but self-revealing.
- C R3-8: Task 17 size is style and does not change what is built.

### Concessions

- A missed C-014. A's `checked` line says only part of the requirements was read, and A never compared plan:48 with req:404-408.
- A graded the `repair` exit check (R1-4) Medium. A's own text says a strict reading is Blocking (Missing). The weakened line does not check src:333's three exits, so B's grade is the better fit.
- A missed C-003 (window before removal), C-009 (cycle) and C-010 (`misfits` branch at `test_callsite_static.py:61-62`).
- A's R1-3 fix reads the mirror "by worktree name". That fails for a reused name, which gets a hash-suffixed mirror (plan:217). C's `--mirror <name>` is more complete.
- `fixes_checked` covers only M-1 to M-8, not M-9 to M-11 or N-1 to N-6. A's labels "Necessary deviation" for R1-3 and R1-7 are loose. R1-7 matches src:144 and is no deviation at all.
- A's confidence of 0.8 is fair. A ran nothing.

### Shared assumptions

A-001: ACCEPT. The reviewed artifact is the plan the executor will run, not the change from the last plan. A defect in plan:48 or plan:294 harms the build no matter which revision wrote it. That the first review missed it is a fact about the first review. One QUALIFY on form only: the merged report should mark carried defects ("also in the superseded plan") so they are not counted as faults of the Revision 1 fixes. All 17 earlier fixes were found present by all three cards.

### Stance table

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

### Variant B Advocate

## Round 1: Advocate for Variant B (qa persona)
### Position summary
Variant B, the test-focused review, correctly catches two changed acceptance checks: automatic recovery wrongly covers interior damage, and repair need not demonstrate all three exits (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-2-original.md:38, :47). Its missing reply sequence is also substantive: the required worker reply follows local recording without waiting for model advice or copying (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:656).
### Steelman of Variant A
Variant A, the evidence-focused review, has the strongest direct contradiction: the answer check forbids every git call, although the command must verify the Coordinator checkout through git. Its proposed fix preserves read-only discovery while forbidding changes to git history (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-1-original.md:15, :18). It also makes the earlier fixes easy to audit separately rather than merely announcing coverage (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-1-original.md:67).
### Steelman of Variant C
Variant C, the structure-focused review, follows removal into the real code: copying happens before saving and terminal closure, leaving time for another append before removal. It also notices that the later annotation needs the exact mirror after the source disappears, including reused worktree names (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-3-original.md:23, :31). Saving really does precede terminal closure, and successful removal can still be followed by a failed read-back (/home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py:4143, :4172, :4387, :4394).
### Strengths claimed
1. The torn-line defect changes recovery behavior, not wording. The acceptance check demands flags for interior damage; the reader acknowledges problems covered by those flags. Keep automatic handling only for a final fragment without a newline; terminated first or interior damage must remain a failure until repaired (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:48, :57; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:404, :408).
2. Repair needs separate successful, refused and failed command cases. Revision 1 explicitly requires all three exits, so accepting any one of them changes a named acceptance check and is blocking (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:333; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:251).
3. Recording an answer and delivering it to a waiting worker are separate obligations. Keep delivery outside the recording command, but put the record-then-reply sequence in its caller documentation; the held patch only lists five different contract edits (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:173; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:294, :355).
### Weaknesses identified in A and C
1. A under-grades repair: the specification demands three exit checks, not merely a command returning an allowed value. This changes an explicit acceptance obligation, so B's blocking grade wins (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-1-original.md:38; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:333).
2. C's removal window is real, but its Medium grade is too low. A tick can append after the early copy and before the archive save; the later check compares against that newer archive, not the old mirror. This breaks the named rule against retiring unequal copies, so neither silence nor C's grade is correct. Require an injected-append refusal test and a guard covering the copy-to-removal interval; merely copying again does not prove that interval safe (/home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py:4152, :4214; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:193, :414; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-3-original.md:30, :34).
3. C overstates the missing reserve value: a five-second minimum already bounds the choice. Replacing “stated in the task” with an instruction to define the constant fixes form without changing the allowed behavior (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217).
4. C proves reciprocal dependencies, not an unavoidable broken import. The plan puts the new lookup inside the sending function and does not demand a top-level import; existing code demonstrates the local-import solution. Reject a Medium defect based only on the possible import choice (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:201; /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/module.py:101).
### Concessions
B missed the impossible no-git check, the unnamed implementation step for the retirement helper, the post-removal mirror selection, and the missing mirror-status checks. These are visible in the plan, not grounds to dismiss the other reviewers (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217, :244, :294). The helper's required behavior is already specified, so its unclear implementation ownership is Medium, not a behavior missing in substance (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:249).
B's reply finding must stay narrow: the reply route already exists, and the current contract tells the coordinator how to answer questions. What is missing is its new ordering relative to local recording, not new sending machinery or new permission (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/core/WORKER-CONTRACT.md:144; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:656). B's summary counts do not expose every delivered-row quotation, and its gap labels do not classify the kind of deviation as A does (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-2-original.md:13, :31).
No commands or tests were run. This is a source review, not an observed runtime failure; the plan itself leaves live checks held (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:22).
### Shared assumptions
ACCEPT the shared assumption that carried-over defects remain in scope (A-001). The plan adopts the whole requirements and design, not only Revision 1 changes; an earlier review's silence cannot waive an unchanged acceptance contradiction (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:19). Keep document order as the execution model; dependency labels do not reorder tasks (/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:97, :115).
The repair-grade disagreement repeats the repair point, the reserve-grade disagreement repeats the reserve point, and the reply-scope disagreement repeats the missing sequence. They are table rows, not extra defects (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/diff-analysis.md:44-46).
### Stance table
| ID | Winner | Confidence | Disposition and evidence |
|---|---|---|---|
| S-001 | A | 88 | NOTE Separately auditable earlier-fix checks improve presentation: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-1-original.md:67. |
| S-002 | A | 84 | NOTE Explicit deviation types say more than gap status: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-1-original.md:13. |
| C-001 | C | 87 | MEDIUM Explicitly assign the retirement helper implementation; required outcomes already exist: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244. |
| C-002 | C | 89 | MEDIUM Preserve the exact mirror identity for annotation after source removal: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217, :244. |
| C-003 | TIE | 87 | BLOCKING C finds the stale-copy window but no variant grades the required retirement equality correctly: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:414. |
| C-004 | B | 98 | BLOCKING Three required repair exits cannot become any one allowed exit: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:333. |
| C-005 | TIE | 87 | MEDIUM A and C both add the missing check that mirror status reaches module output: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:225. |
| C-006 | A | 94 | NOTE The reserve already has a five-second floor; naming its constant is form: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217. |
| C-007 | A | 98 | BLOCKING The blanket no-git check contradicts required checkout discovery: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:287, :294. |
| C-008 | A | 87 | MEDIUM Add help and reference assertions for the required transcript-refusal token: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:339. |
| C-009 | TIE | 85 | REJECT A and B's silence is right; a local import already solves reciprocal dependencies here: /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/module.py:101. |
| C-010 | C | 94 | NOTE The omitted git-policy branch is real and the required full test run catches it: /home/coder/workspaces/worktrees/IronClaude/issue-989/tests/engine/test_callsite_static.py:61. |
| C-011 | C | 82 | NOTE Splitting the bundled command and removal work improves task form only: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244. |
| C-012 | B | 88 | BLOCKING Required record-then-reply behavior has no caller step: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:656. |
| C-013 | B | 97 | NOTE Missing finding labels affect traceability, not delivered behavior: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:328. |
| C-014 | B | 98 | BLOCKING Automatically flagging interior corruption changes which damage remains a failure: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:48, :57. |
| X-001 | B | 98 | BLOCKING Repair explicitly requires all three exit checks, not one: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:333. |
| X-002 | A | 94 | NOTE The reserve's floor already fixes the behavioral bound: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217. |
| X-003 | B | 88 | BLOCKING Existing reply authority does not supply the new after-recording order: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:656. |
| A-001 | TIE | 97 | NOTE ACCEPT Carried-over defects remain subject to the whole adopted specification: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:19. |

### Variant C Advocate

## Round 1: Advocate for Variant C (refactorer persona)

### Position summary
Short names: `plan` = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; `source` = `source.md` in the same folder; `req` = `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; `script` = `scripts/worktree_cleanup.py`. All re-read this round.

C is the only card that read the retire path down to the script's removal steps, and that is where most new Task 17 defects live: the function no task creates (C-001), the annotate call that runs after its source is gone (C-002), and the window between the hook and the real removal (C-003). C also found the one structural hazard the regeneration added to Task 14, an import cycle (C-009). C's weakness is real: it graded everything "no blocking" and missed the three acceptance-line contradictions A and B found (C-004, C-007, C-014). On re-reading those lines I concede all three, and I concede C over-graded the unstated reserve (C-006). The merged verdict should carry three blocking findings, none from C, plus C's retire-path findings as Medium.

### Steelman of Variant A
A is the only card that checks the 8 earlier blocking fixes one by one (`fixes_checked`, variant-1:67-74), which a review of a regenerated plan must prove first. It found the sharpest new contradiction: Task 20's acceptance says "no Orca call, no git call" (plan:294), while the same task makes the command run in the checkout `coordinator_checkout()` returns (plan:287), and that lookup reads `git worktree list` (plan:57). A correct implementation cannot pass that line. A alone caught that the M-8 token listing in docs and help (source:339; plan:287) has no acceptance line (plan:292-296), and its retire_copy fix rightly says the final copy must never be skipped for time. A's grades are calibrated, and it already notes that a strict reading of the repair exits is Blocking (variant-1:39-42).

### Steelman of Variant B
B read the acceptance lines against the requirements, not just the task bodies, and found the one check that pushes an implementer toward unsafe behaviour. Task 2 requires "a torn first, interior and final line each produce the `torn_tail` flag" (plan:48), but a torn tail is only a trailing fragment without LF (req:408; source:204), and a malformed terminated interior line must stay damage that fails `asks outstanding` until repair (req:404, "Do not ... skip interior corruption"). Flagging an interior line `torn_tail` would hide damage. B also holds the plan to the letter of Revision 1 on M-2: source:333 "checks exit 0, 2 and 3" against plan:251 "runs and exits 0, 2 or 3", so an always-0 command passes. B alone traced coverage rows, which surfaced the Dispatch-reply order (source:173; req:495, req:656) that no task and no held patch carries.

### Strengths claimed
1. C-001 (retire_copy): same Medium as A, but C's fix is the more complete one. It gives the signature from source:121, the lock (byte compare under the source lock) and an acceptance line for all three exits; plan:244 states the exits but nothing tests equal, differ and failure apart.
2. C-002 (annotate after removal): C goes past A on two code facts. The mirror of a reused name is found only through the hash of the source's first line (plan:217), which is gone after removal; and the script reports `failed` after the folder is already removed when the read-back fails (script:4387 "removed the worktree", then 4394-4396 return `failed`), so "confirmed removal" (plan:244) is undefined and the annotation can be skipped for a worktree that no longer exists.
3. C-003 (hook window), raised by C alone and confirmed in code: `_apply_removal` calls `remove_worktree` at script:4862; inside it the save runs at 4143-4158, Orca terminals are closed only at 4172-4188, the re-check at 4193-4221 compares only digests taken by the save, and the folder goes at 4370-4379. A hook placed before `remove_worktree` (plan:244) runs while the worker's terminals are still live, so an ask written between the hook and the save is digested by the save and passes the re-check. That retires a worktree with source and mirror unequal, the falsifier at req:193 (the requirements win on behaviour, plan:19). The bytes survive in the save archive, so this is not data loss: Medium, not Blocking.
4. C-009 (import cycle), raised by C alone: plan:201 makes `relay.send` call a lookup in `decision_ingest.py`, and plan:137 makes `decision_ingest` use `relay.own_project_asks`. The code already guards one such cycle with a local import (src/superclaude/cli/asks/module.py:101-103). A `from .relay import ...` in decision_ingest would fail at import time.
5. C-010 (Note): plan:57 names test_callsite_static.py lines 101-111 but not the asks branch at tests/engine/test_callsite_static.py:61-62, which also rejects any git literal outside `GIT`.

### Weaknesses identified in A and B
- A, C-001: "exit 2 for ever" (variant-1:25) overstates. The time skip is a property of the tick's budget argument (plan:217); the CLI command sets its own budget. The hazard is real only if the implementer reuses the tick budget.
- A, S-002: labels an unstated constant "Necessary deviation" (variant-1:61). A necessary deviation is a justified departure forced by facts; an omission is drift.
- A and B both missed the retire window (C-003) and the Task 14 cycle (C-009), though A re-read script lines 4840-4870 (variant-1:75), one call away from the steps that decide C-003.
- B, C-012: graded Blocking (Missing), but nothing rests on it. The answer command makes no Orca call (plan:294), so the "never waits" half is met in code; the "record, then reply" order is coordinator behaviour in the held contract (plan:22, plan:355). The real gap is that Task 25's five edits come from req:548-556 and none carries req:495, so the fix is one more line in the held patch: Medium.
- B, S-001: no per-fix check of M-1 to M-8, so B cannot show the regeneration kept the earlier fixes.

### Concessions
- C-007: C missed it. plan:294 against plan:287 and plan:57 is a true contradiction; it became one when M-8 (source:339) added the checkout lookup to Task 20. Blocking.
- C-014: C missed it. plan:48 asks for an interior torn line, which req:404 and req:408 forbid treating as a torn tail. Blocking.
- C-004: C missed it. M-2 is one of the eight fixes this plan exists to carry, and plan:251 weakens its named check (source:333). Blocking.
- C-006: C over-graded. The 5-second floor is stated (plan:217) and the controlled-clock check (plan:225) does not depend on the value; A's Note is right.
- C-008: C missed it; A is right (source:339, plan:292-296).
- C's summary line "No blocking findings" (variant-3:9) is wrong on all three counts above.
- C-011 is form only; the plan has no task-size rule, so it stays a Note.

### Shared assumptions
A-001 (defects carried over unchanged from the superseded plan are in scope): **ACCEPT.** The executor runs every task of this plan in document order (~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115), so a carried defect breaks the run as surely as a new one. A missed finding in the first review does not make a defect acceptable. C-007 is not purely carried anyway: the archive plan has the same "no git call" sentence (archive plan:285), but it became contradictory only after M-8 added `coordinator_checkout()` to Task 20 (plan:287).

### Stance table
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

## Round 2: Rebuttals

### Variant A Advocate

## Round 2: Rebuttal of Advocate A

Shorthand: plan = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; src = `source.md` in the same folder; req = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; script = `/home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py`; contract = `/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/core/WORKER-CONTRACT.md`. I re-read every line cited below in this round. The executor runs tasks in file order and ignores Depends-on lines. Nothing was run.

Result of this round: I move on C-012 and X-003 (NOTE to MEDIUM) and on C-009 (MEDIUM to NOTE). I hold C-003 at MEDIUM. The other 16 rows are unchanged.

### Responses to criticisms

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

### Concessions

- C-012 and X-003: NOTE was wrong; MEDIUM (above).
- C-009: Medium was wrong; NOTE (above).
- C-003: B's reading of script:4214-4221 is right; "narrow window" alone was not an argument.
- C-002: C's `--mirror <name>` fix beats my "read from the mirror by worktree name", because a reused name gets a hash-suffixed mirror (plan:217) and a read-back can return `failed` after removal (script:4387-4396).
- C-004 and X-001: BLOCKING (src:333 "checks exit 0, 2 and 3" against plan:251 "exits 0, 2 or 3"). C-014: BLOCKING (plan:48 against req:404, req:408, src:204). I missed it in round 1.
- `fixes_checked` covers only M-1 to M-8; I missed C-003 and C-009 in round 1.

### Positions held

- C-007 BLOCKING: plan:294 "no Orca call, no git call" contradicts plan:287 and plan:57 (`coordinator_checkout()` runs `git worktree list`). All three agree.
- C-003 MEDIUM, C-001 MEDIUM, C-002 MEDIUM, C-005 MEDIUM, C-008 MEDIUM (src:339 against plan:292-296).
- C-006 and X-002 NOTE: src:334 and plan:217 fix the 5 s floor; C and B (in round 1) both accepted this.
- C-013 NOTE: src section 14 never defines N-1 to N-3 as separate labels beyond src:349; form only.
- A-001 NOTE: accept; carried defects count by merit, but the merged report should mark them "also in the superseded plan".

### Revised stance table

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

### Variant B Advocate

## Round 2: Rebuttal of Advocate B

### Responses to criticisms

**The missing record-then-reply sequence (C-012 and X-003).** A and C correctly separate the recording command from the coordinator's reply route. The command must not send replies itself, and its local append does not wait for Decide or copying. That covers only half the requirement. The requirements explicitly say that the coordinator records the owner's words before sending the Dispatch reply, and that the answer returns to the waiting worker after recording (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:495, :656). The design repeats the sending step (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:173). The plan supplies neither caller instructions nor a held patch instruction for this sequence; its five patch edits cover the closing table and binding rules, not Dispatch delivery order (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:287, :355, :360).

A's strongest argument is that the reply route already exists and contract changes are held. I accept both facts: the current contract already tells the coordinator to answer a question with a reply (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/core/WORKER-CONTRACT.md:144), and this plan must not apply contract changes (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:22). Neither fact supplies the new ordering. Holding application does not excuse an incomplete patch that the plan explicitly delivers. The failure to test is not just A's case where recording is skipped and an ask stays open. Recording can succeed while the waiting reply is omitted: the ledger then hides that answered entry from the outstanding list, but the worker still waits. Answered entries are excluded by the requirements (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:362). A single additional sentence can fix this, but fix size does not decide severity. Under the supplied rubric, a required item absent in substance is BLOCKING. Keep the fix in caller instructions or the prepared patch, keep sending outside the command, and keep contract application held. No new route or permission is needed.

**The early retirement check (C-003).** C's strongest evidence against Blocking is that the newer bytes survive in the saved archive. I concede that this trace does not prove total data loss: the script saves untracked and ignored development files (/home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py:3752, :3772). A also correctly says the plan follows the specified early hook placement (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:336). Those facts do not meet the named decision's stronger condition: retirement must refuse while source and mirror differ, and retirement with unequal files explicitly falsifies that decision (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:190, :193, :414). The plan gives requirements priority on behavior (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:19).

The failure sequence remains possible: the early copy succeeds; the tick appends to an existing untracked source; the archive saves those newer bytes; the tick skips its mirror copy for lack of time; the later check sees unchanged saved bytes and permits removal. The plan explicitly allows that skipped copy (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:137, :217, :244). An append to an existing untracked file need not change the path lists compared by the script (/home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py:1243, :1283). The archive baseline is taken after the hook, not at the mirror check; the later comparison checks that archive baseline, not mirror equality (/home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py:4152, :4158, :4214). A's normal same-tick copy is therefore not a guarantee. After removal the source is no longer available for the promised retry. Keeping an archive is not the same as keeping complete Coordinator history. I hold BLOCKING because correcting this changes how the named retirement refusal is enforced, even without total data loss. A separate writer without a following tick copy is not necessary to establish this failure. The acceptance test must inject the append in this interval and prove refusal or an equal final mirror; another unguarded copy alone does not prove safety.

**The proposed import cycle (C-009).** C correctly identifies two modules that need each other's functions. A now accepts that the plan does not force a broken import, but retains a Note for an absent warning. The plan places the lookup inside the sending function and specifies no top-level import (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:137, :201). Existing code demonstrates importing inside a function to avoid exactly this kind of cycle (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/module.py:101-103). The relay's current imports do not include the proposed ingestion module (/home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/relay.py:25-33). A warning is useful advice, not a missing behavior or a defective instruction. The required tests would also expose a bad import choice, but that is supporting evidence, not my reason for rejecting the finding. I hold REJECT rather than treating every unspecified implementation choice as a plan defect.

**Review coverage and presentation.** A and C are right that B's card does not show its claimed coverage checks row by row. B's compressed delivered-row list is not independently auditable proof for every quotation (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-2-original.md:31). A's separate earlier-fix list is better, although it explicitly enumerates only the first eight earlier blocking findings (/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-1-original.md:67-74). That presentation concession does not settle the four disputed behaviors.

### Concessions

- The answer command already meets the no-wait requirement locally. The missing part is coordinator caller ordering and delivery, not missing sending machinery. C-012 and X-003 must describe that narrow omission.
- The retirement window does not prove total loss of the bytes. They can survive in the archive while remaining absent from the Coordinator mirror. Blocking rests on the explicit retirement condition, not an exaggerated data-loss claim.
- B missed the absent implementation assignment for the retirement helper, the post-removal mirror identity, the mirror-status checks, and the impossible no-git acceptance. Their retained grades below stand on the plan's actual text.
- The reserve already has a five-second floor. Its missing name or exact value is a Note. The claim that the retirement command would skip forever is conditional on incorrectly reusing the tick's budget, not inevitable.

### Positions held

- Keep BLOCKING for the three-exit repair check, the no-git contradiction, and automatic handling of interior damage. The first changes an explicit acceptance check; the other two contradict required behavior.
- Keep BLOCKING for the missing record-then-reply sequence and the retirement equality window. The supplied rubric includes absent required behavior and a named decision, not just immediate data destruction.
- Keep REJECT for the claimed unavoidable import cycle. A safe implementation already follows the surrounding code's pattern without changing the plan.
- ACCEPT the shared assumption about carried-over defects (A-001). The whole adopted plan is reviewed, and document order remains the execution order. The duplicate dispute rows are not additional defects.
- No tests, live replies, or removal experiments were run. This is a source-based plan review, not an observed runtime failure. Only this debate file was written.

### Revised stance table

| ID | Winner | Confidence | Disposition and evidence |
|---|---|---|---|
| S-001 | A | 88 | NOTE Separate earlier-fix checks are clearer: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-1-original.md:67-74. |
| S-002 | A | 84 | NOTE Explicit deviation types improve presentation, not behavior: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpecRev1-20261217220005/adversarial/variant-1-original.md:13. |
| C-001 | C | 87 | MEDIUM The helper is called without an explicit creating instruction; its required outcomes are stated: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244, :249. |
| C-002 | C | 89 | MEDIUM Annotation follows removal but needs the exact surviving mirror identity: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217, :244. |
| C-003 | TIE | 89 | BLOCKING The early hook permits retirement with unequal source and mirror, explicitly falsifying the named decision: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:193, :414. |
| C-004 | B | 98 | BLOCKING Three required repair exit checks become any one allowed exit: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:333; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:251. |
| C-005 | TIE | 87 | MEDIUM Mirror-status tests do not assert module reason propagation: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:184, :222-225. |
| C-006 | A | 94 | NOTE The five-second reserve floor already bounds behavior: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217. |
| C-007 | A | 98 | BLOCKING No git call contradicts required Coordinator checkout discovery: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:57, :287, :294. |
| C-008 | A | 87 | MEDIUM Required help and reference listings lack explicit acceptance assertions: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:339; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:292-296. |
| C-009 | B | 89 | REJECT Reciprocal use does not force top-level imports; a function-local pattern already exists: /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/module.py:101-103. |
| C-010 | C | 94 | NOTE The omitted git-policy branch exists and is covered by the requested engine tests: /home/coder/workspaces/worktrees/IronClaude/issue-989/tests/engine/test_callsite_static.py:61-72. |
| C-011 | C | 82 | NOTE Splitting bundled command and retirement work changes organization only: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244. |
| C-012 | B | 89 | BLOCKING Required record-then-reply behavior is absent from caller work and the held patch: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:495, :656; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:355. |
| C-013 | B | 97 | NOTE Missing finding labels affect traceability only: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:328. |
| C-014 | B | 98 | BLOCKING Automatic acknowledgment of interior damage contradicts the final-fragment rule: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:48; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:404-408. |
| X-001 | B | 98 | BLOCKING Same repair-check defect, not another finding: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:333. |
| X-002 | A | 94 | NOTE Same reserve wording issue, with its behavioral floor already stated: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217. |
| X-003 | B | 89 | BLOCKING Existing reply authority does not supply the required after-recording order; same omission as C-012: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:495, :656. |
| A-001 | TIE | 97 | NOTE ACCEPT Carried-over defects remain in scope of the whole adopted specification: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:19. |

### Variant C Advocate

## Round 2: Rebuttal of Advocate C

Shorthand: plan = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; src = `source.md` in the same folder; req = `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; script = `scripts/worktree_cleanup.py`; contract = `src/superclaude/core/WORKER-CONTRACT.md`. I re-read every line cited below in this round (plan:19, 22, 217, 244, 249, 251, 294, 355, 360; req:193, 362, 414, 495, 550-556, 656; script:4143-4221, 4370-4398; contract:144; relay.py:14-33; module.py:101-103; Makefile:399-421). Nothing was run.

Result: I move C-003 from MEDIUM to BLOCKING (B's case, on the rubric) and C-009 from MEDIUM to NOTE (A's case). I hold C-012 and X-003 at MEDIUM. The other 16 rows keep their round 1 dispositions.

### Responses to criticisms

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

### Concessions

- C-003: BLOCKING, not MEDIUM. "The bytes survive in the archive" was the wrong test. The plan lets the decision that defines this check (D3, req:193) be broken, while its acceptance check (plan:249) still passes.
- C-009: NOTE, not MEDIUM. Nothing forces the cycle (relay.py:25-33, module.py:101-103). I overstated it as a certain import failure.
- C-004, C-007, C-014 (and X-001) BLOCKING, as conceded in round 1. C-006 and X-002 NOTE. C-008 MEDIUM is A's finding.

### Positions held

- C-012 and X-003 MEDIUM: a real gap in the held patch. B's skipped-reply case is already governed by contract:144 and is not cured by the missing order line.
- C-009 not REJECT: the two modules depend on each other (src:96, plan:201), and the plan says nothing about it.
- C-001 MEDIUM: no task creates `retire_copy`. The name appears only at plan:244 and src:121.
- C-002 MEDIUM: annotate runs after removal (plan:244), and the read-back can fail after removal (script:4387-4396).
- A-001 ACCEPT (NOTE): the executor runs every task in file order, so defects carried over from the earlier plan count.

### Revised stance table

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

## Round 2.5: Invariant Probe

See `invariant-probe.md` (24 findings: 8 ADDRESSED, 16 UNADDRESSED of which 2 HIGH, 7 MEDIUM, 7 LOW).

## Round 3: Final Arguments

### Variant A Final Position

## Round 3 (forced): Advocate A

Shorthand: plan = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; req = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; script = `/home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py`. Re-read this round: plan 36-115, 160-319 (Tasks 2, 3, 12, 14-17, 20); script 1270-1298, 2014-2015, 4135-4398, 4843-4870, 427-454; req 186-194, 376-421; relay.py 195-234; policy.py 15-84; module.py 205-229; tests/engine/test_callsite_static.py 40-119; tests/worktree_cleanup/conftest.py 60-104 and test_runner.py 120-150. The executor runs tasks in document order and ignores Depends-on lines. Nothing was run.

### Positions per probe row

**INV-001 (retire compare position): ACCEPT. I was wrong in Round 2.** I wrote "a second `retire-copy` compare just before step 5 (script:4370)". Step 4 (clear, script:4352-4368) runs `git clean -f -x` over every path in `digests`, and `digests` holds the untracked and ignored `.dev` files the save took (script:1282-1289, 2014-2015, 4143-4158), so `.dev/decisions/<name>.jsonl` is deleted before line 4370. A compare there finds no source. Walk the three gaps with the real code. (a) Hook to save (script:4152): an append is digested by the save, so the re-check passes it. (b) Save to re-check (script:4214-4221): an append changes the digest, `changed` is true and the result is `kept` (script:4256-4262), so nothing is lost. (c) Re-check to clear (script:4221 to 4352): nothing compares the file; the clear and removal delete bytes that exist only in an older save. Gaps (a) and (c) are open. Correct place: right after `steps.append("checked again")` (script:4278), before the restore of tracked edits (script:4280-4326, the first step that takes anything from the worktree) and the clear. By then the terminals are closed and the process scan (script:4263-4277) found no process inside, so only tick-side writers remain. The second call is copy-then-compare (the same command), so it carries bytes from gaps (a) and (c) into the mirror. A last few milliseconds between that call and `git worktree remove` stay open; the save keeps the bytes of the save time, and no plan wording can freeze a file the tick still writes. Keep the first call in `_apply_removal` too: a refusal there comes before the save and before the Orca terminals are closed, which a refusal after step 2 cannot promise. Grade: C-003 stays BLOCKING (following the plan as worded loses appended events from the Coordinator folder); the agreed fix text changes place, not grade.

**INV-002 (Task 20 git wording): ACCEPT.** plan:57 makes `coordinator_checkout()` accept a candidate only with "the same canonical origin identity as `origin_repo_name`" (relay.py:209-226 runs `git remote get-url origin` through `subprocess.run`, not through a runner), and plan:62 tests "a wrong project". So the lookup runs three read-only git shapes, which are exactly the post-Task-3 `ASK_GIT` composition (module.py:216-218: `ASK_READ_GIT` plus `ASK_ROOT_GIT` plus the new template): `git remote get-url origin`, `git -C <abs path> remote get-url origin`, `git -C <abs path> worktree list --porcelain`. My R2 wording ("the only git use is the read-only `worktree list`") cannot pass a recorder. Allowed set for Task 20: those three and nothing else. Forbidden: any Orca argv, `git add/commit/push/stash`, and `git rev-parse` (a fourth git literal would fail `test_the_git_call_is_seen_here_and_is_the_only_one`, test_callsite_static.py:101-111, which pins relay.py and target.py only). The test must patch both the runner and `subprocess.run` of relay.py, because the origin read bypasses the runner. Grade: C-007 stays BLOCKING.

**INV-003 (combined fix surface): ACCEPT.** The four prose fixes interlock. `retire_copy` must pass no reserve (plan:217 skips a source when time is short). Annotate runs when the worktree is gone and the mirror name may carry a hash (plan:217), so the first call prints the mirror file name and the annotate call takes it as `--mirror <name>`, copies nothing, and does not need the path to exist. The "exactly one shape" allowlist sentence (plan:244) becomes two shapes with a name pattern, each with accept and refuse tests (UNLISTED at test_runner.py:126-141 has no `uv` entry; the recording runner answers 127 to an unanswered program, conftest.py:78-88, so the test needs a canned `uv` handler). Click usage errors exit 2 like "differ", so the exit-2 test must be a real differ case. Grade: C-001 and C-002 stay MEDIUM; this row is the checklist for the one Task 17 rewrite.

**INV-004 (annotate open set): ACCEPT.** `answer` appends to the `Coordinator.jsonl` of the checkout it runs in (plan:287), so an ask asked in a worktree can be closed in `Coordinator.jsonl` while its mirror holds only the `asked` line (req:176, 415). A mirror-only read writes `source_retired` for answered asks and breaks "once per still-open ask" (req:415). My R1 and R2 fixes, and C's, said "read the open asks from the mirror"; that was too narrow. Attaches to C-002; stays MEDIUM.

**INV-005 (trailing fragment): QUALIFY.** Right that "equal" must mean "mirror equals the source up to its last LF": the copy reads only to the last LF (plan:217, req:412) and req:408 calls a trailing fragment "uncommitted". Not shown: the claim that no operator route exists. Whether the reader counts an unflagged unterminated tail as damage is not stated, so `repair` may or may not be open; the plan must say. Fix is one definition. Attaches to C-003 and C-014; MEDIUM (the retire refuses; no bytes are lost, the save keeps the fragment).

**INV-006 (crash between LF and flag): QUALIFY, lower to NOTE.** The sequence is real: after LF and before the `flagged` line the file ends with LF and the old fragment is an unflagged malformed terminated line, so the reader reports `damaged_source`. But the sequence is the requirement's own text (req:392, 408; spec:204), the window is two back-to-back writes under one lock, the result fails safe (exit 3, nothing hidden) and `repair` is the designed route for exactly this damage. It is a missing crash test, not a wrong behaviour. Attaches to C-014; NOTE.

**INV-007 (first-line damage vs mirror binding): ACCEPT.** Task 15 binds a mirror by first-line hash and sends a different hash to a new `<name>.<8hex>.jsonl`, "never `mirror_diverged`" (plan:217, req:380). Repair of a damaged first line leaves an empty valid prefix (plan:231), so the source's new first line differs: the `.diverged-` rename for a `repaired` source (plan:217) is never reached, and the old mirror with the bad line is still read. Also unstated: a renamed `<name>.diverged-<time>.jsonl` has no registered source, and req:416 reads such a mirror "as complete history", so its bad line and duplicate events would be read again even after an interior-line repair. Needs two rules, in Task 15. Attaches to C-014 (the A01 fix routes malformed first lines to repair); MEDIUM.

**INV-008 (no-code fallback and an incomplete fold): QUALIFY.** The guard is unsound when the open set is incomplete, which is more than damage: with `ledger_unwritten` the relay omits the code (plan:201) and the fold lacks that ask. But a wrong close needs the coordinator to name another ask, because the relay body keeps the ask id on line 1 (plan:201) and an ask id absent from the fold gives `unmatched`. Not all probe tokens apply: `mirror_pending` does not change the open set (the fold reads live sources first) and `coordinator_checkout_*` already stop the command (plan:287). The CLI can test `Fold.complete` (plan:108) and the delivery store `asks.json`. Attaches to C-008; stays MEDIUM.

**INV-009 (damage fixtures): ACCEPT in substance, NOTE.** After the C-014 fix a fragment written and then followed by `append` is flagged and acknowledged, so a Task 16, 18, 19 or 20 test that builds damage through `append` sees none, and plan:296 passes vacuously. A test author writing raw bytes avoids it, so it is a hint, not a missing behaviour. Attaches to C-014; NOTE.

### Round 3 stance table

| ID | Verdict | Attaches to | Disposition | Fix wording and evidence |
|---|---|---|---|---|
| INV-001 | ACCEPT | C-003 (stays BLOCKING; also corrects my R2 text) | BLOCKING | Task 17: "Keep the first `retire-copy` call in `_apply_removal` before `remove_worktree`. Add a second call inside `remove_worktree`, passed in as an optional `before_removal` argument, made right after `steps.append("checked again")` and before the restore of tracked edits and the clear; it copies again and compares, and a nonzero exit returns `failed` and removes nothing." Acceptance: a `uv` handler that appends a line to the source after the first call shows the second call carries it into the mirror; an exit 2 on the second call leaves the worktree, source and saved files untouched. Evidence: script:1282-1289, 4152-4158, 4214-4221, 4256-4262, 4278, 4280, 4352-4379 |
| INV-002 | ACCEPT | C-007 (stays BLOCKING) | BLOCKING | Task 20 acceptance: "The command sends nothing and writes only the one line (no Orca call; no git add, commit, push or stash). Its only git calls are the three read-only shapes of the `ASK_GIT` allowlist of Task 3: `git remote get-url origin`, `git -C <abs path> remote get-url origin` and `git -C <abs path> worktree list --porcelain`. A test patches both the runner and `subprocess.run` of `relay.py` and shows every recorded git argv fits `ASK_GIT` and no Orca argv appears." Add `tests/engine/test_callsite_static.py` to Task 20's run. Evidence: plan:57, 62, 287, 294; relay.py:209-226; policy.py:22-30; module.py:216-218 |
| INV-003 | ACCEPT | C-001, C-002, C-003, C-007 as one Task 17 rewrite (grades stay MEDIUM) | MEDIUM | Task 17: "`retire_copy` is created in `decision_store.py` in this task, passes no time reserve, and exits 0 equal, 2 differ, 3 failure. The first call prints `mirror: <file name>`. The script then runs `retire-copy <worktree path> --annotate --mirror <file name>` after the removal; it copies nothing and the path need not exist. `Runner.check_allowed` allows exactly these two shapes (the name matches `[A-Za-z0-9._-]+\.jsonl`), each with accept and refuse tests and a canned `uv` reply; the exit-2 test uses a real differ case." Add Task 7 to Task 17's Depends line. Evidence: plan:217, 244, 249-250; test_runner.py:126-150; conftest.py:78-88 |
| INV-004 | ACCEPT | C-002 (stays MEDIUM) | MEDIUM | Task 17, `--annotate`: "takes the open set from the fold of all sources (every worktree source, mirror and `Coordinator.jsonl`), keeps the asks whose `asked` line is in this source's mirror, and writes one `source_retired` (id `source_retired:<ask_id>:<source name>`) for each; an ask already closed in `Coordinator.jsonl` gets none, and a rerun adds nothing." Evidence: plan:244, 287; req:302, 415 |
| INV-005 | QUALIFY | C-003, C-014 (MEDIUM, no move) | MEDIUM | Task 17: "Source and mirror are equal when the mirror holds every byte of the source up to its last LF; a trailing fragment without LF is not compared." Task 3 states whether the reader counts an unflagged unterminated final fragment as damage (say: it does not; it is uncommitted, req:408). Add a Task 17 test: a source ending in a fragment retires with exit 0. Evidence: plan:217, 244; req:408, 412, 414 |
| INV-006 | QUALIFY | C-014 (lowered to NOTE) | NOTE | Task 2: "Write the LF and the `flagged torn_tail` line in one buffer through the short-write loop. Acceptance adds: a write cut after the LF and before the flag leaves a source the reader reports as `damaged_source` (exit 3), and `repair` repairs it." No change to req:392 or 408. Evidence: plan:43, 48; req:392, 404, 408; spec:204 |
| INV-007 | ACCEPT | C-014, with Task 15 (MEDIUM) | MEDIUM | Task 15: "A `repaired` event in the source takes precedence over the first-line binding: when the source holds a `repaired` event and the mirror under the plain name is not a byte prefix of it, rename that mirror `<name>.diverged-<UTC time>.jsonl` and write a fresh copy under the plain name. The fold never reads a `*.diverged-*.jsonl` file as a source or as retired history." Add a test of first-line repair that ends with no `damaged_source`. Evidence: plan:217, 231, 236; req:380, 413, 416 |
| INV-008 | QUALIFY | C-008 (stays MEDIUM) | MEDIUM | Task 20: "The no-code fallback applies only when `Fold.complete` is true and every pending row of the delivery store `asks.json` has an `asked` line in the fold; otherwise it exits 2 `ambiguous` and writes nothing. Add a test: a pending row with no ledger line plus one other open entry exits 2." Do not add `mirror_pending` or `coordinator_checkout_*` to the guard. Evidence: plan:108, 201, 287, 296; req:484 |
| INV-009 | ACCEPT | C-014 (NOTE) | NOTE | Task 3 acceptance, one sentence: "A damage fixture is written as raw bytes ending in LF, never through `append`, and each damage test first asserts the reader reports at least one unacknowledged problem; the same applies to Tasks 16, 18, 19 and 20." Evidence: plan:43, 48, 62, 236-237, 296; req:404, 408 |

### Variant B Final Position

## Round 3 (forced): Advocate B

### Positions per probe row

The grades below apply the supplied rule, not the probe's HIGH/MEDIUM labels. BLOCKING means a named decision, required behavior or acceptance check changes, a required item is missing in substance, or data or a safety boundary is at risk. MEDIUM means a real defect below that threshold. The table supplies replacement or additional plan text, not implementation changes.

#### Retirement ordering (INV-001)
ACCEPT. The save takes its baseline before terminal closure; the later digest comparison checks that baseline, not the mirror. The clear deletes the saved files before worktree removal, so a comparison immediately before removal is too late. Moving it before the clear is necessary but does not alone stop an append after that comparison: writer exclusion must cover the remaining destructive interval. An append between the first copy and save can enter the archive but not the mirror; an append after the re-check can be absent from both. Keep the retirement equality finding BLOCKING (C-003). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py:4143-4221, 4278, 4352-4379; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:412-416.

#### Allowed git reads (INV-002)
ACCEPT the defect in the agreed replacement. The Coordinator lookup requires matching origin identity, not merely a branch name; both current-folder and explicit-root origin reads already have fixed policies. The current origin helper starts a subprocess directly, so a fake git runner alone misses it. Keep the impossible acceptance finding BLOCKING (C-007). The exact permitted command shapes and complete interception requirement are in the table. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/relay.py:209-226; /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/policy.py:19-30; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:57-64, 287-296.

#### Combined retirement changes (INV-003)
QUALIFY. The missing helper assignment, preserved mirror identity, post-removal annotation mode and command-policy tests belong together. A time reserve need not be literally absent, but retirement must never take the tick's skip-for-time path. These are not all edits to Task 17 alone: Task 15 owns copying, Task 7 already supplies the fold, and the late safety check must change the removal implementation. Keep helper ownership MEDIUM (C-001); retirement equality and git acceptance remain BLOCKING (C-003, C-007). The annotation grade is separately raised below (C-002). Do not count the combined packaging problem as another blocking defect. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:108, 217, 231, 244-251.

#### Count only genuinely open questions (INV-004)
ACCEPT. The retired source can contain the question while the Coordinator source contains its answer. Reading only the mirror cannot establish whether that question remains open. This changes the explicit once-per-still-open-question acceptance check, so raise annotation handling from MEDIUM to BLOCKING (C-002), rather than treating it as mere mirror selection. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:108, 244, 249, 287; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:415-416.

#### Equality with an unfinished final fragment (INV-005)
ACCEPT. The mirror deliberately stops at the last line-feed byte, while a quiet source can retain an uncommitted fragment indefinitely. Whole-file equality would permanently refuse that retirement until another append, although repair refuses an undamaged source. Define equality over committed bytes explicitly and preserve the fragment in the verified archive; do not silently discard it. This clarifies the named retirement decision, so the attached equality finding stays BLOCKING (C-003). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217, 237, 244, 249; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:404-414.

#### Crash after the separator newline (INV-006)
QUALIFY. The crash window is real, but neither proposed shortcut is a proven repair. One write still needs short-write and crash handling; automatically acknowledging an arbitrary malformed terminated last line would weaken the very damage boundary being corrected. The requirements already prescribe explicit repair for unacknowledged terminated damage, so retain that safe outcome and test it rather than promise automatic recovery for indistinguishable bytes. This adds a MEDIUM crash-boundary test and explanation; it does not lower or independently raise the existing BLOCKING torn-tail contradiction (C-014). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:43-48, 57-62, 231-237; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:392-408, 421.

#### Repair versus first-line identity (INV-007)
QUALIFY. The mirror-name and repair rules have no stated precedence when repair changes the first line. The probe's failure is a permitted outcome, not inevitable behavior, because the plan does not define which historical mirror remains active. A blanket rule that any repair event overrides identity is too broad: a genuinely reused worktree may also undergo repair. Tie continuity to the preserved original evidence, retain unrelated retired history, and exclude renamed divergence evidence from the active fold. This is BLOCKING because it determines whether the required repair actually restores a usable view; the torn-tail finding remains BLOCKING (C-014), with its repair-and-mirror consequences made explicit. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217-238; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:380, 413, 421.

#### No-code answers with missing observations (INV-008)
QUALIFY. The counterexample is sound: relay delivery continues after a failed question append, and that notice lacks a code, leaving another recorded question looking like the only candidate. Damage-only refusal is insufficient. Do not turn every old module warning into a permanent ban: a pending mirror alone does not hide questions when all current live sources were read. Require proven current coverage, including unwritten observations and transcript backlog, or fail closed. This behavior must not be hidden inside the original help-listing finding: retain that MEDIUM part, but raise its attached no-code safety extension to BLOCKING (C-008), because it can close the wrong question. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:163, 176-182, 201-207, 287-296; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:443, 484.

#### Damage fixtures must actually be damaged (INV-009)
QUALIFY. An unterminated fragment followed by the normal append path becomes acknowledged damage, so it cannot prove refusal or unchanged state under unacknowledged damage. The plan has not yet created these fixtures, so the probe does not establish that an existing test is broken. Add explicit fixture preconditions as a MEDIUM test-design correction attached to the still-BLOCKING torn-tail finding (C-014); keep the repair exits BLOCKING without changing their grade (C-004, X-001). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:43-62, 236-251, 266, 296.

### Round 3 stance table

| ID | Verdict | Attaches to | Disposition | Fix wording and evidence |
|---|---|---|---|---|
| INV-001 | ACCEPT | C-003, retirement equality, stays BLOCKING | BLOCKING | **Task 17:** “Keep the initial copy hook, but place the final source, saved-copy and mirror comparison after the re-check and before clearing saved files, with committed-byte equality verified and exclusion of all ledger writers maintained through clearing and removal, without holding source and destination locks together. Test injected appends between initial copy and save and between re-check and clear, including a waiting writer and attempted source recreation, and require refusal before deletion or complete preservation in the final mirror and verified save.” Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py:4143-4221, 4278, 4352-4379. |
| INV-002 | ACCEPT | C-007, git acceptance, stays BLOCKING | BLOCKING | **Task 20:** “No Orca call and no stage, commit or push is allowed; the only git calls are `git -C <absolute-root> worktree list --porcelain`, `git -C <absolute-root> remote get-url origin`, and the existing `git remote get-url origin` current-checkout read, with the process folder checked against the discovered Coordinator checkout rather than adding another git lookup. Record both runner calls and direct subprocess calls, assert these exact shapes and no others, and run the static git-call checks with the answer tests.” Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/policy.py:23-29; /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/relay.py:215-221; /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:57, 294. |
| INV-003 | QUALIFY | C-001 helper stays MEDIUM; C-002 annotation raised by INV-004; C-003 and C-007 stay BLOCKING | MEDIUM | **Task 17, with Task 15's copy support:** “Implement `retire_copy` in the existing decision store with no budget-skipping result, genuine equal/different/failed outcomes mapped to exits 0/2/3, and output carrying the exact mirror identity; after confirmed removal, `retire-copy <worktree> --annotate --mirror <name>` accepts an absent worktree, performs no copy and uses the full fold. Extend the exact command allowlist for these forms, reject altered project paths, mirror traversal and extra arguments, supply canned `uv` replies for injected-append tests, and prove exit 2 with a real unequal-copy result rather than a usage error.” Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217, 244-250. |
| INV-004 | ACCEPT | C-002, annotation count, MEDIUM to BLOCKING | BLOCKING | **Task 17:** “After confirmed removal, compute still-open questions from the full fold of current sources, Coordinator events and retired mirrors, then select only questions whose original question event belongs to the exact retired source identity and append their deterministic retirement annotations. Test one question already answered in the Coordinator source and one still open, then repeat annotation and assert exactly one annotation total.” Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:108, 244, 249, 287. |
| INV-005 | ACCEPT | C-003, committed-byte equality, stays BLOCKING | BLOCKING | **Tasks 15 and 17:** “For retirement, equal means that the mirror equals every source byte through its last LF; an unfinished final fragment remains uncommitted and is retained in the verified evidence save, not silently rewritten or counted as committed history. Test a quiet source ending in a fragment, successful retirement with all complete records mirrored and original fragment bytes saved, and refusal when even one complete record is absent from the mirror.” Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:408-414. |
| INV-006 | QUALIFY | C-014 stays BLOCKING; added crash-boundary coverage is MEDIUM | MEDIUM | **Task 2:** “Inject interruption immediately after the separator LF and during the following flag write, then verify that retry preserves every byte and never silently acknowledges a malformed terminated line without a valid flag naming its offset. Document and test that this ambiguous interrupted recovery requires explicit operator repair and makes the outstanding check fail until repaired; a single write is not an atomicity guarantee.” Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:392-408, 421. |
| INV-007 | QUALIFY | C-014 repair consequences, stays BLOCKING | BLOCKING | **Tasks 15 and 16:** “When repair changes the first-line hash, use the preserved original evidence to identify the same source's old mirror before applying the reused-name rule, rename only that mirror as divergence evidence, and exclude that evidence copy from active folding while retaining unrelated retired histories. Test first-line corruption followed by repair, copy and fold, asserting restored questions and no active damage, and separately prove that a genuinely reused worktree name retains its separate history.” Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217-238. |
| INV-008 | QUALIFY | C-008 help check stays MEDIUM; attached no-code safety extension becomes BLOCKING | BLOCKING | **Task 20, using Tasks 7, 11 and 12:** “The no-code fallback requires a demonstrably complete current question set: return failure with no append when the fold is incomplete, transcript backlog remains, or unresolved unwritten observations or discovery/copy failures could conceal a question; a stale warning alone is not proof once current coverage is established. Test a relayed but unwritten question beside one different recorded open question and assert no closure, while retaining bound-code success under unrelated damage and no-code success after complete coverage is restored.” Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:163, 176-182, 201, 287-296. |
| INV-009 | QUALIFY | C-014 stays BLOCKING; C-004 and X-001 repair exits stay BLOCKING; fixture guidance is MEDIUM | MEDIUM | **Tasks 2, 16, 17, 18, 19 and 20:** “Build unacknowledged first/interior damage by writing malformed raw bytes terminated with LF, and assert the reader's unacknowledged-problem count before each repair, fingerprint or command assertion. Keep a separate fragment-plus-normal-append fixture proving acknowledged torn-tail behavior, and never use it as the sole damage fixture for a failure or repair test.” Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:43-62, 236-251, 266, 296. |

No other Round 3 advocate file was read. No tests or removal experiments were run; the remaining risk is implementation correctness, especially writer exclusion during deletion and proof of current coverage before a no-code close.

### Variant C Final Position

## Round 3 (forced): Advocate C

Shorthand: plan = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md`; src = `source.md` in the same folder; req = `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md`; script = `scripts/worktree_cleanup.py`. Re-read in this round: script:2014-2015, 2383-2391, 3772-3781, 4101-4398, 4401-4405, 4843-4870; relay.py:209-226; policy.py:19-30; module.py:216-218; engine/state.py:33-62; tests/engine/test_callsite_static.py:61-62, 101-111; plan:43, 48, 57, 62, 176, 182, 201, 217, 222-225, 231, 236-238, 244, 249-251, 287, 294, 296; req:190-193, 302, 380-382, 386, 392, 404, 408, 412-416, 421; src:121, 332, 336. Nothing was run. No existing diff point changes grade: C-003, C-007 and C-014 stay BLOCKING, C-001, C-002 and C-008 stay MEDIUM. What changes is the fix text the reviser must apply.

### Positions per probe row

**INV-001 (ACCEPT; attaches to C-003, stays BLOCKING).** The agreed fix place is wrong, and so is my own round 2 endorsement of it (round-2-advocate-C.md:13). A `.dev/decisions/<name>.jsonl` source is an untracked or ignored `.dev` file, so it is in `untracked_dev` or `ignored_dev` (script:2014-2015, 3772-3781), it is saved and digested at step 1 (script:4147-4158), and it is in the clear list of step 4 (script:4352-4368). At step 5 (script:4370) the source no longer exists, so a compare there proves nothing or fails with the source already gone. The trace has two gaps. Gap 1, hook to save: an append lands, the save digests it, and the re-check passes (script:4214-4221). Gap 2, re-check to clear: an append lands after script:4218, `git clean` deletes it at script:4359, and the archive holds only the older bytes. That loses data, which is worse than an unequal mirror. The correct place is right after `steps.append("checked again")` (script:4278) and before the restore block (script:4280). A refusal there returns `kept` before any tracked edit is taken away, so it needs no `failed_after_restore`. The script already accepts "kept with terminals closed" as a result (script:4256-4262), which answers A's objection about refusing after the close. Gap 2 still exists between that compare and the clear, and only the lock closes it. `locked()` is a plain `fcntl.flock` on the sidecar file (engine/state.py:45-51), and `fcntl` is standard library, so the script can take the same lock itself once `retire-copy` has exited. Taking it while `retire-copy` runs would deadlock, because each open of the lock file takes its own lock. Under that lock the script re-reads each source with `digest_of` and requires it to equal the save digest `digests[p]`. A source only grows, so if the source under the lock equals the save digest, the bytes `retire-copy` found equal to the mirror are exactly the saved bytes. The script holds the lock through the clear and the removal. A hook confined to `_apply_removal` cannot do this, because `_apply_removal` gets control back only after step 7 (script:4862-4870). Task 17 can still stay one task with one wiring point: `remove_worktree` has one production caller (script:4862), so `_apply_removal` can pass a callable for it to run at script:4278. That keeps M-5's "both `retire` and `prune` go through `_apply_removal`" (src:336). The early call before `remove_worktree` stays as a cheap pre-check. Its "before `remove_worktree`" placement is a necessary deviation, because the requirements win on behaviour (plan:19, req:193, req:414). Residual: a removal refused at step 5 after the clear leaves a registered worktree with no source and a mirror, which req:416 reports as `missing_source`. Task 17's failed-removal case should assert that result.

**INV-002 (ACCEPT; attaches to C-007, stays BLOCKING).** The phrase "the only git use is `worktree list`" is false. Task 3 must match "the same canonical origin identity as `origin_repo_name`" (plan:57), and the "wrong project" acceptance case (plan:62) needs at least one origin read. `origin_repo_name` runs `git remote get-url origin` through `subprocess.run` directly (relay.py:214-221), and policy.py:19-21 says that read is checked only by the static test, so a runner-only recorder misses it. One qualification: every entry of one `git worktree list` belongs to one repository and so shares one origin, so a per-candidate origin read is allowed but not needed. The probe's "must read each candidate" overstates that; its conclusion stands. The allowed calls for Task 20 are exactly: `git -C <absolute checkout> worktree list --porcelain` (Task 3's new template), `git remote get-url origin` (`ASK_READ_GIT`, policy.py:23) and `git -C <absolute checkout> remote get-url origin` (`ASK_ROOT_GIT`, policy.py:27-30). No `rev-parse`, stage, commit, push or fetch is allowed, and no Orca call. req:382 names `git rev-parse --show-toplevel`, but that would be a new git literal, which fails tests/engine/test_callsite_static.py:101-111. The command should instead compare `Path.cwd().resolve()` with the `coordinator_checkout()` path. The behaviour, "the source of the checkout it runs in", is the same.

**INV-003 (ACCEPT; attaches to C-001 and C-002, both stay MEDIUM).** I checked each listed need against plan:217 and plan:244. (a) If `retire_copy` reuses the tick reserve, it can return `mirror_pending` on every run, so it must pass no reserve. (b) The hash-suffixed mirror name (plan:217) cannot be rebuilt once the source is gone, so the first call must print the name it used. (c) `--annotate` runs after the removal, so the worktree argument must not be `click.Path(exists=True)`. (d) to (f) are INV-001, INV-004 and INV-002. Click usage errors also exit 2. The hook is safe anyway, because any nonzero exit refuses. The exit-2 test, though, must use a real differing mirror. plan:244 says the allowlist entry allows "exactly" one shape, and that sentence must name two.

**INV-004 (ACCEPT; attaches to C-002, stays MEDIUM).** `answer` appends to `Coordinator.jsonl` (plan:287), so a retired mirror holds the `asked` line of an ask that is already closed. A mirror-only read writes `source_retired` for answered asks, against "each still-open ask" (req:415). The open set must come from the whole fold, then be filtered to asks whose `asked` line is in the named mirror. The id `source_retired:<ask_id>:<source name>` (req:302) makes a rerun add nothing.

**INV-005 (ACCEPT; attaches to C-001 and C-003, MEDIUM).** The copy reads "up to its last LF" (plan:217, req:412), and a trailing fragment is uncommitted (req:408). A literal byte compare therefore never finds a source that ends in a fragment equal to its mirror. `repair` will not touch an undamaged source (plan:237), so with a literal compare that worktree can never be retired. "Equal" must mean "the mirror equals the source up to and including its last LF". The INV-001 digest check is not affected: it compares the source with its own saved bytes, fragment included.

**INV-006 (QUALIFY; attaches to C-014, stays BLOCKING; this row MEDIUM).** The mechanism is right. Under plan:43 and req:392 the LF and the `flagged torn_tail` line are separate writes, and a crash between them leaves `<fragment>LF` with no flag, which reads as damage (req:404). The probe's second remedy is wrong: "also flag a bad last line that ends in LF" would acknowledge real damage on a terminated line as a torn tail, which is the exact error C-014 removes. The outcome fails closed: exit 3 `damaged_source` until a `repair` (plan:231), with no lost or wrong answer. The fix narrows the window and tests the fail-closed outcome.

**INV-007 (ACCEPT; attaches to C-014 and to Tasks 15 and 16, MEDIUM).** After C-014, a damaged first line goes to `repair`. The repaired source has a different first line, so req:380 gives it a new hash-suffixed mirror. That path is "never treated as `mirror_diverged`", so the old mirror is never renamed (req:413). The old mirror still holds the bad line and now has no registered source, so it is read as retired history (req:416). `damaged_source` then survives the repair. A second gap of the same kind: `<name>.diverged-<UTC>.jsonl` also ends in `.jsonl`, and nothing in the plan says the fold skips it.

**INV-008 (QUALIFY; attaches to C-008's Task 20 acceptance cluster, MEDIUM).** The probe is right that an incomplete fold can make "the only open entry in the whole fold" (plan:287) true when it is not. The relay is still sent when the ledger append fails (plan:182), and then without a code (plan:201), which steers the owner to the no-code path while the other ask has no `asked` line. The probe's "closes the wrong question" overstates. The fallback closes only the entry named on the command line, and an ask id absent from the fold is `unmatched`. The real harm is closing the named entry when the owner's words meant the hidden one. `mirror_pending` does not belong in the guard, because the fold reads registered sources directly (plan:57) and mirror lag hides nothing. `coordinator_checkout_*` already stops the command through the M-8 check (plan:287).

**INV-009 (ACCEPT; attaches to C-014, MEDIUM).** Once C-014 is fixed, a fixture built by writing a fragment and then calling `append` is flagged and acknowledged (plan:43, req:404, req:408). Under such fixtures, three checks would pass without testing anything: the damaged-interior repair (plan:236), the "damaged source never advances" fingerprint (plan:266) and the damaged-but-unrelated answer case (plan:296).

### Round 3 stance table

| ID | Verdict | Attaches to | Disposition | Fix wording and evidence |
|---|---|---|---|---|
| INV-001 | ACCEPT | C-003 (stays BLOCKING) | BLOCKING | Task 17: "Keep the early `retire-copy` call in `_apply_removal` as a pre-check, and have `_apply_removal` pass `remove_worktree` a callable that runs right after `checked again` (script:4278), before the restore and the clear. It runs `retire-copy`, then takes an exclusive `fcntl.flock` on each `<worktree>/.dev/decisions/decisions.lock` (the file `locked()` uses, engine/state.py:45-51), refuses (`kept`) unless each source's `digest_of` equals its save digest, and holds the lock through the clear and the removal. Record the move as a necessary deviation from M-5 (src:336) under req:193 and req:414. Acceptance injects an append between the save and the re-check, and another between the re-check and the clear, and shows a refusal or an equal final mirror." Evidence: script:4147-4158, 4214-4221, 4278, 4352-4379, 3772-3781 |
| INV-002 | ACCEPT | C-007 (stays BLOCKING) | BLOCKING | Task 20, replacing plan:294's last clause: "no Orca call and no git write; the only git calls are `git -C <absolute checkout> worktree list --porcelain`, `git remote get-url origin` and `git -C <absolute checkout> remote get-url origin`. A test records argv by patching `subprocess.run` and the git runner given to `coordinator_checkout()`, and asserts every argv has one of these shapes. The checkout is `Path.cwd().resolve()` compared with `coordinator_checkout()`, never `git rev-parse`." Also add `tests/engine/test_callsite_static.py` to Task 20's run. Evidence: relay.py:214-221, policy.py:19-30, plan:57, 62, 294 |
| INV-003 | ACCEPT | C-001, C-002 (MEDIUM) | MEDIUM | Task 17: "Create `retire_copy` in `decision_store.py` in this task. It runs the copy with no time reserve and maps equal, differ and failure to exits 0, 2 and 3. `retire-copy` takes the worktree as a plain string and prints the mirror file name it used, and `retire-copy <path> --annotate --mirror <name>` copies nothing. `Runner.check_allowed` allows exactly these two argv shapes, with accept and refuse tests, and the exit-2 test uses a real differing mirror." Evidence: plan:217, 244; src:121 |
| INV-004 | ACCEPT | C-002 (MEDIUM) | MEDIUM | Task 17: "`--annotate` takes the open set from the whole fold (registered sources, `Coordinator.jsonl` and all mirrors), keeps the asks whose `asked` line is in the named mirror, and writes one `source_retired:<ask_id>:<source name>` each. Acceptance adds an ask answered in `Coordinator.jsonl` before the retire, which gets no `source_retired`." Evidence: plan:244, 287; req:302, 415 |
| INV-005 | ACCEPT | C-001, C-003 | MEDIUM | Task 17: "Equal means the mirror's bytes equal the source's bytes up to and including its last LF; a trailing fragment is ignored by the compare and stays in the save archive. Acceptance adds a source that ends in a fragment and retires with exit 0." Evidence: plan:217, 237; req:408, 412, 414 |
| INV-006 | QUALIFY | C-014 (stays BLOCKING) | MEDIUM | Task 2: "Write the LF, the `flagged torn_tail` line and the event as one buffer through the short-write loop, then fsync once. Never flag a terminated line. Acceptance adds a write that stops after the LF byte: `read_source` then reports an unacknowledged problem and `repair` restores the source." Evidence: plan:43, 48, 231; req:392, 404 |
| INV-007 | ACCEPT | C-014; Tasks 15, 16 | MEDIUM | Task 15: "A `repaired` event in the source overrides the first-line binding: the mirror keeps the name it had before the repair, so the old mirror is renamed `.diverged-<UTC time>.jsonl`, and the fold never reads `*.diverged-*.jsonl` files." Task 16 acceptance adds a damaged first line, after whose repair `asks outstanding` no longer exits 3 and no hash-suffixed mirror exists. Evidence: plan:217, 236-238; req:380, 413, 416 |
| INV-008 | QUALIFY | C-008 (MEDIUM) | MEDIUM | Task 20: "The no-code fallback also refuses (exit 3, nothing appended) when the fold is not complete (`complete` false or a `cursor_behind` label) or when the asks module's last state carries `ledger_unwritten`. Acceptance adds one recorded ask plus one relayed ask whose `asked` line was never written." Leave out `mirror_pending` and `coordinator_checkout_*`. Evidence: plan:57, 182, 201, 287, 296 |
| INV-009 | ACCEPT | C-014 (stays BLOCKING) | MEDIUM | Tasks 16, 18, 19 and 20: "Damage fixtures are raw bytes ending in LF written directly, never through `append`, and each damage test first asserts that `read_source(...)` reports an unacknowledged problem." Evidence: plan:43, 236, 266, 279, 296; req:404, 408 |

### Round 3 convergence

## Convergence after round 3 (forced)

- Probe rows voted: 9
- Agreed on disposition: 9
- Convergence: 1.000

| ID | Verdicts A,B,C | Dispositions A,B,C | Result |
|---|---|---|---|
| INV-001 | ACCEPT,ACCEPT,ACCEPT | BLOCKING,BLOCKING,BLOCKING | BLOCKING |
| INV-002 | ACCEPT,ACCEPT,ACCEPT | BLOCKING,BLOCKING,BLOCKING | BLOCKING |
| INV-003 | ACCEPT,QUALIFY,ACCEPT | MEDIUM,MEDIUM,MEDIUM | MEDIUM |
| INV-004 | ACCEPT,ACCEPT,ACCEPT | MEDIUM,BLOCKING,MEDIUM | MEDIUM |
| INV-005 | QUALIFY,ACCEPT,ACCEPT | MEDIUM,BLOCKING,MEDIUM | MEDIUM |
| INV-006 | QUALIFY,QUALIFY,QUALIFY | NOTE,MEDIUM,MEDIUM | MEDIUM |
| INV-007 | ACCEPT,QUALIFY,ACCEPT | MEDIUM,BLOCKING,MEDIUM | MEDIUM |
| INV-008 | QUALIFY,QUALIFY,QUALIFY | MEDIUM,BLOCKING,MEDIUM | MEDIUM |
| INV-009 | ACCEPT,QUALIFY,ACCEPT | NOTE,MEDIUM,MEDIUM | MEDIUM |

## Scoring Matrix

Disposition = the word at least 2 of 3 advocates gave in Round 2; confidence = mean of those advocates' confidence; evidence = the first agreeing advocate's evidence.

| Diff Point | Level | Disposition | Confidence | Evidence Summary |
|---|---|---|---|---|
| A-001 | L2 | NOTE | 89% | NOTE: accept; the executor runs every task in order, so carried defects (plan:48, plan:294) count |
| C-001 | L2 | MEDIUM | 70% | MEDIUM: `retire_copy` named only at plan:244 and src:121, no task creates it; behaviour is stated (exits at plan:244) |
| C-002 | L3 | MEDIUM | 75% | MEDIUM: annotate runs after removal (plan:244); read-back can fail after removal (script:4387-4396); hash-suffixed mirror (plan:217) |
| C-003 | L3 | BLOCKING | 77% | BLOCKING The early hook permits retirement with unequal source and mirror, explicitly falsifying the named decision: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-r |
| C-004 | L2 | BLOCKING | 89% | BLOCKING: src:333 names three exit checks, plan:251 weakens it to "0, 2 or 3" |
| C-005 | L3 | MEDIUM | 68% | MEDIUM: mirror tokens tested only in the roll-up tests (plan:217-225), `reason` and `ledger_reasons` unchecked (plan:184) |
| C-006 | L1 | NOTE | 78% | NOTE: 5 s floor fixed at src:334 and plan:217; constant name is wording |
| C-007 | L2 | BLOCKING | 87% | BLOCKING: plan:294 "no git call" against plan:287 and plan:57 |
| C-008 | L2 | MEDIUM | 78% | MEDIUM: src:339 requires docs and help listing; plan:287 orders it, plan:292-296 checks neither |
| C-009 | L2 | NOTE | 59% | NOTE: no forced cycle (relay.py:14-33, 424; module.py:101-103), Task 14 tests catch it (plan:206); missing import hint (plan:201, src:96) |
| C-010 | L2 | NOTE | 78% | NOTE: asks git branch at tests/engine/test_callsite_static.py:61-62 omitted at plan:57; `tests/engine -q` catches it |
| C-011 | L2 | NOTE | 64% | NOTE: Task 17 bundles module, hook and pins (plan:244); size remark only |
| C-012 | L2 | MEDIUM | 62% | MEDIUM: req:495 order is in no held edit (req:548-556, plan:355); contract:144 has no record step; command side meets "never waits" (plan:287, 294); fix is one line in edit 5 |
| C-013 | L1 | NOTE | 79% | NOTE: finding ids missing from task text (src:328); form only |
| C-014 | L3 | BLOCKING | 89% | BLOCKING: plan:48 requires `torn_tail` for interior and first lines against req:404-408 and src:204 |
| S-001 | L2 | NOTE | 71% | NOTE: per-fix lines prove the earlier fixes are present (variant-1:67-74); form only |
| S-002 | L1 | NOTE | 64% | NOTE: A's two labels are loose (R1-7 matches src:144), C's all-Drift is blunt; wording only |
| X-001 | L2 | BLOCKING | 89% | BLOCKING: same point as C-004, src:333 against plan:251 |
| X-002 | L1 | NOTE | 78% | NOTE: same point as C-006, plan:217 and src:334 |
| X-003 | L2 | MEDIUM | 62% | MEDIUM: plan gap in the held patch only, not Blocking; plan:22, plan:355, req:495, req:656 |

## Convergence Assessment

- Points resolved: 20 of 20
- Alignment: 1.000
- Threshold: 0.80
- Status: CONVERGED on diff points; the invariant gate was released after Round 3 (9 of 9 probe rows agreed)
- Round 1 convergence 0.900, Round 2 convergence 1.000
- Unresolved points: none

