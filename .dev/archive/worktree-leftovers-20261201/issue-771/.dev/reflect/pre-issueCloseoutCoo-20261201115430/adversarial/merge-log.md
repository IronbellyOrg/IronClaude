# Merge Log

## Metadata
- Pipeline: /sc:adversarial Mode A, Step 5 (merge execution)
- Base: variant-3-original.md (reviewer 3, refactorer/opus)
- Plan: refactor-plan.md (auto-approved 2026-12-01T12:55:00Z)
- Other inputs: variant-1-original.md, variant-2-original.md, rounds/r25-faultfinder.md
- Output: merged-verdict.yaml (this folder)
- Executor: merge-executor
- Date: 2026-12-01

## Changes Applied

### Change 1: Build merged-verdict.yaml from the base and the debate result
- **Status**: Applied
- **Source**: base findings R3-1 to R3-9; V2 R2-1 to R2-7; V1 A-1 to A-8; T1 F-1 to F-6 (context); rounds/r25-faultfinder.md (INV-001 to INV-016)
- **Target**: merged-verdict.yaml (new file)
- **Before**: base variant-3 was a reviewer card with 9 findings (R3-1 Blocking, R3-2 to R3-4 Medium, R3-5 to R3-9 Note); no merged verdict existed.
- **After**: merged-verdict.yaml with the plan's header fields (merge_method adversarial, verdict FAIL, convergence_score 1.0, base_variant, three source_cards), 24 findings in plan order (M-B1 to M-B6, M-M1 to M-M9, M-N1 to M-N9), finding_counts {blocking: 6, medium: 9, note: 9}, and 7 discarded entries with refuting quotes.
- **Provenance tag**: first line of the file, "# provenance: produced by /sc:adversarial (Mode A); base variant-3 (reviewer 3, refactorer/opus); merged per refactor-plan.md Change 1"; each finding carries source_ids and raised_by from the plan.
- **Transcription rules followed**:
  - Ids, grades, blocking types, source ids, evidence lines, recommendations and raised-by values are taken from the plan; path abbreviations (plan, spec, contract, lp, cmd, guide) are expanded to repo-relative paths per the plan's legend.
  - Claim and consequence text is taken from the source cards or the probe entry, shortened and corrected to match the plan's short claim (for example M-M2 drops R2-3's "every invocation" breadth; M-N2 drops A-5's refuted consequence; M-M6 and M-M7 carry the corrected counts 90/91 lines and 492/499 words).
  - M-B4: blocking_type Decision, document_to_change "SPEC then PLAN"; the claim states that the spec (source.md D1 step 1 and section 4 first bullet) is at fault, that the plan copies it faithfully, and lists the five fix parts and the owner question (does D1 wait for amendment A5, or does the spec name a number source).
  - M-B5 document_to_change is "SPEC then PLAN" (plan: SPEC D4 step 1, then PLAN Tasks 1, 6, 7); the other Blocking rows are PLAN.
  - Reviewer severity labels (HIGH/MEDIUM/LOW) are not carried; grade is Blocking/Medium/Note as the plan says.
  - The plan's Note table has no recommendation column; the Note rows' recommendation text comes from the source cards (optional or "none needed" wording), not from new content.
  - Raised-by nuance from the plan ("+ all after debate", "accepted by V1, V2, V3", "all graded Medium", "V2 refuted the permission reading", "V2, V3 checks_run agree") is kept as qualified list entries.
- **Validation**: Pass (see below).

## Post-Merge Validation
- **YAML parses**: Pass. `uv run --no-project python -c "import yaml,sys; yaml.safe_load(open(sys.argv[1]))" merged-verdict.yaml` exited 0.
- **24 findings present**: Pass. Ids in order M-B1..M-B6, M-M1..M-M9, M-N1..M-N9.
- **Counts match**: Pass. Grades counted from the findings (Blocking 6, Medium 9, Note 9) equal finding_counts and the plan.
- **Blocking fields**: Pass. Every Blocking row has blocking_type, document_to_change and affected_action; no Medium or Note row has them.
- **Discarded entries**: 7, matching the plan's list.
- **ASCII only**: Pass. 0 non-ASCII bytes; no em or en dash.
- **Spot checks of refuting quotes on disk**: worktrees.md:55, plan:71, WORKER-CONTRACT.md:356 and :359, docs/user-guide/commands.md:674 and test_how_we_work_worktree_policy.py:212 were read this step and match the quoted text.
- **No new contradiction**: Pass. Merged rows do not contradict each other: M-M4 records the no-grant-row residual that M-B4 relies on, the discarded A-2 sub-case is not used in M-B4, and the consensus notes (C-002, C-005, C-006, C-007, C-010 kept below Blocking; INV-012 folded into M-B4) are reflected in the grades.

## Summary
- Planned changes: 1. Applied: 1. Failed: 0. Skipped: 0.
- Merged verdict: FAIL with 6 Blocking, 9 Medium, 9 Note findings and 7 discarded claims.
- Structural integrity: valid YAML, required fields present, counts consistent.
- No issue needs escalation to the orchestrator.
