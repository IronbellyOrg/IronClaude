# Group 09: Installer modules, small CLI modules, configs and static data (Pass 3)

**Status**: Complete
**Files in group**: 96   **Profiled**: 79   **Sampled / directory-assessed**: 0 (17 more are auto-KEEP lines because Pass 2 already profiled them)
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Deep

File count: `src/superclaude/cli/` top level 26 (25 `.py` plus `user_settings_defaults.json`), `mcp/` 15, `modes/` 8, `rules/` 21, `core/` 16, `output-styles/` 2, `tools/` 2, `contracts/` 3, and 3 package-root files. The group definition says "16 `install_*.py`"; the tree has 15 (Glob `src/superclaude/cli/*.*`).

## Answers to the group questions

**1. Do the `install_*.py` modules repeat the same copy/backup/list logic?** Yes. I read 6 side by side: `install_agents.py`, `install_commands.py`, `install_core.py`, `install_templates.py`, `install_skills.py`, `install_user_setup.py`.

- The first four each carry the same four-part skeleton: a copy loop (skip if present, back up if different, `shutil.copy2`), a message builder, a "find the source folder" function, and two list functions.
- The copy loop is at `install_agents.py:50-74`, `install_commands.py:54-82`, `install_core.py:72-95`, `install_templates.py:61-93`.
- The message builder is at `install_agents.py:76-108`, `install_commands.py:85-127`, `install_core.py:97-143`, `install_templates.py:95-123`.
- `install_user_setup.py:87-128` (`_copy_tree`) and `:131-145` (`_keep_notes`) already hold that loop and report as shared helpers, but only the rules and output-styles installers use them.
- Estimated by reading: about 80% of the lines of `install_agents.py` (165), `install_commands.py` (201) and `install_core.py` (196) are the same code with different nouns, and about 65% of `install_templates.py` (178).
- The copies have drifted in behaviour. Commands and core report kept files that differ from the shipped version (`install_commands.py:61-62`, `install_core.py:113-123`); agents and templates do not.

**2. Which of `modes/`, `rules/`, `mcp/`, `tools/` are installed or read by anything?**

| Folder | Installed or read by | Verdict |
|---|---|---|
| `rules/` | `install_user_setup.py:174` (`_package_dir("rules")`) copies the whole tree to `~/.claude/rules/`; `:192` adds each group to the settings exclude list so it is never auto-loaded | Live |
| `output-styles/` | `install_user_setup.py:209`; `Makefile:179` | Live |
| `core/` | `install_core.py:62` copies `*.md` to `~/.claude/` | Live |
| `tools/` | `Makefile:520` runs `python -m superclaude.tools.arch_lint` (Pass 1 citation); not installed to `~/.claude`, which is correct for a developer check | Live |
| `contracts/` | Imported by `src/superclaude/cli/sweep/probes.py:35` and `tools/arch_lint.py:56` (Pass 1 citations) | Live |
| `modes/` | No installer. Grep `modes\|MODE_` over `src/superclaude/cli/*.py`, `Makefile`, `scripts/**`, hooks, `.github/workflows/*`, `update.sh`: 0 loader hits. `make sync-dev` (`Makefile:123-181`) does not copy it. Shipped only because the wheel packages all of `src/superclaude` (`pyproject.toml:74`) | Leftover of an older layout |
| `mcp/` | Same grep for `mcp/configs\|superclaude/mcp\|superclaude.mcp\|MCP_[A-Z][a-z]`: 0 loader hits. `install_mcp.py:42-116` uses its own table of servers and never opens `mcp/configs/*.json` | Leftover of an older layout |

Both leftover folders are held in place by one file list, `tests/unit/test_cli_install.py:128-142`, and by content tests on single files.

**3. `install_retired_*.py`: what do they retire, and are the retired things still in the tree?**

- `install_retired_files.py` removes installed commands, agents and skill folders that earlier releases shipped and this one does not. It removes a file only when its sha256 matches a hash in `install_retired_data.py`, a generated table for tags v5.0.0 to v6.4.1 (`install_retired_data.py:3,11`). It also skips any name the current release ships (`install_retired_files.py:193`).
- `install_retired_mcp.py` removes user-scope registrations of two tool servers, `codebase-memory-mcp` and `serena`, plus two marker files, and only when the registration's shape proves IronClaude wrote it (`:54-89`, `:200-203`).
- 13 retired commands (`build`, `cli-portify`, `improve`, `index`, `index-repo`, `load`, `review-translation`, `roadmap`, `save`, `spawn`, `tasklist`, `tdd`, `validate-roadmap`): Glob in `src/superclaude/commands/`, `plugins/superclaude/commands/` and root `commands/sc-*.md` found 0.
- 14 retired skills (`operational-guide`, `prd`, `readme`, `roadmap`, `sc-cli-portify-protocol`, `sc-review-translation-protocol`, `sc-roadmap-protocol`, `sc-tasklist-protocol`, `sc-validate-roadmap-protocol`, `task`, `task-builder`, `tdd`, `tech-reference`, `tech-research`): Glob for `SKILL.md` in `src/` and `plugins/` found 0.
- 11 retired agents: 0 in `src/superclaude/agents/` and `plugins/superclaude/agents/`. **3 are still in the root `agents/` folder**: `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md`.
- No file in `core/`, `modes/`, `rules/`, `mcp/` or `output-styles/` names a retired command or agent (grep for the retired names over those five folders: 0).

## Profiles

Reference citations marked (P1) are taken from the Pass 1 classification and were not re-opened by me. All others I verified in this pass.

### Files already profiled in Pass 2 (auto-KEEP lines, 17)

| File | Line |
|---|---|
| `src/superclaude/cli/prompt_policy.py` | auto-KEEP: profiled in Pass 2 (FLAG, imported only by its own test). No new relation. |
| `src/superclaude/cli/vocabulary.py` | auto-KEEP: profiled in Pass 2 (FLAG, stale, nothing imports it). No new relation. |
| `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` | auto-KEEP: profiled in Pass 2 (FLAG). New relation: the plugin copy is 73% the same (293 vs 210 lines), so the two copies also disagree. |
| `src/superclaude/core/BUSINESS_SYMBOLS.md` | auto-KEEP: profiled in Pass 2 (FLAG). Plugin copy differs by 1 line. |
| `src/superclaude/mcp/MCP_Airis-Agent.md`, `MCP_Auggie.md`, `MCP_Mindbase.md`, `MCP_Morphllm.md` | auto-KEEP: profiled in Pass 2 (FLAG each). New relation: directory-level finding F7 below. |
| `src/superclaude/mcp/configs/airis-agent.json`, `auggie.json`, `context7.json`, `mindbase.json` | auto-KEEP: profiled in Pass 2 (FLAG each). New relation: F7. |
| `src/superclaude/modes/MODE_Introspection.md`, `MODE_Token_Efficiency.md` | auto-KEEP: profiled in Pass 2 (KEEP). New relation: F7. |
| `src/superclaude/modes/MODE_Task_Management.md` | auto-KEEP: profiled in Pass 2 (FLAG, names a removed server). New relation: F7. |
| `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md` | auto-KEEP: profiled in Pass 2 (FLAG, stale). No new relation. |
| `src/superclaude/rules/core/agent_discipline_hook.md` | auto-KEEP: profiled in Pass 2 (FLAG, stale). No new relation. |

### `src/superclaude/cli/` top-level modules (24 profiled)

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `main.py` | Click entry point; defines `install`, `update`, `mcp`, `doctor` and registers 17 command groups | Python CLI root | `pyproject.toml:66` | None | No | Yes, console script | KEEP |
| `__init__.py` | Package marker of the CLI | Python package file | `pyproject.toml:66` (P1) | None | No | Yes | KEEP |
| `install_agents.py` | Copies agent `.md` files to `~/.claude/agents` | Installer | `main.py:71`, `:380`; `install_retired_files.py:164` | About 80% the same skeleton as `install_commands.py` and `install_core.py` (estimated by reading) | No | Yes | FLAG (F2) |
| `install_commands.py` | Copies command `.md` files to `~/.claude/commands/sc` | Installer | `main.py:77`, `:382`; `install_retired_files.py:165` | Same family | No | Yes | FLAG (F2, F3) |
| `install_core.py` | Copies core `.md` files to `~/.claude/` | Installer | `main.py:82`, `:383` | Same family | No | Yes | FLAG (F2) |
| `install_templates.py` | Copies the templates tree to `~/.claude/templates` | Installer | `main.py:90`, `:386` | About 65% the same skeleton (estimated by reading); nearly the same body as `install_user_setup._copy_tree` | No | Yes | FLAG (F2) |
| `install_skill.py` | Copies one skill folder; lists available skills | Installer | `install_skills.py:28`; `main.py:88`, `:497`; `install_retired_files.py:166` | Skill folders are replaced whole, with no backup, by design (`install_keep.py:8-9`) | No | Yes | FLAG (F4) |
| `install_skills.py` | Installs every skill; skips skills fully served by a command | Installer | `main.py:89`, `:385`; `doctor.py:14` | Message builder repeats the family pattern (`:117-150`) | No | Yes | KEEP |
| `install_keep.py` | Shared "is it the same file" and "save a copy first" helpers | Helper module | `install_agents.py:11`, `install_commands.py:11`, `install_core.py:12`, `install_templates.py:24`, `install_user_setup.py:38` | `_backup_target` (`:32-39`) duplicates `install_hooks._backup_path` (`install_hooks.py:535-538`) | No | Yes | KEEP (canonical side of F5) |
| `install_hooks.py` | Copies hook scripts and merges hook registrations into settings.json | Installer | `main.py:87`, `:384`; `install_user_setup.py:37`; `doctor.py:13` | See F5, F6 | No | Yes | FLAG (F5, F6) |
| `install_user_setup.py` | Installs rules, output styles, settings defaults, Orca skills, plugins, Playwright browser setting | Installer | `main.py:95`, `:387` | Holds the generic `_copy_tree` the four installers above could use | No | Yes | KEEP (target of F2) |
| `install_mcp.py` | Registers tool servers with the `claude` CLI | Installer | `main.py:168`, `:257`, `:272`, `:341`; `install_retired_mcp.py:24-25` | Its server table duplicates `mcp/configs/*.json` (already tracked in Pass 2) | No | Yes | KEEP |
| `install_codegraph.py` | Downloads and verifies the pinned codegraph binary | Installer | `install_mcp.py:23` | None | No | Yes | KEEP |
| `install_ccsession.py` | Wires the ccsession tool into the user's home | Installer | `main.py:76`, `:381` | None | No | Yes | KEEP |
| `install_retired_files.py` | Removes installed files a release stopped shipping, proven by hash | Cleanup step | `main.py:288`, `:442` | Shares the names `Finding` and `_classify_file` with `install_retired_mcp.py`, but the fields and logic differ; under 15% the same (estimated by reading) | No | Yes | KEEP |
| `install_retired_data.py` | Generated hash table of retired commands, agents, skills | Generated data | `install_retired_files.py:34`; generator named at `:3` (`scripts/gen_retired_install_data.py`, not opened by me) | None | Regenerated per release | Yes | KEEP |
| `install_retired_mcp.py` | Removes stale tool-server registrations IronClaude wrote | Cleanup step | `main.py:177`, `:273`, `:452` | See row above | Its own comment (`:198-199`) says to remove it once Coder's image stops shipping both servers; not checked whether that has happened | Yes | KEEP |
| `doctor.py` | `superclaude doctor` health check | CLI command | `main.py:529` | Imports two private helpers from `install_hooks` (`doctor.py:13`) | No | Yes | KEEP |
| `ic.py` | Launcher for the packaged `ic` shell script | Console script | `pyproject.toml:67` | None | No | Yes | KEEP |
| `init_lite.py` | `superclaude init-lite` context audit | CLI command | `main.py:580-582` | Own `_atomic_write` at `:221` (F5 family) | No | Yes | KEEP |
| `contract.py` | `superclaude contract keep` command | CLI command | `main.py:600-602` | Same file name as four other `contract.py` files; computed overlap 6% to 8%, so they are unrelated. Own `_atomic_write` at `:45` (F5 family) | No | Yes | KEEP |
| `branch_roles.py` | Reads `.github/branch-roles.conf` | Helper module | `src/superclaude/cli/reflect/config.py:24`, `scripts/apply_org_rulesets.py:27` (P1) | None | No | Yes | KEEP |
| `pragmatic_helper.py` | Builds and checks the helper output style from `pragmatic.md` | Generator | `Makefile:174` | None | No | Yes | KEEP |
| `user_settings_defaults.json` | Default user settings and the pinned plugin catalog | Config data | `install_user_setup.py:232`, `:420` | None | No | Yes | KEEP |

### Package root, `tools/`, `contracts/` (8 profiled)

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `src/superclaude/__init__.py` | Package root; holds the version; imports three `pm_agent` classes (`:12-14`) | Python package file | `main.py:15` | `__version__.py` holds a second, stale version | No | Yes | KEEP |
| `src/superclaude/__version__.py` | Stale `__version__ = "0.4.0"` | Python module | 0 importers (P1) | `__init__.py` | Yes, by `__init__.py` | No | Already tracked in Pass 1 (DELETE); not re-flagged |
| `src/superclaude/pytest_plugin.py` | pytest plugin; imports four `pm_agent` classes (`:14-17`) | pytest plugin | `pyproject.toml:71` | None | No | Yes. This is one production importer of `pm_agent` (answers part of Group 11's question) | KEEP |
| `src/superclaude/tools/__init__.py` | Package marker | Python package file | `Makefile:520` (P1) | None | No | Yes | KEEP |
| `src/superclaude/tools/arch_lint.py` | Checks that shared constants are not redefined | Developer check | `Makefile:520`, `tests/contracts/test_arch_lint.py:18` (P1) | None | No | Yes | KEEP |
| `src/superclaude/contracts/__init__.py` | Shared constants (306 lines) | Python module | `tools/arch_lint.py:56`, `Makefile:521` (P1) | None | No | Yes | KEEP |
| `src/superclaude/contracts/progress.py` | Builds the progress record | Python module | `src/superclaude/cli/sweep/probes.py:35` (P1) | None | No | Yes | KEEP |
| `src/superclaude/contracts/progress.schema.json` | Schema of the progress record | JSON schema | `contracts/progress.py:846` (P1) | None | No | Yes | KEEP |

Not classified: `src/superclaude/contracts/__pycache__/*.pyc` appear in Glob output; they are build output, and I could not confirm they are untracked (no shell).

### `core/` (14 profiled)

All are installed by `install_core.py:62` (glob `*.md`) and listed at `install_core.py:15-33`.

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `BASH_INSPECTION_POLICY.md` | Rule for batching shell inspections | Core instruction file | `install_core.py:17`; imported by `core/CLAUDE.md` line 3 (P1) | None | No | Yes | KEEP |
| `CLAUDE.md` | Always-loaded framework context | Core instruction file | `install_core.py:20` | Root `CLAUDE.md`: computed overlap 23%. Different jobs (root is this repo's own guide) | No | Yes | KEEP |
| `CODEGRAPH.md` | Rules for using the code graph tool | Core instruction file | `install_core.py:21`; `src/superclaude/commands/graph.md:16` (P1) | Plugin copy identical | No | Yes | KEEP |
| `HOW-WE-WORK.md` | Routing guide for commands | Core instruction file | `install_core.py:22`; `src/superclaude/cli/recommend/cache.py:34` (P1) | Identical (445 lines) to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, which has no `src/` counterpart (Glob). That is Group 03's finding | No | Yes | KEEP |
| `ISSUE-BACKLOG.md` | Short issue template for parked work | Template | `tests/cli/test_issue_body_templates.py:9` (P1) | Near-copy of `ISSUE-HANDOFF.md` on purpose; a test compares them (already tracked in Pass 1) | No | Yes | KEEP |
| `ISSUE-FULL.md` | Full issue template | Template | `install_core.py:24`; `src/superclaude/commands/issue.md:21` (P1) | None | No | Yes | KEEP |
| `ISSUE-HANDOFF.md` | Short issue template for handed-off work | Template | `tests/cli/test_issue_body_templates.py:100` (P1) | See `ISSUE-BACKLOG.md` | No | Yes | KEEP |
| `ISSUE-STANDARD.md` | Standard issue template | Template | `install_core.py:26`; `src/superclaude/cli/sweep/ask_format.py:32` (P1) | None | No | Yes | KEEP |
| `ISSUE-TIERS.md` | Rules for picking an issue template | Core instruction file | `install_core.py:27` | None | No | Yes | KEEP |
| `PRINCIPLES.md` | Engineering principles | Core instruction file | `install_core.py:28`; `core/CLAUDE.md:68` (P1) | Plugin copy identical | No | Yes | KEEP |
| `RESEARCH_CONFIG.md` | Research depth settings | Core instruction file | `install_core.py:29`; `tests/core/test_research_config.py:13` (P1) | Plugin copy is only 11% the same (441 vs 141 lines); Group 03's finding | No | Yes | KEEP |
| `RULES.md` | Behaviour rules | Core instruction file | `install_core.py:30`; `core/CLAUDE.md:67` (P1) | Plugin copy identical | No | Yes | KEEP |
| `WORKER-CONTRACT.md` | Rules for commands run as background workers | Core instruction file | `install_core.py:31`; `tests/skills/test_worker_contract.py:19` (P1) | None | No | Yes | KEEP |
| `__init__.py` | Empty package marker | Python package file | `tests/unit/test_cli_install.py:108` | Identical to the other empty `__init__.py` files (trivially) | No | Yes | KEEP |

### `mcp/` (7 profiled) and `modes/` (5 profiled)

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `mcp/MCP_Context7.md` | Describes the Context7 docs server | Reference text | `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:17` (P1); `tests/unit/test_cli_install.py:130` | Plugin copy 99% | No | Not loaded at run time | KEEP (see F7) |
| `mcp/MCP_Playwright.md` | Describes the Playwright server | Reference text | `tests/docs/test_chrome_devtools_mcp_removed.py:14` (P1) | Plugin copy 99% | No | Not loaded | KEEP (see F7) |
| `mcp/MCP_Tavily.md` | Tavily capability reference | Reference text | `tests/docs/test_tavily_doc_alignment.py:114` (P1) | Plugin copy 89% | No | Pinned by a test | KEEP (see F7) |
| `mcp/configs/morphllm.json` | Server template for Morphllm | Config template | `tests/cli/test_install_mcp_registry.py:46` (P1) | Repeats `install_mcp.py:57-61` | No | Compared by a test | KEEP (see F7) |
| `mcp/configs/playwright.json` | Server template for Playwright | Config template | `tests/docs/test_chrome_devtools_mcp_removed.py:15` (P1) | Repeats `install_mcp.py:50-55` | No | Read by a test | KEEP (see F7) |
| `mcp/__init__.py`, `mcp/configs/__init__.py` | Empty package markers | Python package files | `tests/unit/test_cli_install.py:131` | None | No | Only as package markers | KEEP (see F7) |
| `modes/MODE_Brainstorming.md` | Brainstorming behaviour text | Reference text | `.../sc-release-testing-protocol/templates/catalogue.md:9` (P1); `tests/unit/test_cli_install.py:138` | Plugin copy identical | No | Not installed | KEEP (see F7) |
| `modes/MODE_Business_Panel.md` | Business panel behaviour text | Reference text | Same catalogue line (P1) | Plugin copy differs by 1 line | No | Not installed | KEEP (see F7) |
| `modes/MODE_DeepResearch.md` | Research behaviour text | Reference text | `catalogue.md:17` (P1) | Plugin copy 98% | No | Not installed | KEEP (see F7) |
| `modes/MODE_Orchestration.md` | Tool-choice behaviour text | Reference text | `tests/core/test_codegraph_guide.py:140` (P1) | Plugin copy differs by 1 line | No | Content pinned by a test | KEEP (see F7) |
| `modes/__init__.py` | Empty package marker | Python package file | `tests/unit/test_cli_install.py:140` | None | No | Only as package marker | KEEP (see F7) |

### `rules/` (19 profiled) and `output-styles/` (2 profiled)

All `rules/` files are installed by `install_user_setup.py:174-180`.

| File | What it does | Nature | References | Similar files | Superseded? | Currently used? | Recommendation |
|---|---|---|---|---|---|---|---|
| `rules/contextual/context_embedding.md` | Context review rule | Rule text | `install_user_setup.py:40` (group name) | None | No | Yes | KEEP |
| `rules/core/anti_hallucination_task_completion_rules.md` | Evidence and completion rules | Rule text | `rules/contextual/context_embedding.md:45`, `:86`; `rules/core/ib_agent_core.md:288`; `tests/skills/test_review_severity_rule.py:473` | **Byte-identical to `anti_sycophancy.md`** (same sha256, computed table) | No | Yes | KEEP (this is the real one) |
| `rules/core/anti_sycophancy.md` | Should hold the anti-flattery rules. It holds the anti-hallucination text instead: its title (line 2) reads "Anti-Hallucination Controls and Task Completion Standards", and grep `sycophan\|agreement\|flatter` (case-insensitive) in it returns 0 | Rule text, wrong content | `rules/core/ib_agent_core.md:46`, `:291`; `rules/core/quality_gates.md:44`; `rules/contextual/context_embedding.md:91`; `tests/skills/test_review_severity_rule.py:477` | 100% the same as the file above | The real content is missing from the tree | Yes, agents are told to read it | **FLAG (F1)** |
| `rules/core/changelog_maintenance.md` | Changelog rules | Rule text | `docs/developer-guide/release-procedure.md:5` (P1) | None | No | Yes | KEEP |
| `rules/core/file_conventions.md` | File and task naming rules | Rule text | `rules/core/ib_agent_core.md:44` (P1) | None | No | Yes | KEEP |
| `rules/core/ib_agent_core.md` | Core task-execution rules | Rule text | `tests/skills/test_issue_worker_agents.py:905` (P1) | Line 303 says "All 8 rule files"; the folder holds 10 | No | Yes | KEEP |
| `rules/core/quality_gates.md` | Output quality checks | Rule text | `tests/cli/test_install_user_setup.py:44` (P1) | None | No | Yes | KEEP |
| `rules/core/report_templating.md` | Stub-first report rule | Rule text | `rules/core/ib_agent_core.md:402` (P1) | None | No | Yes | KEEP |
| `rules/core/tool_selection.md` | Tool choice rules | Rule text | `rules/core/ib_agent_core.md:52` (P1) | None | No | Yes | KEEP |
| `rules/prompts/agent_library.md` | List of worker and review agents with prompt paths | Rule text | `rules/core/ib_agent_core.md:343` (P1) | None | No | Yes | KEEP |
| `rules/prompts/automated_qa_workflow_qa_prompt.md` | Generic reviewer prompt | Prompt template | `tests/skills/test_review_severity_rule.py:187` (P1) | Base of the three reviewer prompts below | No | Yes | KEEP |
| `rules/prompts/automated_qa_workflow_worker_prompt.md` | Generic worker prompt | Prompt template | `rules/core/ib_agent_core.md:368` (P1) | Short; the three specialised worker prompts are much longer | No | Yes | KEEP |
| `rules/prompts/doc_code_analyst_qa_prompt.md` | Code-analysis reviewer prompt | Prompt template | `tests/skills/test_review_severity_rule.py:188` (P1) | Same heading skeleton as the two reviewer prompts below | No | Yes | KEEP |
| `rules/prompts/doc_code_analyst_worker_prompt.md` | Code-analysis worker prompt | Prompt template | `rules/prompts/agent_library.md:58` (P1) | Same opening and closing blocks as `documentation_expert_worker_prompt.md` | No | Yes | KEEP |
| `rules/prompts/document_review_loop_prompts.md` | Review-loop prompts for the spec panel command | Prompt template | `tests/review/test_review_rules_text.py:9` (P1) | Plugin copy identical | No | Yes | KEEP |
| `rules/prompts/documentation_expert_qa_prompt.md` | Documentation reviewer prompt | Prompt template | `tests/skills/test_review_severity_rule.py:189` (P1) | See matrix | No | Yes | KEEP |
| `rules/prompts/documentation_expert_worker_prompt.md` | Documentation worker prompt | Prompt template | `rules/prompts/agent_library.md:59` (P1) | See matrix | No | Yes | KEEP |
| `rules/prompts/recruiting_expert_qa_prompt.md` | Candidate-scoring reviewer prompt | Prompt template | `tests/skills/test_review_severity_rule.py:190` (P1) | See matrix | No | Yes | KEEP |
| `rules/prompts/recruiting_expert_worker_prompt.md` | Candidate-scoring worker prompt | Prompt template | `rules/prompts/agent_library.md:60` (P1) | See matrix | No | Yes | KEEP |
| `output-styles/pragmatic.md` | The Pragmatic response style | Output style | `src/superclaude/cli/pragmatic_helper.py:25` (P1); `install_user_setup.py:209` | Source of the helper file | No | Yes | KEEP |
| `output-styles/pragmatic-helper.md` | Generated subset of the style for helper agents | Generated output style | `src/superclaude/hooks/scripts/pragmatic-subagent.js:7` (P1); freshness checked at `Makefile:174` | Generated from `pragmatic.md`; duplication is by design | No | Yes | KEEP |

## Duplication Matrix

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| `src/superclaude/rules/core/anti_sycophancy.md` | `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` | 100% (same sha256, computed) | None. The anti-flattery text is absent | FLAG F1: restore the real anti-flattery content; do not merge the two names, because 5 files point at each by name |
| `src/superclaude/cli/install_agents.py` | `src/superclaude/cli/install_core.py` | about 80% (estimated by reading) | Core adds the list of known files and the "kept file differs" report | FLAG F2: route both through `install_user_setup._copy_tree` |
| `src/superclaude/cli/install_agents.py` | `src/superclaude/cli/install_commands.py` | about 80% (estimated by reading) | Commands adds the "kept file differs" report and a fallback source folder | FLAG F2 |
| `src/superclaude/cli/install_templates.py` | `src/superclaude/cli/install_user_setup.py` `_copy_tree` (`:87-128`) | Copy loop about 90% (estimated by reading) | Templates skips an `agent-memory` folder and lists each file in the report | FLAG F2 |
| `src/superclaude/cli/install_hooks.py` `_backup_path` (`:535-538`) | `src/superclaude/cli/install_keep.py` `_backup_target` (`:32-39`) | Same time-stamp format and suffix; about 60% (estimated by reading) | The `install_keep` version avoids overwriting a backup made in the same second; the `install_hooks` version does not | FLAG F5: keep the `install_keep` one |
| `src/superclaude/cli/install_hooks.py` `_atomic_write_json` (`:516`) | `src/superclaude/cli/contract.py` `_atomic_write` (`:45`), `src/superclaude/cli/init_lite.py` `_atomic_write` (`:221`) | Same job (write to a temp file, then rename); bodies not compared line by line | Input type differs (dict, bytes, text) | FLAG F5 (family continues in Groups 10 and 11: grep found 10 more definitions) |
| `src/superclaude/cli/install_retired_files.py` | `src/superclaude/cli/install_retired_mcp.py` | under 15% (estimated by reading) | Same names `Finding`, `_classify_file`; different fields and logic | KEEP both |
| `src/superclaude/cli/contract.py` | `cli/engine/contract.py`, `cli/reflect/contract.py`, `cli/review/decide/contract.py`, `cli/sweep/contract.py` | 7%, 8%, 6%, 6% (computed) | Unrelated modules that share a file name | KEEP all |
| `src/superclaude/core/CLAUDE.md` | root `CLAUDE.md` | 23% (computed) | Installed framework context versus this repo's own guide | KEEP both |
| `src/superclaude/core/HOW-WE-WORK.md` | `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | 100% (computed) | None; the plugin skill has no `src/` counterpart | KEEP the core file; the plugin side belongs to Group 03 |
| `src/superclaude/core/ISSUE-BACKLOG.md` | `src/superclaude/core/ISSUE-HANDOFF.md` | Not computed; near-copy on purpose | A test compares the two | Already tracked in Pass 1; KEEP |
| `src/superclaude/mcp/configs/{morphllm,playwright}.json` | `src/superclaude/cli/install_mcp.py:50-61` | Same command and package per server (read both) | JSON template versus the table the installer really uses | KEEP while tests read them; see F7 |
| `src/superclaude/mcp/configs/{auggie,context7,airis-agent,mindbase}.json` | `src/superclaude/cli/install_mcp.py:42-116` | n/a | Already tracked in Pass 2 (FLAG each) | No new action |
| `rules/prompts/doc_code_analyst_qa_prompt.md` | `rules/prompts/documentation_expert_qa_prompt.md`, `rules/prompts/recruiting_expert_qa_prompt.md` | 16 of about 20 section headings are the same in the same order (heading grep); body overlap not measured | Each adds one domain section | KEEP; these are per-role prompts named one by one in `agent_library.md` and in a test |
| `rules/prompts/doc_code_analyst_worker_prompt.md` | `rules/prompts/documentation_expert_worker_prompt.md` | 9 of about 19 headings the same (heading grep); body overlap not measured | Middle sections are domain-specific | KEEP |
| `src/superclaude/output-styles/pragmatic-helper.md` | `src/superclaude/output-styles/pragmatic.md` | Generated subset | Built by `cli/pragmatic_helper.py`, checked at `Makefile:174` | KEEP both |
| `src/superclaude/{core,mcp,modes,rules}/*` | `plugins/superclaude/{core,mcp,modes,rules}/*` | See computed table `mirror-plugins-vs-src.md` lines 50-93 (11 identical, 13 differ, from 11% to 100%) | Plugin side is the stale one in every differing pair I looked at | Group 03 owns this; no separate action here |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- **F1. FLAG `src/superclaude/rules/core/anti_sycophancy.md`: wrong content.** It is a byte-for-byte copy of `anti_hallucination_task_completion_rules.md` (computed table `exact-duplicates.md:178-180`) and contains no anti-flattery text (grep 0). `rules/core/ib_agent_core.md:291` promises "Truth over agreement, risk assessment, multi-perspective analysis" from it, so every agent told to read it gets the other rule twice. Action: restore the real text from history (its frontmatter line 36 names the old source file) or write it. What settles it: `git log --follow` on the file. `tests/skills/test_review_severity_rule.py:476-479` allow-lists a line of the copied text in this file and must be updated with the fix. Not tracked in Pass 1 or Pass 2 (grep `anti_sycophancy` in `.claude-audit/pass2/`: 0).
- **F2. FLAG `install_agents.py`, `install_commands.py`, `install_core.py`, `install_templates.py`: the same copy loop and report written four times** (lines listed in answer 1). Action: call `install_user_setup._copy_tree` and `_keep_notes` (or move both into `install_keep.py`). Impact: agents and templates would gain the "kept file differs from this version" warning they lack today.
- **F3. FLAG `install_commands.py:150-157`: dead fallback to the stale plugin copy.** If `src/superclaude/commands` were missing, the installer would silently install from `plugins/superclaude/commands`, which holds 23 of the 48 commands (group definition, Group 03). The branch cannot run today: the first candidate exists in a checkout and in a wheel, and a wheel puts plugins at `superclaude/_plugins` (`pyproject.toml:82`), not at the path this code builds. Action: delete lines 150-157 and fix the docstring at `:134-136`. Same kind of stale docstring at `install_agents.py:115-117` (claims a second source that no code implements).
- **F4. FLAG `install_skill.py:91-95` and `:132-134`: the installer also reads the repo-root `skills/` folder in a source checkout.** This is the only loader of root `skills/` I found. Today it changes nothing, because `src/superclaude/skills/confidence-check/` is found first and the name is de-duplicated (`:149-152`). Action: drop the root-folder fallback when Group 04's root `skills/` copy is removed, in the same change.
- **F5. FLAG backup and safe-write helpers duplicated and shared through private names.** `install_hooks._backup_path` duplicates `install_keep._backup_target`; `install_user_setup.py:37` and `doctor.py:13` import underscore-prefixed helpers from `install_hooks`. Action: move `_atomic_write_json` and one backup-name function into `install_keep.py` as public names.
- **F6. FLAG `install_hooks.py:611` `validate_session_id`: used only by tests.** Grep over `src/superclaude/**/*.py`: only the definition; `tests/cli/test_install_hooks.py`: 7 hits. Its own docstring says the hooks do not call it. Action: have the hooks use it, or delete it with its tests.
- **F7. FLAG folders `src/superclaude/modes/` (8 files) and `src/superclaude/mcp/` (15 files): shipped in the package, installed by nothing, read by no code.** Evidence in answer 2. Action: decide per folder between (a) delete it, with its plugin copy and the entries at `tests/unit/test_cli_install.py:128-142`, moving the 5 test-pinned files (`MCP_Playwright.md`, `MCP_Tavily.md`, `MODE_Orchestration.md`, `morphllm.json`, `playwright.json`) under `docs/`, or (b) add an installer. What settles it: whether any user document tells people to open these files; Pass 2 found none in `src/`.
- **F8. FLAG root `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md`: three agents the installer actively removes from users' machines** (`install_retired_data.py:32,33,36`) still sit in the root `agents/` folder. Passed to Group 04 as evidence that the root copy is stale. No action in this group.
- CONSOLIDATE: none. MOVE: none. DELETE: none new (`src/superclaude/__version__.py` is already tracked as DELETE in Pass 1).

## Broken References Found

None verified. `rules/core/DIRECTORY_STRUCTURE.md:134` names `anti_sycophancy_guide.md`; that file is already flagged stale in Pass 2 and I did not check the target.

## Remaining / Not Audited

- `install_mcp.py` beyond lines 24-117, `install_codegraph.py`, `install_ccsession.py`, `doctor.py`, `init_lite.py`, `contract.py`, `branch_roles.py`, `pragmatic_helper.py`, `ic.py`, `pytest_plugin.py`, `tools/arch_lint.py`, `contracts/*`: only imports, function lists and references were read, not full bodies.
- `install_hooks.py`: read lines 500-619 and the function list only.
- `rules/prompts/*`: headings compared by grep; bodies not read, so the overlap figures for that family are heading counts, not line overlap.
- `core/*.md`, `modes/*.md`, `mcp/*.md`, `output-styles/*.md`: not re-read; plugin-side overlap numbers come from the computed tables.
- References marked (P1) were not re-opened.
- Version agreement across files (Group 01's question) was not checked here.
- I have no shell, so nothing was run: no tests, no `git log`, no line-level diff.

## Summary
- DELETE: 0 | CONSOLIDATE: 0 | MOVE: 0 | FLAG: 8 | KEEP: 71 | Broken references: 0

## Notes

- The highest-value finding is F1: an instruction file agents are sent to read holds the wrong rule.
- KEEP count: 79 profiled files, minus 7 files carrying a new FLAG (`anti_sycophancy.md`, the four copy-loop installers, `install_skill.py`, `install_hooks.py`), minus `__version__.py` (already tracked as DELETE).
- The group definition's premise that some retired commands might still exist is settled: none do in `src/`, `plugins/` or root `commands/`. Group 14's questions name `index`, `index-repo`, `tasklist`, `cli-portify`, `roadmap` and `validate-roadmap` as commands to compare; all six are on the retired list and absent from `src/superclaude/commands/`.
