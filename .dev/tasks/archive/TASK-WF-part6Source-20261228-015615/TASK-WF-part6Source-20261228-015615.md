---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part6Source-20261228-015615
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Issue 1774 part 6: no pasted branch names in the pr-submit documents

Source: ./source.md
Goal: No shell command in the sc-pr-submit-protocol documents takes a branch name as pasted text.

## Constraints

- One pull request against `integration` in `IronbellyOrg/IronClaude`, the last part of issue 1774, named on one line only. A person merges; no follow-up issues or sub-issues.
- No script, Python, hook or settings change. Edit `src/superclaude/skills/sc-pr-submit-protocol/` and `tests/` only, never `.claude/`. Fewer than 1,500 changed lines.
- No guard, check or halt is weakened; every existing failure reason stays. A test that pins old command text moves to the new text and asserts no less than before.
- The repository is public: no commit, test, comment or pull request text holds a working attack string.
- The rule: the same shell call reads a name into a variable and uses it only as `"${NAME}"` inside double quotes, with `:?` where an empty value could change what the command does. A failed or empty read stops the step.
- Base and head of a pull request: `gh pr view <N> --repo "${REPO:?}" --json baseRefName -q .baseRefName` (or `headRefName`), with `REPO` read from the origin remote in that call, as step 10(c) does today. Default branch: `gh repo view "${REPO:?}" --json defaultBranchRef -q .defaultBranchRef.name`.
- Pull request body: the places changed, the places not changed with the reason (source section "Not changed, and why"), and the limits of the scan, including that it cannot check the Python calls (R2:M2).
- Not run locally: `make test`. Hosted checks are the full gate.

## Phase 1: The two reference files

## Task 1: Read names into variables in the conflict references, with the first half of the scan

Add to `tests/pr_submit/test_static_grep.py` one scan and apply it to `refs/conflict-mechanical.md` and `refs/conflict-intent.md`. Command text is each line of a fenced block (comment lines apart) and each backtick span holding `git`, `gh`, `uv`, `superclaude`, `make`, a `.sh` script, or `--base`, `--head`, `--diff`, `--range`, `--exclude`. The scan refuses a placeholder whose text has `branch`, `base`, `head` or `ref`, or is `<name>` (commit id placeholders such as `<base_sha>`, database ids and lines starting `/sc:` apart); a `$` variable holding such a name without braces or outside double quotes; and a fenced block or command-text span that uses `${BASE}`, `${HEAD_BRANCH}` or `${NAME}`, with or without `:?` (R2:M3), without assigning it there (B3: a span without the assignment passes only when a parenthesis directly after its closing backtick names the block or section holding its reading lines; a mention elsewhere on the line excuses nothing, R1:F1). One exception (B1): on a flag-table row, a span that is exactly one flag and its placeholder, such as `--base <branch>`, passes; nothing wider. A self-check gives the scan made-up text of each refused kind, an unassigned `${BASE:?}` included (R2:M3), and expects a failure.

In `refs/conflict-mechanical.md`: the probe command takes `--base "${BASE:?}"`; step 10(d) reads `HEAD_BRANCH` and lists `"refs/heads/${HEAD_BRANCH:?}"`; step 12 publishes `"<target_sha>:${HEAD_BRANCH:?}"` with the variable read in that block. A failed read keeps the step's reason (`pr_not_open` at 10(d); at step 12 nothing is published and the step's existing failure handling applies). In `refs/conflict-intent.md` section 10, the diff takes `"origin/${BASE}...HEAD"` with `BASE` read in that block.

Acceptance criteria:
- The scan fails on both files as they are at 4e8221db74 and passes after the edit; its self-check passes.
- Every name in the changed blocks is assigned in the same block and used as `"${...}"`.
- `tests/pr_submit/test_conflict_sync_protocol.py` (`PUSH_LINE`, the allowed programs test), `tests/pr_submit/test_pr_open_check.py` (`READ_BRANCH`), `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` (its pinned `gh pr` and publish lines) are moved to the new text and pass.
- `tests/pr_submit/` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:29

## Phase 2: The skill's Wave 0 commands

## Task 2: Create command, plan gate and evidence range check

Depends on: Task 1

In `SKILL.md`, Wave 0. Every new multi-line command block of Tasks 2 and 3 goes in one new section of `SKILL.md` outside the Wave bullets, which the bullets name; each bullet stays one line, in its present order (R2:M5). The create command reads its two names in its own shell call. A value the operator typed with `--base` or `--head` is first written by the Write tool to a new file outside the checkout, so no shell parses it, and the call reads it with `"$(cat <file-1>)"` and `"$(cat <file-2>)"`; without `--base` the default branch is read from GitHub as in Constraints; without `--head` the checkout's branch is read with `git branch --show-current`. The command then passes `--base "${BASE:?}" --head "${HEAD_BRANCH:?}"`; `--draft` at level 3 is unchanged. The plan gate passes `--base "origin/${BASE}"`. The evidence range check reads the protected names from the base branch's copy of the roles file with `git config --blob "origin/${BASE}:.github/branch-roles.conf" --get-regexp '^roles\.'`, reads each value with `while read -r _ NAME`, fed without a pipe (R2:M1), keeps one `--exclude "refs/remotes/origin/${NAME}"` for each name that `git rev-parse -q --verify` finds, and passes `--range "origin/${BASE}...HEAD"`; an unreadable file still means no `--exclude`. The level 0 rebase sentence keeps its pinned words and names its command: the lines that read `BASE` as for the create command, then `git rebase "origin/${BASE:?}"` (R2:M4). Add the Write-file rule once, where `BASE` is first defined.

Acceptance criteria:
- The scan, now also run on these bullets, fails on their old text and passes after the edit.
- The evidence range command lines, run under bash and zsh (R2:M1) in a temporary repository with a stub `superclaude` and a roles file on the base branch, pass one `--exclude` for each protected branch that exists and none when the file is missing.
- `tests/pr_submit/test_pre_pr_checks.py`, `test_merge_guard_protocol.py`, `test_conflict_sync_protocol.py`, `test_static_grep.py` and `tests/skills/test_worker_contract.py` are moved to the new text, assert no less, and pass.
- Each halt reason of these bullets (`plan_gate_base_unreadable`, `plan_gate_refused`, `evidence_guard`, a misrouted address) is unchanged.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:346

## Phase 3: The fix cycle and the whole-skill scan

## Task 3: Impact calls, publish, open check, and the scan over every document

Depends on: Task 2

In `SKILL.md`: Wave 3 and VG-1 pass the impact skill the base commit id, read with `git rev-parse -q --verify "origin/${BASE}^{commit}"` after `BASE` is read in that call, as `--diff <base_sha>`; a failed read counts as `graph:absent`, as a blocked impact run does today. Wave 6 publishes `"<target_sha>:${HEAD_BRANCH:?}"` with `HEAD_BRANCH` read in the same call, keeping the rules that it is the pull request's own head branch, never the default or a protected branch, never forced. The Wave 6 open check reads `HEAD_BRANCH` in the same call and lists `"refs/heads/${HEAD_BRANCH:?}"` in both forms; a failed read stays `pr_not_open`. In `refs/merge-guard.md`, write the lost-create lookup of the create path as `gh pr list --repo "${REPO:?}" --head "${HEAD_BRANCH:?}" --state all`, with both names read in that call and `HEAD_BRANCH` read as the create command reads it (Task 2), and add to `SKILL.md` one sentence: any command composed with a branch name, one described in words included, follows the same rule (B2). Add one more sentence there: a Python call gets a branch name from an environment variable set in the same shell call and read inside Python, never written into the Python text (R2:M2). Widen the scan to every `.md` of the skill and `commands/pr-submit.md`, and fix whatever else it finds in the same way.

Acceptance criteria:
- The widened scan fails on 4e8221db74 and passes after the edit.
- `sc-impact-protocol` accepts the value passed (its `--diff` rule verifies `<base>^{commit}`), and no impact call names a branch.
- A test in `tests/pr_submit/test_static_grep.py` fails when the lookup command in `refs/merge-guard.md` or the general sentence in `SKILL.md` is missing (R1:F2).
- `tests/pr_submit/` and `tests/skills/` pass (this includes `tests/skills/test_decide_pipeline_suite.py`), `make lint`, the format check, and `make sync-dev` with `make verify-sync` on a clean copy pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:363
