# Reflect report (UC-1, pre-execution): plan TASK-WF-issueSummary-20261213-023043

```yaml
contract_version: 1.9.0
status: partial   # one citation dropped by the evidence validator (see Grounding note below); the verdict itself is unaffected
mode: pre
tier_reached: 2
confidence_calibrated: 0.80   # best card (reviewer 1); T1 card 0.58, reviewer 2 0.76, reviewer 3 0.59
citations_total: 45
citations_revalidated: 45
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
verdict: FAIL   # two Blocking findings (F-1, F-2)
finding_counts: {blocking: 2, label_high: 0, medium: 1, note: 7}
```

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261213-023043/TASK-WF-issueSummary-20261213-023043.md`. Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261213-023043/source.md`. Run folder: `.dev/reflect/pre-TASK-WF-issueSummary-20261213-023043-20261213023748/`.

## Verdict

FAIL. The plan covers every requirement and every item (a) to (g), but two of its instructions would not work as written: one makes its own acceptance check impossible to pass (F-1), the other breaks an existing import rule (F-2). Both are small text fixes in Task 1 and Task 7.

## Tier decision

Tier 2. The parse-density guard fired (12 inferred requirement rows against 2 parsed rows, `coverage_degraded: parsed-sparse`) and forbids stopping at Tier 1; `S_dev_density` was 0.2857 (above 0.20) and three domains were touched (`artifacts/tier_decision.yaml`). Three reviewers ran as the read-only `reflect-reviewer` agent on sonnet, haiku and opus (reviewer 3 needed a second attempt after the first ran out of turns); every card was blind-calibrated (`reviewer-cards/calibration.yaml`, calibrator class degraded: no class disjoint from the reviewers was available). The merge ran through `sc-adversarial-protocol` (2 debate rounds, invariant probe, merge). Engine: `--t2-engine panel` was requested by default and ran as `legacy` because the model aliases are gateway names (`panel_fallback_reason`, rule D4).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | (a) a manual `asks relay` from another checkout can close another root's transcript asks; | source.md:36 | Task 2 (containment 1.00) |
| INF-002 | (b) the `ValueError` of `probes._orca` should fail open; | source.md:37 | Task 4 (1.00) |
| INF-003 | (c) a payload with no `scope.root` should count as coverage unknown; | source.md:38 | Task 1 (1.00) |
| INF-004 | (d) `check` stamps `last_scan_at` before any send; | source.md:39 | Task 8 by string overlap (1.00); delivered by Task 3 |
| INF-005 | (e) the precheck's 120 s budget starts after interpreter start; | source.md:40 | Task 5 (0.86) |
| INF-006 | (f) the paid-harness argv enumerator skips the one spread-list `automations create` call; | source.md:41 | Task 6 (0.91) |
| INF-007 | (g) `RUN_LEDGER_ORCA` types a cursor the run-ledger code never checks. | source.md:42 | Task 4 by string overlap (0.62); delivered by Task 7 |
| INF-008 | D1 (at most two attempts per cycle) and D2 (a `latest.json` that was not written counts as `degraded`) need the owner's answer, and the guide's open-items section must then say so. | source.md:33 | Task 8 (0.84) |
| INF-009 | The issue forbids switching on `engine tick` or the ask-net automation. | source.md:33 | none by the matcher; stated in the plan's Constraints |
| INF-010 | 1330 also keeps the per-variable cleaning in `worker.py` until its own test proves it is not needed, so no item here should touch that cleaning. | source.md:48 | none by the matcher; stated in the plan's Constraints |
| INF-011 | Design the fix for (a) and (c) on top of 1330's root rule, and re-read both items after 1330 merges. | source.md:45 | none by the matcher; stated in the plan's Constraints |
| INF-012 | Each item needs a fix with a test that fails before the fix, or a written reason for closing it. | source.md:33 | none by the matcher; stated in the Acceptance criteria of Tasks 1 to 7 |

Coverage: parsed requirements REQ-1324001 (Tasks 1 to 8) and REQ-1324002 (Task 8) both match exactly, so `coverage_pct` is 1.0. Union: 10 of 14 matched, `coverage_pct_union` 0.7143; the four unmatched rows are constraints and bullets that sit in the plan's Constraints section and acceptance criteria, which the matcher does not scan, so nothing is missing in substance. Two string matches point at the wrong task (INF-004, INF-007); the plan maps both correctly in its task headings. No INF row was dropped by the validator.

## Findings

### F-1 Blocking (decision): Task 1 cannot pass its own malformed-scope check

- **Location:** plan Task 1 (lines 31 and 36-37); code `src/superclaude/cli/asks/relay.py:157`, called at `:341`, `:360` and `:388`; `relay.send` at `:366-408`.
- **Evidence:** `runs = (payload.get("scope") or {}).get("runs")` in `single_run` (relay.py:157). The handler of `check` is `except (LockTimeout, OSError, ValueError, KeyError, TypeError):` (relay.py:362), pinned by `tests/asks/test_failclosed_sentinels.py`. The plan says "`relay.check` on such a payload exits 0".
- **Consequence:** with a non-empty list or string as `scope`, `single_run` raises AttributeError, so the new test Task 1 asks for fails. `relay.send` has no handler, so the plan's sentence that `send` reports `coverage-unknown` for such a payload is also false. The guard belongs inside `single_run`.

### F-2 Blocking (decision): Task 7's import breaks a pinned rule

- **Location:** plan Task 7; `tests/run_ledger/test_imports.py:14`; `src/superclaude/cli/engine/orca.py:19-20`; `src/superclaude/cli/sweep/ledger.py:39`.
- **Evidence:** `ALLOWED = {"RUN_ID_RE", "parse_time"}` (test_imports.py:14) and "ledger.py may take only ``RUN_ID_RE`` and ``parse_time`` from it." (engine/orca.py:19-20). Task 7 says "`ledger.py` already imports from `.probes`, so import `CURSOR_RE` too."
- **Consequence:** following Task 7 word for word makes `test_ledger_imports_only_allowed_probes_names` fail, in a folder none of the plan's runs covers. The three reviewers and all advocates had said no break was expected; the invariant probe found it and the orchestrator re-read both files to confirm.

### F-3 Medium: tests that call the changed code are in no run of the plan

`tests/run_ledger` runs `build_ledger`, which reaches `_fetch_workers` (`tests/run_ledger/test_build.py:122-125`), and `tests/lifecycle` reaches the relay code through its row harness (`tests/lifecycle/test_launch_paths.py:376`, `send = row.run_job("prompt")`; the validator corrected this citation, it is not a direct call). Neither folder is in any test run of Tasks 1 to 8 (plan lines 138, 120, 54). F-2 is one concrete case.

### Notes (do not fail the review)

- F-4: Task 7 can turn a ledger build that works today into an `orca-failure` if Orca ever returns a cursor starting with `-` or longer than 2048 characters (`src/superclaude/cli/sweep/ledger.py:256`); the plan says so and routes it to the guide.
- F-5: Task 2 leaves rows stored before the change closable by any complete scan of their Run (`src/superclaude/cli/asks/store.py:136-148`); disclosed, and rows reopen when re-seen (`store.py:151-158`).
- F-6: Task 5's 10 s start-up allowance is an assumption the plan names; the arithmetic holds (120 - 10 - 20 = 90, 90 - 50 = 40, at least `MIN_SWEEP_S` 30) and `tests/asks/test_module_check.py:132` pins two clock calls, which rules out a measured read. Both assertions at `test_module_check.py:121-124` break and the plan names the test.
- F-7: a row of a sibling folder that is later removed can never be closed by a scan (`src/superclaude/cli/asks/relay.py:139-141`); it is delivered once and then costs nothing (`src/superclaude/cli/asks/store.py:78-85`).
- F-8: one guide row is stale after Task 1 and is not in Task 8: `docs/developer-guide/sweep-engine.md:92` says `scope.root` and `scope.runs` must fail the test. (The reviewers also named the row at `:80`; the validator found it says nothing about cursors, so that part was dropped.)
- F-10: after Task 5 the worst case adds up to exactly 120 s, leaving no slack for untimed work (`src/superclaude/cli/asks/commands.py:109`, `:117`).
- F-11: `send` reports `unknown_rows: 0` for a payload that is unknown only because it has no root (`src/superclaude/cli/asks/relay.py:379`, `:383-387`).

Checked and found justified (not a defect): Task 4 fixes item (b) in `bind_run`, not in `probes._orca` (`src/superclaude/cli/sweep/probes.py:354`, `:482-492`; `src/superclaude/cli/asks/commands.py:57`), because tests pin the `ValueError` of `_orca` and the paging code catches it; the outcome is met.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / 45 = 0.00

## Grounding note (evidence validator)

The validator re-read 45 citations: 43 held, 1 was corrected (the `tests/lifecycle/test_launch_paths.py` citation of F-3, now `:376`) and 1 was dropped (the `docs/developer-guide/sweep-engine.md:80` row of F-8). The drop forces `status: partial`. No inferred-requirement row was dropped, so `coverage_pct_union` (0.7143) and `S_dev_density` (0.2857) are unchanged. The validator also found that the draft header said 31 citations; it is 45. The same two corrections were made in `adversarial/merged-verdict.yaml`.

## Recommendations

### Recommendation R-001: Guard `single_run` and fix Task 1's claim about `send`

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261213-023043/TASK-WF-issueSummary-20261213-023043.md` (Task 1)
- **Change:** add to Task 1 that `single_run` in `src/superclaude/cli/asks/relay.py` reads `scope` through the same `_scope_root`-style guard (a non-dict `scope` gives None), and say that `relay.send` is covered by the same guard; or limit the acceptance bullets to a missing, empty or non-string root.
- **Verifier:** a new test in `tests/asks/test_asks.py` runs `relay.check` and `relay.send` on a payload whose `scope` is `["x"]` and expects exit 0 and `scan: coverage-unknown`.
- **Linked deviation(s):** F-1
- **Priority:** P0

### Recommendation R-002: Keep `CURSOR_RE` out of the `ledger.py` import list

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261213-023043/TASK-WF-issueSummary-20261213-023043.md` (Task 7)
- **Change:** replace "import `CURSOR_RE` too" by either a local copy of the pattern in `src/superclaude/cli/sweep/ledger.py` plus a test that it equals `probes.CURSOR_RE`, or an explicit decision to widen `ALLOWED` in `tests/run_ledger/test_imports.py` and the rule text in `src/superclaude/cli/engine/orca.py:19-20`; add `tests/run_ledger` to the Task 7 acceptance run.
- **Verifier:** `uv run pytest tests/run_ledger tests/sweep/test_ledger_input.py tests/engine -q` passes.
- **Linked deviation(s):** F-2
- **Priority:** P0

### Recommendation R-003: Add the two suites to the plan's test runs

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261213-023043/TASK-WF-issueSummary-20261213-023043.md` (Tasks 7 and 8, the final acceptance bullet)
- **Change:** name `tests/run_ledger` and `tests/lifecycle` in the final pytest run.
- **Verifier:** `uv run pytest tests/engine tests/asks tests/sweep tests/run_ledger tests/lifecycle -q` passes.
- **Linked deviation(s):** F-3
- **Priority:** P1

### Recommendation R-004: Extend Task 8 with the stale row and two guide sentences

- **File:** `docs/developer-guide/sweep-engine.md`
- **Change:** add row `:92` to Task 8; add one sentence that item (a) covers rows stored after the change, and one that a row of a removed sibling folder is delivered once and not closed.
- **Verifier:** re-Read line `:92` of the guide after the edit.
- **Linked deviation(s):** F-5, F-7, F-8
- **Priority:** P2
