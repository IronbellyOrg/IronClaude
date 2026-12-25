**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment 17 of 17. The auggie pass did not run.**

### plugins-docs L16. Plugin commands activate skills that the plugin copy does not contain
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `plugins/superclaude/commands/brainstorm.md:141` (api-contract)
- Evidence:
```markdown
> Skill sc:brainstorm-protocol
```
- Why: plugins/superclaude/skills/ holds only seven folders (confidence-check, sc-closeout-protocol, sc-git-protocol, sc-implement-protocol, sc-recommend, sc-spec-panel-stoprule-protocol, sc-workflow-protocol). The plugin commands brainstorm, task, pm and reflect each hand off to a skill that is not among them (sc-brainstorm-protocol, sc-task-protocol, sc-pm-protocol, sc-reflect-protocol). On an install that only has the plugin copy, these four commands stop at their activation step because the skill cannot be found.
- Fix: Either copy the four skill folders into plugins/superclaude/skills/ or remove the four commands from the plugin copy, and add a test that every 'Skill sc:<name>' line in a plugin command resolves to a plugin skill folder.
- Orchestrator check: plugins/superclaude/skills holds only the seven folders named, and plugins/superclaude/commands/brainstorm.md:141, task.md:159, pm.md:52 and reflect.md:140 hand off to sc-brainstorm-protocol, sc-task-protocol, sc-pm-protocol and sc-reflect-protocol, which exist only under src/superclaude/skills. Lowered from medium: no working path delivers a plugin-only install (no manifest folder, Makefile:607 marks build-plugin broken, and src/superclaude/cli/install_commands.py:147-158 uses the plugin commands only when the package commands folder is missing).

### plugins-docs L17. Thirteen plugin commands are old versions, five untouched since May
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `plugins/superclaude/commands/troubleshoot.md:3` (docs)
- Evidence:
```markdown
description: "Diagnose and resolve issues in code, builds, deployments, and system behavior"
```
- Why: The plugin troubleshoot command is 100 lines and has no skill hand-off, while the source is 226 lines and hands off to sc-troubleshoot-protocol, so the two give different behaviour under the same command name. analyze, design, document and test were also last changed on 2026-05-22 in the plugin and months later in the source; brainstorm, business-panel, cleanup, explain, reflect, research, spec-panel and task differ too. Only six commands are held equal by a test.
- Fix: Refresh the 13 commands from src/superclaude/commands/ or delete the ones the plugin is not meant to carry; keep the one deliberate difference in spec-panel.md.
- Orchestrator check: cmp shows exactly the 13 named plugin commands differ from src/superclaude/commands; plugins/superclaude/commands/troubleshoot.md is 100 lines with no skill hand-off, the source is 226 lines with 'Skill sc:troubleshoot-protocol' at line 84, and git log gives 2026-05-22 as the last plugin change for analyze, design, document, test and troubleshoot. src/superclaude/commands/README.md:9 names the six commands held equal.

### plugins-docs L18. Plugin hook registration is far behind the source and points outside the plugin
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `plugins/superclaude/hooks/hooks.json:8` (api-contract)
- Evidence:
```json
"command": "~/.claude/hooks/session-init.sh",
```
- Why: The plugin file is 154 lines against 252 in src/superclaude/hooks/hooks.json. It has no Stop or SessionEnd section, and lacks the registrations for block-detached-background.sh, ask-format-check.sh, sc-recommend-phase0.sh, worker-stop-guard.sh and pragmatic-subagent.js; it also still marks freshness-subagent-start.sh as async, which the source made synchronous so it can inject the Bash inspection policy. Every command path is under ~/.claude/hooks/, a folder only 'superclaude install' fills, so a plugin-only install registers hooks whose scripts are not there.
- Fix: Regenerate the plugin hooks.json from the source file (or delete it and let the build copy the source), and decide whether plugin hook paths should use the plugin root instead of ~/.claude/hooks.
- Orchestrator check: plugins/superclaude/hooks/hooks.json is 154 lines against 252 in the source, has no Stop or SessionEnd section, lacks the five registrations named (and the ccsession-tag ones), and still has async true at line 136 where src/superclaude/hooks/hooks.json:194-195 has none; every path is under ~/.claude/hooks. Lowered from medium: the 'plugin-only install registers missing scripts' consequence is hypothetical, because nothing in the repository builds or installs the plugin copy today.

### plugins-docs L19. Plugin copy of the read tracker can leave a torn record and nothing ever trims the log
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `plugins/superclaude/hooks/scripts/freshness-post-read.sh:42` (data-integrity)
- Evidence:
```bash
jq -nc --arg ts "$NOW_ISO" --argjson tu "$NOW_UNIX" --arg sid "$SESSION_ID" \
```
- Why: The plugin copy streams jq output straight into reads.jsonl, so an interrupted write (for example a full disk) leaves a partial line with no newline and the next append joins onto it. The source builds the whole line first and writes it with one printf. The plugin copy of freshness-session-start.sh also lacks the start-up compaction that drops corrupt lines and trims to seven days, so the file grows without bound and, together with the plugin edit gate, one bad line keeps blocking edits. Graded medium and not higher because the plugin copy is not the path 'superclaude install' uses.
- Fix: Copy the source versions of freshness-post-read.sh, freshness-file-changed.sh and freshness-session-start.sh into the plugin folder.
- Orchestrator check: plugins/superclaude/hooks/scripts/freshness-post-read.sh:42-45 streams jq straight into reads.jsonl while the source (lines 50-53) builds the line and writes it with one printf; the plugin freshness-session-start.sh (97 lines, read in full) has no compaction, which the source has at lines 24-45, and the plugin freshness-file-changed.sh:37 has the same whole-file jq. Lowered from medium: the torn write needs an interrupted append and the plugin copy is not run by any install path.

### plugins-docs L20. Plugin copy of the edit gate blocks creating new files and fails closed on one corrupt log line
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh:70` (correctness)
- Evidence:
```bash
if [ "$LAST_READ_TS_UNIX" -le 0 ] 2>/dev/null; then
```
- Why: When no earlier Read of the target is recorded the plugin copy always blocks with exit 2, so a Write that creates a brand-new file is refused with 'You have not Read ...' although the file cannot be read. The source copy allows the call when the path does not exist. The lookup at lines 60-62 also feeds the whole reads.jsonl to one jq run, so a single torn line stops the stream and every later record is hidden, which blocks edits that were preceded by a valid Read; the source parses line by line with 'fromjson? // empty'.
- Fix: Copy src/superclaude/hooks/scripts/freshness-pre-edit.sh over the plugin file and remove it from the drift list.
- Orchestrator check: plugins/superclaude/hooks/scripts/freshness-pre-edit.sh:70-72 blocks whenever no Read is recorded, with no file-exists test, and lines 60-62 run one jq over the whole reads.jsonl; src/superclaude/hooks/scripts/freshness-pre-edit.sh:66-68 and 82-84 parse line by line and allow a create. Lowered from medium because the plugin hooks.json points at ~/.claude/hooks, which superclaude install fills from the source copy, so nothing runs this plugin script.

### plugins-docs L21. Plugin copy of the subagent counter builds a file path from an unchecked session id
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh:11` (security)
- Evidence:
```bash
BG_FILE="$STATE_DIR/bg-agents/$SESSION_ID.txt"
```
- Why: session_id is read from the hook input with jq and placed in a path with no check, then the script writes to that path and to '<path>.lock'. A session id that contains '../' makes the hook create or overwrite a file outside ~/.claude/state/bg-agents. The source copy rejects any id with characters outside A-Z, a-z, 0-9, dot, underscore and hyphen; the plugin copy never got that guard, and it also blocks on flock with no time limit where the source waits 0.2 seconds. The id normally comes from Claude Code itself, so this is a missing hardening step, not a known exploit.
- Fix: Copy src/superclaude/hooks/scripts/freshness-subagent-start.sh over the plugin file, and apply the same id check in the other plugin freshness scripts that build per-session paths.
- Orchestrator check: plugins/superclaude/hooks/scripts/freshness-subagent-start.sh:10-11 puts session_id into the path unchecked and line 18 uses flock with no time limit; the source has the character check at lines 16-18 and 'flock -w 0.2' at line 25. Lowered from medium: it is a missing hardening step on a script nothing runs, the write is only a counter into a '.txt' path, and the source freshness-pre-edit.sh:39 and freshness-post-read.sh:31 build per-session paths with no check either, so the source is not uniformly guarded.

### plugins-docs L22. Command name cleanup script cannot find its project root and always exits 1
- Severity: **low** (reviewer grade medium; claude reviewer + independent verifier agent re-read (both))
- File: `plugins/superclaude/scripts/clean_command_names.py:38` (correctness)
- Evidence:
```python
if (current_dir / "plugin.json").exists():
```
- Why: The script looks for a file named plugin.json in plugins/superclaude, plugins and the repository root. The only tracked manifest is .claude-plugin/plugin.json, so none of the three folders matches and the script raises FileNotFoundError and returns 1 on every run. Even with a root found, it would process '<root>/commands', which at the repository root is the stale sc-*.md folder and not plugins/superclaude/commands.
- Fix: Delete the script (nothing calls it) or make it take the commands folder as an argument.
- Orchestrator check: plugins/superclaude/scripts/clean_command_names.py:33-42 looks for plugin.json in plugins/superclaude, plugins and the repository root; none of the three exists (the only manifest is .claude-plugin/plugin.json), so main() at lines 156-158 prints the error and returns 1, and line 141 would use '<root>/commands'. Lowered from medium: no code calls the script (only two file listings in tests/unit/test_cli_install.py and a README name it), so it is dead code that fails safely before writing anything.

### plugins-docs L23. Cleanup script removes every line that starts with name:, not only the frontmatter one
- Severity: **low** (reviewer grade low; claude reviewer + independent verifier agent re-read (both))
- File: `plugins/superclaude/scripts/clean_command_names.py:57` (correctness)
- Evidence:
```python
name_pattern = re.compile(r"^\s*name\s*:\s*.*$", re.MULTILINE | re.IGNORECASE)
```
- Why: The docstring and the comment say the pattern removes the name attribute from the YAML frontmatter, but the pattern is applied to the whole file with MULTILINE. Any body line that begins with 'name:' (for example inside a YAML example in a command file) is deleted too, and the file is written back in place with no backup. Graded low because the root lookup failure above stops the script before it reaches this code in this repository.
- Fix: Limit the substitution to the text between the first two '---' lines.
- Orchestrator check: plugins/superclaude/scripts/clean_command_names.py:57 compiles the pattern with MULTILINE and line 64 applies it to the whole file text, not to the frontmatter the docstring at line 47 names; line 109 writes the result back in place. Unreachable in this repository because of the root lookup failure in finding 8.

### plugins-docs: cross-cutting observations (not tied to one line; NOT re-checked by a second agent)
- **The plugin copy is a recorded, hand-kept stale mirror that still ships in the wheel** (architecture, reviewer grade medium): 48 of the plugin files that have a source twin differ from it; the list in docs/testing/release/plugin-drift.md matches today's tree exactly and a test freezes it, so the drift is known and deliberate. The plugin also lacks 24 commands, 30 skills, 38 agents and 7 hook scripts that the source has. pyproject.toml lines 77 and 82 still pack the whole plugins folder into the wheel, and 'make build-plugin' cannot run because plugins/superclaude/manifest/ does not exist (the Makefile help text says so). The mirror therefore costs upkeep (six commands, seven hook scripts and one skill must be copied by hand on every change) while no working path delivers it to a user. Fix: Decide whether the plugin install path is still wanted. If not, delete plugins/superclaude apart from what tests need and drop it from the wheel; if yes, generate it from src/superclaude in the build so no hand copy is needed. Files: `plugins/superclaude/hooks/hooks.json`, `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh`, `plugins/superclaude/core/RESEARCH_CONFIG.md`, `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`, `plugins/superclaude/mcp/MCP_Tavily.md`, `plugins/superclaude/examples/deep_research_workflows.md`, `docs/testing/release/plugin-drift.md`, `docs/developer-guide/plugin-mirror.md`, `pyproject.toml`
- **Four tracked files give four different version numbers** (docs, reviewer grade low): pyproject.toml and src/superclaude/__init__.py say 6.5.0, .claude-plugin/plugin.json says 4.3.0, the root VERSION file says 3.7 and src/superclaude/__version__.py says 0.4.0. scripts/build_superclaude_plugin.py line 25 would stamp a built plugin with the VERSION file value, 3.7. Three of these files are outside this chunk; they are listed because the plugin manifest depends on them. Fix: Keep one source for the version and delete or generate the others. Files: `pyproject.toml`, `.claude-plugin/plugin.json`, `VERSION`, `src/superclaude/__version__.py`
- **Current documentation matched the command line program in every scripted check** (docs, reviewer grade nit): Every 'superclaude <group> <subcommand>' pair and every '--option' found in docs/user-guide, docs/getting-started, docs/reference, docs/developer-guide, docs/guides, docs/swarm, docs/eval, docs/mcp, README.md and CONTRIBUTING.md was looked up in src/superclaude/cli. All were found, apart from names the documents themselves mark as removed (for example 'superclaude mcp --uninstall' and 'superclaude uninstall'). Mentions of removed groups (sprint, roadmap, prd, cli-portify, tasklist, cleanup-audit) occur only in release notes, the changelog and the per-release test records under docs/testing, which are history. The check was a text search, so an option that exists on one subcommand but is documented on another would not be caught. Fix: No action; recorded so the reader knows what the search covered. Files: `docs/user-guide/cli-groups.md`, `docs/getting-started/installation.md`, `docs/getting-started/upgrading.md`

