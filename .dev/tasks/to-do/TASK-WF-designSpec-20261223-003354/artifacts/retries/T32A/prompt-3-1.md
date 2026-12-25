Check one corrected document against the code.

Document: /home/coder/.cache/handoff-eval/handoff-1402-20261223/study/analysis-plan.md, the analysis plan of the handoff eval study of issue 1402. It will be hash-locked next, so every number and every statement of behaviour in it must match the code under /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/review/handoff/eval/ (and the roles file src/superclaude/cli/review/data/handoff-roles.default.json). Its source requirements are sections 7.3 to 7.7 of /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md; where the built code and those sections differ (for example the case generator plants 29 key facts), the code is what the study runs.

Do not trust the author.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is an adoption threshold that the code applies, or that section 7.7 requires, absent from the document?
2. false-claim: is a claim in the document false against live source?
3. harmful-effect: would following the document write, delete or expose something it must not?
4. quoted-constraint-breach: does it violate a quoted constraint of section 7.6?

Write one line per finding, or say there is none:
F32A.<j> ac=scope at=<path:line> anchor=<quoted text> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text>: <text>

Do not read .dev/troubleshoot/ or any retries/ folder other than this prompt.
