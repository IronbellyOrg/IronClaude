# Hand-over of the hosted measurement for issue 1420, stage 2 (the launcher follows this)

## In plain words

Background: issue 1420 asks for the Python 3.10 CI job to get at least five times faster, proved by real GitHub runs. This stage split the one job "Test on Python 3.10" into a planner ("Plan the shards"), K jobs "Test shard N of K" that run side by side, and a gate job that keeps the old name "Test on Python 3.10". It also saved a timing record from a real run, predicted K from it (K is the value `shards` in `tests/ci_support/lanes.yaml`, chosen by the plan as the smallest value whose prediction fits, with almost no margin), and made both trial sets S-01 and S-02 complete. It started no hosted run and shows no speed-up: every number from this machine, and the prediction, are not evidence. The fivefold result is not delivered by the pull request of this plan. The hosted runs below are outward actions that only the launcher performs; each command that starts a run says so.

What each answer does (the owner decisions are listed at the end; nothing here decides them):
- Sample rule decided: fixes how many baseline and final runs step 3 starts and which statistic decides a verdict (until then: at least three baseline and three final runs, the median with its spread).
- Approver of ledger actions named: replaces the pending approver of the 191 seeded `keep` rows; until then the check only reports that they wait.
- Later lanes allowed: tests may move to a merge-only or scheduled lane (S-06 depends on it); not allowed: only drops, merges, reductions and `keep` rows.
- "Time until every required result" also a target: the report prints it beside the longest shard; if it is a target, a larger K may not help (the gate waits for the slowest shard plus the queue).

Risks: starting runs uses runner time and a repository run limit that is not verified (the owner said "we also have the capacity to spin up more runners if needed"); the kept baseline runs of Task 1 are on six different commits, so only a fixed-commit baseline (step 3) can support a verdict; a new K changes the job names that the staging parity check compares, so a new K must be merged into `integration` before the next staging proof is cut; the shard step reads its files through a pytest argument file, which needs pytest 8.2 or later (the recorded run had 9.2.0).

## How to read this file

- Repository for every `gh` call: `IronbellyOrg/IronClaude`; every `gh` command below names `--repo IronbellyOrg/IronClaude`. Never use the upstream project.
- A command that starts a hosted run (`gh workflow run --repo IronbellyOrg/IronClaude`, `gh run rerun --repo IronbellyOrg/IronClaude`, a push of a throwaway branch) is an outward action for the launcher. Nothing here is started on the reader's behalf.
- Nothing here needs a credential; never paste one into a run input, a log or the evidence file.
- Keep only the summary line and the failure lines of a full test run as evidence, never a whole verbose log (issue 1591). The evidence folder is `.dev/issues/1420/` (a local folder that the pull request does not stage) and the evidence file is `.dev/issues/1420/evidence.md`; every step that says "the evidence file" means that one. The working names below are `hosted/`, `baseline/` and `final/` under it.
- The pull request of this plan says `Refs IronbellyOrg/IronClaude#1420` and never `Fixes`, `Closes` or `Resolves`, because the fivefold result is not delivered by it.
- Tools, all in this checkout: `scripts/ci_selection.py` (subcommands `inventory`, `ledger`, `partition`, `timings`, `check`, `lane`, `trials`, `report`), `tests/ci_support/lanes.yaml`, `tests/ci_support/ledger.yaml`, `tests/ci_support/timings.json`, `tests/ci_support/trials/S-01.txt` to `S-10.txt`, `.github/workflows/test.yml`, `.github/workflows/ci-trial.yml`.
- The timing record `tests/ci_support/timings.json` is frozen: do not regenerate it between the first matched baseline run and the last final run (regenerating changes the recorded fingerprint and the shard assignment).
- The baseline of Task 1 (`artifacts/baseline/README.md` of the plan folder) is on different commits because no single commit has three runs of the unchanged workflow; a fixed-commit baseline (step 3) replaces it.

## Step 1: read the first hosted run of the split graph (the pull request of this plan)

The pull request itself starts a `Tests` run on its head; the launcher only reads it.

1. Find it: `gh run list --repo IronbellyOrg/IronClaude --workflow test.yml --branch ironbelly/issue-1420 --event pull_request --limit 5 --json databaseId,headSha,status,conclusion,url`.
2. When it has finished, save its jobs: `gh run view <id> --repo IronbellyOrg/IronClaude --json jobs > .dev/issues/1420/hosted/first-run-<id>.json`, and its artifacts: `gh run download <id> --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/hosted/first-run-<id>` (one folder per artifact).
3. Check, and record in the evidence file: the jobs `Plan the shards`, K jobs `Test shard N of K`, `Test on Python 3.10` (the gate) and `Test Summary` all ran; one folder `ci-record-shard-<i>` exists for each shard; `jq .versions .dev/issues/1420/hosted/first-run-<id>/ci-record-shard-0/record.json` shows pytest 8.2 or later (the shard step needs it for its argument file); `jq .workers` shows the worker count; the line `Image:` of the log of a shard job (`gh run view --repo IronbellyOrg/IronClaude --job <job id> --log`) names the runner image.
4. Read the longest shard from the saved jobs file (the largest completed minus started of the `Test shard N of K` jobs) and the time of the gate; the plan's prediction for K was 178.1 s against a target of 223.2 s (one fifth of the baseline median of 1,116 s), with almost no margin and with constants that were not verified. A red shard that is the known unstable test `tests/skills/test_api_error_recovery_run.py` is handled by step 7.

## Step 2: the shard-count search around the K of the plan

Start from the K in `./artifacts/t3-shard-count.md` of the plan folder (the value of `shards` in `tests/ci_support/lanes.yaml`).

1. For each value to try (at least K-1, K, K+1, K+2, each its own change): on a throwaway branch `search/k-<value>` from the pull request head, change only `shards` in `tests/ci_support/lanes.yaml`, then run `uv run python scripts/ci_selection.py check --phase plan` (must print `check plan: ok`) and `uv run python scripts/ci_selection.py partition --json` (the totals and the files per shard), and commit.
2. Outward action for the launcher: `git push origin search/k-<value>`, then `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref search/k-<value> -f baseline=true` (baseline true because a search run only measures; the job and summary checks then record and do not evaluate, and the plan check still runs).
3. Save each run's jobs file as in step 1 and record, per value, the longest shard, the files of the slowest shard and the queue delay (started minus created of the shards). Delete the throwaway branches afterwards (`git push origin --delete search/k-<value>`).
4. Whatever value is chosen is merged into `integration` before the next staging proof (staging parity risk, below).

## Step 3: the fixed-commit baseline and the final runs

1. The baseline: at least three runs of the unchanged workflow on one fixed commit. Outward action for the launcher: create a branch at the commit before the split, `git branch baseline/ci-1420 8f6e5411d`, `git push origin baseline/ci-1420`, then three times `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref baseline/ci-1420 -f baseline=true`. Find each run with `gh run list --repo IronbellyOrg/IronClaude --workflow test.yml --branch baseline/ci-1420 --limit 5 --json databaseId,status,conclusion,url`; save `gh run view <id> --repo IronbellyOrg/IronClaude --json jobs > .dev/issues/1420/baseline/baseline-<n>.json` and the artifacts with `gh run download <id> --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/baseline/run-<n>`. Delete the branch after the last run.
2. The final runs: at least three runs of the split graph on one fixed commit of the pull request, with the input `baseline` false (the default) so the check steps evaluate. Outward action for the launcher: `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref ironbelly/issue-1420` three times, or `gh run rerun <id> --repo IronbellyOrg/IronClaude` of the pull request run (a re-run keeps its commit); save `final-<n>.json` and the artifacts the same way under `.dev/issues/1420/final/`.
3. The sample rule is an open owner decision; the working rule is at least three runs each, the median with its spread, and one extension of three more runs for a borderline result, fixed before the runs.

## Step 4: the report of both readings

`uv run python scripts/ci_selection.py report --baseline .dev/issues/1420/baseline/baseline-1.json .dev/issues/1420/baseline/baseline-2.json .dev/issues/1420/baseline/baseline-3.json --candidate .dev/issues/1420/final/final-1.json .dev/issues/1420/final/final-2.json .dev/issues/1420/final/final-3.json` (expand the file names). Copy the verdict lines of both readings (Reading A, the longest shard; Reading B, the one unsplit job: final runs of the split graph never feed it, so it prints NOT DEMONSTRATED for them, and the gate job is never an input of either reading) and the time until every required result into the evidence file. A reading with no input stays NOT DEMONSTRATED; one reading never passes by the other's result. Add `--extension` only when the extension runs were fixed beforehand.

## Step 5: the comparison of collected tests and outcomes, including the serial hook lane

1. Build the expected-differences file: `git diff --no-renames --name-only <baseline commit>..<final head> -- tests | awk '{print $0 "\tchanged between the two measured commits"}' > .dev/issues/1420/expected-differences.txt` (one path per line, a tab, the reason; the baseline commit is the fixed commit of step 3, the final head is the head of the final runs, so the list covers what integration changed as well as this pull request). Save it and every line of it in the evidence file.
2. Print and save with it the removed and added test-defining lines of the edited test files: `git diff --no-renames -U0 <baseline commit>..<final head> -- tests | grep -E '^[-+].*(def test_|class Test)' > .dev/issues/1420/expected-differences-lines.txt`, so that each `expected:` note can be matched to a deleted line (the file-level entry cannot tell a deliberate removal inside a changed file from a rename; a reviewer reads each listed entry).
3. Recompute both files whenever the final head moves (a merge of `integration` or a new commit).
4. Run the comparison over the downloaded records of one baseline run and one final run (each folder holds one subfolder per artifact, `ci-record-big` in the baseline folder and `ci-record-shard-<i>` in the final folder, and `ci-record-lint-serial`, the separately run serial hook file, in both): `uv run python scripts/ci_selection.py check --phase compare --baseline-records .dev/issues/1420/baseline/run-1 --candidate-records .dev/issues/1420/final/run-1 --expected .dev/issues/1420/expected-differences.txt`. Read each printed `expected:` note and each `unused expected entry:` note; every other difference needs a ledger row, and a changed outcome is never covered by an entry.

## Step 6: the ten trials (preparation and the run are kept apart)

Preparation is implementation work with its own review, not a launcher action and not a task of this plan. For each strategy S-01 to S-10 the candidate change named in the design (`.dev/brainstorms/20261222-060229-ci-py310-speedup/design-spec.md`, section 5, column "Code touched by the candidate") is written on its own throwaway branch `trial/S-xx` made from the final head and reviewed there before any dispatch, because the trial workflow runs the commit it is dispatched on, so a branch without the change would measure the baseline.

- S-01 needs `--dist worksteal` added to the pytest command of the step "Run the manifest" in `.github/workflows/ci-trial.yml` on its branch.
- S-02 needs a planner job and a matrix added to that workflow on its branch.
- S-03 to S-10 change the test code or the lane table named in the design.
- A strategy that renames or removes test ids (S-04, and any other that does) keeps the baseline manifest verified on the baseline commit and carries a reviewed old-to-new and removal map on its branch. Its candidate arm runs the mapped manifest, saved on that branch over `tests/ci_support/trials/S-xx.txt` because `ci-trial.yml` accepts no other path; run `uv run python scripts/ci_selection.py trials --verify` on it, and record the map with the results, because `trials --verify` rejects every listed id that no longer collects.
- S-05 and S-06 change which lane runs a test, and `ci-trial.yml` runs only the manifest and never reads the lane table or the ledger, so their branches also exercise the changed lane selection through the real lanes (`make ci-lane LANE=<name>` or the lane workflow) and record the collected sets and outcomes of the source and destination lanes.

The run (outward actions for the launcher), per strategy: `uv run python scripts/ci_selection.py trials --verify` first (it must print `trials: ok`), then one baseline arm and one candidate arm: `gh workflow run "CI trial" --repo IronbellyOrg/IronClaude --ref <branch> -f strategy=S-xx -f arm=<baseline|candidate> -f manifest=tests/ci_support/trials/S-xx.txt` (`--ref` takes a branch name, not a commit: push the baseline commit and each candidate commit to branches of their own).

Strategies that need an approved ledger row with a named approver before they can land: S-03 (lowers a sampling constant or moves the large cases to another lane), S-04 (ends with a prune), S-05, S-06 and S-07 (remove, move or merge tests). They stay trials only until the owner names an approver.

## Step 7: the regression gate and the known unstable test

Each command once, alone, in the background, keeping only the summary and failure lines: `make test`, `make lint`, `make verify-sync`. A red shard that is the known unstable test (`tests/skills/test_api_error_recovery_run.py`, not changed here) is handled by re-running the failed job (outward action for the launcher: `gh run rerun <id> --repo IronbellyOrg/IronClaude --failed`); record both attempts.

## The ten strategies (every status starts as "not yet tested")

| Strategy | Batch | Change under trial | Candidate branch | Baseline run | Candidate run | Times | Result | Risk | Status |
|---|---|---|---|---|---|---|---|---|---|
| S-01 | `tests/skills/test_closeout_protocol.py` plus the saved remainder set | workflow flag `--dist worksteal` only | not yet written | not yet run | not yet run | not yet measured | none | last-worker tail, outcomes, repeated fixtures | not yet tested |
| S-02 | `tests/unit/test_ccsession_tag.py` plus a different remainder set | a planner and a matrix in the trial workflow | not yet written | not yet run | not yet run | not yet measured | none | longest shard, queue delay, per-shard collection at each K | not yet tested |
| S-03 | four `test_speed_large_commands` cases of `tests/hooks/test_launch_level_guard.py` | sampling constant `LARGE_RUNS` or a move to a benchmark lane | not yet written | not yet run | not yet run | not yet measured | none | warm-up and the slow control as fixed cost; the real assertion keeps its rejection path | not yet tested |
| S-04 | the non-speed items of the same file | identity-only change of the loop-index ids, then the prune | not yet written | not yet run | not yet run | not yet measured | none | renamed ids, import and parametrize time, decision-class map | not yet tested |
| S-05 | `tests/swarm/` | exclusion limited to the ids the lanes collect | not yet written | not yet run | not yet run | not yet measured | none | collected sets and outcomes across lanes | not yet tested |
| S-06 | `tests/skills/test_release_testing_record.py` | move the expensive remainder to a later lane | not yet written | not yet run | not yet run | not yet measured | none | fast-lane time, destination run evidence | not yet tested |
| S-07 | `tests/skills/test_release_testing_file_tests.py` | merge or drop proven duplicates | not yet written | not yet run | not yet run | not yet measured | none | old-to-new assertion map, faulty-fixture checks | not yet tested |
| S-08 | `tests/skills/test_issue_orca_worktree.py`, `tests/hooks/test_launch_level_pre_push.py`, `tests/skills/test_release_protocol.py` | immutable seed repository once, a private copy per test | not yet written | not yet run | not yet run | not yet measured | none | setup timers, independence, cleanup after failure | not yet tested |
| S-09 | `tests/cli/reflect/test_shadow_exit_script.py` | lazy preparation instead of work at import | not yet written | not yet run | not yet run | not yet measured | none | collection time separate from setup and call time | not yet tested |
| S-10 | `tests/unit/test_ccsession_tiers.py` | bounded readiness signals for start-up waits | not yet written | not yet run | not yet run | not yet measured | none | stream-state assertions, timeouts, loaded repeats | not yet tested |

## Decisions still open with the owner

- The sample rule for the baseline and final runs (how many runs, which statistic, what variation allowance).
- Who approves ledger actions, and who replaces the pending approver of the 191 seeded `keep` rows ("pending: reviewer of this pull request").
- Whether tests may move to a later lane (a ledger `move` row with a later trigger).
- Whether the time until every required result is also a target (the report prints it; nothing here chooses).

The owner's answer of 2026-12-22 is recorded in the plan constraints and in the developer guide: "9) yes - we also have the capacity to spin up more runners if needed". Splitting counts, and the longest shard is measured.

## Evidence the issue asks for, and where each piece comes from

1. Before and after job times with run links: the saved jobs files of steps 3 and 4 and the output of `scripts/ci_selection.py report`.
2. The ledger of every dropped, merged or moved test with time saved and reason: `tests/ci_support/ledger.yaml` (`ledger --markdown` prints it for a description); this plan writes no `drop`, `merge`, `move` or `reduce` row.
3. The comparison of collected tests and outcomes including the serial hook lane: step 5, `scripts/ci_selection.py check --phase compare` over the baseline and final record folders, whose lanes include `lint-serial`.
4. The results and risks of the ten strategies: the table above, filled from step 6.
5. The repeatability disclosure: the raw samples, median, spread, margin, re-runs, exclusions and every extension run, from `scripts/ci_selection.py report`.

## Risks to carry into the pull request

- Staging parity risk: the staging parity script compares every job name of the `Tests` workflow between the proof head and the latest merged pull request head, so the shard names count: a change of K between two heads fails a staging proof, and a new K must be merged into `integration` before the next staging proof is cut. `scripts/staging_parity.py` is not changed by this plan.
- This plan does not deliver the fivefold result; it delivers the split graph, the measurement tools and the hand-over. The pull request refers to the issue (`Refs IronbellyOrg/IronClaude#1420`) and does not fix it until the final verdicts are in.
- Numbers from this machine are never evidence; the prediction of the shard count is not a result.
