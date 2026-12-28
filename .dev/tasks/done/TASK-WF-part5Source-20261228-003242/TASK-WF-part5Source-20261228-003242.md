---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part5Source-20261228-003242
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Issue 1774 part 5: low findings in the review scripts and one reference file

Source: ./source.md
Goal: The five review scripts never guess the target repository, the merge probe compares against the real base tip, a retried thread answer is not posted twice, and the diagnosis reference cites sections by name.

## Constraints

- One pull request, against `integration` in `IronbellyOrg/IronClaude`. It is the last part, so it may say it fixes issue 1774, on one line only. A person does the merge; no follow-up issues or sub-issues.
- No guard or check is weakened. Every new rule only refuses or skips more than today, except the probe's full fetch form, which lets it go on in a clone whose fetch rule omits the base branch (R2:F2).
- Edit under `src/superclaude/` and `tests/` only, plus `docs/testing/release/a6-baseline.md` (F1), never under `.claude/`. Code, tests and skill text change fewer than 1,500 lines.
- Tests use a stub `gh` and a temporary repository, never reach GitHub and need no Linux-only path.
- Checks: `uv run pytest tests/pr_submit -q` plus the other test files a task names, `make lint`, `make sync-dev && make verify-sync`, `scripts/ruff.sh format --check src/ tests/`. The whole test suite is not run locally.
- The pull request body lists C-0834, C-0831, C-0832, C-0833 and C-0943 with outcome and commit, holds one list of all 39 C-numbers across the five pull requests with one outcome each (a fixed one with its commit), one line saying `tests/pr_submit/test_cosmos_poll.py` changes because it fakes the thread query the reply script reads, and one line for any file outside `src/superclaude/` and `tests/`.
- Before the pull request is opened, the staged files are those of the three tasks and `.dev/tasks/`, or the body explains the extra file. Its address starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
- Known notes for the body: `--repo` with no value still ends without a message in three scripts; `refs/severity-routing.md` and `refs/finding-verify.md` still cite line numbers; the Wave 0 plan gate and evidence range check bullets of `SKILL.md`, the `--base <baseRefName>` probe command of `refs/conflict-mechanical.md` and the `git diff` command of `refs/conflict-intent.md` still paste the base branch name into a command, unchanged (S1); `SKILL.md` lines 359 and 382 pass the base branch name to the impact skill, unchanged (Z2).

## Phase 1: The five review scripts

## Task 1: Require an explicit or origin repository in the five review scripts (C-0834, C-0831)

In `src/superclaude/skills/sc-pr-submit-protocol/scripts/`, remove the `gh repo view` fallback line from `poll-augment-review.sh`, `poll-ci-checks.sh`, `reply-resolve-thread.sh`, `retrigger-review.sh` and `set-draft-state.sh`, and correct their comments that describe it. After `--repo` or the origin URL is read, accept the value only when it matches `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$` and neither part is `.` or `..`; anything else exits 2 with a message asking for `--repo <owner/repo>`, before any `gh` call. In `poll-ci-checks.sh`, a `--pr` that is given must be a positive integer, and a `--pr` with no value after it exits 2 with a message (today `shift 2` ends the script with no message); `--evidence-sha` without `--pr` keeps working. Change the Wave 0 bullet of `SKILL.md` so that an origin with no URL halts, with no `gh repo view --json nameWithOwner` fallback. Update the quoted line in `tests/skills/test_worker_contract.py`, the tests in `tests/pr_submit/test_static_grep.py` that require the fallback (keep their checks that every `gh` call is pinned to the repository and that the origin URL forms parse; the guard's `gh repo view` exemption now requires a repository argument, so a bare `gh repo view` fails it), and any sentence of `refs/ci-poll.md` that describes the fallback. In `tests/pr_submit/test_conflict_e2e.py`, `check_evidence` passes a made-up `owner/name` to `poll-ci-checks.sh` instead of the local folder path, and the allowed `gh api` prefix of `assert_no_retrigger_call` follows it; the merge probe keeps its folder identity. In `docs/testing/release/a6-baseline.md`, give the `poll-ci-checks.sh` entry its new line number and say that `gh repo view` is scoped only with a repository argument (F1).

Acceptance criteria:
- With no origin remote and a stub `gh` that records calls, each of the five scripts exits 2, names `--repo`, and records no call. This test fails before the change.
- A `--repo` or origin value that is not `owner/name` (an absolute folder path, and `../widgets` from an origin of `../widgets.git`) exits 2 the same way in each script.
- A bare `gh repo view` in a skill script or text fails `tests/pr_submit/test_static_grep.py`, and `gh repo view "$REPO"` passes it.
- `poll-ci-checks.sh` exits 2 with a message for `--pr None`, `--pr 0` and a `--pr` with no value (fails before the change); `--evidence-sha` without `--pr` still prints its evidence line.
- No script and no line of `SKILL.md` or `refs/ci-poll.md` offers a `gh repo view` fallback for the repository name.
- Callers keep working: `tests/pr_submit/` (with `test_codex_reviews.py`, `test_conflict_sync_protocol.py`, `test_cosmos_poll.py`, `test_set_draft_state.py`, `test_conflict_e2e.py`), `tests/skills/test_worker_contract.py` and `tests/skills/test_release_testing_baselines.py` (F1) pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:36

## Phase 2: Base tip and repeated answers

## Task 2: Fetch the real base tip and never post a reply twice (C-0832, C-0833)

Depends on: Task 1

In `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh`, fetch `+refs/heads/${BASE}:refs/remotes/origin/${BASE}` in place of `$BASE`, with braces, because zsh reads `$BASE:r` as a modifier (Z1); the branch name checks before it stay. Step 10(c) of `refs/conflict-mechanical.md` and the "Choose the validation mode" paragraph of `SKILL.md` fetch with the same form (R2:F2). Neither pastes the base branch name into a command, because git allows names that a shell would run: each shell call that uses the name first runs, in that same call, `REPO="$(git remote get-url origin | sed -E 's#^ssh://[^/]+/##; s#^git@[^:]+:##; s#^https?://[^/]+/##; s#\.git$##')"` (the Wave 0 bullet's command, without its `gh repo view` fallback; N1), followed by `BASE="$(gh pr view <N> --repo "${REPO:?}" --json baseRefName -q .baseRefName)"` (N1) and then uses only the quoted variable, as `"+refs/heads/${BASE}:refs/remotes/origin/${BASE}"` and `"origin/${BASE}"`, also in the paragraph's `rev-parse`, `cat-file`, `ls-tree` and `show` commands. A failed or empty read stops the step: `sync_base_moved` in step 10(c), and in validation `failed` with `declaration_unreadable`, nothing pushed. The commands stay written as `git ...`, so the `--worktree` rule still applies, and the pins in `tests/pr_submit/test_static_grep.py` and `test_conflict_sync_protocol.py` follow (S1). In the latter, `test_allowed_tools_cover_every_program` judges a fenced line that starts `NAME="$(` by the program inside the assignment, with `ALLOWED_PROGRAMS` unchanged (R1). In `scripts/reply-resolve-thread.sh`, add to the existing thread query an aliased field for the last 20 comments of each thread (`body`, `viewerDidAuthor`). A response without that field, or with a wrong type in it, fails closed like the other missing fields. When the thread is open and one of those comments is the caller's and equals the body file's text, with trailing whitespace removed from both, do not post: then resolve, or with `--no-resolve` exit 0. Comment bodies are text written by other people, so the script compares them only inside `jq`, with the body file read by `--rawfile`: no comment body reaches a shell variable, argument or evaluation (S2). A resolved thread keeps today's skip, and the thread identity checks stay. Update the thread query stubs in `tests/pr_submit/test_codex_reviews.py` and `tests/pr_submit/test_cosmos_poll.py`, and any other test stub that answers this query, and describe the skip in `refs/thread-reply.md`. Known note: a matching reply older than the last 20 comments is not seen.

Acceptance criteria:
- In a clone whose fetch rule does not cover the base branch, the probe reports against the new base tip; this test in `tests/pr_submit/test_conflict_scripts.py` fails before the change.
- Step 10(c) of `refs/conflict-mechanical.md` and the "Choose the validation mode" paragraph of `SKILL.md` paste no `<base>` into a shell command: in each shell call that reads `BASE` they first set `REPO` from the origin remote with the Wave 0 bullet's `sed` command, without a `gh repo view` fallback, and then read `BASE` with `gh pr view <N> --repo "${REPO:?}"` (N1), use `"+refs/heads/${BASE}:refs/remotes/origin/${BASE}"` and `"origin/${BASE}"`, and name the stop for a failed or empty read; a test in `tests/pr_submit/test_static_grep.py` pins this and fails before the change (R2:F2, S1).
- A retry after a failed resolve posts no second reply and resolves the thread; this test in `tests/pr_submit/test_cosmos_poll.py` fails before the change.
- A comment with the same text by another author, or a different text by the caller, does not stop the post.
- A response without the new field exits non-zero and posts nothing.
- `tests/pr_submit/test_codex_reviews.py`, `test_cosmos_poll.py`, `test_conflict_scripts.py`, `test_worktree_scripts.py`, `test_conflict_sync_protocol.py`, `test_worktree_protocol.py`, `test_static_grep.py` and `tests/skills/test_worker_contract.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh:131

## Phase 3: Citations and the closing list

## Task 3: Replace the line-number citations and record every finding's outcome (C-0943)

Depends on: Task 2

In `src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md`, replace every citation by line number (six citations in five places: the flag list, the `--type` detection, the escalation decision, the `--depth quick --fix` conflict, and the two of the remediation handoff) with the section name in the troubleshoot skill files, using the installed path `~/.claude/skills/sc-troubleshoot-protocol/`. Write `./artifacts/t3-c-numbers.md`: all 39 C-numbers of `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-172334/TASK-WF-issueSummary-20261227-172334.md`, each with one outcome (fixed with its commit, not a defect with the line, or a known note), taken from the bodies of pull requests 2039, 2047, 2053 and 2061 of `IronbellyOrg/IronClaude`, their commits, and this plan; a finding this part fixes is written as fixed in the part 5 commit, which the pull request body names.

Acceptance criteria:
- `troubleshoot-dispatch.md` holds no line number citation, and every section name it cites exists in `src/superclaude/skills/sc-troubleshoot-protocol/`.
- `./artifacts/t3-c-numbers.md` lists 39 distinct C-numbers with one outcome each, and each fixed finding of parts 1 to 4 has a commit id that exists on the branch.
- No tracked file is removed, moved or merged by this part; if one is, the artifact records the reference search run before the change.
- `tests/commands/test_impact_command.py`, `tests/unit/test_cli_install.py` and `tests/pr_submit/` pass, and `make lint`, `make sync-dev && make verify-sync` and the format check pass.
