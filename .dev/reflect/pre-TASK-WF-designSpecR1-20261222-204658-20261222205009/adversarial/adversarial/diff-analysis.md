# Diff Analysis: reviewer-card Comparison (reflect Tier 2, UC-1 plan review, second review)

## Metadata
- Generated: 2026-12-22T21:05:00Z
- Variants compared: 2 (Variant A = variant-1-original.md, reviewer 1, analyzer, haiku class; Variant B = variant-2-original.md, reviewer 2, qa, opus class)
- Total differences found: 17 debate points (S 4, C 11, X 4, A 3 promoted shared assumptions are listed separately) plus unique contributions (U)
- Subject of both variants: the regenerated plan `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md` (18 tasks) against `source.md` (the revised design spec) and the merged requirements `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md`. Both variants graded the same 6 Tier 1 findings (F1 to F6) and added their own findings.
- Path aliases: card A writes full paths; card B writes full paths.

## Structural Differences

| # | Area | Variant A | Variant B | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Finding count and ID scheme | 9 findings R1-1..R1-9 | 9 findings R2-1..R2-9 | Low |
| S-002 | Grade mix | all 9 graded Blocking (4 Missing, 5 Decision), none Medium or Note | 3 Blocking (2 Missing, 1 Decision), 4 Medium, 2 Note | Medium |
| S-003 | Top-level sections | persona, model, self-report, findings, t1_findings_verdicts, coverage_audit | same plus `notes_from_reviewer` | Low |
| S-004 | Identity record | self-report "OpenAI ChatGPT", disagrees with the pin claude-gw-tier2 | self-report agrees with the pin claude-gw-tier1a | Low |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | Task 18 converts cited logs, `--range` cannot see uncommitted files (R1-1 / R2-1) | Blocking(Decision); fix: work-tree `--files` check, convert uncited only, owner stop for cited, keep the range check as a separate post-commit check | Blocking(Decision); fix: `--files` over `./artifacts/`, convert uncited, list cited refusals and stop for the owner before the end commit | Low |
| C-002 | Summary publication order (R1-4 / R2-3 part 1) | Blocking(Missing); raw copy durable before the summary is published atomically (requirements FR-011), plus failure-injection tests | part of one Blocking(Missing) finding; summary written to a temp file beside `--out` then `os.replace` (spec write-order step 4) | Medium |
| C-003 | `--keep-first` copies first lines; unknown `--kind` exits 2 (R2-3 parts 2, 3) | not raised | Blocking(Missing) bundled in R2-3 | Medium |
| C-004 | Task 1 stop "would not refuse the raw fixtures" (R2-2) | not raised | Blocking(Missing); the 5,241-line saved prompt copy would fall into the unknown-kind sample | Medium |
| C-005 | Task 8 adds `cleanup.backup` to the allow-list only (R1-2) | Blocking(Decision); `handoff.py:218-219` requires `set(cleanup) == _CLEANUP_KEYS` so the write still refuses with `bad-cleanup` | not raised (B's F3 verdict looks only at the allow-list test) | High |
| C-006 | Saved-prompt summary header lines vs FINAL template comparison (R1-3) | Blocking(Decision); Task 12 only teaches the comparison about elision lines | not raised | Medium |
| C-007 | Capture reuse needs equal execution facts (R1-5) | Blocking(Decision); add same-output/different-exit-code conflict test | not raised | Medium |
| C-008 | Exit zero cannot turn failing/unknown output into pass; incomplete diagnostics kept out of launch-success files (R1-6) | Blocking(Missing) | not raised | Medium |
| C-009 | NFR-001/002 limits (2 s staged, 15 s range, 64 MiB on 50 MB) in no task (R1-7) | Blocking(Missing) | noted in coverage_audit only, no finding | Medium |
| C-010 | `review` and `transcript` summarizer content rules (R1-8) | Blocking(Missing) | not raised | Medium |
| C-011 | Red behavioural test written first, before the kernel (R1-9) | Blocking(Decision); move to start of Task 2 | not raised | Medium |
| C-012 | `range-check.md` written by Tasks 16 and 18 (R2-4) | not raised | Medium; use `range-check-pr.md` | Low |
| C-013 | Whole-package move exemption in the stage-plan check (R2-5) | not raised | Medium, `consumer-unknown` | Low |
| C-014 | Tasks 11-12 assert `vcs stage-plan returns ok` before Task 13 adds the check (R2-6) | not raised | Medium; add `check --files` assertion | Low |
| C-015 | E2 template line and slot counts have no named source (R2-7) | not raised | Medium | Low |
| C-016 | Task 3 CR tests; Task 1 70,000-line fixture wording (R2-8, R2-9) | not raised | Note, Note | Low |
| C-017 | Verdicts on the Tier 1 findings F1 to F6 | F1 agree; F2 Note; F3 Note; F4 Note; F5 Note; F6 not clean | F1 agree; F2 Note; F3 Note; F4 Note; F5 Note; F6 not clean | Low (identical) |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Grade of the publication-order gap (C-002) | Blocking(Missing) as its own finding | Blocking(Missing) only as one third of R2-3; calibrator reads the plan as partly covering it (exclusive publish, orphan recovery, write-nothing on spool failure) | Medium |
| X-002 | Is the `--range` check enough for Task 18 (C-001)? | no; keep it only as a separate post-commit check | no; replace it with `--files` before the commit | Low (compatible fixes) |
| X-003 | Is the red test order (C-011) a defect given requirements S5 says the red test turns green when the guard is wired? | Blocking(Decision): requirements S1 line 309 says written first | not raised | Medium |
| X-004 | Scope of drift: A grades requirement-sweep gaps (C-007 to C-011) Blocking; B lists the NFR gap only as an audit note | Blocking | Note-level audit line | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | A | R1-2 validator closed key set (verifiable at `handoff.py:103,219`) | High |
| U-002 | A | R1-3 saved-prompt header vs FINAL comparison | Medium |
| U-003 | A | R1-5, R1-6, R1-7, R1-8, R1-9 requirement-versus-plan sweep | Medium |
| U-004 | B | R2-2 missing S0 stop condition | Medium |
| U-005 | B | R2-3 `--keep-first`, unknown-kind exit 2, atomic summary swap | Medium |
| U-006 | B | R2-4 to R2-7 cross-task consistency findings | Medium |
| U-007 | B | coverage_audit: CI "advisory for one week" dropped; test file names changed; four matrix mis-mappings | Low |

## Shared Assumptions

| ID | Assumption | Classification | Promoted point |
|----|-----------|----------------|----------------|
| A-001 | The merged requirements bind the plan even where the revised spec does not restate a requirement (spec line 153) | STATED | no |
| A-002 | Neither reviewer ran a command, so every limit, size and runtime claim is source-level only | STATED (both cards say so) | no |
| A-003 | `.dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/review-input-T3-A2.md` is tracked and 5,241 lines | UNSTATED in A, STATED in B | [SHARED-ASSUMPTION] A-003 (L3: guard boundary) |
| A-004 | The plan's Task 18 acceptance has no accepted out clause for cited raw logs | UNSTATED | [SHARED-ASSUMPTION] A-004 (L3: guard condition) |
