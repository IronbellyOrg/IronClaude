# Diff Analysis: reviewer-card comparison (UC-1 plan review of issue 1209)

Short names: V1 is `variant-1-original.md` (reviewer 1, persona analyzer, sonnet slot). V2 is `variant-2-original.md` (reviewer 2, persona qa, haiku slot). PLAN is `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/TASK-WF-designSpec-20261211-162040.md`. SPEC is `.dev/tasks/to-do/TASK-WF-designSpec-20261211-162040/source.md`. Finding ids F1 to F6 exist in both variants and name different findings; they are written V1-F1 and V2-F1 below.

## Metadata

- Generated: 2026-12-11
- Variants compared: 2
- Total differences found: 29
- Categories: structural (4), content (10), contradictions (3), unique (8), shared assumptions (4)

## Structural Differences

| # | Area | V1 | V2 | Severity | Taxonomy level |
|---|------|----|----|----------|----------------|
| S-001 | Layout | Prose analysis, then bold per-finding paragraphs with bullet evidence | Verdict line, deviation table (location, divergence, evidence, severity), supporting checks | Low | L1 |
| S-002 | Opening line | One summary sentence, no verdict word | `Verdict: FAIL` header and a persona and scope block | Low | L1 |
| S-003 | Findings block | Six findings, refs hold REQ ids only | Six findings, refs hold REQ ids and inferred-row ids (`INF-060`) | Low | L1 |
| S-004 | Severity labelling | Prose, blocking flag and findings block agree: 3 blocking MAJOR, 1 non-blocking MAJOR, 2 MINOR | Table says HIGH or MEDIUM for each row and says "Blocking" for all six; the block says MAJOR and blocking true for all six | Medium | L2 |

## Content Differences

| # | Topic | V1 approach | V2 approach | Severity |
|---|-------|-------------|-------------|----------|
| C-001 | Plugin mirror, Tasks 5, 11, 13 | V1-F1: `make build-plugin` writes only to `dist/` (build script lines 16-17), so Task 5's `cmp` check, Task 11's byte-copy test and Task 13's pytest cannot pass; the byte-copy test compares the whole skill tree; the design repeats the error | V2-F2: the last plugin build (Task 5) precedes Task 13's `PROVENANCE.md` edit, so the byte-copy test fails; assumes the build step regenerates the copies | High |
| C-002 | Tasks 8 and 9 against Task 10 | V1-F2: Task 2 adds `worker-release` to `settle.sh`; `test_settle_script_source_scan` (line 1438) and `NEVER_IN_A_SCRIPT` (lines 4137-4158) then fail; Task 10 changes them after Tasks 8 and 9 | V2-F5: same ordering defect; adds that Task 10 depends on Task 9; does not name the two tests | Low |
| C-003 | Never-a-worker sentence (Task 10 pin) | V1-F3: Task 10 pins it in skill and command; `SKILL.md` has none and Task 4 adds none | not raised | Medium |
| C-004 | Gate 6, TASK line without `dispatch=` | V1-F4: DD-5 says only `completed` passes; the gate table says "or none"; the plan says "other than completed"; a missing value could pass an irreversible release; graded non-blocking | not raised | Medium |
| C-005 | "No send ever targets a released terminal" (SPEC:329) | not raised | V2-F1: the plan has no task, acceptance line or test for it; graded blocking | Medium |
| C-006 | `make lint` in the final checks (SPEC:423) | not raised | V2-F3: absent from Task 13's checks; MEDIUM in the table, blocking in the block | Low |
| C-007 | O9 pin `/sc:closeout itself ends` (Task 12) against O9 text with a backtick (Task 6) | not raised | V2-F4: the checker uses literal substring tests, so the pin cannot match; graded blocking | High |
| C-008 | Recheck of issues 869 and 881 before the final push (SPEC:426) | not raised | V2-F6: only a pre-edit reread is in the plan; MEDIUM in the table, blocking in the block | Low |
| C-009 | Follow-up OI-10 in Task 14 | V1-F5: SPEC:406 names it, Task 14 omits it; MINOR | not raised | Low |
| C-010 | Constraint against Task 14's output path | V1-F6: Constraints line 19 says edit only under `src/superclaude/`, `tests/`, `docs/`; Task 14 writes `./artifacts/pr-notes.md`; MINOR | not raised | Low |

## Contradictions

| # | Point of Conflict | V1 position | V2 position | Impact |
|---|-------------------|-------------|-------------|--------|
| X-001 | What `make build-plugin` does | It builds into `dist/plugins/superclaude` and never writes `plugins/superclaude`, so the plan's mirror step cannot work at all | It regenerates the plugin copies; the defect is only that the last run precedes the `PROVENANCE.md` edit | High |
| X-002 | Gate 6 and a plan that omits "(or none)" | A real gap that can let an irreversible release proceed | No finding; V2 reports other gate-adjacent plan problems but not this one | Medium |
| X-003 | Severity of V2's own rows F3 and F6 (intra-variant) | not applicable | The table calls them MEDIUM; the findings block calls them MAJOR and blocking true | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V1 | Root cause of the plugin defect: the build script reads `plugins/` and writes `dist/` (C-001) | High |
| U-002 | V1 | Names the two existing tests that fail after Task 2 (C-002) | Medium |
| U-003 | V1 | Task 10's never-a-worker pin has no sentence to pin in `SKILL.md` (C-003) | High |
| U-004 | V1 | Gate 6 wording gap for a missing `dispatch=` value (C-004) | Medium |
| U-005 | V2 | Literal-substring failure of the O9 pin through a backtick (C-007) | High |
| U-006 | V2 | Missing "no send targets a released terminal" requirement (C-005) | Medium |
| U-007 | V2 | Missing `make lint` check (C-006) | Low |
| U-008 | V2 | Missing recheck of issues 869 and 881 before the push (C-008) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|-------|------------|------------------|----------------|--------|--------|
| A-001 | A task's acceptance check ("pytest passes") binds at the point of that task, not only at the end of the plan | C-001, C-002 (both variants judge acceptance checks task by task) | UNSTATED | Decides whether C-002 is a defect or an ordering convenience | Promoted |
| A-002 | Any line of the design that the plan does not carry is a plan defect, even when the design marks it advisory (SPEC:426) or leaves it to the owner (OI-1, SPEC:329) | C-005, C-006, C-008, C-009 | UNSTATED | Decides the grade of C-005, C-006, C-008, C-009 | Promoted |
| A-003 | The plan, the design and the cited tests were not edited between the snapshot (16:27) and the reviewers' reads | all citations | UNSTATED | If false, line citations drift | Promoted |
| A-004 | When a defect originates in the design (V2-F4, V1-F1) the plan reviewer should report it as a plan defect | C-001, C-007 (V2 says so for F4; V1 says so for F1) | STATED | Affects where the repair is made (plan copy only, since the design is a read-only source) | Not promoted |

## Summary

- Total structural differences: 4
- Total content differences: 10
- Total contradictions: 3
- Total unique contributions: 8
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-007, X-001
- Total diff points for convergence: S 4 + C 10 + X 3 + A 3 promoted = 20 (A-004 is stated, not promoted)
