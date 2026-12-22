---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-072126
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Branch roles in reflect, installed text and the typed-name scan (issue 1392)

Source: ./source.md
Goal: Reflect picks its default comparison branch from the development role in `.github/branch-roles.conf` at call time, the named installed instructions say "development, staging, release" instead of typing branch names, and a small path-allowlist scan test stops typed branch names from coming back, with every commit, push, merge and force-push restriction unchanged.

## Constraints

- Only these files may change (the issue's allowed list plus the three test files and one digest that the design found to be pinned to them): `CLAUDE.md` (lines 128, 132 and 135 only, no byte growth), `src/superclaude/commands/auggie-review.md`, `src/superclaude/commands/impact.md`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` (the review sentence only), `src/superclaude/cli/reflect/config.py`, `tests/core/test_default_branch_agreement.py`, `tests/cli/reflect/test_base_precedence.py`, `tests/skills/test_launch_prompt_handoff.py`, the new `tests/identity/test_no_typed_names.py`, and, only with the owner's yes recorded in `./artifacts/owner-decisions.md`, `tests/cli/reflect/test_cli_smoke.py` (OD-1) and `tests/skills/test_issue_protocol.py` plus `tests/skills/test_worker_contract.py` (OD-2).
- Never edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `tests/issue_pipeline/test_brief.py`, `tests/cli/reflect/conftest.py`, any `.github/` file, any safety-floor file, `src/superclaude/cli/issue_watch/defaults.py`, the evaluation fixture `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json`, `src/superclaude/commands/pr-submit.md`, or `CLAUDE.md` lines 67, 73 and 158 to 159 (hash-pinned; the file is at its 18846-byte ceiling). The worker-brief sentence that must match the contract is an open owner decision (OD-4), not part of this plan.
- Owner decisions, recorded in `./artifacts/owner-decisions.md` before implementation starts. A task marked "Gated by OD-n" runs only when that file records the answer yes for OD-n; with any other answer the task changes no repository file and records `not done: OD-n <answer or unanswered>` in that file, with no exception row and no dated allowlist entry. OD-2 behaves in three ways, in the owner file's words: an answer of `no`, or no answer (the file's default `stop`), means the run is not started and no repository file changes; `split` means Tasks 1 to 7 and Task 11 land and Tasks 8 to 10 record `not done`; `yes` means all tasks land. Defaults: OD-1 no (the reflect part records not done), OD-2 stop (the run is not started), OD-3 stays an open owner decision recorded in the notes (`CLAUDE.md` lines 67, 73 and 158 to 159 stay as they are whatever OD-3 says), OD-4 no (brief and contract unchanged, the pull request says the brief conversion is incomplete).
- No fallback to `origin/HEAD` and no typed branch name in the new reflect code. No second roles reader: reuse `roles` from `src/superclaude/cli/branch_roles.py`.
- Diff budget: at most 300 changed lines (added plus removed) outside `.claude/` and `.dev/`; the forecast is about 291 with OD-1 and OD-2 answered yes. Compress tests by parameterizing before cutting scope.
- Never stage anything under `.claude/`; generated copies come from `make sync-dev` only.

## Phase 1: Review sentence first

## Task 1: Reword the coordinator review sentence to name branch roles

Change only the review clause of `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` line 5, the first change of this plan (merged requirement R-1 of the source). Replace the clause "since 2026-12-08 every pull request into `integration` or `master` needs one approving review, or the owner's admin bypass" with "every pull request into the development or release branch has needed one approving review, or the owner's admin bypass, since 2026-12-08, and into the staging branch from when its ruleset is applied; the roles are in `.github/branch-roles.conf`". Use a semicolon, not a second parenthesis. The staging ruleset file was added on 2026-12-10 and applies when the staging branch is created (`docs/developer-guide/branch-protection.md` line 15), so the old date must not be applied to staging. Leave every other word of line 5 byte-identical: standing order O5, "CI is green", "Medium-or-higher", "cannot approve it", the typed-go clause and "no other standing permission to merge".

Covers: REQ-1392003

Acceptance criteria:
- The diff of `merge-gate.md` touches exactly one line (line 5), and the review sentence names the development, staging and release roles instead of two branch names.
- Every approval and merge-permission clause of that line outside the replaced clause is byte-identical to the old line (O5, CI green, Medium-or-higher findings, the owner cannot approve their own pull request, the typed go, no other standing permission to merge).
- `uv run pytest tests/skills/test_coordinator_protocol.py -v` passes, in particular the checks that read "standing order O5" and "typed go" (the test file reads this reference, so it is a dependent that must keep working).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:5

## Phase 2: Installed examples and project wording

## Task 2: Replace the typed branch in the two command examples

Edit `src/superclaude/commands/auggie-review.md` lines 37 and 113 and `src/superclaude/commands/impact.md` line 23: change `origin/integration` to `origin/<development-branch>` and put a short note in the existing trailing comment of each example saying that `<development-branch>` is the development role in `.github/branch-roles.conf` (at most 12 words, no new line). The form follows the existing convention `origin/<staging>` in `src/superclaude/skills/sc-release-testing-protocol/refs/fix.md` line 7. Do not edit `src/superclaude/commands/pr-submit.md` (its default-base row at line 53 already reads the live repository default; merged requirement R-6 of the source). This task is merged requirement R-2.

Acceptance criteria:
- Lines 37 and 113 of `auggie-review.md` and line 23 of `impact.md` contain `origin/<development-branch>` and no typed branch name, and only those three lines changed in the two files.
- `uv run pytest tests/commands/test_auggie_review_revagent.py tests/commands/test_auggie_review_remediation_chain.py tests/commands/test_impact_command.py -v` passes (these tests read the two command files and must keep working).
- Start state: none, launch path unchanged: src/superclaude/commands/impact.md:23

## Task 3: Convert the unpinned branch wording in the project instructions

Edit `CLAUDE.md` lines 128, 132 and 135 only (the Branch structure line and two workflow steps), in the "Git Workflow" section that sits before the hash-pinned worktree section. Use role words (release, development) and state today's values once on line 128 (release is `master`, development is `integration`, read from `.github/branch-roles.conf`). The net byte change of the file must be at most 0: the file is exactly 18846 bytes and `tests/core/test_project_claude_md_absolute_rules.py` caps it there. To make room, delete "(pull requests are opened against it)" from line 132; the roles-file reference on line 128 replaces the typed names on lines 132 and 135, so the net change stays at most 0. Do not touch line 67 (the fallback `gh pr create` command), line 73 or lines 158 to 159: they sit inside the hash-pinned PR-rule and worktree sections and stay unchanged whatever OD-3 says; OD-3 is an open owner decision recorded in `./artifacts/owner-decisions.md` and named in the pull-request notes. Keep the release-checkout exception and every ABSOLUTE RULE as they are.

Acceptance criteria:
- `git diff` shows changes only on `CLAUDE.md` lines 128, 132 and 135, and `wc -c CLAUDE.md` prints 18846 or less.
- `uv run pytest tests/core/test_project_claude_md_absolute_rules.py tests/core/test_claude_md_worktree_rule.py -v` passes (both read `CLAUDE.md`; the section hashes and the byte ceiling must still hold).
- Start state: none, reads no runtime id at start: CLAUDE.md:128

## Phase 3: Reflect default base

## Task 4: Read the development role at call time in reflect

Gated by OD-1 (this task and Task 7 land together or not at all: both record not done or both land). Edit `src/superclaude/cli/reflect/config.py`. Delete `_DEFAULT_BASE_BRANCH` and its comment (lines 41 to 44); change the `base_branch` parameter of `resolve_config` (line 259) and of `_resolve_base` (line 84) to `str | None = None`; import `roles` from `superclaude.cli.branch_roles` (a leaf module, so the isolation note at lines 7 to 10 still holds); update the docstrings at lines 13 and 281. Add a helper `_development_branch(cwd)` that runs `_git(cwd, "rev-parse", "--show-toplevel")`, raises `ValueError` when the answer is empty or not an absolute path, and returns `roles(Path(top), "development")["development"]`. In `_resolve_base`, after the existing `--base` override (lines 98 to 99) and `start_commit` (lines 100 to 102) returns, compute `branch = base_branch or _development_branch(cwd)` inside a `try` of its own that catches `OSError`, `subprocess.SubprocessError` and `ValueError` and raises `ValueError(f"base-unresolved: no development role ({exc}); pass --base <ref> or set frontmatter start_commit")`, building the message from `exc` only. Keep the existing merge-base `try` (lines 103 to 109) with `branch` in place of `base_branch`. No `origin/HEAD` fallback, no typed name, no second reader. The unchanged test `tests/cli/reflect/test_cli_smoke.py` expects success with no roles file and exactly two git calls, which is why this task is gated by OD-1 and lands with Task 7.

Acceptance criteria:
- `grep -n integration src/superclaude/cli/reflect/config.py` prints no line, and `_DEFAULT_BASE_BRANCH` appears nowhere in `src/` or `tests/` except in tests/core/test_default_branch_agreement.py, whose import and uses Task 6 removes.
- A repository whose roles file names `development = trunk` and which has no `integration` branch resolves the base through `merge-base HEAD trunk`; a missing roles file, a file with no `[roles]` section, a bad value, a missing `development` key and an empty or relative top-level answer each raise `ValueError` starting `base-unresolved:` and naming `--base` and `start_commit`.
- `--base` and `start_commit` still win without reading the roles file or running merge-base, and a caller-supplied `base_branch` still wins; the one source caller `run` at `src/superclaude/cli/reflect/commands.py:336` still turns the `ValueError` into the blocked exit (`commands.py:389-391`), unchanged.
- The tests under `tests/cli/reflect/` that build a config through `temp_tasklist` with `start_commit` keep passing (they never reach the default path): `uv run pytest tests/cli/reflect -v` has no failure other than the two tests that Tasks 5 and 7 adapt.
- Gate branch: when `./artifacts/owner-decisions.md` records yes for OD-1, the other criteria of this task apply; otherwise this task changes no repository file, `./artifacts/owner-decisions.md` gets the line `not done: OD-1 <answer or unanswered>`, and this bullet is the whole acceptance.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/config.py:98

## Phase 4: Reflect and agreement tests

## Task 5: Prove the role-based default in the precedence tests

Depends on: Task 4

This is merged requirement R-9 of the source. Edit `tests/cli/reflect/test_base_precedence.py` only; leave `tests/cli/reflect/conftest.py` untouched (its `patch_git` answers every `rev-parse` with the fake head and every merge-base with the fake base, so it cannot prove which branch was chosen). Add, in this module, a local strict recording fake (a monkeypatch of `config._git`) that answers `--show-toplevel` with a `tmp_path` root holding `.github/branch-roles.conf` with `development = trunk`, answers `merge-base HEAD trunk` with the fake base and raises `subprocess.CalledProcessError(128, ...)` for any other merge-base. Cases: `test_merge_base_fallback` moves to the strict fake and asserts the recorded call `("merge-base", "HEAD", "trunk")`; a real temporary repository (`git init -b trunk`, one commit, roles file `development = trunk`, a tasklist in a nested folder with no `start_commit`; every git call of that case passes `-c user.name=t -c user.email=t@t -c commit.gpgsign=false`, and the case sets `GIT_CONFIG_GLOBAL=/dev/null` and `GIT_CONFIG_NOSYSTEM=1` in its environment) with a spy around the real `_git` that records the merge-base argument `trunk`, where `git rev-parse --verify --quiet refs/heads/integration` fails and `config.base` equals HEAD; a missing roles file and a file with no `[roles]` section each raise `base-unresolved` naming `branch-roles.conf` and `--base`; `--base` and `start_commit` with no roles file use a fake that fails on any call other than `rev-parse HEAD`; a fake returning an empty string for `--show-toplevel` raises `base-unresolved` and never reads the live repository's roles file. The six existing tests (lines 51 to 114) keep their assertions, and the five other than `test_merge_base_fallback` are byte-unchanged.

Covers: REQ-1392002

Acceptance criteria:
- `uv run pytest tests/cli/reflect/test_base_precedence.py -v` passes; the real-repository case is written so that it fails with the old fixed `integration` default (its docstring says so), and the recorded merge-base argument is the configured development branch, not a returned hash alone.
- Explicit-base and task-start precedence are shown with no roles file present, and the five existing tests other than `test_merge_base_fallback` are byte-unchanged.
- The module's new fakes are local to `test_base_precedence.py`: `git diff --stat` shows no change to `tests/cli/reflect/conftest.py`.
- Gate branch: when Task 4 recorded `not done`, this task changes no repository file and `./artifacts/owner-decisions.md` gets the line `not done: depends on Task 4`; otherwise the other criteria apply.

## Task 6: Replace the literal default in the agreement test

Depends on: Task 4

Edit `tests/core/test_default_branch_agreement.py`: drop the import of `_DEFAULT_BASE_BRANCH` (line 6) and set `dev = roles(ROOT, "development")["development"]` using `superclaude.cli.branch_roles.roles`. Assert that the `--base` value that the existing regex reads from `CLAUDE.md` (line 67, unchanged), the base named in `.github/PULL_REQUEST_TEMPLATE.md` (the existing regex) and `refs/heads/<dev>` in the `L2_PROTECTED` list of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` all equal `dev`. Add one behaviour check that `_development_branch(ROOT)` equals `dev`, through a strict fake of `config._git` that answers `--show-toplevel` with `ROOT`, never through the permissive `patch_git`. Edit no GitHub file and no hook.

Covers: REQ-1392002

Acceptance criteria:
- `uv run pytest tests/core/test_default_branch_agreement.py -v` passes on the current tree and no longer imports `_DEFAULT_BASE_BRANCH`.
- The test would fail if `roles.development` were renamed while `CLAUDE.md` line 67, the PR template or the hook list kept the old name (state this in the test docstring); `.github/` and the hook script are unchanged in `git diff --stat`.
- Gate branch: when Task 4 recorded `not done`, this task changes no repository file and `./artifacts/owner-decisions.md` gets the line `not done: depends on Task 4`; otherwise the other criteria apply.

## Task 7: Adapt the reflect smoke test to the role lookup

Depends on: Task 4

Gated by OD-1. Edit `tests/cli/reflect/test_cli_smoke.py` function `test_base_unresolved_message_is_actionable` (lines 248 to 294) only. First block: answer `--show-toplevel` with a `tmp_path` root that holds a roles file with `development = integration`, keep the assertion of exactly one merge-base call, change the total call count from 2 to 3 (`rev-parse HEAD`, `rev-parse --show-toplevel`, one merge-base), and assert that the merge-base branch argument equals the roles file's `development` value. Second block: give its fake the same roles root so that it still fails through the merge-base error (the message must still contain `pass --base` and `start_commit`) and not through a roles-file error. Change nothing else in the file.
Acceptance criteria:
- `uv run pytest tests/cli/reflect/test_cli_smoke.py -v` passes, and the diff of the file is limited to about 12 lines inside that one test.
- The first block asserts three git calls with one merge-base call whose branch argument is the configured development value; the second block fails by the merge-base error with a roles file present.
- Gate branch: when `./artifacts/owner-decisions.md` records yes for OD-1, the other criteria of this task apply; otherwise this task changes no repository file, `./artifacts/owner-decisions.md` gets the line `not done: OD-1 <answer or unanswered>`, and this bullet is the whole acceptance.

## Phase 5: Launch prompt and its pinned tests

## Task 8: Convert the two launch-prompt prohibitions to roles

Gated by OD-2 (Task 8 runs on yes only and records `not done` on split). Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` lines 20 and 55 only. Line 20 becomes "Never merge anything, and never push to the default branch or to a development, staging or release branch." and its opening "Never merge anything" stays byte-exact (it is pinned by `tests/skills/test_issue_protocol.py` line 434 and `tests/skills/test_issue_orca_worktree.py` line 1211). Line 55 becomes "6. Push the current feature branch with `git push origin <branch>`, never to the default branch or to a development, staging or release branch, and never with `--force` or `--force-with-lease`." Keep every other line, including the ask, completion-call and secrets rules. Update `PUSH_STEP` in `tests/skills/test_launch_prompt_handoff.py` (lines 69 to 72) to the new line 55 text and change nothing else in that file. The new lines grant nothing: they are the old prohibition expressed with roles plus "the default branch" for repositories that have no roles file.

Acceptance criteria:
- The diff of `launch-prompt.md` is exactly lines 20 and 55; merge, force-push and `--force-with-lease` bans are all still present, and no sentence authorizes a push that the old text did not.
- `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_orca_worktree.py -v` passes, in particular `test_c9_push_step_forbids_force` and the check that reads "Never merge anything"; `tests/issue_pipeline/test_brief.py` is untouched and still passes.
- Gate branch: when `./artifacts/owner-decisions.md` records yes for OD-2, the other criteria of this task apply; otherwise this task changes no repository file, `./artifacts/owner-decisions.md` gets the line `not done: OD-2 <answer or unanswered>`, and this bullet is the whole acceptance.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:20

## Task 9: Refresh the two exact-text pins of the launch prompt

Depends on: Task 8

Covers: REQ-1392005

Gated by OD-2 (yes only). Edit two test files outside the issue's allowed list, only after the owner's yes. In `tests/skills/test_issue_protocol.py` (the `templates/launch-prompt.md` whole-file entry at lines 2609 to 2624) replace the digest by the sha256 of the new `launch-prompt.md` (`sha256sum` of the file after Task 8) and add one comment line in the existing style: "Issue 1392 replaced typed branch names in lines 20 and 55 with roles; the card-moving text is unchanged. The previous digest was 05140e0297f7d9c1703d0061990be697a33e70cbce44604c65fe952de13bf4b6." In `tests/skills/test_worker_contract.py` replace only the key string at line 4606 (the old line 55 text) by the new line 55 text; keep its classification and reason. Change nothing else in either file.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -v` passes, including `test_stage_text_is_unchanged` for the launch prompt, the write-verb classification and its stale-entry check.
- The diff of the two files is about 6 changed lines in total; the digest equals `sha256sum` of the committed `launch-prompt.md`, and both pin updates are the only changes needed to make those tests fail-free after the wording change.
- Gate branch: when `./artifacts/owner-decisions.md` records yes for OD-2, the other criteria of this task apply; otherwise this task changes no repository file, `./artifacts/owner-decisions.md` gets the line `not done: OD-2 <answer or unanswered>`, and this bullet is the whole acceptance.

## Phase 6: Typed-name scan

## Task 10: Add the installed-text scan and its rejection tests

Depends on: Task 9

Covers: REQ-1392001, REQ-1392004

The scan passes on the real tree only after Tasks 1, 2 and 8 have converted the six typed lines (Task 9 follows Task 8). Create `tests/identity/test_no_typed_names.py` (the roots and allowlist are merged requirement R-12 of the source and the fixtures are merged requirement R-13). Names: `roles(_REPO, "development", "staging", "release")` values plus `main` and `master`, each passed through `re.escape`, longest first (requiring all three role keys makes an emptied `[roles]` fail the test). Three hit forms and no others: a name alone in single backticks; `origin/` or `refs/heads/` immediately followed by a name (the character before must not be a letter, digit, `_`, `.` or `-`); the operand of `--base` or `--base-branch` (space, tab or `=`, optional `origin/`). A name ends where `(?![A-Za-z0-9_/-])(?!\.[A-Za-z0-9_/-])` holds, so `..` and a sentence-ending dot end a name while `/`, `-`, `_` and `.v2` continue it. Scan roots under `src/superclaude/`: `commands`, `skills`, `agents`, `core`, `hooks`, `templates`, `modes`, `rules`, `output-styles`, and `cli/issue_pipeline/templates`; skip files that do not decode as UTF-8. Do not scan root `CLAUDE.md`, `docs/`, `README*`, `KNOWLEDGE.md`, `.github/`, `tests/`, `.dev/`, `.claude/` or `plugins/`. Allowlist: `ALLOWED`, a dict of exact repository-relative paths to a one-line reason, 11 rows and nothing broader: the five `_FLOORS` imported from `tests/identity/test_github_files_and_floors.py` (not copied), `skills/sc-auggie-review-protocol/evals/evals.json`, `commands/validate-tests.md`, `skills/sc-validate-tests-protocol/SKILL.md`, `skills/sc-closeout-protocol/PROVENANCE.md`, `skills/sc-release-pipeline-protocol/SKILL.md`, `skills/sc-release-testing-protocol/SKILL.md` (all under `src/superclaude/`). No count, no baseline file, no stale-row check, no docs scan. Helpers `_names(root)`, `_pattern(names)`, `_files(root)` and `_hits(root)` take a root so tests can aim them at `tmp_path`. Tests: the real tree (`_hits(_REPO) == []`); one rejection test per form that writes the text into a new file under `tmp_path`, naming file and line; 14 positive fixtures (`` `integration` ``, `` `main` ``, `origin/integration...HEAD`, `origin/master..HEAD`, `origin/master.`, `origin/team/trunk.v2`, `refs/heads/master`, `refs/remotes/origin/master`, `--base master`, `--base=main`, `--base-branch staging`, `--base-branch=origin/staging`, `--base` tab `master`, `--base-branch origin/team/trunk.v2`) and 16 negative fixtures (`origin/master/topic`, `origin/master.v2`, `origin/master-x`, `origin/master_x`, `origin/master1`, `origin/maintenance`, `origin/team/trunk.v3`, `origin/team/trunkXv2`, `origin/<development-branch>`, `myorigin/master`, `x-origin/master`, `` `master.v2` ``, `--base master/topic`, `--base=master.v2`, `--base <development-branch>`, and the prose "integration tests; main task; the staging branch"), with `team/trunk.v2` injected as a configured name for the boundary cases; the same text in an allowlisted path is not reported, in its sibling file it is reported, and in `docs/`, `README.md`, `KNOWLEDGE.md` and root `CLAUDE.md` it is not scanned. If the real-tree test fails on text outside the allowed files, stop and report; add no baseline and no broad exception.

Acceptance criteria:
- `uv run pytest tests/identity/test_no_typed_names.py -v` passes on the real tree (the 6 converted lines of Tasks 1, 2 and 8 leave only hits inside the 11 allowlisted files) and the rejection tests prove that a typed name added in a new non-allowlisted file is reported with its path and line.
- The file contains no counting of hits, no baseline file, no check that an allowlisted path still has a hit and no scan of `docs/`; unquoted prose such as "never on master or main" is not matched (the stated limit).
- `uv run pytest tests/identity -v` still passes (the existing roles, floors and staging-parity tests in `tests/identity/` are unchanged and keep working).
- Gate branch: when Task 9 recorded `not done`, this task changes no repository file and `./artifacts/owner-decisions.md` gets the line `not done: depends on Task 9`; otherwise the other criteria apply.

## Phase 7: Copies, notes and line budget

## Task 11: Mirror, sync and record the pull-request notes

Depends on: Task 3

Covers: REQ-1392006, REQ-1392007

Run this task last. Every task that recorded `not done` (for example OD-1 no, OD-2 split) is listed in the notes with its owner decision and the default applied, and the line measurement covers only the tasks that landed. This task covers merged requirements R-14 and R-15 of the source. Search `plugins/superclaude/` for a copy of each changed source file by basename (`merge-gate.md`, `auggie-review.md`, `impact.md`, `launch-prompt.md`) and mirror any real counterpart found (none was found at design time; create no missing counterpart). Run `make sync-dev` and then `make verify-sync`; do not stage anything under `.claude/`. Write `./artifacts/pr-notes.md` holding: the measured diff size from `git diff --numstat` excluding `.claude/` and `.dev/` (at most 300 added plus removed lines; if over, compress tests by parameterizing, never cut scope, then name the split needed); the changed-path list showing no `.github/` file, safety floor, `issue_watch/defaults.py`, evaluation fixture, worker contract or worker brief; the owner answers used (OD-1 to OD-4) and the defaults applied; and the stated limits for the pull request: the bare local development branch name can be stale as it is today; projects without a roles file now get `base-unresolved:` on the default path; unquoted prose such as "never on master or main" is not detected; the docs `docs/testing/master-51f0c9a1/user/D09-reflect.md` (lines 45, 593, 596) and `docs/guides/reflect-cli-tools-guide.md` (line 127) still quote the old default and its error, for a follow-up issue; `GIT_DIR` set without `GIT_WORK_TREE` fails closed; an invalid `staging` or `release` value also blocks the default path; and that the worker-brief conversion remains incomplete under OD-4, so the pull request says `Refs` unless every acceptance criterion is delivered.

Acceptance criteria:
- `make sync-dev` and `make verify-sync` both exit 0, and `git diff --cached --name-only` (after the executor's staging) lists no path under `.claude/` and no file outside the constraint list other than paths under `.dev/tasks/`.
- The regression gate of the issue passes: `uv run pytest tests/core/test_default_branch_agreement.py tests/cli/reflect/test_base_precedence.py tests/skills/test_launch_prompt_handoff.py tests/identity tests/skills/test_coordinator_protocol.py`, plus any of `tests/cli/reflect/test_cli_smoke.py`, `tests/skills/test_issue_protocol.py` and `tests/skills/test_worker_contract.py` whose task landed, `make lint`, `git diff --check`, and `make test` all pass, or every `make test` failure also fails on a clean copy of `origin/integration` and is named in `./artifacts/pr-notes.md`.
- `./artifacts/pr-notes.md` exists with the measured numstat totals, the changed-path list, the OD answers and defaults, and every stated limit named above; no plugin counterpart was found or each one found is mirrored.
- The changed-path list shows the work independent of the GitHub-file and safety-floor slices and nothing that creates or depends on a staging branch.
