## T1 card excerpt

You are reviewer 1 (persona: analyzer). You audit the tasklist .dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md against its spec .dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md (a design document) for defects of substance: tasks that contradict the spec or each other, requirements the tasks do not deliver, acceptance criteria that cannot be met or cannot fail, task order or dependency errors, and plan steps that the real repository would reject (existing tests the plan forgot, wrong file or line facts). Read the repository files you need. Grade each finding by what changes if the flawed text is corrected. Blocking only when: Decision (correcting it would change a named decision, behavior, required output, acceptance check or quoted number the plan or design rests on, or its stated reason is false), Missing (a required deliverable, task, behavior or step named by the spec is absent in substance), or Safety (following the plan would lose or expose data or a secret, break a safety boundary, or act outside scope). Medium: a real weakness that blocks nothing above. Note: form only (wording, a wrong line number on a true statement). Unknown is not no: when unsure whether a finding is Blocking or Medium, say why and grade it Blocking only if one of the three bases holds. A zero-finding result is valid; then state what you checked. Never invent a finding. You may only Read, Grep and Glob; do not run commands or edit files; do not write any file: return the card as your final answer.

## Root cause / deviation section (analyzer slice)

Candidate defects found by reading the plan against the spec and the repository, each with its evidence:

- C-1 (possible Decision defect). Task 2 gives `cmd_run` a temporary body that prints `TEMPLATE_BUILD uncertain why=run_unreadable: the build steps are not installed yet` and exits 1 until Tasks 3 and 4 land. The spec (source.md:85) defines `run_unreadable` as a failed read, so the interim line uses a real state word for a state that is not that state. It is declared in Task 2 as temporary and Task 3 replaces it. Ground: plan Task 2 paragraph 3; source.md:73-76.
- C-2 (Note). The plan quotes `SKILL.md` base line numbers (44, 48, 51 to 55, 64, 78 to 80) in Task 6 and `SKILL.md` line 15 in Task 8. Task 6 adds a Files-table row and new wave text, so base line numbers drift for any edit made after them. Task 6 edits top-down and Task 8 targets line 15, which sits above every Task 6 edit, so line 15 is stable; the other numbers are only locators. Ground: source.md:109-118.
- C-3 (Note). Task 4 says the dispatch test passes the three values as explicit arguments and moves the defaults test to Task 6; the spec's test 3 (source.md:180) is one test. Splitting it is consistent with the spec's intent (defaults read from the parameter table) and is stated.
- C-4 (possible Missing). The spec's section 3.4 says `free text clipped with clip` and the output lines are one quoted literal per state; Task 2 carries both. The spec's section 3.1 says the script writes `USAGE_LINES`; Task 2 carries it. No gap found.
- C-5 (possible Missing). The spec's section 4.5 asks for a new opening-list bullet "Builds the Coder test template." and an Outputs-paragraph clause; Task 8 carries both. No gap found.

Not found: a task that edits `scripts/promote.sh`, `file-tests.sh`, `record.sh`, any template or `refs/result.md` (the spec says not to); the plan's Constraints repeat this.

## Structural section (refactorer slice)

- Ordering: Task 1 (shared parsing) then the script in Tasks 2 to 5, then text in Tasks 6 to 8, then docs in Tasks 9 and 10. `Depends on:` names only lower task numbers.
- Blast radius: the shared `parse_flags` has 10 callers in three scripts (listed in the grounding artifact); each caller passes its own allowed-names string, so the three new flag names do not become options of those callers. Task 1 runs their test files.
- Test pins touched by the text edits: the plan lists `PLACEHOLDERS`, `placeholder_values`, `concrete`, `command_forms`, `commands_of_text`, the `ROLES` assertion, `len(arms)`, the branch-name test and the `gh workflow run` exemption (source.md:193); I confirmed by Grep that these names exist at the lines the plan now uses (`:106`, `:805`, `:823`, `:791`, `:233`, `:848`, `:899`, `:623`, `:1215`).
- Size: Task 6 (SKILL.md plus the protocol test) is the largest single task.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-18T11:56:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build

### .dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md:1-169

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-design-20261218-115633
version: "1"
priority: Medium
created_date: "2026-12-18"
---

# Release testing starts the Coder test template build itself

Source: ./source.md
Goal: After `/sc:release-testing` promotes a commit to staging, the skill itself starts the Coder staging template build for the promoted merge commit through the new `scripts/build-template.sh`, reads that one run back, and reports the proven template version, with the Coder repository, workflow file and branch as defaulted settings kept in one place, and with a failed or unprovable build reported while the tests go on.

## Constraints

- Source section numbers below (for example "section 3.5") mean the headings of `./source.md`. Tests are written first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass.
- Python is run with `uv run` only (`uv run pytest ...`). No test or task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated `.claude/` copies are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder" below; script paths are `scripts/...` inside it).

## Phase 1: Shared flag parsing for the build helper

## Task 1: Add the three Coder flags and the repeat guard to `parse_flags`

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` (section 3.2 and 3.3). In `parse_flags` (line 84) add the flags `--coder-repo`, `--coder-workflow` and `--coder-ref` to the closed list of known flags (line 89) with these checks, each failing through `usage_error`: `--coder-repo` must match `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$` and must not equal `$UPSTREAM` (line 52) in any letter case; `--coder-workflow` must match `^[A-Za-z0-9][A-Za-z0-9._-]*\.ya?ml$`; `--coder-ref` follows the branch-name rule of line 102 (`^[A-Za-z0-9._/-]+$`, no leading dash, no `..`). Store them in new variables `CODER_REPO_ARG`, `CODER_WORKFLOW_ARG` and `CODER_REF_ARG` declared in the State block. Teach `need_set` (line 156) the names `coder-repo`, `coder-workflow` and `coder-ref`. Add a variable `NO_REPEAT` (default empty) and a string of flag names already seen: when `NO_REPEAT` is `1` and a flag name comes a second time, call `usage_error "<flag> is given twice"`; with `NO_REPEAT` empty the behavior stays exactly as today (last value wins).

Create `tests/skills/test_release_testing_build_template.py` with the first cases, which source `common.sh` in a bash subprocess and call `parse_flags` and `need_set` directly: each of the three flags accepts a good value and stores it; each refuses a malformed value (a repo without a slash, a workflow with a slash or without `.yml` or `.yaml`, a ref with `..`, a value that starts with a dash); `--coder-repo superclaude-org/superclaude_framework` is refused in lower, upper and mixed case; a repeated flag is refused when `NO_REPEAT=1` and the last value is kept when it is not set; the three flags are refused as unknown by a call whose allowed-names string does not list them (the way the existing scripts call it).

Moving lines in `common.sh` moves the three line numbers `common.sh:239`, `:243`, `:249` that `docs/testing/release/a6-baseline.md` lists on lines 27 to 29. Run `uv run pytest tests/skills/test_release_testing_baselines.py -q`, let it name the new numbers, and edit those three lines of `docs/testing/release/a6-baseline.md` to them.

Acceptance criteria:
- The new tests in `tests/skills/test_release_testing_build_template.py` fail before the `common.sh` edit and the failing run output is saved to `./artifacts/t1-red.log`; they pass after it.
- `uv run pytest tests/skills/test_release_testing_promote.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_baselines.py -q` passes: the existing callers `promote.sh` (lines 230, 534, 573), `file-tests.sh` (lines 372, 659, 824) and `record.sh` (lines 445, 830, 878, 966) pass their own allowed-names lists, so the three new flags are not options of any of their subcommands.
- `docs/testing/release/a6-baseline.md` lists the new `common.sh` line numbers and `test_every_gh_command_names_the_origin_repo_or_is_exempt` is unaffected; `test_a6_baseline_lists_only_existing_files_and_lines` passes.
- `common.sh` contains no `jq` check and no `REFUSE` line added for this feature.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:84

## Phase 2: The build helper script

## Task 2: Create `scripts/build-template.sh` with its header, usage, argument rules and gh helper

Depends on: Task 1

Create `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` (sections 3.1, 3.3, 3.4 and 3.7), mode 755, `#!/bin/bash`, laid out like `scripts/promote.sh` (lines 52 to 75 and 586 to 600): `set -u -o pipefail`, `SELF_DIR` from `BASH_SOURCE`, `. "$SELF_DIR/common.sh"`, `USAGE_LINES=( ... )` holding the one usage line of section 3.1, a `cmd_run`, and a `dispatch()` that accepts only `run`. A header comment in the style of `promote.sh` lines 1 to 50 documents usage, the output lines of section 3.4 (the exact forms, one quoted literal per state: `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD dispatched`, `TEMPLATE_BUILD done`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started`, `TEMPLATE_BUILD uncertain`), the exit codes, the contract of section 3.7 (session login only, no file written, no `git` call, `gh` subcommands `workflow run`, `run list` and `run view` only), and the constants and test-only settings of section 3.5: poll interval 30, wait bound 3600, find bound 120, one `gh` call 120 (`GH_TIMEOUT`), scan bound 600 (`SCAN_BOUND`), list size 20, with the environment names `RELEASE_TESTING_BUILD_BOUND`, `RELEASE_TESTING_BUILD_INTERVAL`, `RELEASE_TESTING_BUILD_FIND_BOUND`, `RELEASE_TESTING_BUILD_GH_TIMEOUT` and `RELEASE_TESTING_BUILD_SCAN_BOUND` (a non-number is a usage error). The script holds no default for the repo, the workflow or the ref and never writes the strings `IronbellyOrg/Coder`, `coder-staging-template.yml` or `main`.

`cmd_run` sets `NO_REPEAT=1`, calls `parse_flags "commit coder-repo coder-workflow coder-ref" "$@"` and `need_set commit coder-repo coder-workflow coder-ref`, and then requires `--commit` to match `^[0-9a-f]{40}$` (usage error otherwise). It adds a small function that runs every `gh` call under `timeout "$GH_TIMEOUT"` when `command -v timeout` finds it (the pattern of `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh` line 51) and without it otherwise, and counts a timeout as a failed read. Every printed free-text part goes through `clip` (`common.sh` line 189). The functions of steps 2 to 6 of section 3.5 are added by Task 3 and Task 4 inside the layout this task creates; after validation and before those tasks land, `cmd_run` prints `TEMPLATE_BUILD uncertain why=run_unreadable: the build steps are not installed yet` and exits 1, so the script is never silent and never claims a build, and Task 3 replaces that line.

Add the argument cases to `tests/skills/test_release_testing_build_template.py` (design test 1 and the first half of test 8b): with the fake `gh` recording calls, each of these exits 2 with usage text on stderr, nothing on stdout and an empty `gh` call log: each flag missing in turn; a short commit; an uppercase commit; a commit with a non-hex character; a repeated flag; an option-shaped value for each of the four flags; a malformed `--coder-repo`; the upstream project as `--coder-repo` in any letter case; a `--coder-workflow` with a slash, without `.yml` or `.yaml`, and with a leading dash; a `--coder-ref` containing `..`; an unknown flag; an unknown subcommand; no arguments. Add the case where `timeout` is hidden from `PATH` and a valid call still reaches its first `gh` call (use a fake `gh` that answers and records), and the case where a fake `gh` sleeps longer than `RELEASE_TESTING_BUILD_GH_TIMEOUT` and the call is counted as a failed read.

Acceptance criteria:
- `scripts/build-template.sh` exists with mode 755 and passes `bash -n`; running it with no arguments exits 2 and prints a line starting `usage: build-template.sh` on stderr.
- The argument tests listed above fail before the script exists (output saved to `./artifacts/t2-red.log`) and pass after; every one of them shows an empty `gh` call log.
- The script text contains none of the three default strings and none of the words `api`, `enable`, `disable`, `rerun`, `cancel`, `allow_unreleased_tree` on a `gh` line, and no `git` call.
- The existing scripts `promote.sh`, `file-tests.sh` and `record.sh` are unchanged (`git diff --stat` for those three files is empty).
- Start state: none, reads no runtime id at start: .dev/designs/20261218-release-testing-starts-coder-build/design.md:38

## Task 3: Implement the look-first scan, the resume proof and the version proof

Depends on: Task 2

In `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` implement step 2 of section 3.5 and the version proof of section 3.6. Two reads, both `gh run list --repo <coder> --workflow <file> --limit 20`: list (a) over all events with `--json databaseId,status,conclusion,event,url,attempt,createdAt`, list (b) with `--event workflow_dispatch` and `--json databaseId,status,url`. A failure, a timeout or a non-array answer of either prints `TEMPLATE_BUILD uncertain why=run_unreadable: ...` and exits 1 with no dispatch. From list (a), newest first, for each `completed` run with conclusion `success`, read its log with `gh run view <id> --repo <coder> --log` and apply the version proof: keep only lines whose second tab-separated field is exactly `D-07 Check the result` and whose third field, after its timestamp and one space, is exactly `STAGING_VERSION=<name>` with `<name>` matching `^stg-[0-9a-f]{12}-[0-9]+-[0-9]+$`, after stripping terminal escape bytes; exactly one such line must exist and its name must equal `stg-<first 12 hex of the commit>-<run id>-<that run's attempt>`; zero lines gives `version_missing`, a differing or a second line gives `version_mismatch`. At the first proof print `TEMPLATE_BUILD resumed run=<id> version=<name> commit=<40 hex> url=<url>` and exit 0. A log that cannot be read ends with `uncertain why=run_unreadable run=<id>` and no dispatch, except that a run whose event is not `workflow_dispatch` and whose read failed with an answer holding `log not found` or `HTTP 410` is skipped with one `note:` line on stderr (a timeout, any other failure, and any dispatch run are never skipped). The scan as a whole stops at the scan bound with `uncertain why=run_unreadable`. From list (b), any run whose status is not `completed` prints `uncertain why=dispatch_in_flight run=<id> url=<url>` and exits 1. Keep the ids of list (b) as the baseline for Task 4. `version=` is printed only by `resumed` and `done`.

Add to `tests/skills/test_release_testing_build_template.py` (design tests 6 version shape, 8, 8b scan bound): a log fixture in the real form (fields separated by tabs, a timestamp, the two echoed `$VERSION_NAME` decoy lines of run 49969847578, then the D-07 line `STAGING_VERSION=stg-35c13f457b94-49969847578-1`); a finished success run whose log proves the commit gives `resumed` and no `workflow run` call; runs whose logs prove another commit give no resume; a decoy-only log gives `version_missing` and a wrong-commit line or two lines give `version_mismatch` (never a `version=`); escape bytes around the line do not break the match; an in-flight dispatch run gives `dispatch_in_flight` with no dispatch; a list read failure, a non-JSON list and a log read failure for a dispatch run give `run_unreadable` with no dispatch; an old scheduled run whose log answers `log not found`, and one answering `HTTP 410`, are skipped with a note and the scan goes on; a timeout or another failure for a scheduled run is not skipped; a red earlier run does not block; the scan stops at `RELEASE_TESTING_BUILD_SCAN_BOUND`.

Acceptance criteria:
- The new tests fail before the implementation (output in `./artifacts/t3-red.log`) and pass after.
- No path of step 2 calls `gh workflow run`; the recorded `gh` calls of the resume and in-flight cases contain only `run list` and `run view` calls, each with `--repo` and the configured repo.
- Stdout of every case that is not `resumed` holds no `version=` text.
- The fixture used for the version proof is a real-form copy of the D-07 line shape named in section 1, fact F5, with no secret in it.

## Task 4: Implement the dispatch, run identification, wait and judgment

Depends on: Task 3

In `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` implement steps 3 to 6 of section 3.5. Dispatch with exactly `gh workflow run <file> --repo <coder> --ref <ref> -f sha=<commit>` (no other input, never `allow_unreleased_tree`), capturing stdout and stderr; a non-zero exit or a timeout prints `TEMPLATE_BUILD not_started why=dispatch_refused: <clipped stderr>` and exits 1. Identify the run: when the dispatch stdout holds a line equal, in any letter case for the repo part, to `https://github.com/<coder>/actions/runs/<digits>`, that id is the run; otherwise poll list (b) every interval until exactly one id is outside the baseline of Task 3 (two or more: `uncertain why=run_ambiguous`; none within the find bound: `uncertain why=run_not_found`; a `gh` failure: `run_unreadable`). Print `TEMPLATE_BUILD dispatched run=<id> url=<url> commit=<40 hex>`. Wait by polling `gh run view <id> --repo <coder> --json status,conclusion,attempt,url,event,databaseId` every interval; the answer must name the same id, the event `workflow_dispatch` and a url equal, in any letter case, to `https://github.com/<coder>/actions/runs/<id>` (else `run_unreadable`); a run still not `completed` at the wait bound prints `TEMPLATE_BUILD timeout run=<id> url=<url> commit=<40 hex> waited=<seconds>` and exits 1 without cancelling anything. Judge: a conclusion other than `success` prints `TEMPLATE_BUILD failed run=<id> conclusion=<value> url=<url> commit=<40 hex>` and exits 1 (a `cancelled` conclusion is reported the same way, with no extra scan); conclusion `success` reads the log and applies the version proof of Task 3, printing `TEMPLATE_BUILD done run=<id> version=<name> commit=<40 hex> url=<url>` and exiting 0, or the `uncertain` line and exit 1.

Add to `tests/skills/test_release_testing_build_template.py` (design tests 2, 3, 4, 5, 6, 7 and the remaining cases of 8): a scratch repo whose merge commit `m` differs from the candidate `x` (`ScratchRepo.make_merge`), run with `--commit m`: the recorded dispatch is exactly `workflow run <file> --repo <coder> --ref <ref> -f sha=<m>`, no call mentions `x`, `sha=` appears once; the dispatch test passes the three values as explicit arguments (the test that the defaults come from the parameter table of `SKILL.md` is written in Task 6, when the table exists); an override of the repo and the workflow changes every recorded call (`run list`, `workflow run`, `run view`, the log read) and none names the default; correlation with an older scheduled run and an earlier dispatch run in the list, by the printed URL and by the baseline difference, with `run_ambiguous`, `run_not_found`, a printed URL of another repo and a lower-case repo against a differently cased URL; a 25-run fixture in which an old dispatch run lies outside the newest 20 of all events but inside the newest 20 dispatches; a run view sequence `queued`, `in_progress`, `completed success` giving `dispatched` then `done`; dispatch refused, a failing or non-JSON run view, conclusions `failure`, `cancelled`, `timed_out`, a wait bound that passes (small `RELEASE_TESTING_BUILD_BOUND`) and an unreadable log each giving exit 1 with no `version=` and no `done`; a second call after a `done` resumes; two calls in a row with the first run still `in_progress` give `dispatch_in_flight` for the second.

Acceptance criteria:
- The new tests fail before the implementation (output in `./artifacts/t4-red.log`) and pass after.
- The recorded `gh` calls of every case use only `workflow run`, `run list` and `run view`, all with `--repo`; exactly one `workflow run` call is recorded in a successful case and none in a resume or in-flight case.
- The dispatch call carries the full 40-hex `--commit` value as `sha=`; a `source=`-style value never reaches `gh`.
- The script ends within the sum of its bounds in every hang case run with the small test values.

## Task 5: Add the whole-script guard tests (leaks, A6 scan, real promotion line, bounds)

Depends on: Task 4

Add the last cases to `tests/skills/test_release_testing_build_template.py` (design tests 8c, 9 and 10, and section 5's A6 check): with the `GH_TOKEN` canary of `ScratchRepo.env()` set, the canary is in no stdout, stderr or recorded body; the script writes no file (the scratch checkout and the temp folder hold the same tree before and after); the set of `gh` subcommands called is a subset of `workflow run`, `run list`, `run view`, and the script text has no `api`, `enable`, `disable`, `rerun` or `cancel` word on a `gh` line; run the A6 scan of `tests/skills/test_release_testing_baselines.py` (its helper `unscoped_gh_lines`, read the file for the exact function) over `build-template.sh` alone and require no unscoped line, which means every `gh run ...` and `gh workflow ...` string of the script, including those inside `printf` or note messages, carries `--repo` or is not written as a `gh` command; a scratch `promote.sh run` that ends `PROMOTED commit=<m> source=<x> pr=<n>` (reuse the fixtures of `tests/skills/test_release_testing_promote.py` lines 906 to 940) has its `commit=` value parsed by the test and passed to the helper, and the dispatch carries `m` and never `x`; the constants named in the script header (poll interval, wait bound, find bound, `GH_TIMEOUT`, `SCAN_BOUND`, list size) exist as assignments in the script.

If the A6 scan reports a line, change the message text of the script so it no longer reads as an unscoped `gh` command; do not add the script's lines to `docs/testing/release/a6-baseline.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_build_template.py -q` passes with every case of the design's section 7 test list (1 to 10, 8b, 8c) present; the guard tests are proven live by temporarily adding one forbidden word to a copy of the script inside the test (a test of the test) and seeing the check fail.
- `uv run pytest tests/skills/test_release_testing_baselines.py -q` passes with no new entry in `docs/testing/release/a6-baseline.md`.
- The run of `promote.sh run` in the real-promotion test is the existing script, unchanged, and its `PROMOTED` line is parsed, not typed.

## Phase 3: Skill and command text with their pinned tests

## Task 6: Edit `SKILL.md` for the build step, the settings, the reactions and the boundaries

Depends on: Task 5

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` (section 4.1) and the matching tests in `tests/skills/test_release_testing_protocol.py`. Write the new text tests first and see them fail, then edit. In `SKILL.md`: add a Files-table row for `scripts/build-template.sh` (wave 1 and wave 3: `run`); at the origin-only rule (line 44) add the one exception sentence for `scripts/build-template.sh`, and change line 48 to "Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret."; add three rows `CODER_REPO` (`IronbellyOrg/Coder`), `CODER_WORKFLOW` (`coder-staging-template.yml`) and `CODER_REF` (`main`) to the "Shared skill parameters" table (lines 51 to 55), each with its meaning and, for the first two, the command option that replaces it; in the Wave 1 row (line 64) add `build-template.sh run` to Commands and change Ends when to say the build of step (e) is launched in the background; add Wave 1 step (e) after step (d) (line 78) with the exact text of section 4.1; add the Wave 2 sentence (line 79) and the Wave 3 sentence (line 80) of section 4.1 (one build per fix cycle for the last `commit=`, started after an earlier session-started build has ended); add the one `TEMPLATE_BUILD` row to the "Reactions to a script line" table and the one error-table row ("Stops?" cell `No`), both written with the full forms `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain` and never a lone backticked `not_started`; update Will Do and Will Not Do as section 4.1 words them (the Coder-repo bullet and the branch-name bullet get the new wording). The text states no bound number and prints no command for a person; it says in words that a person with template admin rights makes the version active and updates the test workspace.

In `tests/skills/test_release_testing_protocol.py` change what section 7 lists, each on purpose: `SCRIPTS` (line 56) and `COMMAND` (line 119) include `build-template`; `PLACEHOLDERS` (lines 106 to 118) gains `<M>`, `<CODER_REPO>`, `<CODER_WORKFLOW>`, `<CODER_REF>`; `placeholder_values` and `concrete` (lines 805 to 835) give them values so the step (e) command line runs through the real script; `command_forms` (line 791) and `commands_of_text` (line 233, whose two patterns at lines 244 to 254 name the script list) match `build-template`; the assertion that every command line carries `ROLES` (line 848) excepts `build-template.sh`; `len(arms) == 10` (line 899) becomes 11; the `gh workflow run` exemption in `test_every_gh_command_names_the_origin_repo_or_is_exempt` (line 1225) is replaced by a test that no text file holds a `gh workflow run` span or a `coder update` span; `test_no_file_of_the_skill_types_a_branch_name` (lines 623 to 627) cuts the `CODER_REF` table row out of `SKILL.md` before scanning, with a new check that `main` occurs nowhere else in the skill folder and that the cut row holds only the parameter. Add the new text tests: step (e) fires only on `PROMOTED`, takes `commit=` and never `source=`; the reaction row names every `TEMPLATE_BUILD` state the script prints and says no version is claimed for the non-success states; the error-table row says `No`; the Will and Will Not wording; the three parameter rows and their defaults; the Wave 2 first-`live`-row rule and the Wave 3 once-per-cycle rule. Add the default-value test of design test 3: read the three defaults from the parameter table of `SKILL.md`, assert them, run the script with those values and assert every recorded `gh` call names them.

Acceptance criteria:
- The new and changed tests fail before the `SKILL.md` edit (output saved to `./artifacts/t6-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py -q` passes after it.
- The existing tests that read the skill text still pass: the Files table lists every file on disk, every path named in running text is a file of the skill, the refusal-token test (lines 917 to 920) sees no lone `not_started` span, the line-word and key-word tests (lines 1012 to 1019 and 1298 to 1302) find each `TEMPLATE_BUILD` form as a quoted literal of `build-template.sh`, and the parameter-table tests near line 1531 still hold with three more rows.
- `grep -nw main` over the skill folder finds exactly one place, the `CODER_REF` row of `SKILL.md`.
- `SKILL.md` contains no `gh workflow run` text and no `coder update` text.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:15

## Task 7: Edit the three refs for the once-per-cycle build, the section on the build and the evidence sentence

Depends on: Task 6

Edit `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`, `refs/promote.md` and `refs/helpers.md` (sections 4.2, 4.3, 4.4) with the tests in `tests/skills/test_release_testing_protocol.py` written first. In `refs/run.md` replace the row at line 31 (the `gh workflow run ... -f sha=<M2>` and `coder update <workspace>` handoff): on `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` printed by `promote.sh merge`, note `<M2>` and start the build once, for the last `commit=` of the fix cycle, as Wave 3 of `SKILL.md` says; the same lines printed by `promote.sh run` start nothing because its `PROMOTED` line does; no path of the skill changes the Coder repo except that one dispatch; making the version active and updating the workspace is a person's step, said in words only. Add one sentence to the "Who runs a row" section: a `live` row waits for the ending line of the build of the head it runs on. In `refs/promote.md` add a short section "The Coder test template build": what step (e) of `SKILL.md` does, the line forms by name without numbers, that the build never delays or changes the promotion, and that a person makes the new version active. In `refs/helpers.md` add the one sentence of section 4.4 to the bullet at line 37: when a `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed` line exists for the head under test, the evidence line may add `template=<version>`, while whether the live session runs it stays with the driver's `where=` statement.

Add tests: the new `run.md` row keys on `promote.sh merge` and starts nothing for `promote.sh run`; `SKILL.md` and `refs/run.md` carry the same once-per-cycle rule (one build per cycle, started after an earlier session-started build has ended); the text of `refs/run.md` no longer holds `gh workflow run` or `coder update`; the new `refs/promote.md` section states no number and no bound; `refs/helpers.md` names `template=` only with a `TEMPLATE_BUILD` full form.

Acceptance criteria:
- The new tests fail before the three ref edits (output in `./artifacts/t7-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py -q` passes after.
- The key-word test of lines 1285 to 1313 still finds `MERGED` and `already_final merge` as keys of the script lines (`promote.sh` lines 411 and 422, not edited).
- None of the three refs contains an em dash, an en dash, a command for a person to run, or the word `main` as a branch name.

## Task 8: Edit the command file and its test for the two new options

Depends on: Task 6

Edit `src/superclaude/commands/release-testing.md` and `tests/commands/test_release_testing_command.py` (section 4.5, written test-first), and the opening sentence of `SKILL.md` line 15. In the command file: `argument-hint` (line 9) and the Usage block (line 31) become `[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]`; the Options table gains two rows, `--coder-repo` and `--coder-workflow`, each "no", naming the skill settings `CODER_REPO` and `CODER_WORKFLOW` as their defaults and typing no value; the STOP rules (line 43) add "a `--coder-repo` that is not `owner/repo`", "a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case)" and "a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`"; the opening list gains the bullet "**Builds the Coder test template.**" after the Promotes bullet; the Outputs paragraph gains one clause that the result block is unchanged and the build is said in plain words where it happens; the `Will` and `Will Not` bullets (lines 59 to 76) become word for word equal to the new `SKILL.md` Will Do and Will Not Do bullets of Task 6, including the "Type a branch name of the origin repository, or use the identity file anywhere but Wave 0." wording. Extend (do not replace) the opening sentence of `SKILL.md` line 15 so it still contains "`--commit <sha>` and `--team <path>`" and then names the two new options.

In `tests/commands/test_release_testing_command.py`: `OPTION_ROWS` (line 15) gains the two options; the `argument-hint` check (line 68) and the usage check (line 95) expect the new text; the STOP rule strings (lines 104 to 109) gain the three new rules; `--repo` stays forbidden as an option and `assert "--repo" not in _text()` still holds (`--coder-repo` does not contain it); add a check that the extended `SKILL.md` sentence keeps the pin of line 91 and names both new options; the no-branch-name test (line 165) and the Will and Will Not parity test (line 173) stay.

Acceptance criteria:
- The changed tests fail before the edits (output in `./artifacts/t8-red.log`) and `uv run pytest tests/commands/test_release_testing_command.py tests/skills/test_release_testing_protocol.py -q` passes after.
- The command file holds no branch name (the regex of line 165 of the command test finds nothing), no em dash or en dash, and no `src/superclaude` path.
- Start state: none, reads no runtime id at start: src/superclaude/commands/release-testing.md:31

## Phase 4: Install check, release docs and user-facing docs

## Task 9: Cover the new script in the install test and the release-test docs

Depends on: Task 7

Edit `tests/skills/test_release_testing_e2e_install.py` (function `test_the_installed_skill_folder_holds_common_sh_next_to_the_three_scripts`, lines 811 to 848): the installed `scripts/` folder must list `build-template.sh`, `common.sh`, `file-tests.sh`, `promote.sh`, `record.sh`; `bash -n` runs for `build-template.sh` too; the usage run (exit 2 and `usage: build-template.sh` on stderr) covers it. Edit `docs/testing/release/G01-routing-help.md` (the presence loop at line 68) to add `scripts/build-template.sh` after `scripts/record.sh`, leaving the Expected result as it is. Edit `docs/testing/release/README.md` (the offline tier near lines 20 to 30) with one sentence that the build helper is tested only with fake GitHub answers and that no release test row dispatches a live build. Change the test first, see it fail, then confirm it passes once the installer picks up the new file (the installer copies the whole skill folder; if it does not, read `src/superclaude/cli/install_skill.py` and fix only what makes the file reach the installed folder).

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_e2e_install.py -q` fails before the edit (output in `./artifacts/t9-red.log`) and passes after it; the installed folder lists the five scripts.
- `docs/testing/release/G01-routing-help.md` line 68 lists the file and the guide's Expected result text is unchanged.
- `uv run pytest tests/skills/test_release_testing_*.py -q` passes.

## Task 10: Update the user guide, the routing guide with its copies, and the changelog

Depends on: Task 8

Edit `docs/user-guide/commands.md`: the usage line at line 827 and the options table that follows (lines 827 to 835) carry the two new options, and the sentence at line 853 (which says the command will not write to the Coder repo and does not build the Coder test template) is reworded to say the skill makes one dispatch of the staging template workflow, reads that one run back and reports its version. Edit `src/superclaude/core/HOW-WE-WORK.md` line 239 so the option list of the command shows the two new options (line 308: read it and change it only if it holds the same option list); then copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and rerun the level-table copy into `src/superclaude/core/CLAUDE.md` as the project `CLAUDE.md` section "Key Documentation Files" says, and run the tests that check both copies (`uv run pytest tests/ -q -k "how_we_work or HOW_WE_WORK"` to find them by name, then the files they live in). Add one `### Changed` entry under `## [Unreleased]` of `CHANGELOG.md` in the style of the entry of issue 1374 already there: `/sc:release-testing` now starts the Coder test template build for the promoted commit through `scripts/build-template.sh`, reads the run back and reports the version; the settings `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` and the two options; a failed build is reported and the tests go on; the schedule stays as a backstop. Then run `make sync-dev`; the generated copies stay unstaged.

Acceptance criteria:
- `docs/user-guide/commands.md` no longer says the command never writes to the Coder repo or does not build the Coder test template, and shows the two new options in its usage line and options table.
- `src/superclaude/core/HOW-WE-WORK.md` line 239 names the two new options; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical to it (`cmp` exits 0); the tests that check the two copies and the `CLAUDE.md` level table pass.
- `CHANGELOG.md` holds the new entry under `## [Unreleased]` and `uv run pytest tests/ -q -k changelog` (if such tests exist) passes; `make verify-sync` passes after `make sync-dev`.
- `git status --short` shows no path under the ignored `.claude/` folder staged.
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
| INF-007 (spec line 31) | best task 2 | unmapped (ratio 0.571) | source.md:31 |
| INF-008 (spec line 48) | best task 1 | unmapped (ratio 0.545) | source.md:48 |
| INF-009 (spec line 60) | best task 1 | unmapped (ratio 0.583) | source.md:60 |
| INF-031 (spec line 136) | best task 8 | unmapped (ratio 0.571) | source.md:136 |
