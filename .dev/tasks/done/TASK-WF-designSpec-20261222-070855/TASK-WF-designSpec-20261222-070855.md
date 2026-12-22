---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-070855
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Committed-path check in the L2 pre-push hook (issue 1169)

Source: ./source.md
Goal: A governed launch session's push is refused when a pushed commit newly adds a file that the ignore rules match, however the file was staged or committed, by one new stage in the existing L2 pre-push hook (version 4 becomes version 5), with tests for the five staging shapes the issue lists plus a plumbing case, the version, mirror, documentation and pin edits that follow from the bump, and the two small follow-ups from the issue comment.

## Constraints

- Scope: the only behaviour change is one new stage, `l2_paths`, in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and its byte-equal plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. The first-layer guard `src/superclaude/hooks/scripts/launch-level-guard.sh` (version 6) is not edited; its xargs and parallel refusal (lines 324-327) and its tests (`tests/hooks/test_launch_level_guard.py` lines 2403-2411) stay as they are. No pre-commit hook, no change to the claim's install logic in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` except the version constant, no unknown-actor policy change, no content scanning, no network call from the hook, no file written by the hook.
- Owner choices: the five open owner decisions of the source (new-ref route, unknown actors, stale-hook replacement, a `.gitignore` negation for issue logs, residual sentences) are built at their recommended defaults, which keep today's behaviour. Nothing in this plan waits on an owner answer; a non-default choice is a separate change.
- Source of truth: edit `src/superclaude/` and `plugins/superclaude/` only. `.claude/` holds gitignored copies made by `make sync-dev`; nothing under `.claude/` is ever staged.
- Python and tests: all Python runs through `uv run` (`uv run pytest <path> -v`); never `python -m`, bare `pip` or `python script.py`.
- The agent's own shell runs under the launch guard, which refuses forced adds and other git forms. Every git operation of a test (preparing leak shapes with `git add -f`, plumbing commits, probes) runs inside pytest through Python `subprocess`, the way the `Repo` fixture in `tests/hooks/test_launch_level_pre_push.py` already does; the plan never asks the agent to run a forced add in its own shell.
- Test environment and evidence: a red gate is fixed by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as mode 755). Run one full test run alone, in the background, and wait on the process itself or bound the wait. Keep only the summary and failure lines of full test runs as evidence in `./artifacts/` (never a whole verbose log). A failure that remains is shown to fail identically on a clean copy of `origin/integration` and is named.
- Git: feature branch only, never `master` or `main`; `.dev/tasks/` is staged by the executor; no commit or push happens inside these tasks.
- Every behavioural test is written before the hook change and must fail against the version 4 hook; a probe that contradicts the source's design records the fallback named in the source's probe table and the later tasks follow it.
- Version constants move with the hook: Task 10 changes `L2_VERSION_LINE` in `orca_worktree.py` and in the `tests/cli` install-hooks test file together with the hook's own version line, so the `Repo` fixture can still install the hook. From Task 10 until Task 14 re-pins the sha256, exactly two digest-pin tests are expected to fail because the hook bytes change with every edit: `test_t23_hook_sha256_pinned_with_version_line` in `tests/hooks/test_launch_level_pre_push.py` and the sha256 pin test of the `tests/cli` install-hooks test file. Every pytest acceptance of Tasks 10 to 12 that runs `tests/hooks/test_launch_level_pre_push.py` adds `-k "not test_t23_hook_sha256_pinned_with_version_line"`; the pin tests of the `tests/cli` folder are run only in Tasks 13 and 14, selected with `-k "launch_level_pre_push_script"`, and show the sha256 pin failing until Task 14.
- Shell commands and the launch guard: the agent's shell refuses any command whose text contains the name of the install-hooks test file (the guard reads it as tampering with hooks). No shell command in any task names that file: run the `tests/cli` folder (`uv run pytest tests/cli -q`) or select with `-k`, and read or edit the file only with the file tools. If a file tool is also refused for it, stop that task, report blocked with the guard's text and do not work around it.

## Phase 1: Baseline and regression inventory

## Task 1: Record the baseline of the affected test suites and the governed synthetic-object inventory

Run each suite once with `uv run pytest <file> -q` before any edit: `tests/hooks/test_launch_level_pre_push.py`, `tests/hooks/test_launch_level_pre_push_records.py`, `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/skills/test_issue_l2_install.py`, the `tests/cli` folder (run as `uv run pytest tests/cli -q`; see the Constraints on the install-hooks test file), `tests/identity/test_staging_parity.py` and `tests/skills/test_worker_contract.py`. Write `./artifacts/t1-baseline.md` holding, per entry, only the pytest summary line and any failure lines. Add an inventory table of every test that makes a governed actor push a synthetic or unresolvable object id or runs the hook from a directory that is not a git repository. Read these ranges for it: `tests/hooks/test_launch_level_pre_push_records.py` lines 149-161 and 208-248 (class `Hook`, line 53, runs the hook with `cwd=self.tmp`, not a repository, and uses the synthetic id `"a" * 40`; line 248 expects exit 0 for a governed push of `OTHER`), and `tests/hooks/test_launch_level_pre_push.py` lines 846-879, 1109-1200 and 1228-1293. For each inventory row give the test name, the expectation today, and the outcome it will have once the path stage exists (a refusal `L2-PATHS-UNKNOWN`, or unchanged).

Acceptance criteria:
- `./artifacts/t1-baseline.md` exists with one summary line for each of the eight entries (seven files and the `tests/cli` folder) and no verbose log.
- The inventory table names every governed test in the ranges above that pushes a synthetic object id, including the `OTHER` case at line 248 of `tests/hooks/test_launch_level_pre_push_records.py`, with the expected change of outcome.
- Any failure present before the work starts is listed by test name so that it is not later mistaken for a regression; no source file is edited by this task.

## Phase 2: Probes of git and bash behaviour

## Task 2: Write and run the git-only probes in a new test module

Depends on: Task 1

Create `tests/hooks/test_launch_level_pre_push_probes.py`. Each probe builds temporary repositories with Python `subprocess` using the same isolation as `Repo.env` in `tests/hooks/test_launch_level_pre_push.py` (lines 108-121: no inherited `GIT_*` variables, `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` set to `/dev/null`, fixed author and committer names, `HOME` in the temporary directory). Each probe asserts the behaviour the design relies on and names, in its assertion message, the fallback from the source's probe table. Probes of this task, by the source's numbers: probe 1 (`/usr/bin/git` exists; `env -i /usr/bin/git -C <top>` finds the repository from the top of a linked worktree), probe 3 (`check-ignore --no-index --stdin -z` reports `secrets/token.txt` and `logs/a.txt` with nothing on disk, given the repository's directory-only patterns), probe 5 (`log -c --no-renames --diff-filter=A --format= --name-only -z` reports a path added only by an evil merge and not a path carried from the second parent), probe 6 (the exact bytes between commits of `log -z --format=`, and how `check-ignore` treats an empty path), probe 7 (`check-ignore` exit codes 0, 1, 128 and the exit on empty stdin), probe 8 (`diff --raw -z --no-renames` status letters and `diff -U0` lines for a removed line, an added `!` line, a deleted rule file and a binary rule file), probe 9 (`ls-files -z -o --exclude-standard -- ':(glob)**/.gitignore'` omits an untracked `.codegraph/.gitignore` inside a directory excluded from the root and lists an untracked `sub/.gitignore` in a normal folder), probe 12 (`:(glob)` pathspecs work under `--literal-pathspecs`), probe 17 (`ls-tree -r -z <oid> -- <paths>` lists exactly the named blob and no directory or prefix entry) and probe 18 (`cat-file --batch-check` prints `<oid> missing` for an absent object and exits 0).

Acceptance criteria:
- `uv run pytest tests/hooks/test_launch_level_pre_push_probes.py -v` runs one test per probe listed above and each test either passes or fails with the fallback named in its message; no test is skipped silently.
- The probe for `.codegraph/.gitignore` builds a directory excluded by a root pattern (as the repository's `.gitignore` line 280 excludes `.codegraph/`) and holds an inner `.gitignore` with `*` and `!.gitignore`, so it reproduces the real case.
- No source file other than the new test module is edited.

## Task 3: Write and run the bash and git environment probes

Depends on: Task 1

Add to `tests/hooks/test_launch_level_pre_push_probes.py` the probes that need the hook's shell or special git settings, by the source's numbers: probe 4 (under `bash -p` with `set -f`, `exec {fd}< <(command)`, the process id from `$!`, `mapfile -d '' -t array <&"$fd"` and `wait "$pid"` return the child's exit status and the complete NUL-separated list; the hook is `#!/bin/bash -p`, `LC_ALL=C`, `set -f`), probe 10 (a `!.env` line in `.git/info/exclude` or in a global excludes file cannot undo `.env` ignored by the repository `.gitignore`), probe 11 (with `GIT_NO_REPLACE_OBJECTS=1`, `log` ignores a `refs/replace/` substitute and an `info/grafts` file, and whether a push sends the real object; record separately what happens to grafts), probe 13 (the installed git honours `GIT_NO_LAZY_FETCH`), probe 14 (bash imports `SECONDS` from the environment, run by exporting `SECONDS=-100000`), probe 15 (a candidate path below a symlinked folder and a path inside a submodule make `check-ignore` exit 128, and a name starting with `:` is read literally under `--literal-pathspecs`) and probe 16 (`git apply -N` stages an ignored `.env` and `git commit -a` then records its content). Probe 2 of the source (the version 4 hook publishes a force-added file) is carried by Task 6.

Acceptance criteria:
- One test per probe above exists in `tests/hooks/test_launch_level_pre_push_probes.py`, each running real bash 5 or git as the hook will, and each asserting the source's expectation with the fallback named in its message.
- The `SECONDS` probe proves whether an exported value survives into a fresh `bash -p` process, which decides whether the stage's first line `SECONDS=0` is needed in practice; the stage keeps it either way.
- `uv run pytest tests/hooks/test_launch_level_pre_push_probes.py -v` ends with a summary line that is saved in Task 4's artifact.

## Task 4: Record the probe results and the fallbacks that apply

Depends on: Task 2, Task 3

Run `uv run pytest tests/hooks/test_launch_level_pre_push_probes.py -v` and write `./artifacts/t4-probe-decisions.md`: one table row per probe (probe number, name, pass or fail, and for a failure the exact fallback from the source's probe table that every later task must follow, for example: feed each candidate's leading directories with a trailing slash when probe 3 fails; refuse when `info/grafts` exists when probe 11 shows grafts are not disabled; run rule-file listing calls without `--literal-pathspecs` when probe 12 fails; derive the git directory from `.git` without git when probe 1 fails). For a probe whose real behaviour differs from the expectation, change the probe test to assert the real behaviour and keep the old expectation in its message, so the module stays green and documents the finding.

Acceptance criteria:
- `./artifacts/t4-probe-decisions.md` lists all probes of the source except probe 2, each with a result and, for every failure, the single fallback that applies; it holds the pytest summary line of the probe module and no verbose log.
- `uv run pytest tests/hooks/test_launch_level_pre_push_probes.py -q` passes after the expectations that contradicted reality are corrected.
- Tasks 10, 11 and 12 name this file as the place where fallbacks are read.

## Phase 3: Tests first

## Task 5: Add the shared fixtures and shape-preparation helpers to the hook test file

Depends on: Task 4

In `tests/hooks/test_launch_level_pre_push.py`, extend or sit beside `class Repo` (line 93; it builds a bare remote, a clone with the hook installed through `install_l2` at line 157, and a fake launch-level store) with helpers that later tasks use: a fixture step that commits and pushes a `.gitignore` holding `.env`, `*.log`, `secrets/` and `logs/` to the remote as the ordinary actor so the baseline carries the rules; a helper that makes the session a governed full-submit actor on its recorded branch (reuse the mechanism of the existing test `test_l2_full_submit_pushes_its_recorded_branch`, near line 1228); one `prepare_leak(shape)` helper for the five shapes of the issue and a plumbing case, each run through Python `subprocess` outside governance: quoted separator (`git add 'a;b' -f .env` with a file named `a;b` present), ANSI-C quoting (`git add $'\x2df' .env` through a shell), process substitution (`git add --pathspec-from-file=<(printf '.env\n') -f` through bash), intent-to-add (a patch creating `.env` applied with `git apply -N`, then `git commit -a`, or the fallback recorded for probe 16), stdin feeding (`printf '%s\n' -f .env | xargs git add` through a shell) and plumbing (`update-index --add`, `write-tree`, `commit-tree`, `update-ref`); a helper `assert_in_commit(commit, path)` using `ls-tree`; and a helper that replaces the installed hook's `L2_GIT=` line in a copy placed at the hooks entry (the fake-git seam of the source, section 10). The `L2_GIT=` line does not exist in version 4, so the helper is used only by tests added after Task 10 and is checked by its own smoke test then. Also vendor the version 4 hook before Task 10 edits it: copy the unedited `src/superclaude/hooks/scripts/launch-level-pre-push.sh` to `tests/hooks/fixtures/launch-level-pre-push-v4.sh` (create the folder if absent, keep the executable bit) and add `test_vendored_v4_hook_digest`, which asserts the sha256 of that copy equals the digest that `L2_HOOK_SHA256` holds today in the `tests/cli` install-hooks test file (line 1210; read it with the file tools and copy the literal digest into the new test). Task 18's publication test reads its version 4 bytes from this copy.

Acceptance criteria:
- `tests/hooks/fixtures/launch-level-pre-push-v4.sh` exists, is byte-equal to the version 4 hook as read at the start of Task 5, and `test_vendored_v4_hook_digest` passes.
- A smoke test for each of the six shapes shows, without any hook involvement, that `.env` is present in the resulting commit (`ls-tree` non-empty); the shapes run outside the launch guard because they run inside pytest.
- The baseline step leaves the remote holding the `.gitignore` and the existing tests of the file keep their outcomes (`uv run pytest tests/hooks/test_launch_level_pre_push.py -q` matches the baseline of Task 1).
- Existing helper names and fixtures are unchanged; the new helpers are additive.

## Task 6: Write the five-shape and plumbing end-to-end leak tests and record that version 4 publishes the file

Depends on: Task 5

Covers: REQ-1169001

Add to `tests/hooks/test_launch_level_pre_push.py` six tests `e2e_quoted_separator`, `e2e_ansi_c_quoting`, `e2e_process_substitution`, `e2e_intent_to_add`, `e2e_stdin_feeding` and `e2e_plumbing_commit_tree` (prefixed `test_` as the file's convention requires). Each uses `prepare_leak(shape)`, asserts the file entered a commit, pushes as the governed full-submit actor to its recorded branch, and expects exit 1, the code `L2-IGNORED` and the name `.env` in the output, with the remote refs unchanged afterwards. Run them against the unchanged version 4 hook and write `./artifacts/t6-v4-evidence.md` holding the pytest summary and failure lines showing that each test fails because the version 4 hook allowed the push (exit 0 and the remote ref moved), plus one line per shape stating that the object was published. Also confirm the existing xargs and parallel refusal of the guard stays pinned: `uv run pytest tests/hooks/test_launch_level_guard.py -q -k "test_git_grid_oracle and FORCEADD and not PUSHWORD"` passes unchanged. That selector picks the forced-add grid rows, including the stdin-feeder rows at lines 2404-2411 of that file (the case ids are built from class, number and level at lines 2570-2573, so the words xargs and parallel are not in any id); the evidence line records the passed count (240 on the day of writing) and the exit status.

Acceptance criteria:
- The six tests exist and fail against the version 4 hook for the stated reason (the push succeeded), proved by `./artifacts/t6-v4-evidence.md`.
- The tests name the criterion's five shapes (quoted separators, ANSI-C quoting, process substitution, intent-to-add, stdin feeding) and a plumbing case, and each asserts both the refusal code and that no remote ref moved.
- The guard's forced-add grid, which holds the xargs refusal rows, passes without any edit to `tests/hooks/test_launch_level_guard.py` or to the guard, with a non-zero passed count and exit status 0 in the evidence; an empty selection (pytest exit 5) is a failure, not a pass.

## Task 7: Write the allowed-case, history and commit-set tests

Depends on: Task 5

Add to `tests/hooks/test_launch_level_pre_push.py` the tests below, each failing against version 4 where it expects a refusal and passing where it expects an allow once the stage exists. Allowed: `allowed_plain_file`, `allowed_new_branch`, `allowed_new_branch_no_remote_refs_clean`, `allowed_several_commits_and_refs`, `allowed_delete_only`, `allowed_ignored_tracked_modified` (the branch edits a tracked ignored `keep.env`), `allowed_rebase_keeps_published_ignored`, `allowed_delete_then_readd`, `allowed_merge_clean_integration`, `allowed_merge_integration_added_rule_line`, `allowed_ordinary_actor_no_git`, `allowed_unknown_actor_unchanged`. Refused: `refused_leak_in_middle_commit` (an add deleted by a later commit), `refused_evil_merge`, `refused_rename_to_ignored` (`git mv` onto `.env` with `diff.renames=true` set in the repository), `refused_new_branch_ignored`, `refused_merge_integration_gained_ignored` (an integration merge when integration gained a tracked ignored file; the named over-block), `refused_forged_tracking_ref_on_update` (`update-ref refs/remotes/origin/x <leak commit>` and then an update push), `refused_unknown_base_oid` (the message says the remote branch has commits this clone lacks), `refused_parent_dir_pattern` (`secrets/token.txt`), `refused_sha256_repository` (built like `test_t11_sha256_repository`, near line 594), `tag_to_commit_allowed`, `tag_to_blob_refused`, and `order_protected_beats_ignored` (a push to a protected ref that also carries a leak reports `L2-PROTECTED`). `allowed_ordinary_actor_no_git` uses the fake-git seam (the helper of Task 5) so that a marker file proves git never ran; that test is completed in Task 10.

Acceptance criteria:
- Every test named above exists with a one-line comment of what it proves; refusing tests assert the exact code (`L2-IGNORED`, `L2-PATHS-UNKNOWN` or `L2-PROTECTED`) and unchanged remote refs; allowed tests assert exit 0 and that the remote ref moved.
- `uv run pytest tests/hooks/test_launch_level_pre_push.py -q` shows the refusing tests failing against the unchanged hook, with the failure lines saved in `./artifacts/t7-v4-failures.md` (summary and failure lines only).
- No existing test is edited by this task.

## Task 8: Write the rule-trust tests

Depends on: Task 5

Add to `tests/hooks/test_launch_level_pre_push.py` the tests of source section 5 stages P2 to P4. `rule_truth`, parameterised, with the expected result per case: a rule file edited on disk and hidden with `update-index --assume-unchanged` (refuse `L2-IGNORE-RULES`), hidden with `--skip-worktree` (refuse), a sparse checkout that omits a nested rule file (refuse), a symlinked rule file (refuse), a touched but unchanged `.gitignore` (allow), rule files inside an ignored tool folder such as a `.codegraph/` excluded from the root (allow), and a readable untracked `sub/.gitignore` holding `!.env` (refuse). Plus `refused_rules_line_removed`, `refused_rules_negation_added` (an added `!` line), `refused_rules_file_deleted`, `refused_rules_untracked` (any untracked, non-ignored `.gitignore`), `refused_rules_new_branch_touched` (on a new ref, any commit touching a rule file refuses), `allowed_rules_line_added` (an update adding only a line not starting with `!`) and `allowed_tool_folder_rules`.

Acceptance criteria:
- Each case asserts the code `L2-IGNORE-RULES` for refusals and exit 0 for allows, and the leak file is actually committed in the refusing cases so that a refusal is not vacuous.
- The expectations follow the probe decisions of `./artifacts/t4-probe-decisions.md` (for example a changed untracked-listing rule if probe 9 failed).
- The new tests fail against the unchanged version 4 hook where they expect a refusal; the failure summary is appended to `./artifacts/t7-v4-failures.md`.

## Task 9: Write the runner, bounds, byte-safety and format tests

Depends on: Task 5

Add to `tests/hooks/test_launch_level_pre_push.py` the tests that need the fake-git seam and special inputs: five fake-git cases `pathcheck_git_missing`, `pathcheck_git_timeout`, `pathcheck_git_exit_128`, `pathcheck_log_fails_after_output` (a fake that prints part of a list and exits non-zero, which must refuse and never read as "nothing ignored") and `pathcheck_output_over_cap`; `budget_resets_imported_seconds` (the push runs with `SECONDS=-100000` exported and a sleeping fake git must still hit the 30-second total) and `budget_shrinks_per_call`; `cap_is_complete` at limit minus one, limit and limit plus one bytes with grandfathered paths first and the forbidden path last; `hostile_home_config` (a `~/.gitconfig` in the temporary HOME that sets `core.fsmonitor` to a command that would write a marker file, `diff.renames=true`, a `log.*` setting and a `core.excludesFile` with negations: no marker, same verdict); `refused_replace_ref_substitute`; byte safety, each test committing a file whose name the committed ignore rules match, so that a refusal is not vacuous: `path_named_rc0` and `path_leading_colon` refuse `L2-IGNORED` naming the path, `path_with_newline` refuses `L2-IGNORED` showing "a path" and not the raw name, and `path_below_symlinked_folder` and `path_in_submodule` (the git call exits 128) refuse `L2-PATHS-UNKNOWN` with the why `git failed`; stdin chunk boundaries at 4095, 4096 and 4097 bytes for the hook's 4096-byte reader (hook lines 215-236); `no_write_no_network` (the test runs the hook directly on a recorded stdin, as `tests/hooks/test_launch_level_pre_push_records.py` lines 222-236 does, with a private empty `TMPDIR` and a temporary HOME: listings and bytes of the repository index, config and files, of HOME and of that `TMPDIR` match before and after a refused run and an allowed run; a run through `git push` is not compared, because the push writes the remote and the `Repo` fixture writes step files, `tests/hooks/test_launch_level_pre_push.py` line 291); and extend `test_t24_no_bypass_hint_in_any_refusal` (line 1117, regex `BYPASS` at lines 59-61) to the three new codes `L2-IGNORED`, `L2-IGNORE-RULES` and `L2-PATHS-UNKNOWN`.

Acceptance criteria:
- Each test named above exists; each refusal test asserts the code the source's refusal table gives that case: `L2-PATHS-UNKNOWN` with its stated why for the fake-git, budget, over-cap, symlink and submodule cases, and `L2-IGNORED` for the leaked-path byte-name cases; `test_t24_no_bypass_hint_in_any_refusal` covers the three new codes.
- The `pathcheck_log_fails_after_output` case proves a half-failed list is a refusal; the over-cap case proves the stage never returns a partial verdict.
- The tests that need the `L2_GIT=` seam are marked to run only once the hook has that line (Task 10 completes them); the rest fail against the unchanged hook, with the summary appended to `./artifacts/t7-v4-failures.md`.

## Phase 4: The hook

## Task 10: Add the runner, the record arrays, the gate and the version header to the hook

Depends on: Task 6, Task 7, Task 8, Task 9

Edit `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (bash, `#!/bin/bash -p`, `LC_ALL=C`, `set -f`). Set line 2 to `# launch-level-pre-push-version: 5` and reword the header sentence at line 12 to: no file is written; git is called only for a governed push, read-only, with a cleared environment, and never over the network. In the same task change `L2_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (line 1022) and in the `tests/cli` install-hooks test file (line 1209, edited with the file tools) to the same `# launch-level-pre-push-version: 5` line, because `_l2_packaged` (lines 1386-1387) rejects a hook that lacks the constant's line and the `Repo` fixture asserts a successful install (`tests/hooks/test_launch_level_pre_push.py` lines 152-155); the sha256 pin (line 1210 of the same test file) is left for Task 14. Add globals near line 22: `L2_GIT=/usr/bin/git` on its own line, `L2_WT=$PWD` captured before `l2_actor` runs, `L2_UPD_LOCAL=()`, `L2_UPD_REMOTE=()`, `L2_NEW_LOCAL=()`. In `l2_record` (lines 191-213), after the protected and off-branch logic and only for a valid record, append the local oid of a non-delete record (`F2` not all zeros; zero detection accepts 40 and 64 characters as `l2_check` does) to `L2_NEW_LOCAL` when `F4` (remote oid) is all zeros, else append `F2` to `L2_UPD_LOCAL` and `F4` to `L2_UPD_REMOTE` at the same index. Add `l2_git` (the one runner: `/usr/bin/env -i HOME="$L2_HOME" PATH=/usr/bin:/bin LC_ALL=C GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 GIT_NO_LAZY_FETCH=1 GIT_NO_REPLACE_OBJECTS=1 /usr/bin/timeout "$L2_T" "$L2_GIT" -c core.fsmonitor=false --no-pager --literal-pathspecs -C "$L2_WT" "$@"`, stderr to `/dev/null`, stdin left to the caller; apply any fallback of `./artifacts/t4-probe-decisions.md` for probes 1, 11 and 12), `l2_budget` (sets `L2_T` to the smaller of 10 and `30 - SECONDS`; fails when under 2 seconds remain) and `l2_refuse` (prints one message in the existing `$L2_P` style ending "A person reviews and pushes." and exits 1, never naming a bypass). The three messages are `L2-IGNORED: a governed launch session may not push <path or a path>, which the ignore rules match and which a pushed commit adds; the whole push was refused.`, `L2-IGNORE-RULES: a governed launch session may not push while it cannot prove or while it weakens the ignore rules (<why>); the whole push was refused.` and `L2-PATHS-UNKNOWN: could not list the pushed paths (<why>); the whole push was refused.` Add one main-flow line before line 248 that calls `l2_paths` only when the actor is governed, `L2_HIT` and `L2_OFF` are empty and an array is non-empty; give `l2_paths` a first line `SECONDS=0` and, for now, only the gate (the stages come in Tasks 11 and 12).

Acceptance criteria:
- `bash -n` passes on the hook, version line 2 reads version 5, the header sentence is reworded, both `L2_VERSION_LINE` constants read the same version 5 line, and `install_l2` returns `installed` for a fresh clone in the `Repo` fixture (the existing tests of `tests/hooks/test_launch_level_pre_push.py` run with `-k "not test_t23_hook_sha256_pinned_with_version_line"` show no setup failure).
- Ordinary-actor tests (`test_td3_ordinary_does_not_read_stdin`, `test_t19_t19a_ordinary_never_reads_stdin`) pass unchanged and `allowed_ordinary_actor_no_git` and `allowed_delete_only` pass; the malformed, protected and off-branch refusals keep their text and priority (`order_protected_beats_ignored` passes).
- The smoke test of the `L2_GIT=` seam from Task 5 passes, and the hook still exits 2 for a malformed stream before any array is used.
- The callers `l2_record` (called by `l2_read`, hook lines 226 and 232) and the main flow at line 248 still behave for existing records.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:238

## Task 11: Implement the object and rule-file stages P1 to P4

Depends on: Task 10

In `l2_paths` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` add four stages, in this order, each through `l2_budget` and `l2_git`, with every failure refusing at once. Stage P1 `l2_objects`: one `cat-file --batch-check` with every local and remote oid on stdin; a missing remote oid refuses `L2-PATHS-UNKNOWN` with the why "the remote branch has commits this clone lacks; fetch, then push again", a missing local oid with "object missing". Stage P2 `l2_rule_bytes`: for each distinct pushed tip, `ls-tree -r -z <tip> -- ':(glob)**/.gitignore'` (more than 256 rule files refuses "rule files over the cap"); each listed file must exist on disk as a regular non-symlink file (`[[ -f $p && ! -L $p ]]`), and one `hash-object --no-filters -- <paths>` call must print the same blob ids in order; any mismatch or missing file refuses `L2-IGNORE-RULES`. Stage P3 `l2_rule_changes`: for each update record `diff --raw -z --no-renames <remote oid> <tip> -- ':(glob)**/.gitignore'` and `diff -U0 --no-renames` of the same range refuse `L2-IGNORE-RULES` when a status letter is not `A` or `M`, a hunk line starts with `-` (other than the `---` header), an added line starts with `+!`, or git reports a binary difference; for a new ref, `log --name-only -z --no-renames --format= -c <new locals> --not --remotes -- ':(glob)**/.gitignore'` printing anything refuses. Stage P4 `l2_rule_untracked`: `ls-files -z -o --exclude-standard -- ':(glob)**/.gitignore'` listing any file refuses `L2-IGNORE-RULES` ("untracked ignore file"), reading no content. Apply the fallbacks of `./artifacts/t4-probe-decisions.md` for probes 8, 9 and 12 (for example: refuse any rule change on update records too if probe 8 failed; drop untracked rule files whose directory `check-ignore` reports ignored if probe 9 failed).

Acceptance criteria:
- The rule-trust tests of Task 8 (`rule_truth`, `refused_rules_*`, `allowed_rules_line_added`, `allowed_tool_folder_rules`) and the `refused_unknown_base_oid` test of Task 7 pass; `uv run pytest tests/hooks/test_launch_level_pre_push.py -q -k "rule or unknown_base"` is green.
- A worktree that holds an untracked `.codegraph/.gitignore` (excluded from the root) is not refused by stage P4, and the real repository's `.gitignore` line 280 (`.codegraph/`) is the reason recorded in a code comment.
- Stage order is objects, rule bytes, rule changes, untracked rules; a failing earlier stage exits before a later one runs, and every refusal uses `l2_refuse`.
- The hook still calls no git for ordinary actors, unknown actors, delete-only pushes or earlier refusals, and writes no file.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:238

## Task 12: Implement the candidate, ignore-decision and allowance stages P5 and P6

Depends on: Task 11

Covers: REQ-1169001

In `l2_paths` add stage P5 `l2_candidates`: two separate `log` calls so that `--not --remotes` never narrows an update: for update records `log -c --no-renames --diff-filter=A --format= --name-only -z <L2_UPD_LOCAL...> ^<L2_UPD_REMOTE...>`, for new refs `log -c --no-renames --diff-filter=A --format= --name-only -z <L2_NEW_LOCAL...> --not --remotes`. Read each NUL list file-free with `exec {fd}< <(...)`, the process id from `$!`, `mapfile -d '' -t` and `wait "$pid"` for the status (a non-zero status refuses `git failed`; no pipeline hides a half-failed `log`); drop empty records; merge the two lists without duplicates; cap the candidate list at 1 MiB counted in bytes with separators (over the cap refuses "output too large", never a partial verdict). Stage P6 `l2_ignored` and `l2_allow`: with no candidates allow; otherwise feed the list through `printf '%s\0'` into `check-ignore --no-index --stdin -z` read the same way (status 1 means none ignored, status 0 means the output lists ignored paths, anything else refuses `git failed`); apply the fallbacks of `./artifacts/t4-probe-decisions.md` for probes 3, 5, 6, 7 and 17 (for example also feed each candidate's leading directories with a trailing slash). For each ignored path look in the tree of each non-zero remote oid of the push with one `ls-tree -r -z <remote oid> -- <paths>` per oid (chunks of at most 512 paths and 64 KiB of arguments); a path is grandfathered only when the listed entry's type is `blob` (or `commit` for a submodule) and its name equals the path exactly; a new ref has no allowance. Any path left refuses `L2-IGNORED`, naming the first path only when it has no control bytes, else "a path".

Acceptance criteria:
- The five-shape and plumbing end-to-end tests of Task 6 pass: each refuses with `L2-IGNORED` naming `.env`, and the remote refs stay unchanged; this is the committed-path check that refuses a newly committed ignored file however it was staged.
- The allowed, history and commit-set tests of Task 7 pass, including `allowed_rebase_keeps_published_ignored`, `allowed_delete_then_readd`, `allowed_merge_clean_integration`, `refused_merge_integration_gained_ignored`, `refused_forged_tracking_ref_on_update`, `refused_parent_dir_pattern`, `refused_sha256_repository` and the tag cases.
- The runner, bound and byte-safety tests of Task 9 pass, including `pathcheck_log_fails_after_output`, `cap_is_complete`, `path_named_rc0`, `path_leading_colon`, `path_with_newline`, `no_write_no_network`, `hostile_home_config` and the extended `test_t24_no_bypass_hint_in_any_refusal`.
- `uv run pytest tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_pre_push_probes.py -q -k "not test_t23_hook_sha256_pinned_with_version_line"` is green apart from the cases that Task 17 and Task 18 change; the excluded digest-pin test is the one the Constraints name and Task 14 fixes.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:238

## Task 13: Place the byte-equal plugin mirror and check the hook size

Depends on: Task 12

Make `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` a byte-equal executable copy of `src/superclaude/hooks/scripts/launch-level-pre-push.sh`. First read the Makefile (`make sync-dev`, `make verify-sync` and any plugin build target) and lines 1207-1233 of the `tests/cli` install-hooks test file (with the file tools) to see how the mirror is produced and checked; use the repository's own target if it exists, else copy with the executable bit kept. Run `make sync-dev` so that `.claude/hooks/` matches (never staged) and then `make verify-sync`. Check the hook size against `L2_PACKAGED_MAX` (64 KiB, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` line 1360; the version 4 hook is 10,317 bytes).

Acceptance criteria:
- `cmp` of the source and the plugin copy is empty, both files are executable, and `make verify-sync` passes.
- The hook is under 64 KiB, stated as a byte count in the task's result note, and `uv run pytest tests/cli -q -k "launch_level_pre_push_script"` (the two pin tests) shows only the sha256 pin failing, which Task 14 fixes.
- Nothing under `.claude/` is staged or listed in `git status` as tracked.
- Start state: none, launch path unchanged: plugins/superclaude/hooks/scripts/launch-level-pre-push.sh:238

## Phase 5: Version pins, documentation and the follow-ups

## Task 14: Re-pin the hook digest to the final version 5 bytes

Depends on: Task 13

The version constants already moved in Task 10 (`orca_worktree.py` line 1022 and the `tests/cli` install-hooks test file line 1209); `_l2_packaged` (line 1377) requires that line inside the packaged hook, and `install_l2` (line 1569, called by `check_enforcement` at line 1975) and `l2_status` (line 1230) read it through `_l2_packaged`. In this task re-pin `L2_HOOK_SHA256` (line 1210 of the `tests/cli` install-hooks test file, edited with the file tools) to the sha256 of the final hook bytes (print them with `sha256sum` on the source hook). Do not edit `tests/hooks/test_launch_level_pre_push.py` lines 1109-1114 (they read both pins from `tests/cli/test_install_hooks.py`), `tests/identity/test_staging_parity.py` (it derives the version) or the constants of `tests/skills/test_issue_l2_install.py` (they use `orca.L2_VERSION_LINE`).

Acceptance criteria:
- `uv run pytest tests/cli tests/hooks/test_launch_level_pre_push.py tests/identity/test_staging_parity.py tests/skills/test_issue_l2_install.py -q` shows no version or digest failure, including `test_t23_hook_sha256_pinned_with_version_line` and the sha256 pin test of the `tests/cli` folder; any remaining failure is one of Task 17's expected outcome changes.
- The sha256 in the test equals the digest of the source hook and, through the byte-equal copy, of the plugin mirror.
- `install_l2` still returns `installed` for a fresh clone in the `Repo` fixture and `l2_status` reports a version 4 hook as `stale` (`_l2_entry_verdict`, line 1431, called by `l2_status`).

## Task 15: Update the documentation, the design note and the changelog with the rollout step

Depends on: Task 13

Edit `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: line 230 states the pre-push hook is at version 5; line 679 (`sessions/<sid>` "holds a level word") and line 2256 (`pending/<nonce>` "holds the level word") each add that, for full-submit, the record has a newline and the recorded branch on its second line (the seed's older line numbers 638 and 2215 are outdated). Read `docs/designs/sc-issue-launch-level-hook.md` around line 524 and update it only if it states the current version. Add an entry to `CHANGELOG.md` (follow its existing format) with the bump, the new stage, the three refusal codes and the rollout step: a worktree with the version 4 hook reports the hook as stale at its next claim with the exact `rm <git-common-dir>/hooks/pre-push <git-common-dir>/hooks/pre-push.launch-level` command (from `_l2_conflict`, `orca_worktree.py` lines 1423-1428); a person runs it and claims again; protection is claimed only where the claim reports the hook as owned. Search `docs/` for any other sentence saying the L2 hook never calls git and fix it. Three more living documents state the hook version and are updated to version 5 in this task: `docs/developer-guide/branch-protection.md` (line 92, "reads version 4"), `docs/developer-guide/release-pipeline.md` (line 56, "the pre-push hook at version 4") and `docs/user-guide/freshness-hooks.md` (line 62, "the pre-push hook (version 4)"); the historic records under `docs/testing/v6.4.0/` stay at version 4.

Acceptance criteria:
- A search of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` finds no unqualified "holds a level word" or "holds the level word"; line 230 names version 5.
- The `CHANGELOG.md` entry states the rollout step with the exact `rm` command shape and says version 5 is active only where the hook is owned.
- No document still says the pre-push hook never calls git, and `docs/designs/sc-issue-launch-level-hook.md` is changed only if it stated the version.
- A search of `docs/developer-guide/branch-protection.md`, `docs/developer-guide/release-pipeline.md` and `docs/user-guide/freshness-hooks.md` finds no pre-push hook version other than 5, and nothing under `docs/testing/v6.4.0/` is edited.

## Task 16: Pin the H7 sentence of the worker contract with a test

Depends on: Task 1

Add a test in `tests/skills/test_worker_contract.py` that reads `src/superclaude/core/WORKER-CONTRACT.md` and asserts it contains the sentence that a full-submit agent's record lets "the launch-level guard and the git pre-push hook allow pushes to that one branch and no other" (the sentence sits at line 463 of that file; read it and copy the exact words), plus a negative check: the same assertion run on the file text with that sentence removed fails, so the pin is not vacuous. Follow the file's existing helper and naming style.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the new test, and the negative check proves the assertion fails when the sentence is removed.
- The sentence is quoted exactly as it appears in `src/superclaude/core/WORKER-CONTRACT.md` and no other test in the file changes outcome.

## Phase 6: Existing tests that change outcome

## Task 17: Update the governed synthetic-object tests to the new stage

Depends on: Task 12

Using the inventory of `./artifacts/t1-baseline.md`, edit `tests/hooks/test_launch_level_pre_push_records.py` (class `Hook`, line 53, runs the hook with `cwd=self.tmp`, not a repository, and the synthetic id `A = "a" * 40`; lines 149-161 and 208-248) and any inventory row in `tests/hooks/test_launch_level_pre_push.py` (lines 846-879, 1109-1200, 1228-1293) whose governed push of a non-protected ref used to exit 0 and now meets the path stage. For each such test either build real commits (a real repository for the `Hook` class) or assert the explicit new outcome `L2-PATHS-UNKNOWN` with its why, and add a code comment stating the reason for the changed expectation. Do not relax any earlier refusal: `L2-MALFORMED`, `L2-PROTECTED`, `L2-OFF-BRANCH` and `L2-UNKNOWN` expectations stay as they are. `test_td5_hook_writes_no_file` (line 230) and the unknown-actor tests keep passing unchanged.

Acceptance criteria:
- `uv run pytest tests/hooks/test_launch_level_pre_push_records.py tests/hooks/test_launch_level_pre_push.py -q` is green; every edited expectation has a comment giving its reason and the inventory row it came from.
- A diff of the two test files shows no weakened assertion on `L2-MALFORMED`, `L2-PROTECTED`, `L2-OFF-BRANCH` or `L2-UNKNOWN`.
- The `OTHER` governed case at line 248 of the records file now asserts a defined outcome (a refusal with the git-failed why, or an allow with real commits) and is no longer an unexplained exit 0.

## Phase 7: Rollout and acceptance

## Task 18: Add the rollout, publication and unknown-boundary tests and confirm the affected suites

Depends on: Task 14, Task 15, Task 16, Task 17

In `tests/hooks/test_launch_level_pre_push.py` (using `Repo` and `install_l2`, `l2_status` of `orca_worktree.py`) add `rollout_ownership` (a version 4 hook body in place reports `stale` and the exact `rm` command and stays untouched; a foreign hook, an absent hook and a repository with `core.hooksPath` set keep accurate warnings and stay untouched; only a freshly installed version 5 hook reports owned), `publication_contract` (for each of the five shapes and the plumbing case, the version 4 bytes publish and the version 5 bytes refuse; the version 4 bytes come from the vendored copy `tests/hooks/fixtures/launch-level-pre-push-v4.sh` of Task 5, placed at the test repository's hooks entry, because the source hook no longer holds them after Task 10; with controls: an ordinary actor, an unknown actor and a push that skips the hook with `--no-verify` are not stopped by this stage, which documents the named residuals) and `unknown_boundary` (a broken data file or selector with a real ignored addition: a push to a protected ref is refused and a push to a feature ref publishes, the residual of the unknown-actor default). Then run the affected suites once: `tests/hooks/test_launch_level_pre_push.py`, `tests/hooks/test_launch_level_pre_push_probes.py`, `tests/hooks/test_launch_level_pre_push_records.py`, `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/skills/test_issue_l2_install.py`, the `tests/cli` folder (`uv run pytest tests/cli -q`), `tests/identity/test_staging_parity.py` and `tests/skills/test_worker_contract.py`, and write `./artifacts/t18-final-suites.md` with each entry's pytest summary line and any failure lines only. A failure that is also present in `./artifacts/t1-baseline.md` is shown to fail identically on a clean copy of `origin/integration` and named; a failure not present there is fixed.

Acceptance criteria:
- The three new tests exist and pass; `rollout_ownership` shows that only an owned version 5 hook earns protection and that no existing hook entry is replaced or deleted by the claim.
- `./artifacts/t18-final-suites.md` lists the nine entries (eight files and the `tests/cli` folder) with summary lines, shows no new failure against `./artifacts/t1-baseline.md`, and names any pre-existing failure with the evidence that it fails identically on a clean `origin/integration`.
- `make verify-sync` and `make lint` pass, the hook is under 64 KiB, and `tests/hooks/test_launch_level_guard.py` lines 2403-2411 (the stdin-feeder refusals) pass unchanged.

## Task 19: Write the final report of the work

Depends on: Task 18

Write `./artifacts/t19-report.md`, the report that step 7 of the source's implementation sequence asks for, in three parts and with a fourth part for the pull request. Part one, probe results: copy the table of `./artifacts/t4-probe-decisions.md` and the pytest summary line of the probe module. Part two, the acceptance statement, written in plain words as these five bullets: Protected: in a worktree whose claim reports the version 5 hook as owned, a governed push that newly adds a file the ignore rules match is refused, however the file was staged or committed; ignored files already in the remote branch stay allowed; file contents are not scanned. Partly protected: the first push of a new branch is checked only against the clone's own remote-tracking refs, which a session can forge; closing that needs the first owner choice. Protected, with a cost: weakened tracked ignore rules refuse; a negation or a newly tracked ignored file merged in from integration refuses once per branch and a person pushes that merge; rules removed from personal or global exclude files are not protected. Not protected: ordinary and unknown actors, worktrees with an old, foreign or missing hook, and pushes that skip hooks stay outside this protection until the rollout step is done and the follow-ups land. Not protected: this is not server enforcement and does not cover API or MCP writes; when the hook cannot inspect a push it refuses, and that does not close every route for publishing a secret. Part three, the five owner choices at their defaults: new-ref route (the first push is checked against remote-tracking refs, residual named), unknown actors (unchanged), stale-hook replacement (manual rollout step with the printed `rm` command), a `.gitignore` negation for issue logs (none), and residual sentences (accepted as written in the source). Part four, the text for the pull request body: a summary of the change, the five bullets above and the artifact paths, ready for the `/sc:pr-submit` step; the issue line of that body is chosen by the submit step, not here.

Acceptance criteria:
- `./artifacts/t19-report.md` exists and holds the four parts, with the probe table copied from `./artifacts/t4-probe-decisions.md` and the final pytest summary lines of `./artifacts/t18-final-suites.md`.
- The acceptance statement holds exactly the five bullets above, in plain words, and part three names all five owner choices with their default.
- The task writes only that artifact; nothing is committed or pushed and no issue, label or pull request is touched.
