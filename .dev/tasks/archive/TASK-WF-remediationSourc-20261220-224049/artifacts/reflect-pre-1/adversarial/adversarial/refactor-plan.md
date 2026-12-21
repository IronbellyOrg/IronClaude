# Refactoring Plan: Merge into Base (Variant 3, reviewer-3-card.yaml)

## Overview
- Base: Variant 3 (`variant-3-original.md`, reviewer 3, refactorer, opus class, calibrated 0.89)
- Incorporating strengths from: Variant 1 (`variant-1-original.md`), Variant 2 (`variant-2-original.md`), and the invariant probe (`invariant-probe.md`)
- Merged output: `merged-verdict.md` in this folder (a markdown review verdict, restructured from the YAML card; one list of final findings F-1 to F-7, then a one-line verdict)
- Planned changes: 9
- Risk level: Low overall (text-only merge of review findings; every cited line was re-read by the orchestrator, see the evidence list below)
- Grading rule used for every final grade: Blocking only when correcting the text would change a named decision, required behaviour, acceptance check or number the plan rests on, or a required deliverable or step is absent, or following the plan would lose or expose data, break a safety boundary or act outside scope, with the reason (Decision, Missing or Safety) and affected action named; a real weakness in substance that nothing named rests on is Medium; a defect of form only is a Note; the reviewer's own label is information, not the grade.

## Grade adjudication (made by the orchestrator, on the debate evidence)

| Finding | Advocates (Round 2) | Calibrators | Final | Why |
|---------|---------------------|-------------|-------|-----|
| F-1 pre-fix-run bullet | Blocking (Decision), 3 of 3 | Medium or borderline (calibrator 1 and 2: Medium; calibrator 3: borderline, Missing fits better) | Blocking, Decision | The bullet is a named acceptance check (plan:68); correcting it changes that check, which is the rule's wording. New evidence the calibrators did not weigh: the QA verdict for an AC that cannot be observed is `cannot-verify`, which routes to a fix pass, a Repair round and possibly HALT `E-HALT-QA` needing a person's Ruling (qa.md:121, :245, :247), and the QA reviewer may not cite probe_before.txt (qa.md:350), so the reviewers' own "reword to rely on the probe" fix does not work. The fix is one deleted clause, so this is the weakest Blocking; it is graded Decision, not Missing, because the consensus fix removes a named check instead of adding a deliverable. |
| F-2 type-check gap | Blocking (Missing), 3 of 3 | qa-2 Blocking justified | Blocking, Missing | source.md:32 has no step in Task 5 (plan:96-98); no Makefile, CI or pre-commit step runs mypy. |
| F-3 stale contract sentence | Medium, 3 of 3 | R1-F2 Medium justified narrowly | Medium | Real substance: the sentence is false after the fix and is pinned by a test (tests/skills/test_worker_contract.py:7525). Nothing the plan names rests on it, so not Blocking. |
| F-4 D2 contract path | Medium, 3 of 3 | Medium justified | Medium | Fails loudly on the first run; nothing named rests on it. |
| F-5 whole-token test | Medium, 3 of 3 | Medium justified, weakest | Medium | A stated constraint (plan:20, :35) with no test; the prescribed code is tuple equality, so the risk is low. |
| F-6 blocked exempt-only case | Note, 3 of 3 (fault-finder INV-012 argues Medium) | R1-F3 Note justified | Note | Correct by reading; the spec does not ask for it. |
| F-7 matrix omissions | Note, 3 of 3 | qa-3 Note | Note | Defect in the review's own artifact; no plan text changes. |

## Planned Changes

### Change 1: Restructure the base into the verdict format (from Variant 3, whole card)
- **Source**: Variant 3, all sections
- **Target**: `merged-verdict.md` (restructure)
- **Rationale**: The caller needs one list of final findings with id, grade, reason, claim, evidence, place and fix, then a verdict line (debate Round 2, all advocates).
- **Integration point**: Header, then `## Final findings` with F-1 to F-7, then `## Verdict`, convergence, merged-from map, corrections to reviewer claims, accepted risks.
- **Risk**: Low, form only.

### Change 2: F-1 from R3-1 (base), merged with R1-F1 and qa-1
- **Source**: Variant 3 R3-1; Variant 1 R1-F1; Variant 2 qa-1
- **Target**: F-1, grade Blocking, blocking_reason Decision
- **Rationale**: One finding raised three times (X-003, C-001). All Round 2 advocates; adjudication table above.
- **Integration point**: Claim states the bullet (plan:68) cannot be observed in task order and that /sc:implement gives `cannot-verify` for it. Evidence: plan:45, :62, :68, :69; qa.md:121, :245, :247, :350; probe_before.txt:1-6 (six of the nine None cases; line 12 is a control); classify.py:189-190, :533-539 (all nine hold by code reading). Place: Task 3, acceptance bullet 2 (plan:68). Fix: replace the bullet with "Run against the current code (Tasks 1 and 2 applied), every case passes: `uv run pytest tests/sweep/test_classify.py -q -k test_policy_of_follows_the_contract_freeze_exemption` passes." and cite no `.dev/troubleshoot/` path in any AC; an optional pre-edit probe log saved to `./artifacts/` in Task 1 may be added as extra evidence (it covers six of nine cases and cannot be an AC citation unless it sits in `./artifacts/`). Drop R3-1 option 1 (cites a path the QA reviewer may not read) and option 2 (reorder Tasks 3 and 4 ahead of Tasks 1 and 2).
- **Risk**: Medium, the grade is contested (calibrators Medium); documented in the adjudication table.

### Change 3: F-2 from qa-2 (Variant 2), with the invariant-probe fixes
- **Source**: Variant 2 qa-2; invariant-probe INV-001, INV-002, INV-003, INV-004, INV-014
- **Target**: F-2, grade Blocking, blocking_reason Missing
- **Rationale**: Unique to Variant 2 (U-001, C-002, X-001); unanimous in Round 2; the two HIGH unaddressed invariants (INV-001, INV-003) concern this fix and are resolved here, not by a further debate round.
- **Integration point**: Claim: source.md:32 "No new lint or type errors introduced" has no step in the plan for the type half. Evidence: source.md:32; plan:96-98; Makefile:48-50; pyproject.toml:45 and :55 (`mypy>=1.0` in the `dev` extra), :210-218 (`[tool.mypy]`, no `files`); .github/workflows/test.yml:100-106 (ruff only); coverage-matrix.md:15 and :29 (INF-009 unmatched). Place: Task 1 (first step) and Task 5. Fix text: (1) first step of Task 1: install the `dev` extra once through `uv` so mypy and the pinned ruff are both present, then run the type-check command on `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py` and save `./artifacts/t1-mypy-before.txt` with the command, mypy version, exit status and error count (INV-001, INV-002, INV-004); (2) in Task 5 run the identical command and save `./artifacts/t5-mypy-after.txt`, which must itself state the baseline count, the after count, the mypy version and the exit status, so the Task 5 reviewer sees the comparison in that task's own files (INV-003); (3) add an acceptance bullet: no normalized error message (line numbers removed) in the after log is absent from the baseline log (INV-014); (4) no waiver, because the item comes from the spec. The exact install command form is not verified here and must be confirmed by the plan author under the plan's "only through `uv run`" rule.
- **Risk**: Medium; adds a deliverable to Task 1 and Task 5.

### Change 4: F-3 from R1-F2 (Variant 1), with INV-009
- **Source**: Variant 1 R1-F2; invariant-probe INV-009
- **Target**: F-3, grade Medium
- **Rationale**: Unique to Variant 1 (U-004, C-003); unanimous Medium in Round 2; strengthened over Note by the test that pins the sentence.
- **Integration point**: Claim: WORKER-CONTRACT.md line 362 says the sweep label "still reads the exempt rows above as frozen", which is false for the four exempt codes after Tasks 1 and 2, and the plan records no follow-up. Evidence: WORKER-CONTRACT.md:362, :355; tests/skills/test_worker_contract.py:7525; source.md:31; plan:19. Place: plan Constraints and the final report. Fix: one line in the final report naming a separate follow-up that changes WORKER-CONTRACT.md:362 and tests/skills/test_worker_contract.py:7525 together. Remove the "Necessary deviation or Authorized expansion" wording (post-execution terms).
- **Risk**: Low.

### Change 5: F-4 from R3-2 (base), with INV-008
- **Source**: Variant 3 R3-2; invariant-probe INV-008; contradiction X-002 (Variant 1 "required and present")
- **Target**: F-4, grade Medium
- **Integration point**: Evidence: plan:92; tests/sweep/test_classify.py:154-159 (default path /sweep-root/.dev/reports/run/return-contract.yaml); classify.py:728-736 (folder equality) and :739 (fallback needs exactly one row). Place: Task 5, second test. Fix: state D2's contract as `contract("failed", path="/w1/.dev/reports/run2/return-contract.yaml", reason="E-QA-FAIL")`, and require both tests to assert that D1's row carries the exempt contract (reason `E-NO-SOURCE`) so test 1 cannot pass without joining it; the attribute name is not given because it was not read.
- **Risk**: Low.

### Change 6: F-5 from R3-3 (base), with INV-006 and INV-007
- **Source**: Variant 3 R3-3; invariant-probe INV-006, INV-007
- **Target**: F-5, grade Medium
- **Integration point**: Evidence: plan:20, :35, :64; classify.py:109, :184-190. Place: Task 3 case list and its count bullet (plan:64, :67). Fix: add one `failed` case with reason `E-NO-SOURCES` expecting `"frozen"` (the regex returns it as one token that is not in the tuple); update the counts to nine None and nine frozen (eight that must stay frozen plus the pinned E-RESUME-NEEDED case).
- **Risk**: Low.

### Change 7: F-6 from R1-F3 (Variant 1)
- **Source**: Variant 1 R1-F3; invariant-probe INV-012 (dissent)
- **Target**: F-6, grade Note
- **Integration point**: Evidence: plan:64; classify.py:533-539. Place: Task 3 case list. Fix: optionally add `blocked`, reason `E-NO-SOURCE`, no command, expecting None. Record the INV-012 argument for Medium as a dissent.
- **Risk**: Low.

### Change 8: F-7 from qa-3 (Variant 2), re-graded Note
- **Source**: Variant 2 qa-3
- **Target**: F-7, grade Note (card said Medium)
- **Integration point**: Evidence: source.md:9, :17; coverage-matrix.md:5-15, :21-29; plan:92 (Task 5 test 2 pins the "never lifts a freeze" property); report.py:652 (existing "unknown" behaviour). Place: the review's coverage matrix, not the plan. Fix: add both spans to the matrix when it is next regenerated; no plan change.
- **Risk**: Low.

### Change 9: Verdict block and provenance
- **Source**: debate-transcript.md, base-selection.md, invariant-probe.md
- **Target**: end of `merged-verdict.md`
- **Integration point**: One-line verdict (FAIL: F-1 and F-2 stand); convergence score 1.00 (19 of 19 diff points) with the note that convergence status is BLOCKED_BY_INVARIANTS (INV-001, INV-003, resolved in F-2's fix text, not re-debated); reviewers' findings merged into each F; corrections to reviewer claims; accepted risks (INV-010 unverified, INV-011 wider scope).
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-001 fix | R1-F1 / R3-1 option 1: reword the bullet to rely on probe_before.txt | The QA reviewer may not cite `.dev/troubleshoot/` (qa.md:350), and the probe covers six of nine None cases; all three Round 2 advocates dropped it. |
| C-001 fix | R3-1 option 2: move Tasks 3 and 4 ahead of Tasks 1 and 2 | Task 3's own bullet says the cases pass, and the depends-on lines would need rewriting; V3 conceded it is not a small fix. |
| C-001 fix | V1 Round 2: pre-edit probe run as a required step | Adds a deliverable the spec never asked for and covers six of nine cases; kept only as an optional extra. |
| X-003 | qa-1 reason "Missing" | The consensus fix deletes a named acceptance check, so the reason is Decision; V2's own advocate conceded it. |
| C-006 | qa-3 grade Medium | Defect in the review's own matrix; correcting it changes no plan text. |
| C-007 | INV-012: upgrade F-6 to Medium | Nothing named rests on the case, the spec does not ask for it, and the behaviour is correct by reading. |
| C-001 grade | Calibrators' Medium | Adjudicated in the table above; the dissent is stated in the verdict. |
| Task 0 | A separate baseline task | The spec has no requirement id for source.md:32, so a new task would have nothing to cover (INV-004); the baseline is a first step inside Task 1. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Verdict format unclear | Re-render from this plan |
| 2 | Medium | F-1 under- or over-graded | Re-grade per the adjudication table; the fix text is unchanged either way |
| 3 | Medium | Wrong install command in the fix | Mark the command unverified (done); plan author confirms |
| 4 to 8 | Low | A finding misworded | Edit that finding only |
| 9 | Low | Provenance map wrong | Re-derive from the merge log |

## Review Status
- [x] Auto-approved (default, non-interactive)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-20
