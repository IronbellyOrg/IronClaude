review: 2 of 3

Re-review of the repaired plan (surgical route, scoped to changed lines plus prior blockers). Saved by the orchestrator from the reflect-reviewer agent's messages (the reviewer cannot write files); nothing was changed except joining the two messages.

- CANDIDATE: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-012405/TASK-WF-designSpecR1-20261212-012405.md (sha256 9bb6b5fab57a08b18c52cc117a89fafbc68465d8f0a7de080537ab157def530d)
- BASELINE: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/archive/TASK-WF-designSpecR1-20261211-190727/TASK-WF-designSpecR1-20261211-190727.md (sha256 3c4ef2a63b1647baaf48de2c3233fe86ccee875c01449e9d1d75a601b74d518b)
- PRIOR: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/reflect/pre-designSpecR1-20261211191346/REPORT.md (sha256 d601be99b41542523f503d759fafe95e9b99522d6ff8ebc627d88275e8d98e2f), review 1 of 3
- Diff: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-012405/artifacts/review1/diff-w.txt

## Evidence block (message 1)

The diff has 6 changed hunks. Self-check done: every BEFORE quote was found in BASELINE and every AFTER quote in CANDIDATE, at the same line numbers (6, 36, 53, 74, 83, 180), so the roles are not swapped.

| Hunk | BEFORE (baseline) | AFTER (candidate) |
|---|---|---|
| line 6 | `slug: TASK-WF-designSpecR1-20261211-190727` | `slug: TASK-WF-designSpecR1-20261212-012405` |
| line 36 | `git log origin/integration --oneline -- scripts/set-draft-state.sh src/superclaude/skills/sc-pr-submit-protocol/SKILL.md src/superclaude/pr_submit/merge_guard.py` | `git log origin/integration --oneline -- src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh src/superclaude/skills/sc-pr-submit-protocol/SKILL.md src/superclaude/pr_submit/merge_guard.py` |
| line 53 | `- ./artifacts/preflight.md exists and states landed or open for 1153, 956 and 618, with the command output it came from.` | `- ./artifacts/preflight.md exists, states landed or open for 1153, 956 and 618 with the command output it came from, lists the git log origin/integration --oneline output for src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh, .../SKILL.md and src/superclaude/pr_submit/merge_guard.py, and states whether --read or the parsed read type changed on origin/integration.` |
| line 74 | `...a clean run at the highest round count releasing; a second release with no non-sync push...` | Same sentence with `a parameterized post_ready_outcome test group (overlapping true inputs for each adjacent pair of the five priorities, both rounds_left branches (fixable and capped), clean, pending, and each input set to None);` inserted before `a second release...` |
| line 83 | `- post_ready_outcome returns pending when any input is None, and post_ready_decision returns NOOP clean for a clean outcome and never returns RELEASE.` | `- post_ready_outcome returns pending when any input is None; a parameterized test group (overlapping true inputs for each adjacent pair of the five priorities, both rounds_left branches, clean, pending) fails when any two adjacent priorities are swapped in the function; post_ready_decision returns NOOP clean for a clean outcome and never returns RELEASE.` |
| line 180 | `- The bound scenario shows at most 1 + push_count ready calls on each of the three paths and ends with the fake PR a draft.` | `- The bound scenario shows at most 1 + push_count ready calls on each of the two paths (the auggie-fallback path and a CI-fix path), one test node id per path, and ends with the fake PR a draft.` |

## Per-blocker decisions

M1: resolved.
- Glob found src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh, so the new Task 1 pre-flight path (candidate line 36) is a real file. This is check (a).
- Candidate line 53 acceptance now requires the git log origin/integration --oneline output for that script, SKILL.md and merge_guard.py. It also requires a statement of whether --read or the parsed read type changed. A script-only change is now visible and the acceptance can no longer pass on a wrong "not landed".
- The path matches the one Task 4 uses at candidate line 111.

M2: resolved.
- Candidate line 74 (Task 2 test list) adds "a parameterized post_ready_outcome test group (overlapping true inputs for each adjacent pair of the five priorities, both rounds_left branches (fixable and capped), clean, pending, and each input set to None)".
- Candidate line 83 (acceptance) says the group "fails when any two adjacent priorities are swapped in the function". This matches the M2 repair wording.
- Check (b): source.md:181 gives the precedence as auto_merge_armed, head_moved, findings (findings_fixable when rounds_left, else findings_capped), pending, clean. Any None input gives pending. The new test list covers each adjacent pair, both rounds_left branches, clean, pending and None for each input. That matches section 4.5.
- Source section 8 (source.md:381) names "post_ready_outcome precedence and the None rule", which the plan now covers.
- Task 5's post_ready(outcome) (candidate lines 136 and 138) takes an already-chosen outcome, so it does not clash with Task 2's post_ready_outcome tests.

M3: resolved.
- Candidate line 180 now reads "on each of the two paths (the auggie-fallback path and a CI-fix path), one test node id per path".
- Task 7's body (candidate line 171) names the same two paths, and so does source.md:383 (F17). This is check (c).

## Check (d): no structural breakage
The diff shows only the six hunks. No checkbox, numbered line or Covers: line changed, and no REQ id changed. The only non-content change is the line 6 slug rename for the new package.
- return-contract.yaml names the old slug only in supersedes, and source.md:481 in "Replaces package". Both are correct.
- The old slug also appears in artifacts/old-plan.md, prior-findings.md and revision-log.md. Those are history records.

## Check (e): no new defect
- The swap test is meetable. There are five ordered priorities with clean as the default. The adjacent pairs are auto_merge_armed/head_moved, head_moved/findings, findings/pending and pending/clean.
- "One test node id per path" can be met by the two scenarios the Task 7 body already asks for.
- No changed line makes an acceptance unmeetable.

## New findings
None. There are no origin=changed or origin=unchanged findings.

## Follow-up candidates
None from this round. M4 to M26 are out of scope and were not regraded.

verdict: PASS

## What I covered
I read the diff file, all six changed hunks in candidate and baseline, and the merged findings M1 to M3 with their repair wording. I also read Task 2 (lines 66 to 83), Task 7 (lines 164 to 183), source sections 4.5 and 8, and Task 5's post_ready mentions. I ran Glob on the new pre-flight path, and Grep for slug and path references across the new package. I did not check M4 to M26.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior":"M1","status":"resolved"}
{"prior":"M2","status":"resolved"}
{"prior":"M3","status":"resolved"}
```
