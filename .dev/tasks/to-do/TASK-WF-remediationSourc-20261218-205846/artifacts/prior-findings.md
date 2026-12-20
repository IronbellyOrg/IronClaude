```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.68          # mean of the two blind reviewer-card calibrations (0.54, 0.81) rounded; Tier 1 card calibrated 0.81
citations_total: 44                  # 41 distinct file:line ranges of the report plus 3 installed-protocol lines the validator checked by hand
citations_revalidated: 36            # sample re-Read by the evidence validator; all 30 inferred-requirement quotes were checked as well
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 36` of 44: every citation of the Blocking section and every inferred-requirement row, plus a deterministic third of the rest. `citations_dropped: 0` (sample count); `citations_dropped_extrapolated: 0`.
> - `zero-drop-flag: true`: the validator dropped nothing on a non-trivial report, an audit flag and not a clean signal. It named C02 (an absence claim) as the weakest and found one wording slip outside the sample, corrected below (M3 row).
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined.

# Reflect report (pre-execution): second plan for issue 1452

Short names: `plan` = .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md; `spec` = .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md; other paths are repo-relative. The first plan for this source (package TASK-WF-remediationSourc-20261218-194539, now archived) had 2 Blocking and 12 Medium findings; this plan fixed all of them except the two below.

## Verdict

The plan has two Blocking findings (M1, M2), four Medium and four Notes. Both Blocking findings are about the 400-line cap and are fixed by one edit set that adds no task: count the diff once after Task 5, and carry the split out as a delivery rule after the executor has finished. The exact edits are in `adversarial/merged-reviewer-card.md`, findings M1 and M2; this report only names them.

- Tier 2 ran because the spec has no labeled requirement ids (parsed 0, inferred 30): `coverage_degraded: parsed-sparse` forbids a Tier-1 stop; the calibrated Tier 1 confidence was 0.81 (below 0.85).
- Two reviewers ran (the floor), on the haiku and opus classes, with the plan author's class (sonnet) excluded; both returned FAIL; calibrated 0.54 and 0.81. The adversarial merge agreed on all 14 diff points; the invariant probe left four HIGH items open, so the merge reports partial.
- Counts: 26 of 30 requirement rows matched by containment (coverage_pct_union 0.8667); the 4 unmatched rows are carried by the Constraints or by text below the 0.6 ratio.

## Blocking findings

### M1 (Blocking, Decision): the diff is counted once, after Task 4, and never again

- **Evidence:** plan:112 counts the diff after Task 4 and keeps Task 5 in the same pull request when the sum is under 400; plan:132 (Task 5's closing check) does not count again; spec:41 requires the diff to stay under 400. The plan followed the earlier review's M4 (spec:71), which conflicts with spec:41; plan:23 repeats the stale rule.
- **What changes:** one count, after Task 5, written to `./artifacts/diff-count.md`; the stale text at plan:23 and plan:112 is removed; the plan says spec:41 overrides M4 (three Edit calls in M1 of the merged card).
- **Found by:** reviewer 1 (analyzer) and reviewer 2 (qa); both advocates graded it Blocking.

### M2 (Blocking, Missing): no step carries out the split

- **Evidence:** plan:112 says a split happens, but the executor runs every task in order on a plan that is frozen after the first task and archives only when every task is complete (~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:44, :48), so a task cannot be deferred; a restore step inside Task 5's acceptance would fail that task's final review (managed-workspace.md:55). Also missing: a remedy when the first pull request alone reaches 400, and the base of the second pull request (it needs Task 1's `_marker_key`).
- **What changes:** a delivery rule in the Constraints (a new bullet, Edit 4 of the merged card), run by the worker after the executor has finished: split by file (first pull request holds every file except src/superclaude/cli/asks/decision_ingest.py and tests/asks/test_decision_cursor.py; the second holds those two, based on the first branch); count each against its own base; if the first alone reaches 400, stop and report.
- **Found by:** reviewer 2 (qa); reviewer 1's advocate withdrew its Note grade in round 2 after reading the executor rules.

## Medium findings (M3 to M6)

| Id | Finding | Plan change |
|----|---------|-------------|
| M3 | New tests are run by id only in Task 4 (plan:25, plan:111); Tasks 1, 2, 3 and 5 run whole folders or whole test files without naming the new tests (plan:52, plan:73, plan:84, plan:132) | Each task's run step names its new test ids and requires them to pass |
| M4 | The Task 4 sweep-payload test sits in tests/asks but needs fixtures defined only in tests/sweep/conftest.py (tests/sweep/conftest.py:358, tests/sweep/test_relay_contract.py:71) | Move that test to tests/sweep/test_relay_contract.py; "ten tests" becomes nine plus one |
| M5 | "The integration branch" (plan:112) can mean the local branch, which is behind `origin/integration`; `.dev/issues/1452/` lies outside `.dev/tasks` | Count with `git diff --numstat origin/integration -- . ':(exclude).dev'` |
| M6 | The merge keeps the earliest copy's `record_ts` and `moved_on` (src/superclaude/cli/sweep/report.py:345, src/superclaude/cli/sweep/asks.py:110); unverified lead | Task 1's five-copy test asserts `record_ts`; one more limit in the description duties |

## Notes (M7 to M10)

The `_marker_key` signature against Task 5's dict views (M7, src/superclaude/cli/asks/decision_ingest.py:818); limits M18 and M21 missing from the description duties (M8, plan:26); two test descriptions omit a refusal record and the payload dictionary shape (M9, src/superclaude/cli/sweep/asks.py:656); the 460 to 530 line estimate has no recorded basis (M10, plan:23).

## Inferred requirements (Pass 2)

The spec has no labeled ids. Thirty quote-pinned rows were extracted (15 from the original source text, 15 from its Review Feedback section) and matched by content-word containment (>= 0.6, one task item); `coverage_pct` (parsed) is null, `coverage_pct_union` 0.8667, `S_dev_density` 0.1333. Matrix: `artifacts/coverage-matrix.json`.

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | A transcript with one marker question repeated N times with only automated machine records between the copies gives one open ask with the earliest copy's id, and the relay sends exactly one message for it | spec:34 | matched Task 1 (0.81) |
| INF-002 | A person's reply between two equal marker questions still leaves two asks; two different questions with the same first line but different option lines stay two asks; equal questions in two sessions stay two asks. | spec:35 | matched Task 1 (0.82) |
| INF-003 | A question in a session whose last activity is more than 72 hours old is flagged expired in the sweep JSON, is listed once in the report as unanswered, is not relayed, writes no decision-ledger asked event through record_scan, and an already recorded row closes as coverage_excluded, never as reply_observed | spec:36 | matched Task 4 (0.81) |
| INF-004 | the new tests carry the word stale in their names (run uv run pytest tests/asks -q -k stale); a session that becomes active again returns to pending and a delivered ask is not sent twice. | spec:36 | unmatched (0.59) |
| INF-005 | At exactly 72 hours, with no last activity, or with a future last activity, the ask is not expired. | spec:37 | matched Task 2 (1.00) |
| INF-006 | Three ticks of the decision-ledger forward reader, each reading one equal marker copy with a machine record between, write one asked event; a person's reply between two copies gives two. | spec:38 | matched Task 5 (0.95) |
| INF-007 | The test tests/sweep/test_asks.py test that expects 31 asks from 30 identical bad markers is rewritten to call the annotate helper directly so the repair lookback stays tested, and a new test shows that the repairs link names the earliest bad copy | spec:39 | matched Task 1 (0.86) |
| INF-008 | tests/sweep/test_report.py, tests/sweep/test_relay_contract.py (TYPES and MUTATION_CLASS) and tests/sweep/test_cli_contract.py carry the new expired key. | spec:39 | matched Task 3 (0.83) |
| INF-009 | The change is limited to the files listed under Files, with no new lint or type errors (run make test and make lint and make verify-sync). | spec:40 | matched Task 4 (0.69) |
| INF-010 | The diff stays under 400 changed lines; if it does not, split phase 3 and its tests into a second pull request and say so in the pull request description. | spec:41 | matched Task 4 (0.86) |
| INF-011 | Only marker asks are merged; dispatch, selection and file asks are not | spec:11 | matched Task 1 (1.00) |
| INF-012 | `send` skips expired pending rows through the ledger rule `_excluded` by giving `store.pending_relays` an optional `excluded` argument (default empty), so a row first stored as `orca:<dispatch>` is skipped too, and lists them in `summary["expired"]`. | spec:12 | matched Task 4 (0.89) |
| INF-013 | The skipped ask writes no `asked` event, enters no `built` list and no views; the old pending view stays waiting. | spec:13 | matched Task 5 (0.93) |
| INF-014 | The text report keeps the ask in its table and adds one line after it, `Expired (session idle over 72 hours; unanswered, not relayed): <ask ids>`, printed only when at least one ask is expired and never containing the words `Ask coverage unknown`. | spec:12 | matched Task 2 (0.82) |
| INF-015 | In src/superclaude/cli/sweep/contract.py add `"asks[].expired"` to `CONSUMED_FIELDS`. | spec:12 | matched Task 3 (1.00) |
| INF-016 | The new plan states that at sweep level a reply between two equal copies leaves one open ask, the later copy, and that two asks exist only through the decision-ledger reader (`_all_asks` in decision_ingest.py), and its tests assert each at its own level. | spec:65 | matched Task 1 (0.73) |
| INF-017 | The new plan lists them in its Constraints: the proposed rule for questions settled elsewhere (not built; proposed text: a question is settled elsewhere when the issue or pull request it names is closed or merged, read by the coordinator and never by the relay), the seven outside files, the notice that the decision-ledger guard (spec phase 3, plan Phase 4) was split off when it is, and the limits listed under the Medium findings below. | spec:66 | unmatched (0.54) |
| INF-018 | The plan says so in its Constraints and in the pull request description duties. | spec:70 | matched Task 4 (0.71) |
| INF-019 | the plan measures the diff. The cap rule says "under 400 changed lines, deleted lines included, not counting files under .dev/tasks"; the closing acceptance of the last relay task counts the lines with the numstat view of the diff against the integration branch and decides the split before the decision-ledger guard task starts. | spec:71 | matched Task 4 (0.69) |
| INF-020 | the full checks (make test, make lint, make verify-sync) and the file-list check run in the same closing acceptance, so they run whether or not the guard task is split off; the first task's run command also covers the decision-ledger tests that call `detect_asks` (tests/asks/test_decision_matching.py, tests/asks/test_decision_rollup.py, tests/asks/test_decision_view.py). | spec:72 | matched Task 4 (0.65) |
| INF-021 | the test "five equal marker copies relay one message" builds its payload from a five-copy transcript through `detect_asks` and then calls `relay.send` with a fake sender. | spec:73 | matched Task 4 (0.77) |
| INF-022 | the guard task has a fourth test: tick, skipped copy, then a person's reply in a later tick writes an answered event for the first ask. | spec:74 | matched Task 5 (0.88) |
| INF-023 | the first task states this as a `shortcut:` comment with the condition for replacing it, and the pull request description names it. | spec:75 | unmatched (0.55) |
| INF-024 | the guard task states that two-writer limit as a `shortcut:` comment. | spec:76 | unmatched (0.50) |
| INF-025 | The key of a marker ask is its normalised block plus whether that block passes `ask_format.check` (the same check `_annotate` uses), so a failing copy and an indentation-only repaired copy stay two asks and the repairs link is kept; | spec:77 | matched Task 1 (0.91) |
| INF-026 | `own_project_asks` and `expired_rows` use one strict check (the value is the boolean true); `expired_rows` returns the row id of each expired ask and also `transcript:<session>` taken from its ask id, so a row stored under another id form is closed or skipped too; | spec:78 | matched Task 4 (0.86) |
| INF-027 | the new tests are named by test id in the acceptance criteria and the run command lists those ids, | spec:79 | matched Task 4 (0.91) |
| INF-028 | the first task also tests that an empty question block never merges and that equal selection, dispatch and file asks stay separate. | spec:80 | matched Task 1 (0.93) |
| INF-029 | one test feeds a real sweep payload built from a transcript whose last activity is older than 72 hours into `relay.send` and shows no message and `summary["expired"]`. | spec:81 | matched Task 4 (0.79) |
| INF-030 | M24: the optional `check` skip is dropped because it changes no exit code (relay.py `check` returns 0 on an incomplete scan whatever is pending, and a complete scan has already closed the expired rows). | spec:85 | matched Task 4 (0.73) |

Unmatched by containment: INF-004, INF-017, INF-023, INF-024; the reviewers judged them carried in substance by plan:25 and plan:26 (Constraints) and by text in Task 1 and Task 5.

## Recommendations

### Recommendation R-001: Count the diff once, after Task 5, and state one count rule

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md (plan:23, plan:112, plan:132)
- **Change:** apply Edits 1 to 3 and the count-rule edit of the merged card (M1, M5): one count after Task 5 into `./artifacts/diff-count.md`, against `origin/integration`, excluding `.dev`.
- **Verifier:** grep the plan for "decides before Task 5 starts" (no match) and for "diff-count.md" (two matches); re-Read plan:23 and plan:132.
- **Linked finding(s):** M1, M5, M10
- **Priority:** P0

### Recommendation R-002: Add the delivery rule for the split

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md (Constraints, after plan:23)
- **Change:** insert the delivery-rule bullet of M2 (split by file, second pull request based on the first, each counted against its own base, stop when the first alone reaches 400).
- **Verifier:** grep the Constraints for "Delivery rule"; the workflow plan gate (no checkbox or numbered lines, no absolute paths) still passes.
- **Linked finding(s):** M2
- **Priority:** P0

### Recommendation R-003: Name the new tests by id in every task and move the sweep-payload test

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md (Tasks 1 to 5 run steps, Task 4 test list)
- **Change:** add a `-v` run of the files with the new tests and the requirement that each named id passes; move the sweep-payload test to tests/sweep/test_relay_contract.py.
- **Verifier:** re-Read plan:52, plan:73, plan:84, plan:111 and plan:132 for named ids.
- **Linked finding(s):** M3, M4, M9
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 44` = 0.00
- Unverified leads (M6, the estimate part of M10, INV-004 inside M2, INV-007 inside M5) carry citations but were not traced at runtime; they are not tagged [INFERRED] because each cites a read line.

## Degraded components and run facts

- Panel engine: requested `panel`, effective `legacy` (rule D4, same resolve inputs as the first run: `ExclusionExhausted` for tier5a with sonnet excluded).
- Reviewers: 2 (the floor), haiku-class analyzer and opus-class qa; `t2_model_class_diversity: degraded`; `t2_vendor_diversity: single`. Reviewer 1's slot answered `GPT-5.4` when asked which model it ran as: `identity_mismatch_suspected: true`, `identity_source: requested-pinned`; reviewer 2 answered `claude-gw-tier1a`.
- Executor class sonnet (log-heuristic); the blind calibrator is sonnet too: `calibrator_diversity: full`, partition degraded on the executor axis.
- Adversarial merge: depth standard, 14 of 14 diff points agreed, probe 18 findings, INV-016 (HIGH, sufficiency) left open: convergence BLOCKED_BY_INVARIANTS, return status `partial`; the open items INV-003, INV-005 and INV-006 are folded into M1, M2 and M5.
- Not run: any test or verification command. Memory write: the gitignored last-pass note only.
