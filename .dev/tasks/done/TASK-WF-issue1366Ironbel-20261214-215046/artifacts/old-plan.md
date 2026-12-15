---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1366Ironbel-20261214-214610
version: "1"
priority: Medium
created_date: "2026-12-14"
---

# Add a --worktree option to /sc:pr-submit (issue 1366)

Source: ./source.md
Goal: A coordinator can run `/sc:pr-submit --monitor 3 --pr <N> --worktree <path>` from its own checkout for a branch that is checked out only in another worktree of the same repository. Every git step of the run acts on that folder, and the head binding still halts with `pr_head_mismatch` when that folder's branch or commit differs from the pull request head. Standing order O3 in the worker contract names the new option.

## Constraints

- Allowed files only: `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/**`, `src/superclaude/pr_submit/**`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/pr_submit/**`, `tests/skills/test_worker_contract.py`. No `plugins/superclaude/` copy of any of these exists, so there is nothing to mirror. Keep the whole diff under 800 changed lines.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` or `src/superclaude/pr_submit/merge_guard.py`: the open work for issue 1047 (branch `ironbelly/issue-1047-guard`) changes both. If a change to either seems unavoidable, stop and report it instead of editing.
- Never relax the head binding: `pr_head_ok`, `pr_branch_ok`, the Wave 0 head binding and the Wave 6 pre-push head guard keep their rules; only the folder they read changes.
- A supervised worker's brief keeps "Outward actions: none" and `/sc:pr-submit` stays off workers; only the coordinator's O3 wording changes.
- The core files `src/superclaude/pr_submit/fsm.py` and the refs in the core-pure set of `tests/pr_submit/test_static_grep.py` must hold no `git` or `gh` token, in code or docstrings.
- Existing byte-exact pins in `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` must keep passing: add text, do not reword the pinned sentences. The one other change allowed in `tests/skills/test_worker_contract.py` besides Task 7's O3 row is re-keying a whole-line `WRITE_VERB_CLASSIFICATION` entry for a line this plan edits.
- Run and edit everything from this worktree. Do not stage anything under `.claude/` or `.dev/issues/`.

## Phase 1: Deterministic same-repository check

## Task 1: Add worktree_same_repo to the pure core and test the head binding against a named folder

Add `worktree_same_repo(target_common_dir, current_common_dir)` to `src/superclaude/pr_submit/fsm.py`, directly after `pr_head_ok` (line 661). Both arguments are the absolute path of the repository's shared data folder that the SKILL prints for the named folder and for the current folder. Return true only when both are non-empty absolute strings that are equal after `posixpath.normpath` (add `import posixpath` to the imports of `fsm.py`, which has no path import today); return false for `None`, an empty string, `"null"` or a relative path. It is a pure string check like `pr_head_ok`: write no `git` or `gh` word in the code or the docstring (use "the repository's shared data folder"). Also give `build_arg_parser` a `--worktree` option (default `None`), `SkillArgs` a `worktree: str | None = None` field and `parse_args` its return value `worktree=ns.worktree`, and add a parse case to the new test file (default `None`, `--worktree /x` gives `"/x"`). Do not export `worktree_same_repo` from `src/superclaude/pr_submit/__init__.py` (`pr_head_ok` is not exported either; the SKILL imports from `superclaude.pr_submit.fsm`).

Create `tests/pr_submit/test_worktree_binding.py`. Reuse `make_repos` and `Repos` from `tests/pr_submit/test_conflict_scripts.py`. Cases: pure `worktree_same_repo` truth table (equal, trailing slash, different folders, relative, empty, `None`, `"null"`); a real-version-control case where the coordinator checkout `repos.work` is switched to a branch named `coordinator` and a commit is made and pushed on `pr` first (`make_repos` pushes only `main`, and `pr` starts at the same commit as the coordinator branch) and a linked worktree is added for `pr`: reading the branch and commit of the current folder and feeding `pr_head_ok` gives False (this is the failing-without-the-change case: `pr_head_mismatch`), reading them with `-C <worktree>` gives True for the published head; a commit made in the linked worktree and not published makes `pr_head_ok` False again (commit differs); `worktree_same_repo` is True for the linked worktree and False for the common folder of a second, unrelated repository.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_worktree_binding.py -q` passes, and the head-binding case fails when the reads use the current folder instead of the named one. Without the change the file fails first at the import of `worktree_same_repo`, so the proof that the binding reads the named folder is that case plus Task 6's `$WT` bullet pin and Task 2's script tests.
- `tests/pr_submit/test_static_grep.py::test_tn50_core_pure_no_gh_git_tokens` still passes with the edited `fsm.py`.
- The existing callers of `pr_head_ok` keep passing unchanged: `tests/pr_submit/test_pre_pr_checks.py` (head-binding tests) and `tests/pr_submit/test_conflict_e2e.py` (`head_check`, `pre_push_guard`).
- `pr_head_ok` and `pr_branch_ok` are not edited.

## Phase 2: Scripts that act on a named folder

## Task 2: Give the three git-heavy scripts a --worktree option

Add `--worktree <path>` to `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh`, `scripts/finish-merge.sh` and `scripts/collect-conflict-evidence.sh`, and add it to each script's header `Usage` comment, writing "linked worktree" in every comment and message and never `git worktree` or `git rebase`. In `probe-merge.sh` parse it in the Step 1 argument loop and, right after the loop, `cd -- "$WORKTREE" || fail usage "cannot enter ..."` (the probe has no relative path arguments). In `finish-merge.sh` and `collect-conflict-evidence.sh` parse it in the Step 0 loop and compute the existing `TOPLEVEL` from `git -C "${WORKTREE:-.}" rev-parse --show-toplevel`; their `--manifest`, `--message-file` and `--out` paths are already made absolute against the caller's directory before the `cd`, so they keep working from another folder. Record in the loop whether `--worktree` was passed; when it was, a value that is missing, empty or not a directory fails with the script's own `usage` reason (an empty value never falls back to the current folder; the `"${WORKTREE:-.}"` default applies only when the option was not passed) (`PROBE_FAIL usage`, `FINISH_FAIL usage`, `EVIDENCE_FAIL usage`). The five other scripts (`poll-augment-review.sh`, `poll-ci-checks.sh`, `reply-resolve-thread.sh`, `retrigger-review.sh`, `set-draft-state.sh`) only read `git remote get-url origin` for the `$REPO` fallback, which is the same remote in every worktree of one repository, and every `gh` call they make is pinned to that repository, so they stay unchanged: this departs from the spec's "every script start" on purpose. Two ref lines start such a script without `--repo` (`refs/review-retrigger.md` line 51 and `refs/augment-poll.md` line 126): add `--repo "$REPO"` there, so the fallback never runs.

Create `tests/pr_submit/test_worktree_scripts.py` with the `make_repos` fixture, set up as in Task 1: the coordinator checkout on branch `coordinator`, a pushed commit on `pr`, a linked worktree on `pr`. The shared helpers and `run_finish` hardcode `repos.work` and its `.git`, so start each conflicted merge inside the linked worktree and write this file's own helpers (`MERGE_HEAD` path, head read, tmp-folder check) against the linked worktree; do not edit the shared ones. Cases: the full probe run from the coordinator checkout with `--worktree <linked>` reports the linked worktree's `head_sha`, not the coordinator's; `probe-merge.sh --ops-only` (it prints only `ok`, `mode`, `foreign_op` and `merge_head`, never `head_sha`) with a merge started in the linked worktree reports its `merge_head` and a `foreign_op` with `--worktree` and `null` for both without it; a merge with a conflict started in the linked worktree makes `collect-conflict-evidence.sh` from the coordinator checkout fail with `EVIDENCE_FAIL foreign_merge` without `--worktree` and succeed with it; `finish-merge.sh --precheck --base-sha <the linked worktree's MERGE_HEAD>` from the coordinator checkout fails with `FINISH_FAIL no_merge_head` without `--worktree` and prints `{"precheck":"ok"}` with it (precheck allows unresolved paths, so `FINISH_FAIL unmerged` is not tested); a bad `--worktree` value, an empty one included, gives each script's `usage` failure.

Acceptance criteria:
- The new tests pass and each fails if the script ignores `--worktree`.
- Running each script without `--worktree` behaves as before: `tests/pr_submit/test_conflict_scripts.py` and `tests/pr_submit/test_conflict_e2e.py` (they import `PROBE`, `FINISH`, `EVIDENCE` and `make_repos`) pass unchanged.
- The `Usage` header of each of the three scripts names `--worktree`.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` and `src/superclaude/pr_submit/merge_guard.py` are not touched.

## Phase 3: Command and protocol text

## Task 3: Document --worktree in the command file

Edit `src/superclaude/commands/pr-submit.md`: add `[--worktree <path>]` to the `argument-hint` (keep `[--frozen-head]` in it), add a `| `--worktree <path>` | current folder | ... |` row to the Options table, add `--worktree` to the Activation list of context passed to the protocol, and extend the first `**STOP**` paragraph of Required Input with the new halt (`worktree_invalid`: the path is not a worktree of the same repository). The option text says: the whole run (every git step, the validation commands, the plan gate and the script starts) acts on that folder; the head binding compares that folder's branch and commit with the pull request head and still halts with `pr_head_mismatch`; the run log and the output directory stay in the folder the command was started from; the option is for a coordinator running for a branch checked out elsewhere; type it again with `--resume`. Add one usage example line with `--pr <N> --worktree <path>`. Under `**Will Not:**` add that a run with `--worktree` never runs a git, make or uv command in any other folder.

Acceptance criteria:
- `tests/pr_submit/test_static_grep.py::test_frozen_head_is_named_in_command_skill_and_state_machine_ref` and `::test_skill_binds_checkout_and_push_target_to_pr_head` still pass (they read the hint, an Options row, the Activation list and the `**Will Not:**` line of this file).
- The hint, an Options row, the Activation list and the `**Will Not:**` line each contain `--worktree`.

## Task 4: Add the Worktree binding rules to the protocol skill

Depends on: Task 1, Task 2

Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (add text; keep every sentence pinned by `tests/pr_submit/test_static_grep.py`). Add a `--worktree <path>` row to the Required Input table. Add a new section `## Worktree binding (--worktree <path>)` after Required Input and before the Output Contract, holding: the resolution (before Wave 0: `WT` = `git -C <path> rev-parse --show-toplevel`; read `git -C "$WT" rev-parse --path-format=absolute --git-common-dir` and the same read for the current folder; require `superclaude.pr_submit.fsm.worktree_same_repo(target, current)`; a failed read or a False result halts `terminal_halted` with reason `worktree_invalid`, nothing created or touched; without the option `WT` is the current folder and nothing below changes); the rule that every `git <args>` written in this skill or its refs runs as `git -C "$WT" <args>`, every `make <target>` as `make -C "$WT" <target>`, every `uv` call as `uv --directory "$WT" run ...`, `uv --directory "$WT" lock` or `uv --directory "$WT" lock --check`, the plan gate as `remediate.py gate --root "$WT" ...`, and each start of `scripts/probe-merge.sh`, `scripts/finish-merge.sh` and the evidence script carries `--worktree "$WT"` (SKILL.md says "the evidence script" and never writes its file name: `tests/pr_submit/test_conflict_sync_protocol.py` lines 567 to 580 allow the name only in `refs/conflict-intent.md` and the script itself); the head binding reads `git -C "$WT" branch --show-current` and `git -C "$WT" rev-parse HEAD` and keeps `pr_head_ok` and `reason pr_head_mismatch` (its HALT message names `$WT` where it names the checkout), and the Wave 0 head-binding bullet of SKILL.md gets one added clause that gives the same two reads with `$WT` (add only; no existing token of that bullet is replaced, see the pins at `tests/pr_submit/test_static_grep.py` lines 639 to 653); the Wave 6 pre-push guard, fix commit, the Wave 6 push and the `OPERATOR_PENDING` snapshot use the same folder, and the existing `OPERATOR_PENDING` rule is the only refusal for another session's uncommitted changes (no new rule); edits to files go to absolute paths under `$WT`; the run log, `--output-dir`, conflict evidence and message files stay in the folder the command was started from and never inside `$WT`; `/sc:troubleshoot-protocol` seeds name `$WT` as the working folder; the two `/sc:impact-protocol` context calls (Wave 3 and VG-1) are skipped under `--worktree` and recorded as `graph:absent` because that command has no folder option; type `--worktree` again with `--resume`. The launch rule and the `uv` rule are prose in this section only: no fenced command and no pinned line of SKILL.md is rewritten (the `--conflict-max-tier` row, line 240, stays as written), and no `~/.claude` path goes into a fenced line. The `uv` rule does not cover the Python calls into `superclaude.pr_submit` (`worktree_same_repo`, `pr_head_ok`, `lock_trust_findings`): `$WT` is validated first, and those calls run from the invoking folder with the installed interpreter (not through `uv`), never under `uv --directory "$WT"`. Add a `worktree_invalid` row to the Error Handling table and a Will Not Do bullet that a run with `--worktree` never runs git, make or uv in another folder or writes a run file inside `$WT`. In `tests/skills/test_worker_contract.py`, re-key the `WRITE_VERB_CLASSIFICATION` entry of the Wave 0 head-binding bullet (keyed by the whole line) to the new bullet text, with category `never-worker` and the same reason. Write no new line in a skill, command, agent or script file that contains a write verb of `WRITE_VERB_RE` (git add, commit, push, merge, stash, update-ref, worktree add or remove, with or without `-C <path>`; gh pr; gh api); where one is unavoidable, add a `never-worker` entry for it.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_static_grep.py tests/pr_submit/test_conflict_sync_protocol.py tests/pr_submit/test_merge_guard_protocol.py tests/skills/test_worker_contract.py -q` passes (they pin SKILL.md text and the Wave 0, Wave 6 and Wave 8 sentences).
- The section names every command class above, the reason `worktree_invalid` and the unchanged reason `pr_head_mismatch`.
- No `plugins/superclaude/` file is needed; `refs/merge-guard.md` is not edited.

## Task 5: Mark the conflict refs as running in the bound folder

Depends on: Task 2, Task 4

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md` (21 lines that run git, and the three script starts at lines 27, 86 and 112) and `refs/conflict-intent.md` (five git lines and the evidence script start at line 19). Add one blockquote preamble at the top of each: under `--worktree` every command below runs in `$WT` (`git -C "$WT" <args>`, `make -C "$WT"`, `uv --directory "$WT" <subcommand>` for `uv run`, `uv lock` and `uv lock --check`), and `--worktree "$WT"` is appended to each start of `scripts/probe-merge.sh` and `scripts/finish-merge.sh` in `conflict-mechanical.md` (its preamble names only these two and says "the evidence script" for the third) and to the start of `scripts/collect-conflict-evidence.sh` in `conflict-intent.md` (the only ref that may name that file), as the `## Worktree binding` section of SKILL.md says. The preambles say "linked worktree" and never `git worktree` or `git rebase` (`tests/pr_submit/test_conflict_sync_protocol.py` lines 629 to 695 forbid both in the two refs and the three scripts). Do not reword the fenced commands themselves, add no fenced line to either ref and put no `~/.claude` path in a fenced line. The other refs (`augment-poll.md`, `ci-poll.md`, `detection-contract.md`, `finding-verify.md`) only mention `git remote get-url origin` for the `$REPO` lookup and need no preamble (`augment-poll.md` gets only the `--repo "$REPO"` edit of Task 2).

Acceptance criteria:
- Both refs open with the preamble, naming the three command classes; the one in `conflict-mechanical.md` names `probe-merge.sh` and `finish-merge.sh`, the one in `conflict-intent.md` names the evidence script.
- `uv run pytest tests/pr_submit/test_conflict_sync_protocol.py tests/pr_submit/test_conflicts_core.py tests/pr_submit/test_static_grep.py -q` passes (core-pure refs stay free of `git` and `gh` tokens; these two refs are not in that set).

## Phase 4: Worker contract and pins

## Task 6: Pin the protocol text with a static test

Depends on: Task 3, Task 4, Task 5

Create `tests/pr_submit/test_worktree_protocol.py`, in the style of `tests/pr_submit/test_static_grep.py`. It asserts: the command file has `[--worktree <path>]` in the hint and a `| `--worktree` row, the Activation list and `**Will Not:**` line name it; SKILL.md has the Required Input row, the `## Worktree binding` section with the tokens `worktree_same_repo`, `worktree_invalid`, `git -C "$WT"`, `make -C "$WT"`, `uv --directory "$WT"`, `uv --directory "$WT" lock`, `--root "$WT"`, `--worktree "$WT"`, `pr_head_ok`, `pr_head_mismatch`, the `OPERATOR_PENDING` sentence and the Error Handling row; `$WT` appears in the Wave 0 head-binding bullet next to `git -C "$WT" branch --show-current`; the preamble opens both conflict refs, the one in `conflict-mechanical.md` naming `probe-merge.sh` and `finish-merge.sh` only; every `scripts/probe-merge.sh` and `finish-merge.sh` start in the protocol text, and the evidence-script start in `refs/conflict-intent.md`, sits under a preamble or the binding section that names `--worktree "$WT"`; the three scripts' `Usage` headers name `--worktree`; every fenced line in the two refs that starts with `git ` comes after the preamble (so no git line precedes the binding).

Acceptance criteria:
- `uv run pytest tests/pr_submit -q` passes, including the new file, and the new file fails if the section, a preamble or a script's Usage line is removed.
- The test file adds fewer than 150 lines.

## Task 7: Reword standing order O3 in the worker contract

Edit `src/superclaude/core/WORKER-CONTRACT.md` line 324 (O3) so the coordinator "commits the worker's staged files, pushes normally and opens the pull request through `/sc:pr-submit --monitor 3 --worktree <the worker's worktree>`, run only after the worker has sent `worker_done`; never a force push, and a merge only under standing order O5". Keep the phrases pinned by the O3 row of `tests/skills/test_worker_contract.py` (lines 5093 to 5102): "commits the worker's staged files, pushes normally and opens the pull request", "when the owner approved a pull request and a worker's launch guard blocks the commit, the push or the pr-submit run" and "never a force push, and a merge only under standing order O5". Add the two new phrases ("--worktree <the worker's worktree>" and "after the worker has sent `worker_done`", the backticks included) to that row's required tuple in `tests/skills/test_worker_contract.py`, written character for character as they stand in the contract text. Do not change the worker brief lines ("Outward actions: none", WC-9, the Never-as-worker list at line 24) or lines 313 and 314. Run `make sync-dev` afterwards; it writes gitignored copies under `.claude/` that are never staged. Report, without editing, the dependents outside the allowed files that quote O3: `src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md` (line 5) and `docs/designs/issue-watcher-chain-map.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the extended O3 row, and that row fails against the old O3 text.
- `grep -n 'Outward actions: none' src/superclaude/core/WORKER-CONTRACT.md` still shows the worker brief line, unchanged.
- The issue's first Done-when item (a live `--pr <N> --worktree <path>` run from another checkout, with its run log under `.dev/pr-monitor/`) cannot run before merge and install: the pull request body says it stays pending, and after merge and install the coordinator runs it and records the result and the run-log path.
- After the last edit of any skill, command or contract file, `make sync-dev` is run again, and then `make lint`, `make test` and `make verify-sync` pass, and `git diff --cached --name-only` lists no `.claude/` or `.dev/issues/` path.
- `git diff --stat "$(git merge-base origin/integration HEAD)" -- . ':(exclude).dev/tasks'` lists only the allowed files and totals under 800 changed lines (`.dev/tasks/` is always staged and is left out of the count).
