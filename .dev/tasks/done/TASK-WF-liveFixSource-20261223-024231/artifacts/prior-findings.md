```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.80
citations_total: 42
citations_revalidated: 41
citations_dropped: 1
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (pre-execution): live fix of the sweep's Orca readers

Spec: `/home/coder/workspaces/worktrees/IronClaude/issue-1599/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-022710/source.md`
Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1599/.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-022710/TASK-WF-liveFixSource-20261223-022710.md`
Run directory: `/home/coder/workspaces/worktrees/IronClaude/issue-1599/.dev/reflect/pre-liveFixSource-20261223023246/`

> **WARN: coverage_degraded overridden.** The spec has no labeled requirement ids, so 15 requirements were inferred (Step 1B.0 Pass 2) against 0 parsed, which sets `coverage_degraded: parsed-sparse` and would normally force Tier 2. The caller pinned `--depth quick`, so the run stopped at Tier 1 and the pre-filter was overridden by that flag. Section 5.1 and 5.3 of the protocol allow this and require this notice.

## In plain words

Background: this reviews the plan for the second fix of issue 1599 (the sweep reports 516 of 519 sessions as "could not determine" because the installed Orca now sends a short reply to `worker-show`). The plan asks Orca for the full reply, follows a short `worker-list` reply to its later pages, and reads the worktree from a short row, each with a test that fails first.
What each answer does: no answer is needed from a person. The one Medium finding (M-1) can be repaired by the plan workflow's single Medium pass; the three Notes are never repaired.
Risks: the plan can be followed exactly and every test can pass while the live sweep still leaves rows undecided because the 90-second time budget runs out; nothing in the plan makes the worker report that (M-1).

## Verdict

The plan covers the spec in substance and its facts match the code. There is no blocking finding. Counts: blocking 0, label HIGH 0, Medium 1, Note 3.

## Coverage

- Parsed requirements: 0 (`coverage_pct` null, `unmapped_requirements` empty).
- Inferred requirements: 15 (table below). By the deterministic containment rule 10 of 15 match a plan item: `coverage_pct_union` 0.6667, `S_dev_density` 0.3333 (5 unmatched of 15).
- Unmatched by the rule: INF-004, INF-008, INF-009, INF-011, INF-013. [INFERRED] Read by hand, INF-004 is covered by Task 1 Test B and INF-009, INF-011 and INF-013 by the plan's Constraints in different words; only INF-008 has no place in the plan (finding M-1).
- The matrix is in `artifacts/coverage-matrix.yaml`; the tier record is in `artifacts/tier_decision.yaml`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Make the sweep ask for the full reply: the one allowed show template and `_show_call` gain `--full` (replace the template, so the tuple stays at 12 templates), and the tests and fakes that pin the argv follow. | source.md:37 | Task 2 (0.714) |
| INF-002 | A test built from the live capture that fails first: a fake Orca that answers `worker-show` with the concise capture (`worker-show-1099.json`) when `--full` is absent and with the full capture (`worker-show-1099-full.json`, ids unchanged) when `--full` is present | source.md:38 | Task 1 (0.889) |
| INF-003 | Copy the three small captures into `tests/sweep/fixtures/` (names with `live-` in front; no secret in them; verify). | source.md:38 | Task 1 (0.615) |
| INF-004 | The failure path: a fake Orca that refuses the `--full` flag (nonzero exit, as an unknown option would) leaves every Orca row could not determine, with each `orca worker-show <id>` source row `unscanned` and a reason | source.md:39 | none by rule (0.579); Task 1 Test B by hand |
| INF-005 | `ledger._live_ids` also reads the `workspace` string of a concise worker-list row; a test from the concise list capture fails first. | source.md:40 | containment (0.833); owned by Task 5 |
| INF-006 | Follow a concise worker-list reply to its next page: when the reply has no `page` object and `result.nextCursor` is a non-empty string, `_all_worker_pages` (probes) and `_fetch_workers` (ledger) treat it as "more pages" | source.md:41 | Task 4 (0.941); also Task 3 |
| INF-007 | A reply with a `page` object keeps today's rules unchanged. | source.md:41 | Task 3 (1.0) |
| INF-008 | The coordinator re-runs the live check: the live sweep report classes the running workers (not all could not determine), and no source row says `time budget reached` (the 90 s budget) | source.md:42 | none (0.444) |
| INF-009 | A retry of the show call without `--full` for an Orca that refuses the flag (not observed; decide after the coordinator reports what such an Orca answers). | source.md:46 | none by rule (0.4); Constraints by hand |
| INF-010 | `src/superclaude/cli/observe/` (the dashboard reader), `tests/paid/`. | source.md:47 | Constraints (1.0) |
| INF-011 | Any change to the progress rules of pull request 1645. | source.md:48 | none by rule (0.333); Constraints by hand |
| INF-012 | The sweep stays read-only: only the allowlisted Orca calls (`ALLOWED_ORCA`), `orca-ide` never bare `orca`. | source.md:52 | Constraints (0.6) |
| INF-013 | No file under `.claude/` is staged. | source.md:53 | none by rule (0.5); Constraints by hand |
| INF-014 | The launch-level guard blocks Orca calls in the worker session; every live fact comes from the captures. | source.md:54 | Constraints (0.909) |
| INF-015 | Tests that pin the show argv exactly (they need the new argv) | source.md:30 | Task 2 (0.625) |

## Findings

### M-1 (Medium): the plan drops source step 6 and the 90-second budget watch

- Spec: the coordinator re-runs the live check and reads that no source row says `time budget reached` (source.md:42).
- Spec: reading every page raises the number of shows well above 103, and the time of one `--full` show was not measured, so the 90 s budget is the thing to watch (source.md:42, which carries the whole sentence).
- Plan: the Goal promises that "A live sweep classes the running Orca workers" (plan line 15), but no task, acceptance check or constraint says that this result is the coordinator's re-run after merge, or that the time budget is the risk to report.
- Consequence: a worker can follow the plan exactly with every test green while the live sweep still leaves rows undecided for lack of time, and nothing makes it report that.

### N-1 (Note): the re-path in Test A is certain, not conditional

- The plan says "if the project scope drops that row, re-path" the `workspace` and `worktreeId` values (plan line 33).
- The live path is outside any temporary sweep root, and the existing concise-row test already re-paths for that reason (`tests/sweep/test_cli_contract.py:2245`). State it as a step so the recorded first failure is the `dispatch_started` assertion and not a missing row.

### N-2 (Note): two test-helper names in Tasks 1 and 4 do not match the code

- The plan names `patch_orca` as a helper of the test file (plan line 33); it is a fixture in `tests/sweep/conftest.py:169` whose `respond` takes the unwrapped `result` data (`tests/sweep/conftest.py:145`), while the three new fixtures keep the `ok` and `result` envelope (plan lines 29-31), so the tests pass `fixture["result"]`.
- The plan names a "paged-reply helper (line 76)" in the run-ledger test (plan line 72); the page object is built inline in `FakeOrca.__call__` (`tests/run_ledger/test_build.py:74-79`), and a concise form fits a subclass such as `LoopingCursor` (`tests/run_ledger/test_build.py:105`).

### N-3 (Note): the old hand-made concise fixture stays, and the new SOURCES row should say what differs

- `tests/sweep/fixtures/SOURCES.md:20` calls `captured-worker-list-concise.json` hand-shaped; it carries a `page` object that the real reply does not (`.dev/issues/1599/live/worker-list.json` has none).
- Two tests read it (`tests/sweep/test_cli_contract.py:2241`, `tests/sweep/test_probes_allowlist.py:4872`), so adding the real capture beside it is right. Its new SOURCES row should say the real reply has no `page` object.

## Checks made, no defect found

- Test A fails first as planned: the fake checks each argv against the allowlist (`tests/sweep/conftest.py:157-159`), the old argv is allowed and answered with the concise capture, so no dispatch window is parsed.
- Test B passes before and after Task 2: an unanswered argv returns `call_failed` with "no canned response" (`tests/sweep/conftest.py:161-163`), and a failed show keeps `orca_available` true (`tests/sweep/test_probes_allowlist.py:1094`).
- The captured `nextCursor` (304 base64 characters) fits the cursor form in `src/superclaude/cli/sweep/probes.py:151` and its copy in `src/superclaude/cli/sweep/ledger.py:272`.
- The show template that Task 2 replaces is at `src/superclaude/cli/sweep/probes.py:85`; replacing it keeps the allowlist at 12 templates.
- The full capture holds every field Test A asserts (dispatch time 2026-12-22 20:20:40, status dispatched, liveness live, outcome in_progress, `terminal.worktreePath`) in `.dev/issues/1599/live/worker-show-1099-full.json`.
- [INFERRED] Safety: no code under `src/superclaude/cli/sweep` writes a raw show reply or its `terminal.preview` text to disk (a search for `preview`, `write_text` and `json.dump` in that folder found no such write), so asking for `--full` stores no terminal text.

## Findings block

```findings-v2
{"id":"M-1","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"A live sweep classes the running Orca workers instead of putting 516 of 519 rows","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-liveFixSource-20261223-022710/TASK-WF-liveFixSource-20261223-022710.md","line_start":15,"line_end":15,"quote":"A live sweep classes the running Orca workers"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-liveFixSource-20261223-022710/source.md","line_start":42,"line_end":42,"quote":"so the 90 s budget is the thing to watch"}],"claim":"The plan never says that the live re-run (source step 6) is the coordinator's check after merge, nor that the 90 s time budget is the open risk to report, so a green worker run can still leave the live sweep undecided."}
{"id":"N-1","severity":"MINOR","blocking":false,"category":"other","anchor":"if the project scope drops that row, re-path the","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-liveFixSource-20261223-022710/TASK-WF-liveFixSource-20261223-022710.md","line_start":33,"line_end":33,"quote":"if the project scope drops that row, re-path"}],"claim":"The re-path of the live worktree values is certain (the live path is outside any temporary sweep root), so the plan should state it as a step, not a condition."}
{"id":"N-2","severity":"MINOR","blocking":false,"category":"other","anchor":"its `patch_orca` fixture, its `_collect` and `classify_all` helpers","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-liveFixSource-20261223-022710/TASK-WF-liveFixSource-20261223-022710.md","line_start":33,"line_end":33,"quote":"its `patch_orca` fixture, its `_collect` and `classify_all` helpers"},{"role":"test","path":"tests/sweep/conftest.py","line_start":169,"line_end":169,"quote":"def patch_orca(monkeypatch) -> OrcaFake:"}],"claim":"Helper names in Tasks 1 and 4 do not match the code: patch_orca is a conftest fixture taking unwrapped result data, and the run-ledger page object is built inline, not by a helper."}
{"id":"N-3","severity":"MINOR","blocking":false,"category":"other","anchor":"Create three fixtures in `tests/sweep/fixtures/` from the captures","citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-liveFixSource-20261223-022710/TASK-WF-liveFixSource-20261223-022710.md","line_start":28,"line_end":28,"quote":"Create three fixtures in `tests/sweep/fixtures/` from the captures"},{"role":"artifact","path":"tests/sweep/fixtures/SOURCES.md","line_start":20,"line_end":20,"quote":"Shaped by hand from issue 1614 fact F2"}],"claim":"The old hand-made concise list fixture stays for two tests; the new SOURCES row should say the real reply has no page object."}
```

## Grounding Gaps

- Dropped citation (evidence-validator, 1 of 42): `source.md:33`, cited in the first draft of M-1 for the claim that reading every page raises the number of shows well above 103 and that the 90 s budget is therefore the thing to watch. Line 33 only says the time of `--full` was not measured, about 103 shows ran in the live run and the sweep keeps its 90 s limit; the claim is on `source.md:42`. The citation was replaced by `source.md:42` in M-1 above. This forces `status: partial`; it is a mis-pointed line, not missing evidence, so `needs_human_decision` stays false.

## Inferred-claim audit

- `citations_inferred: 2`
- Inferred-fraction: `2 / 42` = 0.05

## Recommendations

### Recommendation R-1: name source step 6 and the budget watch in the plan

- **File:** `.dev/tasks/to-do/TASK-WF-liveFixSource-20261223-022710/TASK-WF-liveFixSource-20261223-022710.md`
- **Change:** add one sentence to the Goal or Constraints saying that source step 6 (the live re-run and the 90 s budget watch) is the coordinator's check after merge, and one line to Task 3's acceptance criteria asking the completion message to repeat the open budget item.
- **Verifier:** `grep -n "budget" <plan>` finds both lines; a second `/sc:reflect --mode pre --depth quick` run lists INF-008 as matched.
- **Linked deviation(s):** M-1
- **Priority:** P1

### Recommendation R-2: make the Test A re-path a step

- **File:** same plan, Task 1 (line 33)
- **Change:** replace "if the project scope drops that row, re-path" with an unconditional re-path of the `workspace` and `worktreeId` values.
- **Verifier:** the recorded first failure in `./artifacts/t1-fails-without.md` names the `dispatch_started` assertion.
- **Linked deviation(s):** N-1
- **Priority:** P2

### Recommendation R-3: name the real helpers

- **File:** same plan, Tasks 1 and 4 (lines 33 and 72)
- **Change:** name `tests/sweep/conftest.py` `patch_orca` and the `["result"]` unwrap in Task 1, and a `LoopingCursor`-style subclass in Task 4.
- **Verifier:** the plan's helper names resolve with `grep -n "def patch_orca\|class LoopingCursor" tests/sweep/conftest.py tests/run_ledger/test_build.py`.
- **Linked deviation(s):** N-2
- **Priority:** P2

### Recommendation R-4: say what the new SOURCES row replaces

- **File:** `tests/sweep/fixtures/SOURCES.md` (written in Task 1)
- **Change:** in the row for `live-worker-list-concise.json`, say that the real reply has no `page` object and that `captured-worker-list-concise.json` stays for the two tests that read it.
- **Verifier:** `grep -n "live-worker-list-concise" tests/sweep/fixtures/SOURCES.md` shows the sentence.
- **Linked deviation(s):** N-3
- **Priority:** P2
