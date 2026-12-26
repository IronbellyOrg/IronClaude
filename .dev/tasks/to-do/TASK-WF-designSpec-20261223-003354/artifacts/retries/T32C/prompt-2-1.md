Review one change to the handoff eval (issue 1402) for spec compliance, before its study is locked.

Task brief. Rulings of the owner and the coordinator, all 2026-12-23:
AC1: the owner said "remove glm 5.4 from all testing": glm-5.4 is a judge in no pair and a model in no combination, sweep or probe, the past rows whose glm-5.3 the id map turns into glm-5.4 included; those are listed as not tested by that order; no other model is put in its place inside a combination. The plan requires at least 15 combinations of different models; two rows of the same past report were added for that (P20, P21) under the plan's rule OD-14 option B (search the inventory further first).
AC2: the judges are chosen by the rule already in use (two model families, not the writer or a reviewer of the arm, the first two such models by name); qwen4-max is not brought in.
AC3: the current-panel control C1 gets no judge rating; the exception names C1 only; any other combination without two judges of two families still stops with an error, with a test for both; the report prints "not rated" with the reason in one sentence, never "0 of 0"; the analysis plan records it as a departure, with the sentence that the study cannot say whether a combination keeps the reasons behind decisions better than the current panel does.
AC4: a reply refused as past its time limit because of the harness (our reruns) is a fault: the run is INVALID, not scored 0; a model too slow in its own try still counts against it.
AC5: the freeze also covers the judge code (eval/judge.py), the file with part of the rewrite instruction (handoff/assemble.py) and the call-validity rules (decide/eval/evidence.py), and a test shows an edit to each fails verify.
AC6: the owner approved one exception line in tests/skills/test_model_alias_policy.py for the Haiku agent, marked "for the study only, owner 2026-12-23, replaced by the slot name before the merge".

Requirements background: sections 7.3 to 7.7 of /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md.
Diff against the start snapshot: /tmp/review-issue1402/T32C-diff.patch; read it, and read the live files under /home/coder/workspaces/worktrees/IronClaude/issue-1402.
The analysis plan to be locked: /home/coder/.cache/handoff-eval/handoff-1402-20261223c/study/analysis-plan.md (its arms: /home/coder/.cache/handoff-eval/handoff-1402-20261223c/study/arms.json). Check every number and every statement of behaviour in it against the code.
Also read artifacts/plan-changes.md in the package /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/.

Look in particular for: a place where glm-5.4 can still be called during the study; a run that is scored 0 or counted against a model although the harness made it late, or excluded although the model was too slow; a run without judges that stops nothing or stops the wrong thing.

The diff, the analysis plan and plan-changes.md were edited after an earlier review; check them afresh.

Do not trust the implementer's report.

For each AC, mark it met or unmet with a `path:line` citation. Do not return a verdict.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this change added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Write one line per finding:
F32C.<j> ac=<AC1..AC6|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text>: <text>

Do not read any retries/ folder other than this prompt, or .dev/troubleshoot/. Limit searches to src/, tests/, .dev/brainstorms/, the package artifacts folder, the past report named in eval/data/past-panels.json and the study folder.
