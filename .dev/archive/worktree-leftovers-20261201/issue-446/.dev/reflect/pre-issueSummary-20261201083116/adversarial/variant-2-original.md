persona: qa
model_class: haiku

# Reviewer 2 card

Verdict: FAIL

## Deviations

1. Drift, labelled MEDIUM by the reviewer, graded by the reviewer "Blocking (Missing)". Location: plan TASK-WF-issueSummary-20261201-082915.md:47 (Tasks 2 and 3, lines 47-58). Task 2 pins five phrases and Task 3 checks the old sentence and the no-mutation wording. Nothing pins re-checking after every wait, continuing as soon as the lock disappears, the rule against raising the bound for long hooks, or the ban on environment changes to Orca calls. Removing those instructions from the revised contract would leave every planned check passing. The spec requires a contract test for those requirements (source.md:11). The checker only searches for listed phrases (tests/skills/test_worker_contract.py:896-902).

## Coverage-matrix note (reviewer's own grade: note)

The eight inferred rows omit these requirement-bearing spans, all covered by the plan's constraints and wording: preserving WC-9 git-write restrictions (source.md:19); no unrelated routing-guide changes (source.md:23); lock age is a hint, not proof a writer crashed (source.md:26); preserve the adjacent helper's refusal and keep the normative-only scope (source.md:27-32). INF-008 cites source line 19; the reviewer says line 20.

## Checked and found no defect

- Task 1 wording includes the wait schedule, per-wait check, immediate continuation, path, age, caveat and lock protections (plan :28-38).
- Plan preserves WC-9 git-write restrictions and the WC-5 mapping (plan :19-22).
- Keeping the WC-9 heading phrase first agrees with the checker's same-line rule (test :896-902, plan :47-52).
- Reference alignment, citation check, targeted tests, lint, sync and three-file scope check are named (plan :63-89).

Runtime results unverified (no commands run).
