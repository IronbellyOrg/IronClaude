# Re-review 1 card (reflect-reviewer, sonnet), saved by the orchestrator from the reviewer final message

**Verdict: FAIL.** B1 is resolved, but the repair added one new blocking defect in Task 3 (F1).

## B1: resolved

The defect was the word issue-pipeline (and the other pinned strings) in the launch prompt. The new Task 4 text no longer repeats a rule list. The only text it adds to the prompt is the call span, the short rule "plain words only; no tool or command names in the subject or body", and a sentence that a session without a Dispatch sends nothing. I checked that text against the pins:
- `tests/skills/test_issue_protocol.py:363` forbids issue-pipeline, gh issue, gh label, gh project and gh api in the rendered prompt. None of them appear.
- `tests/skills/test_issue_orca_worktree.py:1400` forbids `block:` and `<N>` in the rendered prompt. The span's `<N>` is replaced at render, and no `block:` is added.
- `tests/skills/test_turn_end_marker.py:30-40` scans for pause phrases such as "wait for approval" and "stop and ask". None are added.
- `tests/skills/test_worker_contract.py:3242` scans for git add, commit, push, merge and stash, and for gh pr and gh api. The added text has none.

## F1: new, blocking (Decision). Task 3 puts the five brief-banned tokens into the brief

- **What the plan says.** Plan line 60 tells the executor to state, in the `Report:` line of the brief, "never write the five tokens git commit, git push, /sc:implement, /task or /sc:pr-submit".
- **What the test refuses.** `tests/issue_pipeline/test_brief.py:270-273` asserts that none of those five tokens appear in the rendered brief for any governed level and stage. The only exception is `/sc:pr-submit` at full-submit.
- **How the plan contradicts itself.** Constraints at plan line 22 say "The brief must not contain the tokens git commit, git push, /sc:implement, /task or /sc:pr-submit (a test pins this)". Task 3's acceptance at plan line 63 requires `test_brief.py` to pass, and names that refusal test. An executor who spells the tokens out, as line 60 says, fails that acceptance check.
- **Affected action:** completing Task 3 and the test run at plan line 63.
- **Fix.** Drop the five-token sentence. The word rule "none of the words … git, gh …" already covers the case. I read the guard to confirm this. `launch-level-guard.sh:722-728` flags any git word in a command as MERGE, PUSH or COMMIT, so a body naming git is refused.
- **Why the repair introduced it.** It copied the "brief has no such ban" idea from the prior report without checking `test_brief.py`. That ban does exist, but only for these five tokens.

## F2: Medium, non-blocking. The prompt's short rule drops rules the brief keeps

The old Task 4 said to repeat Task 3's rules in short form. The new text repeats only the plain-words rule. The span hard-codes `--outcome succeeded`. The failed-or-blocked mapping and the "take ids from the preamble" rule are gone from the prompt.

A worker that reads only the prompt would send succeeded for a blocked result. Task 4's tests check span equality only, so nothing catches this.

Neither Task 3 nor Task 4 names `.claude`. The guard refuses any word that ends in `.claude` (`launch-level-guard.sh:593`), and the prior report listed it. Rare in practice.

## F3: Note. The new acceptance bullet is satisfiable only as a check of the added text

- **Existing prompt text.** The template already holds several of the banned strings. `git commit` and `git push` are at `launch-prompt.md:35`, `:53` and `:55`. `gh pr` is at `:50`. `orca` is at `:3`, inside the header comment that render drops.
- **Whole-prompt check.** A check over the whole prompt would fail on those lines whatever this task adds.
- **As written.** The bullet says "text added by this task", so it is satisfiable. "Only the call span has orca" holds in the rendered prompt.
- **What is missing.** The plan names no method for this check. Only the placeholder-equality test is mechanical. The pinned strings are covered by the existing whole-prompt tests, and the rest by reading the diff hunk.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): Task 3 tells the executor to state in the brief 'never write the five tokens git commit, git push, /sc:implement, /task or /sc:pr-submit'. tests/issue_pipeline/test_brief.py:270-273 refuses those tokens in every governed brief, the plan's own Constraints (line 22) say the brief must not contain them, and Task 3 acceptance (line 63) requires that test to pass. Affected action: completing Task 3. Fix: drop the five-token sentence; the word rule on git and gh already covers it.","refs":["TASK-WF-fixIssue1446AGov-20261218-034308.md:60","TASK-WF-fixIssue1446AGov-20261218-034308.md:22","TASK-WF-fixIssue1446AGov-20261218-034308.md:63"],"citations":[{"role":"plan","path":"/home/coder/workspaces/worktrees/IronClaude/issue-1446/.dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-034308/TASK-WF-fixIssue1446AGov-20261218-034308.md","line_start":60,"line_end":60},{"role":"plan","path":"/home/coder/workspaces/worktrees/IronClaude/issue-1446/.dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-034308/TASK-WF-fixIssue1446AGov-20261218-034308.md","line_start":22,"line_end":22},{"role":"spec","path":"/home/coder/workspaces/worktrees/IronClaude/issue-1446/tests/issue_pipeline/test_brief.py","line_start":270,"line_end":273}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: the repaired Task 4 repeats only the plain-words rule in the launch prompt. The failed/blocked to --outcome failed mapping and the take-ids-from-preamble rule are dropped, while the span hard-codes --outcome succeeded. Neither task names the .claude word the guard refuses (launch-level-guard.sh:593). No pinned test or named decision depends on these, so not blocking.","refs":["TASK-WF-fixIssue1446AGov-20261218-034308.md:60","TASK-WF-fixIssue1446AGov-20261218-034308.md:73"],"citations":[{"role":"plan","path":"/home/coder/workspaces/worktrees/IronClaude/issue-1446/.dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-034308/TASK-WF-fixIssue1446AGov-20261218-034308.md","line_start":73,"line_end":73},{"role":"spec","path":"/home/coder/workspaces/worktrees/IronClaude/issue-1446/src/superclaude/hooks/scripts/launch-level-guard.sh","line_start":593,"line_end":593}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the new acceptance bullet is satisfiable only as a check of the added text, because the template already holds git commit, git push and gh pr outside it. The plan names no method (for example reading the added hunk of the diff), and only the placeholder-equality part is mechanical.","refs":["TASK-WF-fixIssue1446AGov-20261218-034308.md:78","launch-prompt.md:35","launch-prompt.md:50"],"citations":[{"role":"plan","path":"/home/coder/workspaces/worktrees/IronClaude/issue-1446/.dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-034308/TASK-WF-fixIssue1446AGov-20261218-034308.md","line_start":78,"line_end":78},{"role":"spec","path":"/home/coder/workspaces/worktrees/IronClaude/issue-1446/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md","line_start":35,"line_end":55}]}
{"prior":"B1","status":"resolved"}
```

reviewer_model_self_report: claude-gw-tier1b[1m]

I did not run any test or the guard. The F1 conclusion comes from reading `test_brief.py` and the guard source. I did not re-check Task 5, or Task 3's byte-identical head-line claim.
