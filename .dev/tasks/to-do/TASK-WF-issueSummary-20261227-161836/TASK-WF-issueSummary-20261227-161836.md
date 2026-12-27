---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-161836
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Fix the audit findings of the release-family skills, in four parts

Source: ./source.md
Goal: Each of the 33 audit statements of issue 1782 has a recorded outcome, and the medium defects are fixed with tests.

## Constraints

- Delivery is in four parts, one per phase below, each with its own pull request. One `/sc:implement` run delivers exactly one part: it runs only that phase's tasks, stops at the end of the phase and leaves this package open for the next part. The first run delivers Part 1. The request that starts `/sc:implement` names that phase's task numbers as its scope (R2:M9). Each part's pull request is opened after its implement run ends, with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` (R2:M3).
- Each task records one line per statement it handles in `./artifacts/outcomes-part<phase number>.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). The owner ordered on 2026-12-27 that no follow-up issues are filed, so `known note` replaces the issue's "moved to a named follow-up issue". These lines go into the pull request body of the part, where each `fixed` line also names its commit id (R2:M4).
- A security statement left open as a known note is marked `SECURITY OPEN` on its line.
- Most statements were not re-read by the audit report: read the real code first, and record `not a defect` with the line when the statement does not hold. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.

## Phase 1: Part 1, the medium defects and the cleanup-audit skill

## Task 1: Fix the inventory script of the cleanup audit

Change `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh`.

- C-0712: check git in the target, not the current folder; list and filter paths relative to the target in both the git and the find branch; fail with a message and a non-zero exit when `git ls-files` fails. A `SCOPE_FILE` given as a relative path still resolves from the caller's folder. Printed paths keep the target prefix (none when the target is `.`), so the reader of the list can still open them.
- C-0713: classify on the target-relative path, with the test rule before the extension rules. Match test folders and test file names (`tests/`, `test_*`, `*_test.*`, `*.test.*`, `*.spec.*`, `*_spec.*`), not any name containing `test` or `spec`. Each folder rule also matches that folder at the top of the target, and a test shows a top-level `components/x.js` as frontend (R2:M7).
- C-0714: keep the batch counters outside a pipeline subshell, so batches are numbered once across all domains.
- C-0786: make the header describe the `EXCLUDE:` line form and drop empty or blank patterns before joining them.
- C-0787: delete the unused counting loop and classify the file list once.

Covers: REQ-1782002, REQ-1782004

Acceptance criteria:
- A test in `tests/skills/test_repo_inventory_nongit.py` (or a new file beside it) builds a temporary repository of 120 files in more than one domain, runs the script with batch size 50 and asserts exactly 3 batches numbered 1 to 3, none with more than 50 files.
- Tests that fail on the old script also cover: a target outside the current repository, a `tests/test_x.py` file landing in the tests domain, a blank `EXCLUDE:` line not emptying the list, a target under a dot-named folder still listing its files (in a git repository and outside one), and a failing `git ls-files` exiting non-zero (R2:M6).
- The existing tests of `tests/skills/test_repo_inventory_nongit.py` still pass.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh:11
- `./artifacts/outcomes-part1.md` has one line each for C-0712, C-0713, C-0714, C-0786 and C-0787.

## Task 2: Stop the release-testing candidate lookup failing at 500 open issues

Change `find_candidates` in `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` (C-0733). Callers that must keep working: `file-tests.sh` (two calls) and `record.sh` (two calls).

Let GitHub filter by the running login (`gh issue list --author "$ME"`) with a limit of 10000, keep the loud refusal when the list is full, and keep standard error out of the JSON (use `$WORK/gh.err` as `read_subs` does, or a temporary file when `WORK` is not yet set). Do not use `--search`: the search index lags, and a missed candidate would be filed twice. Update the sentence about the 500 limit in `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`.

Covers: REQ-1782002

Acceptance criteria:
- A test fails on the old code and passes on the new: the fake `gh` holds 500 or more open issues by other authors plus one candidate of the running login, and the lookup finds the candidate.
- A warning on standard error of a successful `gh issue list` no longer refuses the run, and a test shows it.
- `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_protocol.py` and `tests/skills/test_release_testing_baselines.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:284
- `./artifacts/outcomes-part1.md` has a line for C-0733.

## Task 3: Fix the scope lines and the summary template of the cleanup audit

In `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` (C-0939), remove the two inline commands that use `${0:-.}` (`Files in scope`, `File types`) and say that both come from the output of `scripts/repo-inventory.sh` on the parsed target in the discover step. Make the same change to the same two lines of `src/superclaude/commands/cleanup-audit.md` (R2:M5). In `templates/pass-summary.md` of the same skill (C-0940), add a `REVIEW` row to the aggregate table.

Acceptance criteria:
- `SKILL.md` and `commands/cleanup-audit.md` (R2:M5) hold no `${0` text, and name the script as the source of the file count and file types.
- The aggregate table of `templates/pass-summary.md` has a `REVIEW` row.
- `tests/skills` tests that read the two files still pass.
- `./artifacts/outcomes-part1.md` has a line for C-0939 and for C-0940.

## Task 4: Remove the two unused package markers and the unused profile template

Remove `src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py` (C-1225), `src/superclaude/skills/sc-release-split-protocol/__init__.py` (C-1228) and `src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md` (C-1327, C-1341). Remove their entries from the file list in `tests/unit/test_cli_install.py`. Before removing the template, check that its field lists are present in `rules/pass2-structural-audit.md`, `rules/pass3-cross-cutting.md`, `src/superclaude/agents/audit-analyzer.md` and `src/superclaude/agents/audit-comparator.md`; keep the template and record `not a defect` if any field exists nowhere else.

Covers: REQ-1782001, REQ-1782003, REQ-1782005, REQ-1782006

Acceptance criteria:
- The part's staged files outside `.dev/`, listed by `git diff --cached --name-only` before the commit, are inside the skill folders, command files, tests and documents this plan names (R2:M2).
- `./artifacts/t4-reference-search.md` holds the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for each removed file, run before the change, and every live hit is updated.
- `tests/unit/test_cli_install.py` passes, and `make sync-dev && make verify-sync` and `make lint` pass.
- `uv run pytest tests/skills tests/release_prep -q` passes (R2:M1).
- A test in `tests/unit/test_cli_install.py`, in the form of `test_retired_skill_template_not_packaged`, fails on the old tree and asserts that neither removed `__init__.py` exists under `PKG / "skills"` (B3).
- A stale copy of a removed file left under `.claude/skills/` by an earlier sync is deleted, not staged.
- `./artifacts/outcomes-part1.md` has a line for C-1225, C-1228, C-1327 and C-1341, and says how the part's pull request is opened (see Constraints, R2:M3).

## Phase 2: Part 2, the low defects of release testing

## Task 5: Correct the role-value sentence and the row-expansion comments

C-0957: make the `Resolve <R>` bullet in `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` and in `src/superclaude/commands/release-testing.md` list the same exceptions as the `<skill base>` paragraph of the skill (`preflight.sh`, `build-template.sh`, `live-session.sh`, `run-test.sh` with only `--staging`) plus `record.sh check`. C-0838: in `scripts/file-tests.sh` delete the second `Expansion` header paragraph and finish the cut-off sentence; in `scripts/common.sh` correct the `select_rows` comment that still names a `GnnC` row. Depends on: Task 2

Acceptance criteria:
- The skill and the command state one exception list, and `tests/commands/test_release_testing_command.py` and `tests/skills/test_release_testing_protocol.py` pass with their quoted sentence updated.
- No comment in the two scripts describes a `GnnC` row that the code does not make.
- Start state: none, launch path unchanged: src/superclaude/commands/release-testing.md:63
- `./artifacts/outcomes-part2.md` has a line for C-0957 and for C-0838.

## Task 6: Read the dispatch list fresh before starting a template build

In `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` (C-0837), read the list of dispatch runs again after the run scan, right before the in-flight check, and take the baseline ids from that read. A failed read refuses as the first read does. In `tests/skills/test_release_testing_build_template.py`, every scripted sequence of dispatch list answers and every assertion on call order that reaches the new read gains that one read, and each test keeps what it proves (B2).

Acceptance criteria:
- A test in `tests/skills/test_release_testing_build_template.py` fails on the old code: a run that appears during the scan is seen as in flight and no second build is dispatched.
- The existing tests of that file pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh:222
- `./artifacts/outcomes-part2.md` has a line for C-0837.

## Task 7: Check the values and protect the saved environment in the live-session script

In `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh`: refuse with a usage error a `--workspace`, `--version`, `--folder` or `--terminal` value that starts with a dash or holds a control character, and limit workspace and version to plain names (workspace may hold one `/`) (C-0839). State the provenance file path and the remote port in the header and name the missing file in the `commit_differs` line (C-0840). In the save step of `setup`, set `umask 077`, create the temporary file with `mktemp` beside its target and move it into place with `mv -T` (a folder at the target then fails the save; the fixture of `test_setup_refuses_when_the_save_cannot_write` changes to make `$S.rt-env` a folder, B1), and make the comment say that values from the `--source` file are saved on purpose (C-0841).

Acceptance criteria:
- Tests in `tests/skills/test_release_testing_live_session.py` fail on the old code for an option-shaped workspace and version, and for the saved env file and `settings.local.json` not being readable by group or others.
- The existing tests of that file pass.
- `uv run pytest tests/skills tests/release_prep -q` passes (R2:M1).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:58
- `./artifacts/outcomes-part2.md` has a line for C-0839, C-0840 and C-0841.

## Phase 3: Part 3, release, post-release and closeout

## Task 8: Bound the release wait and ignore pull requests from forks

In `src/superclaude/skills/sc-release-protocol/scripts/release.sh`: end `cmd_wait` with `why=wait_timeout` after `RELEASE_WAIT_MAX_SECONDS` (default 86400), and with `why=wait_unreadable` after 30 unreadable answers in a row (empty or unknown word, or a failed review read) (C-0835). Request `isCrossRepository` in the three `gh pr list` calls of the state, open and back steps and count only entries where it is `false`; in `cmd_back` also require the head commit to equal the tip of the fetched release branch of origin (C-0836). Say in the headers of `release.sh`, and of `common.sh`, `run-test.sh`, `live-session.sh` and `preflight.sh` of release testing, that they work only in this repository and site, and when `release.sh` refuses the origin, say the same on standard error and leave standard output as it is (C-0864, R2:M8). Keep the header's list of settings and any release skill text about waiting true.

Acceptance criteria:
- Tests in `tests/skills/test_release_protocol.py` fail on the old code for: a wait that never gets a readable answer, and a back step offered a cross-repository pull request from a branch with the release name.
- The other tests of that file pass, with fakes returning `isCrossRepository`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-protocol/scripts/release.sh:37
- `./artifacts/outcomes-part3.md` has a line for C-0835, C-0836 and C-0864.

## Task 9: Pin the duplicated release helpers with one shared test

C-0865: add one test that runs the two copies of the private prep checkout (`prep_check` in `release.sh`, `prep_at` in `common.sh`) and the origin-reduction code of `release.sh` and `common.sh` against the same table of inputs. Change code only where a copy gives a wrong answer for a plain GitHub URL. The duplication inside the `pr-submit` scripts and the other helpers named in the statement is outside this issue's folders and is a known note. Depends on: Task 8

Acceptance criteria:
- One test file under `tests/skills/` fails when either origin reduction stops accepting an input of the table or when the two prep copies differ in how they create and remove the checkout.
- `./artifacts/outcomes-part3.md` has a line for C-0865 saying what is pinned and what stays as a known note.

## Task 10: Fix the closeout scripts and the manifest rewrite

In `src/superclaude/skills/sc-closeout-protocol/scripts/`: in both origin parses (`branch-landed.sh`, `settle.sh`) strip a user part of an https URL and a trailing slash, never printing the URL (C-0854); in `settle.sh` apply the title-quoting rule only to titles of at least 12 characters or 3 words (C-0788); run the merger's profile name through `text_refused` before it enters the closing note or the not-done note, falling back to the login, without calling a function that can `setfail` inside a command substitution (C-0789); add `precedent` to the usage text and delete the two unused `cut` lines of the evidence step (C-0850). In `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` (C-0830), when the manifest being finished in place is already complete, answer done without writing if the lineage matches and refuse if it differs. Update `refs/settle.md` of closeout where it describes the changed checks.

Acceptance criteria:
- Tests in `tests/skills/test_closeout_protocol.py` fail on the old code for: an origin URL with a user part and trailing slash in both scripts, a pull request titled `Fix`, and a profile name holding a closeout marker.
- A test in `tests/skills/test_post_release_resolve.py` fails on the old code: a second finish with another lineage leaves the manifest unchanged.
- `uv run pytest tests/skills tests/release_prep -q` passes (R2:M1).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:832
- `./artifacts/outcomes-part3.md` has a line for C-0854, C-0788, C-0789, C-0850 and C-0830; an ssh host alias stays refused and is stated on the C-0854 line.

## Phase 4: Part 4, the git helpers

## Task 11: Keep the git helpers inside their documented exit codes

In `src/superclaude/skills/sc-git-protocol/scripts/`: `vcs.main` maps `ForbiddenArgv` and any other unexpected exception to exit 69 with the type named on standard error; `archive_workspace.py` of the implement skill reports a ledger or plan that is not UTF-8 as its own archive error (C-0853). In `vcs_plan.py` accept the `q0-head` text only when it is a 40-character commit id (C-0793). The `models.py` part of C-0853 was fixed by pull request 1928; `parse_session_log.py` is outside this issue's folders, so read it and record it as `not a defect` or a known note without changing it.

Acceptance criteria:
- Tests in `tests/vcs/test_contract.py` and `tests/vcs/test_resolution.py` fail on the old code for an unexpected exception and for a `q0-head` holding a branch name; a test for the non-UTF-8 ledger lives with the existing archive tests.
- `tests/vcs` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:759
- `./artifacts/outcomes-part4.md` has a line for C-0853 and C-0793.

## Task 12: Fix the snapshot limit, the private index and the moved submodule

In `vcs_plan.py`: give the full snapshot, status and tree listing calls a 120 second limit while other calls keep 10, and say `timeout` in the lookup failure (C-0791); make `private_index` raise `LookupFailed` when the temporary folder is inside the work tree (C-0792). In `vcs_submodules.py` read the submodule field of a rename record (9 fields before the path) before skipping the original path, and correct the field-count comment (C-0794). For C-0855 keep the pattern parity test, state the difference in strictness of the three ledger readers once in `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` outside its grammar fence, and point to it from `vcs_plan.py`, `archive_workspace.py` and `unattended_report.py`. Depends on: Task 11

Acceptance criteria:
- Tests in `tests/vcs/` fail on the old code for a temporary folder inside the work tree on the verify path, a moved submodule with changes inside, and the longer limit of the snapshot call.
- `uv run pytest tests/skills tests/release_prep tests/vcs tests/test_progress.py -q` passes (R2:M1).
- `./artifacts/outcomes-part4.md` has a line for C-0791, C-0792, C-0794 and C-0855.
