FILE: src/superclaude/commands/pm.md
LINES: 112
RANGES: 1-112
PLACES:
- none

FILE: src/superclaude/commands/post-release.md
LINES: 123
RANGES: 1-123
PLACES:
- none

FILE: src/superclaude/commands/pr-submit.md
LINES: 132
RANGES: 1-132
PLACES:
- none

FILE: src/superclaude/commands/recommend.md
LINES: 154
RANGES: 1-154
PLACES:
- 48 | Clarify an ambiguous objective, then stop for the answer. | "If the objective stays ambiguous, it asks one question and stops."

FILE: src/superclaude/commands/reflect.md
LINES: 315
RANGES: 1-315
PLACES:
- 302 | Ask whether to proceed with planning the fixes after publishing the audit, subject to the explicit confirmation requirement. | "**With `--remediate` flag**: After REPORT.md, offer the Tier 3 remediation chain."

FILE: src/superclaude/commands/release-pipeline.md
LINES: 28
RANGES: 1-28
PLACES:
- none

FILE: src/superclaude/commands/release-prep.md
LINES: 87
RANGES: 1-87
PLACES:
- none

FILE: src/superclaude/commands/release-split.md
LINES: 150
RANGES: 1-150
PLACES:
- 55 | Confirm whether to continue between phases when interactive mode is enabled. | "Pause for user confirmation between phases"
- 118 | Ask how to proceed when the agreement score falls between 0.5 and 0.59 in interactive mode. | "The convergence band that would prompt in interactive mode (0.5 to 0.59)"

FILE: src/superclaude/commands/release-testing.md
LINES: 100
RANGES: 1-100
PLACES:
- 58 | Ask the owner how to proceed after two failed fix rounds, or obtain the owner's words for a waiver. | "it ends its message with a last line that starts exactly `DECISION NEEDED:` and holds the question, placed after the result block."

FILE: src/superclaude/commands/release.md
LINES: 90
RANGES: 1-90
PLACES:
- none

FILE: src/superclaude/commands/research.md
LINES: 154
RANGES: 1-154
PLACES:
- none

FILE: src/superclaude/commands/spec-panel-stoprule.md
LINES: 496
RANGES: 1-496
PLACES:
- 45 | Ask which release the improved technical design should cover when the release is missing. | "If `target_release` is empty or absent, ask the user to specify the target release before proceeding."
- 136 | Put expert questions about understanding, purpose, assumptions and alternatives to the user in Socratic mode. | "Output: a sequence of expert-attributed questions designed to elicit reflection rather than provide answers"
- 270 | Put unresolved blocking findings to the user after the review limit is reached. | "at most 3 fix cycles (4 reviews), then escalate to the user with the open blocking findings"

FILE: src/superclaude/commands/spec-panel.md
LINES: 488
RANGES: 1-488
PLACES:
- 36 | Ask which release the improved technical design should cover when the release is missing. | "If `target_release` is empty or absent, ask the user to specify the target release before proceeding."
- 127 | Put expert questions about understanding, purpose, assumptions and alternatives to the user in Socratic mode. | "Output: a sequence of expert-attributed questions designed to elicit reflection rather than provide answers"
- 260 | Ask once per review loop whether to open issues for the non-blocking findings. | "the session that ran the review asks the user once per loop whether to open an issue for them and creates none without the user's answer"
- 261 | Put unresolved blocking findings to the user after the review limit is reached. | "at most 3 fix cycles (4 reviews), then escalate to the user with the open blocking findings"

FILE: src/superclaude/commands/swarm-wizard.md
LINES: 100
RANGES: 1-100
PLACES:
- 28 | Ask what to review and why when the goal was not supplied. | "`--goal` pre-seeds it; otherwise the wizard asks."
- 29 | Ask for the target file or path when it was not supplied. | "Yes — gathered in the interview if absent"
- 31 | Stop and ask for clarification or missing prerequisites when the review choice is ambiguous, the target is unsuitable, or real-run settings are missing. | "**STOP** and ask (do not guess) when: the goal is ambiguous between two lenses, the target is missing or"
- 84 | Ask for permission before launching the run. | "ask before launching;"

FILE: src/superclaude/commands/sweep.md
LINES: 76
RANGES: 1-76
PLACES:
- none

FILE: src/superclaude/commands/task.md
LINES: 200
RANGES: 1-200
PLACES:
- 95 | Ask the user to choose the required checking level when classification confidence is below 70 percent. | "If confidence <0.70, prompt user: "Override with `--compliance [tier]`""

FILE: src/superclaude/commands/test.md
LINES: 121
RANGES: 1-121
PLACES:
- none
