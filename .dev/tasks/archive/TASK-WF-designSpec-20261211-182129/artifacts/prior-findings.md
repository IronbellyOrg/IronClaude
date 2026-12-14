# Reflect report: plan TASK-WF-designSpec-20261211-173805 against its design (UC-1, pre-execution)

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.72
citations_total: 78
citations_revalidated: 78
citations_dropped: 1
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## Verdict

**FAIL: the plan has three blocking findings.** It follows the design closely, but (1) it drops the design's post-build smoke step and keeps only a written procedure, (2) one of Task 10's acceptance checks asks for a sentence the record does not contain, and (3) another Task 10 check cannot hold in a working copy that may not commit. Seven further findings are Medium (3) or Note (4); they are listed and not required for the plan to pass.

How the verdict was reached: a first inline pass (Tier 1) gave calibrated confidence 0.67, below the Tier 2 line, because the requirement-ID coverage rested on one parsed requirement against 32 inferred ones and the plan touches three domains (code, tests, docs). Two heterogeneous reviewers then audited the plan (analyzer on haiku, qa on opus), each card was graded blind by a sonnet calibrator (0.64 and 0.80), and the cards were merged by an adversarial debate (2 rounds, invariant probe, two-pass scoring). The base card won 0.8808 to 0.6875, and the convergence score is 0.94. The debate-panel engine was requested as `panel`; `superclaude review panel resolve` refused with `ExclusionExhausted` (no tier5a model after exclusion), so the run used the rotation of Wave 3 (`legacy`).

## Coverage (UC-1)

- Parsed requirement REQ-1062001 is covered by Task 10 (`Covers: REQ-1062001`, `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:138`). `coverage_pct` = 1.0 (parsed only); `coverage_pct_union` = 0.9091; `S_dev_density` = 0.0909.
- Three of the 32 inferred rows have no task: INF-016 (recovery functions stay unchanged, a Note, see D-7) and INF-029 and INF-031 (the live-test harness and counting method, Component A, already delivered and said so in the plan's Constraints, `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:19`).

## Findings (merged, after debate)

| Id | Grade | Task | One line |
|----|-------|------|----------|
| D-1 | Blocking (missing) | 10 | Post-build smoke step left out; only a procedure is written |
| D-2 | Blocking (decision) | 10 | Acceptance check requires a sentence the record does not hold |
| D-3 | Blocking (decision) | 10 | `git diff --stat` check cannot show only two docs files |
| D-4 | Medium | 3 | Fixture-id search misses ids built in code |
| D-5 | Medium | 6, 7 | Canned success replies return `op-test-0001`, not the sent id |
| D-6 | Medium | Constraints | "Tasks 1 and 2 revert alone" is wrong for Task 1 (grade disputed) |
| D-7 | Note | Constraints | "Unchanged" contract of the recovery functions not repeated |
| D-8 | Note | 10 | "Decision line" search wording |
| D-9 | Note | 5 | Second strict id pattern in `launch.py` (necessary) |
| D-10 | Note | 7 | An unneeded test entry |

`finding_counts`: blocking 3, label_high 0, medium 3, note 4. The Medium and Low items from the invariant probe that did not attach to a finding are in "Follow-up candidates" and are not counted.

## Deviations

### Deviation D-1: the post-build smoke step is dropped from the plan

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:24`
- **Mapped tasklist item:** Task 10 (step 6 of the design's build order has no task)
- **Spec section:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:192` and `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:215`
- **Evidence:** the plan says "the post-build smoke run itself is not part of this plan" (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:24`); the design lists "post-build smoke on a disposable issue through the real cycle (section 8)" as build step 6 (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:192`) and says "the record shows the `pending` entry holding the id at call time" (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:215`); Task 10 only appends a subsection "Post-build smoke (not yet run)" (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:140`).
- **Classification:** drift
- **Classification rationale:** a required step of the build order is taken out of scope. The approval gate (a disposable issue and a run approval in chat) justifies waiting for the step, not deleting it; both advocates ended at Blocking after the debate (92% confidence).
- **Default remediation:** keep the step as a pending, approval-gated item that holds the build open (see R-1); do not run the smoke from the plan.
- **[INFERRED] notes:** none.

### Deviation D-2: Task 10 requires a sentence the record does not contain

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:143`
- **Mapped tasklist item:** Task 10
- **Spec section:** REQ-1062001 (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:249`)
- **Evidence:** the acceptance check says "the record still states that if the answers had been unfavourable W11 would keep timeouts manual" (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:143`); `docs/designs/issue-watcher-live-test.md` has no match for "unfavo" or "W11" (case-insensitive) and its only "manual" hit is line 237 (`docs/designs/issue-watcher-live-test.md:237`); Task 10's body appends only the Built, upgrade-rule and smoke lines (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:140`).
- **Classification:** drift
- **Classification rationale:** an acceptance check that cannot pass as written; correcting it changes the check the task rests on.
- **Default remediation:** drop the clause from the check and cite the requirement text instead (see R-2).
- **[INFERRED] notes:** none.

### Deviation D-3: Task 10's `git diff --stat` check cannot hold

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:145`
- **Mapped tasklist item:** Task 10
- **Spec section:** n/a (a plan-internal acceptance check)
- **Evidence:** the check says "`git diff --stat` shows only the two docs files changed by this task" (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:145`); Tasks 1 to 9 edit `src/superclaude/cli/issue_watch/` and `tests/issue_watch/`; the launch rules for this working copy say to leave all changes in the working tree and make no commit (`.dev/issues/1062/launch-prompt.md:19`). The record file already holds 61 uncommitted lines (`docs/designs/issue-watcher-live-test.md:180-240`).
- **Classification:** drift
- **Classification rationale:** a check that fails by construction; the no-commit rule settled the commit-state question (both advocates accepted it).
- **Default remediation:** replace it with a check against a baseline taken before Task 10 (see R-3).
- **[INFERRED] notes:** none.

### Deviation D-4: Task 3's search misses ids built in code

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:49`
- **Mapped tasklist item:** Task 3
- **Spec section:** n/a
- **Evidence:** `tests/issue_watch/test_first_run.py:359` builds an id with `f"{1764662400009}-{9:032x}"` (2025-12-02) that the literal search `\b1[0-9]{12}-[0-9a-f]{32}\b` cannot find; the test clock is 2026-11-07 (`tests/issue_watch/conftest.py:361`), so after Task 4 the entry is too old and the dry-run test stops testing an eligible entry while its asserts (`tests/issue_watch/test_first_run.py:362-366`) stay green.
- **Classification:** drift
- **Classification rationale:** a real weakness; nothing named rests on it (Medium). The probe widened it: the literal search finds 2 of 14 id-building sites, so Task 3's second acceptance bullet passes with no migrated ids.
- **Default remediation:** search the time part only (`\b1[0-9]{12}\b`) and require each hit to be built by the new helper, malformed on purpose, or inside the window.
- **[INFERRED] notes:** none.

### Deviation D-5: canned success replies return a different id

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:99`
- **Mapped tasklist item:** Task 6 and Task 7
- **Spec section:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:212`
- **Evidence:** the captured success reply holds `"operationId": "op-test-0001"` (`tests/issue_watch/fixtures/captured/orca_launch_success.json:25`) and `run_world` scripts it for every issue (`tests/issue_watch/test_security_invariants.py:418-424`); after Task 7 a reply whose id differs from the sent id is `unknown/operation_id_mismatch`, so these cycles stop ending `launched`. The same fixed-id reply is used by `tests/issue_watch/test_cli_e2e.py:343-352` and `tests/issue_watch/test_no_text.py:525-536`. `classify_argv` asserts a 12-element argv (`tests/issue_watch/test_security_invariants.py:364`).
- **Classification:** drift
- **Classification rationale:** Medium; "suite green" could be reached by changing the tests to expect `unknown`, which would drop coverage. The e2e stub cannot echo a random id without an echo feature in `tests/issue_watch/conftest.py:1195-1272`.
- **Default remediation:** state that scripted success replies echo the sent id and add the echo feature to the stub.
- **[INFERRED] notes:** none.

### Deviation D-6: "Tasks 1 and 2 revert alone" is wrong for Task 1

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:25`
- **Mapped tasklist item:** Constraints (Task 1)
- **Spec section:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:187`
- **Evidence:** the design says step 0 (the pattern and `orca_id_time`, Task 1) reverts "with step 2" (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:187`) while the plan says "Tasks 1 and 2 revert alone" (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:25`); Task 4 depends on Task 1 (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:58`) and Task 5 pins its pattern to the one in `predicates` (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:74` and `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:80`). The Task 2 part matches the design (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:188`).
- **Classification:** drift
- **Classification rationale:** Medium: nothing named rests on the sentence and no commit is made. Advocate 1 held Blocking (98%), advocate 2 Medium (60%); the orchestrator ruled Medium. The probe widened it: "Tasks 3 and 4 revert together" is also wrong, and "Task 2 reverts alone" is wrong in behaviour.
- **Default remediation:** rewrite the sentence as a dependency-ordered statement.
- **[INFERRED] notes:** none.

### Deviation D-7: the "unchanged" contract of the recovery functions is not repeated (Note)

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:20-22` (the Constraints bullets that repeat the other "unchanged" contracts)
- **Mapped tasklist item:** Constraints
- **Spec section:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:97`
- **Evidence:** the design lists `_recover_unknown`, `_replay` and `status_report` as unchanged (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:97`); the plan's other unchanged contracts are repeated but this one is not. No task changes those functions, and an `unknown` entry may carry no id after the legacy fallback (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:163`).
- **Classification:** drift
- **Classification rationale:** a missing reminder, not a defect (both advocates ended at Note or not a finding).
- **Default remediation:** add one sentence to Task 7.
- **[INFERRED] notes:** none.

### Deviation D-8: the "decision line" search wording (Note)

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:143`
- **Mapped tasklist item:** Task 10
- **Spec section:** n/a
- **Evidence:** `docs/designs/issue-watcher-live-test.md:231` mentions the `Ruling:` line in prose and `docs/designs/issue-watcher-live-test.md:240` is the ruling itself, so a plain search for "Ruling:" finds two lines.
- **Classification:** drift
- **Classification rationale:** form only; the check targets the one real decision line.
- **Default remediation:** anchor the search at the line start when the check is rewritten for D-2.
- **[INFERRED] notes:** none.

### Deviation D-9: a second strict id pattern in `launch.py` (Note, necessary)

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:74`
- **Mapped tasklist item:** Task 5
- **Spec section:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:30`
- **Evidence:** the design says the pattern is defined once in `predicates`; `tests/issue_watch/test_module_boundaries.py:62-66` lets `launch.py` import only the sibling `runner`, so the plan keeps a copy and a test that keeps the two equal.
- **Classification:** necessary
- **Classification rationale:** a forced, explained adjustment with a guard test.
- **Default remediation:** none.
- **[INFERRED] notes:** none.

### Deviation D-10: an unneeded test entry in Task 7 (Note)

- **Location:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:99`
- **Mapped tasklist item:** Task 7
- **Spec section:** n/a
- **Evidence:** the listed test calls `OrcaLauncher.launch` directly with four arguments and expects `launch_argv` (`tests/issue_watch/test_cli.py:995-1009`), which stays valid.
- **Classification:** drift
- **Classification rationale:** form only.
- **Default remediation:** remove the entry.
- **[INFERRED] notes:** none.

## Held (checked and found correct)

- Line references in `src/superclaude/cli/issue_watch/record.py` (the id pattern definition at 524, which Task 1 turns into an alias; `mark_pending` at 632, `mark_unknown` at 693, `retry_due` at 714, `mark_spawn_error` at 794) and the plan's 35 other spot-checked lines and counts.
- Task 7 keeps the save-before-call and undo order of the current code (`src/superclaude/cli/issue_watch/cycle.py:1901-1924`).
- The live-test record holds the three PASS rows and the owner's ruling (`docs/designs/issue-watcher-live-test.md:223-240`), so the plan does not repeat Stages 1 and 2.
- The age-boundary cases of `retry_due` keep their results after Task 3 re-times the ids (`tests/issue_watch/test_record.py:2672-2686`).

## Grounding Gaps (citations dropped by the evidence validator)

`status` is `partial` because the validator dropped one citation (78 citations in all: 46 in the sections it checked plus the 32 inferred rows, all re-read).

- **Dropped:** the citation `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:58` in D-6, attached to the claim "Task 4 depends on Task 1 and Task 5 pins its pattern to the one in `predicates`". Line 58 supports only the first half (`Depends on: Task 1, Task 3` under Task 4); the Task 5 pin is at lines 74 and 80. The draft was corrected to cite each half where it is found; the drop stays counted.
- **Noted, not dropped:** the "61 uncommitted lines" figure comes from the invariant probe's `git diff --stat` run, which the validator could not repeat (it has no shell); lines 180 to 240 of the record are 61 lines inside the new section. The claim "2 of 14 id-building sites" (D-4) is a probe count with no line cited.

## Follow-up candidates (not counted, not required)

- Medium: the Orca version the three PASS rows were recorded on may change before the smoke runs; evidence is version-bound.
- Low: keep the post-call clock reading in Task 7; host clock skew over 5 minutes would make Orca refuse every first launch; the plan's `mark_unknown` caller count (11 or 12) is 13 lines; the test id counter may restart between cycles.

## Inferred requirements (Pass 2)

The 32 rows below were pinned to a verbatim quote and its line in the plan's source (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md`, identical byte for byte to the design `.dev/brainstorms/20261211-issue-1062-watcher-operation-id/design-spec.md`). Matching was containment at ratio 0.6 or more. Rows INF-016, INF-029 and INF-031 have no task (see Coverage); INF-025, INF-030 and INF-032 matched on word overlap near the threshold and are not real coverage evidence (real owners: Task 7 and Task 10, and the delivered Component A).

| INF id | Verbatim quote | Citation (source.md line) | Match result |
|---|---|---|---|
| INF-001 | `record._ORCA_ID` becomes an alias of it | source.md:62 | task 1, ratio 0.75, containment |
| INF-002 | Parses the first 13 digits as UTC milliseconds since the epoch, with integer arithmetic. | source.md:63 | task 1, ratio 0.9, containment |
| INF-003 | Written as `str(ms)` with no padding, a dash, then `entropy()`. | source.md:69 | task 5, ratio 0.833, containment |
| INF-004 | When set, the argv is `retry_argv(orca, worktree, prompt, operation_id)` (14 elements); when None it is `launch_argv` (12), so every existing caller and test that passes four arguments keeps working. | source.md:70 | task 5, ratio 0.762, containment |
| INF-005 | a success reply whose id differs from `sent_id` gives `unknown`, detail `operation_id_mismatch`, id None | source.md:71 | task 5, ratio 0.909, containment |
| INF-006 | Add `operation_id_mismatch` and `replay_refused_locally`. | source.md:72 | task 5, ratio 1.0, containment |
| INF-007 | if Orca changes the wording the match fails, the outcome stays the ordinary `unknown/op_unknown`, and the launch ends `unknown` with the saved id kept. | source.md:75 | task 8, ratio 0.6, containment |
| INF-008 | writes `ctx.operation_id` always, including None (G-6) | source.md:82 | task 4, ratio 1.0, containment |
| INF-009 | If the entry holds an id it is kept whatever the outcome supplies (None or a different valid id) and nothing raises on a difference | source.md:83 | task 2, ratio 1.0, containment |
| INF-010 | Also sets `operation_id=None` in its `replace` (nothing was sent). | source.md:84 | task 2, ratio 1.0, containment |
| INF-011 | Age is `now - min(pending_at, orca_id_time(id))`. | source.md:85 | task 4, ratio 0.833, containment |
| INF-012 | New last field `new_operation_id: Callable[[datetime], str] = launch.new_operation_id`. | source.md:92 | task 6, ratio 1.0, containment |
| INF-013 | Order is exactly today's: pending write, save, cut-off check | source.md:93 | task 7, ratio 0.889, containment |
| INF-014 | The timeout stays 120.0 and is never shortened | source.md:94 | task 7, ratio 1.0, containment |
| INF-015 | Returns at `cycle.py:1867` before the id maker runs; no change | source.md:96 | task 7, ratio 0.889, containment |
| INF-016 | Unchanged. `_replay` and `status_report` already use `entry.operation_id` and `retry_argv` | source.md:97 | no task, ratio 0.5, none |
| INF-017 | Clear the id: put `before_pending` back and run `_write_pending` again with `replace(ctx, operation_id=None)`. | source.md:103 | task 8, ratio 0.727, containment |
| INF-018 | Time check: `launch_allowed()` (G-5). | source.md:104 | task 8, ratio 1.0, containment |
| INF-019 | One call: `launcher.launch(..., operation_id=None)`. | source.md:105 | task 8, ratio 1.0, containment |
| INF-020 | add four sentences after the argv line | source.md:111 | task 9, ratio 1.0, containment |
| INF-021 | id is watcher-made and saved before the call | source.md:112 | task 7, ratio 1.0, containment |
| INF-022 | No new audit reason is added: `launch_unknown` already covers every `unknown` branch | source.md:181 | task 7, ratio 0.667, containment |
| INF-023 | Each step lands with its failing test first and leaves `uv run pytest tests/issue_watch -q` green. | source.md:194 | task 7, ratio 0.75, containment |
| INF-024 | Post-build smoke (order of work, item 5): a PATH-first wrapper that passes the `skills list --json` probe through and runs the real Orca | source.md:215 | task 10, ratio 0.778, containment |
| INF-025 | are amended in the same step as the code | source.md:26 | task 4, ratio 0.667, containment |
| INF-026 | a test that pins `DEADLINE_TOTAL_S - LAUNCH_CUTOFF_S >= LAUNCH_TIMEOUT_S` so the equivalence cannot break unnoticed | source.md:28 | task 8, ratio 1.0, containment |
| INF-027 | `FakeLauncher.launch` accepts `operation_id`, builds `argvs` with `retry_argv` when it is set, and records ids in a new `operation_ids` list | source.md:212 | task 6, ratio 0.857, containment |
| INF-028 | the cycle's launch argv becomes the 14-element literal with `--retry-launch` | source.md:205 | task 7, ratio 0.875, containment |
| INF-029 | Starts the real Orca CLI with the same arguments in the background, output discarded, then sleeps 300 s. | source.md:120 | no task, ratio 0.4, none |
| INF-030 | The budget is 5 real sessions in all (FR-1) | source.md:146 | task 10, ratio 0.75, containment |
| INF-031 | Before the run, the worker writes the method down in the record section | source.md:150 | no task, ratio 0.571, none |
| INF-032 | The production cron is paused for the run and the harness uses its own state directory and worktree (FR-1) | source.md:154 | task 10, ratio 0.6, containment |

Postscript: no inferred row was dropped by the evidence check (all 32 quotes were found on their cited lines).

## Inferred-claim audit

- `citations_inferred: 2`
- Inferred-fraction: `2 / 78` = 0.03

[INFERRED] Green suites and lint results remain execution expectations, not verified outcomes: this was a read-only pre-execution review and no command or live session was run.

[INFERRED] Task 6's test helper `orca_id_at(when, n)` may ignore the time it is passed, which could put ids outside the retry window in tests that move the clock; the debate judged this not a finding because `Deps.new_operation_id` takes the datetime (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md:88`).

## Recommendations

### Recommendation R-1: keep the smoke step as a pending, approval-gated item

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md`
- **Change:** in Task 10 (or a new last task) hold the build open until the smoke record exists: an acceptance command that checks the record entry, the rule that the smoke needs its own run-it approval in chat (the build ruling is not that approval), the way the pending entry at call time is captured, and a result of `partial` or `blocked`, not `succeeded`, until the record exists; do not run the smoke from the plan.
- **Verifier:** re-run `/sc:reflect --mode pre` on the repaired plan; D-1 is gone and the plan's last task names the pending condition.
- **Linked deviation(s):** D-1
- **Priority:** P0

### Recommendation R-2: remove the absent W11 sentence from Task 10's check

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md`
- **Change:** drop the clause "the record still states that if the answers had been unfavourable W11 would keep timeouts manual" and cite the requirement text (`.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/source.md:249`) instead; anchor the decision-line search at the line start.
- **Verifier:** a search of `docs/designs/issue-watcher-live-test.md` for a line starting `Ruling:` finds exactly one.
- **Linked deviation(s):** D-2, D-8
- **Priority:** P0

### Recommendation R-3: replace the `git diff --stat` check with a baseline check

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261211-173805/TASK-WF-designSpec-20261211-173805.md`
- **Change:** take a baseline of the two docs files before Task 10 (a saved diff or a file hash, already containing the 61 uncommitted lines) and check that the change since then adds only lines; add a rule not to stash, check out or revert the docs files.
- **Verifier:** the diff against the baseline lists only additive lines in the two docs files.
- **Linked deviation(s):** D-3
- **Priority:** P0
