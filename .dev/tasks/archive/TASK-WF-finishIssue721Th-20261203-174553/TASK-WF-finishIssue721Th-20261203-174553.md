---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-finishIssue721Th-20261203-174553
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Finish issue 721: switch the claim to the evidence-based estimate

Source: ./source.md
Goal: The claim reads its launch level, complexity word and effort estimate from the evidence-based estimator (phase 3 of `refs/estimate.md`), using a dataset rebuilt from every session log on this machine, with the owner's constants of 3 Dec 2026, a rebuilt `data/estimate-table.json`, an updated status document, and a before-and-after table of launch levels and chains ready for the pull request description.

## Constraints

- The owner's brief is `.dev/issues/721/owner-wrapup-1.md`; its decisions are final and are restated in the tasks. Owner values: floor 3, primary idle threshold 900 seconds, clock end `merge`, range quantiles p25 and p75, no extra allowance (`allowance_form` `total_share` with `allowance` 0), simple versus medium line recomputed from the rebuilt data (4 hours unless the data moves it). Acceptance margin, confusion cap and minimum evaluable coverage (id O-9) are "not applicable: no earlier estimator, owner decision 3 Dec 2026". Do not build `superclaude estimate backtest`.
- Work on the branch `clayphi/issue-721-wrapup` (already created from `origin/integration`). Never commit to `integration`, `master` or `main`. Never merge. Never force-push. Never add a remote. Push and the pull request are made by the coordinator session with `/sc:pr-submit --monitor 3`, not by a task.
- Use UV for every Python run (`uv run pytest`, `uv run python -I`, `uv run superclaude ...`). No network call is needed or allowed in this plan (`rebuild` is offline).
- Commit nothing from a non-public repository: everything under `.dev/estimation/local/` stays ignored by `.dev/estimation/.gitignore`. Public and non-public records stay in their own folders as the snapshot rules say.
- Edit skill text only under `src/superclaude/skills/sc-issue-protocol/`; run `make sync-dev` then `make verify-sync` after a skill text change. The dev copies that `make sync-dev` writes under `.claude/` are never staged and `git add -f` is never used.
- `.dev/tasks/` is always staged with `git add .dev/tasks` when a commit is made. Commit messages end with the line `Co-Authored-By: Claude Code <noreply@anthropic.com>`.
- Order matters: `policy.json` is edited before the dataset is rebuilt (a snapshot records the policy hash and `estimate build-table` refuses a mismatch), and `data/estimate-table.json` is rebuilt after the last edit of `refs/estimate.md` (its header holds the definitions hash and the lookup refuses a table whose hash differs).

## Phase 1: Policy record and dataset from every session log

## Task 1: Record that the acceptance values are not applicable

Edit `.dev/estimation/policy.json`: for the three objects `acceptance_margin`, `confusion_cap` and `minimum_evaluable_coverage` (all id O-9), keep `owner_value` and `illustration` as they are and add the key `status` with the exact text `not applicable: no earlier estimator, owner decision 3 Dec 2026`. Append one line to `.dev/estimation/policy-hash.txt` in its form `<sha256 of the new policy.json> <reason>` with the reason `O-9 not applicable, owner decision 3 Dec 2026` (read how `check_policy` in `src/superclaude/cli/estimate/build_dataset.py` computes and compares the hash, and compute the new hash the same way; never edit an earlier line). The same decision goes into `.dev/estimation/preregistration.draft.json` only if that file has a note or status field beside its three acceptance fields; do not add a new schema key there.

Acceptance criteria:
- `.dev/estimation/policy.json` is valid JSON, holds the exact status text on the three O-9 objects and changes nothing else.
- `check_policy` in `src/superclaude/cli/estimate/build_dataset.py` accepts the new `policy.json` against the last line of `.dev/estimation/policy-hash.txt` (run `uv run pytest tests/estimate/test_build_dataset.py -q`, and a one-line call of `check_policy` on `.dev/estimation`).
- `uv run pytest tests/estimate -q` shows no new failure compared with `origin/integration` (two tests of `tests/cli/eval/test_claude_process_adapter.py` already fail for lack of `ruff` and are not in this folder).

## Task 2: Let `rebuild` re-scan the session logs on this machine

Depends on: Task 1

Today `rebuild` in `src/superclaude/cli/estimate/rebuild.py` reads `local/<first_id>/transcript-intervals.jsonl`, the scan of 30 Nov 2026, and `rebuild()` refuses when the interval hash differs from the first snapshot, so logs written since then are never used; `transcripts.run` in `src/superclaude/cli/estimate/transcripts.py` can scan `~/.claude/projects` (`transcripts.PROJECTS`, `scan(projects, repos)`) but no `superclaude estimate` verb calls it and it needs a pending survey. Add an optional `projects` argument to `rebuild.rebuild` and a flag `--rescan-transcripts` (with `--projects DIRECTORY`, default `transcripts.PROJECTS`) to `rebuild_command` in `src/superclaude/cli/estimate/cli.py`. When the flag is given, `rebuild` scans the projects folder with `transcripts.scan` for the repositories of `survey.json` and `survey-local.json` of the first snapshot (`survey.scope_of`), writes `transcript-intervals.jsonl` and `transcript-coverage.json` into `visibility.pending_root(visibility.NON_PUBLIC, root)` in the same sorted form and through the same `visibility.write_record` call as `transcripts.run` (move that shared part into one function in `transcripts.py`; do not copy it), and passes that interval file to `build_dataset.run`. The raw-input hash equality check stays; only the interval-hash equality is skipped, because the interval file is meant to differ. Without the flag nothing changes. Add `tests/estimate/test_rebuild.py` with a fixture snapshot and a fixture projects folder in `tmp_path`.

Acceptance criteria:
- `uv run superclaude estimate rebuild --help` lists `--rescan-transcripts` and `--projects`; `tests/cli/test_estimate_registered.py` still passes.
- `tests/estimate/test_rebuild.py` proves three things: a record whose only matching events sit in a transcript added after the first snapshot goes from `active_coverage` `unavailable` to `complete`; without the flag the result equals today's result byte for byte; and a changed raw page still raises `RebuildError`.
- No message text reaches any written file (the test reuses the check of `tests/estimate/test_transcripts.py::test_no_message_text_reaches_any_output_file`).
- `uv run pytest tests/estimate/test_transcripts.py tests/estimate/test_build_dataset.py tests/estimate/test_committed_privacy.py -q` passes.

## Task 3: Rebuild the dataset and report the new coverage counts

Depends on: Task 2

Run `uv run superclaude estimate rebuild 4ee616f7a807 --rescan-transcripts` from the repository root (the first snapshot is `.dev/estimation/dataset/4ee616f7a807/`; it is never written to). `~/.claude/projects/` holds about 390 main session logs and subagent logs below them; every one is read. Write `.dev/estimation/evidence/dataset-rebuild-20261203.md` with: the new snapshot id; the count of records whose `active_coverage` is `complete`, `partial` and `unavailable` for all records (the old counts are 7, 16 and 32 of 55); the same three counts for public records alone, and for non-public records as three bare counts with no repository named; the transcript coverage figures of `transcript-coverage.json` (file counts and the oldest timestamp, no path of a non-public repository); and any rebuild message that refused or skipped something. Copy no figure by hand: generate the counts with a short `uv run python -I` call over `dataset.jsonl` of the new snapshot and paste its output.

Acceptance criteria:
- A new folder `.dev/estimation/dataset/<new id>/` holds `dataset.jsonl`, `manifest.json`, `table.json` and `table-report.md`, and its `manifest.json` names `4ee616f7a807` as `input_snapshot`.
- `.dev/estimation/evidence/dataset-rebuild-20261203.md` states the three coverage counts for all, public and non-public records, and they add up to the record count of the manifest.
- `git status --short` shows nothing under `.dev/estimation/local/` and `git check-ignore -v .dev/estimation/local/<new id>` names `.dev/estimation/.gitignore`; `uv run pytest tests/estimate/test_committed_privacy.py -q` passes.
- Nothing else in the repository changed except the new snapshot folder, the evidence file and the Task 1 and Task 2 files.

## Phase 2: Simple versus medium line

## Task 4: Recompute the simple versus medium line from the rebuilt data

Depends on: Task 3

The owner's rule: the line `band_simple_medium_h` is "the range from the evidence". On the old snapshot `4ee616f7a807` the three records with complete working time that the claim labelled medium took 4.05, 5.08 and 5.15 hours and none was below 4; no simple record had complete coverage. From `.dev/estimation/dataset/<new id>/dataset.jsonl` take the records with `active_coverage` `complete` and read working time at the idle threshold 900 seconds (the field of `src/superclaude/cli/estimate/active_time.py` for that threshold) next to the recorded complexity word of the claim. Write `.dev/estimation/evidence/band-simple-medium.md` with, per recorded word (simple, medium, complex): n, the smallest and the largest working time, and the record identifiers (issue key only for public repositories, counts only for non-public). The value is 4 when the largest simple time is at most 4 and the smallest medium time is at least 4, or when one side has no complete record; when the two sides overlap or the gap lies elsewhere, the value is the whole hour inside the gap (the lowest whole hour that is at least the largest simple time and at most the smallest medium time), and when no whole hour fits, keep 4 and say why. The file states the chosen value, whether it differs from the 4 hours of the rubric in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, and which side rests on thin data.

Acceptance criteria:
- `.dev/estimation/evidence/band-simple-medium.md` holds the chosen number in one line of the form `band_simple_medium_h: <number>` and the n per word.
- Every figure in it is reproduced by the `uv run python -I` call quoted in the file.
- When the number is not 4 the file says plainly that the data moved the line and by how much.

## Phase 3: The switch (phase 2 of `refs/estimate.md`)

## Task 5: Set the owner values and switch the claim text to phase 2

Depends on: Task 4

Edit the fenced `estimate_constants` block of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: `phase` 2, `floor` 3, `primary_idle_s` 900, `clock_end` `"merge"`, `band_simple_medium_h` the number of Task 4, `range_quantiles` `["p25", "p75"]`, `allowance_form` `"total_share"`, `allowance` 0 (`check_allowance` in `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` accepts a `total_share` number of 0 or more; with 0 the basis line says `allowance total_share 0` and raises no error). Fix the prose of the same file that says an owner value is `null` or that a phase is blocked: the `Definition: time basis`, `Definition: time basis: elapsed time` and `Definition: time basis: standard allowance` paragraphs, the `Phases` section (phase 2 is live from this commit, with the owner's decisions of 3 Dec 2026 as the approval; the before-and-after table is in the pull request description; phase 3 text stays for Task 9), the table of summary lines (the Phase 2 column is now the live one), and the `Set by` column of the constants table (the value is the owner's, set 3 Dec 2026). Then edit, in `src/superclaude/skills/sc-issue-protocol/`: `refs/claim.md` (the heading and text of "Step 4b: estimate job (shadow)" and the sentence that `Complexity:`, `Effort estimate:` and `spec-route:` stay as the worker wrote them, which is now false for `Complexity:` and `Effort estimate:`; the rubric table under "Effort and complexity rubric" stays as the fallback and says so; the Wave 5 step 3 "Launch level rule" text stays, because it reads the two lines the lookup now writes), `templates/issue-summary.md` (the heading of the marked estimate block loses "not used for routing"), and the `SKILL.md` rows that say "phase 1, shadow" (find them with `grep -n -i "shadow\|phase 1" SKILL.md refs/*.md templates/*.md`). Keep every `Definition:` paragraph's own wording otherwise, because `tests/skills/test_issue_estimate_constants.py` fails when another ref repeats a defining sentence. Do not touch `data/estimate-table.json` here.

Acceptance criteria:
- `uv run python -I src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py --help` still runs, and `owner_values` of `estimate_lookup.py` called on the new block returns `ready` true and an empty `missing` list.
- `grep -n -i "until Clay\|null until\|phase 2, the switch, is blocked" src/superclaude/skills/sc-issue-protocol/refs/estimate.md` prints nothing.
- `refs/claim.md` no longer calls Step 4b shadow and no longer says that `Effort estimate:` stays as the worker wrote it; `grep -n "Launch level rule" src/superclaude/skills/sc-issue-protocol/refs/claim.md` still finds the Wave 5 step.
- `make sync-dev` and `make verify-sync` both succeed.

## Task 6: Rebuild the reference table and update the pinned tests, status document and commit the switch

Depends on: Task 5

Run `uv run superclaude estimate build-table --snapshot .dev/estimation/dataset/<new id> --source-commit "$(git rev-parse HEAD)"` to rewrite `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` (the command writes it at its default path; `src/superclaude/cli/estimate/estimate_table.py` `build` refuses when `policy.json`, the registry or the snapshot disagree). Then update what pins the old state: in `tests/skills/test_issue_estimate_constants.py` change `shipped_state_problems` and `test_shipped_block_is_in_the_shipped_state` from "phase 1 and every owner value null" to the values of Task 5 with phase 2, and fix `test_phases_section_states_the_state_and_names_the_status_document`; in `tests/estimate/test_estimator_status.py` change `test_owner_values_are_null_in_the_shipped_block` and the line form it requires for every owner key (`- <key>: <value>`); in `.dev/estimation/evidence/estimator-status.md` rewrite section 3 (phase 2 is built and live, issue 772 merged on 3 Dec 2026 as pull request 1130, the owner approved by his decisions of 3 Dec 2026), section 4 (every owner value with its new value in the line form the test reads, O-9 "not applicable: no earlier estimator, owner decision 3 Dec 2026", and that no backtest is built), and the header sentence "phase 1"; keep every figure in section "What the evidence shows about growth with complexity" matching the table report of the new snapshot (the test checks it against `table-report.md`, so name the new snapshot folder there). Fix any other test that fails because of the switch (candidates: `tests/skills/test_issue_estimate_claim_wiring.py`, `tests/skills/test_issue_estimate_apply.py`, `tests/skills/test_issue_protocol.py`, `tests/estimate/test_estimate_table.py`); change an expectation only when it pins the old state, never to hide a real failure. When these pass, stage `.dev/tasks` and the changed files and make one commit on the branch with the subject `feat(estimate): switch the claim to the evidence-based estimate (phase 2, issue 721)`.

Acceptance criteria:
- `uv run pytest tests/estimate tests/skills/test_issue_estimate_constants.py tests/skills/test_issue_estimate_lookup.py tests/skills/test_issue_estimate_apply.py tests/skills/test_issue_estimate_record.py tests/skills/test_issue_estimate_filter.py tests/skills/test_issue_estimate_agent.py tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_protocol.py tests/hooks/test_estimate_agent_guard.py -q` passes.
- `estimate_lookup.py apply` run with the shipped table and constants on a fixture summary (the fixture of `tests/skills/test_issue_estimate_apply.py`) writes a basis line that starts `reference class` or `thin evidence` with the snapshot id of the new dataset and no `owner values not set` clause; the header `definitions_sha256` of `data/estimate-table.json` equals the hash of the committed `refs/estimate.md`.
- `git log -1 --stat` lists no path under `.dev/estimation/local/` and no path of a dev copy under `.claude/`; `git status --short` is clean apart from untracked `.dev/issues/` files.

## Phase 4: Adoption (phase 3 of `refs/estimate.md`)

## Task 7: Let `build-table` record the adopted arm

Depends on: Task 6

`build` in `src/superclaude/cli/estimate/estimate_table.py` hard-codes `"adopted_arm": None` in the header (line 123), and `_headline` in `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` (line 1467) writes the class p50 as the `Effort estimate:` only when that header value is not null. Add an optional `adopted_arm` argument to `build` and `run` of `estimate_table.py` and a `--adopted-arm TEXT` option to `build_table_command` in `src/superclaude/cli/estimate/cli.py` (default none, so every existing call keeps its output). Extend `tests/estimate/test_estimate_table.py` with a test that the option puts the text in the header and that without it the header stays `null`.

Acceptance criteria:
- `uv run superclaude estimate build-table --help` lists `--adopted-arm`; a run without it writes a table byte-identical to the one of Task 6.
- The new test in `tests/estimate/test_estimate_table.py` fails when the option is ignored.
- `uv run pytest tests/estimate/test_estimate_table.py tests/cli/test_estimate_registered.py tests/skills/test_issue_estimate_lookup.py -q` passes.

## Task 8: Adopt the class figure and commit the adoption

Depends on: Task 7

Set `phase` to 3 in the constants block of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` and fix its `Phases` section (phase 3 is live from this commit; the owner decided on 3 Dec 2026 that no earlier estimator exists, so the acceptance rule of the proposal does not apply and no back-test gate is built; the headline is the class p50, else the coarser key, else the worker `Total:`). In `src/superclaude/skills/sc-issue-protocol/refs/claim.md` make the Step 4b text say that the headline `Effort estimate:` is now the class p50 of `estimate_lookup.py apply` when the class is not thin, else the `Total:` of the breakdown (phase 3 column of the table of summary lines in `refs/estimate.md`). Rebuild the table with `uv run superclaude estimate build-table --snapshot .dev/estimation/dataset/<new id> --source-commit "$(git rev-parse HEAD)" --adopted-arm class-median` (the label `class-median` names the arm in the header; say in the pull request description that this label is a choice of this change, since the design does not name one). Update `.dev/estimation/evidence/estimator-status.md` (section 3: phase 3 is live and why no back-test; `adopted_arm` is `class-median`) and the tests that pin phase 2 (the Task 6 edits in `tests/skills/test_issue_estimate_constants.py` and `tests/estimate/test_estimator_status.py` now expect `phase` 3; `tests/estimate/test_estimate_table.py` still expects `null` only for a table built without the option). Run `make sync-dev` and `make verify-sync`. Make one commit with the subject `feat(estimate): adopt the class figure as the claim estimate (phase 3, issue 721)` after staging `.dev/tasks` and the changed files.

Acceptance criteria:
- `jq .header.adopted_arm src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` prints `"class-median"`, and `jq .header.definitions_sha256` equals the hash the lookup computes for the committed `refs/estimate.md`.
- `estimate_lookup.py apply` on the fixture of `tests/skills/test_issue_estimate_apply.py` with a not-thin class writes `- Effort estimate: <class p50> hours` and the headline source `class_p50`; with a thin class it writes the `Total:` and the basis `no adopted reference class: worker breakdown total`.
- The same pytest list as in Task 6 passes, and `make verify-sync` succeeds.
- `git log -2 --oneline` shows the switch commit and the adoption commit as two separate commits, and `git log -1 --stat` lists no path of a dev copy under `.claude/` and nothing under `.dev/estimation/local/`.

## Phase 5: Before-and-after evidence for the pull request

## Task 9: Write the before-and-after table of launch levels and chains

Depends on: Task 8

The pull request description needs, for a sample of past claims, the launch level and chain row that the claim gave before (recorded complexity word and recorded hours, as in `.dev/estimation/evidence/registry-per-claim.md`) beside what it gives now. Add `.dev/estimation/tools/launch_before_after.py`, which reuses `launch_level` and `chain_row` of `.dev/estimation/tools/per_claim.py` and reads `dataset.jsonl` of the new snapshot and `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`. For each completed claim of a public repository with a linked merged pull request it prints: issue key, type, old word, old hours, old level, old chain row; new word (the structural word of the record's `subsystems`), new hours (the exact class p50 when the class is not thin at the floor 3, else the recorded hours, marked `no class figure`), new level, new chain row; and a mark for every row whose level or chain changed. Below the rows it prints counts of changed levels and changed chains, and a "thin data" section that lists each class with n below 3 and says plainly that its row rests on the recorded hours only. Non-public claims appear as counts only. It writes `.dev/estimation/evidence/launch-before-after.md`. Add `.dev/estimation/tools/test_launch_before_after.py` with one fixture dataset that covers an unchanged row, a changed level and a thin class.

Acceptance criteria:
- `uv run python -I .dev/estimation/tools/launch_before_after.py` writes `.dev/estimation/evidence/launch-before-after.md`; the file shows every public completed claim of the new snapshot (row count equals the count in `registry-per-claim.md` for the same snapshot after `per_claim.py` is rerun on it, or the difference is explained in the file).
- `uv run pytest .dev/estimation/tools/test_launch_before_after.py -q` passes and fails when `chain_row` is bypassed.
- The file names no non-public repository and `uv run pytest tests/estimate/test_committed_privacy.py -q` passes.
- A section "What rests on thin data" exists and names each class with n below 3.
- The files of this task are staged with `git add .dev/tasks` and the changed paths and committed with the subject `docs(estimate): before-and-after launch levels for the switch (issue 721)`.
