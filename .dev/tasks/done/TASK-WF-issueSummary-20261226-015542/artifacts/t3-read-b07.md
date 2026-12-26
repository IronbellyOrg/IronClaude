FILE: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md
LINES: 174
RANGES: 1-174
PLACES:
- none

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py
LINES: 1
RANGES: 1-1
PLACES:
- none

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md
LINES: 130
RANGES: 1-130
PLACES:
- none

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass1-surface-scan.md
LINES: 97
RANGES: 1-97
PLACES:
- 53 | Present uncertain files for a person's decision | "## Need Decision"

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass2-structural-audit.md
LINES: 107
RANGES: 1-107
PLACES:
- none

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/rules/pass3-cross-cutting.md
LINES: 91
RANGES: 1-91
PLACES:
- none

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/rules/verification-protocol.md
LINES: 92
RANGES: 1-92
PLACES:
- none

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh
LINES: 205
RANGES: 1-205
PLACES:
- none

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/templates/batch-report.md
LINES: 89
RANGES: 1-89
PLACES:
- none

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md
LINES: 122
RANGES: 1-122
PLACES:
- 28 | Present consolidation and uncertain-file decisions for human judgment | "### Requires Decision (needs human judgment)"
- 111 | Have the team rule on the items requiring decisions | "2. Review **Requires Decision** items with team"

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md
LINES: 70
RANGES: 1-70
PLACES:
- none

FILE: src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md
LINES: 104
RANGES: 1-104
PLACES:
- none

FILE: src/superclaude/skills/sc-cli-eval-protocol/SKILL.md
LINES: 233
RANGES: 1-233
PLACES:
- 39 | Ask whether to create a new test suite or run an existing one when the choice is missing | "STOP and ask if neither is present"
- 56 | Obtain confirmation before proceeding when a required source is missing or moved | "**Gate**: if the loader reports a missing/moved canonical source, surface it and confirm with the"
- 135 | Ask the user to select a test suite from a menu | "Present the suites as an `AskUserQuestion` menu (name — version — eval_count)."
- 143 | Ask the user to confirm the exact command and its settings before launching | "Before launching, confirm the EXACT invocation with the user: the suite (+ optional `--eval <id>`),"
- 151 | Ask whether the user wants a real run or the path that skips terminal-driven tests | "Make clear whether the user wants a real run (omit `--no-pty`) or the"
- 210 | Stop and ask which operation to perform when the selector is invalid | "| `$1` not create/run | STOP, ask which pipeline | None |"
- 211 | Obtain confirmation before continuing with a missing or moved source | "| Fresh-context source missing/moved | Surface as finding, confirm before proceeding | Do NOT use remembered value |"

FILE: src/superclaude/skills/sc-cli-eval-protocol/__init__.py
LINES: 1
RANGES: 1-1
PLACES:
- none

FILE: src/superclaude/skills/sc-cli-eval-protocol/refs/create-pipeline.md
LINES: 69
RANGES: 1-69
PLACES:
- none

FILE: src/superclaude/skills/sc-cli-eval-protocol/refs/eval-contracts.md
LINES: 62
RANGES: 1-62
PLACES:
- 28 | Ask the user to confirm the settings for the test run | "- **`eval run --suite <name>`** flags to confirm with the user: `--parallel` (default ~8, clamp 1..15),"

FILE: src/superclaude/skills/sc-cli-eval-protocol/refs/integration-map.md
LINES: 75
RANGES: 1-75
PLACES:
- none

FILE: src/superclaude/skills/sc-cli-eval-protocol/refs/run-pipeline.md
LINES: 85
RANGES: 1-85
PLACES:
- 18 | Present a menu for the user to choose a test suite | "- Build one menu option per suite: `\"<name> — v<version> — <eval_count> evals\"`."
- 26 | Ask the user to confirm the exact command before launching | "Confirm the EXACT command before launching. Flags to offer (from the Wave-0 digest):"
- 30 | Let the user choose how to handle the coverage check and whether to run or skip terminal-driven tests | "Surface the gotchas explicitly and let the user choose:"

FILE: src/superclaude/skills/sc-cli-eval-protocol/templates/run-report.md
LINES: 44
RANGES: 1-44
PLACES:
- none

FILE: src/superclaude/skills/sc-cli-eval-protocol/templates/suite-manifest.yaml
LINES: 48
RANGES: 1-48
PLACES:
- none

FILE: src/superclaude/skills/sc-closeout-protocol/LICENSE
LINES: 190
RANGES: 1-190
PLACES:
- none

FILE: src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md
LINES: 90
RANGES: 1-90
PLACES:
- none

FILE: src/superclaude/skills/sc-closeout-protocol/SKILL.md
LINES: 134
RANGES: 1-134
PLACES:
- none

FILE: src/superclaude/skills/sc-closeout-protocol/refs/done-check.md
LINES: 57
RANGES: 1-57
PLACES:
- 28 | Write the unresolved question for a person when the investigation cannot determine whether the issue is done | "Fill `unsettled:` (what could not be settled) and `question:` (the one question for a person)."

FILE: src/superclaude/skills/sc-closeout-protocol/refs/result.md
LINES: 77
RANGES: 1-77
PLACES:
- 34 | Print the unresolved question for a person in the returned result | "For `why=unclear` the sentence is followed by the verdict's `unsettled:` and `question:` lines, copied as they are"

FILE: src/superclaude/skills/sc-closeout-protocol/refs/settle.md
LINES: 201
RANGES: 1-201
PLACES:
- 47 | Print the question for a person after the explanation of an unresolved closeout | "For `unclear` the printing step follows the fixed sentence with the verdict's `unsettled` and `question` lines"

FILE: src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh
LINES: 237
RANGES: 1-237
PLACES:
- none

FILE: src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt
LINES: 12
RANGES: 1-12
PLACES:
- none

FILE: src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md
LINES: 18
RANGES: 1-18
PLACES:
- none

FILE: src/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md
LINES: 14
RANGES: 1-14
PLACES:
- 13 | Supply the question for a person when the closeout remains unclear | "question: <only with unclear_escalate: the one question for a person>"

FILE: src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md
LINES: 16
RANGES: 1-16
PLACES:
- none

FILE: src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md
LINES: 12
RANGES: 1-12
PLACES:
- none

FILE: src/superclaude/skills/sc-closeout-protocol/templates/result.md
LINES: 36
RANGES: 1-36
PLACES:
- none
