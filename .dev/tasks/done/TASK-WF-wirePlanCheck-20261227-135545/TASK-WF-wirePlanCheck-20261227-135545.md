---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-wirePlanCheck-20261227-135545
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Make standing order O1 run plan-check

Source: ./source.md
Goal: the coordinator starts a build under standing order O1 only when `superclaude coordinator plan-check` prints `pass`, and no page calls the command not built.

## Constraints

- Only add to the narrowed wording of order O1; no existing limit is removed or loosened.
- No change to `src/superclaude/cli/coordinator.py` or its tests.
- The other coordinator verbs stay marked not built.
- Do not stage `.claude/`. File or draft no follow-up issue.

## Phase 1: the order

## Task 1: Require a pass from plan-check in order O1

Write the test first, then the text. In `tests/skills/test_worker_contract.py`, add to the `O1` entry of `STANDING_ORDERS` the phrases `superclaude coordinator plan-check`, `sends the command only when it prints` and `the plan goes to the owner`. In `src/superclaude/core/WORKER-CONTRACT.md`, in the `- 2026-12-03 (O1):` bullet (the line keeps its opening words), insert this text directly before "All sessions run under one user account":

"Changed 2026-12-27 (issue 1170): the coordinator runs that review itself, never a worker, as `/sc:reflect --mode pre --spec <the issue text the coordinator saved in its own checkout, never the worker's source.md> --tasklist <plan>` with its output folder in its own checkout, records the plan's sha256 before the run, then runs `superclaude coordinator plan-check --plan <plan> --review <that run's return-contract.yaml> --plan-sha256 <the recorded hash>` from its own checkout, and sends the command only when it prints `pass`. `review-not-pass` starts the fix cycle above and `review-needs-person` and `review-missing` go to the owner; only on another word the coordinator re-runs its review once, and if the word is still not `pass` the plan goes to the owner. A `pass` does not cover Medium findings, which the coordinator still reads and fixes as above, and does not check files the plan links to."

Rule WC-17 in the same file already points to order O1 and is not changed.

Acceptance criteria:
- The new phrases are asserted by a test that fails before the text change and passes after it.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_implement_unattended.py` passes.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:339

## Phase 2: the pages that restate the order

## Task 2: Say in the coordinator pages and the chain map that the command is built and used

Depends on: Task 1

Write the test first: in `check_refs_agree_with_orders` of `tests/skills/test_coordinator_protocol.py`, assert that `refs/plan-approval.md` and the wave 3 row of `SKILL.md` say the worker is sent on only when `superclaude coordinator plan-check` prints `pass`, and that neither `refs/plan-approval.md` nor `refs/chain.md` calls that command not built. Then change, under `src/superclaude/skills/sc-coordinator-protocol/`:

- `refs/plan-approval.md`: the `Commands:` line says `plan-check` is built and `state` is not; the `Ends when:` line requires `plan-check` to have printed `pass` on both routes, the first review and the coordinator's review of a repaired plan, and says that `review-needs-person`, `review-missing`, or a word still not `pass` after one re-run puts the plan to the person. The `Purpose:` line says the same.
- `refs/chain.md`: the `Commands:` line says `plan-check` is built and checks the plan's review, not the form of the plan.
- `SKILL.md`: the wave 3 row adds `plan-check` printing `pass`, and keeps the words the existing test asserts.

In `docs/designs/issue-watcher-chain-map.md`, row WRK-04, add that the coordinator sends the command only when `plan-check` prints `pass`.

Acceptance criteria:
- The new asserts fail before the page changes and pass after them.
- `uv run pytest tests/skills/test_coordinator_protocol.py tests/skills/test_worker_contract.py` passes.
- `make sync-dev`, `make verify-sync` and `make lint` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:74
