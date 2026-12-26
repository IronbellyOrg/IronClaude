# Diff Analysis: reviewer card comparison (review of the second plan for issue 1766, part 07)

## Metadata
- Generated: 2026-12-26T05:45Z
- Variants compared: 2 (variant 1 = reviewer-1-card, persona analyzer; variant 2 = reviewer-2-card, persona qa)
- Total differences found: 15
- Categories: structural (1), content (7), contradictions (2), unique (2), shared assumptions (3)
- Short names: "plan" is `.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md`; "source" is `source.md` beside it. Both cards review that plan against that source and the code. Nobody ran a test.
- Taxonomy level per point (L1 surface, L2 structural, L3 state mechanics) is in the last column of each table.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|---|---|---|---|---|
| S-001 | Card shape | Header, a table of 4 deviations, a separate table "Correctness gaps (advisory)" with 1 row, adherence summary, notes, findings block with 5 ids | A status table and an "In plain words" section the brief did not ask for, a table of 1 deviation with a write-up, adherence summary, a note F2 with a list, verification limits, findings block with 2 ids | Low | L1 |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity | Level |
|---|---|---|---|---|---|
| C-001 | The scaffold check when `.claude` is itself a link | F1, Blocking (Safety): the helper of plan lines 80-98 compares each step only with the spelled path `<root>/.claude`. If `.claude` links to a folder D, `refs` links straight to `D/skills/x` and `README.md` there links outside, both checks pass and the write replaces the entry inside the real `.claude` folder. Fix: also refuse a step under `claude.resolve()`, and add a test case with a linked `.claude`. It adds that all four planned cases pass a build that drops the old check | "Static inspection found no additional defect in the proposed scaffold guard" | High | L3 |
| C-002 | The by-hand run of Task 2 (plan lines 26, 106, 111) | F2, Blocking (Decision): the prefix sets `HOME` to the seeded home with `XDG_CACHE_HOME` unset, and the command after it is `uv run superclaude ...`; that second `uv` creates `<seeded home>/.cache/uv`, so "the same listings before and after" for the seeded home cannot hold. Fix: call `superclaude` directly after the prefix, or set `UV_CACHE_DIR`. Not run | Not raised; F2 of this card lists the seeded-home recipe only as a line the coverage record omits | Medium | L2 |
| C-003 | The advice words of the new agent and template note | F3, Blocking (Missing): no test or criterion checks "run with --force or `superclaude update`" and "saved as <name>.bak.<time> first" for agents and templates; a note with only the header and the names passes. Fix: two more assertions where a note is expected | "no additional defect in ... exact warning-name assertions" (names only) | Medium | L2 |
| C-004 | Wording of the Goal and the changelog bullet (plan lines 15, 161) | F4, Medium: they say any way to a scaffold file through `.claude/` is refused, but a scaffold file that is itself a link passing through `.claude/` and ending outside is not refused (the helper walks `target.parent`). Nothing is written into `.claude/`. Narrow the sentence or pass `target` | Not raised | Low | L1 |
| C-005 | The `fresh` mark on the reuse path (plan line 123) | F5 (advisory gap): when the receipt was complete and the links move back to an older listed folder (a rollback of the pinned version after an upgrade), `fresh` stays false, so the cleanup removes the newer folder in the same run; the download path would keep it one more run. The plan follows source line 147 word for word. Setting `fresh` true whenever a link actually moves would close it | "no additional defect in ... freshness handling" | Medium | L3 |
| C-006 | The dependents run of Task 4 (plan line 149) | Notes only: "the dependent test files passing are unverified" | F1, Blocking (Safety): `tests/cli/test_install_failures.py:117-150` runs the real installer against a temporary home and fakes only the codegraph step; user setup goes on to the plugin and browser steps (`install_user_setup.py:706-717`), and with `npx` on the search path and no browser in the fresh home it starts a real browser download (`:618-643`, `:681-686`). The plan's prefix does not prevent it; source line 62 says no test uses the network. Fix: prevent external user-setup actions in that run | High | L2 |
| C-007 | The coverage record | Not raised | F2, Note: `artifacts/reflect-1/artifacts/inferred-requirements.md` omits several requirement-bearing clauses of source lines 69-82, 109 and 131-143; the plan itself carries them | Low | L1 |

## Contradictions

| # | Point of conflict | Variant 1 position | Variant 2 position | Impact | Level |
|---|---|---|---|---|---|
| X-001 | Is the proposed scaffold guard free of defects? | No: F1 ("still writes into `.claude/` when `.claude` is itself a link") | Yes: "Static inspection found no additional defect in the proposed scaffold guard" | High | L3 |
| X-002 | Is the freshness handling of the reuse path free of defects? | No: correctness gap 1 ("cleanup removes the newer folder at once") | Yes: "no additional defect in ... freshness handling" | Medium | L3 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | All four planned scaffold cases pass a build that drops the old check `_is_protected_context_path` altogether; a case with a linked `.claude` would also pin that check | Medium |
| U-002 | 2 | The read-only-folder test's own assertions cannot see network activity, so it passes whether or not a download ran | Medium |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | Both cards accept the plan's command prefix (plan line 26) as what protects every test run, and argue only about what it does not cover (C-002, C-006) | The prefix is actually applied to every pytest command a task names, although "the criteria below leave this prefix out" | UNSTATED | Yes |
| A-002 | Both cards count the repairs prescribed by the source's last section (source lines 107-161) as correct when the plan carries them word for word | A repair the first review prescribed is right because it is in the source (C-005 shows one that the plan follows word for word and that has a gap) | UNSTATED | Yes |
| A-003 | Both cards accept "No test uses the network" for the three delivery test files on the strength of the fixture `box` (plan line 27) | The guard against downloads that `box` gives in `tests/cli/test_install_codegraph.py` also holds for the other test files the plan runs (state shared through the environment: `HOME`, the search path, cache folders) | UNSTATED | Yes |

Extra points handed to the debate by the blind calibration of the first-pass card (not from either card; advocates may use them, they are not diff points):
- E-1: the 40-link loop limit of the helper has no test, and plan line 104 speaks only of Python 3.10 to 3.12.
- E-2: the helper's path comparison is case-sensitive; on a case-insensitive disk a link spelled `.Claude/...` would likely pass both checks. Not verified.
- E-3: the by-hand listings of plan lines 106 and 111 compare paths, not file contents.
- E-4: the first-pass card's sentence "Neither file names HOME or Path.home today" is false (`tests/cli/test_install_keep.py:569` replaces `Path.home` in one test).

## Summary
- Total structural differences: 1
- Total content differences: 7
- Total contradictions: 2
- Total unique contributions: 2
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Diff points for convergence: 13 (S-001, C-001 to C-007, X-001, X-002, A-001 to A-003). By level: L1 3 (S-001, C-004, C-007), L2 4 (C-002, C-003, C-006, A-001), L3 6 (C-001, C-005, X-001, X-002, A-002, A-003).
- Highest-severity items: C-001, C-006, X-001
