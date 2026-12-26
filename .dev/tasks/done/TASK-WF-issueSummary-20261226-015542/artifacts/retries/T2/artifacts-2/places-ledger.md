# Places ledger (issue 919)

One row per candidate place. Disposition is an entry id (P-n) or `ruled out:` with a reason.

| file | line | found by | disposition |
|---|---|---|---|
| src/superclaude/commands/adversarial.md | 68 | --interactive; helper | P-1 |
| src/superclaude/commands/adversarial.md | 100 | --interactive | ruled out: a usage example that only shows the flag; the pause it switches on is entry P-1 (line 68) |
| src/superclaude/commands/adversarial.md | 136 | --interactive | ruled out: a usage example that only shows the flag; the pause it switches on is entry P-1 (line 68) |
| src/superclaude/commands/adversarial.md | 160 | --interactive | ruled out: a rule that refuses the flag when no person is present, so nothing is asked here |
| src/superclaude/commands/adversarial.md | 186 | user decision | ruled out: a rule about what the command will not do (override a person's decisions); no question is put here |
| src/superclaude/commands/agent.md | 29 | helper | P-2 |
| src/superclaude/commands/agent.md | 42 | helper | P-3 |
| src/superclaude/commands/auggie-review.md | 54 | helper | P-4 |
| src/superclaude/commands/auggie-review.md | 68 | helper | P-4 |
| src/superclaude/commands/auggie-review.md | 156 | helper | P-4 |
| src/superclaude/commands/auggie-review.md | 166 | helper | ruled out: a rule about what the command will not do (start the follow-up chain by itself); the confirmation it protects is entry P-4 (line 156) |
| src/superclaude/commands/brainstorm.md | 38 | --interactive | ruled out: the usage line that only lists the flag; the pause it switches on is entry P-5 (line 60) |
| src/superclaude/commands/brainstorm.md | 60 | --interactive; helper | P-5 |
| src/superclaude/commands/brainstorm.md | 155 | --interactive | ruled out: a rule that refuses the flag when no person is present, so nothing is asked here |
| src/superclaude/commands/brainstorm.md | 178 | helper | P-6 |
| src/superclaude/commands/business-panel.md | 129 | user approval | ruled out: a rule about what the command will not do (act on decisions without approval); the stop of this file is its question-driven mode, entry P-32 |
| src/superclaude/commands/cleanup.md | 22 | --interactive | ruled out: the usage line that only lists the flag; the file does not say what the flag asks, and its approval stop is entry P-7 |
| src/superclaude/commands/cleanup.md | 86 | --interactive | ruled out: a usage example that only shows the flag; the file does not say what the flag asks |
| src/superclaude/commands/cleanup.md | 105 | --interactive | ruled out: a rule that refuses the flag when no person is present, so nothing is asked here |
| src/superclaude/commands/cleanup.md | 133 | helper | P-7 |
| src/superclaude/commands/cleanup.md | 142 | prompt user; helper | P-7 |
| src/superclaude/commands/cleanup.md | 143 | prompt user; helper | P-7 |
| src/superclaude/commands/cleanup.md | 144 | prompt user; helper | P-7 |
| src/superclaude/commands/cli-eval.md | 26 | helper | P-8 |
| src/superclaude/commands/cli-eval.md | 27 | helper | P-9 |
| src/superclaude/commands/cli-eval.md | 38 | helper | P-8 |
| src/superclaude/commands/cli-eval.md | 52 | helper | P-8 |
| src/superclaude/commands/cli-eval.md | 53 | helper | P-9 |
| src/superclaude/commands/cli-eval.md | 85 | confirm with the user | ruled out: the rule for runs with no person present; it says the menu and the confirmation are not shown there, and those two stops are entries P-8 and P-9 |
| src/superclaude/commands/coordinator.md | 43 | DECISION NEEDED; helper | P-10 |
| src/superclaude/commands/design.md | 57 | asks the user | ruled out: a rule that says the run never asks the user because of the code index |
| src/superclaude/commands/issue.md | 19 | helper | P-11 |
| src/superclaude/commands/iteration-clickup.md | 15 | helper | P-12 |
| src/superclaude/commands/iteration-clickup.md | 30 | helper | P-12 |
| src/superclaude/commands/iteration-clickup.md | 50 | helper | P-12 |
| src/superclaude/commands/iteration-plan.md | 14 | helper | P-13 |
| src/superclaude/commands/iteration-plan.md | 50 | DECISION NEEDED | P-14 |
| src/superclaude/commands/iteration-plan.md | 57 | DECISION NEEDED; helper | P-14 |
| src/superclaude/commands/iteration-plan.md | 58 | helper | P-13 |
| src/superclaude/commands/pr-submit.md | 58 | y/n | P-34 |
| src/superclaude/commands/recommend.md | 48 | helper | P-15 |
| src/superclaude/commands/reflect.md | 208 | yes / no | ruled out: an example inside a code block; the offer it shows is entry P-16 (line 302) |
| src/superclaude/commands/reflect.md | 223 | yes / no | ruled out: an example inside a code block; the offer it shows is entry P-16 (line 302) |
| src/superclaude/commands/reflect.md | 263 | yes/no | ruled out: the rule for runs with no person present; it says the yes or no prompt is not shown there |
| src/superclaude/commands/reflect.md | 302 | helper | P-16 |
| src/superclaude/commands/release-split.md | 32 | --interactive | ruled out: a usage example that only shows the flag; the pause it switches on is entry P-17 (line 55) |
| src/superclaude/commands/release-split.md | 55 | --interactive; helper | P-17 |
| src/superclaude/commands/release-split.md | 79 | --interactive | ruled out: a usage example that only shows the flag; the pause it switches on is entry P-17 (line 55) |
| src/superclaude/commands/release-split.md | 117 | --interactive | ruled out: a rule that refuses the flag when no person is present, so nothing is asked here |
| src/superclaude/commands/release-split.md | 118 | helper | ruled out: the rule for runs with no person present; it says these questions are not put to a person there, and the questions themselves are steps of the skill the command hands over to |
| src/superclaude/commands/release-testing.md | 58 | DECISION NEEDED; helper | P-18 |
| src/superclaude/commands/release-testing.md | 70 | DECISION NEEDED | P-18 |
| src/superclaude/commands/spec-panel-stoprule.md | 45 | ask the user; helper | P-22 |
| src/superclaude/commands/spec-panel-stoprule.md | 136 | helper | ruled out: the mode prints a list of teaching questions as its report; the step does not wait for an answer and puts no decision to the person |
| src/superclaude/commands/spec-panel-stoprule.md | 215 | y/n | ruled out: the search term matched inside other words on a line about test cases; the line asks nothing |
| src/superclaude/commands/spec-panel-stoprule.md | 270 | helper | P-23 |
| src/superclaude/commands/spec-panel.md | 36 | ask the user; helper | P-19 |
| src/superclaude/commands/spec-panel.md | 127 | helper | ruled out: the mode prints a list of teaching questions as its report; the step does not wait for an answer and puts no decision to the person |
| src/superclaude/commands/spec-panel.md | 206 | y/n | ruled out: the search term matched inside other words on a line about test cases; the line asks nothing |
| src/superclaude/commands/spec-panel.md | 260 | asks the user; helper | P-20 |
| src/superclaude/commands/spec-panel.md | 261 | helper | P-21 |
| src/superclaude/commands/swarm-wizard.md | 28 | helper | P-24 |
| src/superclaude/commands/swarm-wizard.md | 29 | helper | P-24 |
| src/superclaude/commands/swarm-wizard.md | 31 | helper | P-25 |
| src/superclaude/commands/swarm-wizard.md | 84 | helper | P-26 |
| src/superclaude/commands/task.md | 95 | prompt user; helper | P-27 |
| src/superclaude/commands/task.md | 173 | present to user | ruled out: the rule for runs with no person present; it says these stops are not put to a person there, the confidence question is entry P-27 and the other stops are steps of the skill the command hands over to |
| src/superclaude/commands/troubleshoot.md | 33 | ask the user; helper | P-28 |
| src/superclaude/commands/troubleshoot.md | 54 | helper | P-29 |
| src/superclaude/commands/troubleshoot.md | 71 | helper | P-29 |
| src/superclaude/commands/troubleshoot.md | 79 | helper | P-29 |
| src/superclaude/commands/troubleshoot.md | 176 | yes/no; helper | ruled out: the rule for runs with no person present; it says the two questions are not put to a person there, and they are entries P-28 and P-29 |
| src/superclaude/commands/troubleshoot.md | 192 | helper | P-29 |
| src/superclaude/commands/troubleshoot.md | 197 | helper | ruled out: a rule about what the command will not do (change code without the flag and a confirmation); the confirmation it protects is entry P-29 |
| src/superclaude/commands/troubleshoot.md | 209 | helper | P-29 |
| src/superclaude/commands/troubleshoot.md | 214 | helper | P-29 |
| src/superclaude/commands/worktrees.md | 19 | helper | P-30 |
| src/superclaude/commands/worktrees.md | 23 | helper | P-30 |
| src/superclaude/commands/worktrees.md | 42 | helper | P-30 |
| src/superclaude/commands/worktrees.md | 79 | helper | P-30 |
| src/superclaude/commands/worktrees.md | 86 | helper | ruled out: a rule about what the command will not do (let the coordinator act before the person's yes); the yes it protects is entry P-30 |
| src/superclaude/skills/ccsession-tag/README.md | 1104 | STOP and ask |  |
| src/superclaude/skills/ccsession-tag/session_keep.py | 1111 | input( |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 304 | --interactive |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 335 | user approval; --interactive |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 347 | --interactive |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 526 | user decision |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 1875 | AskUserQuestion; --interactive |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 1884 | --interactive |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 1890 | AskUserQuestion |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 1901 | AskUserQuestion |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 1912 | AskUserQuestion |  |
| src/superclaude/skills/sc-adversarial-protocol/SKILL.md | 1924 | AskUserQuestion |  |
| src/superclaude/skills/sc-adversarial-protocol/refs/artifact-templates.md | 294 | yes/no |  |
| src/superclaude/skills/sc-adversarial-protocol/refs/artifact-templates.md | 356 | --interactive |  |
| src/superclaude/skills/sc-adversarial-protocol/refs/debate-protocol.md | 270 | user approval |  |
| src/superclaude/skills/sc-auggie-review-protocol/SKILL.md | 470 | DECISION NEEDED; yes/no |  |
| src/superclaude/skills/sc-auggie-review-protocol/SKILL.md | 476 | DECISION NEEDED; ask the user |  |
| src/superclaude/skills/sc-auggie-review-protocol/SKILL.md | 477 | DECISION NEEDED |  |
| src/superclaude/skills/sc-auggie-review-protocol/refs/auggie-prompts.md | 83 | y/n |  |
| src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md | 56 | AskUserQuestion; yes/no |  |
| src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md | 98 | ask the user |  |
| src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md | 135 | ask the user |  |
| src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md | 164 | AskUserQuestion |  |
| src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 93 | --interactive |  |
| src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 135 | DECISION NEEDED; --interactive |  |
| src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 279 | --interactive |  |
| src/superclaude/skills/sc-brainstorm-protocol/SKILL.md | 284 | --interactive |  |
| src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md | 99 | --interactive |  |
| src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md | 101 | --interactive |  |
| src/superclaude/skills/sc-cli-eval-protocol/SKILL.md | 4 | AskUserQuestion |  |
| src/superclaude/skills/sc-cli-eval-protocol/SKILL.md | 39 | DECISION NEEDED; STOP and ask |  |
| src/superclaude/skills/sc-cli-eval-protocol/SKILL.md | 133 | AskUserQuestion |  |
| src/superclaude/skills/sc-cli-eval-protocol/SKILL.md | 135 | AskUserQuestion |  |
| src/superclaude/skills/sc-cli-eval-protocol/SKILL.md | 141 | AskUserQuestion |  |
| src/superclaude/skills/sc-cli-eval-protocol/SKILL.md | 211 | confirm before |  |
| src/superclaude/skills/sc-cli-eval-protocol/refs/eval-contracts.md | 28 | confirm with the user |  |
| src/superclaude/skills/sc-cli-eval-protocol/refs/run-pipeline.md | 4 | AskUserQuestion |  |
| src/superclaude/skills/sc-cli-eval-protocol/refs/run-pipeline.md | 16 | AskUserQuestion |  |
| src/superclaude/skills/sc-cli-eval-protocol/refs/run-pipeline.md | 24 | AskUserQuestion |  |
| src/superclaude/skills/sc-coordinator-protocol/SKILL.md | 31 | DECISION NEEDED |  |
| src/superclaude/skills/sc-coordinator-protocol/SKILL.md | 105 | DECISION NEEDED |  |
| src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md | 8 | DECISION NEEDED |  |
| src/superclaude/skills/sc-coordinator-protocol/refs/watch.md | 38 | outstanding decisions |  |
| src/superclaude/skills/sc-crash-recovery/SKILL.md | 56 | confirm before |  |
| src/superclaude/skills/sc-crash-recovery/SKILL.md | 132 | confirm before |  |
| src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py | 71 | input( |  |
| src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py | 107 | input( |  |
| src/superclaude/skills/sc-git-protocol/refs/submodule.md | 48 | DECISION NEEDED; STOP and ask |  |
| src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py | 2503 | confirm before |  |
| src/superclaude/skills/sc-implement-protocol/SKILL.md | 212 | asks the user |  |
| src/superclaude/skills/sc-implement-protocol/refs/commit-step.md | 89 | DECISION NEEDED |  |
| src/superclaude/skills/sc-implement-protocol/refs/commit-step.md | 100 | DECISION NEEDED; STOP and ask |  |
| src/superclaude/skills/sc-implement-protocol/refs/ledger.md | 141 | ask the user |  |
| src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md | 76 | ask the user |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 93 | prompt the user |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 137 | y/n |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 209 | asks the user |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 225 | asks the user |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 264 | prompt the user |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 281 | user decision |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 284 | asks the user |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 288 | prompt the user |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 345 | y/n |  |
| src/superclaude/skills/sc-implement-protocol/refs/qa.md | 385 | user approval |  |
| src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py | 767 | input( |  |
| src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py | 779 | input( |  |
| src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py | 1065 | input( |  |
| src/superclaude/skills/sc-issue-protocol/SKILL.md | 4 | AskUserQuestion |  |
| src/superclaude/skills/sc-issue-protocol/refs/create.md | 129 | AskUserQuestion |  |
| src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py | 352 | input( |  |
| src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py | 495 | input( |  |
| src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py | 917 | ask the user |  |
| src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 24 | DECISION NEEDED |  |
| src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 28 | DECISION NEEDED |  |
| src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 37 | DECISION NEEDED |  |
| src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md | 54 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md | 53 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md | 53 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md | 91 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md | 8 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md | 3 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md | 11 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py | 8 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py | 114 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py | 1629 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py | 1707 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py | 1917 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py | 27 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py | 34 | DECISION NEEDED |  |
| src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py | 25 | DECISION NEEDED |  |
| src/superclaude/skills/sc-pm-protocol/SKILL.md | 32 | y/n |  |
| src/superclaude/skills/sc-pm-protocol/SKILL.md | 52 | y/n |  |
| src/superclaude/skills/sc-post-release-protocol/SKILL.md | 410 | ask the user |  |
| src/superclaude/skills/sc-post-release-protocol/SKILL.md | 456 | ask the user |  |
| src/superclaude/skills/sc-post-release-protocol/SKILL.md | 461 | DECISION NEEDED |  |
| src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 323 | y/n |  |
| src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 353 | y/n |  |
| src/superclaude/skills/sc-pr-submit-protocol/SKILL.md | 359 | y/n |  |
| src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md | 45 | y/n |  |
| src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md | 45 | y/n |  |
| src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md | 78 | y/n |  |
| src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md | 99 | y/n |  |
| src/superclaude/skills/sc-reflect-protocol/SKILL.md | 389 | yes/no |  |
| src/superclaude/skills/sc-reflect-protocol/SKILL.md | 391 | yes/no |  |
| src/superclaude/skills/sc-reflect-protocol/SKILL.md | 1145 | ask user |  |
| src/superclaude/skills/sc-reflect-protocol/SKILL.md | 1486 | ask user |  |
| src/superclaude/skills/sc-reflect-protocol/refs/deviation-taxonomy.md | 143 | ask user |  |
| src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md | 115 | yes/no |  |
| src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md | 136 | yes / no |  |
| src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md | 151 | yes/no |  |
| src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md | 155 | yes/no |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 5 | --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 162 | --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 177 | prompt user |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 183 | --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 185 | --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 209 | --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 228 | prompt user; --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 260 | --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 374 | prompt user; --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 444 | --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/SKILL.md | 445 | --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/refs/adversarial-integration.md | 52 | --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/refs/adversarial-integration.md | 117 | prompt user; --interactive |  |
| src/superclaude/skills/sc-release-split-protocol/refs/adversarial-integration.md | 137 | --interactive |  |
| src/superclaude/skills/sc-release-testing-protocol/SKILL.md | 89 | DECISION NEEDED |  |
| src/superclaude/skills/sc-release-testing-protocol/SKILL.md | 95 | DECISION NEEDED |  |
| src/superclaude/skills/sc-release-testing-protocol/SKILL.md | 110 | DECISION NEEDED |  |
| src/superclaude/skills/sc-release-testing-protocol/SKILL.md | 119 | DECISION NEEDED |  |
| src/superclaude/skills/sc-release-testing-protocol/SKILL.md | 145 | DECISION NEEDED |  |
| src/superclaude/skills/sc-release-testing-protocol/SKILL.md | 175 | DECISION NEEDED |  |
| src/superclaude/skills/sc-release-testing-protocol/refs/run.md | 47 | DECISION NEEDED |  |
| src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md | 7 | AskUserQuestion |  |
| src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md | 81 | AskUserQuestion |  |
| src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md | 84 | AskUserQuestion |  |
| src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md | 3 | AskUserQuestion |  |
| src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md | 12 | AskUserQuestion |  |
| src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md | 35 | AskUserQuestion |  |
| src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md | 77 | confirm before |  |
| src/superclaude/skills/sc-task-protocol/SKILL.md | 235 | present to user |  |
| src/superclaude/skills/sc-task-protocol/SKILL.md | 236 | present to user |  |
| src/superclaude/skills/sc-task-protocol/SKILL.md | 243 | present to user |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 59 | ask the user |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 92 | AskUserQuestion |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 209 | AskUserQuestion |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 215 | ask the user |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 216 | AskUserQuestion |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 544 | AskUserQuestion |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 588 | yes/no |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 589 | yes/no |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 593 | ask the user |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 649 | AskUserQuestion |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 667 | ask user |  |
| src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md | 704 | y/n |  |
| src/superclaude/skills/sc-troubleshoot-protocol/refs/hardening-output-contract.md | 5 | AskUserQuestion |  |
| src/superclaude/skills/sc-troubleshoot-protocol/refs/primitive-differential.md | 17 | y/n |  |
| src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md | 25 | yes/no |  |
| src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md | 48 | yes / no |  |
| src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md | 177 | DECISION NEEDED |  |
| src/superclaude/skills/sc-validate-tests-protocol/SKILL.md | 456 | user approval |  |
| src/superclaude/skills/sc-workflow-protocol/refs/remediation.md | 124 | DECISION NEEDED |  |
| src/superclaude/commands/research.md | 124 | review of Task 2 | P-31 |
| src/superclaude/commands/business-panel.md | 67 | review of Task 2 | P-32 |
| src/superclaude/commands/explain.md | 104 | review of Task 2 | P-33 |
