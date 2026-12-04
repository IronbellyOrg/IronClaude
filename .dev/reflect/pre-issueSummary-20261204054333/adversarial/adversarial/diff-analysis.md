# Diff Analysis: reviewer-card Comparison

## Metadata
- Generated: 2026-12-04
- Variants compared: 2 (variant-1 = reviewer 1, analyzer, opus alias; variant-2 = reviewer 2, qa, haiku alias)
- Subject under review: plan `TASK-WF-issueSummary-20261204-053833.md` against `source.md`
- Total differences found: 17
- Categories: structural (2), content (7), contradictions (3), unique (4), shared assumptions (3)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Finding count and mix | 9 findings: 3 Blocking, 2 Medium, 4 Note | 3 findings: 1 Blocking (Missing), 2 Blocking (Decision), 0 Medium, 0 Note | Medium |
| S-002 | Card fields | Has an `inferred` flag per finding and cites line ranges | Has `inferred` per finding; cites single lines; adds a repeated deviation table (not kept in the saved card) | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Feature PR submission missing from plan (A1 / Q1) | Blocking (Missing): no task opens the feature PR; suggests a final task or an explicit hand-off line | Blocking (Missing): same gap, and adds that the coverage matrix omitted the source sentence | Low (same conclusion, different framing) |
| C-002 | Staging rule contradiction in Task 13 (A5 / Q3) | Medium: rewording to also stage `.dev/tasks/` | Blocking (Decision): staging action and scope check change | Medium (same defect, different grade) |
| C-003 | Live run loads which copy of the command and protocol (A2) | Blocking (Missing): installed copies still say default 2 and cap 5; Task 14 needs a load check | Not raised | High |
| C-004 | Task 14 success check can pass with three repair rounds (A3) | Blocking (Decision): require `round_counter == 4` and four `fix` push records | Not raised | High |
| C-005 | Tasks 10 and 11 claim their six-round tests fail if the cap stays 5 (Q2) | Not raised | Blocking (Decision): the round gate in fsm.py reads `config.max_rounds`, not the cap, so the claim is false | High |
| C-006 | Fixture hint in Task 10 (A4) | Medium: `round-sequence-residual-x3.json` has 3 cycles and cannot reach four halts | Not raised | Medium |
| C-007 | Minor wording and citation items (A6 to A9) | Four Notes | Not raised | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Grade of the Task 13 staging defect | Medium (A5) | Blocking (Decision) (Q3) | Medium |
| X-002 | Whether the coverage matrix covered the source sentence on direct implementation then PR submission | T1 card and reviewer 1 treat all 20 inferred rows as covering the spec; reviewer 1 still raises the missing task | Reviewer 2: the extraction omitted that sentence, so the matrix has no row for it (source.md:11 holds it; no INF row quotes it) | Medium |
| X-003 | Whether Tasks 10 and 11 acceptance statements about cap sensitivity are sound | Reviewer 1 read these tasks and the FSM and raised no finding about them | Reviewer 2: false claim (fsm.py:1136 gates on `config.max_rounds`) | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | A2 (stale installed copies decide what a live run loads) | High |
| U-002 | 1 | A3 (push_count counts CI pushes, so the success check is too weak) | High |
| U-003 | 1 | A4 (fixture hint reaches no halt under default 4) | Medium |
| U-004 | 2 | Q2 (explicit-config execution tests cannot detect the hard-cap constant) | High |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The feature PR submission belongs inside this plan, rather than being the launch-level step after the plan (`/sc:implement`, commit, push, `/sc:pr-submit`) that the launch prompt and the plan boundary already assign to the person or coordinator running the issue | C-001 (both blocking, same conclusion) | High: decides whether C-001 is a plan defect or an out-of-scope request | UNSTATED |
| A-002 | The plan will be executed through `/sc:implement` in this worktree with the session's loaded primitives being the installed copies (precedence of installed over project copies for skills) | C-003 (variant 1 states it as inferred; variant 2 silent) | Medium | UNSTATED |
| A-003 | CLAUDE.md rules bind the text of a generated plan (staging of `.dev/tasks`) | C-002 (both cite CLAUDE.md:37) | Low | STATED |

## Summary
- Total structural differences: 2
- Total content differences: 7
- Total contradictions: 3
- Total unique contributions: 4
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-003, C-004, C-005, X-003, U-001, U-002, U-004, A-001
