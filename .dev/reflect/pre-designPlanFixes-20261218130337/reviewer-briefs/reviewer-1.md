## T1 card excerpt

You are reviewer 1 (persona: analyzer). You audit the tasklist .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md against its spec .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md (a design document) for defects of substance: tasks that contradict the spec or each other, requirements the tasks do not deliver, acceptance criteria that cannot be met or cannot fail, task order or dependency errors, and plan steps that the real repository would reject (existing tests the plan forgot, wrong file or line facts). Read the repository files you need. Grade each finding by what changes if the flawed text is corrected. Blocking only when: Decision (correcting it would change a named decision, behavior, required output, acceptance check or quoted number the plan or design rests on, or its stated reason is false), Missing (a required deliverable, task, behavior or step named by the spec is absent in substance), or Safety (following the plan would lose or expose data or a secret, break a safety boundary, or act outside scope). Medium: a real weakness that blocks nothing above. Note: form only (wording, a wrong line number on a true statement). Unknown is not no: when unsure whether a finding is Blocking or Medium, say why and grade it Blocking only if one of the three bases holds. A zero-finding result is valid; then state what you checked. Never invent a finding. You may only Read, Grep and Glob; do not run commands or edit files; do not write any file: return the card as your final answer.

## Root cause / deviation section (analyzer slice)

I checked each item of section 10 of the spec against the new plan, then looked for defects the regeneration may have introduced.

- Section 10 carried out: the regression gate is in Task 11 acceptance; tests that need a `gh` call moved to Task 4; the scan skips a log that is not proof and the judge in Task 5 owns `version_missing` and `version_mismatch`; the three table rows with `NOT_OUTPUT` and the branch-name cut are Task 2; the Files-table row is in Task 3; the refusal-token exception and the `SCRIPTS` wiring are Task 8; the `refs/run.md:31` edit and the ban test are one task (Task 9); the Will Do and Will Not Do bullets are changed with the command file in Task 7; the `PROMOTED` row is edited in Task 8; the installer is not edited and Task 10 stops and reports instead; the role-values sentences are in Task 7; the whole-word and number-read-back tests are named in Tasks 3 and 6; the seen-flags reset is in Task 1; `release-pipeline.md` is a follow-up note in Task 11; `HOW-WE-WORK.md` lines 239 and 308 are in Task 11; the `PATH` folder without `timeout` is in Task 4.
- C-1 (possible Medium). Task 3's acceptance runs `tests/skills/test_release_testing_baselines.py`, whose A6 scan reads every `gh run ...` or `gh workflow ...` string in a `.sh` file (including header comments and messages). Task 3 documents `gh` command forms in its header and says only in Task 6 how to keep them scoped; Task 3 may fail its own acceptance on an unscoped header line. Ground: plan Task 3 paragraphs 1 and 4, Task 6 last sentence; `tests/skills/test_release_testing_baselines.py:187-244`.
- C-2 (possible Medium). Task 8 acceptance requires three test files to pass in full while `refs/run.md:31` still holds a `gh workflow run ... --repo <coder-repo>` span; the plan says the old exemption stays until Task 9, which is consistent, but Task 8's new `SKILL.md` Wave 3 sentence says the rule is "as `refs/run.md` says" before `refs/run.md` says it. Ground: plan Task 8 and Task 9.
- C-3 (Note). Several task bodies still name source lines by base numbers (`SKILL.md` lines 44, 48, 64, 78 to 80, 100); earlier tasks (Task 2, Task 3, Task 7) add rows and bullets above some of them, so numbers drift between tasks. The tasks quote text to find the place, so the numbers are locators only.
- C-4 (possible Missing). Spec section 7 lists `READ_ONLY` (`tests/skills/test_release_testing_protocol.py:72`) as not extended; the plan does not mention it. No task needs to touch it, so no gap.

## Structural section (refactorer slice)

- Order: Task 1 shared parsing; Task 2 settings and their forced test changes; Tasks 3 to 6 the script; Tasks 7 to 9 the text with the tests each edit forces; Task 10 install and release docs; Task 11 user docs and the gate. `Depends on:` names only lower task numbers.
- Blast radius: `parse_flags` has 10 callers in three scripts; Task 1 runs their test files. The text edits are paired with the tests they force in the same task (Will bullets with the command file; `refs/run.md:31` with the ban test; the table rows with `NOT_OUTPUT` and the branch-name cut).
- Size: Task 5 (dispatch to judge, with the largest test list) and Task 8 (SKILL.md edits and eleven generic test changes) are the largest tasks.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-18T12:59:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build

### .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md:1-187

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designPlanFixes-20261218-125911
version: "1"
priority: Medium
created_date: "2026-12-18"
---

# Release testing starts the Coder test template build itself

Source: ./source.md
Goal: After `/sc:release-testing` promotes a commit to staging, the skill itself starts the Coder staging template build for the promoted merge commit through the new `scripts/build-template.sh`, reads that one run back and reports the proven template version; the Coder repository, workflow file and branch are defaulted settings kept in one place; a failed or unprovable build is reported while the tests go on; and every task can pass its own acceptance criteria with only the tasks before it done.

## Constraints

- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.

## Phase 1: Shared flag parsing for the build helper

## Task 1: Add the three Coder flags and the repeat guard to `parse_flags`

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` (sections 3.2 and 3.3). In `parse_flags` (line 84) add the flags `--coder-repo`, `--coder-workflow` and `--coder-ref` to the closed list of known flags (line 89), each checked through `usage_error`: `--coder-repo` must match `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$` and must not equal `$UPSTREAM` (line 52) in any letter case; `--coder-workflow` must match `^[A-Za-z0-9][A-Za-z0-9._-]*\.ya?ml$`; `--coder-ref` follows the branch-name rule of line 102 (`^[A-Za-z0-9._/-]+$`, no leading dash, no `..`). Store the values in new variables `CODER_REPO_ARG`, `CODER_WORKFLOW_ARG` and `CODER_REF_ARG` declared in the State block, and teach `need_set` (line 156) the names `coder-repo`, `coder-workflow` and `coder-ref`. Add a variable `NO_REPEAT` (default empty) and a string of the flag names already seen that `parse_flags` resets at the start of every call; when `NO_REPEAT` is `1` and a name comes a second time, call `usage_error "<flag> is given twice"`. With `NO_REPEAT` empty the behavior stays as today (last value wins). `common.sh` gains no `jq` check (it already uses `jq`).

Create `tests/skills/test_release_testing_build_template.py` with its first cases. They source `common.sh` in a bash subprocess and call `parse_flags` and `need_set` directly: each new flag accepts a good value and stores it; each refuses a malformed value (a repo without a slash, a workflow with a slash or without `.yml` or `.yaml`, a ref with `..`, a value that starts with a dash); `--coder-repo superclaude-org/superclaude_framework` is refused in lower, upper and mixed case; a repeated flag is refused when `NO_REPEAT=1` and the last value is kept when it is not set; one shell calls `parse_flags` twice in a row with `NO_REPEAT=1` and the same flag in each call and neither call is refused (the seen list is reset); a call whose allowed-names string does not list the new names refuses them as unknown, as the existing scripts' calls do.

Moving lines in `common.sh` moves the three line numbers `common.sh:239`, `:243`, `:249` that `docs/testing/release/a6-baseline.md` lists on lines 27 to 29. Run `uv run pytest tests/skills/test_release_testing_baselines.py -q`, let it name the new numbers, and edit those three lines of `docs/testing/release/a6-baseline.md`.

Acceptance criteria:
- The new tests in `tests/skills/test_release_testing_build_template.py` fail before the `common.sh` edit (output saved to `./artifacts/t1-red.log`) and pass after it.
- `uv run pytest tests/skills/test_release_testing_promote.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_baselines.py -q` passes: the existing callers `promote.sh` (lines 230, 534, 573), `file-tests.sh` (lines 372, 659, 824) and `record.sh` (lines 445, 830, 878, 966) pass their own allowed-names lists, so the new names are not options of any of their subcommands.
- `docs/testing/release/a6-baseline.md` lists the new `common.sh` line numbers; `test_a6_baseline_lists_only_existing_files_and_lines` passes.
- `common.sh` has no new line that checks for `jq` and no new `REFUSE` line.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:84

## Phase 2: Settings and the build helper script

## Task 2: Add the three settings rows to the skill parameter table with the test changes they force

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` (section 4.1, "Shared skill parameters", lines 51 to 55): add three rows after `DOCS_DRIFT`: `CODER_REPO` (default `IronbellyOrg/Coder`, the Coder repository that holds the staging template workflow; the command option `--coder-repo` replaces it), `CODER_WORKFLOW` (default `coder-staging-template.yml`; replaced by `--coder-workflow`) and `CODER_REF` (default `main`, the branch of `CODER_REPO` the workflow runs from; no option). This is the one place that holds the defaults.

Make the test changes these rows force, in this task, in `tests/skills/test_release_testing_protocol.py`: add `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` to `NOT_OUTPUT` (lines 81 to 93) with a comment that they are parameter names like `DOCS_DRIFT`, because the line-word tests (lines 991 to 1019) treat every backticked all-capital word outside that set as a word a script prints; change `test_no_file_of_the_skill_types_a_branch_name` (lines 623 to 627) to cut exactly the `CODER_REF` table row out of `SKILL.md` before it scans, and add a check that the row is the only place the word `main` occurs in the skill folder and that the cut row holds nothing but the parameter. Add to `tests/skills/test_release_testing_build_template.py` the test of design test 3 that needs no script: read the three defaults from the parameter table of `SKILL.md` and assert that they are `IronbellyOrg/Coder`, `coder-staging-template.yml` and `main`, and that each default appears in the skill folder as a table cell only, nowhere else.

Acceptance criteria:
- The new and changed tests fail before the `SKILL.md` edit (output in `./artifacts/t2-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
- `grep -nw main` over the skill folder finds exactly one place, the `CODER_REF` row of `SKILL.md`.
- The parameter-table tests near protocol-test line 1531 (the `DOCS_DRIFT` row and the Wave 4 order) still pass with three more rows.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:55

## Task 3: Create `scripts/build-template.sh` with its header, argument rules, gh runner and Files-table row

Depends on: Task 1, Task 2

Create `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` (sections 3.1, 3.3, 3.4 and 3.7), mode 755, `#!/bin/bash`, laid out like `scripts/promote.sh` (lines 52 to 75 and 586 to 600): `set -u -o pipefail`, `SELF_DIR` from `BASH_SOURCE`, `. "$SELF_DIR/common.sh"`, `USAGE_LINES=( ... )` with the one usage line of section 3.1, a `cmd_run` and a `dispatch()` that accepts only `run`. A header comment in the style of `promote.sh` lines 1 to 50 documents usage, the output lines of section 3.4 (one quoted literal per state: `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD dispatched`, `TEMPLATE_BUILD done`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started`, `TEMPLATE_BUILD uncertain`), the exit codes, the contract of section 3.7 (session login only, no file written, no `git` call, only `gh workflow run`, `gh run list` and `gh run view`) and the constants and test-only settings of section 3.5: poll interval 30, wait bound 3600, find bound 120, one `gh` call 120 (`GH_TIMEOUT`), scan bound 600 (`SCAN_BOUND`), list size 20, with the environment names `RELEASE_TESTING_BUILD_BOUND`, `RELEASE_TESTING_BUILD_INTERVAL`, `RELEASE_TESTING_BUILD_FIND_BOUND`, `RELEASE_TESTING_BUILD_GH_TIMEOUT` and `RELEASE_TESTING_BUILD_SCAN_BOUND` (a non-number is a usage error). The script holds no default for the repo, the workflow or the ref: it never writes `IronbellyOrg/Coder`, `coder-staging-template.yml` or the word `main`.

`cmd_run` sets `NO_REPEAT=1`, calls `parse_flags "commit coder-repo coder-workflow coder-ref" "$@"` and `need_set commit coder-repo coder-workflow coder-ref`, then requires `--commit` to match `^[0-9a-f]{40}$` (usage error otherwise). Add a function that runs every `gh` call under `timeout "$GH_TIMEOUT"` when `command -v timeout` finds it (the pattern of `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh` line 51) and without it otherwise, and counts a timeout as a failed read; every printed free-text part goes through `clip` (`common.sh` line 189). After validation `cmd_run` has an interim body, declared here as interim and replaced by Task 4: it prints `TEMPLATE_BUILD uncertain why=run_unreadable: the build steps are not installed yet` and exits 1, so the script is never silent and never claims a build.

Add a row for `scripts/build-template.sh` to the Files table of `SKILL.md` (lines 21 to 40: `wave 1 and wave 3: run`), because the existing test `test_files_table_names_every_file_and_every_named_path_exists` requires every file of the skill folder to be listed. Do not add the script to `SCRIPTS` in the protocol test yet (Task 8 does).

Add to `tests/skills/test_release_testing_build_template.py` (design test 1 and the whole-word part of design test 3): with the fake `gh` recording calls, each of these exits 2 with usage text on stderr, nothing on stdout and an empty `gh` call log: each flag missing in turn; a short commit; an uppercase commit; a commit with a non-hex character; a repeated flag; an option-shaped value for each of the four flags; a malformed `--coder-repo`; the upstream project as `--coder-repo` in any letter case; a `--coder-workflow` with a slash, without `.yml` or `.yaml`, and with a leading dash; a `--coder-ref` containing `..`; an unknown flag; an unknown subcommand; no arguments. Add a test that the script text holds none of the three default strings as whole words (a `\b` word check, so `main` inside another word does not count).

Acceptance criteria:
- `scripts/build-template.sh` exists with mode 755, passes `bash -n`, and running it with no arguments exits 2 and prints a line starting `usage: build-template.sh` on stderr.
- The argument and whole-word tests fail before the script exists (output saved to `./artifacts/t3-red.log`) and pass after; each argument case shows an empty `gh` call log.
- `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_baselines.py -q` passes in full: the Files table lists the new file and the script is not yet in `SCRIPTS`.
- The script text has no `gh api`, `enable`, `disable`, `rerun`, `cancel` or `allow_unreleased_tree` on a `gh` line and no `git` call; `promote.sh`, `file-tests.sh` and `record.sh` are unchanged (`git diff --stat` for them is empty).
- Start state: none, reads no runtime id at start: .dev/designs/20261218-release-testing-starts-coder-build/design.md:38

## Task 4: Implement the look-first scan with the version proof and the gh-call tests

Depends on: Task 3

In `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` implement step 2 of section 3.5 and the version proof of section 3.6. Two reads, both `gh run list --repo <coder> --workflow <file> --limit 20`: list (a) over all events with `--json databaseId,status,conclusion,event,url,attempt,createdAt`; list (b) with `--event workflow_dispatch` and `--json databaseId,status,url`. A failure, a timeout or a non-array answer of either prints `TEMPLATE_BUILD uncertain why=run_unreadable: ...` and exits 1 with no dispatch. From list (a), newest first, for each `completed` run with conclusion `success`, read its log with `gh run view <id> --repo <coder> --log` and apply the version proof: keep only lines whose second tab-separated field is exactly `D-07 Check the result` and whose third field, after its timestamp and one space, is exactly `STAGING_VERSION=<name>` with `<name>` matching `^stg-[0-9a-f]{12}-[0-9]+-[0-9]+$`, after stripping terminal escape bytes. A log is a proof for the commit only when exactly one such line exists and its name equals `stg-<first 12 hex of the commit>-<run id>-<that run's attempt>`. At the first proof print `TEMPLATE_BUILD resumed run=<id> version=<name> commit=<40 hex> url=<url>` and exit 0. A log that is not a proof (no line, a line for another commit, more than one line) means skip to the next run; the outcomes `version_missing` and `version_mismatch` belong to the judge of Task 5 and are not printed here. A log that cannot be read ends the call with `uncertain why=run_unreadable run=<id>` and no dispatch, except that a run whose event is not `workflow_dispatch` and whose read failed with an answer holding `log not found` or `HTTP 410` is skipped with one `note:` line on stderr (a timeout, any other failed read, and any dispatch run are never skipped). The scan as a whole stops at the scan bound with `uncertain why=run_unreadable`. From list (b), any run whose status is not `completed` prints `uncertain why=dispatch_in_flight run=<id> url=<url>` and exits 1. Keep the ids of list (b) as the baseline for Task 5. When the scan ends with no proof and no in-flight run, `cmd_run` goes on to the dispatch step; until Task 5 that step is the interim line of Task 3 (replaced there). `version=` is printed only by `resumed` and `done`.

Add to `tests/skills/test_release_testing_build_template.py` (design tests 8 and 8b, and the gh-call halves of test 1 that Task 3 could not hold): a log fixture in the real form (fields separated by tabs, a timestamp, the two echoed `$VERSION_NAME` decoy lines of run 49969847578, then the D-07 line `STAGING_VERSION=stg-35c13f457b94-49969847578-1`); a finished success run whose log proves the commit gives `resumed` and no `workflow run` call; a log with no line, a line for another commit, or two lines is skipped and the scan goes to the next run and then reaches the dispatch step (the interim line, and no `workflow run` call yet); an in-flight dispatch run gives `dispatch_in_flight` with no dispatch; a list read failure, a non-JSON list and a log read failure for a dispatch run give `run_unreadable` with no dispatch; an old scheduled run whose log answers `log not found`, and one answering `HTTP 410`, are skipped with a note while a timeout or another failure for a scheduled run is not skipped; the scan stops at `RELEASE_TESTING_BUILD_SCAN_BOUND`; a fake `gh` that sleeps past `RELEASE_TESTING_BUILD_GH_TIMEOUT` (use the `run` list of `FakeGh.on` to run `sleep`, which needs no harness change) makes that call a failed read; and with `timeout` hidden the script still gives its normal lines, where the test builds its own `PATH` folder of links to the tools the script needs (`bash`, `jq`, `sed`, `awk`, `tr`, `date`, `sleep`) without `timeout`, because `ScratchRepo.env()` always puts `/usr/bin` and `/bin` on `PATH`.

Acceptance criteria:
- The new tests fail before the implementation (output in `./artifacts/t4-red.log`) and `uv run pytest tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
- No path of step 2 calls `gh workflow run`: the recorded `gh` calls of the resume and in-flight cases contain only `run list` and `run view` calls, each with `--repo` and the configured repo.
- Stdout of every case that is not `resumed` holds no `version=` text.
- The log fixture is a copy of the line shape of fact F5 of the source with no secret in it.

## Task 5: Implement the dispatch, run identification, wait and judgment

Depends on: Task 4

In `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` implement steps 3 to 6 of section 3.5 and replace the interim line. Dispatch with exactly `gh workflow run <file> --repo <coder> --ref <ref> -f sha=<commit>` (no other input, never `allow_unreleased_tree`), capturing stdout and stderr; a non-zero exit or a timeout prints `TEMPLATE_BUILD not_started why=dispatch_refused: <clipped stderr>` and exits 1. Identify the run: when the dispatch stdout holds a line equal, in any letter case for the repo part, to `https://github.com/<coder>/actions/runs/<digits>`, that id is the run; otherwise poll list (b) every interval until exactly one id is outside the baseline of Task 4 (two or more: `uncertain why=run_ambiguous`; none within the find bound: `uncertain why=run_not_found`; a `gh` failure: `run_unreadable`). Print `TEMPLATE_BUILD dispatched run=<id> url=<url> commit=<40 hex>`. Wait by polling `gh run view <id> --repo <coder> --json status,conclusion,attempt,url,event,databaseId` every interval; the answer must name the same id, the event `workflow_dispatch` and a url equal, in any letter case, to `https://github.com/<coder>/actions/runs/<id>` (else `run_unreadable`); a run still not `completed` at the wait bound prints `TEMPLATE_BUILD timeout run=<id> url=<url> commit=<40 hex> waited=<seconds>` and exits 1 without cancelling anything. Judge: a conclusion other than `success` prints `TEMPLATE_BUILD failed run=<id> conclusion=<value> url=<url> commit=<40 hex>` and exits 1 (a `cancelled` conclusion is reported the same way); conclusion `success` reads the log and applies the version proof of Task 4 as the judge: exactly one valid line for the commit prints `TEMPLATE_BUILD done run=<id> version=<name> commit=<40 hex> url=<url>` and exits 0, no line prints `TEMPLATE_BUILD uncertain why=version_missing ...` and a line for another commit or more than one line prints `why=version_mismatch`, both exit 1.

Add to `tests/skills/test_release_testing_build_template.py` (design tests 2, 3 run half, 4, 5, 6, 7 and the rest of 8): a scratch repo whose merge commit `m` differs from the candidate `x` (`ScratchRepo.make_merge`), run with `--commit m`: the recorded dispatch is exactly `workflow run <file> --repo <coder> --ref <ref> -f sha=<m>`, no call mentions `x`, `sha=` appears once; the defaults are read from the parameter table of `SKILL.md` (Task 2) and the script is run with them, and every recorded `gh` call names them; an override of the repo and the workflow changes every recorded call (`run list`, `workflow run`, `run view`, the log read) and none names the default; correlation with an older scheduled run and an earlier dispatch run in the list, by the printed URL and by the baseline difference, with `run_ambiguous`, `run_not_found`, a printed URL of another repo and a lower-case repo against a differently cased URL; a 25-run fixture in which an old dispatch run lies outside the newest 20 of all events but inside the newest 20 dispatches; a run view sequence `queued`, `in_progress`, `completed success` giving `dispatched` then `done`; dispatch refused, a failing or non-JSON run view, conclusions `failure`, `cancelled`, `timed_out`, a wait bound that passes (small `RELEASE_TESTING_BUILD_BOUND`) and an unreadable log each giving exit 1 with no `version=` and no `done`; a decoy-only log gives `version_missing`, a wrong-commit line and two lines give `version_mismatch`, and escape bytes around the line do not break the match; a second call after a `done` resumes; a `cancelled` conclusion is `failed conclusion=cancelled` and a later call, with the newer run finished and its log proving the commit, gives `resumed`; a red earlier run does not block a new dispatch; two calls in a row with the first run still `in_progress` give `dispatch_in_flight` for the second.

Acceptance criteria:
- The new tests fail before the implementation (output in `./artifacts/t5-red.log`) and `uv run pytest tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
- The recorded `gh` calls of every case use only `workflow run`, `run list` and `run view`, all with `--repo`; exactly one `workflow run` call is recorded in a successful case and none in a resume or in-flight case.
- The dispatch carries the full 40-hex `--commit` value as `sha=`; no `source=`-style value ever reaches `gh`.
- The script ends within the sum of its bounds in every hang case run with the small test values, and the interim line of Task 3 is gone from the script.

## Task 6: Add the whole-script guard tests

Depends on: Task 5

Add the last cases to `tests/skills/test_release_testing_build_template.py` (design tests 8c, 9 and 10 and the A6 check of section 5): with the `GH_TOKEN` canary of `ScratchRepo.env()` set, the canary is in no stdout, stderr or recorded body; the script writes no file (the scratch checkout and the temp folder hold the same tree before and after); the set of `gh` subcommands called is a subset of `workflow run`, `run list`, `run view`, and the script text has no `api`, `enable`, `disable`, `rerun` or `cancel` word on a `gh` line; run the A6 scan of `tests/skills/test_release_testing_baselines.py` (its helper `unscoped_gh_lines`, defined at line 207; read it for its exact input) over `build-template.sh` alone and require no unscoped line, which means every `gh run ...` and `gh workflow ...` string of the script, including those inside `printf` or note messages, carries `--repo` or is not written as a `gh` command; a scratch `promote.sh run` that ends `PROMOTED commit=<m> source=<x> pr=<n>` (reuse the fixtures of `tests/skills/test_release_testing_promote.py` lines 906 to 940) has its `commit=` value parsed by the test and passed to the helper, and the dispatch carries `m`, never `x`; the constants named in the script header (poll interval, wait bound, find bound, `GH_TIMEOUT`, `SCAN_BOUND`, list size) exist as assignments in the script; and the skill text (`SKILL.md` and the refs) states none of those numbers as a bound (design test 10, the rule read back from the script that `tests/skills/test_release_testing_protocol.py` line 1190 already follows). If the A6 scan reports a line, change the message text of the script so it no longer reads as an unscoped `gh` command; do not add the script's lines to `docs/testing/release/a6-baseline.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_baselines.py -q` passes with every case of section 7 present in the new file (tests 1 to 10, 8b and 8c; test 3 is split between Tasks 2, 3 and 5 as those tasks say).
- The guard tests are proven live: each one fails against a copy of the script that has the forbidden thing added (a leaked canary, a `gh api` call, an unscoped message), and the three failing runs are saved to `./artifacts/t6-mutations.log`.
- The run of `promote.sh run` in the real-promotion test is the existing script, unchanged, and its `PROMOTED` line is parsed, not typed.
- `docs/testing/release/a6-baseline.md` has no new entry.

## Phase 3: Skill and command text with their pinned tests

## Task 7: Change the Will Do and Will Not Do bullets, the role-values sentences and the command file together

Depends on: Task 6

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` and `src/superclaude/commands/release-testing.md` in one task (section 4.1, section 4.5), because `tests/skills/test_release_testing_protocol.py` lines 1709 to 1716 and `tests/commands/test_release_testing_command.py` line 173 both require the two files' bullets equal. In both files make the Will Do and Will Not Do bullets word for word equal: Will Do gains "Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on." and "Resolve `<R>` from `origin` only, and pass the three role values to every script." becomes "... to every script except `scripts/build-template.sh`."; Will Not changes "Start a fourth pass on one candidate, or write to the Coder repo." to "Start a fourth pass on one candidate, or write to the Coder repo other than the one dispatch of `scripts/build-template.sh`." and "Type a branch name, or use the identity file anywhere but Wave 0." to "Type a branch name of the origin repository, or use the identity file anywhere but Wave 0." In `SKILL.md` also extend (do not replace) the opening sentence of line 15 so it still holds "`--commit <sha>` and `--team <path>`" and then names `--coder-repo <owner/repo>` and `--coder-workflow <file>`, and reword line 17 (the `ROLES` shorthand) and line 71 ("every script command below takes the three values as `ROLES`") to say every script command except `scripts/build-template.sh` takes them.

In the command file: `argument-hint` (line 9) and the Usage block (line 31) become `[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]`; the Options table gains two rows, `--coder-repo` and `--coder-workflow`, each "no", naming the skill settings `CODER_REPO` and `CODER_WORKFLOW` as their defaults and typing no value; the STOP rules (line 43) add "a `--coder-repo` that is not `owner/repo`", "a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case)" and "a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`"; the opening list gains the bullet "**Builds the Coder test template.**" after the Promotes bullet; the Outputs paragraph gains one clause that the result block is unchanged and the build is said in plain words where it happens.

Change the tests first. In `tests/commands/test_release_testing_command.py`: `OPTION_ROWS` (line 15) gains the two options; the `argument-hint` check (line 68) and the usage check (line 95) expect the new text; the STOP-rule strings (lines 104 to 109) gain the three new rules; `--repo` stays forbidden as an option and `assert "--repo" not in _text()` still holds (`--coder-repo` does not contain it); add a check that the extended `SKILL.md` sentence keeps the pin of line 91 and names both new options; the no-branch-name test (line 165) and the Will and Will Not parity test (line 173) stay. In the protocol test add a check that the bullets that name `scripts/build-template.sh` are equal in the two files and that no sentence of `SKILL.md` says every script takes the role values without the exception.

Acceptance criteria:
- The changed tests fail before the edits (output in `./artifacts/t7-red.log`) and `uv run pytest tests/commands/test_release_testing_command.py tests/skills/test_release_testing_protocol.py -q` passes after, in full: the parity tests of both files see equal bullets.
- The command file holds no branch name (the regex of command-test line 165 finds nothing), no em dash or en dash and no `src/superclaude` path.
- `SKILL.md` and the command file are consistent: the exception for `scripts/build-template.sh` appears in the Will Do bullet of both and in `SKILL.md` lines 17 and 71.
- Start state: none, reads no runtime id at start: src/superclaude/commands/release-testing.md:31

## Task 8: Edit the Wave steps, reactions and error tables of `SKILL.md` and the generic protocol tests

Depends on: Task 7

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` (section 4.1) and the matching generic tests in `tests/skills/test_release_testing_protocol.py`, tests first. In `SKILL.md`: at the origin-only rule (line 44) add the one exception sentence for `scripts/build-template.sh`, and change line 48 to "Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret."; in the Wave 1 row (line 64) add `build-template.sh run` to Commands and change Ends when to say the build of step (e) is launched in the background; add Wave 1 step (e) after step (d) (line 78) with the exact text of section 4.1; add the Wave 2 sentence (line 79) and the Wave 3 sentence (line 80) of section 4.1 (one build per fix cycle for the last `commit=`, started after an earlier session-started build has ended); change the reaction row `PROMOTED | Go to Wave 2` (line 100) to say: run step (e) of Wave 1, then go to Wave 2; add the one `TEMPLATE_BUILD` row to the "Reactions to a script line" table and the one error-table row with the Stops? cell `No`, both written with the full forms `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain` and never a lone backticked `not_started`. The text states no bound number and prints no command for a person; it says in words that a person with template admin rights makes the version active and updates the test workspace.

Generic test changes, each made here because this task causes the failure: `SCRIPTS` (line 56) and `COMMAND` (line 119) include `build-template`; `PLACEHOLDERS` (lines 106 to 118) gains `<M>`, `<CODER_REPO>`, `<CODER_WORKFLOW>` and `<CODER_REF>`; `placeholder_values` (line 805) and `concrete` (line 823) give them values so the step (e) command line runs through the real script; `command_forms` (line 791) and `commands_of_text` (line 233, whose two patterns at lines 244 to 254 name the script list) match `build-template`; the assertion that every command line carries `ROLES` (line 848) excepts `build-template.sh`; `len(arms) == 10` (line 899) becomes 11; the refusal-token assertion `for name, own in refusal_tokens().items(): assert own, name` (lines 936 to 937) excepts `build-template.sh`, which prints no REFUSE line by design (section 3.4); the line-word and key-word tests (lines 1012 to 1019 and 1298 to 1302) are checked against the quoted literals of the script. Add the new text tests: step (e) fires only on `PROMOTED`, takes `commit=` and never `source=`; the `PROMOTED` row sends the session to step (e) then Wave 2; the reaction row names every `TEMPLATE_BUILD` state the script prints and says no version is claimed for the non-success states; the error-table row says `No`; the first-`live`-row rule of Wave 2 and the once-per-cycle rule of Wave 3.

Acceptance criteria:
- The new and changed tests fail before the `SKILL.md` edit (output in `./artifacts/t8-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py tests/commands/test_release_testing_command.py -q` passes after it, in full (the exemption for `gh workflow run` in `refs/run.md` is still in place until Task 9).
- The existing tests that read the skill text still pass: the Files table lists every file on disk, every path named in running text is a file of the skill, the snake_case-span test (lines 917 to 920) sees no lone `not_started` span, the parameter-table tests hold with the three rows of Task 2.
- `SKILL.md` carries the `PROMOTED` row text that runs step (e) first, and no text of `SKILL.md` prints a `gh workflow run` command or a `coder update` command.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:15

## Task 9: Edit the three refs and replace the workflow-run exemption with the ban test

Depends on: Task 8

Edit `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`, `refs/promote.md` and `refs/helpers.md` (sections 4.2 to 4.4), tests first, in `tests/skills/test_release_testing_protocol.py`. In `refs/run.md` replace the row at line 31 (the `gh workflow run ... -f sha=<M2>` and `coder update <workspace>` handoff): on `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` printed by `promote.sh merge`, note `<M2>` and start the build once, for the last `commit=` of the fix cycle, as Wave 3 of `SKILL.md` says; the same lines printed by `promote.sh run` start nothing because its `PROMOTED` line does; no path of the skill changes the Coder repo except that one dispatch; making the version active and updating the workspace is a person's step, said in words only. Add one sentence to the "Who runs a row" section: a `live` row waits for the ending line of the build of the head it runs on. In `refs/promote.md` add a short section "The Coder test template build": what step (e) of `SKILL.md` does, the line forms by name without numbers, that the build never delays or changes the promotion, and that a person makes the new version active. In `refs/helpers.md` add to the bullet at line 37: when a `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed` line exists for the head under test, the evidence line may add `template=<version>`, while whether the live session runs it stays with the driver's `where=` statement.

In the same task replace the `gh workflow run` exemption in `test_every_gh_command_names_the_origin_repo_or_is_exempt` (line 1215; the exemption is at lines 1223 to 1227) with a test that no text file of the skill (`text_files()` includes `refs/run.md`) holds a `gh workflow run` span or a `coder update` span. Add tests: the new `run.md` row keys on `promote.sh merge` and starts nothing for `promote.sh run`; `SKILL.md` and `refs/run.md` carry the same once-per-cycle rule; the new `refs/promote.md` section states no number or bound; `refs/helpers.md` names `template=` only with a `TEMPLATE_BUILD` full form.

Acceptance criteria:
- The new tests fail before the three ref edits (output in `./artifacts/t9-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py -q` passes after, in full, with the ban test in place and `refs/run.md:31` rewritten in this same task.
- The key-word test (protocol-test lines 1285 to 1313) still finds `MERGED` and `already_final merge` as keys of the script lines (`promote.sh` lines 411 and 422, not edited).
- None of the three refs holds an em dash, an en dash, a command for a person to run, or the word `main` as a branch name.

## Phase 4: Install check, docs and the regression gate

## Task 10: Cover the new script in the install test and the release-test docs

Depends on: Task 9

Edit `tests/skills/test_release_testing_e2e_install.py` (function `test_the_installed_skill_folder_holds_common_sh_next_to_the_three_scripts`, lines 811 to 848): the installed `scripts/` folder must list `build-template.sh`, `common.sh`, `file-tests.sh`, `promote.sh`, `record.sh`; `bash -n` runs for `build-template.sh` too; the usage run (exit 2 and `usage: build-template.sh` on stderr) covers it. Edit `docs/testing/release/G01-routing-help.md` (the presence loop at line 68) to add `scripts/build-template.sh` after `scripts/record.sh`, leaving the Expected result as it is. Edit `docs/testing/release/README.md` (the offline tier near lines 20 to 30) with one sentence that the build helper is tested only with fake GitHub answers and that no release test row dispatches a live build. Change the test first and see it fail. `src/superclaude/cli/install_skill.py` copies the whole skill folder (`shutil.copytree`, line 52) and is not edited in this plan: if the installed folder lacks the script after the test change, stop the task and report that in the task's evidence file `./artifacts/t10-install-gap.md`, without editing the installer.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_e2e_install.py -q` fails before the test edit (output in `./artifacts/t10-red.log`) and passes after it; the installed folder lists the five scripts.
- `docs/testing/release/G01-routing-help.md` line 68 lists the file and the guide's Expected result text is unchanged.
- `uv run pytest tests/skills/test_release_testing_*.py -q` passes, and `git diff --stat` shows no change to `src/superclaude/cli/install_skill.py`.

## Task 11: Update the user guide, the routing guide with its copies, the changelog and run the regression gate

Depends on: Task 10

Edit `docs/user-guide/commands.md`: the usage line at line 827 and the options table that follows (lines 827 to 835) carry the two new options, and the sentence at line 853 (which says the command will not write to the Coder repo and does not build the Coder test template) is reworded to say the skill makes one dispatch of the staging template workflow, reads that one run back and reports its version. Edit `src/superclaude/core/HOW-WE-WORK.md`: line 239 holds the bracket option list and line 308 names the options in prose; change both so they name the two new options. Then copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and rerun the level-table copy into `src/superclaude/core/CLAUDE.md`, as the project `CLAUDE.md` section "Key Documentation Files" says, and run the tests that check both copies (`uv run pytest tests/ -q -k "how_we_work or HOW_WE_WORK"` finds them by name; run the files they live in). Add one `### Changed` entry under `## [Unreleased]` of `CHANGELOG.md` in the style of the entry of issue 1374 already there: `/sc:release-testing` now starts the Coder test template build for the promoted commit through `scripts/build-template.sh`, reads the run back and reports the version; the settings `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` and the two options; a failed build is reported and the tests go on; the schedule stays as a backstop. Do not edit `docs/developer-guide/release-pipeline.md` (line 107 says "Three scripts ... All three take the three role values" and becomes stale; it is outside the allowed set): write that follow-up in `./artifacts/t11-follow-ups.md` for the pull request body. Then run `make sync-dev`; the generated copies stay unstaged.

Acceptance criteria:
- `docs/user-guide/commands.md` no longer says the command never writes to the Coder repo or does not build the Coder test template, and shows the two new options in its usage line and options table.
- `src/superclaude/core/HOW-WE-WORK.md` lines 239 and 308 name the two new options; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical to it (`cmp` exits 0); the tests that check the two copies and the `CLAUDE.md` level table pass.
- The regression gate of section 7 passes in full: `uv run pytest tests/skills/test_release_testing_*.py tests/commands/test_release_testing_command.py -q`, then the full suite `uv run pytest` (output in `./artifacts/t11-full-suite.log`), `make lint` and `make verify-sync` all pass, or every full-suite failure is also present on a clean checkout of `origin/integration` (made with `git worktree add` under a `mktemp -d` path, the suite run there with output in `./artifacts/t11-base-suite.log`, and the failing test names compared in `./artifacts/t11-compare.md`), so no failure is blamed on this change that the base also has.
- `CHANGELOG.md` holds the new entry under `## [Unreleased]`; `git status --short` shows no path under the ignored `.claude/` folder staged.
```

### tests/skills/test_release_testing_protocol.py:623-627

```python
def test_no_file_of_the_skill_types_a_branch_name() -> None:
    # The names are joined from parts so that this file types none of them either.
    names = "|".join(("integr" + "ation", "mas" + "ter", "ma" + "in"))
    for path in skill_files():
        assert re.findall(rf"\b(?:{names})\b", read(path)) == [], rel(path)
```

### tests/skills/test_release_testing_protocol.py:842-848

```python
        for ph in re.findall(r"<[^>]*>", span):
            assert ph in PLACEHOLDERS, (name, span, ph)
        _, sub, minimal, _ = command_forms(span)
        if span.startswith("scripts/record.sh check"):
            assert "--staging" in span and "--development" not in span
        else:
            assert "ROLES" in minimal, span
```

### tests/skills/test_release_testing_protocol.py:895-899

```python

def test_the_subcommands_the_text_names_are_the_arms_of_the_three_dispatchers() -> None:
    named = {(script, span.split()[1]) for _, script, span in commands_of_text()}
    arms = dispatcher_arms()
    assert len(arms) == 10
```

### tests/skills/test_release_testing_protocol.py:1215-1230

```python
def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
    seen = 0
    for path in text_files():
        for cmd in (s for s in spans(read(path)) if s.startswith("gh ")):
            seen += 1
            # "gh api" alone names the tool in a sentence about the form of its path.
            if cmd == "gh api" or cmd.startswith(("gh auth status", "gh repo set-")):
                continue
            # The Coder pin line is shown to the owner and never run: it names the Coder
            # repository, which is not `origin`.
            if cmd.startswith("gh workflow run "):
                assert "--repo <coder-repo>" in cmd, (rel(path), cmd)
                continue
            ok = "--repo <R>" in cmd or re.match(r"gh api (user|repos/<R>/)", cmd)
            assert ok, (rel(path), cmd)
    assert seen >= 4
```

### tests/skills/test_release_testing_protocol.py:917-921

```python
    for path in text_files():
        for span in spans(read(path)):
            if re.fullmatch(r"[a-z]+(?:_[a-z]+)+", span):
                assert span in allowed, (rel(path), span)

```

### src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:84-100

```bash
parse_flags() {
    local allowed=" $1 " name value
    shift
    while [ $# -gt 0 ]; do
        case "$1" in
            --development | --staging | --release | --commit | --parent | --pr | --team | --assignees | --row | --file | --decision | --repo | --head | --follow-up) ;;
            *) usage_error "unknown argument: $1" ;;
        esac
        name=${1#--}
        case "$allowed" in
            *" $name "*) ;;
            *) usage_error "$1 is not an option of $SUBCMD" ;;
        esac
        [ $# -ge 2 ] || usage_error "$1 needs a value"
        value=$2
        [ -n "$value" ] || usage_error "$1 needs a value"
        case "$name" in
```

### src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:555-561

```bash
        fi
        printf 'already_final open_pr pr=%s\n' "$PR"
    fi
    wait_and_merge "$PR" "$X"
    step_verify
    step_cleanup
    printf 'PROMOTED commit=%s source=%s pr=%s\n' "$MERGE_SHA" "$X" "$PR"
```

## Coverage slice

Rows the mechanical containment match could not map (all four are near the 0.6 threshold):

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-007 (spec line 31) | best task 3 | unmapped (ratio 0.571) | source.md:31 |
| INF-008 (spec line 48) | best task 1 | unmapped (ratio 0.545) | source.md:48 |
| INF-031 (spec line 136) | best task 7 | unmapped (ratio 0.571) | source.md:136 |
