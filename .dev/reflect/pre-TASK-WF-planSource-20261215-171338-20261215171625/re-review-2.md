review: 1 of 3

# Review of the owner-ordered revision TASK-WF-planSource-20261215-183917 (reflect-reviewer, sonnet class; saved by the orchestrator from the agent's returned text, condensed)

A fresh review loop for an owner-ordered change (no prior blocking findings). Candidate: `.dev/tasks/to-do/TASK-WF-planSource-20261215-183917/TASK-WF-planSource-20261215-183917.md` (sha256 f28478b0731052a09eb198c58beb09379541b04eb1e2855e17f89453b4cc4909). Baseline: `.dev/tasks/archive/TASK-WF-planSource-20261215-174847/TASK-WF-planSource-20261215-174847.md` (sha256 38d807c5a1bf27e4a053b8dc38331111f3f5415d69dfb89fb0715c97de9eaffd). Evidence block: the coordinator's `diff -w` output, kept in the package as `artifacts/plan.diff`. Scope: the Goal, the Constraints, the new Task 15, the renumbered Tasks 16 and 17 and their `Depends on` lines.

Order implemented (owner, 2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run".

## Result: no blocking finding

1. Task 15 does what the order asks: the handoff document from the old agent's own session log (non-empty, before anything is closed), then the close by the coordinator, then a second terminal-list read, then the start inside the Run, in the written order.
2. Every repository fact cited was read and is true: `WORKER-CONTRACT.md` Closure clause :463, Run rule :464, the O9 sentence :330, the Terminal settlement sentence :476; the test helpers `_bullet` (:5669), `_post_merge_block` (:6136), `_closure_clause_is_unchanged` (:6866), `test_closure_clause_text_is_unchanged` (:6884), the O9 row (:5342), the settlement pins (:6236, :6523); and `_duty` in `tests/skills/test_issue_handoff_agreement.py` (:41).
3. The additive edits can keep every pinned test passing: a bullet after the Closure clause leaves the `_duty` text unchanged, `_bullet` still finds one line per start, the new bullet is outside the Post-merge block, and the pinned phrases stay as substrings. No unpassable acceptance bullet was found. (Reasoned from the test text; no test was run.)
4. The widened rule keeps H5, the claim session and the closeout terminal separate; a failed close starts nothing, so two agents cannot appear on that path.
5. Renumbering holds: tasks 1 to 17 contiguous, every `Depends on` names a lower task, no checkbox or numbered lines, REQ ids only on `Covers:` lines, nothing else changed except the slug.

## Follow-up candidates (Medium and Note; never repaired by a fix cycle)
- M1 (Medium): the old Closure clause sentences "never closes a terminal whose handle is unrecorded" and "never takes a handle from a list filter" stay while condition (a) takes the handle from a worktree list; the added sentence should say the restart close clause is the exception to those two sentences.
- M2 (Medium): the claim-session exclusion has no operational test in conditions (a) to (f); a lone claim session would satisfy "exactly one old agent is live". Add a condition that no unsettled handoff of that worktree records the handle.
- M3 (Medium): the handoff document is a snapshot of a log the running agent keeps writing, and an open ask or permission prompt closes with the tab (conversation context, not worktree files, can be lost). Require the log unchanged between writing the document and the close (or regenerate once) and record any open ask in the run note.
- M4 (Medium): the text covers a failed close but not a failed or lost-reply `worker-start` after the old tab is closed, so "never left without an agent" is false in that case; state a single report, keep the document and no retry loop.
- N1 (Note, caused by the renumbering): Task 10 still says "the coordinator rules (Task 15)"; the restart rules are now Task 16 (the sentence becomes printed command text).
- N2 (Note): the "three quoted phrases of the owner's order" are not listed in the plan.
- N3 (Note): the clause added to the Terminal settlement sentence must not contain the string `orca terminal close` (it sits inside the Post-merge block and `test_closure_clause_text_is_unchanged` requires the string to be absent there).

Not checked: no test was run; Tasks 1 to 14 beyond the renumbering references; whether `/sc:handoff` can find a live agent's log through the tab-record layout (Task 2's fact, unchanged).

verdict: PASS

scoped PASS: changed lines + prior blockers; 3 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id":"M1","severity":"MAJOR","blocking":false,"category":"consistency","anchor":"the handle comes from the `orca terminal list --worktree path:<exact path> --json` read made in this wake","refs":["src/superclaude/core/WORKER-CONTRACT.md:463","tests/skills/test_issue_handoff_agreement.py:122"],"claim":"origin=changed. Task 15 keeps the Closure clause sentences 'never closes a terminal whose handle is unrecorded' and 'never takes a handle from a list filter' while condition (a) takes the handle from a list filter, so the contract contradicts itself unless the added sentence excepts those two sentences."}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"safety-boundary","anchor":"the claim session of a handoff (H5 and the Closure clause keep governing it)","refs":["src/superclaude/core/WORKER-CONTRACT.md:454","src/superclaude/core/WORKER-CONTRACT.md:463"],"claim":"origin=changed. The claim-session exclusion has no operational test in conditions (a) to (f): a lone claim session satisfies 'exactly one old agent is live' and could be closed without the H5 idle check. Add a condition that no unsettled handoff of that worktree records the handle."}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"data-loss","anchor":"no idle check is required, because the owner's order closes a still-running agent","refs":[".dev/issues/1399/revision-1-owner-order.md"],"claim":"origin=changed. The handoff document is a snapshot of a log the running agent keeps writing, and an open ask or permission prompt closes with the tab. Require the log to be unchanged between writing the document and the close (or regenerate once) and record any open ask in the run note. Worktree files are not lost; conversation context can be."}
{"id":"M4","severity":"MINOR","blocking":false,"category":"completeness","anchor":"so the worktree is never left without an agent and never holds two","refs":["src/superclaude/core/WORKER-CONTRACT.md:457"],"claim":"origin=changed. The text covers a failed close but not a failed or lost-reply worker-start after the old tab is closed, which leaves the worktree with no agent. State a single report, keep the handoff document, and no retry loop."}
{"id":"N1","severity":"MINOR","blocking":false,"category":"stale-reference","anchor":"the coordinator rules (Task 15) decide which listed worktrees get a new agent","refs":[".dev/tasks/to-do/TASK-WF-planSource-20261215-183917/TASK-WF-planSource-20261215-183917.md:165"],"claim":"origin=changed (caused by the renumbering; the line itself is unchanged). The restart rules are now Task 16, so this Task 10 sentence, which becomes printed command text, names the wrong task."}
{"id":"N2","severity":"MINOR","blocking":false,"category":"wording","anchor":"the three quoted phrases of the owner's order","refs":[".dev/issues/1399/revision-1-owner-order.md"],"claim":"origin=changed. The three phrases to pin are not named, so the implementer must choose them; list them in the plan."}
{"id":"N3","severity":"MINOR","blocking":false,"category":"test-trap","anchor":"saying that the restart close clause is the one other use of it, keeping each pinned phrase word for word","refs":["tests/skills/test_worker_contract.py:6866","tests/skills/test_worker_contract.py:6879"],"claim":"origin=changed. The clause added to the Terminal settlement sentence sits inside the Post-merge block, so it must not contain the string 'orca terminal close', or test_closure_clause_text_is_unchanged fails. The plan does not say so."}
{"prior": "none", "status": "no prior blocking finding in this loop"}
```
