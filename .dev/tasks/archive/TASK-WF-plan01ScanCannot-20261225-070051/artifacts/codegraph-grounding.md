# Codegraph grounding

## Run state

- index_state: fresh (Changes since index: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-25T07:01:20Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1779
- access: mcp
- tokens: graph:empty (the changed file is a bash script; shell scripts are not indexed, so every lookup for it used Grep and Read)

## Resolved symbols

All by Read of the whole file on 2026-12-25.

| Named in the source | Resolved to |
|---|---|
| the `--since` option, lines 12-19 | `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:12-19`: `RAW="${3:-72h}"`, `*h) SINCE_HOURS="${RAW%h}"` (line 15), `*d) SINCE_HOURS=$(( ${RAW%d} * 24 ))` (line 16), `*) SINCE_HOURS=72` (line 17) |
| uses of the value | line 60 (`-mmin "-$(( SINCE_HOURS * 60 ))"` in `recent_files`), line 126 (same arithmetic in `task_state`), line 147 (`"since_hours": $SINCE_HOURS`) |
| change into the project | line 26 (`cd "$PROJECT"`), after the option is read |
| recent-tasks search, line 126 | `find "$todo_dir" ... | head -5 | sed "s|$ABS_PROJECT/||"` with `todo_dir="$ABS_PROJECT/.dev/tasks/to-do"` (line 121) |
| the test file | `tests/unit/test_crash_recovery_bootstrap.py`: three tests; environment dictionary at lines 84-90; inherited environment at lines 59-60 |

## Dependents

Grep for `bootstrap_scan` in `src`, `tests`, `scripts`, `docs` and `plugins` (5 files):

| File | Use | Affected by this plan |
|---|---|---|
| `tests/unit/test_crash_recovery_bootstrap.py` | runs the script | yes: the new tests go here |
| `tests/unit/test_cli_install.py:212` | lists the script as an installed file | no: the file keeps its name and place |
| `src/superclaude/skills/sc-crash-recovery/SKILL.md:60, 140` | tells the agent to run the script; a non-zero exit already has a fallback row | no text change here (the skill text belongs to the fourth sub-issue) |
| `docs/developer-guide/session-memory.md:80` | cites lines 153-154 of the script | the cited line numbers shift if the script's line count changes; the file is outside the allowed folders, so it is a follow-up, unless the change keeps the line count |

No other caller of the script was found. An empty search is not proof of absence: installed copies under the home folder are out of reach of this plan by rule.

## Pre-check

Checked 2026-12-25 by Glob, Grep and Read (the script is not in the graph):

- Task 1: `tests/unit/test_crash_recovery_bootstrap.py` exists; lines 59-60 and 84-90 hold the two environment set-ups the task names.
- Task 2: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` exists; lines 3, 10, 12-19, 21 and 26 hold what the task names.
- Task 3: lines 121, 123-124 and 126 hold what the task names.
- Dependents no task names: `docs/developer-guide/session-memory.md:80` (line citation, named as a follow-up note in Task 3); `tests/unit/test_cli_install.py:212` and `SKILL.md:60, 140` need no change.
- Count: 3 tasks checked, 0 missing files, 0 unresolved names, 0 unnamed dependents that need a change.
