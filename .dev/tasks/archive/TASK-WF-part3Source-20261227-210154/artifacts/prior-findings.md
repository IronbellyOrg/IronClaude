---
contract_version: 1.9.0
mode: pre
tasklist: .dev/tasks/to-do/TASK-WF-part3Source-20261227-204825/TASK-WF-part3Source-20261227-204825.md
spec: .dev/tasks/to-do/TASK-WF-part3Source-20261227-204825/source.md
status: success
verdict: FAIL
tier_used: 2
t2_engine_requested: panel
t2_engine_effective: legacy
finding_counts: {blocking: 2, label_high: 0, medium: 4, note: 1}
---

# Pre-build review of the part 3 plan (issue 1774)

## In plain words

Background: this reviews the plan for part 3, four low-severity faults in the code that checks the pull request monitor's setup.
What each answer does: No answer needed.
Risks: the plan as reviewed misses one test file that drives the changed code, and lets one new test pass without testing anything. Both are repaired before the plan is offered for approval.

## How the review ran

- Two reviewers: a small model (haiku, PASS, no findings, blind score 0.35) and a large one (opus, FAIL, blind score 0.65).
- The shared review panel could not be set up (one model tier had no available model), so the older two-reviewer rotation ran.
- The merging debate was shortened by the agent that ran it: one pass each, no rebuttals, no hidden-assumption check, no numeric scoring and no separate merge agent.
- Agreement between the reviews as reported by that agent: 0.83.

## Findings

| Id | Grade | Where | Fault | Fix |
|---|---|---|---|---|
| F1 | Blocking (Missing) | source.md:43; plan:22, 51, 53-60 | The source requires that callers of `write_report` in commands.py and tests still write under the probes folder. No task states it, and `tests/cli/reflect/test_contract_status_cli.py` (lines 236-286), which drives that caller, is in no task. | Add the criterion to Task 3 and name `uv run pytest tests/cli/reflect/test_contract_status_cli.py`. |
| F2 | Blocking (Missing) | source.md:22; plan:33 | The source says the new cases, the authorless one included, fail before the change. The plan asks that only of the first two. | Require all three to fail first; give the authorless entry a body containing "finding" or "issue", and say the declined branch ignores authorless entries too. |
| F3 | Medium | plan:30; source.md:19; src/superclaude/pr_submit/classifier.py:355 | The plan allows a copy of the thread selection rule and does not say what to do when the helper returns None. | Require the helper, say which completed review and identities to pass and how None is treated. |
| F4 | Medium | plan:30, 35 | The resolved-thread test need not include the matching inline comment; skipping replies and resolved comments without threads has no test. | Put the inline comment in that case; add reply and resolved-comment cases. |
| F5 | Medium | plan:40, 43-59 | No test for the missing repository or pull request number blockers, the candidate that cannot load, or fsync; flush is not stated. | Add the tests; say flush, then fsync, then rename. |
| F7 | Medium | plan:30; src/superclaude/pr_submit/classifier.py:460, 498-517 | The planned rule takes finding flags from any entry by an observed reviewer; the classifier reads them only from completed formal reviews and ignores inline comments when threads exist, so validation can then fail. | Limit the flag signal to reviews by the selected identity, or state that the mismatch is accepted. |
| F6 | Note | plan:40; tests/pr_submit/test_gate_helper_differentials.py:546 | Only one test is named as a differential test; the plan may mean it and the test at line 537. | Say "the stale differential test". |

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"other","anchor":"## Task 3: Remove the validation checks that cannot fail and anchor the report folder (C-0764, C-0765)","refs":[],"claim":"No task keeps the write_report callers writing under the probes folder, and test_contract_status_cli.py is never run."}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"other","anchor":"the first two fail before the change.","refs":[],"claim":"The authorless case is not required to fail before the change, against the source."}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","anchor":"(`_entry_has_findings`, and `_thread_findings` or the same selection rule it applies)","refs":[],"claim":"A copied thread rule is allowed and the helper's None return is not handled."}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","anchor":"A payload whose only reviewer thread is resolved does not give `findings`; one with an unresolved reviewer thread does.","refs":[],"claim":"The thread cases do not force the resolved and reply filtering to be tested."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","anchor":"`_atomic_write_text` (also used by `write_lock`) must `fsync` before the rename","refs":[],"claim":"No test for two blockers, the unloadable candidate or fsync; flush is not stated."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","anchor":"return `findings` when an entry written by an observed reviewer carries one of the signals","refs":[],"claim":"The flag rule is wider than the classifier's, so validation can fail on real evidence."}
{"id":"F6","severity":"MINOR","blocking":false,"category":"other","anchor":"keep the two stale differential tests failing when the hash comparison is removed.","refs":[],"claim":"Only one test is named as a differential test; the plan may mean it and the test at line 537."}
```
