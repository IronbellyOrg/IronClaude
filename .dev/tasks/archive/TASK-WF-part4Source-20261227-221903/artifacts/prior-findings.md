---
contract_version: 1.9.0
mode: pre
status: success
verdict: FAIL
tier_used: 2
t2_engine_requested: panel
t2_engine_effective: legacy
finding_counts: {blocking: 2, label_high: 1, medium: 2, note: 2}
---

# Pre-build review of the part 4 plan (issue 1774)

## In plain words

Background: review of the plan for part 4, low-severity faults in the monitor's core files.
What each answer does: No answer needed.
Risks: as reviewed, the plan could still report checks as clean for an unidentified commit. It is repaired before approval.

## How the review ran

- Two reviewers: opus (analyzer, blind score 0.67) and haiku (QA, 0.65). Both failed the plan.
- The shared review panel could not be set up (no model for one tier), so the older two-reviewer rotation ran.
- The merge was done by one agent without a debate between advocates.

## Findings

| Id | Grade | Where | Fault | Fix |
|---|---|---|---|---|
| F1 | Blocking (Missing) | plan:42-46, 77; source.md:34 | The task that changes `--timeout` has no Start state bullet; it sits on Task 5. | Move it to Task 2. |
| F2 | Blocking (Decision) | plan:31; source.md:20; src/superclaude/pr_submit/ci.py:37-46 | An empty list or non-dict payload can return clean with `wait_sha` given and no `head_sha`. | With `wait_sha` and no `head_sha` return polling; add both failing-before cases. |
| F3 | Medium | plan:31; src/superclaude/pr_submit/ci.py:18-20 | Where a path starts is not stated. | State it; test attached text and a web address. |
| F4 | Medium | src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:291; src/superclaude/pr_submit/recovery.py:69-74 | A skill sentence about re-drives becomes wrong for fix and ci pushes. | Limit both to sync and merge in Task 3. |
| F5 | Note | src/superclaude/pr_submit/merge_guard.py:15-17, 37-39 | Docstring and comment describe the old import rule. | Update in Task 5. |
| F6 | Note | src/superclaude/pr_submit/loop_guard.py:19-20 | A plain import of one constant fails lint. | Re-export it explicitly. |

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"other","anchor":"- Start state: none, launch path unchanged: src/superclaude/pr_submit/fsm.py:151","refs":[],"claim":"The task changing the --timeout flag has no Start state bullet."}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"other","anchor":"An empty list and a non-dict payload keep today's answers.","refs":[],"claim":"Both can return clean with wait_sha given and no head_sha, against the source."}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","anchor":"Judge the whole path: the pattern must not match the tail of an absolute path.","refs":[],"claim":"The start of a path is not defined."}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","anchor":"For `sync` and `merge` keep today's rule.","refs":[],"claim":"The skill sentence about re-drives is not updated."}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","anchor":"correct the import rule in the module docstring of `conflicts.py`","refs":[],"claim":"merge_guard.py docstring is not updated."}
{"id":"F6","severity":"MINOR","blocking":false,"category":"other","anchor":"each keeping its existing public names","refs":[],"claim":"HARD_CAP_MAX_ROUNDS needs an explicit re-export."}
```
