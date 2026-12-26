# Merge Execution Log

## Metadata
- Base: Variant 3 (reviewer 3, refactorer, model class opus)
- Executor: merge-executor agent
- Changes applied: 10 of 10
- Status: success
- Timestamp: 2026-12-25

## Changes Applied

All provenance tags are YAML comments in `../merged-reviewer-verdict.md`. "Validation" below means a check by reading; no YAML parser was run.

### Change 1: Explicit overall verdict
- **Status**: Applied
- **Source**: Variant 2, top-level `verdict` line (layout only); value from `debate-transcript.md` point C-002
- **Target**: Base, new lines before `per_task_verdicts`
- **Before**: No overall verdict.
- **After**: `verdict: PASS (with notes)`, `blocking_findings: 0`.
- **Provenance tag**: `# Source: Variant 2, top-level verdict line (layout only) -> verdict, Change #1, ...`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 2: T1 verdict replaced and regraded
- **Status**: Applied
- **Source**: Variant 2, `per_task_verdicts.T1`, `deviations[0]`, `findings.F1`
- **Target**: Base, `per_task_verdicts.T1` (replace), `findings` and `deviations` (append)
- **Before**: T1 success, deviation class none.
- **After**: T1 success, class drift, `class_agreement: "2 of 3"`, both readings, audited by variant-2; finding M-5 (Medium, was "Blocking (Missing)"); deviation DEV-2.
- **Provenance tag**: `# Source: Variant 2, per_task_verdicts.T1 + deviations[0] + findings.F1 -> ..., Change #2, Disposition: merged-from-multiple`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 3: T2 and T3 verdicts replaced; verification review added
- **Status**: Applied
- **Source**: Variant 2, `per_task_verdicts.T2`, `.T3`, `verification_review`
- **Target**: Base, `per_task_verdicts.T2`, `.T3` (replace); new `verification_review`
- **Before**: T2 and T3 success/none from spot checks; no verification review.
- **After**: Same status and class, audited by variant-2; verification review with fail-first counts 217, 52, 11 and 5271 passing tests.
- **Provenance tag**: `# Source: Variant 2, per_task_verdicts.T2 -> ..., Change #3, ...`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: T4, T5, T6 verdicts replaced
- **Status**: Applied
- **Source**: Variant 1, `per_task_verdicts.T4` to `.T6`, `deviations[1]`, `deviations[2]`, `checked.acceptance`
- **Target**: Base, `per_task_verdicts.T4` to `.T6` (replace); `deviations` (append)
- **Before**: T4, T5, T6 success/none.
- **After**: T4 success/none, T5 success/necessary, T6 success/none, audited by variant-1; deviations DEV-3 and DEV-4.
- **Provenance tag**: `# Source: Variant 1, per_task_verdicts.T5 + checked.acceptance.T5 -> ..., Change #4, ...`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 5: Who audited each task
- **Status**: Applied
- **Source**: debate S-002 / X-003, Round 2
- **Target**: every `per_task_verdicts` entry; new `not_audited_by`
- **Before**: No auditor recorded.
- **After**: `audited_by` on T1 to T7 (T7 stays the base's own verdict); not audited: variant-1 T1, T2, T3, T7; variant-2 T4 to T7; variant-3 T1 to T6.
- **Provenance tag**: `# Source: Variant N, ... -> not_audited_by.variant-N, Change #5, ...`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions: see the re-scan below (one wording overlap)

### Change 6: Findings regraded and extended
- **Status**: Applied
- **Source**: Variant 3 F1 to F9; Variant 1 F1 to F4; debate Round 2
- **Target**: Base, `findings` (restructure); new `withdrawn`
- **Before**: Nine findings (F1 to F5 Medium, F6 to F9 Note).
- **After**: 13 findings, 5 Medium then 8 Notes: M-1 to M-4 = Variant 3 F1 to F4; M-5 = Variant 2 F1; M-6 to M-9 = Variant 3 F5 to F8 (F5 regraded Note); M-10 to M-13 = Variant 1 F1 to F4 (F2 qualified in M-11). Variant 3 F9 moved to `withdrawn`. Finding ids in the T7 note and in the first no-defect check were renumbered to match.
- **Provenance tag**: `# Source: Variant N, findings Fk -> findings M-n, Change #6, ...`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: Hard-limit and time-limit reasoning
- **Status**: Applied
- **Source**: Variant 1, `checked.launch_guard_hard_limit`, `.launch_guard_time_limit`, `.worktree_guard_hard_limit`; `invariant-probe.md` INV-003, INV-004, INV-006, INV-010
- **Target**: new `hard_limit` block, before `checks_with_no_defect`
- **Before**: Block did not exist.
- **After**: Conclusion, Variant 1's three texts, three qualifications, the figures.
- **Provenance tag**: `# Source: Variant 1, checked.launch_guard_hard_limit -> hard_limit..., Change #7, ...`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 8: Invariant-probe warnings
- **Status**: Applied
- **Source**: `invariant-probe.md` INV-003, INV-004, INV-009, INV-006, INV-007
- **Target**: new `invariant_warnings` block
- **Before**: Block did not exist.
- **After**: Three MEDIUM and two LOW unaddressed items, text as in the probe.
- **Provenance tag**: `# Source: invariant-probe.md INV-00n -> invariant_warnings, Change #8, ...`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 9: Union of deviations, grounding gaps, inferred claims
- **Status**: Applied
- **Source**: Variant 1 and Variant 2 `grounding_gaps`, `inferred_claims`; Variant 1 `deviations[0]`
- **Target**: Base, `grounding_gaps`, `inferred_claims` (append), DEV-1
- **Before**: Four grounding gaps, two inferred claims, DEV-1 without agreement.
- **After**: Eight grounding gaps, four inferred claims, DEV-1 `agreed_by: [variant-1, variant-3]`.
- **Provenance tag**: `# Source: Variant N, grounding_gaps[k] -> grounding_gaps, Change #9, ...`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions: see the re-scan below

### Change 10: Debate result and calibrations
- **Status**: Applied
- **Source**: `debate-transcript.md` Convergence Assessment; the three `calibration` blocks
- **Target**: new `debate` and `calibration` blocks at the end
- **Before**: Base calibration only, as a trailing block.
- **After**: Convergence 0.96, "23 of 24", CONVERGED, unresolved X-001 (class only); calibrated 0.80 / 0.76 / 0.83, self 0.9 / 0.91 / 0.87. Per-finding values sit on each finding and on the withdrawn entry.
- **Provenance tag**: `# Source: debate-transcript.md, Convergence Assessment -> debate, Change #10, ...`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: ✅ three provenance comment lines, one heading, one fenced yaml block.
- Section ordering: ✅ the 15 top-level keys are in the order requested: verdict, blocking_findings, per_task_verdicts, deviations, findings, withdrawn, hard_limit, invariant_warnings, verification_review, checks_with_no_defect, not_audited_by, grounding_gaps, inferred_claims, debate, calibration.
- Document flow: ✅ findings are Medium first, then Notes.
- YAML: checked by reading only (long strings are folded block scalars; strings with `: ` or a leading backtick are quoted or folded). Not parsed by a program.

### Internal References
- Total references: 11 (finding, deviation, probe and debate-point ids inside the yaml data)
- Resolved: 11 (9 inside the merged file; INV-011 in `invariant-probe.md` and X-001 in `debate-transcript.md`)
- Broken: 0
- Source file and line citations were copied from the named inputs. They were not re-read against the repository.

### Contradiction Re-Scan
- New contradictions introduced: 0 real, 1 apparent.
- Apparent: the preserved Variant 2 grounding gap says "Implementation and documentation tasks T4 through T7 were not independently audited", while the merged file records T4 to T6 as audited by variant-1 and T7 by variant-3. The sentence is true of Variant 2 only. The plan orders a union, so the wording was not changed; only the yaml comment above it says it is about Variant 2's own slice. A program that reads the parsed yaml will not see that comment.
- The grounding gaps that say "I ran nothing" or "I did not read line 892" are likewise per card.

### Threshold Preservation Check
| Plan row | Value | Found in merged file | Result |
|---|---|---|---|
| Variant 3 F1 | 3.792 s against 3.5 s | M-1, INV-009 | ✅ preserved-exact |
| Variants 1, 3 | 680 commands, 2040 runs, 378 changed, 0 newly allowed | checks_with_no_defect; T5 (compared=2040); qualification 1360 | ✅ preserved-exact, qualified |
| Variant 2 | 217, 52, 11; 5271 passing | verification_review | ✅ preserved-exact |
| Variant 1 | 5081 (T4), 5066 (T5 coordinator run) | T4; T5 and DEV-3 | ✅ preserved-exact |
| Variant 1 | 65,536 bytes; about 7,200; 12,000; 3 second limit; 3,000; plus 7,279 | hard_limit | ✅ preserved-exact |
| Calibration blocks | 0.80 / 0.76 / 0.83 and per-finding values | calibration; findings; withdrawn | ✅ preserved-exact |
| Cards | self_confidence 0.9, 0.91, 0.87 | calibration | ✅ preserved-exact |

### Dropped-Anchor Audit
- Anchors in the plan's "Concrete anchors preserved" lists (Changes 2, 3, 4, 6, 7): all found. Changes 1, 5, 8, 9, 10 list none or only the values checked above.
- Base evidence that left the file because the plan replaces the base's T1 to T6 verdicts:
  - T1: `tests/hooks/test_launch_level_guard.py:163-184`; `tests/hooks/test_launch_level_guard_worker.py:716-808` (line 5118 is kept in the concession note)
  - T2: range `tests/hooks/test_require_orca_worktree_agent.py:210-273`; "BLOCK_MESSAGE at 32-39 is not in the diff"
  - T3: `diff.patch:291-303 and 595-648` (pins at 7, old stamp 6 added, new case wrong-version-line-six)
  - T4: `diff.patch:178-225` (only the five planned lines)
  - T5: `artifacts/t5-compare.log:311-312` and line 382 (line 383 is kept)
  - T6: "read at 1169-1170" (1170 is kept); "no GUARD_VERSION_LINE in plugins/**/*.py"
- Not carried because the requested key list has no place for them: each card's header (reviewer, persona, model class, models), Variant 1's `result` line, Variant 2's `grounding_root`, `diff_scope`, and its F1 `severity` and `affected_action`; verdict entries of Variants 1 and 2 for tasks they did not audit.
- Variant 2's `adherence_summary` counts are kept in the comment above T1.

### Departures From the Plan or Template
- Entries that come from the probe or the debate record name that file in `# Source:` instead of "Variant N".
- Unchanged base entries in `checks_with_no_defect`, `grounding_gaps` and `inferred_claims` are tagged "base content" without a change number.
- Deviation ids DEV-2 to DEV-4 continue the base's numbering; Variant 1's `signals` and `evidence` keys were renamed to the base's `signals_matched` and `evidence_reread`.
- The plan's overview says "the three replaced task verdicts in Changes 2 to 4"; those changes replace six (T1 to T6). The changes themselves were followed.

## Summary

- Total changes planned: 10
- Successfully applied: 10
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS (checked by reading; YAML not parsed by a program)
