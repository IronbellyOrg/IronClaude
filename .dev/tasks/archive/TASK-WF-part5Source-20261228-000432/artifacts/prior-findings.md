---
contract_version: "1.9.0"
status: success
verdict: FAIL
finding_counts: {blocking: 1, label_high: 1, medium: 1, note: 2}
---

# Pre-build review of the rewritten part 5 plan (issue 1774)

## In plain words

Background: second review, of package TASK-WF-part5Source-20261228-000057.
What each answer does: No answer needed.
Risks: as reviewed, the plan would break one test outside its own checks. It is repaired before approval.

## How the review ran

One reviewer (opus, analyzer). No debate, calibration or evidence validator agent ran.

## Findings

| Id | Grade | Fault | Fix |
|---|---|---|---|
| F1 | Blocking (Missing) | Task 1 moves line 72 of poll-ci-checks.sh, which docs/testing/release/a6-baseline.md pins by number, so tests/skills/test_release_testing_baselines.py fails. The plan names neither file and limits edits to src/ and tests/. | Let Task 1 update the baseline line number (and the rule sentence at its line 9), add that test to Task 1's checks, allow that one docs file in Constraints and give it a pull request body line. |
| F2 | Medium: | In a clone whose fetch rule omits the base branch and that has no origin/<base> reference, probe-merge.sh refuses today and goes on after the change; step 10(c) of refs/conflict-mechanical.md then compares against the reference the probe wrote, so the sentence that every new rule only refuses or skips more is false and a rewritten base is not seen. | Let Task 2 use the same full fetch form in step 10(c) of refs/conflict-mechanical.md, and remove that item from the known notes. |
| F3 | Note: | The docstring of tests/pr_submit/test_pre_pr_checks.py still describes the fallback. | none |
| F4 | Note: | A fixed-wording reply is not posted again on a reopened thread. | none |

## Findings block

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"other","anchor":"Edit under `src/superclaude/` and `tests/` only, never under `.claude/`.","refs":["docs/testing/release/a6-baseline.md:28","tests/skills/test_release_testing_baselines.py:82"],"claim":"Task 1 moves a script line that a release baseline file pins by number; the plan omits that file and its test."}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","anchor":"Every new rule only refuses or skips more than today.","refs":["src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:181"],"claim":"The base check after the probe compares against the reference the probe wrote in a narrowed clone."}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","anchor":"and any sentence of `refs/ci-poll.md` that describes the fallback","refs":["tests/pr_submit/test_pre_pr_checks.py:6"],"claim":"A test docstring still describes the fallback."}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","anchor":"describe the skip in `refs/thread-reply.md`","refs":["src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md:118"],"claim":"A fixed reply is not repeated on a reopened thread."}
```
