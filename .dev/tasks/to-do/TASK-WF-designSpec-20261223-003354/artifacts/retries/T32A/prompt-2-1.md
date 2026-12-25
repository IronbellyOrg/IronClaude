Review one small change for spec compliance.

Task brief: a coordinator ruling on the handoff eval (issue 1402), made before the study is locked. Its conditions, in order: AC1 accept exactly the one pair requested grok-4.7, served grok-4.7-build, in the handoff eval only, with no general rule that drops a suffix and no change to the shared evidence.same_model (src/superclaude/cli/review/decide/eval/evidence.py) that issue 917 uses. AC2 keep the raw served name in every record and name the pair in the eval's report. AC3 a test shows the pair passes and that grok-4.7-build-fast, grok-4.8-build and any other name for Grok still fail. AC4 put it in before the eval is locked and record it in the package's artifacts/t31-route-proof.md. AC5 the pair and its reason, with the precedent .dev/eval-workspaces/tasklist-review-panel/20261111-a1/probe/probe.json, are written in the analysis plan /home/coder/.cache/handoff-eval/handoff-1402-20261223/study/analysis-plan.md; artifacts/plan-changes.md marks plan lines 493, 496 and 497 as changed by the coordinator with the reason.
Package: /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/
Global constraints: the plan's "## Constraints" section (plan lines 14 to 28 of the .md file in the package).
Diff against the start snapshot: /tmp/review-issue1402/T32-diff.patch; read it, and read the live files under /home/coder/workspaces/worktrees/IronClaude/issue-1402. Check every place in the handoff eval where a served name is compared with a requested one, and report any that still rejects the pair or accepts more than the pair.

Both the diff and the analysis plan were edited after an earlier review; check them afresh.

Do not trust the implementer's report.

For each AC, mark it met or unmet with a `path:line` citation. Do not return a verdict.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this change added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Write one line per finding:
F32A.<j> ac=<AC1..AC5|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text>: <text>

Do not read the retry folders (<package>/artifacts/retries/) or .dev/troubleshoot/. Limit searches to src/, tests/, the package artifacts folder, the probe.json file and the analysis plan.
