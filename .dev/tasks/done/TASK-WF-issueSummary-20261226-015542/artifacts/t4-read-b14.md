FILE: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
LINES: 1049
RANGES: 1-500, 501-1000, 1001-1049
PLACES:
- 434 | Choose whether to drop the candidate or waive failures after the test limit is reached | "the owner decides (drop the candidate or waive); nothing was posted."
- 590 | Escalate the open blocking findings to the owner after the allowed fix cycles | "(if .escalate then \"ESCALATE \($cap)\" else empty end),"

FILE: src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh
LINES: 249
RANGES: 1-249
PLACES:
- none

FILE: src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
LINES: 35
RANGES: 1-35
PLACES:
- none

FILE: src/superclaude/skills/sc-release-testing-protocol/templates/evidence.md
LINES: 8
RANGES: 1-8
PLACES:
- none

FILE: src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md
LINES: 25
RANGES: 1-25
PLACES:
- none

FILE: src/superclaude/skills/sc-release-testing-protocol/templates/record.md
LINES: 19
RANGES: 1-19
PLACES:
- none

FILE: src/superclaude/skills/sc-release-testing-protocol/templates/result.md
LINES: 17
RANGES: 1-17
PLACES:
- none

FILE: src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md
LINES: 28
RANGES: 1-28
PLACES:
- none

FILE: src/superclaude/skills/sc-release-testing-protocol/templates/waiver.md
LINES: 5
RANGES: 1-5
PLACES:
- none

FILE: src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md
LINES: 90
RANGES: 1-90
PLACES:
- 29 | Present unresolved findings for the user's ruling when the fourth review fails | "the `## Escalation to the user` section (review 4, FAIL)"
- 55 | Stop at the review limit and escalate the open blocking findings to the user | "do not review; HALT and escalate to the user with the open blocking findings"
- 78 | Ask whether to start another review on the revised copy | "the question whether to start review N+1 as a new Task"

FILE: src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json
LINES: 58
RANGES: 1-58
PLACES:
- none

FILE: src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md
LINES: 15
RANGES: 1-15
PLACES:
- none

FILE: src/superclaude/skills/sc-swarm-wizard-protocol/SKILL.md
LINES: 212
RANGES: 1-212
PLACES:
- 48 | Ask for the missing review goal | "from `--goal`, ask Q1 from `refs/interview.md`."
- 50 | Ask for the missing review target | "If absent, ask Q2."
- 52 | Confirm the optional settings once | "### Optional (sensible defaults; confirm once)"
- 59 | Offer a practice run or help configuring real-model access | "WARN and fall back to offering a"
- 84 | Conduct the multiple-choice interview and collect the user's settings | "Conduct a short Socratic interview using `AskUserQuestion` (multiple-choice keeps it easy for a novice)."
- 88 | Present the plain-language review choices | "present the **plain-language \"I want to…\" options** from the"
- 95 | Ask which review focus to use when two fit equally | "If two lenses fit the goal equally, ask a"
- 143 | Request explicit approval before launching the real run | "**Ask for an explicit go-ahead**"
- 164 | Offer the recommended next command or another run with different settings | "Offer the next step as a copy-paste command"
- 192 | Offer a different review file or directory entry when the target is too small | "Offer to pick a different/bigger file or point at a directory entry."
- 193 | Offer a practice run or help setting up real-model access | "Offer a stub run now, or walk through `~/.aienv` setup"
- 194 | Confirm the chosen setting when requested settings conflict | "Pick the one that matches the user's intent and confirm."
- 196 | Offer to resume failed reviewers or retry the run | "Offer a `--resume` (skips succeeded workers) or a retry."
- 203 | Ask before launching a real run | "ask before launching."

FILE: src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md
LINES: 124
RANGES: 1-124
PLACES:
- none

FILE: src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md
LINES: 78
RANGES: 1-78
PLACES:
- 4 | Confirm the settings inferred from defaults | "infer the rest and confirm in one sentence."
- 12 | Ask the user to choose the review goal from the listed options | "`AskUserQuestion`, header \"Goal\", options (label → lens):"
- 23 | Confirm the review focus inferred from the user's free-text goal | "skip the menu and confirm"
- 24 | Ask which goal matters more when two review focuses fit | "If two fit equally (e.g. \"review and clean up\"), ask which matters"
- 29 | Ask which file or path to review | "Ask for the file or path."
- 35 | Ask whether to use real models or only a practice run | "`AskUserQuestion`, header \"Run type\":"
- 40 | Offer configuration help or a practice run when real-model access is missing | "if"
- 45 | Ask how many reviewers to use when the user wants to tune the count | "Only ask if they want to tune it."
- 48 | Ask whether to watch a live dashboard or run in the background | "## Q5 (optional) — Watch it live, or run in the background?"
- 55 | Ask whether an advanced run needs a custom prompt | "## Q6 (advanced only) — Custom prompt?"
- 77 | Confirm the mapped plan before building it | "After mapping, restate the plan in one plain sentence and confirm before building:"

FILE: src/superclaude/skills/sc-swarm-wizard-protocol/refs/run-monitor-summarize.md
LINES: 112
RANGES: 1-112
PLACES:
- 91 | Offer another run with different settings or the recommended next command | "Then offer: re-run with different settings, or run the recommended next command."
- 105 | Ask the operator to verify that the configured proxy exposes the required route | "ask them to verify `T2ProxyUrl` in `~/.aienv` exposes the chat-completions route."

FILE: src/superclaude/skills/sc-swarm-wizard-protocol/templates/summary.md
LINES: 40
RANGES: 1-40
PLACES:
- 21 | Ask whether to run the next step or repeat the review with different settings | "Want me to run that next step, or try the review again with different settings (more reviewers, a"

FILE: src/superclaude/skills/sc-sweep-protocol/SKILL.md
LINES: 66
RANGES: 1-66
PLACES:
- none

FILE: src/superclaude/skills/sc-task-protocol/SKILL.md
LINES: 416
RANGES: 1-416
PLACES:
- 78 | Prompt the user to override a low-confidence task classification | "If confidence <70%, add prompt:"
- 80 | Return the classification override question for a blocked unattended run | "with the `--compliance [tier]` override question in `blocked_question`."
- 161 | Put a conclusion that existing test expectations are wrong to the user for review | "it must be presented to the user for review."
- 235 | Ask the user to review a diagnosis that the tests are wrong before changing them | "Present to user for review. Do NOT auto-fix tests."
- 236 | Ask for specification or stakeholder review when the remedy targets documentation | "present to user for spec/stakeholder review."
- 243 | Return the review question for either blocked unattended review branch | "with the review question in `blocked_question`."
- 401 | Require user confirmation before proceeding with low classification confidence | "Proceed with <70% confidence without user confirmation"

FILE: src/superclaude/skills/sc-task-protocol/__init__.py
LINES: 1
RANGES: 1-1
PLACES:
- none
