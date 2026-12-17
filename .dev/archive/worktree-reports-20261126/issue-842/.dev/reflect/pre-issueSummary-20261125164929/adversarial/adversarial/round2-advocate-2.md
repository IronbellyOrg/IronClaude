# Round 2 Rebuttal: Variant 2 advocate (haiku, qa)

Persisted by the orchestrator from the agent's reply (adv-r2-v2).

## Scope-check finding (QA-1) and its remedy
Conceded: Variant 2's blanket restriction on changed paths is too broad. Pre-existing review material (for example untracked `.dev/issues/842/` and the reflect output folder) must not cause failure. The corrected remedy must distinguish task-created changes from existing work, and separately require the staged and committed paths to match the permitted set. Checking only staged paths would not show that the task avoided unrelated unstaged edits.
The requirement is present, not missing: plan:19 forbids extra creation and plan:41 names the staging set. The acceptance checks at plan:33 and plan:44 can still accept unrelated documentation changes. Instructions establish the obligation; incomplete checks do not establish compliance.
QA-1 grading: Blocking (Decision), 90% confidence. Correcting the checks changes which completion outcomes pass a named acceptance check that the plan rests on. It is not a "Missing" finding.

## Coverage finding (QA-2)
Read the matrix: reviewer-briefs/reviewer-2.md:7-14 has six rows without the implementation-worktree direction; line 27 requires reporting absent requirement-bearing spans. The cheatsheet location does not make an imperative non-binding: source.md:17 directs creation in the assigned implementation worktree rather than during review. The plan's line 29 already uses the repo-relative destination, so no implementation task is missing.
QA-2 is a real, narrow coverage-record omission (80%), but should be downgraded to a Note: adding the row changes no required behaviour or acceptance outcome.

## Remaining criticisms
Variant 1 gives better evidence of review breadth. Variant 2's shorter verdict is not evidence that it checked ordering or every constraint. Variant 1's newline, bookkeeping and merge observations are accurate though non-blocking; its ordering observation identifies confusing prose, not authorization to ignore "Before committing".

## Final per-point positions
- S-001: variant 1 - 85% - its verdict identifies more checked obligations with citations.
- C-001: variant 1 - 80% - accurate, harmless newline precision.
- C-002: variant 1 - 85% - explains mandatory bookkeeping rather than leaving the exception implicit.
- C-003: variant 1 - 80% - identifies confusing publication ordering that Variant 2 missed.
- C-004: variant 1 - 80% - correctly rejects a redundant unmerged-state requirement.
- C-005: variant 2 - 95% - identifies acceptance checks that can pass unrelated changes.
- C-006: split - 80% - the matrix omission exists, but no implementation requirement is absent.
- X-001: variant 2 - 90% - weak completion checks justify FAIL under the stated Decision rule.
- A-001: split - 95% - Constraints bind execution but do not automatically prove compliance (QUALIFY).

Recommendation of the advocate: keep Variant 2's FAIL for QA-1, correct its baseline-blind remedy, retain QA-2 only as a Note.
