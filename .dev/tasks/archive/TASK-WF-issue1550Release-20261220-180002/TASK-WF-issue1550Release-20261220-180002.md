---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1550Release-20261220-180002
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Release testing fast path: run only the safety rows (issue 1550, regenerated plan)

Source: ./source.md
Goal: `/sc:release-testing --fast` files, runs and records only the catalogue rows whose safety column is yes; the mode is written on the candidate parent issue, read back by `file-tests.sh rows` and `record.sh build`, and guarded so it cannot change the verdict after filing; `/sc:release-pipeline` runs fast for a patch release and full for a minor or major one, `--tests fast|full` wins over that default or stops on a conflicting open parent, and the pipeline result says which mode ran and why.

## Constraints

- Issue 1550 on IronbellyOrg/IronClaude, with its comments, is the requirement; `./source.md` quotes the parts the first review found the first plan missed. The coordinator note sets the route: this plan, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.
- Build small (Clay's order in the issue): reuse `catalogue_rows`, `expand_rows`, `find_candidates` and `read_subs` in `common.sh`; the safety rows come only from the catalogue's safety column; no second catalogue, no row id written in any script, no new script, no new test file, no option nobody asked for; one small test per script behaviour, in the existing test files; no test pins skill or command prose (existing prose tests the change breaks are updated, nothing more); no test per error code.
- Keep unchanged: the `PARENT <P> X=<X> state=new|open` line, the body a full `open` sends, the `BUILD` line, the full `rows` output of a full parent, `templates/parent-body.md`, `refs/record.md`, the safety waiver rule, the fix loop and its cap of 2 fix cycles (3 passes), and the rerun rule. A parent with no mode line is full. Cost for the owner to approve (F8): the mode line is an HTML comment a reader of the rendered issue cannot see, and the unchanged template still says one test issue per catalogue row and "Every row is PASS", so a person reading a fast parent cannot tell it is fast.
- Decision D1 for the owner (finding F4 of `./source.md`): this plan leaves the issue's allowed files for these files only, each to keep a stated fact true: `src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md` (the result block must say the mode), `CHANGELOG.md` (one `New:` entry), `src/superclaude/core/HOW-WE-WORK.md` with its byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `docs/testing/release/G01-routing-help.md`, `docs/testing/release/README.md`. Recommended answer: approve all. If the owner declines a file, the task that edits it drops that edit and the pull request names the file left stale.
- Decision D2 for the owner (finding F3): no pipeline script and no pipeline test file exist, so the pipeline's mode pick (patch means fast, `--tests` wins, a conflict stops) lives in `SKILL.md` prose and gets no test; the issue's "one small test per behaviour" is met for the two release-testing scripts only. Options: accept this (recommended: smallest, matches how sub-issue 10 built the pipeline); add a small pipeline script with its own test (a new script and test file, which the issue says to ask about first); a prose test (banned by the issue). There is no `uv run pytest` command for the pipeline to name.
- `/sc:implement` starts only after the coordinator answers D1 and D2; a declined D1 file or a different D2 answer changes only the tasks that name it.
- Plain English, no em or en dashes, in every changed text. Edit `src/superclaude/`, then `make sync-dev` and `make verify-sync`; never stage `.claude/` paths.
- `.dev/tasks/` is always staged (`git add .dev/tasks`), this package and its `artifacts/` included. Staging is not committing.

## Phase 1: One selection rule in the shared library

Goal: one place decides the fast selection and refuses a parent whose filed rows do not match its mode. Inputs: `common.sh`, `templates/catalogue.md`. Outputs: the `--tests` flag, `tests_mode`, `select_rows`. Checkpoint: Task 1's criteria.

## Task 1: Add the mode flag, the mode reader and the guarded selection to common.sh

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` and leave `expand_rows` unchanged:
- `parse_flags`: add the flag `--tests` (value `fast` or `full`, any other value a usage error) stored in a new state variable `TESTS_ARG`; add `TESTS_MODE=full` to the State block.
- New helper `tests_mode <parent issue JSON>`: sets `TESTS_MODE=fast` when a line of the parent body (a trailing carriage return ignored) is exactly `<!-- sc:release-testing tests=fast -->`, else `full`.
- New helper `select_rows`, called after `expand_rows` and `read_subs`: in full mode it does nothing. In fast mode it (a) refuses `mode_conflict` when a sub-issue of the running login under the parent (`SUBS`) carries a row marker for an expanded row whose safety is not yes, because a fast parent never files one, so the mode line was edited after filing or an older copy filed it (finding F6, and F1's older-install case); (b) keeps in `ROWS_JSON` only the rows whose safety is yes, which removes each `Gnn` with its `GnnC` row; (c) refuses `bad_catalogue` when no row is left ("the catalogue has no safety rows"), so no verdict is ever computed over zero rows. It reads `SUBS` from a file in `$WORK`, as `build_rows` does, because the list can exceed one argument.
- Name the two helpers and the new token in the header's reuse and token lists.

Acceptance criteria:
- `parse_flags` accepts `--tests fast` and `--tests full` only for a subcommand that lists `tests`, and any other value exits 2 with a usage error.
- In full mode `select_rows` leaves `ROWS_JSON` byte for byte as `expand_rows` made it, so every existing test of `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_record.py` passes unchanged.
- The selection reads only the safety column (no row id in the code) and the guard refuses before any write.
- Dependents keep working: every script that sources `common.sh` (`file-tests.sh`, `record.sh`, `promote.sh`, `run-test.sh`, `preflight.sh`, `build-template.sh`) and `tests/skills/test_release_testing_protocol.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:86

## Phase 2: The two scripts use the selection

Goal: `open` records the mode, `rows` and `build` use the same guarded selection. Inputs: Task 1, `file-tests.sh`, `record.sh`, their test files. Outputs: script changes and three small tests. Checkpoint: Task 3's criteria.

## Task 2: Record the mode with open and select the rows in rows

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`:
- `cmd_open` allows `tests`. `create_parent` writes the line `<!-- sc:release-testing tests=fast -->` directly above the candidate marker line only when `--tests fast` was given; a full parent's body stays exactly the filled template (no template change).
- On an open parent, `cmd_open` reads its mode with `tests_mode`; when `--tests` was given and differs, it prints `REFUSE mode_conflict P=<P> tests=<parent mode>` and exits 1 before any write, as it already does for a mismatched `--commit` (file-tests.sh:332-341). Without `--tests` the parent's mode is kept (a resume).
- `cmd_rows` calls `tests_mode "$CANDP"`, then `select_rows` after `read_subs` and before the dry run, so a fast parent files and sets only the safety rows. It then sets `total` again from the selected `ROWS_JSON` (F1: `file-tests.sh:501` sets it before the selection and the loops run `i < total`), so no loop reads past the selected rows.
- Update the header and `USAGE_LINES` for `open [--tests fast|full]`, the mode line, the fast selection and the `mode_conflict` refusal, in plain words.

In `tests/skills/test_release_testing_file_tests.py`, using the existing fixtures (`arm`, `existing`, `rows_parent`, `setup_rows`, `DEFAULT_CATALOGUE`, where `C1` is the only safety row), add two small tests:
- `open --tests fast` creates the parent with the mode line directly above the candidate marker, and `rows` on that parent, run with no mode flag (a resume), files exactly `C1` and nothing else.
- a mode mismatch refuses with `mode_conflict` and writes nothing: `open --tests full` on an open fast parent, and `rows` on a fast parent that already has a non-safety row issue. Kept on purpose: the guard is new behaviour that the issue's one combined test does not cover, and the comparison note before approval says so (F6).

Acceptance criteria:
- A fast `open` writes the mode line; a full `open` sends the same body as today and prints the same `PARENT` line (the existing exact-body test passes unchanged).
- `file-tests.sh rows` on a fast parent prints `FILED` or `EXISTS` lines only for the catalogue's safety rows, and its `ROWS` line counts only them; on a full parent its output is unchanged.
- `file-tests.sh open --tests full` on an open fast parent, and `file-tests.sh rows` on a fast parent holding a non-safety row, each print `REFUSE mode_conflict` and write nothing (F3).
- The two new tests fail when the mode line, the selection or the guard is removed.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:314

## Task 3: Give the verdict of record.sh build over the guarded selection

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`: in `compute_build`, after the candidate commit is read, call `tests_mode` on the parent (`.[0]` of `CAND`); in `build_rows`, call `select_rows` right after `expand_rows` (`read_subs` has run by then). The owner-extras path stays as it is: on a fast parent the guard has already refused any filed non-safety catalogue row, so only ids outside the catalogue (the existing owner extras) can still be appended, and `post` keeps the same selection because it runs the same `compute_build`. No new output line; the `BUILD` line is unchanged. Update the header's BUILD paragraph in plain words.

In `tests/skills/test_release_testing_record.py` add one small test with the existing `world`, `arm`, `parent_for`, `sub` and `rcomment` fixtures: a parent whose body holds the mode line, with only `C1` filed and passed on the head, builds `VERDICT PASS` (exit 0) with `ROW` lines for `C1` only; build runs a second time without any mode flag and gives the same verdict, so the excluded rows never become missing verdict requirements.

Acceptance criteria:
- `record.sh build` and `record.sh post` on a fast parent count only the safety rows; a non-catalogue owner extra still counts (the existing extras tests pass); a filed non-safety catalogue row makes build refuse `mode_conflict` instead of being dropped.
- On a parent without the mode line every existing build, post and check test passes unchanged.
- The new test fails when `select_rows` is not called in `build_rows`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:827

## Phase 3: The release testing command offers the fast path

Goal: a person types `/sc:release-testing --fast`. Inputs: Phase 2. Outputs: the command option and the skill steps. Checkpoint: the command and protocol tests pass.

## Task 4: Add --fast to the release testing command and skill

Depends on: Task 2, Task 3

Edit `src/superclaude/commands/release-testing.md`: the argument hint, Usage, the Options table (a `--fast` row after `--commit`: no value; files and runs only the catalogue rows whose safety column is yes; the mode is fixed when the parent is filed, and a `--fast` against an open full parent stops), the STOP rules (`--fast` takes no value; a repeated flag still stops), one example, and the "Files and runs" bullet. Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`: name `--fast` with the other options in the opening paragraph; Wave 1 step (a) passes `--tests fast` to `file-tests.sh open` when the owner typed `--fast`; say once that a resumed run, `rows` and `build` read the mode from the parent, so the same rows are filed, run and counted; add one error-table row for `REFUSE mode_conflict` (the parent's mode differs from the one asked for: stop, and the owner runs again with the matching option or none; a fast parent holds a non-safety row: stop, because rerunning and closing the stray issue do not clear it, so the owner drops the candidate (`refs/promote.md`) or detaches the stray sub-issue, and `record.sh post --decision NO-GO` is refused the same way) (F10). In fast mode the stop questions in `SKILL.md` and `refs/run.md` offer new evidence or dropping the candidate instead of waiving the non-safety rows, which a fast selection does not hold (F11). No script verb is restated. Update only the existing prose tests this breaks in `tests/commands/test_release_testing_command.py` (`OPTION_ROWS`, the argument hint, the usage line, the name of the test that says three options).

Acceptance criteria:
- The command's Options table lists `--commit`, `--fast`, `--coder-repo`, `--coder-workflow`; the argument hint and the usage line show `[--fast]`; the skill's opening paragraph names `--fast`.
- `tests/skills/test_release_testing_protocol.py` passes, including the rule that every refusal token the scripts print is named in the skill text (`mode_conflict`).
- `tests/commands/test_release_testing_command.py` passes.
- `/sc:release-testing --fast` against an open full parent stops with `mode_conflict`; it is never silently ignored (F3).
- Start state: none, reads no runtime id at start: src/superclaude/commands/release-testing.md:43

## Phase 4: The pipeline picks the mode

Goal: the pipeline chooses the mode, honours `--tests` and reports the mode. Inputs: the pipeline skill, command and result template; the version `release_prep.py propose` picked; the latest release tag the Resume section already reads; the candidate parent body the candidate lookup already reads. Outputs: the mode rule, the option, the result key. Checkpoint: Task 5's criteria.

## Task 5: Pick the test mode in /sc:release-pipeline and report it

Depends on: Task 4

Edit `src/superclaude/commands/release-pipeline.md`: usage `/sc:release-pipeline [--tests fast|full]`; "Stop before activation" rejects any other argument, a repeated `--tests` and any value but `fast` or `full`; say that a resume needs `--tests` again because the pipeline keeps no state. Edit `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`:
- The first paragraph rejects any argument except one `--tests fast|full`.
- The `TEST_STAGE` row adds `--fast` for a new candidate in fast mode.
- The Testing section picks the mode before the first `TEST_STAGE` call for a new candidate: `--tests` when given; otherwise fast when the prep version `X.Y.Z` has the same major and minor numbers as the latest release tag `vA.B.C` once its leading `v` is removed (a patch release), and full for a minor or major release or when no release tag exists.
- For an open candidate parent, read the parent's mode from its body in the candidate lookup (a body line equal to `<!-- sc:release-testing tests=fast -->` once a trailing carriage return is removed, as `tests_mode` reads it (F4), means fast; no such line means full); the pipeline then compares the parent's mode with the mode it would pick (`--tests`, else the version rule above) and, on any difference, stops before testing with the reason and does not run the other mode (F5).
- Edit `src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md` (decision D1): one key `tests: <fast | full>: <patch release, minor or major release, no release tag, the --tests override, or the mode of the open parent>`, before `verdict`, null when testing was never reached.
No shell command line is added to the skill, and no pipeline test is added (decision D2).

Acceptance criteria:
- The pipeline runs testing with `--fast` for a patch release and without it for a minor or major release unless `--tests` says otherwise, and its result block names the mode and the reason.
- A resumed pipeline stops before testing, with a stated reason, when the open parent's mode differs from the mode it would pick (`--tests`, else the version rule) (F5).
- `/sc:release-pipeline invalid` is still rejected before activation (`docs/testing/release/G06-pr-git-closeout.md`, step `cmd: release-pipeline`).
- `tests/skills/test_worker_contract.py` passes (no new unclassified shell line in the pipeline skill).
- Start state: none, reads no runtime id at start: src/superclaude/commands/release-pipeline.md:13

## Phase 5: Keep the documents true and report the size

Goal: every document that states the changed usage says the new one, and the pull request size is measured. Inputs: the files named in decision D1. Outputs: corrected lines, one changelog entry, the size report. Checkpoint: Task 6's criteria.

## Task 6: Update the documents, the changelog and the size report

Depends on: Task 5

Each edit below is made only for a file the owner approved in decision D1:
- `src/superclaude/core/HOW-WE-WORK.md`: the pipeline row (line 237 today) names the optional `--tests fast|full` instead of "takes no arguments"; the release testing rows (lines 240 and 309 today) add `--fast`. Copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- `docs/user-guide/commands.md` (lines 468, 828-837, 839, 845 today; line 839 says a flag with no value prints the usage and stops, which `--fast` breaks) and `docs/user-guide/flags.md` (lines 283-287 today): the pipeline's `--tests` option and release testing's `--fast` option, and that `rows` files only the safety rows in fast mode.
- `docs/testing/release/G01-routing-help.md:188`: the expected usage block names `[--fast]`.
- `docs/testing/release/README.md:5`: every row runs in full mode; a fast run selects only the safety rows. The design record `docs/designs/sc-release-testing.md` (D5.8) stays as history.
- `CHANGELOG.md`: one entry under `[Unreleased]` headed `### New: a fast release testing path that runs only the safety tests (issue 1550)`, with short bullets for `--fast`, the mode on the parent and its guard, and the pipeline's choice with `--tests`.
- Run `make sync-dev` and `make verify-sync`. Then write `./artifacts/t6-size.md` from `git diff --numstat origin/integration` over the working tree: lines added and removed for product code (`src/` and `plugins/` files that are not `.md`), for tests (`tests/`), and for prose (`.md` files outside `.dev/tasks/`) separately, with the staged `.dev/tasks` Markdown on its own line (F9: `git diff --numstat` counts it as prose). The pull request body copies these numbers, names what was reused (`catalogue_rows`, `expand_rows`, `find_candidates`, `read_subs` and the existing test fixtures) and compares the measured size with the issue's 300-line initial estimate (F9).

Acceptance criteria:
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` prints nothing, and the tests that read HOW-WE-WORK (`tests/recommend/`, `tests/docs/`) pass.
- No approved document still states the old usage of either command or that every row runs for every candidate.
- The changelog heading starts with `New:`, one of the five labels `scripts/release_prep.py` accepts.
- The issue's regression gate passes (F2): `uv run pytest tests/skills/test_release_testing_*.py tests/commands/test_release_testing_command.py tests/release_prep/ -v`, then `uv run pytest`, `make lint` and `make verify-sync`; `./artifacts/t6-size.md` holds the three added and removed counts and the `.dev/tasks` Markdown line (F9).
