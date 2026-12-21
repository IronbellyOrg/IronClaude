# Diff Analysis: reviewer-card comparison (second review, plan TASK-WF-workflowSource2-20261220-171408)

## Metadata

- Generated: 2026-12-20T17:35:00Z
- Variants compared: 2 (Variant 1 = reviewer 1, analyzer persona, sonnet class, calibrated C 0.80; Variant 2 = reviewer 2, qa persona, haiku class, calibrated C 0.77)
- Focus: correctness, coverage, deviation-classification
- Total differences found: 13 diff points (structural 2, content 6, contradictions 2, shared assumptions 3) plus 13 unique contributions
- Categories: structural (2), content (6), contradictions (2), unique (13), shared assumptions (3)
- Paths: plan = `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md`; source = its `source.md`; design = `.dev/issues/1479/design.md`; skill = `src/superclaude/skills/sc-release-testing-protocol/`.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Coverage record of the first review's corrections | One sentence: "Eighteen of the 19 listed are fixed ... D-003 is only half fixed" | A per-correction section: D-001 to D-021 each marked covered or incomplete, plus an acceptance-table audit | Low |
| S-002 | Grade vs label columns | Blocking rows labelled HIGH, Medium rows MEDIUM, Notes LOW | Rows 1 and 2 Blocking with HIGH; rows 3 and 4 Blocking with MEDIUM; row 5 Note with LOW | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Task 12 version choice | Row 7 (Medium): the 12-hex version name does not give the 40-hex `--head`; "the version before" is undefined; the G01 clone block has no pass condition | Row 3 (Blocking (Decision)): "the newest staging commit that has" a version lets the proof run on an older commit and still pass, while the source and design require the live staging head | Medium |
| C-002 | Status of D-004 (scripted tiers on the workspace) | Counted fixed | Incomplete: G01 Step 5 (the fixture step for `/tmp/d05`) holds only a `reuse:` line, which `run-test.sh` does not run, so Task 12's G01 Step 8 and Steps 9 to 11 lack their fixtures (row 2, Blocking (Missing)) | High |
| C-003 | Status of D-007 (prove `send`, `--shell`, `exited`) | Counted fixed | Conflicting acceptance: Task 12 wants `LIVE idle` after each `send` and `LIVE exited` for G01 Step 8, whose last `send` is `/exit` (row 4, Blocking (Decision)) | Medium |
| C-004 | Status of D-017 (Tier A and B do not wait for the build) | Row 6 (Medium): `SKILL.md:82` keeps "Before the first `live` row, read the line that ends the build script" (pinned at `test_release_testing_protocol.py:1345-1347`), so group rows still wait in SKILL.md | Covered | Medium |
| C-005 | Fix guidance | Every row names a fix | No row names a fix (calibrator: actionability 0.55) | Low |
| C-006 | Operational risk findings | Rows 8 to 10: the `sessions_open` guard sees only this host's run file on a shared workspace; a header comment can trip the script grep and tests may log under the real home; a left-open handle blocks `ready` | None | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Grade of the Task 12 version finding | Medium (row 7: "undefined", calibrator "partly") | Blocking (Decision) (row 3: a lagging build makes the proof check the wrong commit) | Medium |
| X-002 | How many first-review corrections are fixed | "Eighteen of the 19 listed are fixed" (only D-003 half fixed) | D-004, D-007 and D-008 incomplete, D-003 covered | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V1 | Row 1: Task 4 puts `live-session.sh` after `build-template.sh` in G01's loop, but `test_release_testing_build_template.py:1770` requires the last two entries to be `record.sh`, `build-template.sh` | High |
| U-002 | V1 | Row 2: Task 8's `grep -n 'PERSON...'` matches `PERSONAS.md` at `G01-routing-help.md:28`, so it can never print nothing | High |
| U-003 | V1 | Row 3: `G06-pr-git-closeout.md:5` ("or is a person's step") and `:305` are not in Task 9's edit list, so its grep fails | High |
| U-004 | V1 | Row 4: the `refs/run.md:12` sentence is pinned at `test_release_testing_protocol.py:1048-1051`, not on Task 5's "and only those" delete list | High |
| U-005 | V1 | Row 5: G01 Step 8 needs a SKIP-on-login rule like `G17-session-ccsession.md:207` | Medium |
| U-006 | V1 | Row 6: `SKILL.md:82` still makes live rows wait for the build (see C-004) | Medium |
| U-007 | V1 | Row 8: the `sessions_open` guard is local to one host | Medium |
| U-008 | V1 | Row 9: script header comment vs the `claude -p` grep; test HOME isolation | Low |
| U-009 | V1 | Row 10: INF-003 absent from the plan; a left-open handle blocks `ready` | Low |
| U-010 | V2 | Row 1: `common.sh` `parse_flags` accepts a fixed flag list (`:92-93`) and `refuse` prints `REFUSE` (`:77-80`), so Task 4's reuse instruction cannot give `--workspace`, `--environment`, `--terminal` or `LIVE refuse` | High |
| U-011 | V2 | Row 2: the G01 fixture step is a `reuse:` line `run-test.sh` does not run (see C-002) | High |
| U-012 | V2 | Row 4: `LIVE idle` after every `send` vs `LIVE exited` for G01 Step 8 (see C-003) | Medium |
| U-013 | V2 | Row 5: the coverage matrix omits the positive shape-model instruction of `source.md:1` | Low |

## Shared Assumptions

| # | Assumption | Source Agreement | Impact | Status |
|---|------------|------------------|--------|--------|
| A-001 | [SHARED-ASSUMPTION] The clone block can clone `https://github.com/<R>` on the workspace with no credentials | Both accept Task 6's clone block as workable (V1 counts D-004 fixed; V2 faults only the fixtures) | Low: the repository is public (`gh repo view IronbellyOrg/IronClaude --json visibility` prints `PUBLIC`) | UNSTATED, promoted |
| A-002 | [SHARED-ASSUMPTION] Deleting `G[0-9][0-9]C` from the refusal case at `run-test.sh:101` breaks no test | Both accept Task 1 as written | Low: `tests/skills/test_release_testing_run_test.py:205` asserts only the A5 refusal | UNSTATED, promoted |
| A-003 | [SHARED-ASSUMPTION] A value-less `--shell` flag can be parsed the way the other verbs' flags are | Both read `open --shell` as a normal flag; V2 row 1 faults the flag names only | Medium: `common.sh` `parse_flags` stops with "needs a value" when a flag has no value (`[ $# -ge 2 ] || usage_error "$1 needs a value"`) | UNSTATED, promoted |

## Summary

- Total structural differences: 2
- Total content differences: 6
- Total contradictions: 2
- Total unique contributions: 13
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-002, X-002, U-001, U-002, U-003, U-004, U-010, U-011
- Similarity check: the cards share one topic (C-001) out of 15 distinct findings; well above the 10% threshold, so the debate runs.
