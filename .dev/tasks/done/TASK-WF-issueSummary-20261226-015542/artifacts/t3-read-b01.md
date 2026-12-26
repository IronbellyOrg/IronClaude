FILE: src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
LINES: 486
RANGES: 1-486
PLACES:
- none

FILE: src/superclaude/skills/ccsession-tag/README.md
LINES: 1104
RANGES: 1-500, 501-1000, 1001-1104
PLACES:
- 339 | question | "entry."), then waits for you to type the number it names (`Type 3 to delete them,"
- 433 | question | "The session-name question is asked **only when Claude starts with no task, no"
- 565 | decisions | "says `'COORD-<RepoName>' is already running` and holds the process id. Go to"
- 646 | question | "The question itself is `ccsession --ask [<hint>]`: it prints the list and the"

FILE: src/superclaude/skills/ccsession-tag/SKILL.md
LINES: 46
RANGES: 1-46
PLACES:
- 42 | question | "`--apply` lists what it will delete and asks you to type the number; with no"

FILE: src/superclaude/skills/ccsession-tag/ccsession-models.json
LINES: 185
RANGES: 1-185
PLACES:
- none

FILE: src/superclaude/skills/ccsession-tag/ccsession-orca
LINES: 306
RANGES: 1-306
PLACES:
- 226 | decisions | "echo "[ccsession] Go to that terminal, or end process $holder if it is stale, then start again, or set CCSESSION_NAME or pass --name to use another name.""
- 251 | question | "answer=$("$CCSESSION" --ask "$hint") || rc=$?"

FILE: src/superclaude/skills/ccsession-tag/ccsession.env.example
LINES: 31
RANGES: 1-31
PLACES:
- none

FILE: src/superclaude/skills/ccsession-tag/hooks/session-name.sh
LINES: 245
RANGES: 1-245
PLACES:
- none

FILE: src/superclaude/skills/ccsession-tag/hooks/session-start.sh
LINES: 52
RANGES: 1-52
PLACES:
- none

FILE: src/superclaude/skills/ccsession-tag/install.sh
LINES: 199
RANGES: 1-199
PLACES:
- none
