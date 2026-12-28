---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part6Source-20261228-022144
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Issue 1774 part 6: no pasted branch names in the pr-submit documents

Source: ./source.md
Goal: No shell command in the sc-pr-submit-protocol documents takes a branch name as pasted text.

## Constraints

- One pull request against `integration` in `IronbellyOrg/IronClaude`, the last part of issue 1774, named on one line only. A person merges; no follow-up issues or sub-issues.
- No script, Python, hook or settings change. Edit `src/superclaude/skills/sc-pr-submit-protocol/`, `src/superclaude/commands/pr-submit.md` (only where the widened scan finds something, C1) and `tests/` only, never `.claude/`. Fewer than 1,500 changed lines.
- No guard, check or halt is weakened; every existing failure reason stays. A test that pins old command text moves to the new text and asserts no less than before.
- The repository is public: no commit, test, comment or pull request text holds a working attack string.
- The rule: (C1) each new or changed command block, and each command this part moves, sets every value it uses in the same shell call (`REPO`, the base and head names, the protected names, and `WT` under `--worktree`), uses it only as `"${NAME:?}"`, which refuses an empty one, and chains its lines with `&&`. A failed or empty read stops the step.
- Repository name (D1): the new section of `SKILL.md` (Task 2) holds one "Repository lines" block: the `REPO="$(git remote get-url origin | sed -E '...')"` assignment that `SKILL.md` line 378 holds today, then `[[ "$REPO" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ && ! "/$REPO/" =~ /[.][.]?/ ]] || REPO=` (the scripts' pattern, `[.]` written for `\.`), so a bad value becomes empty. Every `REPO=` assignment in these documents, existing or new, inline or fenced, is both Repository lines (F1), kept on one physical line joined by `&&` (the allowed programs test reads a line's first word). Every command of the skill's documents and `commands/pr-submit.md` that passes the repository (`--repo`, an `<owner/repo>` placeholder, a `gh repo view` argument, a `repos/` path) uses `"${REPO:?}"` (`repos/${REPO:?}/`); the GraphQL `owner` and `repo` values are `"${REPO%%/*}"` and `"${REPO##*/}"` after `: "${REPO:?}"`. Each document holding such a command says that the same shell call starts with these lines, and that sentence counts as `REPO`'s assignment in both scan checks. A command printed for a person to run carries the checked name written out as `<checked-owner/name>`, never a variable. These documents are `SKILL.md`, `commands/pr-submit.md` and, under `refs/`, `augment-poll.md`, `ci-poll.md`, `conflict-intent.md` (after Task 1), `conflict-mechanical.md`, `merge-guard.md`, `review-retrigger.md` and `thread-reply.md`. Scripts stay unchanged.
- Base and head of a pull request: `gh pr view <N> --repo "${REPO:?}" --json baseRefName -q .baseRefName` (or `headRefName`), with `REPO` set by the Repository lines in that call (D1). Default branch: `gh repo view "${REPO:?}" --json defaultBranchRef -q .defaultBranchRef.name`.
- Pull request body: the places changed, the places not changed with the reason (source section "Not changed, and why"), and the limits of the scan, including that it cannot check the Python calls (R2:M2). It also lists as known notes, left unchanged (C3; line numbers at 4e8221db74), the unquoted file paths, code symbols and reply text at `refs/conflict-intent.md` lines 21, 29 and 65-66, `refs/conflict-mechanical.md` lines 103 and 140, `SKILL.md` lines 363 and 390, and `refs/thread-reply.md` line 12.
- Not run locally: `make test`. Hosted checks are the full gate, except that the zsh cases of Task 2 skip where zsh is absent: they are run locally where zsh exists, and the pull request body says the hosted checks may not run them (D2).

## Phase 1: The two reference files

## Task 1: Read names into variables in the conflict references, with the first half of the scan

Add to `tests/pr_submit/test_static_grep.py` one scan and apply it to `refs/conflict-mechanical.md` and `refs/conflict-intent.md`. Command text is each line of a fenced block (comment lines apart) and each backtick span holding `git`, `gh`, `uv`, `superclaude`, `make`, a `.sh` script, or `--base`, `--head`, `--diff`, `--range`, `--exclude`. The scan refuses a placeholder whose text has `branch`, `base`, `head` or `ref`, or is `<name>` (commit id placeholders such as `<base_sha>`, database ids and lines starting `/sc:` apart); a `$` variable holding such a name without braces or outside double quotes; and a fenced block or command-text span that uses `${BASE}`, `${HEAD_BRANCH}` or `${NAME}`, with or without `:?` (R2:M3), without assigning it there (B3: a span without the assignment passes only when a parenthesis directly after its closing backtick names the block or section holding its reading lines; a mention elsewhere on the line excuses nothing, R1:F1). One exception (B1): on a flag-table row, a span that is exactly one flag and its placeholder, such as `--base <branch>`, passes; nothing wider. A self-check gives the scan made-up text of each refused kind, an unassigned `${BASE:?}` included (R2:M3), and expects a failure. A second static check (C1), over each block and command span this part adds, changes or moves (the test names them), fails when a variable used there is not assigned there or is used without `:?`, with the same parenthesis exception.

In `refs/conflict-mechanical.md`: the probe command takes `--base "${BASE:?}"`; step 10(d) reads `HEAD_BRANCH` and lists `"refs/heads/${HEAD_BRANCH:?}"`; step 12 publishes `"<target_sha>:${HEAD_BRANCH:?}"` with the variable read in that block. A failed read keeps the step's reason (`pr_not_open` at 10(d); at step 12 nothing is published and the step's existing failure handling applies). In `refs/conflict-intent.md` section 10, the diff takes `"origin/${BASE:?}...HEAD"` (C1) with `BASE` read in that block.

Acceptance criteria:
- The scan fails on both files as they are at 4e8221db74 and passes after the edit; its self-check passes.
- Every name in the changed blocks is assigned in the same block and used as `"${...:?}"` (C1).
- `tests/pr_submit/test_conflict_sync_protocol.py` (`PUSH_LINE`, the allowed programs test), `tests/pr_submit/test_pr_open_check.py` (`READ_BRANCH`), `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` (its pinned `gh pr` and publish lines) are moved to the new text and pass.
- `tests/pr_submit/` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:29

## Phase 2: The skill's Wave 0 commands

## Task 2: Create command, plan gate and evidence range check

Depends on: Task 1

In `SKILL.md`, Wave 0. Every new multi-line command block of Tasks 2 and 3 goes in one new section of `SKILL.md` outside the Wave bullets, which the bullets name; each bullet stays one line, in its present order (R2:M5). That section also holds the Repository lines block, and the Wave 0 all-ordinals bullet names it in place of its own `REPO=` span, keeping its halt sentence (D1). The create command reads `REPO` and its two names in its own shell call (C1). A value the operator typed with `--base` or `--head` is first written by the Write tool to a new file outside the checkout, so no shell parses it, and the call reads it with `"$(cat <file-1>)"` and `"$(cat <file-2>)"`; without `--base` the default branch is read from GitHub as in Constraints; without `--head` the checkout's branch is read with `git branch --show-current`. The command then passes `--repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}"`; `--draft` at level 3 is unchanged. The plan gate passes `--base "origin/${BASE:?}"` (C1). The evidence range check reads the protected names from the base branch's copy of the roles file with `git config --blob "origin/${BASE:?}:.github/branch-roles.conf" --get-regexp '^roles\.'`, reads each value with `while read -r _ NAME`, fed without a pipe (R2:M1), keeps one `--exclude "refs/remotes/origin/${NAME:?}"` for each name that `git rev-parse -q --verify` finds, and passes `--range "origin/${BASE:?}...HEAD"`; an unreadable file still means no `--exclude` (`:?` on each, C1). The level 0 rebase sentence keeps its pinned words and names its command: the lines that read `BASE` as for the create command, then `git rebase "origin/${BASE:?}"` (R2:M4). Add the Write-file rule once, where `BASE` is first defined. Under `--worktree` (C1), the `## Worktree binding` rule, every `$WT` command of the skill and the two reference preambles use `"${WT:?}"`, and each such call sets `WT` itself: the operator's typed path is read as a typed `--base` is, refused when empty (`git -C ""` means the current folder), then resolved with `rev-parse --show-toplevel`.

Acceptance criteria:
- The scan, now also run on these bullets, fails on their old text and passes after the edit.
- The create command lines, run under bash and zsh with a stub `gh` in a repository with no origin, make no `gh` call (C1).
- The Repository lines, followed by a `gh` call, run under bash and zsh, make no `gh` call with an empty or a malformed origin, and make it with a good one (D1).
- The evidence range command lines, run under bash and zsh (R2:M1) in a temporary repository with a stub `superclaude` and a roles file on the base branch, pass one `--exclude` for each protected branch that exists and none when the file is missing.
- `tests/pr_submit/test_pre_pr_checks.py`, `test_merge_guard_protocol.py`, `test_conflict_sync_protocol.py`, `test_static_grep.py`, `test_worktree_protocol.py` (the `"${WT:?}"` forms, C1) and `tests/skills/test_worker_contract.py` are moved to the new text, assert no less, and pass.
- Each halt reason of these bullets (`plan_gate_base_unreadable`, `plan_gate_refused`, `evidence_guard`, a misrouted address) is unchanged.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:346

## Phase 3: The fix cycle and the whole-skill scan

## Task 3: Impact calls, publish, open check, and the scan over every document

Depends on: Task 2

In `SKILL.md`: Wave 3 and VG-1 pass the impact skill the base commit id, read with `git rev-parse -q --verify "origin/${BASE:?}^{commit}"` (C1) after `BASE` is read in that call, as `--diff <base_sha>`; a failed read counts as `graph:absent`, as a blocked impact run does today. Wave 6 publishes `"<target_sha>:${HEAD_BRANCH:?}"` with `HEAD_BRANCH` read in the same call, keeping the rules that it is the pull request's own head branch, never the default or a protected branch, never forced. The Wave 6 open check reads `HEAD_BRANCH` in the same call and lists `"refs/heads/${HEAD_BRANCH:?}"` in both forms; a failed read stays `pr_not_open`. In `refs/merge-guard.md`, write the lost-create lookup of the create path as `gh pr list --repo "${REPO:?}" --head "${HEAD_BRANCH:?}" --state all`, in one inline span, not a fenced block (C4: `tests/pr_submit/test_merge_guard_protocol.py` refuses a fenced line that starts with an assignment), that sets `REPO` with the Repository lines (F1) and `HEAD_BRANCH` itself and refuses empty values, with `HEAD_BRANCH` read as the create command reads it (Task 2), and add to `SKILL.md` one sentence: any command composed with a branch name, one described in words included, follows the same rule (B2). Add one more sentence there: a Python call gets a branch name from an environment variable set in the same shell call and read inside Python, never written into the Python text (R2:M2). Widen the scan to every `.md` of the skill and `commands/pr-submit.md`, and fix whatever else it finds in the same way. Convert every repository command of the Constraints documents, and have the widened scan refuse in them `--repo` with any value other than `"${REPO:?}"` or `<checked-owner/name>`, an `<owner/repo>`, `<owner>` or `<repo>` placeholder in command text, `$REPO` or `${REPO}` outside the Repository lines, a `REPO=` assignment, inline or fenced, that is not both Repository lines (F1), a `repos/` path without `${REPO:?}`, and a document that passes the repository without the Repository lines sentence, with a self-check for each (D1). In `refs/thread-reply.md` (C2), the conversation comment of section 4 takes its text from a file written by the Write tool, as `-F body=@<file>`, and the section 5 fallback follow-up is posted the same way; the pinned comment line in `tests/skills/test_worker_contract.py` moves with it.

Acceptance criteria:
- The widened scan fails on 4e8221db74 and passes after the edit.
- `tests/pr_submit/test_static_grep.py` fails when a `scripts/*.sh` with a `gh` command line is missing from `_RESOLUTION_SCRIPTS`, whose existing refusal test covers each listed script (D1).
- The tests that pin the old repository form move to the new one, assert no less and pass: `tests/skills/test_worker_contract.py` and, under `tests/pr_submit/`, `test_static_grep.py`, `test_conflict_sync_protocol.py`, `test_pre_pr_checks.py`, `test_pr_open_check.py` (`READ_STATE`) and `test_merge_guard_protocol.py` (`CLEAR_COMMAND` and its `gh pr view` and `gh pr create` lines) (D1).
- `sc-impact-protocol` accepts the value passed (its `--diff` rule verifies `<base>^{commit}`), and no impact call names a branch.
- A test in `tests/pr_submit/test_static_grep.py` fails when the lookup command in `refs/merge-guard.md`, or in `SKILL.md` the general sentence, the Python sentence or the level 0 `git rebase "origin/${BASE:?}"` command, is missing (C5) (R1:F2).
- `tests/pr_submit/` and `tests/skills/` pass (this includes `tests/skills/test_decide_pipeline_suite.py`), `make lint`, the format check, and `make sync-dev` with `make verify-sync` on a clean copy pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:363
