4a6a5933423d51719ec3c9796ddc6b6f353018f5
Review one small fix for spec compliance.

Task brief: an amendment to Task 21 "Add the study freeze and verify" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md. The requirement is section 7.6 of /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md: "eval freeze writes freeze.json" over, among others, "all briefs (summarizer, assembler, reviewer, reviser, judge)". The plan's file list left out the judges' brief. AC1: the freeze covers the judge prompt the eval sends (src/superclaude/cli/review/handoff/eval/data/judge-prompt.md), so an edit after a final freeze makes verify fail, and a test shows it. AC2: nothing else about freeze or verify changes.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Diff against the start snapshot: /tmp/review-issue1402/T21A-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402. Check whether any other brief or prompt that a model reads during the study is still outside the freeze, and report it as a finding.

Do not trust the implementer's report.

For each AC, mark it met or unmet with a `path:line` citation. Do not return a verdict.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this fix added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Write one line per finding:
F21A.<j> ac=<AC1|AC2|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text>: <text>

Do not read the retry folders (<package>/artifacts/retries/) or .dev/troubleshoot/. Limit searches to src/, tests/ and .dev/brainstorms/.
