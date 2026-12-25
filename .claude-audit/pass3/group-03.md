# Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/` (Pass 3)

**Status**: Complete
**Files in group**: 149   **Profiled**: 34   **Sampled / directory-assessed**: 115 (100 identical twins, one line each; 15 differing twins carried on their Pass 2 verdict)
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Deep

## In plain words

Background: `plugins/superclaude/` is a hand-kept second copy of part of `src/superclaude/`. Nothing in the repository can turn it into a working plugin today, and 48 of its 148 twinned files have fallen behind the source.
What each answer does: "Retire" removes the folder, the build script, two Makefile targets, the wheel include and about 60 test references. "Regenerate" replaces hand copying with a script that copies from `src/`, and still needs the missing manifest folder and a plugin-aware hooks file. "Leave as is" keeps a tested record of drift and a copy that ships in every wheel but is read by nothing.
Risks: the stale copy of the edit-freshness hook blocks creating new files, and four plugin commands start skills the plugin does not contain. Both matter only if someone installs the plugin copy.

## Group verdict (answers to the group questions)

1. **Is the mirror maintained?** Partly, by hand. `docs/developer-guide/plugin-mirror.md:10` says "a person keeps it up to date". Only 6 commands, their skill folders, 7 hook scripts and the routing guide are held equal by tests (`src/superclaude/commands/README.md:9,11`; `tests/cli/test_install_hooks.py:735-1219`). Everything else is allowed to drift, and the drift is frozen as a baseline in `docs/testing/release/plugin-drift.md:16-63`, checked by `tests/skills/test_release_testing_baselines.py:111`.
2. **Who builds it, and does it work?** `make build-plugin` (`Makefile:84-86`) runs `scripts/build_superclaude_plugin.py`. It cannot run: line 22 opens `plugins/superclaude/manifest/metadata.json`, and Glob `plugins/**/{manifest,tests}/**` returns 0 files. The Makefile says so itself (`Makefile:607-608`). Already tracked in Pass 2 (the `VERSION` entry). `make sync-plugin-repo` depends on it, so it is broken too.
3. **Which side is canonical?** `src/superclaude/` in all 48 pairs. I found one piece of plugin-only content worth keeping: the plugin-install fallback in `plugins/superclaude/commands/spec-panel.md:266`.
4. **Is the drift intended?** It is recorded, not intended. `plugin-drift.md:3` says the copy "is already stale" and that a refresh "is a separate decision". That decision has not been made (`docs/testing/v6.4.0/post-release-report.md:137`).
5. **Is the tree a candidate to regenerate or retire?** Yes. No working reader exists:
   - The build is broken (point 2).
   - `pyproject.toml:82` ships the folder in every wheel as `superclaude/_plugins`, but grep `_plugins` in `src/**/*.py` finds only an unrelated attribute in `cli/audit/tool_orchestrator.py`.
   - `src/superclaude/cli/install_commands.py:150-157` falls back to `plugins/superclaude/commands/` only when `src/superclaude/commands/` is missing, which never happens in a checkout.
   - `plugins/superclaude/hooks/hooks.json` points every hook at `~/.claude/hooks/...`, not at the plugin's own scripts.
   - `.github/` has 0 mentions of `plugins/superclaude`, `build-plugin` or `sync-plugin`.

### What the plugin copy lacks (src primitives with no plugin copy)

| Kind | src | plugin | Missing from the plugin |
|---|---|---|---|
| Agents (`*.md`, without README) | 58 | 20 | 38: `audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `auggie-reviewer`, `confidence-calibrator`, `debate-orchestrator`, `decide-collector`, `decide-grader`, `decide-reader`, the 10 `decide-seat-*`, `eval-docs-loader`, `eval-run-reporter`, `eval-suite-author`, `evidence-validator`, `issue-allowed-files`, `issue-estimator`, `issue-judge-t2`, `issue-worker-t1/t2/t3`, `iterplan-worker`, `merge-executor`, `reflect-reviewer`, `reuse-auditor`, `rf-qa`, `rf-qa-qualitative`, `troubleshoot-analyst` |
| Commands (`*.md`, without README) | 46 | 22 | 24: `adversarial`, `auggie-review`, `cleanup-audit`, `cli-eval`, `coordinator`, `decide`, `graph`, `handoff`, `impact`, `init-lite`, `issue`, `iteration-clickup`, `iteration-plan`, `post-release`, `pr-submit`, `release-pipeline`, `release-prep`, `release-split`, `release-testing`, `release`, `swarm-wizard`, `sweep`, `validate-tests`, `worktrees` |
| Core (`*.md`) | 15 | 6 | 9: `BASH_INSPECTION_POLICY`, `CLAUDE`, `HOW-WE-WORK` (kept instead under `skills/sc-recommend/refs/`), `ISSUE-BACKLOG`, `ISSUE-FULL`, `ISSUE-HANDOFF`, `ISSUE-STANDARD`, `ISSUE-TIERS`, `WORKER-CONTRACT` |
| Skill folders with a `SKILL.md` | 37 | 7 | 30: all except `confidence-check`, `sc-closeout-protocol`, `sc-git-protocol`, `sc-implement-protocol`, `sc-recommend`, `sc-spec-panel-stoprule-protocol`, `sc-workflow-protocol` |
| Hook scripts | 22 | 15 | 7: `ask-format-check.sh`, `block-detached-background.sh`, `estimate-agent-guard.sh`, `pragmatic-subagent.js`, `reject-workspace-writes.sh`, `sc-recommend-phase0.sh`, `worker-stop-guard.sh` |
| Other | | | `mcp/`: 3 guides and 3 configs (Airis-Agent, Auggie, Mindbase). `examples/`: `release-spec-template.md`, `tdd_template.md`. `scripts/`: `README.md`, `ic`. `rules/`: 20 of 21 files |

## Profiles

Shared facts for all 34 profiled files, stated once:
- **Nature**: hand-kept mirror copy of a source primitive.
- **Currently used?**: by no running code. Not installed by `superclaude install`, not built (broken build), shipped unread in the wheel. Each is read only by the tests cited.
- **Superseded?**: yes, by its `src/superclaude/` twin, except where noted.
- Each differing file is listed in `docs/testing/release/plugin-drift.md:16-63`. Refreshing one requires deleting its line there, or `tests/skills/test_release_testing_baselines.py:111` fails.

### Agents (12 files, `plugins/superclaude/agents/`)

References for all: `tests/agents/test_agent_frontmatter_policy.py:18` (globs the folder), `tests/unit/test_cli_install.py:353-361` (presence list), `tests/skills/test_issue_worker_agents.py:793` (text scan).

| File | What it does | Similar files (overlap, what differs) | Recommendation |
|---|---|---|---|
| `backend-architect.md` | Persona for backend design | src twin, 100% (1 line). src line 37 adds the "Use Codegraph Safely" action | CONSOLIDATE into src twin; nothing unique here |
| `performance-engineer.md` | Persona for performance work | same single missing line (src:37) | CONSOLIDATE, same |
| `python-expert.md` | Persona for Python code | same (src:37) | CONSOLIDATE, same |
| `quality-engineer.md` | Persona for testing strategy | same (src:37) | CONSOLIDATE, same |
| `refactoring-expert.md` | Persona for refactoring | same (src:37) | CONSOLIDATE, same |
| `root-cause-analyst.md` | Persona for root-cause analysis | same (src:37) | CONSOLIDATE, same |
| `security-engineer.md` | Persona for security review | same line, at src:39 | CONSOLIDATE, same |
| `self-review.md` | Post-implementation check persona | 99% (1 line); src:38 adds the codegraph line | CONSOLIDATE, same |
| `system-architect.md` | Persona for system design | same (src:37) | CONSOLIDATE, same |
| `technical-writer.md` | Persona for documentation | same (src:37) | CONSOLIDATE, same |
| `socratic-mentor.md` | Teaching persona | 100% (4 lines). Plugin lines 184-187 still say "MCP Server Coordination" and `sequential_thinking_integration`; src says "Native reasoning coordination" and `native_reasoning`. The Sequential server is not in the install registry (Pass 2 finding on `MCP_Context7.md`) | CONSOLIDATE into src twin |
| `deep-research-agent.md` | Web research agent used by `/sc:research` | 87% (67 lines). Plugin has no `tools:` list and no "Tavily first" rule; src lines 3-29 add both. Sibling `deep-research.md` is already tracked in Pass 2 | CONSOLIDATE into src twin. The plugin copy is unrestricted where the source is restricted to 23 named tools |

### Commands (13 files, `plugins/superclaude/commands/`)

References for all: `tests/unit/test_cli_install.py:363-369` (presence list). Common drift: every src twin gained a `## Unattended mode` section and the `--unattended` flag (grep `[Uu]nattended`: 0 hits in these 12 plugin files, 1 in `spec-panel.md`; 3 to 8 hits in each src twin).

| File | What it does | Similar files (overlap, what differs) | Extra references | Recommendation |
|---|---|---|---|---|
| `analyze.md` | Code analysis command | 80% (48 lines). src adds `mcp-servers: [codegraph]`, a "Codegraph (optional)" section (src:61), Unattended mode (src:106) | none | CONSOLIDATE into src |
| `brainstorm.md` | Multi-agent brainstorm | 97% (16). src adds Unattended mode (src:148) | none | CONSOLIDATE; see FLAG F3 (its skill is absent from the plugin) |
| `business-panel.md` | Business expert panel | 79% (51). src adds Unattended mode (src:96) and "CRITICAL BOUNDARIES" (src:107). Plugin:86 still names the Sequential server | `tests/commands/test_help_text_fixes.py:16` | CONSOLIDATE into src |
| `cleanup.md` | Dead-code cleanup | 95% (16). src adds Unattended mode (src:98). Plugin:93 names Sequential | `tests/commands/test_help_text_fixes.py:40` | CONSOLIDATE into src |
| `design.md` | Architecture design | 78% (57). src adds codegraph server, "Code-graph grounding" (src:51), Unattended mode (src:117) | none | CONSOLIDATE into src |
| `document.md` | Documentation generation | 91% (21). src adds codegraph server and Unattended mode (src:94) | none | CONSOLIDATE into src |
| `explain.md` | Code explanation | 93% (16). src adds Unattended mode (src:97). Plugin:83 names Sequential | none | CONSOLIDATE into src |
| `reflect.md` | Pre and post implementation review | 91% (57). src adds `--unattended`, `--report-dir` (src:114-115), Unattended mode (src:255). Plugin:150 names Sequential | none | CONSOLIDATE; see F3 |
| `research.md` | Web research | 95% (15). src adds Unattended mode (src:117). Plugin:98 names Sequential | none | CONSOLIDATE into src |
| `task.md` | Unified task execution | 97% (14). src adds Unattended mode (src:165) | none | CONSOLIDATE; see F3 |
| `test.md` | Test runner | 94% (15). src adds Unattended mode | none | CONSOLIDATE into src |
| `troubleshoot.md` | Issue diagnosis | 25% (246 lines). Two different commands under one name. Plugin is the old 100-line single-pass version (`complexity: basic`, no skill). src is the tiered version that hands off to `sc-troubleshoot-protocol` | none | CONSOLIDATE into src. Lowest overlap in the group |
| `spec-panel.md` | Expert spec review | 99% (18). src adds `--unattended` (src:23, 453-461). **Plugin-only content**: line 266 falls back to `${CLAUDE_PLUGIN_ROOT}/rules/prompts/document_review_loop_prompts.md` on a plugin-only install; plugin:219 names Sequential | `tests/skills/test_review_brief_placement.py:15,135`; `test_review_loop_extension.py:20`; `test_review_severity_mapping.py:26`; `test_spec_panel_diffgate_fold.py:35`; `test_spec_panel_review_loop.py:21` | CONSOLIDATE into src, keeping the line 266 fallback if the plugin stays. The tests named pin that line |

### Hooks (6 files, `plugins/superclaude/hooks/`)

| File | What it does | References | Similar files (overlap, what differs) | Recommendation |
|---|---|---|---|---|
| `hooks.json` | Registers 12 hook commands | `tests/hooks/test_launch_level_guard_registration.py:19`; `tests/unit/test_cli_install.py:384` | 75% (102 lines). src registers 10 more entries: the ccsession-tag hooks, `block-detached-background.sh`, `ask-format-check.sh` (3 times), `sc-recommend-phase0.sh`, `pragmatic-subagent.js`, `worker-stop-guard.sh`, and the `SessionEnd` and `Stop` events. Plugin keeps `"async": true` on SubagentStart (line 136); src dropped it because the src script now prints context | FLAG F2: every command is `~/.claude/hooks/...`, never `${CLAUDE_PLUGIN_ROOT}`. The file cannot drive the plugin's own 15 scripts |
| `scripts/freshness-post-read.sh` | Records each Read for the edit gate | `test_cli_install.py:385` | 87% (14). src:42-53 builds the record first and writes it in one `printf`, so a full disk cannot leave a half line. Plugin:42-45 streams `jq` straight into the file | CONSOLIDATE into src |
| `scripts/freshness-pre-edit.sh` | Blocks an edit of a file not read recently | `test_cli_install.py:386` | 86% (38). Plugin blocks a Write to a path that does not exist yet (plugin:70-72); src allows it (`create_allowed`, src:82-84). Plugin's `jq` read stops at the first corrupt line (plugin:60-62); src reads line by line (src:66-69). src also adds the "do not switch tools" warning (src:124) | CONSOLIDATE into src. The plugin copy carries two bugs the source already fixed |
| `scripts/freshness-session-start.sh` | Prints session context at start | `test_cli_install.py:386` | 78% (57). src adds cleanup of `reads.jsonl` (src:24-54) and the Auggie reminder state (src:120-143) | CONSOLIDATE into src |
| `scripts/freshness-subagent-start.sh` | Counts running subagents | `test_cli_install.py:387` | 40% (68). src (86 lines) also injects the Bash inspection policy into each subagent and validates the session id (src:16-18). Plugin (26 lines) only counts | CONSOLIDATE into src |
| `scripts/freshness-user-prompt.sh` | Prints a per-turn context line | `test_cli_install.py:388` | 76% (113). src adds the whole Auggie reminder feature (src:127-192). See F7 | CONSOLIDATE into src |

### Skills (3 files)

| File | What it does | References | Similar files (overlap, what differs) | Superseded? | Recommendation |
|---|---|---|---|---|---|
| `skills/confidence-check/SKILL.md` | Pre-implementation confidence check | `tests/unit/test_cli_install.py:412` | src twin 98% (6 lines): src:20 adds a "Scope of this metric" paragraph and tags two code fences `text`. Third copy at root `skills/confidence-check/SKILL.md` (Pass 2: FLAG STALE) | Yes, by src | CONSOLIDATE into src; decide with the root copy (Group 04) |
| `skills/confidence-check/confidence.ts` | Reference TypeScript for the check | `test_cli_install.py:413` | src twin 93% (45 lines; 332 vs 305 lines, same 12 exported names, src bodies shorter). **Byte-identical** to root `skills/confidence-check/confidence.ts` (sha `10967ea05cc8`) | Yes, by src | CONSOLIDATE: three copies, two stale and identical to each other, src canonical |
| `skills/sc-recommend/refs/HOW-WE-WORK.md` | Plugin copy of the routing guide | `CLAUDE.md:186`; `plugins/superclaude/commands/help.md:70`; `tests/commands/test_routing_plugin_parity.py:17`; `tests/core/test_how_we_work_routing_table.py:1110`; `tests/core/test_how_we_work_worktree_policy.py:16`; 8 more test files | No twin at the same path by design. **Byte-identical** to `src/superclaude/core/HOW-WE-WORK.md` (exact-duplicates table line 77-78) | No: a deliberate, test-held copy | KEEP while the plugin exists. It is the best-maintained file in the tree |

### Carried on Pass 2 (15 differing files, not re-profiled)

- `__init__.py`: auto-KEEP: profiled in Pass 2 (KEEP, inert, pinned by two tests).
- `agents/deep-research.md`: auto-KEEP: profiled in Pass 2 (FLAG STALE). New relation: its sibling `deep-research-agent.md` has the same kind of drift (no tool list).
- `core/BUSINESS_PANEL_EXAMPLES.md`, `core/BUSINESS_SYMBOLS.md`, `core/RESEARCH_CONFIG.md`: auto-KEEP: profiled in Pass 2 (FLAG STALE). New relation: `core/` is not in the build script's copy list (`scripts/build_superclaude_plugin.py:76`), so even a repaired build would not ship it.
- `examples/deep_research_workflows.md`: auto-KEEP: profiled in Pass 2 (FLAG STALE). Same new relation: `examples/` is not built.
- `hooks/scripts/freshness-file-changed.sh`: auto-KEEP: profiled in Pass 2 (FLAG STALE).
- `mcp/MCP_Context7.md`, `MCP_Morphllm.md`, `MCP_Playwright.md`, `MCP_Tavily.md`: auto-KEEP: profiled in Pass 2 (FLAG STALE). Same new relation: `mcp/` is not built.
- `modes/MODE_Business_Panel.md`, `MODE_DeepResearch.md`, `MODE_Orchestration.md`, `MODE_Task_Management.md`: auto-KEEP: profiled in Pass 2 (FLAG STALE). Same new relation: `modes/` is not built.

### The 100 identical twins (one line each, grouped; all KEEP while the plugin exists)

- `agents/` (7): `__init__.py`, `devops-architect.md`, `finding-grader.md`, `implement-retry-adviser.md`, `pm-agent.md`, `repo-index.md`, `requirements-analyst.md`, `workflow-reviser.md`: identical. Note: that is 8 names; `__init__.py` is the empty marker (Pass 2 KEEP).
- `commands/` (10): `__init__.py`, `agent.md`, `closeout.md`, `git.md`, `help.md`, `implement.md`, `pm.md`, `recommend.md`, `spec-panel-stoprule.md`, `workflow.md`: identical. Six are test-held (`src/superclaude/commands/README.md:9`).
- `core/` (4): `CODEGRAPH.md`, `PRINCIPLES.md`, `RULES.md`, `__init__.py`: identical (Pass 2 KEEP for the last three).
- `examples/__init__.py`, `hooks/__init__.py`, `mcp/__init__.py`, `mcp/configs/__init__.py`, `modes/__init__.py`, `scripts/__init__.py`, `skills/__init__.py`, `skills/confidence-check/__init__.py` (8): identical empty markers (Pass 2 KEEP; the src marker is Pass 2 FLAG).
- `hooks/scripts/` (9): `auggie-flag-clear.sh`, `block-bare-python.sh`, `codegraph-session-start.sh`, `freshness-subagent-stop.sh`, `launch-job-identity.sh`, `launch-level-guard.sh`, `launch-level-pre-push.sh`, `require-orca-worktree-agent.sh`, `run-ledger-record.sh`: identical. Seven are test-held.
- `mcp/configs/` (3): `context7.json`, `morphllm.json`, `playwright.json`: identical.
- `modes/` (3): `MODE_Brainstorming.md`, `MODE_Introspection.md`, `MODE_Token_Efficiency.md`: identical (Pass 2 KEEP).
- `rules/prompts/document_review_loop_prompts.md` (1): identical; read by `spec-panel.md:266`.
- `scripts/` (2): `clean_command_names.py` (identical; Pass 2 FLAG, cannot find its root), `session-init.sh` (identical).
- `skills/sc-closeout-protocol/` (14 files), `sc-git-protocol/` (11), `sc-implement-protocol/` (10), `sc-recommend/` (4 twinned), `sc-spec-panel-stoprule-protocol/` (4), `sc-workflow-protocol/` (9): all identical, held by the parity tests under `tests/skills/` and `tests/commands/`.

## Duplication Matrix

Overlap figures are from the computed table `mirror-plugins-vs-src.md` unless marked.

| File A (plugins/superclaude/) | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| 10 persona agents (`backend-architect`, `performance-engineer`, `python-expert`, `quality-engineer`, `refactoring-expert`, `root-cause-analyst`, `security-engineer`, `self-review`, `system-architect`, `technical-writer`) | src twins | 99-100% | One missing line each: the codegraph usage rule | CONSOLIDATE (src canonical) |
| `agents/socratic-mentor.md` | src twin | 100% (4 lines) | Names the removed Sequential server | CONSOLIDATE |
| `agents/deep-research-agent.md` | src twin | 87% | No tool allowlist, no Tavily-first rule | CONSOLIDATE |
| `agents/deep-research.md` | src twin | 48% | Already tracked in Pass 2 | Pass 2 FLAG stands |
| 11 commands (`analyze` 80%, `brainstorm` 97%, `business-panel` 79%, `cleanup` 95%, `design` 78%, `document` 91%, `explain` 93%, `reflect` 91%, `research` 95%, `task` 97%, `test` 94%) | src twins | 78-97% | No Unattended mode; no codegraph sections; five still name Sequential | CONSOLIDATE |
| `commands/troubleshoot.md` | src twin | 25% | Old single-pass command vs tiered command with a skill | CONSOLIDATE |
| `commands/spec-panel.md` | src twin | 99% | Plugin-only fallback at line 266; no `--unattended` | CONSOLIDATE, keep line 266 |
| `hooks/hooks.json` | src twin | 75% | 12 vs 22 registered commands; all paths are `~/.claude/hooks/` | FLAG F2 |
| `freshness-post-read.sh` | src twin | 87% | No atomic append | CONSOLIDATE |
| `freshness-pre-edit.sh` | src twin | 86% | Blocks new-file creation; fails closed on a corrupt line | CONSOLIDATE |
| `freshness-session-start.sh` | src twin | 78% | No log cleanup, no Auggie state | CONSOLIDATE |
| `freshness-subagent-start.sh` | src twin | 40% | No policy injection | CONSOLIDATE |
| `freshness-user-prompt.sh` | src twin | 76% | No Auggie reminder | CONSOLIDATE |
| `freshness-file-changed.sh` | src twin | 94% | Already tracked in Pass 2 | Pass 2 FLAG stands |
| `skills/confidence-check/SKILL.md` | src twin | 98% | Missing scope paragraph | CONSOLIDATE |
| `skills/confidence-check/confidence.ts` | src twin | 93% | 27 more lines in the plugin copy | CONSOLIDATE |
| `skills/confidence-check/confidence.ts` | root `skills/confidence-check/confidence.ts` | 100% (same sha256) | None | CONSOLIDATE: two stale copies of one file (Group 04) |
| `skills/sc-recommend/refs/HOW-WE-WORK.md` | `src/superclaude/core/HOW-WE-WORK.md` | 100% (same sha256) | None; different path by design | KEEP (test-held) |
| `core/` 3 files, `examples/` 1, `mcp/` 4, `modes/` 4 | src twins | 11-100% | Already tracked in Pass 2 | Pass 2 FLAG stands |
| 100 other twins | src twins | 100% | None | KEEP while the plugin exists |

## Wiring Consistency Matrix

| Provider File | Consumer File | Claimed Link | Verified | Status |
|---|---|---|---|---|
| `plugins/.../hooks/scripts/*.sh` (15) | `plugins/.../hooks/hooks.json` | hook registration | No: every command path is `~/.claude/hooks/`, 0 use `${CLAUDE_PLUGIN_ROOT}` | ORPHAN_WIRING_CLAIM |
| `plugins/.../skills/sc-brainstorm-protocol` | `plugins/.../commands/brainstorm.md:141` | `Skill sc:brainstorm-protocol` | No: folder absent from the plugin | PHANTOM_CONSUMER (inside the plugin) |
| `plugins/.../skills/sc-pm-protocol` | `plugins/.../commands/pm.md:52` | `Skill sc:pm-protocol` | No: absent | PHANTOM_CONSUMER (inside the plugin) |
| `plugins/.../skills/sc-reflect-protocol` | `plugins/.../commands/reflect.md:140` | `Skill sc:reflect-protocol` | No: absent | PHANTOM_CONSUMER (inside the plugin) |
| `plugins/.../skills/sc-task-protocol` | `plugins/.../commands/task.md:159` | `Skill sc:task-protocol` | No: absent | PHANTOM_CONSUMER (inside the plugin) |
| `plugins/.../rules/prompts/document_review_loop_prompts.md` | `plugins/.../commands/spec-panel.md:266` | bundled fallback | Yes in the tree; lost by `make sync-plugin-repo` (F4) | OK in tree |
| `plugins/.../skills/sc-recommend/refs/HOW-WE-WORK.md` | `plugins/.../commands/help.md:70` | routing guide lookup | Yes | OK |
| `auggie-flag-clear.sh` (clears the reminder flag) | `freshness-user-prompt.sh`, `freshness-session-start.sh` (plugin copies) | flag is set by these two | No: the plugin copies never set it | ORPHAN_WIRING_CLAIM |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

**CONSOLIDATE (32 files, canonical side is always `src/superclaude/`)**
- The 12 agents, 13 commands, 5 freshness scripts and 2 confidence-check files profiled above. Unique plugin content to keep: only `commands/spec-panel.md:266`. Each refresh also needs its line removed from `docs/testing/release/plugin-drift.md`.

**FLAG (9 new findings)**
- **F1, whole tree**: `plugins/superclaude/` (149 files). Action: the owner chooses retire or regenerate. Retire touches `scripts/build_superclaude_plugin.py`, `Makefile:80-102,607-608`, `pyproject.toml:77,82,87`, `install_commands.py:150-157`, `plugin-drift.md`, `plugin-mirror.md`, `CLAUDE.md:84,186`, `src/superclaude/commands/README.md:9,11`, and tests in about 60 files (grep `plugins/superclaude` in `tests/**/*.py`: 119 lines). What settles it: whether anyone installs IronClaude as a Claude Code plugin.
- **F2**: `plugins/superclaude/hooks/hooks.json`. All 12 commands point at `~/.claude/hooks/`. On a plugin-only install those files do not exist. Action: if the plugin stays, rewrite paths to `${CLAUDE_PLUGIN_ROOT}/hooks/scripts/` (and `scripts/session-init.sh`); otherwise drop the file with the tree.
- **F3**: four plugin commands start skills the plugin does not ship: `brainstorm.md:141`, `pm.md:52`, `reflect.md:140`, `task.md:159`. `reflect.md` also names the agent `confidence-calibrator`, absent from `plugins/superclaude/agents/`. Action: ship the skills or remove the commands from the plugin.
- **F4**: `Makefile:96-101` syncs `agents`, `commands`, `hooks`, `scripts`, `skills` and `.claude-plugin`, but not `rules/`, which the build copies (`build_superclaude_plugin.py:76`) and `spec-panel.md:266` needs. Action: add the `rules/` line if the target is repaired.
- **F5**: `pyproject.toml:82` puts the whole stale tree in every wheel as `superclaude/_plugins`. No code reads it. Action: drop the include, or name the reader.
- **F6**: `src/superclaude/cli/install_commands.py:150-157`. The fallback to `plugins/superclaude/commands/` is unreachable in a checkout and would install 22 stale commands if reached. Action: remove the branch. Not found in the Pass 2 lines I could read (three index lines were too long to display).
- **F7**: `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` is registered (`hooks.json:119-126`) but the plugin copies of the two scripts that set its flag never do. Half a feature. Resolved by refreshing the two freshness scripts.
- **F8**: stale numbers. `docs/testing/release/plugin-drift.md:7` says "143 twins"; the computed table shows 148 (100 identical plus 48 differing). `tests/unit/test_cli_install.py:347-429` lists a plugin baseline that lacks `finding-grader.md`, `workflow-reviser.md`, `closeout.md`, `spec-panel-stoprule.md`, 7 hook scripts, `rules/` and 3 skill folders. I saw only a presence check (`_assert_present`, line 458), so it passes but no longer describes the tree.
- **F9, repo rule 3 (no checkout paths in primitives)**: `plugins/superclaude/commands/spec-panel.md:218` and `spec-panel-stoprule.md:229` tell the agent to read `src/superclaude/examples/release-spec-template.md`, with no installed path first. The src twins carry the same line (`src/superclaude/commands/spec-panel.md:220`, `spec-panel-stoprule.md:229`). Pass 2 already tracks `spec-panel.md:220`; the stoprule line and both plugin lines are new. Action: name `~/.claude/templates/documents/release-spec-template.md` first.

**Already tracked in Pass 1/2, not re-flagged**: the broken build (`VERSION` entry); 13 stale files under `core/`, `examples/`, `mcp/`, `modes/`, `agents/deep-research.md`, `freshness-file-changed.sh`; `scripts/clean_command_names.py`; the empty `__init__.py` markers.

**MOVE**: none. **DELETE**: none. Nothing here has zero references: tests cite almost every file, so deletion is the F1 owner decision, not an audit finding.

## Broken References Found

- `scripts/build_superclaude_plugin.py:22` -> `plugins/superclaude/manifest/metadata.json` (missing; already tracked in Pass 2)
- `scripts/build_superclaude_plugin.py:84` -> `plugins/superclaude/manifest/plugin.template.json` (missing; same)
- `scripts/build_superclaude_plugin.py:89` -> `plugins/superclaude/manifest/marketplace.template.json` (missing; same)
- `plugins/superclaude/commands/brainstorm.md:141` -> `plugins/superclaude/skills/sc-brainstorm-protocol/` (not in the plugin; exists in src)
- `plugins/superclaude/commands/pm.md:52` -> `plugins/superclaude/skills/sc-pm-protocol/` (not in the plugin)
- `plugins/superclaude/commands/reflect.md:140` -> `plugins/superclaude/skills/sc-reflect-protocol/` (not in the plugin)
- `plugins/superclaude/commands/task.md:159` -> `plugins/superclaude/skills/sc-task-protocol/` (not in the plugin)
- `plugins/superclaude/commands/spec-panel.md:218` -> `src/superclaude/examples/release-spec-template.md` (exists in the checkout, absent from any plugin build: `examples/` is not copied and the plugin has no such file)
- `plugins/superclaude/commands/spec-panel-stoprule.md:229` -> same target, same reason

## Remaining / Not Audited

- I have no shell. I did not run `make build-plugin`, any test, or any diff; overlap figures are the orchestrator's.
- Not read line by line: the bodies of `commands/reflect.md`, `spec-panel.md`, `brainstorm.md`, `business-panel.md`, `cleanup.md`, `design.md`, `document.md`, `explain.md`, `research.md`, `task.md`, `test.md` (compared by headings, frontmatter and targeted greps), and `confidence.ts` (compared by declarations only). The 9 agents with a one-line difference were confirmed by grep for the codegraph line, with one pair read in full.
- Not checked: whether the 7 plugin skills spawn agents missing from the plugin (only `reflect.md` was checked); whether `test_cli_install.py` has an exact-match check beyond the presence check; whether `sc:impact-protocol` at `implement.md:110` is a required or optional call.
- `.dev/` was not searched, per the audit rules.

## Summary

- DELETE: 0 | CONSOLIDATE: 32 | MOVE: 0 | FLAG: 9 | KEEP: 101 | Broken references: 9 (3 already tracked)
- 15 further differing files keep their Pass 2 verdicts (13 FLAG, 2 KEEP) and are not counted above.

## Notes

- Repo rule 2 (pull requests go to the fork only): no violation found in this group. `Makefile:81` targets a local folder `../SuperClaude_Plugin` with `rsync`; it runs no `git` or `gh` command.
- Repo rule 3: one violation family, F9. `plugins/superclaude/commands/explain.md:51` and `help.md:67-71` name `src/superclaude/...` only as labelled checkout fallbacks, which the rule allows.
- The smaller option, if nobody uses the plugin: do F1 as "retire" and the other eight flags disappear with it.
