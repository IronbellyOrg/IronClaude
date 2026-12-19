```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.77          # mean of the two blind reviewer-card calibrations (0.71, 0.83); Tier 1 card calibrated 0.67
citations_total: 48                  # distinct file:line ranges cited in this report, inferred-requirement rows included
citations_revalidated: 30            # sample re-Read by the evidence validator; all 15 inferred-requirement quotes were checked as well
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 30` of 48: every citation in the Blocking section and every inferred-requirement row, plus a deterministic third of the rest.
> - `citations_dropped: 0` (sample count). `citations_dropped_extrapolated: 0`.
> - `zero-drop-flag: true`: the validator dropped nothing on a non-trivial report, which is an audit flag, not a clean signal. It noted two weak spots it did not drop: the helper definition at tests/sweep/test_asks.py:1397 shows "open asks only" only through `detect_asks`, and the absence of an expiry check at src/superclaude/cli/asks/decision_ingest.py:1026 cannot be shown by one line.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

# Reflect report (pre-execution): plan for issue 1452

Short names used below: `plan` = .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md; `spec` = .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/source.md; other paths are repo-relative.

## Verdict

The plan does not yet satisfy the spec. Two Blocking findings (M1, M2), twelve Medium findings and ten Notes. Blocking means correcting the plan text changes a named acceptance check (M1) or adds a required deliverable that no task carries (M2). Neither needs code; both are edits of the plan.

- Tier 2 ran because the spec has no labeled requirement ids (parsed 0, inferred 15): the density guard `coverage_degraded: parsed-sparse` forbids a Tier-1 stop, and the calibrated Tier 1 confidence was 0.67 (below 0.85).
- Two reviewers ran (the floor), on the haiku and opus classes, with the plan author's class (sonnet) excluded; both returned FAIL. Calibrated confidence: 0.71 and 0.83. The adversarial merge converged on all 15 diff points, but the invariant probe left one HIGH item open, so the merge reports partial (see Degraded components).
- Full finding list with evidence and the plan change each needs: `adversarial/merged-reviewer-card.md` (findings M1 to M24).

## Blocking findings

### M1 (Blocking, Decision): Task 1's "reply between two equal copies gives two asks" test cannot pass at sweep level

- **Evidence:** plan:31 and plan:35 require two asks; `_marker_asks` drops a marker that has a later person's reply (src/superclaude/cli/sweep/asks.py:108); the sweep test helper returns open asks only (tests/sweep/test_asks.py:1397); the existing test shows the one-ask behavior (tests/sweep/test_asks.py:612); two asks exist in the decision-ledger reader (src/superclaude/cli/asks/decision_ingest.py:749).
- **What changes:** Task 1 asserts one open ask (the later copy's id) at sweep level and two asks in tests that call the decision-ledger reader. The spec carries the same statement (spec:11, spec:35), so this is an inherited contradiction, not drift introduced by the plan.
- **Found by:** reviewer 1 (analyzer); the qa advocate conceded it in both debate rounds; the orchestrator re-read asks.py:108 and the test helper.

### M2 (Blocking, Missing): no task or constraint carries the pull request description duties

- **Evidence:** the spec requires the description to propose a rule for questions settled elsewhere (spec:7) and the owner ruling repeats it (.dev/issues/1452/worker-debug/rulings.md:12); plan:19 to plan:23 hold only the ban on building the rule and the seven outside files.
- **What changes:** add a constraint or final step listing the duties: the proposed rule, the seven outside files (plan:21), and the split notice (M3). The qa card and the analyzer card both graded this Blocking; the calibrator called Medium defensible, so this is the grade most open to dispute.

## Medium findings (M3 to M14)

| Id | Finding | Plan change |
|----|---------|-------------|
| M3 | Spec says to announce a split of "phase 3" in the description (spec:41); the plan numbers that part Phase 4 (plan:22, plan:80) | Constraints bullet at plan:22 names the duty and one numbering |
| M4 | No step measures the diff against the 400 line cap; spec says "under 400", plan says "if it passes 400" (spec:41, plan:22); no task adds up a total | Acceptance step after Task 4 that counts changed lines and decides the split; one wording; say what counts |
| M5 | Full checks and the file-list check sit only in Task 5 (plan:93), the task expected to be split off; Task 1 runs three test files (plan:37) while `detect_asks` feeds the ledger reader (src/superclaude/cli/asks/decision_ingest.py:766) | Move the checks to Task 4 or a final step; widen Task 1's run command |
| M6 | The "five equal copies relay one message" test does not say how the payload is built (plan:73); `send` relays every pending row (src/superclaude/cli/asks/relay.py:489) | Build the payload from a five-copy transcript through `detect_asks`, then `relay.send` |
| M7 | Task 5's acceptance "old pending view is still settled by a later reply" has no test (plan:92) | Add a fourth test |
| M8 | The earliest copy's id changes when it leaves the transcript tail window (src/superclaude/cli/sweep/probes.py:121); unverified lead | Test or a `shortcut:` comment in Task 1 |
| M9 | Two writers of ledger rows (`record_scan`, `ForwardReader`) can still write two rows (src/superclaude/cli/asks/decision_ingest.py:1055); unverified lead | Narrow the Goal (plan:15) or document the limit |
| M10 | `_norm_block` collapses indentation (src/superclaude/cli/sweep/asks.py:270) while `_KEY_LINE` is column-0 anchored (src/superclaude/cli/sweep/ask_format.py:47): a failing copy and an indentation-only repair may merge and lose the repair link; partly confirmed | Test that a repaired copy keeps its `repairs` link |
| M11 | `expired_rows` parses strictly but `own_project_asks` only says "is true" (plan:71); `_excluded` may miss a `transcript:S` row reported as `orca:D` (src/superclaude/cli/asks/store.py:120); unverified lead | One shared strict check; `expired_rows` also adds `transcript:<sid>` |
| M12 | `-k stale` matches three existing tests (tests/asks/test_decision_matching.py:296, tests/asks/test_decision_matching.py:1191, tests/asks/test_decision_rollup.py:902), so it passes with no new test; confirmed | Name the new tests by id |
| M13 | No test for an empty key never merging or for non-marker kinds staying separate (plan:20, spec:11) | Two tests in Task 1 |
| M14 | No test feeds a real sweep over a transcript older than 72 hours into `relay.send` (tests/sweep/test_relay_contract.py:46); unverified lead | One producer-to-consumer test in Task 4 |

## Notes (M15 to M24)

One line each; text and evidence in the merged card: no direct `record_scan` test (M15); "38 callers" names three (M16, .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/artifacts/codegraph-grounding.md:31); coverage matrix bookkeeping, qualified (M17); owner wording "repeated until answered" against one relay message, compatible (M18); `last_activity` counts machine records, so a daily-woken session never expires (M19); persisted duplicate rows close as `reply_observed` after deploy (M20); the guard and `_settle` differ on a question-mark reply (M21); Task 5 should reuse Task 1's key helper (M22); Constraints bullet 5 repeats bullets 1 and 3 (M23); the optional `check` skip changes no exit code (M24, src/superclaude/cli/asks/relay.py:442).

## Tier 1 observations not in the merged verdict

Two leads from the Tier 1 card were not examined by the reviewers: the 72 hour expiry reaches only the relay and `record_scan` path, while the forward reader writes `asked` events from a transcript read from offset 0 with no expiry check (src/superclaude/cli/asks/decision_ingest.py:1026); and whether a Run-scoped worker row (`orca:` ids, src/superclaude/cli/asks/relay.py:186) carries `last_activity`. Both are unverified.

## Inferred requirements (Pass 2)

The spec has no labeled ids. Fifteen quote-pinned rows were extracted and matched by content-word containment (>= 0.6, one task item); `coverage_pct` (parsed) is null, `coverage_pct_union` 0.80, `S_dev_density` 0.20. Matrix: `artifacts/coverage-matrix.json`.

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | A transcript with one marker question repeated N times with only automated machine records between the copies gives one open ask with the earliest copy's id, and the relay sends exactly one message for it | spec:34 | matched Task 1 (0.86) |
| INF-002 | A person's reply between two equal marker questions still leaves two asks; two different questions with the same first line but different option lines stay two asks; equal questions in two sessions stay two asks. | spec:35 | matched Task 1 (1.00) |
| INF-003 | A question in a session whose last activity is more than 72 hours old is flagged expired in the sweep JSON, is listed once in the report as unanswered, is not relayed, writes no decision-ledger asked event through record_scan, and an already recorded row closes as coverage_excluded, never as reply_observed | spec:36 | matched Task 4 (0.74) |
| INF-004 | the new tests carry the word stale in their names (run uv run pytest tests/asks -q -k stale); a session that becomes active again returns to pending and a delivered ask is not sent twice. | spec:36 | matched Task 4 (0.95) |
| INF-005 | At exactly 72 hours, with no last activity, or with a future last activity, the ask is not expired. | spec:37 | matched Task 2 (1.00) |
| INF-006 | Three ticks of the decision-ledger forward reader, each reading one equal marker copy with a machine record between, write one asked event; a person's reply between two copies gives two. | spec:38 | matched Task 5 (1.00) |
| INF-007 | The test tests/sweep/test_asks.py test that expects 31 asks from 30 identical bad markers is rewritten to call the annotate helper directly so the repair lookback stays tested, and a new test shows that the repairs link names the earliest bad copy | spec:39 | matched Task 1 (0.89) |
| INF-008 | tests/sweep/test_report.py, tests/sweep/test_relay_contract.py (TYPES and MUTATION_CLASS) and tests/sweep/test_cli_contract.py carry the new expired key. | spec:39 | matched Task 3 (0.83) |
| INF-009 | The change is limited to the files listed under Files, with no new lint or type errors (run make test and make lint and make verify-sync). | spec:40 | unmatched (0.54) |
| INF-010 | The diff stays under 400 changed lines; if it does not, split phase 3 and its tests into a second pull request and say so in the pull request description. | spec:41 | unmatched (0.36) |
| INF-011 | Only marker asks are merged; dispatch, selection and file asks are not | spec:11 | unmatched (0.50) |
| INF-012 | `send` skips expired pending rows through the ledger rule `_excluded` by giving `store.pending_relays` an optional `excluded` argument (default empty), so a row first stored as `orca:<dispatch>` is skipped too, and lists them in `summary["expired"]`. | spec:12 | matched Task 4 (0.92) |
| INF-013 | The skipped ask writes no `asked` event, enters no `built` list and no views; the old pending view stays waiting. | spec:13 | matched Task 5 (0.93) |
| INF-014 | The text report keeps the ask in its table and adds one line after it, `Expired (session idle over 72 hours; unanswered, not relayed): <ask ids>`, printed only when at least one ask is expired and never containing the words `Ask coverage unknown`. | spec:12 | matched Task 2 (0.82) |
| INF-015 | In src/superclaude/cli/sweep/contract.py add `"asks[].expired"` to `CONSUMED_FIELDS`. | spec:12 | matched Task 3 (1.00) |

Unmatched by containment: INF-009, INF-010, INF-011. The reviewers judged INF-009 and INF-011 carried in substance by plan:20, plan:21 and plan:29, and INF-010 (diff cap) by the Constraints only, which is finding M4.

## Recommendations

### Recommendation R-001: Correct Task 1's reply test and acceptance

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md (plan:31, plan:35)
- **Change:** state that a reply between two equal copies leaves one open ask (the later copy) at sweep level, and two asks only through the decision-ledger reader; add the two tests that show each.
- **Verifier:** re-Read plan:31 and plan:35 and confirm no sweep-level test expects two asks; run `uv run pytest tests/sweep/test_asks.py -q` after implementation.
- **Linked finding(s):** M1, M13, M10
- **Priority:** P0

### Recommendation R-002: Add the pull request description duties

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md (Constraints, plan:19 to plan:23)
- **Change:** add one constraint listing the description duties: the proposed rule for questions settled elsewhere, the seven outside files, the split notice with one phase numbering, and the `last_activity` limit.
- **Verifier:** grep the Constraints section for "proposes a rule" and "split"; the workflow plan gate (no checkbox or numbered lines, no absolute paths) still passes on the edited plan.
- **Linked finding(s):** M2, M3, M19
- **Priority:** P0

### Recommendation R-003: Add the closing checks and fix the test commands

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md (Task 1 run command plan:37, Task 4 plan:73 to plan:78, Task 5 plan:93)
- **Change:** a diff-count and file-list step after Task 4, the full checks moved with it, Task 1's run command widened to the ledger tests, and Task 4's `-k stale` replaced by named tests including the transcript-built relay test.
- **Verifier:** re-Read the three ranges; run `uv run pytest tests/asks tests/sweep -q`, `make test`, `make lint`, `make verify-sync` after implementation.
- **Linked finding(s):** M4, M5, M6, M12, M14
- **Priority:** P1

### Recommendation R-004: Add the missing Task 4 and Task 5 tests and name their limits

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539/TASK-WF-remediationSourc-20261218-194539.md (Task 4 and Task 5 sections)
- **Change:** the later-reply test (M7), the shared strict `expired` check and `transcript:<sid>` mapping (M11), the tail-window and two-writer limits as `shortcut:` comments or tests (M8, M9), and the persisted-duplicate-row case (M20).
- **Verifier:** re-Read Task 4 and Task 5; each limit appears as a test or a `shortcut:` comment.
- **Linked finding(s):** M7, M8, M9, M11, M20
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 48` = 0.00
- Eleven findings are marked unverified leads (M8, M9, M10, M11, M14, M19 to M22 and the cap and phase parts of M4 and M5); they carry citations but were not re-traced at runtime. They are not tagged [INFERRED] because each cites a read line.

## Degraded components and run facts

- Panel engine: requested `panel`, effective `legacy`; reason: `superclaude review panel resolve --template @wonsol` returned `ExclusionExhausted: no model available for tier5a after exclusion` with the plan author's class (sonnet) excluded (rule D4).
- Reviewers: 2 (the floor): haiku-class analyzer and opus-class qa; `t2_model_class_diversity: degraded`; `t2_vendor_diversity: single` (all aliases are Anthropic gateway tiers).
- Executor class sonnet, source `log-heuristic` (no flag or env); the blind calibrator is also sonnet class (disjoint from the reviewers, equal to the executor): `calibrator_diversity: full`, partition degraded on the executor axis.
- Adversarial merge: depth standard, 15 of 15 diff points agreed, invariant probe 18 findings; INV-018 (HIGH, sufficiency) left open, so convergence status is BLOCKED_BY_INVARIANTS and the adversarial return status is `partial`; the open items INV-001 to INV-004 are findings M8 to M11.
- Not run: any test or verification command (UC-1 plan review; nothing implemented). Memory write: not done (the tracked memory file would add a repository file outside the plan's scope); the gitignored last-pass note is written.
