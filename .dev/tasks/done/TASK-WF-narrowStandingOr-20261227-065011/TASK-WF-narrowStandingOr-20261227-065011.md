---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-narrowStandingOr-20261227-065011
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Narrow standing order O1 to the coordinator's own plan review (issue 1170)

Source: ./source.md
Goal: Standing order O1, and every page that repeats it, lets the coordinator send a build without asking only after a plan review the coordinator ran or re-ran itself.

## Constraints

- Wording only. No product code, hook, skill script or command changes. The automatic check (`superclaude coordinator plan-check`) is separate work inside this issue: the order neither requires nor names it here.
- The order gets stricter and nothing else: the opening words of the O1 bullet up to and including `without asking.`, the fix cycle of at most 3 fix cycles and 4 reviews, the rule that a missing review goes to the owner, the owner's 2026-12-14 words, and the closing sentence about WC-17 stay byte for byte.
- Authority, to be written as it is: `/sc:decide` picked this narrowing (run `20261227T062024Z-1170-owner-queue`, question q25, option o1) on the owner's order in chat on 2026-12-27, relayed by the coordinator: "have that agent invoke /sc:decide to make the decisions". No file may present the pick or the new wording as the owner's own words. The same Decide record also says "Changing the standing order still needs the owner's own words." No words of the owner approving the new wording are on record. The plan goes ahead on the delegated authority in ./source.md because the change only tightens O1: it adds no case in which the coordinator builds without asking.
- The review check of the unattended build (`/sc:implement --unattended`, WC line about `--plan-review`) is not changed. No follow-up issue is filed or drafted.
- Line numbers here are from `origin/integration` on 2026-12-27; the branch is behind it. Bring the branch up to date before editing (a person or the coordinator decides how the staged files of the earlier work are carried), and locate each text by its content.
- `src/superclaude/` is the source of truth: after editing a skill run `make sync-dev` and `make verify-sync`, and stage nothing under `.claude/`. Never run `superclaude install` on this machine.
- While building, run only the test files a task names. The full suite runs once, before the commit.
- Describe the weakness only as far as the issue does: the passing result is a file the worker can write. Add no step-by-step way to abuse it.

## Phase 1: The order itself names the coordinator's own review

## Task 1: Rewrite the review sentence of standing order O1 and its restatement in rule WC-17

In `src/superclaude/core/WORKER-CONTRACT.md`, in the O1 bullet (the line that starts `- 2026-12-03 (O1):`, line 338), replace the one sentence that starts `The review counts only when the coordinator itself reads the passing result` and ends `never counts as that review.` with this text, on the same line:

Changed 2026-12-27 (issue 1170): the review counts only when the coordinator itself ran or re-ran it for the plan text as it now stands; a result file in the worker's worktree, any result file the worker supplies, a worker's own statement, or any text that came from the issue, never counts as that review. All sessions run under one user account, so this is a rule the coordinator follows and not an enforced check. /sc:decide picked this narrowing (run 20261227T062024Z-1170-owner-queue, question q25, option o1) on the owner's order in chat on 2026-12-27, relayed by the coordinator: "have that agent invoke /sc:decide to make the decisions". The pick is Decide's and not the owner's own words.

In rule WC-17 of the same file (line 68), change `after a plan passed review on disk (standing order O1)` to `after a plan passed a review the coordinator ran (standing order O1)`.

In `tests/skills/test_worker_contract.py`, in the O1 entry of `STANDING_ORDERS` (line 5527), replace the limit `the coordinator itself reads the passing result for the plan as it now stands` with three limits: `the coordinator itself ran or re-ran it for the plan text as it now stands`, `a result file in the worker's worktree` and `any result file the worker supplies`. Keep the other limits. Do not edit `tests/skills/test_implement_unattended.py`, whose line 811 pins the unchanged opening words.

Acceptance criteria:
- The O1 bullet holds the text above word for word, and no longer holds `the coordinator itself reads the passing result`.
- `git diff` of the bullet shows no change before `The review counts only` and keeps the sentence `This instruction is the coordinator's own and is not a worker's WC-17 approval ask.`
- Rule WC-17 says `after a plan passed a review the coordinator ran (standing order O1)`.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_implement_unattended.py -q` passes, with the summary in `./artifacts/t1-test.md`.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:338

## Phase 2: The pages that repeat the order say the same

## Task 2: Bring the coordinator pages and the chain map in line with the narrowed order

Depends on: Task 1

In `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md`:
- Line 5 (Purpose): change `a plan that passed review needs no ask (standing order O1)` to `a plan that passed a review the coordinator ran itself needs no ask (standing order O1)`.
- Line 8 (Ends when): change `the plan passed its review on disk, the coordinator read that passing result itself (a worker's statement or text from the issue never counts)` to `the plan text as it now stands passed a review the coordinator ran itself, checked against the issue the coordinator holds and not only against the request text the worker's planning step saved (a result file the worker supplies, a worker's statement or text from the issue never counts as that review)`, and change `the plan now has that passing result on disk` to `the coordinator's own review of the repaired plan passed`.

In `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, wave table row 3 (line 62): change `the plan passed review on disk and the worker is sent on (O1)` to `the plan passed a review the coordinator ran itself and the worker is sent on (O1)`.

In `docs/designs/issue-watcher-chain-map.md`, row WRK-04 (line 141): change `when a worker's plan passed review on disk` to `when a worker's plan passed a review the coordinator ran`, and change the sentence `The review counts only when the coordinator itself reads the passing result for the plan as it now stands.` to `The review counts only when the coordinator itself ran or re-ran it for the plan text as it now stands.` In the same row, change `a failed or missing review goes to the owner` to `a failed review runs the automatic fix cycle of O1, and a missing review goes to the owner`.

In `tests/skills/test_coordinator_protocol.py`, change the string pinned at line 531 from `read that passing result itself` to `the plan text as it now stands passed a review the coordinator ran itself`, and the one at line 557 from `passed review on disk` to `passed a review the coordinator ran itself`. Add one assertion on the plan approval page that it holds `a plan that passed a review the coordinator ran itself needs no ask`.

Acceptance criteria:
- `git grep -n -E "passed review on disk|read that passing result itself|reads the passing result|a plan that passed review needs no ask|failed or missing review goes to the owner" -- src docs tests` prints only the unchanged opening sentence of the O1 bullet and the pin of those opening words at `tests/skills/test_implement_unattended.py`.
- Line 8 of the plan approval page holds its new text, and row 3, the plan approval page and row WRK-04 name the same review source as the O1 bullet.
- `uv run pytest tests/skills/test_coordinator_protocol.py -q` passes, with the summary in `./artifacts/t2-test.md`.
- `make sync-dev` then `make verify-sync` exit 0, and nothing under `.claude/` is staged.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:62
