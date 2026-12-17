---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueBody-20261216-215139
version: "1"
priority: High
created_date: "2026-12-16"
---

# Fix the record.sh argument-list defect and the rehearsal runbook gaps (issue 1423)

Source: ./source.md
Goal: `record.sh build` and `record.sh post` work on a catalogue whose row-issue bodies together exceed 131,072 bytes, no release-testing script passes a catalogue-sized value as one `jq` command-line argument, and the rehearsal runbook states the five missing prerequisites and limits, each pinned by a test that fails when its sentence is removed.

## Constraints

- Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_step_files.py`. No size limit is placed on the diff. A change that needs another file stops and asks first.
- Keep every refusal token and message of the scripts exactly as it is, including `REFUSE gh_failed: jq failed while matching the rows to their issues`, and keep every JSON shape the scripts build.
- Do not truncate data, shrink the catalogue or raise the argument limit as a substitute for moving the data off the command line.
- New tests read only tracked repository files, use temporary fixtures and the fake `gh` of `tests/skills/release_testing_fakes.py`, and need no live GitHub or Orca call. Delete nothing with `rm`.
- The runbook edits are instructions for a person. Nothing in this plan runs a GitHub or Orca write.
- The runbook keeps its writing rules: no em dash or en dash, times in US Central, no upstream repository name, every `gh` command names its repository, every shell variable is set in the block that uses it.

## Phase 1: Prove the defect first

## Task 1: Add the failing-first large-catalogue test for build and post

Add two tests to `tests/skills/test_release_testing_record.py`, next to the existing build and post tests (the `world` fixture at line 1058, `arm_build(..., subs=...)` at 1120, `run_build` at 1146, `run_post` at 2974). Each builds sub-issue records with `sub(...)`-shaped fields but with padded bodies: the marker line stays on its own line, a long filler line follows, every body is below 131,072 bytes and the sum of all bodies is above 131,072 bytes (use enough rows from `ROW_NUMS`, or extra sub-issues through `extra_subs`, to reach the sum). Give every row a passing result for the live head (`all_pass`) so that only the transport can fail. The first test runs `run_build`; the second runs `run_post` with `GO`.

Before any script change, run the two tests and save their output to `./artifacts/task1-fail-before.txt`. Both must fail at the transport (the `REFUSE gh_failed: jq failed while matching the rows to their issues` line, exit code 1) and the post test must show that `comment_calls(repo)` is empty, so the failure is the defect and not a missing fixture.

Acceptance criteria:
- A test in `tests/skills/test_release_testing_record.py` asserts, with explicit numbers, that the combined UTF-8 size of the padded bodies is above 131072 and that each single body is below 131072.
- The build test asserts exit code 0, the line `VERDICT PASS` and a full `RECORD` block once the defect is fixed; the post test asserts `POSTED record #41 GO <head>` and exactly one `issue comment` call on the parent once the defect is fixed.
- `./artifacts/task1-fail-before.txt` shows both new tests failing on the unfixed scripts with `jq failed while matching the rows to their issues` and an empty list of comment calls for post.
- No existing test in `tests/skills/test_release_testing_record.py` is changed by this task.

## Phase 2: Repair record.sh

## Task 2: Pass the sub-issue records to jq through a file in build_rows

Depends on: Task 1

In `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, change `build_rows` (line 654) so the `SUBS` collection reaches `jq` through a file read (`--slurpfile` of a file under `$WORK`, written with `printf '%s'` so no new argument carries it) and not through `--argjson subs "$SUBS"` at line 656. Inside the jq program `$subs` becomes `$subs[0]`; the program text, the output shape of `ROWSX` and the refusal at line 670 stay the same. `build_rows` is called only by `compute_build` (line 808), which `cmd_build` (line 820) and `cmd_post` (line 870) call, so one fix covers build and post.

Acceptance criteria:
- `record.sh` no longer contains `--argjson subs`; the sub-issue data is read from a file.
- The two tests of Task 1 pass, and the refusal line `REFUSE gh_failed: jq failed while matching the rows to their issues` is still reachable: a new test puts a `jq` wrapper in `repo.bin_dir` (first on PATH) that fails only the call that binds `subs`, and asserts that line and exit code 1. A non-JSON sub-issue list cannot prove it, because `read_subs` refuses that first with `the sub-issue list of #P is not JSON`.
- Every existing build and post test in `tests/skills/test_release_testing_record.py` still passes, including the test that pins `text.count("compute_build\n") == 2` (no new bare `compute_build` line is added).

## Task 3: Pass rows, carry decisions and waivers to the final jq through files, with tests that enlarge each

Depends on: Task 2

In `record.sh`, change `compute_build` (line 789, the jq call at line 812) so `ROWSR` (the rows with their parsed results), `CARRY_JSON` and `WAIVERS` reach `jq` through files under `$WORK` and not through `--argjson rows`, `--argjson carry` and `--argjson w`. Keep `"$FINAL_JQ"` as the only jq program argument at its call, because `tests/skills/test_release_testing_record.py:3041` counts that exact string once in `record.sh`. Put the three rebinding lines `($rows[0]) as $rows | ($carry[0]) as $carry | ($w[0]) as $w |` in the `FINAL_JQ` variable itself (for example at the top of its heredoc at line 502, ending with `|` because the heredoc starts with `def lastw`), so its variable names and logic do not move and the count stays 1. Look at the other `jq` calls of `cmd_build` (line 821, `--arg warns`, `--arg cap`) and decide each on its size: `WARNS` grows with the number of warning lines, so read it from a file as well if it can reach the limit, and leave `CAP_SENTENCE` (a fixed sentence) alone.

First write the tests, then show them failing, then make the change. Add to `tests/skills/test_release_testing_record.py`: a test that makes the parsed results of one row larger than 131,072 bytes together (for example one result comment with several thousand `FINDING Note` lines, each valid under `parse_result` at line 484 of `record.sh`) and a test that posts several thousand valid `WAIVE` comments on the parent so `WAIVERS` is larger than 131,072 bytes. Both assert that `run_build` no longer stops with `REFUSE gh_failed: jq failed while computing the statuses` and that the report is complete. Record the failing run on the unfixed script in `./artifacts/task3-fail-before.txt`.

Acceptance criteria:
- `record.sh` no longer contains `--argjson rows`, `--argjson carry` or `--argjson w`; the three values are read from files.
- The two new tests fail on the script as it was before this task (output in `./artifacts/task3-fail-before.txt`) and pass after it; if `parse_result` or the waiver parser truncates a value so that the data cannot reach 131,072 bytes, the task says so in `./artifacts/task3-fail-before.txt` and keeps a test that pins the file-based transport by reading `record.sh`.
- `cmd_build` and `cmd_post` print the same report and record as before for the existing fixtures (all existing build and post tests pass without edits).
- The refusal `REFUSE gh_failed: jq failed while computing the statuses` is still printed when the final jq fails: a new test uses a `jq` wrapper in `repo.bin_dir` that fails only the final computation call (the one that receives the rows, carry and waiver files, not the earlier `--slurpfile` calls) and asserts that line and exit code 1.

## Phase 3: Repair the other scripts and prove nothing is left

## Task 4: Pass the proposal rows and the per-row criteria without large arguments

Depends on: Task 1

In `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, change `cmd_propose` (line 370, the jq call at line 407) so the catalogue rows and the human-row list (`$rows`, `$humans`) reach `jq` through files and not through `--argjson rows` and `--argjson humans`; keep the existing `--slurpfile team` and `--arg key`, the `PROPOSE_JQ` logic (line 306), which gains only a rebinding of `$rows[0]` and `$humans[0]` at the start of the program because `--slurpfile` wraps each value in a one-element array (as `$team[0] as $t` at line 316 already does), and the failure path that sets `TEAM_STATE=invalid` with the reason `the team file could not be read for the proposal` (lines 408 to 410). `cmd_propose` has no `make_work`, so the two files come from `<(printf '%s' ...)` process substitution.

In `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, change `append_row` (line 367, jq call at line 375) so the combined acceptance criteria text `$crit` (the part of a row that grows with the number of steps in its step file) is read with `--rawfile` from a file or process substitution and not with `--arg crit`; leave the other short `--arg` values (id, check, steps, covers, paths, safety, complexity, priority, runner, tiers, tests, login, human) as they are. `append_row` is called only by `expand_rows` (line 387), which `build_rows` of `record.sh` and `cmd_rows` (line 849) of `file-tests.sh` call, so both are covered by one change.

Add tests to `tests/skills/test_release_testing_file_tests.py`: a proposal over a catalogue whose rows (or human-row list) are larger than 131,072 bytes prints the same `ASSIGN` lines as a small one would for the same rows, and a row whose step file holds enough Tier A and B entries to make the combined criteria larger than 131,072 bytes is still filed with its full criteria text. Keep the existing test that fakes a `jq` which exits 3 on `--slurpfile` (line 555) passing: it proves that a jq failure still marks the team invalid.

Acceptance criteria:
- `file-tests.sh` no longer contains `--argjson rows` or `--argjson humans`, and `common.sh` no longer contains `--arg crit`.
- The new tests in `tests/skills/test_release_testing_file_tests.py` fail on the scripts before this task and pass after it; when a value cannot reach 131,072 bytes through the real parsers, the test says so in a comment and pins the file-based transport by reading the script text.
- Every existing test in `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_protocol.py` (which lists `expand_rows` and `append_row`) passes unchanged.
- The `TEAM invalid` path and the `rows` filing output (`FILED`, `SET`, `ROWS filed=...` lines) are unchanged for the existing fixtures.

## Task 5: Record the argument audit and pin it with a static test

Depends on: Task 2, Task 3, Task 4

Write `./artifacts/argv-audit.md`: a table of every `jq` call in the four scripts `common.sh`, `file-tests.sh`, `promote.sh` and `record.sh` that passes a value with `--arg` or `--argjson`, with the size class of that value (fixed or short, one row, or grows with the catalogue, the comments or the issues) and the decision (kept or moved to a file). The audit starts from `grep -n -- '--arg\|--argjson' ` over `src/superclaude/skills/sc-release-testing-protocol/scripts/` and also covers any `gh` call that receives a body as an argument (the scripts use `--body-file`, so none is expected). Any value found that grows and is still an argument is fixed in this task, in the file that holds it.

Add a static test to `tests/skills/test_release_testing_record.py`, modelled on the one in `tests/pr_submit/test_static_grep.py` (lines 335 to 338 and 384): it reads the four script files and fails when `--argjson` or `--arg` carries one of the growing variables (`SUBS`, `ROWSR`, `ROWSX`, `CARRY_JSON`, `WAIVERS`, `ROWS_JSON`, `rows`, `humans`, `crit`, `COMMENTS`, `CAND`).

Acceptance criteria:
- `./artifacts/argv-audit.md` lists every `--arg` and `--argjson` use of the four scripts with a decision, and no row says "grows" next to "kept".
- The static test fails when `--argjson subs "$SUBS"` is put back into `record.sh` (show it once by a temporary copy of the script text in the test, not by editing the real script) and passes on the repaired scripts.
- `uv run pytest tests/skills/test_release_testing_record.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_protocol.py -q` passes.

## Phase 4: Fix the rehearsal runbook

## Task 6: Add the package, Orca and Project steps to the runbook

Depends on: Task 1

Edit `docs/testing/release/rehearsal.md` (prerequisites start at line 26, block 2 at line 57, block 6 at line 135) in the repository's existing style (plain sentences, fenced blocks that set their own variables, `<real-checkout>`, `<scratch-owner>`, `<scratch-repo>` and `<scratch-clone>` placeholders):

- Under the scratch-repository prerequisites add a bullet that the Python package `superclaude` installed on the machine must be current, with the command `pipx install --force <real-checkout>` and the check `pipx list --short`, and says why: an old package (6.1.0 in the first rehearsal) has no `worktree_same_repo`, and `/sc:pr-submit --worktree` and the claim then stop with nothing created, not with `pr_head_mismatch` or `worktree_invalid`. `worktree_same_repo` is defined in `src/superclaude/pr_submit/fsm.py`.
- In block 6, after the clone, add a block that registers the scratch clone in Orca (`orca repo add --path <scratch-clone> --kind git --json`) and says that without it `/sc:issue --claim` stops at its worktree step with `W-ORCA-LIST-FAILED` and writes a failed handoff. `W-ORCA-LIST-FAILED` is a code of `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`.
- In block 7 or block 2, add the step that adds the parent issue to the linked Project by hand when `file-tests.sh open` stops with `UNSET parent Status Backlog: issue is not in the Project`, with the command `gh project item-add <project-number> --owner <scratch-owner> --url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>`, then run `open` again. The sentence says that a Project copied from the template has no workflow that adds new issues, so only the parent needs this step because the script adds each row itself.

Acceptance criteria:
- `docs/testing/release/rehearsal.md` holds the exact strings `pipx install --force <real-checkout>`, `worktree_same_repo`, `orca repo add --path <scratch-clone> --kind git`, `W-ORCA-LIST-FAILED`, `gh project item-add <project-number> --owner <scratch-owner> --url https://github.com/<scratch-owner>/<scratch-repo>/issues/<P>` and `issue is not in the Project`.
- The runbook holds no em dash or en dash and no upstream repository name, and every new fenced block sets the variables it uses.
- `worktree_same_repo` appears in `src/superclaude/pr_submit/fsm.py` and `W-ORCA-LIST-FAILED` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (Task 8 pins both).

## Task 7: State what the seed can and cannot prove, and paginate the first probe

Depends on: Task 6

In `docs/testing/release/rehearsal.md` block 3 (the seed, line 74) add a short paragraph after the seed description that names exactly which rows the stub seed can prove and which it cannot. From the first rehearsal and the catalogue (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`): the stub seed can prove only `C1` (the workflow named `Tests` runs and passes) and `R1` (the promotion pull request review); it cannot prove the rows `G01` to `G18` and their Tier C rows `G01C` to `G17C`, `B1` (no `docs/releases/v0.0.1.md`, no installable product), `U1` to `U3`, `A1` to `A6` and `P1`, because the seed holds no product code, no `tests/` folder, no `plugins/` folder and no `docs/testing/v5.0.0` guides. It says that these rows end `FAIL`, `SKIP` or `MISSING`, that the record verdict is `FAIL` and the decision `NO-GO`, and that the rehearsal proves the promotion path, the filing and the record script, not the product. Also update the sentence at the start of block 3 that calls the seed small on purpose so the two do not contradict each other.

In block 8, change the first probe to count every page: `gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues --jq '.[].number' | wc -l`, with one sentence that the API returns 30 items per page, so the old `--jq 'length'` form printed 30 for 47 filed rows. Update the "Expected" sentence under it and the "What to record" table line that mentions the number of sub-issues, if it names the probe.

Acceptance criteria:
- The runbook names `C1` and `R1` as the only rows the stub seed can prove and names every other catalogue row (the ranges `G01` to `G18`, `G01C` to `G17C`, `B1`, `U1` to `U3`, `A1` to `A6`, `P1`) as unproven.
- The first probe of block 8 holds `--paginate` and `wc -l`, the sentence names the 30 items per page, and the text `--jq 'length'` no longer appears on a `sub_issues` line.
- The seed paragraph and the sentence "The seed is small on purpose" do not contradict each other.

## Phase 5: Pin every runbook addition with a test

## Task 8: Extend the runbook check and its damage tests for all five additions

Depends on: Task 6, Task 7

In `tests/skills/test_release_testing_step_files.py` extend `rehearsal_problems` (line 613) and the damage list of `test_the_rehearsal_check_names_each_damage` (line 697):

- Add the new required strings of Task 6 and Task 7 to the checks, one problem line per missing string, so each removed sentence fails.
- Leave `REPO_NAMED` (line 593) unchanged. Add an anchored `re.match` allowance for the `gh project item-add ... --url https://github.com/<scratch-owner>/<scratch-repo>/issues/` line beside the existing anchored match at lines 638 to 640 (that line names its repository in the `--url` value and takes `--owner`, not `--repo`), so any other `gh` line without a repository is still rejected. Add a damage case that removes the URL from that line and expects `does not name its repository`, and one that adds another `gh` line carrying only that URL and expects the same problem.
- Add tests that tie the new sentences to the code: `worktree_same_repo` is defined in `src/superclaude/pr_submit/fsm.py`; `W-ORCA-LIST-FAILED` is in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`; the catalogue ids of `templates/catalogue.md` are exactly the group rows `G01` to `G18` plus `C1`, `B1`, `U1`, `U2`, `U3`, `A1` to `A6`, `P1`, `R1`, and the runbook's proven list is `C1` and `R1` only, so a new or removed catalogue row fails the test until the runbook is updated.
- Add one damage case per addition (package step, Orca registration, Project step, rows the seed cannot prove, paginated probe) that removes or reverts the added text in a copy and expects its problem line, and a case that restores the unpaginated `--jq 'length'` probe and expects the pagination problem.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_step_files.py -v` passes, and each of the five new damage cases fails the check on the damaged copy and passes on the real runbook.
- The existing damage cases and the existing checks (writing rules, repository names, same-block variables) still pass without being loosened, except for the one anchored `gh project item-add` allowance.
- A reader who deletes any one of the five added runbook sentences gets a failing test that names it.
- `make lint`, `uv run pytest -q`, `make sync-dev` and `make verify-sync` each pass; if the full suite fails for a reason the change cannot cause, the same failures are shown on a clean `origin/integration` checkout.
