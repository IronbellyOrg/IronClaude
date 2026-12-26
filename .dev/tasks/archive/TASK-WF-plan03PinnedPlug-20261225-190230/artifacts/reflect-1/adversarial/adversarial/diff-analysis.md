# Diff Analysis: reviewer card comparison (plan review for sub-issue 1801)

## Metadata

- Generated: 2026-12-25T19:32:00Z
- Variants compared: 2 (Variant 1 = reviewer-1-card, persona analyzer; Variant 2 = reviewer-2-card, persona qa)
- Total differences found: 13
- Categories: structural (2), content (3), contradictions (2), unique (5), shared assumptions (1)
- Focus: correctness, coverage, deviation-classification
- Subject of both cards: the plan `TASK-WF-plan03PinnedPlug-20261225-190230.md` reviewed against `source.md` (both in the package folder two levels above `artifacts/reflect-1/`)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Overall verdict | No verdict line; the header says "5 (2 blocking)" | States "Verdict: FAIL" and "4 blocking findings and 1 minor" | Medium | L2 |
| S-002 | Labels and presentation | The table says HIGH, MEDIUM and LOW while the text of rows 4 and 5 says "Medium"; row 1 is labelled Regression but the summary counts 0 regressions; a Fixes list is given | Every finding is labelled Drift and MEDIUM in the table while four say "Blocking" in the text and MAJOR in the block; no fix is stated for any finding | Low | L1 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|-------|--------------------|--------------------|----------|-------|
| C-001 | Source acceptance check 4, a fresh install on a throwaway workspace (source line 66; plan lines 34 and 169) | F3: nobody is assigned the check; MAJOR, not blocking; says the plan does state that it was not run and that the source forbids running it on this machine | F1: no task performs the check; Blocking (Missing); the disclosure and the settings-only trial "replace" it | High | L2 |
| C-002 | Environment isolation before import, a guard rule (source line 83; plan lines 23, 63, 169) | Not raised | F4: no task sets a temporary HOME and the other path overrides before the code is imported; Blocking (Missing); "does not claim that a real-home write has already occurred" | High | L3 |
| C-003 | Review method | Reads the changed code, the existing tests the change breaks, each stated check, the two-implementation comparison of the Orca probe, and documents outside the plan's file list | Matches all eight tasks, four acceptance checks, the required tests and the 42 coverage rows to plan text, then looks for source clauses with no task | Medium | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is the unassigned throwaway-workspace check blocking? | F3: blocking false | F1: blocking true ("Blocking (Missing)") | High (L2) |
| X-002 | How much of the Task 3 test filter is unpassable? | F2: the word `pin` selects `test_playwright_installer_is_version_pinned`, which fails until Task 5 | F2: the same, and also "the deferred notice test through unpinned", presented as part of the defect although plan line 105 excepts that test | Medium (L2) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | F4: "already installed" needs the recorded commit to equal the pin (`install_user_setup.py:462-469`); unknown for a subfolder plugin; the workspace check should run the installer twice | Medium |
| U-002 | 1 | F5: after Task 6, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2075` and `docs/designs/issue-watcher.md:106` still say the Orca check raises on odd output | Low |
| U-003 | 1 | The concrete fix for the broken opt-out test: also switch off `understand-anything@ironclaude` at test lines 307-311 | High |
| U-004 | 2 | F4: pre-import isolation is not delivered by any task | Medium |
| U-005 | 2 | F5: the review's own requirement table omits three ordering rules (source lines 94 and 108-112) | Low |

Both cards share two findings, which are not differences: the existing opt-out test that the new pinned plugin breaks (Variant 1 F1, Variant 2 F3, both blocking) and the test filter word `pin` (Variant 1 F2, Variant 2 F2, both blocking).

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | [SHARED-ASSUMPTION] In the home the opt-out test reuses (case 0: only `ponytail@ponytail` set to false), `apply_settings_defaults` leaves the new key `understand-anything@ironclaude` as `true`, and no step between that call and `install_plugins` switches it off, so the state "one pinned plugin still on" holds and the catalogue folder is written (`install_user_setup.py:474-478`) | Both cards predict that test line 323 fails after Task 3 (Variant 1 F1, Variant 2 F3) | Decides whether the finding both cards grade blocking is true: the prediction comes from reading the code, not from a run (L3: it is a claim about state carried between two calls) | UNSTATED, promoted |

Not promoted (STATED): both cards say nothing was run and that the predicted failures follow from reading (Variant 1: "I ran no tests or code; the failures in rows 1 and 2 come from reading the code"; Variant 2: "The predicted test failures above follow from the read source, not an observed test run").

## Summary

- Total structural differences: 2
- Total content differences: 3
- Total contradictions: 2
- Total unique contributions: 5
- Total shared assumptions surfaced: 1 (UNSTATED: 1, STATED: 1 not promoted, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, X-001
- Points counted for convergence (S, C, X, A): 8. Taxonomy: L1 = S-002; L2 = S-001, C-001, C-003, X-001, X-002; L3 = C-002, A-001.
- Similarity check: the cards share two findings out of eight distinct ones, far above the 10% difference floor, so the debate runs.
