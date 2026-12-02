---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-implementIssue10-20261202-085127
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Record the stoprule evidence for issue 1004 (RP-7)

Source: ./source.md
Goal: The evidence the issue's Done-when list asks for (stoprule tests with cap 3 confirmed, the justified grep hit, the G-A gate output at the integration commit, and a close-out comment draft) exists under `./artifacts/`, with no product file changed.

## Constraints

- Pull request 1035 already merged the stoprule command, skill, script, grader agent, refs, plugin mirror, fixtures and tests. Change no file under `src/`, `plugins/` or `tests/`; the outputs of this plan are evidence files under `./artifacts/` only.
- If a stoprule test fails, stop the plan, record the failing test ids in `./artifacts/g2-stoprule-tests.log`, put them in the pull request body, and change no product file.
- Post nothing on any GitHub issue or pull request comment thread of issue 1004; the coordinator posts the closing comment. Touch nothing on issues 550, 877, 733, 734 or 890.
- `make sync-dev` writes `.claude/` copies, which are gitignored sync output and are never staged.
- Do not take over work owned elsewhere: the shared-model digest field (RP-5, issue 1002), the telemetry model field (RP-9), the prose folds (RP-6, issue 1003) and the 14-case test matrix.

## Phase 1: Stoprule evidence

## Task 1: Run the stoprule tests and confirm review cap 3

Run `uv run pytest tests/skills/test_spec_panel_stoprule.py tests/skills/test_stoprule_script.py -q` from the repo root. `tests/skills/test_stoprule_script.py` holds the ctl-r1 same-ledger-same-verdict check against `tests/skills/fixtures/stoprule/` (`review3-expected.json`). Read the cap in `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` (the `--cap` default of 3 in the argument parser) and the cap sentence in `src/superclaude/commands/spec-panel-stoprule.md` (the "at most 2 fix cycles (3 reviews)" wording), and write the cited lines next to the test output. Write everything to `./artifacts/g2-stoprule-tests.log`, headed by the output of `git fetch origin`, `git rev-parse --short origin/integration`, `git rev-parse --short HEAD`, the exit code of `git merge-base --is-ancestor origin/integration HEAD`, the exit code of `git diff --quiet origin/integration -- src plugins tests Makefile pyproject.toml uv.lock` (this compares the working tree, so staged and unstaged edits count) and the output of `git status --porcelain -- src plugins tests Makefile pyproject.toml uv.lock` (untracked files); if the first is not 0 the checkout is on a stale base (rebase onto `origin/integration` before running the tests), and if the second is not 0 or the third is not empty the checkout carries product changes beyond `origin/integration` (run on a clean `origin/integration` checkout instead). When the first and second exit codes are 0 and the third output is empty, record the run as current, based on `origin/integration` at the recorded hash.

Acceptance criteria:
- `./artifacts/g2-stoprule-tests.log` holds the full pytest output of both files and the exit code, and shows zero failures; any failing test id is listed at the top and the plan stops there.
- The same file quotes the script's default cap (3) and the command's cap sentence, each with its repo-relative path and line number read in this run.
- `git status --short` shows no change under `src/`, `plugins/` or `tests/`.

## Task 2: Write the justification for the src/superclaude grep hits

Run `git grep -n 'src/superclaude' -- src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` and write `./artifacts/grep-hits.md` from it. List the count of files hit. For `src/superclaude/commands/spec-panel-stoprule.md` give the hit (the Tool Coordination line that reads `src/superclaude/examples/release-spec-template.md`), state that it is the same inherited line as in `src/superclaude/commands/spec-panel.md` (owner choice (a) in pull request 1035, a pinned follow-up), and cite `tests/skills/test_spec_panel_stoprule.py` where it pins that `SKILL.md`, `refs/rubric.md` and `src/superclaude/agents/finding-grader.md` contain no hit and the command has no more than the base. State that every other hit belongs to primitives outside stoprule's file list.

Acceptance criteria:
- `./artifacts/grep-hits.md` gives the file count from this run's `git grep` (50 on the issue's last check) and names the one stoprule hit with its line number read in this run.
- Every stoprule file (command, skill, refs, script, grader agent, plugin mirror) is accounted for: a hit with a justification, or stated to have none.
- No product file is edited.

## Phase 2: G-A gate and close-out

## Task 3: Run the G-A baseline gate in order and record the output

Depends on: Task 1

Run in this order from the repo root, one command at a time, recording each command line, its output and its exit code: `make sync-dev`, `make verify-sync`, `make lint`, the pytest set named in issue 1004's Done-when list, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q` (this includes RP-1's `tests/cli/reflect/test_panel_contract_lint.py`; a listed path that does not exist is recorded as missing, not dropped silently), then `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` (38 on the issue's last check; the floor is 38). Write to `./artifacts/g-a-gate.log`, headed by `git fetch origin`, `git rev-parse --short origin/integration`, `git rev-parse --short HEAD`, `git log -1 --format=%cI origin/integration`, the exit code of `git merge-base --is-ancestor origin/integration HEAD` (not 0 means a stale base: rebase onto `origin/integration` first), the exit code of `git diff --quiet origin/integration -- src plugins tests Makefile pyproject.toml uv.lock` (this compares the working tree, so staged and unstaged edits count) and the output of `git status --porcelain -- src plugins tests Makefile pyproject.toml uv.lock` (untracked files). A non-zero diff exit or non-empty status output means product changes beyond `origin/integration`: run on a clean `origin/integration` checkout instead; when both are clean, record the run as current. Check whether pull request 953 or 951 has merged (`gh pr view 953 --repo IronbellyOrg/IronClaude --json state -q .state`, same for 951) and record the states; if either merged since the claim, re-run the gate first. Pull request 1035 reported three failing tests on a bare base that are not stoprule's (closeout mirror, a ruff import, an orca settings test); any failure here is recorded with its test id and compared against that note, never fixed in this plan.

Acceptance criteria:
- `./artifacts/g-a-gate.log` holds all five commands in the stated order with output and exit codes, the `origin/integration` commit hash the run is based on, and the open or merged state of pull requests 953 and 951.
- The `grep -c` result is at least 38, or the shortfall is recorded as a failure.
- Any non-zero exit is listed with its test ids and marked as stoprule-owned or not, with the reason; no product file is edited to hide it.

## Task 4: Draft the close-out comment for the coordinator

Depends on: Task 3

Write `./artifacts/closeout-comment.md`, a draft the coordinator may post on issue 1004; do not post it. It states what changed (pull request 1035, https://github.com/IronbellyOrg/IronClaude/pull/1035, delivered the four artifacts, refs, mirror, fixtures and tests), summarizes `./artifacts/g2-stoprule-tests.log`, `./artifacts/grep-hits.md` and `./artifacts/g-a-gate.log` with the integration commit, names the old items this closes (for example item 520 acceptance criterion 3, only if the evidence supports it), says that the allowed-files list in the issue is stale so the owner can amend it or close the issue, and lists anything that changes a later review-panel step.

Acceptance criteria:
- `./artifacts/closeout-comment.md` exists, quotes the pass or fail result and commit hash from the three evidence files, and contains a plain statement of whether a code pull request is still needed.
- It claims nothing the three evidence files do not show, and names pull request 1035 with its link.
- Nothing is posted to GitHub.
