---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1420Stage3R-20261223-040531
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Stage 3 of issue 1420: longest shard and total wait under 223 s, trial patches, owner rules recorded

Source: ./source.md
Goal: The four owner rules are recorded and checked by the tool; the split test graph is changed so that both the longest shard job and the total wait until every required result is in are predicted under 223 s without dropping any test; nine trial strategies have a candidate patch (S-02 is the split itself); and the coordinator has the exact hosted-run commands. No speed-up is claimed until the hosted runs show it.

## Constraints

- Owner rules of 2026-12-23, quoted in `./source.md`: (1) at least three runs before and three after, median with its spread; (2) the total wait until every required result is in is also part of the fivefold target; (3) the coordinator (approver text `COORD-IronClaude, 2026-12-23`) approves `keep` rows of the ledger, and only the owner approves a row that drops, merges, moves or reduces a test; (4) no test moves to a later lane without the owner's own yes for that test.
- The before side is the six saved runs under `.dev/tasks/done/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/baseline/` (median job time 1,116 s, median total wait 1,165.5 s, job time spread 425 s, on six commits). No new before run is started, so the goal does not move: one fifth of the medians is 223.2 s for the longest shard and 233.1 s for the total wait. The coordinator stated 223 s; the changes aim both under it.
- Pass rule, which the coordinator approves with this plan: a number passes when the goal minus the median of the after runs is at least the spread of the after runs, fails when the median is over the goal by at least that spread, and is borderline otherwise. The before spread is printed beside it and is not part of the rule, because a 425 s spread against a goal of 223 s could never pass.
- The graph that runs on pull requests drops, merges, moves and reduces no test. A candidate patch of a trial may, but it is a file under `./artifacts/trials/` only: it is never merged into the branch of this plan.
- The display names "Test on Python 3.10" (job id `test`) and "Test Summary" (job id `test-summary`) stay. Shard jobs stay "Test shard N of K"; a new K changes the job names that `scripts/staging_parity.py` compares, so a new K is merged into the development branch before the next staging proof. `scripts/staging_parity.py` is not changed.
- The shard count stays written once, as `shards` in `tests/ci_support/lanes.yaml`.
- No retry of any kind is added to the workflow (no `--reruns`, no `continue-on-error`).
- Starting a hosted run and pushing a trial branch are the coordinator's actions only.
- `scripts/ci_selection.py` uses only the standard library and PyYAML; local commands use `uv run`.
- Nothing under `src/superclaude/` or the distributable `.claude` folders changes. `tests/cli/eval/test_panel_slots.py`, broken on the development branch today, and the other unstable tests named in `./artifacts/timing-evidence.md` are not changed by this plan.

## Phase 1: Owner rules recorded and enforced

## Task 1: Record the approved keep rows and accept only an owner approval on other rows

In `tests/ci_support/ledger.yaml` replace every `approver: "pending: reviewer of this pull request"` by `approver: "COORD-IronClaude, 2026-12-23"`; all 191 rows are `keep` rows and no other field changes. In `scripts/ci_selection.py` `validate_rows` (line 187) add the rule that a row whose `action` is `drop`, `merge`, `move` or `reduce` is valid only when `approver` is a text that starts with `owner: ` followed by the owner's name and date; any other value, a non-text value included, is a problem that names the row and says that only the owner approves such a row. This is a guard against mistakes: the tool cannot tell who typed the text. Keep rows keep today's rule. Update the two sample rows that use the approver `an owner` (`tests/ci_support/test_selection_check.py` line 48, `tests/ci_support/test_selection_ledger.py` line 55). Rewrite the test at `tests/ci_support/test_selection_check.py` line 1245, which requires the note "pending: 191 keep row(s)" on the real ledger, to require no pending note, and keep the pending note covered by a test on a temporary ledger. Add tests to `tests/ci_support/test_selection_ledger.py`: on a `drop` and a `move` row the approvers `COORD-IronClaude`, `pending: owner`, a worker name and a number are invalid and `owner: name, date` is valid; a `COORD-` approver on a `keep` row is valid. In `docs/developer-guide/test-suite-and-ci.md` replace the section "The owner's answer and the decisions still open" by the four owner rules in plain words with the owner's words quoted, keeping the sentence that the five times target is not claimed as a result, and update the test in `tests/docs/test_test_suite_and_ci_page.py` that pins the three open decisions.

Acceptance criteria:
- `uv run python scripts/ci_selection.py ledger --validate` passes on the real ledger, and `grep -c "COORD-IronClaude, 2026-12-23" tests/ci_support/ledger.yaml` prints 191.
- A `drop`, `merge`, `move` or `reduce` row without an `owner: ` approver fails `ledger --validate`, proved by the new tests.
- `uv run python scripts/ci_selection.py check --phase plan` prints `check plan: ok` with no "wait for their approver" note.
- `uv run pytest tests/ci_support tests/docs -q` passes; the summary line is saved in `./artifacts/t1-test-summary.txt`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:22

## Task 2: Judge the total wait and the three-run rule in the report

Depends on: Task 1

In `scripts/ci_selection.py` change `load_run` (line 1517) so that the total wait `W` is the latest `completedAt` of every job that ran minus the earliest `startedAt` (today it ends at the "Test Summary" job, which is no longer last by construction after Task 4). Change `reading_result` (line 1575) so that each reading judges two numbers: the job time (`J` for reading B, the longest shard `L` for reading A) against one fifth of the before median job time, and `W` against one fifth of the before median `W`. Each number follows the pass rule of the Constraints, with the spread taken from the after samples only; a reading is PASS only when both pass, FAIL when either fails, BORDERLINE otherwise, and the existing `--extension` handling stays. With fewer than three before samples or fewer than three after samples a reading is NOT DEMONSTRATED with a reason naming the three-run rule. Print both goals, medians, margins and both spreads. Update the help text and `tests/ci_support/test_selection_report.py`, including a case where the job time passes and the total wait fails and a case with a wide before spread and a tight after spread that passes.

Acceptance criteria:
- `uv run python scripts/ci_selection.py report --baseline .dev/tasks/done/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/baseline/run-*.json` prints the before median job time 1,116 s, the before median total wait 1,166 s (or 1,165.5 s), the 425 s before spread, and NOT DEMONSTRATED for a reading with no after run.
- A reading whose job time passes but whose total wait misses is never PASS, and a reading with two after samples is NOT DEMONSTRATED, both proved by tests.
- `uv run pytest tests/ci_support/test_selection_report.py -q` passes; the summary line is saved in `./artifacts/t2-test-summary.txt`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:22

## Phase 2: Faster shards and a shorter chain

## Task 3: Let idle workers take pending tests with worksteal

Depends on: Task 2

In `.github/workflows/test.yml`, step "Run this shard" of the job `shard`, add `--dist worksteal` to the pytest command and say in the step comment why: with the default distribution one worker runs a slow file's consecutive tests alone (evidence in `./artifacts/timing-evidence.md`). Do not change the swarm, lint or trial commands. In `tests/identity/test_split_graph_wired.py` pin that the shard run command holds `--dist worksteal`, with a negative control that removes it.

Acceptance criteria:
- The shard step's command holds `--dist worksteal` and still ignores `tests/cli/test_verify_sync_hooks.py` and reads the argument file.
- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_pre_push.py -q -n 4 --dist worksteal` passes and its summary line is saved in `./artifacts/t3-worksteal-local.txt`.
- `uv run pytest tests/identity -q` passes.
- Start state: none, launch path unchanged: .github/workflows/test.yml:3

## Task 4: Shorten the planner, the gate and the summary chain

Depends on: Task 3

In `.github/workflows/test.yml`: the jobs `plan` and `test-summary` check out only what they read (`actions/checkout@v4` with `sparse-checkout` of `tests` and `scripts`; cone mode also keeps the top-level files); the checkout step takes 23 to 36 s in each today. The gate job `test` drops the steps "Checkout code", "Set up uv and Python 3.10" and "Install pyyaml" and keeps the record download, the record count and the fail-closed step. `test-summary` no longer needs `test`, so it runs beside the gate, and its `needs` is `[plan, shard, swarm-marker-matrix, lint, doctor-check]`. Nothing goes unchecked: the summary has every need the gate has, `check_summary` in `scripts/ci_selection.py` (lines 842 to 848) fails on a missing shard record, a red gate still turns the run red, and the branches require no status check (`required_checks` in `scripts/staging_parity.py`). Update `tests/identity/test_workflow_aggregators.py` (the rule that the summary lists every other job now excepts the gate `test`, and the parametrized negative control at line 467 loses its `test` case), `tests/identity/test_split_graph_wired.py` (the pins of `needs` and of the gate), `.github/workflows/README.md` and the job-graph paragraph of `docs/developer-guide/test-suite-and-ci.md`.

Acceptance criteria:
- The jobs are `plan`, `shard`, `test`, `swarm-marker-matrix`, `lint`, `doctor-check`, `test-summary`; `test` needs `[plan, shard]` with `if: always()` and fails on a failed, cancelled or skipped need; `test-summary` does not need `test` and still fails on a failed, cancelled or skipped need.
- A copy of the tree limited to `tests`, `scripts` and the top-level files gives the same assignment hash as the full tree, and `check --phase summary` over one saved set of records prints the same result there, both shown in `./artifacts/t4-sparse-plan.txt`.
- `uv run pytest tests/identity tests/docs -q` passes; the summary line is saved in `./artifacts/t4-test-summary.txt`.
- Start state: none, launch path unchanged: .github/workflows/test.yml:3

## Task 5: Set the shard count to 12

Depends on: Task 4

In `tests/ci_support/lanes.yaml` change `shards` from 7 to 12 and correct the comment above the lane `shard`. Write `./artifacts/t5-shard-count.md`: the totals of `uv run python scripts/ci_selection.py partition --shards K --json` for K 10, 12 and 14, the prediction for K 12 from the measured numbers of `./artifacts/timing-evidence.md` (setup 36 s, collection 23 s, upload 3 s, the shard worker-seconds of a green run divided by K and by 4 workers, the longest single item of 45 s as a floor), the predicted total wait (planner, longest shard, summary and two job gaps, and again with the 53 s and 93 s gaps seen when other runs queued), and that every number is a prediction. `tests/ci_support/timings.json` is not regenerated.

Acceptance criteria:
- `uv run python scripts/ci_selection.py check --phase plan` prints `check plan: ok` and `partition` prints 12 shards with every inventory file in exactly one.
- `./artifacts/t5-shard-count.md` holds the three K rows, the constants with their sources and both predictions, each marked unverified.
- `uv run pytest tests/ci_support tests/identity tests/docs -q` passes; the summary line is saved in `./artifacts/t5-test-summary.txt`.
- Start state: none, launch path unchanged: .github/workflows/test.yml:3

## Phase 3: Trial candidate patches

Rules for every task of this phase. The strategy table is section 5 of `.dev/brainstorms/20261222-060229-ci-py310-speedup/design-spec.md`. Each task changes only the files it names, none of which Tasks 1 to 5 change, and adds no new file to the product tree. It checks the change there, saves it with `git diff -- <those files> > ./artifacts/trials/S-xx.patch`, removes it with `git apply -R`, and then `git status --short -- <those files>` prints nothing. Each writes `./artifacts/trials/S-xx.md`: what changes, the expected saving as a prediction, the risk, and whether the change needs the owner's yes before it can ever land. Local seconds are never results.

## Task 6: Candidate S-01, worksteal in the trial workflow

Depends on: Task 5

Add `--dist worksteal` to the pytest command of the step "Run the manifest" in `.github/workflows/ci-trial.yml`. The note says the production graph uses the flag since Task 3, so this trial measures its effect on one batch.

Acceptance criteria:
- With the change applied `uv run pytest tests/identity/test_ci_trial_workflow.py -q` passes, and `./artifacts/trials/S-01.patch` passes `git apply --check` afterwards.
- The note says no owner approval is needed.
- Start state: none, launch path unchanged: .github/workflows/ci-trial.yml:9

## Task 7: Candidate S-03, the large-command speed cases

Depends on: Task 5

Lower the number of timed runs of the four `test_speed_large_commands` cases in `tests/hooks/test_launch_level_guard.py` (`LARGE_RUNS`, line 1032) without changing the other callers of `_spd_time`, keeping the assertion's rejection path (the slow control still fails).

Acceptance criteria:
- With the change applied the four cases and the slow control pass as described; local seconds before and after are in the note; the patch passes `git apply --check`.
- The note says this reduces a test and needs the owner's yes.

## Task 8: Candidate S-04, stable ids for the loop-built cases and a prune

Depends on: Task 5, Task 7

In `tests/hooks/test_launch_level_guard.py` turn the ids built from loop indexes (near lines 2573, 3025 and 3357) into stable keys, then prune cases whose decision class another case covers. In the same patch replace `tests/ci_support/trials/S-04.txt` by the mapped list, and write `./artifacts/trials/S-04-id-map.md` with the old-to-new and removal map.

Acceptance criteria:
- The id-only step keeps the collected count with a one-to-one map; the prune lists every removed id with the id that still covers its decision class.
- With only `S-04.patch` applied, `uv run python scripts/ci_selection.py trials --verify` passes.
- The note says the prune needs the owner's yes for each removed test.

## Task 9: Candidate S-05, the swarm batch without the cases its own lanes already run

Depends on: Task 5

Change only `tests/ci_support/trials/S-05.txt`: list the node ids of `tests/swarm/` that the lanes `swarm-imm` and `swarm-inv` do not collect. The trial then measures the time the shards would save. No lane, ledger or workflow file changes.

Acceptance criteria:
- The note shows, from saved `pytest --collect-only` output, that the listed ids plus the ids of the two swarm lanes equal the ids of `tests/swarm/`, and `trials --verify` passes with the patch applied.
- The note says the real change moves tests between lanes and needs the owner's yes for each.

## Task 10: Candidate S-06, the release-testing record batch without its expensive cases

Depends on: Task 5

Change only `tests/ci_support/trials/S-06.txt`: list the node ids of `tests/skills/test_release_testing_record.py` without the expensive cases that would go to a later lane. No lane, ledger or workflow file changes.

Acceptance criteria:
- The note lists every left-out id with its local seconds, and `trials --verify` passes with the patch applied.
- The note says each left-out test needs the owner's own yes (owner rule 4) before any lane change.

## Task 11: Candidate S-07, merge proven duplicate file tests

Depends on: Task 5

Merge or drop cases of `tests/skills/test_release_testing_file_tests.py` that are proven duplicates, with an old-to-new assertion map and a faulty-fixture check for each merged assertion.

Acceptance criteria:
- With the change applied the file passes and each faulty fixture still fails the merged test that covers it; the map is in the note.
- The note says each merge or drop needs the owner's yes.

## Task 12: Candidate S-08, one seed repository built once

Depends on: Task 5

In `tests/skills/test_issue_orca_worktree.py`, `tests/hooks/test_launch_level_pre_push.py` and `tests/skills/test_release_protocol.py` build the seed repository once per session or worker and give each test its own private copy, with cleanup after a failure. No test is removed.

Acceptance criteria:
- With the change applied the three files pass alone and with `-n 4 --dist worksteal`, the collected ids are unchanged, and local setup seconds before and after are in the note.
- The note says no owner approval is needed.

## Task 13: Candidate S-09 and S-10, lazy preparation and readiness signals

Depends on: Task 5

Two separate patches. S-09: `tests/cli/reflect/test_shadow_exit_script.py` does at first use the work it does at import. S-10: the helpers of `tests/unit/test_ccsession_tiers.py` replace fixed start-up waits by bounded readiness checks, keeping every real cooldown wait.

Acceptance criteria:
- With the S-09 change the file passes, its collected ids are unchanged and local `--collect-only` time before and after is in the note.
- With the S-10 change the file passes three times in a row with `-n 4`, collected ids unchanged, and local seconds are in the note.
- Both notes say no owner approval is needed, and each patch passes `git apply --check` on its own.

## Phase 4: Hand-over to the coordinator

## Task 14: Write the hosted-run commands for the after-side measurement and the trials

Depends on: Task 6, Task 7, Task 8, Task 9, Task 10, Task 11, Task 12, Task 13

Write `./artifacts/hosted-run-commands.md`, starting from steps 3 to 6 of `.dev/tasks/done/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/hosted-measurement-handoff.md`, opening with `## In plain words` (Background, What each answer does, Risks). Every `gh` call names `--repo IronbellyOrg/IronClaude`. It holds, in order:

- Preconditions: the fix for `tests/cli/eval/test_panel_slots.py` is on the development branch and in this branch; `ironbelly/issue-1420` is pushed; its pull request holds these changes and its run is green.
- The checkout: the coordinator's own clean checkout of the branch, never a worker's; one variable `PKG` set to this package's folder under `.dev/tasks/done/`.
- After side: three times `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref ironbelly/issue-1420`, one at a time; for each run `gh run view <id> --repo IronbellyOrg/IronClaude --json jobs > .dev/issues/1420/final/final-N.json` and `gh run download <id> --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/final/run-N`.
- The report: `uv run python scripts/ci_selection.py report --baseline .dev/tasks/done/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/baseline/run-*.json --candidate .dev/issues/1420/final/final-*.json`.
- The comparison: `gh run download 51151346015 --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/baseline/run-51151346015`; build `.dev/issues/1420/expected-differences.txt` from `git diff --no-renames --name-only 7959bdb7a..<after head> -- tests` (path, a tab, the reason); then `uv run python scripts/ci_selection.py check --phase compare --baseline-records .dev/issues/1420/baseline/run-51151346015 --candidate-records .dev/issues/1420/final/run-1 --expected .dev/issues/1420/expected-differences.txt`. An unexplained added id is listed by its full node id with a reason; a changed outcome is never listed and stops the comparison.
- Trials: `uv run python scripts/ci_selection.py trials --verify`; then for each of S-01 and S-03 to S-10, make `trial/S-xx` from the branch head, `git apply "$PKG/artifacts/trials/S-xx.patch"`, commit, `git push origin trial/S-xx`, then `gh workflow run ci-trial.yml --repo IronbellyOrg/IronClaude --ref ironbelly/issue-1420 -f strategy=S-xx -f arm=baseline -f manifest=tests/ci_support/trials/S-xx.txt` and the same with `--ref trial/S-xx -f arm=candidate`; save each run's jobs and artifacts; switch back and delete the trial branch. S-02 has no run of its own: the split is its change, merged in pull request 1653 and measured by the after side, not separately.
- Closing notes: which strategies cannot land without the owner's yes (S-03, S-04, S-05, S-06, S-07); a red run is not usable; the new shard count changes the staging parity comparison.

Acceptance criteria:
- `./artifacts/hosted-run-commands.md` opens with `## In plain words`, holds the sections above in that order, and holds no token or secret.
- Every command that starts a run or pushes a branch is marked as the coordinator's action; none is run by this plan.
- Every option of each `report`, `check` and `trials` command is listed by that subcommand's `--help`, and every `-f` input and `strategy` value of each dispatch exists in `.github/workflows/ci-trial.yml`, shown in `./artifacts/t14-command-check.txt`.
