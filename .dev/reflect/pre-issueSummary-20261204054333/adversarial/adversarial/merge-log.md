# Merge Log

## Metadata

- Base: Variant 1 (`variant-1-original.md`, reviewer 1, analyzer)
- Incorporated: Variant 2 (`variant-2-original.md`), `debate-transcript.md`, `invariant-probe.md`, `base-selection.md`
- Plan: `refactor-plan.md` (9 planned changes, 3 changes not made)
- Merge date: 2026-12-04
- Debate convergence: 93.3 percent (14 of 15 diff points; threshold 80 percent)
- Output: `merged-card.yaml` (same folder)
- Card shape change: `reviewer`, `persona`, `model_class` and `self_confidence` replaced by `merged_from: [reviewer-1, reviewer-2]`; `verdict: fail`; the base `checked` text kept unchanged; `reviewer_model_self_report` and `orchestrator_note` kept in merged form
- Overall result: 9 of 9 planned changes applied, 0 skipped, 0 failed

## Changes

| # | Status | Target finding | Source |
|---|--------|----------------|--------|
| 1 | Applied | A5 | Variant 2 Q3, debate C-002, X-001 |
| 2 | Applied | M-Q2 (new, after A3) | Variant 2 Q2, debate C-005, X-003 |
| 3 | Applied | A1 | debate C-001, X-002 |
| 4 | Applied | A2 | Variant 1 A2, debate C-003 |
| 5 | Applied | A3 | Variant 1 A3, debate C-004 |
| 6 | Applied | A4 | debate C-006, INV-004 |
| 7 | Applied | M-INV008 (new) | invariant probe INV-008 |
| 8 | Applied | M-INV009 (new) | invariant probe INV-009 |
| 9 | Applied | M-INV002 (new) | invariant probe INV-002 |

### Change 1: A5 raised to Blocking (Decision), Q3 folded in. Applied.
- Before: `Medium`; claim stops at the contradiction with the always-staged rule; consequence says reword to also stage `.dev/tasks/`.
- After: `Blocking (Decision)`; claim adds that the line 171 path list also excludes `.dev/tasks/` and that the package is untracked and written to during the run, so `git status --short` would list it, with the note that Task 14 runs after Task 13 (so its artifact cannot break the Task 13 check); consequence says the staging sentence and the line 171 list must admit `.dev/tasks/` while `.claude/` mirrors stay unstaged. Citation added: plan line 179 (from Q3).

### Change 2: Q2 added as Blocking (Decision). Applied.
- Before: no finding about the cap-sensitivity claims in Tasks 10 and 11.
- After: `M-Q2`, placed after A3, using Variant 2's Q2 text plus the plan's addition (only the parser reads the cap, `fsm.py:136`; `run_skill` gates on `config.max_rounds`, `fsm.py:1136`; Task 9 is the parser-cap check) and Variant 2's rebuttal wording (keep the six-round execution assertions, drop the claims that they detect an unchanged cap of 5). Citations: Variant 2's six, plus `fsm.py:136`.

### Change 3: A1 lowered to Medium, remedy changed. Applied.
- Before: `Blocking (Missing)`; consequence asks for a final task that opens the feature PR, or an explicit hand-off line.
- After: `Medium`; claim adds the missing coverage row for `source.md:11` (Variant 2's X-002) and that the launch prompt assigns the commit, push and `/sc:pr-submit` step after the plan; consequence is one hand-off line plus one coverage row, no new task, and the implementation stage gets its own launch. The card does not claim the launch block itself submits the feature. Citation added: `launch-prompt.md:13-20` (as written in the plan and debate).

### Change 4: A2 kept at Blocking (Missing), narrowing added. Applied.
- Before: consequence says Task 14 needs a step that sets up and checks the copy the live session loads.
- After: grade, claim, citations and `inferred: true` unchanged; consequence adds "The check must establish which copy the session loads before the run starts."

### Change 5: A3 kept at Blocking (Decision), Variant 2's wording. Applied.
- Before: consequence says require `round_counter == 4` and four push records of kind `fix`.
- After: consequence says require four attributable landed push records marked `kind: fix`, `round_counter == 4`, no budget override in the recorded command, and a clean or default-budget end, otherwise `outcome: blocked`. Claim and citations unchanged.

### Change 6: A4 lowered to Note. Applied.
- Before: `Medium`.
- After: `Note`; claim keeps the count "at least 4 residual re-reviews (5 cycles)" (already in the base, matches INV-004); consequence says it is advisory because Task 10 already asks for enough residual cycles and offers the fixture "where it fits". Citation added: `test_loop_guard.py:84-89` (INV-004 evidence).

### Change 7: INV-008 added as Medium. Applied.
- Before: not present.
- After: `M-INV008`, `Medium`, `inferred: true` (the fault-finder says the outcome depends on how a live agent weighs the style rule against the skill, which only a live run can show). Citations as in the probe: `pragmatic.md:243-245` (full path `src/superclaude/output-styles/pragmatic.md`), `docs/developer-guide/review-severity-rule.md:27, 48, 108`, plan lines 66 and 179.

### Change 8: INV-009 added as Medium. Applied.
- Before: not present.
- After: `M-INV009`, `Medium`; consequence is that Task 14 must require staged findings to be in the diff and Medium or above after re-grading, or the run can end report-only and be marked blocked. Citations as in the probe: `severity_router.py:47, 51-52, 58, 174-186, 203-207`, `fsm.py:485, 1160-1163`, plan line 179.

### Change 9: INV-002 added as a Note. Applied.
- Before: not present.
- After: `M-INV002`, `Note`; the run log stores `round_counter` and `effective_max_rounds` but not `max_rounds`, so a resumed run takes the new default. Citations: `run_log.py:215-228`, `fsm.py:88`, plan line 19.

## Changes not made (per plan)

- S-001: Variant 2's three-finding shape as the base. Not applied.
- C-002 keep A5 at Medium: not applied (A5 is Blocking (Decision)).
- C-001 keep A1 at Blocking (Missing): not applied (A1 is Medium).

Unchanged from the base: A6, A7, A8, A9 (text, grade and citations as in `variant-1-original.md`).

## Post-merge validation

- YAML parses; 13 findings.
- Finding ids unique: yes (A1, A2, A3, M-Q2, A4, A5, M-INV008, M-INV009, A6, A7, A8, A9, M-INV002). No base id renumbered.
- Every finding has `grade`, `claim`, `citations` (non-empty) and `consequence`: yes. Every finding also has `inferred`.
- Citations: no citation was invented. Each new or added citation comes from a named source: Variant 2 (Q2 and Q3 lists), `refactor-plan.md` (`fsm.py:136`, `launch-prompt.md:13-20`), `invariant-probe.md` (INV-002, INV-004, INV-008, INV-009 evidence), and the debate transcript. Two path notes: `fsm.py:136` was written with the full path `src/superclaude/pr_submit/fsm.py` to match the sibling citations in the same finding; `launch-prompt.md`, `run_log.py`, `severity_router.py`, `test_loop_guard.py` and the bare `fsm.py` entries in M-INV009 and M-INV002 are kept as the sources wrote them, without a directory. Plan line numbers 15, 19, 66, 132, 136, 143, 147, 166, 171 and 179 were spot-checked against the plan file and match the text the findings attribute to them.
- Contradiction re-scan: A5 states Task 14's artifact cannot break the Task 13 check, and its consequence lists Task 14's evidence file only as something the staging sentence must admit; no conflict. A1 (Medium, hand-off line) and the A9 note do not conflict. M-Q2 and A4 both concern Tasks 10 and 11 but different claims.
- Grade counts: Blocking 4 (A2, A3, M-Q2, A5), Medium 3 (A1, M-INV008, M-INV009), Note 6 (A4, A6, A7, A8, A9, M-INV002). Total 13. Verdict `fail`.
- Not verified by the merge: the line-level accuracy of citations outside the plan file (they are carried as given by the sources).
