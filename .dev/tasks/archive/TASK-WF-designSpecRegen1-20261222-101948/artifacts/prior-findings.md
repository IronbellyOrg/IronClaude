```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.78
citations_total: 178
citations_revalidated: 178
citations_dropped: 1
citations_inferred: 9
citation_budget_policy: full_reread   # sampling is the default above 20 citations; every citation was re-read here
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): the plan for the faster Python 3.10 CI job (issue 1420)

## In plain words

Background: this report checks an 19-task plan (`.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md`) against the design it came from (`.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md`) and against the real files, before anyone builds it. Two reviewers on different model classes audited it, a debate merged their cards, and an independent check re-read the citations.
What each answer does: no answer is needed from a person to read this. This is the plan's second review (the first plan was regenerated once). The plan has 5 blocking findings, so the workflow route is a surgical repair of the plan text, at most 3 fix cycles; one item carries a planner choice (N-04: wire a baseline switch into the workflow, or change the requirement so the normal check mode is used).
Risks: following the plan as written would give invalid measurements and a green-looking serial lane: under parallel workers the single writer marks tests run by other workers as not run, the serial hook lane gets no completeness check, the S-04 trial batch includes speed tests and would be split into three pytest runs that overwrite one record, and the baseline step asks for flags the unchanged workflow cannot receive.

## Coverage

- Parsed requirement ids: 4 (REQ-1420001 to REQ-1420004); all 4 are matched to tasks by exact id. `coverage_pct` = 1.0.
- Inferred requirement rows (Pass 2): 52; union coverage `coverage_pct_union` = 0.8393; `S_dev_density` = 0.1607. The 9 unmatched rows are marked in the table below; the review judged most of them covered by other task text (see finding notes and the Tier 1 card), except where a merged finding says otherwise.
- `coverage_degraded: parsed-sparse` (inferred rows outnumber parsed rows because the spec labels its requirements FR-nnn and NFR-nnn, which the id pattern does not read). Tier 1 stop was forbidden; Tier 2 ran.
- Tier 2: reviewers haiku (analyzer) and opus (qa), executor class sonnet excluded, the panel engine fell back to the legacy rotation (`ExclusionExhausted`). Calibrated confidence of the merged base card (the opus qa card): 0.78; Tier 1 card: 0.71. Debate convergence 0.920. Sufficiency answer: {"question": "Do the debated findings alone make the plan implementable, so that its first hosted run is green and its first trial valid?", "answer": "No. The debated findings alone (N-01 to N-04, N-06 to N-12) do not make the first hosted run green or the first trial valid. N-05 (the S-04 manifest of about 4,400 explicit ids is split by the default xargs buffer into three pytest processes that overwrite one record folder; one S-04 record overwritten three times, measured here) is a blocking falsifier. N-20 (local gates run on Python 3.11 while CI is 3.10), N-19 (Task 6 cannot load the real hooks in a generated tree, or tests a stand-in) and N-18 (a controller timing file would double every timing total) are medium falsifiers. Checked and not falsifiers: the summary job's uv pip install pyyaml is enough to import tests.ci_support.lanes, because tests/__init__.py holds only a docstring and __version__ and no imports; the workflow edits of Task 12 keep the trigger branch lists that tests/identity/test_github_files_and_floors.py lines 58-66 read; the inventory walk matches pytest's collected file set apart from the module-level skip (N-09)."}

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | One shared core used by both readings: recorder, exclusion source, ledger, completeness check, fail-closed aggregation, serial-file guard, trial workflow. | source.md:19 | Task 17 (containment 0.632) |
| INF-002 | The recorder lives in `tests/conftest.py` hooks plus a helper module `tests/ci_support/record.py`, switched on only by a new option `--ci-record DIR`. | source.md:20 | Task 5 (containment 0.7) |
| INF-003 | Without the option nothing changes (local `make test`, plugin users). | source.md:20 | none (best Task 5, 0.556) |
| INF-004 | NFR-006 (no new dependency) | source.md:21 | none (best Task 1, 0.25) |
| INF-005 | The command-line tool is `scripts/ci_selection.py` | source.md:22 | Task 12 (containment 0.857) |
| INF-006 | Shards compute their own file list from committed inputs, so no big job output is passed around | source.md:23 | none (best Task 1, 0.5) |
| INF-007 | Only whole files are assigned to shards; no node-id slices. | source.md:24 | none (best Task 9, 0.571) |
| INF-008 | The committed timing record holds per-file totals plus per-item entries only for items at or above 1 s | source.md:25 | Task 9 (containment 0.769) |
| INF-009 | The trial workflow is a separate manual-only file `.github/workflows/ci-trial.yml` so the baseline workflow stays unchanged for comparison. | source.md:26 | Task 19 (containment 0.8) |
| INF-010 | `tests/conftest.py` builds `collect_ignore` from the `ignore-everywhere` entries (relative to `tests/`), replacing the literal list at lines 16-18. | source.md:32 | Task 2 (containment 0.882) |
| INF-011 | Static test (C8) asserts that every `serial-only` path appears as a literal `--ignore` in every parallel pytest command of `test.yml`, and that it appears in no shard list. | source.md:33 | Task 13 (containment 0.706) |
| INF-012 | raises a named error when `PYTEST_XDIST_WORKER` is set, before `REPO_ROOT`-relative files are touched | source.md:34 | Task 3 (containment 0.769) |
| INF-013 | It adds no collection pass and no `--collect-only`. | source.md:39 | Task 11 (containment 0.75) |
| INF-014 | only worker `gw0` (or the single process when xdist is off) writes the collected and deselected lists; each worker writes its own timing file `timing-<worker>.json`. | source.md:40 | Task 4 (containment 0.889) |
| INF-015 | the workflow uploads `DIR` as artifact `ci-record-<job>` | source.md:41 | Task 1 (containment 0.714) |
| INF-016 | the budget for the in-job step is fixed before candidate timing results (proposed 10 s, D13) | source.md:42 | Task 19 (containment 0.667) |
| INF-017 | For `keep` the fields `protection_lost`, `why_roi_too_low` and `revert_path` hold the literal `not applicable (keep)`. | source.md:46 | Task 8 (containment 0.923) |
| INF-018 | The first change that lands C5 carries one `keep` row for every node id that the big job and a swarm lane both collect today | source.md:47 | Task 10 (containment 0.938) |
| INF-019 | `K` is capped at the file count so no shard is empty | source.md:51 | Task 9 (containment 1.0) |
| INF-020 | a stale record never omits a test (FR-022) | source.md:54 | none (best Task 1, 0.429) |
| INF-021 | It reads only files (never imports tests, never runs `--collect-only`). | source.md:57 | Task 10 (containment 1.0) |
| INF-022 | Every in-job phase prints its own elapsed seconds so FR-013's budget is checkable. | source.md:66 | Task 10 (containment 0.636) |
| INF-023 | Change to fail unless every needed job reports exactly `success`; add every new per-push job to `needs` | source.md:70 | Task 12 (containment 0.846) |
| INF-024 | A job designed to be absent on some events (a merge-only lane) is never in the `needs` of a per-push aggregator; it has an explicit event policy. | source.md:72 | none (best Task 10, 0.538) |
| INF-025 | the gate requires one complete record per expected shard (artifact present and named for the commit, run attempt and shard) | source.md:73 | Task 10 (containment 0.643) |
| INF-026 | A static test (C8) asserts the install and sync steps equal those of the `test` job so the arms stay comparable. | source.md:78 | Task 14 (containment 0.615) |
| INF-027 | The implementer never starts hosted runs at will (spec section 6). | source.md:79 | none (best Task 6, 0.5) |
| INF-028 | `make test` stays `uv run pytest` (Makefile line 15) and runs the full kept suite with no recorder. | source.md:85 | Task 16 (containment 0.714) |
| INF-029 | an upload step for that folder and, as last step, `python scripts/ci_selection.py check --phase job` | source.md:92 | Task 12 (containment 0.923) |
| INF-030 | The existing `lint` job's serial hook step (`test.yml` lines 137-142) is unchanged. | source.md:94 | Task 12 (containment 0.846) |
| INF-031 | L is the longest test-running shard; the gate job is never L (FR-001, spec section 2). | source.md:111 | none (best Task 11, 0.571) |
| INF-032 | Exit codes: 0 ok, 1 check failed, 2 unreadable input. | source.md:125 | Task 7 (containment 1.0) |
| INF-033 | no change mixes a test cut with a CI restructure, NFR-015 | source.md:128 | none (best Task 2, 0.375) |
| INF-034 | the portfolio stays at exactly ten | source.md:143 | Task 15 (containment 0.75) |
| INF-035 | Each retained strategy is its own change with its own before/after runs and is revertable alone. | source.md:146 | Task 19 (containment 0.7) |
| INF-036 | every recorded job sets an environment variable `CI_LANE` to its lane name | source.md:203 | Task 12 (containment 1.0) |
| INF-037 | a static test asserts every job that runs `scripts/ci_selection.py` has a setup step before it | source.md:204 | Task 13 (containment 1.0) |
| INF-038 | Decision: the serial step IS recorded. | source.md:205 | Task 17 (containment 1.0) |
| INF-039 | the withheld or incomplete current-run record stays red whatever the ledger says | source.md:206 | Task 10 (containment 1.0) |
| INF-040 | Do NOT add an exemption inside `scripts/staging_parity.py` | source.md:207 | Task 14 (containment 0.714) |
| INF-041 | the controller writes no `record.json` | source.md:208 | Task 4 (containment 1.0) |
| INF-042 | the recorder stores for every deselected item its marker names | source.md:209 | Task 4 (containment 0.833) |
| INF-043 | The record upload and the `check --phase job` step get `if: ${{ !cancelled() }}` | source.md:213 | Task 12 (containment 0.875) |
| INF-044 | they delete the variable themselves where they need it absent and set it where they need it present | source.md:214 | Task 4 (containment 0.9) |
| INF-046 | accepts a record of an earlier attempt of the same run id and commit for a job whose result is `success` | source.md:216 | Task 10 (containment 1.0) |
| INF-047 | `if-no-files-found: error` | source.md:217 | Task 12 (containment 1.0) |
| INF-048 | fails when fewer records than expected (including zero) are found | source.md:218 | Task 10 (containment 0.857) |
| INF-049 | every planned command that needs node ids uses `-qq` (or the recorder) | source.md:219 | Task 10 (containment 0.625) |
| INF-050 | the record gets an outcome `not-run` for them | source.md:220 | Task 4 (containment 1.0) |
| INF-051 | The summary phase takes `--event NAME` | source.md:221 | Task 10 (containment 0.8) |
| INF-052 | the hand-over runbook is split into steps before the merge | source.md:222 | Task 19 (containment 0.833) |
| INF-053 | The trial workflow reads the manifest ids line by line | source.md:223 | Task 14 (containment 1.0) |

POSTSCRIPT: INF-045 dropped by the evidence validator: the quote is verbatim at source.md:215 but it states a background fact (that `scripts/ci_selection.py` is linted by nothing in CI); the requirement on that line is a different clause (the last code task runs ruff on the script). `coverage_pct_union`, `unmapped_requirements_union` and `S_dev_density` below were recomputed over the surviving union.

## Findings

### Finding N-01 (Blocking): Under xdist, worker gw0 writes the only record.json and marks every test run by another worker as not-run, so every baseline taken under xdist is rejected

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:75
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:154 (a baseline record holding any not-run id is rejected); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:47 (the big job runs -n auto); /home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/xdist/remote.py:208-235 (a worker runs only the items it takes from its queue); /home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/xdist/dsession.py:109-112 (the controller never collects); /home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/xdist/dsession.py:347-350 (the controller re-fires every worker's report)
- **Claim:** [INFERRED] Task 4 (plan:75) lets only a process in which pytest_collection_finish fired, and that is either not under xdist or the worker gw0, write the collected and deselected lists; every worker writes its own timing file; and at session end every collected id that has no report gets the outcome not-run. Under xdist every worker collects the whole selection (spec:40) but runs only the items it takes from its queue (xdist remote.py:208-235), so the reports gw0 sees are those of its own share only; the controller never collects (dsession.py:109-112) and is the only process that sees every report (dsession.py:347-350). In the big job (test.yml:47, -n auto; test.yml:41-42 says 4 workers on public-repo runners) roughly three quarters of the collected ids, on an even split, would get not-run in the record that gw0 writes. Task 10 (plan:154) then rejects any baseline record that holds a not-run id. Task 4's tests run without xdist (plan:78), and Task 6 (plan:100) checks only the collected list, that the controller did not overwrite it and one timing file per worker, so no acceptance check catches this. The finding rests on the installed pytest-xdist 3.9.0 source and the plan text; no run reproduced it and the version the runner resolves is unobserved.
- **Consequence:** Blocking (Decision). Affected action: the before-and-after outcome comparison of Task 10 (plan:161, REQ-1420003) and the instrumented baseline of the runbook (plan:291, plan:295). Every baseline taken under xdist (the big job) would be rejected as a comparison input by the rule at plan:154, and the outcome counts in its record would be wrong. Fixing this changes the writer and outcome rules of Task 4 and an acceptance check of Task 6.
- **Source:** V2 F1 + V1 reviewer-1-01 (C-001)

### Finding N-02 (Blocking): The serial hook lane gets recording and upload but no job-phase check, and the acceptance line that the serial record lists the tests of its file is missing

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:187
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:92 (every test-running job gets a recording, an upload and, as last step, check --phase job); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:205 (fix M-03: acceptance check that the serial record lists the tests of tests/cli/test_verify_sync_hooks.py); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:154 (the summary phase and the job phase check different things); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:201 (the static test only checks conditions on the check --phase job steps that exist)
- **Claim:** Task 12 (plan:187) adds CI_LANE, --ci-record and an upload step to the serial step of the lint job, but no check --phase job --lane lint-serial step, although the design makes the job check the last step of every test-running job (spec:92). The first review's fix M-03 asks for an acceptance check that the serial record lists the tests of tests/cli/test_verify_sync_hooks.py (spec:205); no acceptance bullet states it, and Task 10's bullet at plan:160 (the check passes on real records for the swarm lanes and the serial file) implies it at most. The static test at plan:201 asserts conditions on the check steps that exist, without requiring a check step for every recorded lane. The summary phase (plan:154) still requires the serial record, but it does not run the job-phase rules (an unexplained deselection, a new ignore, collected ids that differ from the planned files).
- **Consequence:** Blocking (Missing). Affected action: the job-phase check of the lint-serial lane (check --phase job --lane lint-serial) and the serial-lane part of REQ-1420003. The serial lane can upload a record and leave the required result green despite a selection change that the design requires the job check to reject, and the explicit M-03 acceptance line is absent. The qa card first graded this medium because the summary phase still requires the serial record; that catches a missing file, not a changed serial selection, and the qa advocate conceded blocking in Round 1.
- **Source:** V1 reviewer-1-02 + V2 F2 (C-002, X-001)

### Finding N-03 (Blocking): The S-04 batch is every other collected id of the guard file, which pulls in speed tests that the design excludes

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:231
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:135 (S-04 is the non-speed items of the same file); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:134 (S-03 is the four test_speed_large_commands cases); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:3 (four tests call the speed timer); /home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_guard.py:1326-1360 (the deliberately slowed control test_speed_large_limit_catches_10x_slower_guard); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:235 (the acceptance checks only the four large-command ids)
- **Claim:** Task 15 (plan:231) writes S-03 as the four test_speed_large_commands node ids and S-04 as "every other collected id" of tests/hooks/test_launch_level_guard.py, as explicit node ids. The design defines S-04 as the non-speed items of that file (spec:135), not the complement of the four benchmark cases. The file also holds other speed tests: the four callers of the speed timer (spec:3 names test_speed_empty_store, test_speed_stale_store, test_speed_governed and test_speed_large_commands) and the deliberately slowed control test_speed_large_limit_catches_10x_slower_guard, parametrized over the large commands (test_launch_level_guard.py:1326-1360). All of these except the four large-command cases enter the S-04 batch. The acceptance at plan:235 only checks that the four large-command ids are absent from S-04, so it still passes.
- **Consequence:** Blocking (Decision). Affected action: the saved S-04 manifest of Task 15 and its acceptance check (plan:234, plan:235), and the attribution of benchmark time in the S-04 trial (REQ-1420004). The saved batch differs from the experiment the design defines, and benchmark work is attributed to the wrong strategy.
- **Source:** V1 reviewer-1-05 (C-008)

### Finding N-04 (Blocking): The runbook's baseline runs pass --baseline and --durations=0 to a workflow that has no way to receive them

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:291
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:8 (workflow_dispatch has no inputs); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:47 (no --durations=0); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:187 (Task 12 leaves the triggers at lines 3-8 unchanged and adds no --baseline); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:227 (fix M-19: baseline runs pass --baseline); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:174 (the baseline step with the frozen output flags and --durations=0)
- **Claim:** Task 19 (plan:291) asks for at least three runs of the unchanged workflow on one fixed commit with --ci-record and --durations=0, passing --baseline to the check. After Task 12 (plan:187), test.yml has no dispatch input (test.yml:8 is a bare workflow_dispatch and Task 12 leaves the triggers unchanged), no --durations=0 (test.yml:47; Task 12 keeps the pytest flags and only appends --ci-record) and no --baseline on its check step. The step cannot be run without editing the workflow, which contradicts "unchanged"; the first review's note M-19 (spec:227) is carried in words only. Dissent carried: the qa advocate held medium, because the baseline can still be started (a bare dispatch), per-test times come from the recorder's timing files and job times from saved gh run view files, --baseline only changes a red check into "recorded, not evaluated" (plan:154), and adding --durations=0 only to baseline runs would itself change the output flags between baseline and final runs (spec:174). The lead ruling graded it blocking because either way of correcting it changes a named check or required behaviour.
- **Consequence:** Blocking (Decision). Affected action: the baseline step of the runbook (Task 19, plan:291; its acceptance at plan:294 requires every command to be named by its real path) and the --baseline requirement of M-19. The coordinator cannot follow the step as written, and if the baseline check is red the baseline run fails instead of being "recorded, not evaluated".
- **Source:** V2 F4 (C-009), lead ruling

### Finding N-05 (Blocking): The S-04 manifest of about 4,400 explicit ids is split by the default xargs buffer into three pytest processes that overwrite one record folder

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:217
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:231 (S-04 written as explicit node ids, one per line); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/adversarial/adversarial/debate/round2.5-faultfinder.md:74 (INV-007, measured in the probe); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/adversarial/adversarial/debate/round3-V1.md:9 (V1 reproduced the three-batch split); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/adversarial/adversarial/debate/round3-V2.md:19 (V2 re-measured the buffer and the id list); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.venv/lib/python3.11/site-packages/_pytest/config/argparsing.py:509 (local pytest 9.2.0 accepts an argument file with the @ prefix)
- **Claim:** The trial workflow (Task 14, plan:217) permits reading the manifest with xargs and a newline delimiter and passes one fixed --ci-record "$RUNNER_TEMP/ci-record"; Task 15 (plan:231) writes S-04 as explicit node ids. Measured in the probe: the guard file collects 4,422 ids that take 350,278 bytes one per line; xargs --show-limits reports a command buffer of 131,072 bytes; piping the id list through default xargs with a newline delimiter started three pytest processes (1,660, 1,646 and 1,116 ids), while -s 1000000 gave one process with all 4,422. S-04 (every id except a handful) is about the same size. The three processes each write record.json and timing-gw*.json into the same folder. Both advocates voted FIX at blocking in Round 3.
- **Consequence:** Blocking (Decision). Affected action: the S-04 trial (the Task 14 workflow and the Task 15 manifest) and the runbook's evidence for REQ-1420004 (plan:295). The uploaded record holds only the last third, so the S-04 outcome comparison, the timings and the arm time (which also includes three xdist start-ups) silently cover about a third of the batch. The step still fails when any chunk fails (xargs exits 123), so this is a silent measurement error, not a false green.
- **Source:** probe INV-007 (two blocking FIX votes)

### Finding N-06 (Medium): Fix M-22 (whether an upload sets overwrite on a re-run) is not carried, and the coverage matrix has no rows for the notes M-19 to M-23

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:187
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:227 (notes M-19 to M-23, M-22 asks whether overwrite is set); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:100 (the only overwrite in the plan, about the controller); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/artifacts/coverage-matrix.json:286-290 (the inferred requirement list ends at INF-053, which cites spec:223)
- **Claim:** [INFERRED] Fix M-22 (spec:227) says the task must say whether overwrite: true is set when a failed job is re-run. The plan never mentions it: the only "overwrite" in the plan (plan:100) is about the controller, and the upload settings listed in Task 12 (plan:187) are name, path, if-no-files-found and if. The coverage matrix's inferred requirement list ends at INF-053, which cites spec:223 (coverage-matrix.json:286-290), so the notes at spec:225-227 (M-19 to M-23) were never matched, which is how this was missed. Whether a re-run job that uploads an artifact name again fails depends on the upload action, whose behaviour was not run here; both advocates agreed that a retry failure is unproven, so the claim rests on the missing declaration and the missing coverage rows.
- **Consequence:** The partial re-run path that the M-11 decision depends on (spec:216) may fail in a hosted run if the upload action rejects a repeated artifact name, and the earlier-attempt rule could then never turn green. The coverage figure overstates how much of the spec's fix section the plan meets.
- **Source:** V2 F3 + V1 reviewer-1-08 (C-003)

### Finding N-07 (Medium): The trial workflow declares the inputs dist and shards but runs a fixed -n auto single job that uses neither

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:217
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:77 (the inputs strategy, arm, manifest, dist and shards); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:128 (the candidate arm differs from the baseline arm by the change under test); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:132-133 (S-01 changes a workflow flag, S-02 a matrix in the trial workflow); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:291 (the runbook promises the ten trials through this workflow)
- **Claim:** Task 14 (plan:217) declares the inputs strategy, arm, manifest, dist and shards, but its single job runs one fixed pytest command with -n auto and never uses dist (load or worksteal) or shards (the Reading A search); the static test it adds checks the trigger, the name and the install steps only. The runbook promises the ten trials through this workflow (plan:291). Graded medium, not blocking, because a candidate commit may carry the change under test, and the two strategies that would use these inputs (S-01 and S-02, spec:132-133) name workflow changes as the candidate's own code (spec:128). V1 held blocking in Round 1 and conceded medium in Round 2.
- **Consequence:** Setting dist or shards when a trial is started changes nothing, so a coordinator who relies on the inputs gets a run that does not test what they chose, and the static acceptance checks of Task 14 still pass.
- **Source:** V1 reviewer-1-03 (C-006, X-004)

### Finding N-08 (Medium): The runbook regenerates timings.json after the baseline although the spec says the timing record is frozen from the first baseline

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:291
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:122 (frozen from the first baseline to the last final run); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:174 (the delivery sequence regenerates the record after the baseline); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:141 (timings.json is created as a valid file with empty files and slow_items; partition is its reader); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:154 (the summary phase reads no timing fingerprint)
- **Claim:** The runbook (plan:291) takes the instrumented baseline first and then regenerates tests/ci_support/timings.json with the timings subcommand, while the spec says the record is frozen from the first baseline to the last final run (spec:122) and its own delivery sequence regenerates it after the baseline (spec:174), so following that sequence does not resolve the conflict. The lead ruling is medium: timings.json starts as an empty valid file (plan:141), so a literal freeze from the first baseline would freeze an empty file; its only reader is partition, which the live workflow never calls (the split graph is a held-back draft, plan:276, and the trial workflow runs a fixed -n auto, plan:217); both arms of a trial are on the same commit (spec:128); and nothing compares the timing fingerprint (plan:154 and plan:170 read none). V1 held blocking, narrowed to the comparison procedure, and did not establish an automatic rejection or a change in one-job placement.
- **Consequence:** A required runbook order contradicts the spec's freeze rule, so baseline and later records may carry different timing fingerprints. No measured value, check outcome or verdict word changes, so the conflict is carried as a wording and order fix in the runbook.
- **Source:** V1 reviewer-1-04 (C-007, A-003)

### Finding N-09 (Medium): The job check's rule that collected ids must match the planned files has no case for a file that collects zero ids on the runner

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:160
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/vcs/test_precommit_spike.py:24-25 (skips the whole module when pre-commit is not on PATH); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:154 (the job phase fails when collected ids differ from the planned files); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:115 (the inventory is a directory walk); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:193 (the design names a check that is red on day one as a biggest risk)
- **Claim:** [INFERRED] The big lane's planned files are every test_*.py file under the test paths minus the exclusions (the directory walk of Task 7, plan:115), and the job phase fails when the collected ids differ from them (plan:154). A file skipped at module level collects no ids: tests/vcs/test_precommit_spike.py skips the whole module when pre-commit is not on PATH (test_precommit_spike.py:24-25). The probe compared the inventory walk (1,006 files) with the file set of a full --collect-only -qq run and found this file to be the only difference. Task 10 proves "its first run is green" only on local records (plan:160), where pre-commit may be present, so a mismatch that exists only on the runner passes the local acceptance. This is a gap in the completeness rule, not an observed hosted failure.
- **Consequence:** Following the plan can pass every local check while the first hosted big-job check is red, the day-one risk the design names (spec:193).
- **Source:** V2 F5 (C-010)

### Finding N-10 (Medium): The ci-lane target runs the lane's approved list, which Task 1 never fills for the per-push lanes, while its acceptance expects a marker selection

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:248
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:35 (approved_assignment is named but not filled); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:251 (the acceptance is the same ids as pytest tests/swarm -m imm); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:119 (the lane table fields selection and approved_assignment); /home/coder/workspaces/worktrees/IronClaude/issue-1420/pyproject.toml:108 (testpaths)
- **Claim:** Task 16 (plan:248) says ci-lane prints and runs "the approved list of that lane" with uv run pytest. Task 1 (plan:35) gives each lane a selection (paths, and marker expressions for the swarm lanes) and names an approved_assignment field, but fills no value for the four per-push lanes. An empty list passed to uv run pytest falls back to testpaths (pyproject.toml:108) and runs the whole suite, and a list of files without -m imm cannot match the acceptance at plan:251.
- **Consequence:** Either the acceptance check at plan:251 fails, or the implementer quietly changes the target to use the selection, and an empty selection would start the whole suite.
- **Source:** V2 F6 (C-011)

### Finding N-11 (Medium): The plan phase used by make ci-check has no rule for a marker-selected lane at file level, so the acceptance of 0 on the current tree may be impossible

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:251
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:61 (the plan phase fails when a test file is in two lanes unless ledger rows account for the overlap at node level; it reads only the lane table, the ledger and the inventory); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:154 (the seeded keep rows); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:35 (the swarm lanes select tests/swarm/ by path and by marker expression)
- **Claim:** [INFERRED] The plan phase reads no records and imports no tests (spec:61, plan:154). Every file under tests/swarm is in the big lane and, by path, in both swarm lanes (plan:35). The seeded keep rows (plan:154) cover only the ids that the big job and a swarm lane both collect: -m imm keeps 84 ids and -m inv 107, with no overlap between them (probe INV-010), so 191 of about 3,338 ids, and swarm files with no such ids are "in two lanes" with no ledger row. The plan does not say how a marker-selected lane maps to files. This rests on the plan text, since the plan phase is not built.
- **Consequence:** "make ci-check exits 0 on the current tree" (plan:251) is either red or met only by a rule the implementer invents.
- **Source:** V2 F7 (C-012)

### Finding N-12 (Medium): The seeded keep rows need an approver who does not exist yet when they are written

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:154
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:127 (validation rejects a keep row without an approver); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:46 (the ledger row fields include approver and approval_link)
- **Claim:** Task 10 (plan:154) seeds the keep rows with "the approver as the reviewer of the pull request that lands this change", but that reviewer is unknown when the implementer writes the file, and ledger --validate requires the approver field on a keep row (Task 8, plan:127). The implementer has to write a name that is not yet true or a placeholder that the validation accepts.
- **Consequence:** There is a risk of a made-up approval record in the ledger, which the design uses as the record of who approved each action (spec:46). The plan does not make a fabricated approval inevitable; it leaves the choice to the implementer.
- **Source:** V2 F8 (C-013)

### Finding N-13 (Medium): The exclusions list in lanes.yaml mixes a tests-relative path and a repository-relative path with no stated base for the missing-path check and the inventory subtraction

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:35
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:47 (collect_ignore needs the tests-relative form); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:115 (the inventory removes exclusion paths from repository-relative paths); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:201 (the serial path is a literal repository-relative --ignore); /home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/conftest.py:16-18 (collect_ignore is tests-relative)
- **Claim:** Task 1 (plan:35) stores sprint/test_property_based.py "relative to tests/" and tests/cli/test_verify_sync_hooks.py relative to the repository root in the same exclusions list, and asks the loader to warn on a missing path without saying which base it checks against. Task 2 (plan:47) needs the tests-relative form for collect_ignore (tests/conftest.py:16-18 is tests-relative), Task 7 (plan:115) removes exclusion paths from repository-relative inventory paths, and Task 13 (plan:201) needs the serial path as a literal repository-relative --ignore.
- **Consequence:** A missing-path check on one base warns falsely for the other entry, and the first real ignore-everywhere entry added later is not removed from the inventory (sprint/... never matches tests/sprint/...), so the plan and job checks would count a file that pytest ignores. Today the only tests-relative entry points at a folder that does not exist (plan:35), so no current check or count changes.
- **Source:** probe INV-001

### Finding N-14 (Medium): The marker evaluator of the job phase is silent for lanes without a marker expression (big and lint-serial)

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:154
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:35 (marker expressions only for swarm-imm and swarm-inv; marker_expression(lane) exposed for every lane); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:157 (job-phase dry runs); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:159 (the job phase accepts and rejects deselected ids of a swarm leg); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:47 (the big job command)
- **Claim:** Task 1 (plan:35) gives marker expressions only to swarm-imm and swarm-inv and exposes marker_expression(lane) for every lane. Task 10 (plan:154) accepts a deselected id when the lane's marker_expression evaluates to false over that id's marker names. For big and lint-serial the expression is absent, and the plan does not say what the evaluator returns then. An evaluator that treats an absent or empty expression as false accounts for every deselected id, so an unledgered -k or --deselect added to the big job command (test.yml:47) would pass the job check silently. The job-phase cases (plan:157, plan:159) cover only a swarm leg. Dissent carried: V1 disputed the finding because plan:154 already says an id deselected by -k or --deselect is never accounted for by a marker expression and needs a ledger row; V2 voted FIX at medium because the plan names no behaviour for an absent expression.
- **Consequence:** A future unledgered deselection in the big or serial lane could pass the job check. Today neither lane deselects anything, so no current outcome changes.
- **Source:** probe INV-004 (split vote)

### Finding N-15 (Medium): An empty manifest runs the whole suite and a header line becomes a path argument in the trial workflow's line-by-line reader

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:217
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:231 (the S-01 and S-02 manifests carry a header line); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:58 (the serial guard stops collection with a named error); /home/coder/workspaces/worktrees/IronClaude/issue-1420/pyproject.toml:108 (testpaths); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/adversarial/adversarial/debate/round3-V2.md:17 (V2 repeated the empty-input run)
- **Claim:** Task 14 (plan:217) allows reading the manifest with xargs and a newline delimiter and says only that the serial file is filtered out; Task 15 (plan:231) gives the S-01 and S-02 manifests a header line saying the remainder set is pending. Run in the probe (and repeated in Round 3): printing nothing into xargs with a newline delimiter and an echo command printed the echo line, so GNU xargs runs the command once with no arguments when its input is empty. An empty or fully filtered manifest therefore runs pytest with no paths, which falls back to testpaths (pyproject.toml:108), the whole suite under -n auto with no --ignore, where the serial guard of Task 3 (plan:58) stops collection with its named error. A header line passed through unfiltered becomes a path argument that pytest cannot find.
- **Consequence:** Both make a trial red for a reason unrelated to the strategy, and the first costs a full-suite start. The failures are loud red runs, not wrong numbers.
- **Source:** probe INV-005

### Finding N-16 (Medium): The trial command omits --maxfail=3 although the design says it stays in every job

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:217
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:169 (--maxfail=3 and --tb=short stay in every job); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:78 (the trial command of the design); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:47 (the real job has --maxfail=3)
- **Claim:** The traceability row of the design (spec:169, requirements NFR-009 and NFR-012) says --maxfail=3 and --tb=short stay in every job, and the real job has --maxfail=3 (test.yml:47). The trial command of Task 14 (plan:217, copied from spec:78) is -v --tb=short --color=yes -n auto --durations=0 --ci-record, with no --maxfail=3. Both arms omit it, so they stay comparable with each other, but a candidate that breaks tests runs to the end instead of stopping after three failures as the real job would, so the trial time is not the time the real job would show. Dissent carried: V2 voted ACCEPT_RISK because running to completion is arguably required (plan:154 rejects a baseline holding not-run ids) and the plan only fails to say why the trial differs from the traceability row.
- **Consequence:** Trial times for a breaking candidate do not match the real job's failure behaviour, or the difference is undocumented.
- **Source:** probe INV-006 (split vote)

### Finding N-17 (Medium): The output of --collect-only -qq ends with a blank line and a summary line that a line-by-line reader turns into a bogus id

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:26
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/pyproject.toml:112-116 (addopts has -v); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:154 (the keep rows are seeded from two collect-only runs); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:170 (ids are read line by line because they may contain spaces); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:231 (the manifests are built from collect-only runs)
- **Claim:** The plan correctly requires -qq for node-id output (plan:26) because pyproject.toml:112-116 adds -v. Run in the probe: the output of tests/swarm -m imm --collect-only -qq ends with an empty line and the line "84/3338 tests collected (3254 deselected) in 1.15s". Read line by line (plan:170), that summary line becomes one bogus id, which trials --verify would report as not collecting and which a ledger seed (plan:154) would turn into a row. The seed counts themselves are sound (84, 107 and 0 for both, so the two legs are disjoint and the overlap with the big job is 191 ids). Dissent carried: V2 held this a note because the Task 10 green-check acceptance (plan:160) and the Task 15 verify acceptance (plan:234) would catch a bad row or manifest line.
- **Consequence:** A bogus ledger row or manifest line fails an acceptance check late, instead of the builder skipping the footer once.
- **Source:** probe INV-010 (split vote)

### Finding N-18 (Medium): The conftest hooks also run in the xdist controller, so a controller timing file would double every total that timings --from sums

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:75
- **Evidence:** /home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/xdist/dsession.py:347-350 (the controller re-fires every worker's report through pytest_runtest_logreport); /home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/xdist/dsession.py:109-112 (the controller never collects); /home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/xdist/remote.py:296-305 (each worker handles its own reports); /home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/xdist/remote.py:440 (workerinput is set in the worker process); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:141 (timings --from totals every timing-*.json); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:100 (Task 6 checks one timing file per worker)
- **Claim:** [INFERRED] The conftest hooks of Task 5 (plan:87) run in the xdist controller as well: it re-fires every worker's report through pytest_runtest_logreport (dsession.py:347-350) and never collects (dsession.py:109-112), while each worker also handles its own reports (remote.py:296-305). Task 4 (plan:75) says the controller writes no record.json but is silent on timing files, and its identity rule (not under xdist, or the worker gw0, read from config.workerinput) makes the controller, which has no workerinput (xdist sets it in the worker, remote.py:440), look like a single process, which must write a timing file. timings --from sums every timing-*.json in the folder (plan:141). Grade carried: V2 voted blocking, V1 medium, and the lower grade carries; V1's reason is that doubled totals are a possible implementation error, not a mandated result. Read from the installed xdist source, not run.
- **Consequence:** A controller timing file holding all items would double every per-file total and worker-second figure that timings --from sums (plan:141) and that the budget table uses (plan:170); the shard assignment hash may survive because all files double together, but the measured numbers would be wrong. Task 6's "one timing-<worker>.json per worker" (plan:100) need not catch an extra controller file.
- **Source:** probe INV-011

### Finding N-19 (Medium): Task 6 runs --ci-record on a generated tree outside the repository's conftest chain, so the option is unknown or a stand-in is tested

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:100
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:87 (the option and the thin hooks are registered in tests/conftest.py); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:78 (Task 4 writes a conftest into the inner tree, a stand-in for the hooks); /home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/conftest.py:31 (the existing pytest_addoption)
- **Claim:** [INFERRED] Task 5 (plan:87) registers --ci-record and the thin hooks in tests/conftest.py. Task 6 (plan:100) runs pytest -n 2 --ci-record on "a small generated test tree" in a subprocess. A tree generated outside the repository does not have tests/conftest.py among its ancestor conftests (standard pytest conftest discovery, not run here), so the option is unknown there and pytest stops with a usage error. Task 4 solves the same problem by writing a conftest into the inner tree (plan:78), which, copied here, would test a stand-in and not the controller-plus-worker behaviour of the real hooks (N-18). The plan does not say how the subprocess loads the real hooks. Dissent carried: V1 disputed the finding because the plan never requires the tree to be outside the repository and a tree generated below tests would load the real conftest by ordinary discovery.
- **Consequence:** Either Task 6 cannot pass as written, or it passes without testing the wiring that runs in the big CI job.
- **Source:** probe INV-012 (split vote)

### Finding N-20 (Medium): Local gates run on Python 3.11 while CI runs Python 3.10, and the selected ruff rules do not flag 3.11-only names

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:25
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:22 (Python 3.10; the same value at lines 67, 93 and 163); /home/coder/workspaces/worktrees/IronClaude/issue-1420/pyproject.toml:177 (ruff target-version py310); /home/coder/workspaces/worktrees/IronClaude/issue-1420/pyproject.toml:197 (the selected rule groups E, F, I, N, W, TID); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:187 (the summary job runs scripts/ci_selection.py under Python 3.10)
- **Claim:** [INFERRED] The plan rules out only tomllib for Python 3.10 (plan:25), and every local acceptance command uses uv run, which printed Python 3.11.15 in this checkout (probe). Every CI job sets Python 3.10 (test.yml:22, 67, 93, 163) and Task 12 runs scripts/ci_selection.py under 3.10 in the summary job (plan:187). pyproject.toml:177 sets ruff target-version py310, but the selected rule groups (pyproject.toml:197) do not flag standard-library names that exist only from 3.11. A 3.11-only name in the new script or helpers (for example datetime.UTC, hashlib.file_digest, enum.StrEnum or typing.Self, from Python documentation not run here) passes every local gate and first fails on the hosted runner. Dissent carried: V1 voted ACCEPT_RISK because the plan already requires the CI interpreter, and V2 noted that the pull request's own CI would show the failure before any merge.
- **Consequence:** The first hosted run can be red for a reason that no local gate shows, in the big job's unit tests or in the summary check.
- **Source:** probe INV-013 (split vote)

### Finding N-21 (Note): Two docs carry test.yml line anchors that shift after Task 12, and release-procedure.md is in no task

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:260
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/docs/developer-guide/test-suite-and-ci.md:53-57 (the jobs table with the anchors test.yml:11-47, 49-80, 82-142, 144-189 and 191-200); /home/coder/workspaces/worktrees/IronClaude/issue-1420/docs/developer-guide/test-suite-and-ci.md:62 (anchors test.yml:44-45,137-142); /home/coder/workspaces/worktrees/IronClaude/issue-1420/docs/developer-guide/release-procedure.md:278 (anchor test.yml:3-7,191-200 for the test-summary job)
- **Claim:** test-suite-and-ci.md rows 53 to 57 cite test.yml:11-47, 49-80, 82-142, 144-189 and 191-200, and row 57 says the test-summary job "fails if any failed or was cancelled"; line 62 cites test.yml:44-45,137-142. release-procedure.md:278 cites test.yml:3-7,191-200. Task 12 (plan:187) adds steps to the jobs and so moves these ranges, and it makes skipped a failure. Task 17 (plan:260) already orders an update of the page's jobs table and a description of the fail-closed aggregation, so the old row is not left in place by the plan's text; what remains is the anchors on true statements, and no task names release-procedure.md.
- **Consequence:** After the change the two pages cite the wrong lines. A wrong anchor on a true statement is a note: no requirement depends on it.
- **Source:** V1 reviewer-1-07 + V2 F9 (C-004, X-002)

### Finding N-22 (Note): The local ruff run of Task 17 comes before the last Python files and does not list tests/docs

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:260
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:274 (Task 18 depends on Task 17); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:276 (Task 18 creates tests/identity/test_reading_a_not_wired.py); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:102 (CI runs ruff check on src/ and tests/); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:106 (CI runs ruff format --check on src/ and tests/); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/source.md:215 (fix M-10: the last code task runs the local ruff checks)
- **Claim:** Task 17 (plan:260) runs ruff check and ruff format --check on scripts/ci_selection.py, tests/ci_support and tests/identity, and its own new docs test (tests/docs/test_test_suite_and_ci_page.py) is outside those paths. Task 18 depends on Task 17 (plan:274) and creates tests/identity/test_reading_a_not_wired.py (plan:276) after that run. The fix M-10 asks for the local run in the last code task (spec:215). CI lints all of tests/ (test.yml:102, 106), so the pull request would still catch both files; only scripts/ci_selection.py is outside CI's lint paths, and Task 17 lints it locally and Task 18 does not touch it.
- **Consequence:** A lint failure in a late test file would show up in CI instead of locally. No requirement depends on it.
- **Source:** V1 reviewer-1-06 + V2 F10 (C-005, X-003)

### Finding N-23 (Note): Baseline runs should be workflow_dispatch runs on a pinned branch, because for pull requests GITHUB_SHA is a merge commit

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:291
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:75 (the record commit is read from GITHUB_SHA); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:187 (the summary phase gets --commit with github.sha); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:4-8 (push, pull_request and workflow_dispatch)
- **Claim:** [INFERRED] Task 4 labels the record from GITHUB_SHA (plan:75) and Task 12 passes the same value to the summary phase (plan:187), so inside one run the two agree. Across runs: for a pull_request event GitHub sets that value to a generated merge commit, not the branch head (GitHub documentation, not run here), and the workflow fires on push, pull_request and workflow_dispatch (test.yml:4-8); the runbook asks for "at least three runs of the unchanged workflow on one fixed commit" without naming the event (plan:291). Dissent carried: V1 disputed it because no plan check compares the commit across runs.
- **Consequence:** Pull-request-triggered baseline runs could carry different merge commits if the base branch moves, so a commit-equality comparison between baseline and trial records would fail or be skipped. This is a runbook wording gap, not a defect in any check.
- **Source:** probe INV-002

### Finding N-24 (Note): A crashed gw0 leaves no record.json, and the check fails closed with a poor message

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:75
- **Evidence:** /home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/xdist/dsession.py:404-418 (a crashed worker is replaced by a clone with a new id); /home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/xdist/dsession.py:453-464 (the crash report is built in the controller); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:115 (exit code 2 for unreadable input); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:187 (the upload uses if-no-files-found: error)
- **Claim:** [INFERRED] xdist replaces a crashed worker with a clone that gets a new id (dsession.py:404-418) and builds the crash report in the controller only (dsession.py:453-464). Task 4 (plan:75) makes gw0 the only writer of record.json and does not say when it writes. If gw0 crashes and the write happens at session end, no record.json exists; the upload still succeeds because other workers' timing files are in the folder (if-no-files-found: error fires only when nothing at all is found, from action documentation not run here), and the job check then fails with "unreadable input" (exit 2, plan:115) instead of naming the crash.
- **Consequence:** The result stays red (fail-closed), so this is a diagnosis gap, not a false green.
- **Source:** probe INV-003

### Finding N-25 (Note): pytest_deselected fires from three places, so the recorder must extend its list, not assign it

- **Plan location:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:75
- **Evidence:** /home/coder/workspaces/worktrees/IronClaude/issue-1420/.venv/lib/python3.11/site-packages/_pytest/mark/__init__.py:244 (-k); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.venv/lib/python3.11/site-packages/_pytest/mark/__init__.py:292 (-m); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.venv/lib/python3.11/site-packages/_pytest/main.py:498 (--deselect); /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md:78 (the test of ids removed by -k, -m and --deselect)
- **Claim:** Local pytest 9.2.0 fires the pytest_deselected hook from three separate places: _pytest/mark/__init__.py:244 (-k), _pytest/mark/__init__.py:292 (-m) and _pytest/main.py:498 (--deselect). Task 4 (plan:75) describes deselected as a sorted list, and its test (plan:78) covers ids removed by -k, -m and --deselect without requiring them in one run. A recorder that assigns instead of extends keeps only the last call's items; a lane combining -m with --deselect would then lose the unledgered --deselect ids and the job check of plan:154 would not see them. Dissent carried: V1 disputed it because the plan never tells the recorder to assign and an implementation slip is hypothetical.
- **Consequence:** A test-strengthening gap: no current lane combines -m with --deselect, and one combined test case would catch the slip.
- **Source:** probe INV-008

## Recommendations

### Recommendation R-001: Under xdist, worker gw0 writes the only record.json and marks every test run by another worker as not-run, so every baseline taken under xdist is rejected

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-01)
- **Change:** Build the outcomes and the not-run ids from the union of all timing-<worker>.json files (each worker file then carries the outcome of every item that worker ran), in the check or in one merge step that reads every worker's report, and assign not-run only after that merge; keep the one-writer rule for record.json. Do not move the outcome write to the xdist controller: it conflicts with fix M-06 of the spec (spec:208, the controller writes no record.json). Add to Task 6 (extending plan:103) an assertion that after an -n 2 run the outcomes cover every collected id and show the correct outcome for every executed test.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-01 no longer appears
- **Linked deviation(s):** N-01
- **Priority:** P0

### Recommendation R-002: The serial hook lane gets recording and upload but no job-phase check, and the acceptance line that the serial record lists the tests of its file is missing

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-02)
- **Change:** In Task 12, add after the serial upload a step python scripts/ci_selection.py check --phase job --lane lint-serial --record "$RUNNER_TEMP/ci-record-serial/record.json" with if: ${{ !cancelled() }}. Add to Task 13 an assertion that every recorded lane has a job-check step, so that removing the serial step makes the static test fail. Add to Task 10 a bullet that the serial record's collected list equals the tests of tests/cli/test_verify_sync_hooks.py.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-02 no longer appears
- **Linked deviation(s):** N-02
- **Priority:** P0

### Recommendation R-003: The S-04 batch is every other collected id of the guard file, which pulls in speed tests that the design excludes

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-03)
- **Change:** Define S-04 as the non-speed ids of the file: list the speed-test ids to exclude (the four large-command ids, the slow-control ids and the other speed tests), build the S-04 manifest from the non-speed ids explicitly, and make the Task 15 acceptance reject every one of the excluded speed ids, not only the four large-command ids.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-03 no longer appears
- **Linked deviation(s):** N-03
- **Priority:** P0

### Recommendation R-004: The runbook's baseline runs pass --baseline and --durations=0 to a workflow that has no way to receive them

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-04)
- **Change:** Either (a) add a workflow_dispatch input (for example baseline) to test.yml in Task 12 that adds --baseline to the check step and --durations=0 to the pytest step, with a Task 13 assertion, or (b) change the M-19 requirement and the runbook to say that baseline runs use the normal check mode and that the recorder's timing files supply the per-test times, and drop --durations=0 from the baseline step. The planner chooses; option (a) makes the baseline's output flags differ from those of later runs unless the final runs carry them as well.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-04 no longer appears
- **Linked deviation(s):** N-04
- **Priority:** P0

### Recommendation R-005: The S-04 manifest of about 4,400 explicit ids is split by the default xargs buffer into three pytest processes that overwrite one record folder

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-05)
- **Change:** Require one pytest invocation per trial: pass the manifest through pytest's argument file (@file, one argument per line; present in local pytest 9.2.0 at argparsing.py:509, the CI version is unverified) or use xargs with an explicit -s large enough for the whole list, and have the recorder refuse to overwrite an existing record.json.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-05 no longer appears
- **Linked deviation(s):** N-05
- **Priority:** P0

### Recommendation R-006: Fix M-22 (whether an upload sets overwrite on a re-run) is not carried, and the coverage matrix has no rows for the notes M-19 to M-23

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-06)
- **Change:** State in Task 12 whether each upload sets overwrite: true and why, and add a Task 13 assertion for the chosen value. Make the partial re-run dry run of the runbook (plan:291) include uploading the same artifact name again. Add matrix rows for spec:225-227.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-06 no longer appears
- **Linked deviation(s):** N-06
- **Priority:** P1

### Recommendation R-007: The trial workflow declares the inputs dist and shards but runs a fixed -n auto single job that uses neither

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-07)
- **Change:** Wire the two inputs (dist passed to pytest; shards limited to a manual-only experiment kept apart from the live workflow) with a test that each input changes the command, or remove them and say in Task 14 and in the runbook that candidate commits carry the change under test.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-07 no longer appears
- **Linked deviation(s):** N-07
- **Priority:** P1

### Recommendation R-008: The runbook regenerates timings.json after the baseline although the spec says the timing record is frozen from the first baseline

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-08)
- **Change:** State the order in the runbook and in the spec reading: a profiling run, then regenerate timings.json and commit it, then take the matched baseline runs; and say that the freeze starts at that matched baseline.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-08 no longer appears
- **Linked deviation(s):** N-08
- **Priority:** P1

### Recommendation R-009: The job check's rule that collected ids must match the planned files has no case for a file that collects zero ids on the runner

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-09)
- **Change:** Define the comparison at file level: have the recorder also write the files whose collection was skipped (from pytest_collectreport with outcome skipped), have the job phase accept a planned file that was skipped as a whole, and add a unit case for a module-level skip.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-09 no longer appears
- **Linked deviation(s):** N-09
- **Priority:** P1

### Recommendation R-010: The ci-lane target runs the lane's approved list, which Task 1 never fills for the per-push lanes, while its acceptance expects a marker selection

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-10)
- **Change:** Write in Task 16 that ci-lane builds its command from the lane's selection (paths plus -m with the marker expression) and refuses an empty selection. Have Task 1 say what approved_assignment holds for the per-push lanes (an empty list, used only by later-trigger lanes).
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-10 no longer appears
- **Linked deviation(s):** N-10
- **Priority:** P1

### Recommendation R-011: The plan phase used by make ci-check has no rule for a marker-selected lane at file level, so the acceptance of 0 on the current tree may be impossible

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-11)
- **Change:** State in Task 10 that the plan phase assigns files only for path-selected lanes and treats marker-selected lanes as node-level only, checked in the job and summary phases. Add a unit case for a swarm file with no marked ids.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-11 no longer appears
- **Linked deviation(s):** N-11
- **Priority:** P1

### Recommendation R-012: The seeded keep rows need an approver who does not exist yet when they are written

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-12)
- **Change:** Allow an explicit pending value (for example "pending: reviewer of this pull request") that validation accepts only for keep rows and that check reports as pending, and add a runbook step to replace it with the real approver and the approval link.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-12 no longer appears
- **Linked deviation(s):** N-12
- **Priority:** P1

### Recommendation R-013: The exclusions list in lanes.yaml mixes a tests-relative path and a repository-relative path with no stated base for the missing-path check and the inventory subtraction

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-13)
- **Change:** Store every exclusion repository-relative and derive the tests-relative collect_ignore form in lanes.py, with a unit test for both forms (the equality that Task 2 checks at plan:50 stays true).
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-13 no longer appears
- **Linked deviation(s):** N-13
- **Priority:** P1

### Recommendation R-014: The marker evaluator of the job phase is silent for lanes without a marker expression (big and lint-serial)

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-14)
- **Change:** State that a lane without a marker expression accounts for no deselected id, and add that case to the job-phase tests (plan:157 and plan:159).
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-14 no longer appears
- **Linked deviation(s):** N-14
- **Priority:** P1

### Recommendation R-015: An empty manifest runs the whole suite and a header line becomes a path argument in the trial workflow's line-by-line reader

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-15)
- **Change:** The trial step drops blank and comment lines (the header line included), uses xargs --no-run-if-empty or fails on an empty list, and the trial workflow test of Task 14 (plan:217) asserts both.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-15 no longer appears
- **Linked deviation(s):** N-15
- **Priority:** P1

### Recommendation R-016: The trial command omits --maxfail=3 although the design says it stays in every job

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-16)
- **Change:** Add --maxfail=3 to the trial command, or record in Task 14 that trials deliberately run to completion and why.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-16 no longer appears
- **Linked deviation(s):** N-16
- **Priority:** P1

### Recommendation R-017: The output of --collect-only -qq ends with a blank line and a summary line that a line-by-line reader turns into a bogus id

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-17)
- **Change:** Every node-id builder stops at the first blank line of the -qq output, or keeps only lines that contain "::", stated once in the plan.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-17 no longer appears
- **Linked deviation(s):** N-17
- **Priority:** P1

### Recommendation R-018: The conftest hooks also run in the xdist controller, so a controller timing file would double every total that timings --from sums

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-18)
- **Change:** State which process writes timing and outcome data under xdist (either the controller alone or the workers alone, in line with the repair of N-01), and make Task 6 assert that the folder holds no timing file beyond one per worker.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-18 no longer appears
- **Linked deviation(s):** N-18
- **Priority:** P1

### Recommendation R-019: Task 6 runs --ci-record on a generated tree outside the repository's conftest chain, so the option is unknown or a stand-in is tested

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-19)
- **Change:** Say how the subprocess loads the real hooks: for example the generated tree's conftest imports the hook functions from tests.conftest with the repository root on sys.path, or the hooks move to an importable module that both the tests/conftest.py wrappers and the test use.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-19 no longer appears
- **Linked deviation(s):** N-19
- **Priority:** P1

### Recommendation R-020: Local gates run on Python 3.11 while CI runs Python 3.10, and the selected ruff rules do not flag 3.11-only names

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-20)
- **Change:** Task 17 runs the tests/ci_support tests once under a 3.10 interpreter (uv run --python 3.10, if uv can provide one here; unverified) and saves the summary line.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-20 no longer appears
- **Linked deviation(s):** N-20
- **Priority:** P1

### Recommendation R-021: Two docs carry test.yml line anchors that shift after Task 12, and release-procedure.md is in no task

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-21)
- **Change:** In Task 17, require the jobs table (lines 53-57 and 62) to be rewritten to the new line numbers and to the success-only rule, name row 57 in the acceptance, and add release-procedure.md:278 to the task with the new test-summary range.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-21 no longer appears
- **Linked deviation(s):** N-21
- **Priority:** P2

### Recommendation R-022: The local ruff run of Task 17 comes before the last Python files and does not list tests/docs

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-22)
- **Change:** Move the ruff run to the last code task (Task 18), or add tests/docs and the Task 18 file to Task 17's ruff paths.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-22 no longer appears
- **Linked deviation(s):** N-22
- **Priority:** P2

### Recommendation R-023: Baseline runs should be workflow_dispatch runs on a pinned branch, because for pull requests GITHUB_SHA is a merge commit

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-23)
- **Change:** The runbook names workflow_dispatch on a pinned branch for the baseline runs and says which commit field a comparison uses.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-23 no longer appears
- **Linked deviation(s):** N-23
- **Priority:** P2

### Recommendation R-024: A crashed gw0 leaves no record.json, and the check fails closed with a poor message

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-24)
- **Change:** Write the collected and deselected lists in pytest_collection_finish, and have the job check name a missing record.json together with the lane in its message.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-24 no longer appears
- **Linked deviation(s):** N-24
- **Priority:** P2

### Recommendation R-025: pytest_deselected fires from three places, so the recorder must extend its list, not assign it

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-090400/TASK-WF-designSpecRegen1-20261222-090400.md (the task named in finding N-25)
- **Change:** The recorder extends the list on every call, and one Task 4 case combines all three switches in a single run.
- **Verifier:** the regenerated plan's text for this point is re-read by the next `/sc:reflect --mode pre` review, and finding N-25 no longer appears
- **Linked deviation(s):** N-25
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 9`
- Inferred-fraction: `9 / 178` = 0.05

## Scope not reviewed

- The in-job time budget of the check step (proposed 10 s, decision D13) is an open decision (source.md lines 42 and 186); it is not graded.
- The open owner decision D1 (does splitting the one job into several jobs count toward the fivefold target) is recorded and not settled by the plan (plan line 19); it is not graded. Everything that needs a hosted run is out of scope (plan lines 23 and 291): no hosted run was started, no hosted behaviour was observed (GitHub Actions, the upload and download artifact actions, the pytest and xdist versions the runner resolves) and the packages installed on the runner image were not inspected.
- No later-trigger lane exists in the plan (all four lanes are per-push, plan line 35), so the later-trigger rules of Task 10 were not exercised.
- Bounded local full test runs are allowed by the plan (plan line 24); they are not a defect.
- Enabling pytest's nested-run helper (pytester) for the recorder tests (plan line 78) is ordinary test setup, not a plan defect.
