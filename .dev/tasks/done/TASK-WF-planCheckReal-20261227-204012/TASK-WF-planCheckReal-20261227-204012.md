---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-planCheckReal-20261227-204012
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Let plan-check accept merged two-reviewer plan reviews

Source: ./source.md
Goal: a complete, merged two-reviewer plan review passes `superclaude coordinator plan-check`, and every other refusal stays and is tested.

## In plain words

Background: measured on 2026-12-27 on 27 distinct plan reviews with no blocking finding in the local worktrees: none passes every content check today. This change let 2 pass in a measurement made before the numbered-card rule below; it was not measured again. Location checks are not measured.
What each answer does: Approve: it is built. The pull request is not merged until the owner accepts the change.
Risks: the command refuses less than today, so only the owner can accept it. What would newly pass: a second-tier review that used only two kinds of reviewer model, merged them with agreement of at least 0.80 and left differing card files for two differently numbered reviewers.

## Constraints

- Every person flag (`needs_human_decision`, `user_decision_required`, `cannot_validate_without_user_input`, `input_drift_detected`, `blocked_by_low_confidence`) must still be written as `false`.
- Never pass a review that did not run its citation check, had any finding dropped, stopped at one tier as `partial`, has a blocking finding, or does not record the plan's full 64-character sha256 in `input_sha256.tasklist`.
- Only `src/superclaude/cli/coordinator.py`, its test file and the lines of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` named below. `cli/reflect/contract.py` does not change.
- Do not stage `.claude/`. No follow-up issue. No merge.

## Task 1: Accept a merged two-reviewer result with every kept refusal tested

Write the tests first in `tests/cli/test_coordinator_plan_check.py`, then change `src/superclaude/cli/coordinator.py`.

- The change: only for `tier_reached: 2` with `merge_method: adversarial` and `t2_model_class_diversity: degraded`, and only when `reviewer-cards/` in the result file's folder holds cards of two different reviewer numbers with differing content. A card counts only when its whole name is `reviewer-<number>-card.yaml` or `reviewer-<number>-card.md` (so `reviewer-1-card.first-parse.yaml` never counts) and it stays inside the result folder after links are resolved. Then blank that one field in the copy given to the wrapper's `derive_verdict` and run every later check as today. No early return. Without two such cards it stays `review-needs-person`.
- About two reviewers claimed with one: nothing in code checks it today, since the reflect text leaves it to the model. The card rule above proves that two differently numbered cards with differing content exist, not that two models wrote them.

Acceptance criteria:
- A test for the change fails before the code change and passes after it.
- Tests written before the code change refuse a present fingerprint that is short, wrong or not text. An existing test already refuses a missing one.
- On a result with degraded model diversity, tests refuse: `regression_present: true`, `unauthorized_deviation_present: true`, a regression or drift count above zero, `adversarial_unavailable: true`, `merge_method: single-reviewer-fallback`, low or missing convergence, a listed broken component in `degraded_components`, `adversarial_subrun_status: partial`, one card only, two identical cards, a card that is a link out of the folder, and one reviewer's two files (`reviewer-1-card.yaml` with `reviewer-1-card.first-parse.yaml`, and `reviewer-1-card.yaml` with `reviewer-1-card.md`).
- Tests refuse each of the five person flags left out on a success result, and citations_dropped: 1 on a degraded-diversity success result.
- `uv run pytest tests/cli/test_coordinator_plan_check.py tests/cli/reflect` and `make lint` pass.
- Start state: none, launch path unchanged: src/superclaude/cli/coordinator.py:186

## Task 2: Tell the review step to write the fields

Depends on: Task 1

In `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 9.1, add one short paragraph for `--mode pre`: write `input_sha256.tasklist` as the full 64 characters and write every person flag as `true` or `false`, never leave one out. This relaxes nothing.

Acceptance criteria:
- The paragraph is in section 9.1; `make sync-dev` and `make verify-sync` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-reflect-protocol/SKILL.md:1
