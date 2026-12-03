---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-081201
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Name the true source of a watcher claim's level and stage in the worker contract (issue 918, Part A)

Source: ./source.md
Goal: The coordinator contract names the watcher's kept claim line in `launch-prompts.json` as the first source of a claim's level and stage, treats `next-steps.md` as a copy, says what to do when no source exists and what to do with an `unknown` entry, and a test pins the wording.

## Constraints

- Part A only (contract bullet, H3 sentence, test). Part B (changing `issue-watch status`) is optional, depends on open owner decisions D2 and D3, and is not built here. Issue 534 (D1) is not touched.
- Allowed files: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py` only; diff about 60 changed lines at most. No new fields in the watcher store and no new block in `next-steps.md`.
- Edit the `src/` copy only; never stage anything under `.claude/`. Run `make sync-dev` after the edit.

## Phase 1: Contract wording

## Task 1: Rewrite the adoption bullet and the H3 level check in the worker contract

In `src/superclaude/core/WORKER-CONTRACT.md`, edit the bullet that starts `- **Adopt from sources that exist after a `--pipeline none` claim.**` (line 394 at planning time). Replace the sentence "The claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`." with wording that says: the first source of the claim's stage and level is the watcher's kept claim line for that issue in `launch-prompts.json` in the watcher state directory beside `dispatch.json` (read-only; its `--pipeline`, `--submit` and `--stage` words give level and stage; the Status and Pipeline are not kept in `dispatch.json`); the `Stage:` and `Level:` lines of `next-steps.md` are a copy that exists only when the claim reached its Wave 5, so a claim that stopped earlier has none; when no source exists the coordinator asks the owner and never guesses a level or stage; a worker starts only at level `none`; an `unknown` watcher entry is reported and never relaunched by the coordinator. Keep every other sentence of the bullet unchanged, including `dispatch.json`, `.dev/issues/<N>/issue-summary.md`, the `claim-status --repo <the issue's repo> <N>` sentence and "`stage-status` stays for the plan-hash approval only".

In the same file, edit step H3 (line 402 at planning time): replace "refuse when the handoff `level` differs from the `Level:` line of the claim's `next-steps.md` in the issue folder (`full --submit` there is `full-submit` in the handoff); the watcher's entry keeps no pipeline value and `claim-status` prints none, so the claim's own file is the source" so the level is compared with the kept claim line first and `next-steps.md` only as its copy (`full --submit` is `full-submit` in the handoff), keeping the reason that the watcher's entry and `claim-status` print no pipeline value.

Run `make sync-dev` afterwards.

Acceptance criteria:
- The adoption bullet names `launch-prompts.json` before `next-steps.md`, calls `next-steps.md` a copy, and states the ask-the-owner, worker-only-at-`none` and report-`unknown`-without-relaunch rules.
- H3 no longer says the claim's own `next-steps.md` is the source.
- The text keeps the substrings the existing tests require: `dispatch.json`, `.dev/issues/<N>/issue-summary.md`, `claim-status --repo <the issue's repo> <N>`, "`stage-status` stays for the plan-hash approval only", and no `worktree.json`.
- `git diff --stat` shows only `src/superclaude/core/WORKER-CONTRACT.md` under `src/`.

## Phase 2: Pin the wording

## Task 2: Add tests that pin the new source order

Depends on: Task 1

In `tests/skills/test_worker_contract.py`, next to `test_the_adoption_bullet_reads_claim_status_and_keeps_stage_status_for_the_plan_hash` (line 4780 at planning time), add tests using the existing `_bullet` helper and the contract text helper: the adoption bullet contains `launch-prompts.json` and it appears before `next-steps.md`; it says `next-steps.md` is a copy and that the coordinator asks the owner when no source exists; it keeps the worker-only-at-`none` rule and the no-relaunch rule for an `unknown` entry. Add one test that the H3 step names `launch-prompts.json` and no longer contains "the claim's own file is the source". Reuse the existing helper style of that file (for example the replace-and-fail pattern of `test_adoption_check_fails_when_worktree_json_is_named`) for at least one negative check.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes, including the existing adoption tests at lines 4264 to 4290 and 4780.
- Each new test fails when the matching sentence is removed from the contract (shown by one negative check in the test file).
- `make verify-sync` passes, and `git diff --stat` lists only the two allowed files.
