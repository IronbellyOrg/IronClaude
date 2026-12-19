# Merge Execution Log

## Metadata
- Base: Variant B (reviewer-2 card, qa persona; `adversarial/variant-2-original.md`)
- Executor: merge-executor agent
- Plan: `adversarial/refactor-plan.md` (16 changes)
- Changes applied: 16 of 16 planned (0 skipped, 0 failed)
- Status: success; 0 plan corrections needed to the counts, 2 plan labels clarified, 3 points reported under Contradiction Re-Scan
- Timestamp: 2026-12-17T22:54:39Z
- Output: `adversarial/merged-output.md`

## Changes Applied

### Change 1: Add M-1, retire compare position and equality
- **Status**: Applied
- **Source**: Variant C, R3-3 (diff point C-003), with Round 3 probe INV-001 and INV-005 and the Round 3 stance tables of A, B and C
- **Target**: Base, new Section `### M-1` (base B had no finding on the hook position)
- **Before**: Section did not exist
- **After**: Blocking (Safety, Decision) finding with seven numbered fix steps: pre-check kept, second `retire-copy` through an optional `before_removal` callable after `checked again` (script:4278) and before the clear (script:4352), lock held through the removal, equality as committed bytes through the last LF, deviation note against design 14.1 M-5, acceptance additions, stated residual
- **Provenance tag**: `<!-- Source: Variant C, R3-3 ... merged per Change #1 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (see the OPEN point 1 below)

### Change 2: Add M-2, repair exit acceptance
- **Status**: Applied
- **Source**: Variant B, A02 (kept as the base finding), Variant A, R1-4 (meaning of each exit), probe INV-010 and INV-009
- **Target**: Base, `acceptance_issues` A02, modified (grade and wording kept)
- **Before**: B's A02 card entry (exit 0, 2 and 3 as three separate tests, one sentence)
- **After**: Blocking (Decision) finding with the three isolated tests (a), (b), (c) and the meaning of each exit
- **Provenance tag**: `<!-- Source: Base (original, modified): Variant B, A02 ... merged per Change #2 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 3: Add M-3, Task 20 "no Orca call, no git call"
- **Status**: Applied
- **Source**: Variant A, R1-1 (diff point C-007), probe INV-002, probe INV-013 (sub-point)
- **Target**: Base, new Section `### M-3`
- **Before**: Section did not exist
- **After**: Blocking (Decision) finding with the three exact git argv shapes, the argv-recording test, the `Path.cwd().resolve()` checkout lookup, and `tests/engine/test_callsite_static.py` added to Task 20's acceptance command
- **Provenance tag**: `<!-- Source: Variant A, R1-1 ... merged per Change #3 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: Add M-4, Task 2 torn_tail acceptance
- **Status**: Applied
- **Source**: Variant B, A01 (diff point C-014)
- **Target**: Base, `acceptance_issues` A01, kept (wording kept)
- **Before**: B's A01 card entry
- **After**: Blocking (Decision) finding with the two replacement cases (a) final fragment flagged, (b) terminated damaged line never flagged
- **Provenance tag**: `<!-- Source: Base (original): Variant B, A01 ... merged per Change #4 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 5: Add M-5, `retire_copy` has no owner task
- **Status**: Applied
- **Source**: Variant A, R1-2 and Variant C, R3-1 (diff point C-001), probe INV-003 and INV-022
- **Target**: Base, new Section `### M-5`
- **Before**: Section did not exist
- **After**: Medium finding with the combined retire surface (no reserve, printed mirror name, plain-string worktree argument, two argv shapes with the `--mirror` pattern, canned `uv` reply, Task 7 dependency)
- **Provenance tag**: `<!-- Source: Variant A, R1-2, and Variant C, R3-1 ... merged per Change #5 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 6: Add M-6, `--annotate` after the removal
- **Status**: Applied
- **Source**: Variant A, R1-3 and Variant C, R3-2 (diff point C-002), probe INV-004
- **Target**: Base, new Section `### M-6`
- **Before**: Section did not exist
- **After**: Medium finding: open set from the fold of all sources, "confirmed removal" means the step `removed the worktree` was reached (script:4387), id `source_retired:<ask_id>:<source name>`, three acceptance additions
- **Provenance tag**: `<!-- Source: Variant A, R1-3, and Variant C, R3-2 ... merged per Change #6 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: Add M-7, mirror tokens untested at module level
- **Status**: Applied
- **Source**: Variant A, R1-5 and Variant C, R3-5 (diff point C-005), probe INV-023
- **Target**: Base, new Section `### M-7`
- **Before**: Section did not exist
- **After**: Medium finding with two `tests/asks/test_module_relay.py` cases and `tests/asks tests/engine -q` added to Task 15's command
- **Provenance tag**: `<!-- Source: Variant A, R1-5, and Variant C, R3-5 ... merged per Change #7 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 8: Add M-8, `not_coordinator_transcript` in help and reference doc
- **Status**: Applied
- **Source**: Variant A, R1-6 (diff point C-008)
- **Target**: Base, new Section `### M-8`
- **Before**: Section did not exist
- **After**: Medium finding with one Task 20 acceptance criterion (help names the token, reference section names it, a test greps both, `make lint` passes)
- **Provenance tag**: `<!-- Source: Variant A, R1-6 ... merged per Change #8 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 9: Add M-9, coordinator step of sending the waiting Dispatch reply
- **Status**: Applied
- **Source**: Variant B, C13 (diff points C-012 and X-003), probe INV-020
- **Target**: Base, `gaps` C13, modified (grade lowered from Blocking (Missing) to the settled Medium; fix home moved to the held Task 25 patch)
- **Before**: B's C13 card entry (Blocking (Missing); fix in Task 20's documentation)
- **After**: Medium finding; one sentence in edit 5 of the Task 25 patch with a pin text, plus a Task 20 check that recording completes while Decide and mirror copy are unavailable
- **Provenance tag**: `<!-- Source: Base (original, modified): Variant B, C13 ... merged per Change #9 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 10: Add M-10, crash between the LF write and the flag
- **Status**: Applied
- **Source**: probe INV-006 (Round 3 result MEDIUM), fix text merged from A, B and C
- **Target**: Base, new Section `### M-10`
- **Before**: Section did not exist
- **After**: Medium finding: one buffer and one fsync, no atomicity promise, two crash-cut acceptance cases
- **Provenance tag**: `<!-- Source: Round 2.5 probe INV-006 ... merged per Change #10 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 11: Add M-11, first-line damage against the mirror binding
- **Status**: Applied
- **Source**: probe INV-007 (Round 3 result MEDIUM), fix text merged from A, B and C
- **Target**: Base, new Section `### M-11`
- **Before**: Section did not exist
- **After**: Medium finding: a `repaired` event overrides the first-line binding, the old mirror is found through the evidence copy's first-line hash, `.diverged-` files are never read, two Task 16 acceptance additions
- **Provenance tag**: `<!-- Source: Round 2.5 probe INV-007 ... merged per Change #11 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 12: Add M-12, no-code fallback must prove the fold complete
- **Status**: Applied
- **Source**: probe INV-008 (Round 3 result MEDIUM), fix text merged from A, B and C
- **Target**: Base, new Section `### M-12`
- **Before**: Section did not exist
- **After**: Medium finding: refuse with exit 3 when `Fold.complete` is false, `cursor_behind` is present, or a pending `asks.json` row has no `asked` line; three acceptance cases; the exit 2 versus exit 3 choice stated (exit 3 taken)
- **Provenance tag**: `<!-- Source: Round 2.5 probe INV-008 ... merged per Change #12 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 13: Add M-13, damage fixtures as raw bytes ending in LF
- **Status**: Applied
- **Source**: probe INV-009 (Round 3 result MEDIUM)
- **Target**: Base, new Section `### M-13`
- **Before**: Section did not exist
- **After**: Medium finding with the one-sentence Task 3 acceptance rule applying to Tasks 2, 16, 18, 19 and 20
- **Provenance tag**: `<!-- Source: Round 2.5 probe INV-009 ... merged per Change #13 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 14: Add notes N-1 to N-5
- **Status**: Applied
- **Source**: C-006 and X-002 (A R1-7, C R3-4) as N-1; C-009 (C R3-6) as N-2; C-010 (C R3-7, probe INV-024) as N-3; C-011 (C R3-8) as N-4; C-013 (B C25) as N-5
- **Target**: Base, `gaps` C25 (becomes N-5); the other four are new Sections
- **Before**: B's C25 card entry; the other four did not exist
- **After**: five `### N-n` blocks, Grade Note; N-1 Necessary deviation (as A graded it), N-2 to N-5 Drift; N-2 keeps B's REJECT vote as a dissent
- **Provenance tag**: `<!-- Source: ... merged per Change #14 ... -->` on each of the five
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 15: Add the six LOW probe notes N-6 to N-11
- **Status**: Applied
- **Source**: probe rows INV-012, INV-014, INV-015, INV-016, INV-017, INV-018 (all LOW, UNADDRESSED); INV-013 is folded into M-3, not a note
- **Target**: Base, new Sections `### N-6` to `### N-11`
- **Before**: Sections did not exist
- **After**: six `### N-n` blocks, Grade Note, Classification Drift, fix texts as listed in the plan
- **Provenance tag**: `<!-- Source: Round 2.5 probe INV-0nn (new item), merged per Change #15 -->` on each of the six
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 16: Record the rejected and form-only points
- **Status**: Applied
- **Source**: diff points S-001, S-002, A-001, the REJECT vote on C-009, probe rows INV-010, INV-011, INV-019 to INV-024, and the table "Changes NOT Being Made"
- **Target**: Base, new `## Rejected` section; one Summary bullet for B's coverage record (28 delivered, 1 gap, 1 label-only, 7 details delivered without a row)
- **Before**: Base B carried none of these as findings
- **After**: seven bullets under `## Rejected`; the Summary holds the coverage-record line; `## Counts` reads blocking 4 / label_high 0 / medium 9 / note 11
- **Provenance tag**: none (the section holds no finding; the previous merged output uses none there either)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: ✅ one `#` title, then `## Summary`, `## Merged findings`, `## Rejected`, `## Counts`; findings are `###` headings M-1 to M-13 then N-1 to N-11, no gaps or repeats.
- Section ordering: ✅ M-1 to M-4 Blocking, M-5 to M-13 Medium, N-1 to N-11 Note, the order the refactor plan lists.
- Document flow: ✅ every finding carries the eight fields Grade, Task, Classification, Claim, Citation, Evidence, Fix, Sources (24 of each for 24 findings) and one `<!-- Source: ... -->` comment (24). The three leading provenance comments are present; the merge date is the real `date -u` output. No TODO or TBD, no em dashes or en dashes.
- Counts: ✅ grade lines give 4 Blocking, 9 Medium, 11 Note; the `## Counts` table reads blocking 4 / label_high 0 / medium 9 / note 11, so the plan's note total of 11 is the real count (N-1 to N-5 plus N-6 to N-11; INV-013 folded into M-3) and no number was corrected.

### Internal References
- Total references: 53 finding-label mentions outside headings and comments.
- Resolved: 53. Every mention that means a finding of this review points to an existing heading (M-1 to M-13, N-1 to N-11). Seven mentions mean the previous review's labels and are marked as such: `design M-6` (twice) and `design M-8` in M-12 and M-8, `design section 14.1 M-5` in M-1, and the three notes labels in N-5 (introduced as "the previous review's notes").
- Broken: 0.
- Citations: every `file:line` in the merged output was re-read in this run against the live files: plan lines 19, 43, 48, 57, 62, 63, 95, 108, 137, 176, 182, 183, 184, 201, 206-208, 217, 222-225, 229, 231, 237, 242, 244, 249-251, 253, 266, 274, 279, 287, 292-296, 310, 329, 355, 360, 371; `source.md` lines 121, 173, 204, 328, 333, 334, 336, 337, 339, 349-351; `req` lines 193, 302, 380, 382, 392, 393, 404, 408, 412-416, 484, 495, 522, 548-556; `scripts/worktree_cleanup.py` lines 427-454, 1282-1289, 2014-2015, 3772-3781, 4143-4158, 4172-4188, 4214-4221, 4256-4262, 4278, 4280, 4352-4379, 4387, 4394-4396, 4843-4870, 4962, 5094 (and `digest_of` at 2383); `engine/state.py:45-51`; `relay.py:214-221, 424-432, 477-479`; `policy.py:27-30`; `module.py:101-103, 117-124, 128-146`; `tests/engine/test_callsite_static.py:61-62, 70, 101-111`; `tests/engine/test_callsite_inventory.py:38`; `tests/worktree_cleanup/conftest.py:78-88`; `tests/worktree_cleanup/test_runner.py:126-141`; `~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115`. The search for `timeout` in the script (N-7) was re-run and finds no match. Quoted text was copied from those lines.

### Contradiction Re-Scan
- New contradictions introduced: 0.
- Details:
  - CHOICE (grade vocabulary): the brief names M-1 "Blocking Safety"; the refactor plan grades it "Blocking (Safety, Decision)". The merged card keeps the plan's longer form, which includes Safety; the grade (Blocking) is unchanged.
  - CLARIFIED (label collision, not a plan error): the plan and the spec already use the previous review's labels M-1 to M-11 and N-1 to N-6 (design section 14), while this review's findings reuse the same labels with other meanings. The Summary gained one "Numbering" bullet, the blocks that mean the old labels say "design", and N-5 says "the previous review's notes" before listing N-1, N-2 and N-3 (which are the previous review's Depends-on, Task 23 and Task 26 notes). No finding text was changed.
  - OPEN, copied as the plan has it: M-1 step 3 says the callable "holds the lock through the clear and the removal", yet step 2 has `remove_worktree` run the callable once, after `checked again`. The plan does not say how the lock outlives the call (a context manager or a release callback that `remove_worktree` calls after step 5). The plan reviser must choose one form.
  - CONSISTENT, checked and not changed: the plan's counts (16 changes, 13 merged findings, 11 notes, 4 Blocking and 9 Medium), the convergence figures (20 of 20 in `rounds/convergence-round-2.md`, 9 of 9 in `rounds/convergence-round-3.md`), the Round 2 votes quoted in M-1, M-2, M-9 and N-2 (convergence table rows C-003, C-004, C-012, X-003 and C-009), and the eight ADDRESSED probe rows.
  - NOTE: the plan keeps M-12's choice of exit 3 over A's exit 2 `ambiguous` and tells the reviser to keep one code in the task and the tests; the merged text says the same.

## Summary
- Total changes planned: 16
- Successfully applied: 16
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS (24 findings: 4 Blocking, 0 label_high, 9 Medium, 11 Note; one OPEN point for the plan reviser, no count corrected)
