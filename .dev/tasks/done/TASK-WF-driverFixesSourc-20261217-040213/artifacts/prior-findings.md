```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 1
confidence_calibrated: 0.81
citations_total: 67
citations_revalidated: 67
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: null
```

# Reflect report (pre-execution): driver fixes plan

Spec: `.dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-035445/source.md`
Tasklist: `.dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-035445/TASK-WF-driverFixesSourc-20261217-035445.md`
Depth: quick (Tier 1, hard override of the tier rubric). Calibrated confidence 0.81 by the `confidence-calibrator` agent (blind, five dimensions: 0.95, 0.85, 0.75, 0.65, 0.85). The evidence validator re-read all 67 citations and dropped none. `zero-drop-flag: true` (no citation dropped on a non-trivial report; the validator named every line it read, so this is recorded as a flag, not as a defect).

Parsed coverage 7 of 7 (`coverage_pct: 1.0`). Union coverage 13 of 14 (`coverage_pct_union: 0.93`). Unmapped (union): INF-001.

## Verdict

The plan covers every labeled item of the source (D-1 to D-4, M-17 to M-19) and its code and test citations are accurate. It has one blocking gap (F1), one Medium weakness (F2) and two notes.

## Findings

Finding counts: blocking 1, label_high 0, medium 1, note 2.

### F1 Blocking (Missing): the closing checks are in no task

The source orders a closing run of checks ("Checks to run at the end (all must pass)", `source.md:47-49`) and the plan Goal promises "with the skill's own checks passing" (plan line 15). Only `make sync-dev` and `make verify-sync` (Task 7, plan line 98) and the per-task pytest files are in the plan. `make lint-architecture`, `make lint`, `uv run ruff format --check`, `tests/hooks/`, the release-testing tests, the data-file and error-code tests and the whole suite are absent. Whoever runs the plan finishes without them. Fix: add a final task that runs the whole list and depends on Tasks 1 to 7.

### F2 Medium: an earlier unanswered drift is dropped when a later `live` finds a different drift

Task 4 (plan line 65) carries an earlier drift forward only when "the new comparison found no drift of its own". If a later `live` finds a different drift of its own, the earlier lines leave the chain although the map is still the old one. The source is silent on this case (`source.md:37`). Follow-up candidate, not repaired by the blocking pass.

### F3 Note

Task 3 (plan line 56) says "`plan_box` or `live_box`" without saying which one has `cards/` on disk.

### F4 Note

No plan line stages `.dev/tasks` (`source.md:55`). It is a commit step outside the plan; nothing in the plan depends on it.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "`make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file" | source.md:49 | unmapped (F1) |
| INF-002 | "Every new test must be shown to fail on the code before the fix (state which defects were reproduced and which were not)." | source.md:56 | mapped (plan lines 23, 32, 43, 56, 67) |
| INF-003 | "no em dashes and no en dashes anywhere" | source.md:53 | mapped (plan line 20) |
| INF-004 | "Do not touch the hook, the worker agent, the templates, or any file outside the skill" | source.md:54 | mapped (plan line 21) |
| INF-005 | "Do not stage `.claude/`. Stage `.dev/tasks` (`git add .dev/tasks`)." | source.md:55 | mapped for `.claude/` (plan line 19); `.dev/tasks` staging is a commit step (F4) |
| INF-006 | "Run Python only with `uv run`. Edit under `src/`, then `make sync-dev`" | source.md:5 | mapped (plan line 19) |
| INF-007 | "If a code is added, keep `data/error-codes.json` and its test consistent" | source.md:5 | mapped (plan line 22) |

## What was checked

The code lines the plan names exist as described: `DRIVER_OWN_DIRS` (`workers.py:43`), `reset_wave` (`workers.py:619-633`), `ruling_context`, `_ruling_add`, `_live` (`iterplan.py:426`, `:456`, `:1717`), `writers` and `load_inputs` (`selection.py:122`, `:322`), `stale_reason` (`live.py:416`), the `candidates` lookup (`rulings.py:164`), the design page lines 833 and 844, the two `--resume` cells, the Will Not bullet in both files, and every existing test the plan says must keep passing. The "a stopped or closed run" wording occurs only in the two cells the plan names.

## Not checked

That the new tests fail on the old code (Tasks 1 to 4 do that at run time), and the callers of the changed `ruling_context` signature beyond the ones the plan names.
