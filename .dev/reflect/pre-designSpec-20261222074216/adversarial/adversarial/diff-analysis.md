# Diff Analysis: reviewer-card comparison (reflect UC-1, plan for issue 821 W13)

## Metadata

- Generated: 2026-12-22T08:30:00Z
- Variants compared: 2 (variant-1 = reviewer 1, haiku class, analyzer lens, calibrated 0.83; variant-2 = reviewer 2, opus class, qa lens, calibrated 0.76)
- Subject under review: plan `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md` against `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md`
- Total differences found: 17 diff points (structural 2, content 5, contradictions 2, unique 5, shared assumptions 3)
- Citation note: variant-2 quotes spec lines as `SPEC:<n>`; each is 43 lines past the real line of `source.md` (its own orchestrator note says so). All line numbers below use the real `source.md` line unless marked brief-relative.
- Points on which both variants agree (not diff points, recorded so the merge keeps them): AG-1 Task 4 code form drops the pruned document (`cycle.py:2164` assigns the prune result to `self.doc`, plan line 73 passes the local `doc`): both Blocking (Decision); both regrade the Tier 1 grade (Medium) upward. AG-2 no task runs `make lint`, `make test` or the combined suites (spec `source.md:197` and `:208`): both Blocking (Missing). AG-3 Task 8 `Covers: REQ-821002, REQ-821003` is a wrong label for work the plan says it does not deliver (they differ only on the grade, see C-002).

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Card form | Prose bullets, absolute paths, a `verdict: FAIL` header line, quotes in curly quotation marks | Pipe-separated bullets with repo-relative paths; spec lines relative to the brief copy (offset 43) | Low |
| S-002 | Adjudication of the nine Tier 1 findings | Rules on all nine (F-01 to F-09): confirm, regrade or reject, each with a reason | Rules on five (F-01 prune, F-02, F-03, F-04, F-09); silent on F-05, F-06, F-07, F-08 | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Task 8 `Covers` tag (T1 F-04) grade | Note: a coverage-label error, no behaviour change | Medium, `consumer-unknown`: no reader of `Covers:` found in the implement protocol | Low |
| C-002 | Shared test helper location (T1 F-05, Tasks 2 and 5) | Rejects: an import is allowed, nothing forbids it | Silent | Low |
| C-003 | FU-11 text (T1 F-06, Task 7) | Note: punctuation differs from the spec; no proof the trigger cell is lost | Silent | Low |
| C-004 | State diagram `docs/designs/issue-watcher.md:469-487` unchanged (T1 F-07) | Rejects: the spec asks for three row changes, not a diagram rewrite | Silent | Low |
| C-005 | Where the new warning can be seen (T1 F-08) | Rejects: the spec chose a repeated audit warning and no `status` key | Silent | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is Task 5's failed-save criterion a defect (T1 F-02)? Plan line 95: "keeps the old bytes, ends with `state_dir_unwritable` and logs no warning" | Rejected as categorical: the cycle returns `lines=lines` even when it writes no audit file (`cycle.py:2235`), so an assertion on the returned lines can detect a wrongly placed warning; no test exists yet to prove the check broken | Medium: on this path `_conclude` raises before any `audit.jsonl` append (`cycle.py:2220-2221`), so a check on `audit.jsonl` passes with or without the warning code; only `res.lines` can fail, and the line does not name it | Medium |
| X-002 | Does the issue's watch-out "pruning must not drop an entry the in-flight cap still counts" need an answer in the plan (T1 F-09)? | Rejected: the counting condition needs a non-null `pending_at` and every removable entry has none (cites `dispatch.py:236`) | Medium: nothing in the plan answers it; no in-flight cap exists in the code today, so nothing breaks now | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 2 | R2-F3: Task 8 acceptance lines (plan `:134-136`) check only that the file "holds the `Refs` line"; none tests "exactly one line names the issue" or the ban on close, fix and resolve words that the task body (`:131`) states, so a body with `Fixes #821` still passes | High |
| U-002 | 2 | R2-F4: the spec names two follow-ups (`source.md:203`: durable completion record and per-issue audit lines); Task 8 (plan `:131`, `:136`) names only the first | Medium |
| U-003 | 2 | R2-F8: `test_reasons_pin_79_names__ac14_fr020_nfr006` (`tests/issue_watch/test_audit.py:258`) keeps "79" in its name; the plan edits lines 42, 259, 260, 263 only | Low |
| U-004 | 2 | R2-F9: `write_prepared_bytes` is imported inside `save` (`record.py:450`), so a patch must target `superclaude.cli.swarm.atomic` and raise `OSError`; `FailingStore` is a ready alternative | Low |
| U-005 | 2 | R2-F10 (marked unverified): the mixed-store test may sit close to the 1 MiB limit with nine protected kinds of 50 entries; assert the size after the trim | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | AG-2 (both Blocking Missing for the final gate) | A final lint and full-test task must be inside the plan, although the launch rules of the surrounding run (regression gate before any commit) and `/sc:implement`'s own final review may already run `make lint` and `make test` | UNSTATED | yes |
| A-002 | AG-1 (both Blocking Decision for Task 4) | The grade follows the consequence if the text is corrected (a changed required code form), not the cost of the failure; Task 4's own criterion "existing cycle tests still pass" would catch the slip, which argues for Medium | UNSTATED | yes |
| A-003 | AG-1 | The defect lives in the plan only; the same words sit in the spec (`source.md:70`, `:73`), so repairing the plan alone leaves a source that a regenerate would copy again | UNSTATED | yes |

## Summary

- Total structural differences: 2
- Total content differences: 5
- Total contradictions: 2
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: X-001, X-002, S-002, U-001
- Taxonomy: L1 S-001, C-001, C-003; L2 S-002, C-002, C-004, C-005, U-002, A-001; L3 X-001, X-002, U-001, U-003, U-004, U-005, A-002, A-003
