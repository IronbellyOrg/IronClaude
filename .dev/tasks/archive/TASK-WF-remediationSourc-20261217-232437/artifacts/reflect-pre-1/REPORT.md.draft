```yaml
contract_version: 1.9.0
status: partial                    # the evidence validator dropped one citation (see Process notes)
mode: pre
tier_reached: 2
confidence_calibrated: 0.81        # mean of the three blind-calibrated reviewer cards (0.82, 0.73, 0.89); the Tier 1 card scored 0.64
citations_total: 74
citations_revalidated: 71          # the two [INFERRED] citations (MF-5) are not re-read by design
citations_dropped: 1
citations_inferred: 2
citation_budget_policy: full_reread   # every citation outside the [INFERRED] ones was re-read by the validator
coverage_degraded: parsed-sparse
review_verdict: FAIL               # two blocking findings survive (MF-1, MF-2)
```

# Pre-execution review: plan for issue 1443 (coord_watch never seeds)

Conventions for citations in this report: `plan:N` is line N of `.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/TASK-WF-remediationSourc-20261217-232437.md`; `spec:N` is line N of `.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/source.md`; every other path is repo-relative. Date of the review: 2026-12-18. Tier 2 ran because the parse-density guard forbids a Tier 1 stop (12 inferred requirement rows against 5 labelled ones).

## Verdict: FAIL (2 blocking, 3 medium, 5 notes)

The plan covers every acceptance line of the spec in substance, and its design matches the real code (checked by three reviewers and a debate). It fails on two points that can each be fixed with a one-line to one-paragraph edit of the plan: one required test is left optional (MF-1), and one acceptance check cannot pass on the code the plan prescribes (MF-2).

## Blocking findings

### MF-1 (Missing): the settled-row pin through `to_json` can be skipped

The spec requires a test that a settled Orca row run through `to_json` carries `lifecycle == "settled"` (`spec:30`). Task 3 never calls `to_json` on a settled row: its classifier test checks the row object (`plan:62`), its contract test uses the existing payload fixture (`plan:60`), and its fallback tells the executor to keep those two and "the pull request says so" when the real route "cannot be run" (`plan:66`). The fixture holds one person transcript session (`tests/sweep/test_watch_contract.py:30-59`), so its row can only read `unknown` (`src/superclaude/cli/sweep/classify.py:949-954`). The fallback condition is false: the route exists inside an allowed test file. The orchestrator ran a read-only probe through the existing `tests/sweep/test_classify.py` helpers and `to_json`: outcomes `succeeded`, `partial` and `failed` gave `settled`, no outcome gave `unknown`, `in_progress` gave `running` (probe file: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/artifacts/reflect-pre-1/adversarial/adversarial/probe-lifecycle.py`, re-run by the orchestrator on 2026-12-18). The scope guard says to stop and ask when a step cannot be done in the allowed files (`spec:45`), not to record and continue.

Fix: in the lifecycle test of `plan:62`, build `data = report_module.to_json(run(sweep_input(now, orca_rows=[orca(outcome=o)]), ctx), ctx, "")` and assert the row's `detail.dimensions.lifecycle` for each outcome; replace `plan:66` with "if this cannot be built with the existing helpers, stop and ask before dropping it". Raised by all three reviewers (A1, Q1, R1).

### MF-2 (Decision): Task 4's grep check fails on the plan's own code

Task 4 requires that "a grep of the diff shows no `startswith`, `in` or regular expression added for an exemption" (`plan:85`), repeating Constraint `plan:20`. The same plan prescribes the lines `[n for n in row["notes"] if n.startswith(UNREAD_NOTES)]` and "the dispatch is in `gone_only`" (`plan:79`) and `cleaned=row_id in cleaned` (`plan:106`). Today's code already has the matching shapes (`src/superclaude/cli/coord_watch/observation.py:190`, `:192-195`), so the prescribed lines add them. A strict verifier fails correct code; the executor's retry rules turn a contradictory acceptance line into a user decision (`~/.claude/skills/sc-implement-protocol/refs/retry.md:72`, `:107`; `~/.claude/skills/sc-implement-protocol/refs/qa.md:281`). One reviewer argued Medium; the debate kept Blocking because correcting the text changes a named acceptance check. The overall verdict would stay FAIL even if MF-2 were regraded, because MF-1 alone is blocking.

Fix: reword `plan:20` (second sentence) and `plan:85` to "no prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only; exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed".

## Medium findings (warnings; they do not fail the review)

- MF-3: Task 2's `scan()` extension (`plan:49`) cannot set a row's rule, but its cases need rule `terminal_ask` (`plan:51`) and rule `fallback` (`plan:96`); `tests/coord_watch/test_module.py:41-61` hardcodes `"rule": "running"`. Add a `rules` mapping, or say the case edits the returned row (as `tests/coord_watch/test_module.py:328` does). The merged verdict also named a `results` mapping for "result unknown"; that half is dropped here because `plan:96` does not contain it (see Process notes).
- MF-4: the spec asks for no new type errors (`spec:33`) but no step runs a type checker; `make lint` runs the architecture lint and `ruff check` only (`Makefile:48-50`) while mypy is configured (`pyproject.toml:210-218`). Add a mypy run before Task 4 and after Task 6 on `src/superclaude/cli/coord_watch/observation.py` and record both counts. [INFERRED] that mypy is not installed in this worktree (reported by a debate advocate, not re-run).
- MF-5: the `cleaned` flag means "the removed-worktree exemption applied", not "the contract was unreadable", so a real change on a row whose contract was read could be suppressed (`src/superclaude/cli/sweep/probes.py:2318-2326`; `plan:106`). [INFERRED] from reading, not run. Fix: set `cleaned` only when the row also has the cleanup shape, and add a Task 5 case with a read contract plus a gone source that must still report its change.

## Notes (do not fail the review)

- MF-6: no planned case repeats the same gone reason twice for one dispatch, which the live payload contains (`plan:32-34`); add one Task 1 case.
- MF-7: Task 5 says the direct `Row(...)` construction is in the `diff_fields` tests (`plan:94`); it is in `tests/coord_watch/test_changes.py:37-48` and `tests/coord_watch/test_pending.py:40-51`, and `tests/coord_watch/test_observation.py` does not import `Row`.
- MF-8: the plan carries none of the labelled IDs `REQ-1443001` to `REQ-1443005` (`spec:24-27`), so deterministic coverage by ID is 0 of 5 while all five are covered in substance. The Tier 1 card graded this Medium; the debate regraded it to Note because the workflow gate that requires IDs applies only when `source.md` holds an `sc:issue:criteria` block, and this one has none (`~/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:30`).
- MF-9: Task 4 asks for an unread count of "0 of 23" (`plan:84`) that `.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/artifacts/replay_tick.py` does not print (it prints `complete` and the tick outcome); `complete = True` already implies no unread row (`src/superclaude/cli/coord_watch/observation.py:273`). Task 5 pins the candidate drop with a `diff_fields` test (`plan:96`) although the drop happens in `src/superclaude/cli/coord_watch/changes.py:305-308`.
- MF-10: the repository pins ruff because format output is version-sensitive (`pyproject.toml:50-54`) and Task 6 runs `ruff format --check` (`plan:111`); the local version differs from the pin [INFERRED, reported by an advocate, not re-run]. Run `make install` once before Task 1.

## Checked and found correct

- The unread rule order, the place for `lifecycle` in `_parse_row` outside the validity clause, and the defaulted `cleaned` field all fit the real code (`src/superclaude/cli/coord_watch/observation.py:127-159`, `:187-198`, `:260-270`).
- `diff_fields` has one production caller, `detect` (`src/superclaude/cli/coord_watch/changes.py:305`); `new_decision` runs before `diff_fields` (`src/superclaude/cli/coord_watch/changes.py:298-302`); an empty diff pops the candidate (`src/superclaude/cli/coord_watch/changes.py:306-308`); the 300 second spacing in the plan satisfies the 240 second floor (`src/superclaude/cli/coord_watch/changes.py:36-38`).
- Every file the plan edits is inside the issue's allowed set (`plan:19`, `spec:45`); task order has no cycle (`plan:47`, `plan:73`, `plan:92`, `plan:104`, `plan:117`).
- Part B (the `cleaned` guard) is required by the spec, not extra scope (`spec:10`, `spec:28`).
- Lifecycle values: `settled` for succeeded, partial and failed; `unknown` with no outcome; `running` otherwise (`src/superclaude/cli/sweep/classify.py:949-954`), confirmed by the orchestrator's probe run.

## Inferred requirements (Pass 2)

Labelled IDs `REQ-1443001` to `REQ-1443005` were extracted by the deterministic pass (`spec:24-27`). The table lists requirement-shaped content the labelled pass missed. The match column is the orchestrator's reading, not a computed word-overlap ratio.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | A seeded `finished` row that is later cleaned up (removed worktree, no kept copy) produces no `class_changed` or `result_changed`, adds no `unread_ticks` and never causes `stuck_partial` | spec:28 | Tasks 5, 6 (the plan never asserts `unread_ticks` by name) |
| INF-002 | Replaying a reduced copy of the live payload through the production `observe()` and `pending.tick()` prints `complete = True` and `tick outcome = None` | spec:29 | Tasks 4, 7 |
| INF-003 | A real producer pin: a settled Orca row run through the sweep's `to_json` carries `lifecycle == "settled"` | spec:30 | Task 3, partial (see MF-1) |
| INF-004 | The existing suites listed in the report's Test to verify section pass, and `make lint` passes | spec:31 | Task 6 |
| INF-005 | The change is limited to the files listed under Files | spec:32 | Constraints, Tasks 1 to 6 |
| INF-006 | No new lint or type errors introduced | spec:33 | Tasks 4, 6, partial (see MF-4) |

POSTSCRIPT: six further inferred rows (INF-007 to INF-012, the six Files bullets at `spec:15-20`) are in `.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/artifacts/reflect-pre-1/artifacts/coverage-matrix.md`; all six map to Tasks 1 to 6.

## Coverage

- Labelled requirements: 5; matched by ID token in the plan: 0 (`coverage_pct` 0.0000). Content covered: 5 of 5 (Tasks 1, 2, 4, 6 and the Constraints).
- Union (5 labelled plus 12 inferred): `coverage_pct_union` 0.7059 on the deterministic reading; `S_dev_density` 0.2941.

## Recommendations

### Recommendation R-001: Make the settled-row `to_json` pin mandatory in Task 3
- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/TASK-WF-remediationSourc-20261217-232437.md`
- **Change:** in the Task 3 body (`plan:62`) add the `to_json` assertion described under MF-1, and replace the fallback bullet at `plan:66` with a stop-and-ask line.
- **Verifier:** re-read Task 3 and confirm that no acceptance bullet can pass without a `to_json` assertion on a settled row; `uv run pytest tests/sweep/test_classify.py` runs it after execution.
- **Linked deviation(s):** MF-1
- **Priority:** P0

### Recommendation R-002: Reword the Task 4 grep acceptance and the Constraint
- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/TASK-WF-remediationSourc-20261217-232437.md`
- **Change:** replace the wording at `plan:20` (second sentence) and `plan:85` with the text under MF-2.
- **Verifier:** apply the reworded check by hand to the code lines at `plan:79` and `plan:106`; both must pass.
- **Linked deviation(s):** MF-2
- **Priority:** P0

### Recommendation R-003: Close the three Medium gaps if cheap
- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/TASK-WF-remediationSourc-20261217-232437.md`
- **Change:** add `rules` to the `scan()` keyword list (MF-3), a mypy run to Task 6 acceptance (MF-4), and a read-contract case to Task 5 with a narrower `cleaned` definition (MF-5).
- **Verifier:** re-read Tasks 2, 5 and 6 for the three additions.
- **Linked deviation(s):** MF-3, MF-4, MF-5
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: 2`
- Inferred-fraction: `2 / 74` = 0.03 (no WARN: the total is above 20 but the inferred share is far below half)

## Process notes and limits

- Tier 2 engine: the default `panel` engine was not used; the session runs through a gateway model, so the legacy reviewer rotation ran (`t2_engine_requested: panel`, `t2_engine_effective: legacy`, `panel_fallback_reason: gateway session`). Reviewers: analyzer (sonnet), qa (haiku), refactorer (opus). The calibrator ran as one default `confidence-calibrator` agent per card, so `calibrator_diversity` is degraded. Whether the three model aliases name three distinct models was not inspected. The executor class is unresolved (`executor_class_resolved: false`): the plan was written in this same session, so the anti-self-confirmation guarantee is weaker than designed.
- Debate: three advocates, two rounds, one fault-finder, hybrid scoring checked by the validator script (both runs exit 0); convergence 1.0 by majority, 0.80 by strict unanimity; base variant reviewer 3. The debate's second round used fresh agents of the same class because resuming agents was blocked by the launch-level guard.
- Evidence validator (full re-read by one `evidence-validator` agent): 74 citations, 71 verified, 1 dropped, 2 tagged [INFERRED] and not re-read. The dropped one: MF-3 in `adversarial/merged-verdict.md` and in the first draft of this report claimed that `plan:96` shows a "result unknown" case; that line shows class `could not determine` and rule `fallback` only, and "result unknown" is at `plan:94`, which describes hand-built `Row(...)` cases and not `scan()` cases. The claim was removed, not downgraded, so MF-3 keeps only its `rules` half. All six Pass 2 quotes matched their cited lines. The dropped citation forces `status: partial`. The two [INFERRED] items (MF-5's `probes.py:2318-2326` and `plan:106`) were not re-read; the validator saw nothing against them.
- Wording of one earlier statement: the validator noted that `make lint` also runs the architecture lint; the MF-4 sentence now says so.
- No reviewer or advocate ran the test suite, the replay or a type checker. The only runs were the lifecycle probe (twice) and the scoring validator.
- Memory persistence (`docs/memory/reflect/deviation-patterns-*.md`, `.dev/reflect/runs.jsonl`) was skipped: writing a tracked file outside the issue's allowed files would break its scope guard (`spec:45`).
- Input drift check: the 19 input files were re-hashed after the debate and none changed (`.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/artifacts/reflect-pre-1/artifacts/input-snapshot.yaml`).
