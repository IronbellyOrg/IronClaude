# Plan review: issue 1420 stage 3, rewritten plan

# Merged plan review: stage 3 of issue 1420 (making the automated test run faster)

## In plain words

Background: two reviewers checked the written plan before any work started. One passed it and one failed it. After they debated, both sets of problems are merged here: the plan fails until the six blocking ones are fixed.

What each answer does: No answer needed.

Risks:
- As written, one test run in the plan would fail, and one existing test would be deleted against the plan's own rule.
- The before and after comparison could pass even though a test had gone missing.
- The trial experiments would end with no recorded keep or reject result.
- The measured runs could be of different versions of the code.
- The predicted speed rests on a wrong average, so the goal may be missed.

## Run

Before execution, Tier 2: analyzer (haiku) and qa (opus); panel engine refused (no tier5a model after excluding the executor class). Plan: .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-040531/TASK-WF-issue1420Stage3R-20261223-040531.md. Coverage: 0 labeled ids, 22 inferred rows, containment union 0.3636 (overstates the gap). Debate convergence 1.0 after both sides conceded; fault probe findings folded into M-02 to M-05. Measured by the orchestrator for M-06: `partition --shards 12 --json` gives group totals 484, 483, 281, then 260 (scripts/ci_selection.py:356), with one file in each of the first three groups.

## Verdict

FAIL: 6 blocking, 3 medium, 1 note.

## Findings

Paths: `plan` is `.dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-040531/TASK-WF-issue1420Stage3R-20261223-040531.md`. `stage2` is `.dev/tasks/done/TASK-WF-issue1420Stage2R-20261222-200827/artifacts`. Reviewer 1 is the analyzer review (variant 1); reviewer 2 is the quality review (variant 2, the base). Codes such as R2-01, A-001 and INV-001 are the source finding ids, kept for the record.

### M-01
- grade: blocking
- plan_ref: plan:85
- evidence_ref: tests/ci_support/test_selection_lane.py:25-34; scripts/ci_selection.py:369; stage2/t3-shard-count.md:31
- claim: tests/ci_support/test_selection_lane.py:25-34 requires more than one file in the first test group (shard 0). With 12 groups, that group holds one file.
- consequence: Task 5's test run and the pull request run fail.
- fix: Task 5 updates that test to require a non-empty sorted list, keeping the comparison with the lane command.
- provenance: reviewer 1 (R1-F1).

### M-02
- grade: blocking
- plan_ref: plan:73
- evidence_ref: tests/identity/test_workflow_aggregators.py:467-475
- claim: Task 4 deletes one case (the merge gate job, `test`) of a test that runs once per job name, against the plan's rule that no test is dropped.
- consequence: A test is removed outside the trial patches, against owner rule 3 and the plan constraint.
- fix: Keep the case: for the gate, remove nothing and assert the rules report no problem with `test` absent from the summary job's list of required jobs; keep the plan and shard cases.
- provenance: reviewer 1 (R1-F2); debate invariant probe (INV-004).

### M-03
- grade: blocking
- plan_ref: plan:192
- evidence_ref: scripts/ci_selection.py:1103-1112; stage2/hosted-measurement-handoff.md:57
- claim: Listing whole changed files as expected differences turns removed test ids into mere notes, so the comparison can pass with a dropped test.
- consequence: A "compare ok" result does not show that no test was dropped.
- fix: List from the two record folders every id present before and absent after; each needs a named reason, and an unexplained one stops the comparison.
- provenance: reviewer 2 (R2-01, graded medium there, blocking after debate); debate invariant probe (INV-001).

### M-04
- grade: blocking
- plan_ref: plan:193
- evidence_ref: .dev/brainstorms/20261222-060229-ci-py310-speedup/design-spec.md:128; .github/workflows/ci-trial.yml:86
- claim: Trial results have no per-test outcome comparison, results table or keep/reject decision, which design-spec.md:128 requires.
- consequence: The trials give no recorded result, and a single pair of runs could be read as a saving.
- fix: Save commands and folders; compare the two arms (runs without and with the patch) per test id; every id on one side only must match the strategy's left-out list or rename map; add a results table with keep or reject; state that one pair is indicative only.
- provenance: reviewer 2 (R2-02, graded medium there, blocking after debate); debate invariant probe (INV-003).

### M-05
- grade: blocking
- plan_ref: plan:190, plan:193
- evidence_ref: stage2/hosted-measurement-handoff.md:47
- claim: The three after runs and the trial arms target a moving branch, and nothing checks which commit ran.
- consequence: The samples could mix different commits.
- fix: Push the final commit to measure/ci-1420, dispatch all after runs and cut every trial branch from it, and check each run's headSha (the commit it ran).
- provenance: reviewer 2 (R2-06, graded note there, blocking after debate); debate invariant probe (INV-002).

### M-06
- grade: blocking
- plan_ref: plan:85
- evidence_ref: plan:85
- claim: Task 5 divides total work by the number of test groups, but three test groups hold one file each in a group (`partition --shards 12` totals: 484, 483, 281, 260...).
- consequence: The prediction and the reason for choosing 12 rest on a wrong average.
- fix: Predict from the heaviest group, using both the timing record (484 worker-seconds) and the hosted logs (355); state that the first misses the goal; name splitting the two heavy files as the next step if the hosted run misses.
- provenance: raised in the debate, by neither reviewer card (A-001).

### M-07
- grade: medium
- plan_ref: plan:95
- evidence_ref: .pre-commit-config.yaml:9-25
- claim: Commit hooks may alter the saved patch files (unproven).
- consequence: `git apply` could reject a committed patch.
- fix: The hand-over checks that each committed patch applies (`git apply --check`) before use.
- provenance: reviewer 2 (R2-04).

### M-08
- grade: medium
- plan_ref: plan:77
- evidence_ref: .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-040531/artifacts/timing-evidence.md:3
- claim: Task 4 needs a saved set of records from a split run; none exists, and the criterion does not require the result to be ok.
- consequence: The implementer stops, or two identical failures pass.
- fix: Allow a hand-made complete set and require `check summary: ok` in both trees.
- provenance: reviewer 2 (R2-05).

### M-09
- grade: medium
- plan_ref: plan:190
- evidence_ref: stage2/hosted-measurement-handoff.md:47
- claim: The folders the results are saved into are not created.
- consequence: The first save fails.
- fix: Add `mkdir -p` in the hand-over.
- provenance: reviewer 2 (R2-06, graded note there; its folder half, medium after debate).

### M-10
- grade: note
- plan_ref: plan:193
- evidence_ref: stage2/hosted-measurement-handoff.md:68
- claim: Patched test lists (manifests) are verified in Tasks 8 to 10 but not again before the hosted run.
- consequence: A stale test id fails first on the hosted run.
- fix: Run `trials --verify` on each trial branch.
- provenance: reviewer 2 (R2-03, graded medium there, note after debate).

## Citation check

25 citations re-read, 24 verified, 1 dropped (M-04, ci-trial.yml line 86 only names the uploaded record). M-01 to M-06 stand. The 12-group totals were not re-run by the checker; the saved stage 2 prediction supports the two largest groups.

## Grounding gaps

None.
