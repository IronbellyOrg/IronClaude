# Hosted-run runbook for issue 1420 (the coordinator follows this)

## In plain words

Background: issue 1420 asks for the Python 3.10 CI job to get at least five times faster, with the proof coming from real GitHub runs. The pull request of this plan delivers only the foundation: the recorder, the lane table, the ledger, the completeness checks, the fail-closed summary job, the trial workflow with ten saved batches, the local commands and a held-back draft of a split job graph. It starts no hosted run and shows no speed-up. The hosted runs below are outward actions that only the coordinator performs, so this file lists them in the order they can be started.

What each answer does (the owner decisions at the end of this file, in short; nothing in this runbook decides D1):
- D1 yes (splitting counts): the held-back split job graph becomes the next change. D1 no: one job only, and the budget table decides whether tests are dropped.
- D5 (baseline and sample rule): fixes how many baseline and final runs B2 and B9 start and which statistic decides a verdict.
- Approver of ledger actions: replaces the pending approver of the 191 seeded `keep` rows; until then the check only reports that they wait.
- Later lanes yes: tests may move to a merge-only or scheduled lane; no: only drops, merges, reductions and `keep` rows are used.
- The two recorded build decisions (serial hook lane recorded; earlier-attempt record counts for a successful job): keeping them changes nothing; reversing one changes `tests/ci_support/lanes.yaml`, the workflow and the summary check.

Risks: a `workflow_dispatch` workflow file has to be on the default branch (`integration`) before it can be started, which is GitHub documentation and is not verified here, so every step marked "after merge" waits for the merge; starting runs costs runner time; the numbers of the first runs decide which strategies are worth landing, so the timing record must not change between the first matched baseline run and the last final run.

## How to read this file

- `[before merge]` steps run on a throwaway branch pushed to `origin` (never to `master`, `integration` or `staging`, and never to the upstream project). `[after merge]` steps need this plan's pull request merged into `integration` first.
- Repository for every `gh` call: `IronbellyOrg/IronClaude` (`--repo IronbellyOrg/IronClaude`). The pull request of this plan must say `Refs IronbellyOrg/IronClaude#1420` and never `Fixes`, because the fivefold result is not delivered by it.
- Every full test run is started once, alone, in the background, and waited on by its process or with a bounded wait. Keep only the summary line and the failure lines of a run as evidence, never a whole verbose log (issue 1591).
- Nothing here needs a secret. Never paste a token, password or key into a run input, a log or the evidence file.
- The evidence file is `.dev/issues/1420/evidence.md` (a local file in the issue folder that the pull request of this plan does not stage). Quote its tables into the pull request description or an issue comment when a step says "record".
- Reading A and Reading B are the two readings of the open decision D1: under Reading A, splitting the one job into several jobs that run side by side counts, and the longest shard (L) is measured; under Reading B only the one job's time (J) counts. `scripts/ci_selection.py report` prints both and marks a reading with no input NOT DEMONSTRATED.
- Tools used below, all in this checkout: `scripts/ci_selection.py` (subcommands `inventory`, `ledger`, `partition`, `timings`, `check`, `lane`, `trials`, `report`), `tests/ci_support/lanes.yaml`, `tests/ci_support/ledger.yaml`, `tests/ci_support/timings.json`, `tests/ci_support/trials/S-01.txt` to `S-10.txt`, `.github/workflows/test.yml`, `.github/workflows/ci-trial.yml`, `docs/developer-guide/test-suite-and-ci.md`, `docs/developer-guide/branch-protection.md`.

## Part A: before the pull request merges

Setup `[before merge]`: create a throwaway branch from the pull request head (for example `throwaway/ci-dry-runs`), push it with `git push origin throwaway/ci-dry-runs`, and start each dry run with `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref throwaway/ci-dry-runs` (the `test.yml` file already exists on the default branch, so this dispatch does not wait for the merge). Find the run with `gh run list --repo IronbellyOrg/IronClaude --workflow test.yml --branch throwaway/ci-dry-runs --limit 3 --json databaseId,status,conclusion,url`, wait with `gh run watch <id> --repo IronbellyOrg/IronClaude` (bounded), and save the job list with `gh run view <id> --repo IronbellyOrg/IronClaude --json jobs`. Change `.github/workflows/test.yml` on the throwaway branch only; the change is the dry run, and the branch is deleted afterwards. Each dry run states the failure it must show; a dry run that does not show it is a defect to report, and the run does not count.

| # | Dry run `[before merge]` | Change on the throwaway branch | Failure it must show |
|---|---|---|---|
| A1 | A poisoned explicit file list that contains the serial file | In the `test` job, run `pytest -n auto tests/cli/test_verify_sync_hooks.py` with no `--ignore` for that file | The job fails at collection with `SerialOnlyError: tests/cli/test_verify_sync_hooks.py must run serially: ...`. Then repeat with `--ignore=tests/cli/test_verify_sync_hooks.py` next to the explicit file and record whether pytest drops the file or still collects it; the second result decides how a manifest line is guarded and is recorded, not assumed |
| A2 | A needed job skipped by an `if` | Add `if: false` to the `doctor-check` job | `Test Summary` is red: its step "Check test results" fails because a needed job reports `skipped` |
| A3 | An empty records folder | In `test-summary`, after the download step, add a step `rm -rf "$RUNNER_TEMP/records"/*` | The step "Check the records of this run" exits 1 and names all four lanes: `lane big: the current-run record ci-record-big/record.json is missing`, and the same for `swarm-imm`, `swarm-inv` and `lint-serial` |
| A4 | One record out of four | Remove the upload step of the `lint-serial` lane (or delete three of the four folders after the download) | `Test Summary` is red and the check names exactly the missing lane, for example `lane lint-serial: the current-run record ci-record-lint-serial/record.json is missing` |
| A5 | A partial re-run of failed jobs | (a) Add a last step `if: ${{ github.run_attempt == 1 }}` with `run: exit 1` to the `swarm-marker-matrix` job, run once, then `gh run rerun <id> --repo IronbellyOrg/IronClaude --failed`; (b) in a second run make that step fail on every attempt (no `if`) and re-run the failed jobs again | (a) The re-run of the failed legs succeeds, attempt 2 of `Test Summary` passes, and its output holds a note such as `record big: attempt 1` for a job that was not re-run (a record from an earlier attempt counts only for a job whose result is `success`); (b) the re-run job fails again, so `Test Summary` stays red |
| A6 | An xdist run showing which process writes the collected list | Download the artifact of the `big` lane (`gh run download <id> --repo IronbellyOrg/IronClaude --name ci-record-big --dir <folder>`) | The folder holds exactly one `record.json`, one `timing-gwN.json` per worker (`timing-gw0.json` and so on) and no `timing-main.json`; `jq .workers <folder>/record.json` shows the worker count |
| A7 | The pytest version the runner resolves | Read the `uv pip list` output of the step "Install dependencies" of the `test` job, and `jq .versions <folder>/record.json` of the downloaded record | The record names the resolved `pytest`, `xdist` and Python versions. `.github/workflows/ci-trial.yml` reads its manifest through a pytest argument file (`@file`); that needs a pytest version that supports it (I recall 8.2 or later, not verified here), so a lower version means the trial step must switch to the `xargs -d '\n' -s 1000000` form the plan allows |
| A8 | The `baseline` input | `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref throwaway/ci-dry-runs -f baseline=true` | Every `check` step prints `check job: baseline run, recorded and not evaluated` (and the same for `summary`); without the input they evaluate |

After the dry runs: record each result in the evidence file, delete the throwaway branch (`git push origin --delete throwaway/ci-dry-runs`), and say in the pull request description which dry runs were done and what each showed.

## Part B: after the merge, in this order

B1 `[after merge]` One profiling run, and the regeneration of the timing record.
- Start it like a baseline run: `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref integration -f baseline=true`.
- When it is green, download the `big` lane's record: `gh run download <id> --repo IronbellyOrg/IronClaude --name ci-record-big --dir <folder>`.
- Regenerate the record from that one folder: `uv run python scripts/ci_selection.py timings --from <folder> --source-run <run link>` (it writes `tests/ci_support/timings.json`). Commit this file (on a branch, through `/sc:pr-submit --monitor 3`, never directly to `integration`) before the matched runs of B2. The timing record is frozen from the first matched baseline run to the last final run; regenerating it in between changes the recorded fingerprint and breaks the comparison (N-08).

B2 `[after merge]` The instrumented baseline.
- At least three runs of the unchanged workflow on one fixed commit, each started with the dispatch input `baseline` set to true (`-f baseline=true`), so the check steps print that they only recorded. The number of runs and the statistic (median, with spread) are the owner's decision D5 below; three is the proposed minimum.
- The baseline runs do not add `--durations=0`: the recorder already writes the seconds of every test, which `timings --from` reads, and the output flags stay frozen.
- For each run save `gh run view <id> --repo IronbellyOrg/IronClaude --json jobs > baseline-<n>.json`, record the run link, and note the runner image from the "Set up job" log of the `test` job (the line that starts `Image:`; read it, not verified here).

B3 `[after merge]` The budget table.
- Build the profile file once from the first profiling run: `jq '{workers: <worker count of record.json>, total_worker_seconds: <sum of the files seconds>, setup_seconds: <measured>, collection_seconds: <measured>, strategies: {}, files: (.files | map_values(.seconds))}' tests/ci_support/timings.json > profile.json`, then add each strategy's measured ceiling under `strategies` as `{"ceiling": <seconds>, "files": [<its files>]}` when the trials give one. Every number is measured; none is guessed.
- Print the table: `uv run python scripts/ci_selection.py report --baseline baseline-1.json baseline-2.json baseline-3.json --profile profile.json`. Under Reading B, if the gap is positive the owner is shown the table and no work on remainder files starts until the owner picks one route (quote it in the evidence file).

B4 `[after merge]` The ten trials, through `.github/workflows/ci-trial.yml`.
- Before every trial: `uv run python scripts/ci_selection.py trials --verify` must print `trials: ok` (the ids of S-04 can be renamed by the later identity-only change).
- Each strategy has a baseline arm and a candidate arm of the same saved batch: `gh workflow run "CI trial" --repo IronbellyOrg/IronClaude --ref <the baseline branch> -f strategy=S-03 -f arm=baseline -f manifest=tests/ci_support/trials/S-03.txt`, then the same with `--ref <the candidate branch> -f arm=candidate`. `--ref` takes a branch or tag name, not a commit, so push the baseline commit and the candidate commit each to a branch of its own first (for example `trial/baseline` and `trial/S-03`). The inputs `strategy`, `arm` and `manifest` all have defaults, so the plain command also works (it runs the smallest batch, S-03).
- S-01 and S-02 are reported incomplete: their remainder sets are chosen from the first profile (B1) and written into the manifests before their trials.
- Record, for each strategy: the run links of both arms, the times, the saved `gh run view --json jobs` files, the result and the risk in the evidence file (the ten strategies are a required part of the issue's evidence and are never by themselves the delivery plan).

B5 `[after merge]` The landing order of the retained changes: waste removal first (S-05, S-03, S-04, and a collection replacement if one is swapped in), then the one-flag S-01, and, under Reading A only, the planner and the matrix last. Each retained strategy is its own change with its own set of runs, so it can be reverted alone. A dropped, merged, moved or reduced test needs a ledger row first (`tests/ci_support/ledger.yaml`; validate with `uv run python scripts/ci_selection.py ledger --validate`; print for the description with `ledger --markdown`).

B6 `[after merge]` The placement-varied correctness run. Under the one-job reading: one run with a different worker count (for example `-n 3` instead of `-n auto` on a throwaway branch), compared with `uv run python scripts/ci_selection.py check --phase compare --baseline-records <folder of the baseline lane records> --candidate-records <folder of the candidate lane records>`; every difference must have a ledger row. Under the split reading: a shard-count search with the draft `tests/ci_support/drafts/reading-a-test.yml.draft` (not wired in; owner decision D1 comes first).

B7 `[after merge]` The regression gate, each command once, alone, in the background, keeping only the summary and failure lines: `make test`, `make lint`, `make verify-sync`. A remaining failure is shown to fail identically on a clean copy of `origin/integration` and is named in the evidence file.

B8 `[after merge]` The proof-head dispatch of `CI trial` for the staging proof: once `.github/workflows/ci-trial.yml` is on the staging branch, the owner starts `gh workflow run "CI trial" --repo IronbellyOrg/IronClaude --ref <the proof head branch>` and it must show in the run list of the proof head (the row P3 sentence of `docs/developer-guide/branch-protection.md`). The identity tests use a fake that answers a run for every workflow, so they cannot detect this gap; this dispatch is the guard.

B9 `[after merge]` The final runs and the verdict lines: the same number of final runs as baseline runs on one fixed commit, then `uv run python scripts/ci_selection.py report --baseline baseline-*.json --candidate final-*.json --profile profile.json` (add `--extension` only when the inputs already include the extension runs fixed beforehand). Copy the verdict lines (PASS, FAIL, BORDERLINE or NOT DEMONSTRATED) for each reading into the evidence file. A reading with no input stays NOT DEMONSTRATED; one reading never passes by the other's result.

## Evidence the issue asks for, and where each piece comes from

1. Before and after job times with run links: the saved `gh run view --json jobs` files of B2 and B9 and the output of `scripts/ci_selection.py report`.
2. The ledger of every dropped, merged or moved test with time saved and reason: `tests/ci_support/ledger.yaml` (printed with `ledger --markdown`), each non-keep row carrying the protection lost, why the return on investment is too low, what still covers it, how to revert it, an approver and the time saved with run links.
3. The collected-test and outcome comparison including the serial hook test: `scripts/ci_selection.py check --phase compare` over the baseline and candidate record folders, whose lanes include `lint-serial` (the serial hook file) next to `big`, `swarm-imm` and `swarm-inv`.
4. The results and risks of the ten strategies: the B4 table, one row per strategy, from `tests/ci_support/trials/S-01.txt` to `S-10.txt`.
5. The budget table (B3) and the repeatability disclosure: raw samples, median, spread, margin and classification, reruns, exclusions and every extension run.

## Owner decisions still needed

Each answer is the owner's; the coordinator records it in chat or by a dashboard response and never writes it for the owner.

- D1, splitting: does splitting the one job into several jobs that run side by side count toward the fivefold target, and is the time until all required results also a target? Yes (splitting counts): the draft graph in `tests/ci_support/drafts/reading-a-test.yml.draft` becomes the next change and the `shards` value of `tests/ci_support/lanes.yaml` is chosen by a shard-count search. No (one job only): Reading B stays, the draft stays unused, and the gap of the budget table decides whether tests are dropped. Nothing in this runbook or in the pull request of this plan settles D1.
- D5, the baseline and sample rule: how many baseline and final runs, which statistic and what variation allowance. The proposed rule is at least three runs of the unchanged workflow on one fixed commit and the same number of final runs, the median with its spread, and one extension of three more runs for a BORDERLINE result. A different rule changes how many runs B2 and B9 start.
- Who approves ledger actions, and who replaces the pending approver of the 191 seeded `keep` rows (their approver reads "pending: reviewer of this pull request"; N-12). The answer names a person or role; until then the check prints that those rows still wait for their approver.
- Coverage that may move later: whether a test may move from the per-push lanes to a merge-only or scheduled lane (a ledger `move` row with a later trigger). Yes: such rows are allowed once their lane has an approved assignment and a run on its own trigger. No: only drops, merges, reductions and `keep` rows are used.
- The two build decisions recorded in the Constraints of the plan, which the owner may reverse: the serial hook lane (`lint-serial`) is recorded like the other three lanes, and a record from an earlier attempt of the same run and commit counts for a job whose result is `success` when failed jobs are re-run. Reversing the first removes the lane from `tests/ci_support/lanes.yaml`, the `lint` job and the summary check; reversing the second makes a partial re-run need a fresh record for every lane.

## What this plan delivers, said plainly

This plan delivers the foundation and the tools: the recorder (`--ci-record`), the lane table, the ledger, the completeness checks, the fail-closed `Test Summary`, the manual-only `CI trial` workflow, the ten saved trial manifests, the local commands (`make ci-check`, `make ci-lane`), the documentation and the held-back draft. It does not deliver the fivefold result. A pull request from this plan therefore refers to the issue (`Refs IronbellyOrg/IronClaude#1420`) and does not claim to fix it.
