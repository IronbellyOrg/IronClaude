# IronClaude 6.x shipped inventory (research for the release-test catalogue)

Status: complete (S1 to S12 and the total line). Read-only research; this is the only file written (plus scratch files in /tmp: /tmp/sc-tree.txt, /tmp/inv-check/groups.txt).

- Repo: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill (branch clayphi/release-testing-skill)
- Commit: 94aaea587 (`git rev-parse --short HEAD`)
- Package version: 6.1.0 (`grep ^version pyproject.toml`); CHANGELOG top entry `## [6.1.0] - 2026-11-18`
- Method: every count below comes from a command shown next to it. Nothing is from memory.
- The CLI help was read with `.venv/bin/superclaude ... --help` (offline, writes nothing). `install --list` and `mcp --list` were run read-only; their "installed" columns describe THIS host's ~/.claude, not the repo.

## S1 Slash commands

Count command: `ls src/superclaude/commands/*.md | grep -v README | wc -l` prints **38**.
`ls src/superclaude/commands | wc -l` prints 40: the 38 commands plus `README.md` (maintainer notes, not installed; `_EXCLUDE_FILES = {"README.md"}` at src/superclaude/cli/install_commands.py:13) plus `__init__.py` (package marker).
`superclaude install --list` agrees: "Commands: 38 available". Installed to `~/.claude/commands/sc/<name>.md`, invoked as `/sc:<name>`.
Name is the filename stem. Frontmatter `name:` is present only on `agent` (`sc:agent`) and `recommend` (`sc:recommend`); `business-panel` has no `name:` line; so use the filename.
26 of the 38 carry a `## Activation` section (`grep -l '^## Activation' src/superclaude/commands/*.md | wc -l`); the 12 without it (and without a protocol skill) are: agent, analyze, business-panel, cleanup, design, document, explain, help, research, spec-panel, test, worktrees.

The 38 (alphabetical): adversarial, agent, analyze, auggie-review, brainstorm, business-panel, cleanup, cleanup-audit, cli-eval, closeout, coordinator, design, document, explain, git, graph, help, impact, implement, init-lite, issue, pm, post-release, pr-submit, recommend, reflect, release-split, research, spec-panel, spec-panel-stoprule, swarm-wizard, sweep, task, test, troubleshoot, validate-tests, workflow, worktrees.

Commands with no matching skill (12, command-only; loop: `[ -d skills/sc-$b-protocol ] || [ -d skills/sc-$b ]`): agent, analyze, business-panel, cleanup, design, document, explain, help, research, spec-panel, test, worktrees. (Same 12 as the "no `## Activation`" list.)

### Plugin copy (plugins/superclaude/commands/)
`ls plugins/superclaude/commands | wc -l` prints 23 = 22 commands + `__init__.py`. It differs from src: **22 of 38**.
In the plugin copy: agent, analyze, brainstorm, business-panel, cleanup, closeout, design, document, explain, git, help, implement, pm, recommend, reflect, research, spec-panel-stoprule, spec-panel, task, test, troubleshoot, workflow.
Not in the plugin copy (16): adversarial, auggie-review, cleanup-audit, cli-eval, coordinator, graph, impact, init-lite, issue, post-release, pr-submit, release-split, swarm-wizard, sweep, validate-tests, worktrees.
Only six are required to be byte-identical (src/superclaude/commands/README.md step 3: help, recommend, workflow, implement, git, closeout); tests/commands/test_routing_plugin_parity.py:41-47 checks five of them (help, recommend, workflow, implement, git); closeout parity is covered elsewhere or not at all (not verified).
Root-level legacy layout: `/commands` (20 tracked files `sc-*.md`), `/agents` (21 tracked `sc-*.md`), `/skills/confidence-check` (2 tracked), `.claude-plugin/plugin.json` (name `sc`, version 4.3.0). Counts from `git ls-files commands | wc -l` etc. I did not verify whether anything still builds from these; treat them as a stale plugin layout, not a shipped 6.x surface.

## S2 Skills

Count command: `ls -d src/superclaude/skills/*/ | wc -l` prints **30** skill directories (`ls src/superclaude/skills | wc -l` prints 31 with `__init__.py`). `superclaude install --list`: "Skills: 30 available". Installed to `~/.claude/skills/<dir>/`; a folder installs only if it has `SKILL.md`. All 30 have `SKILL.md`.
Columns: S = scripts/, R = refs/, T = templates/, files = `find <dir> -type f | wc -l`. SKILL.md frontmatter `name` is `sc:<x>-protocol` (colon) for most; `confidence-check` is "Confidence Check"; `sc-bare-review`, `sc-crash-recovery`, `sc-recommend`, `sc-spec-panel-stoprule-protocol` use hyphens.

| skill dir | S | R | T | files | paired command |
|---|---|---|---|---|---|
| ccsession-tag | | | | 16 | none (retired /ccsession-tag; holds ccsession launcher + hooks) |
| confidence-check | | | | 3 | none (also `superclaude install-skill confidence-check`) |
| sc-adversarial-protocol | | R | | 6 | adversarial |
| sc-auggie-review-protocol | | R | | 5 | auggie-review |
| sc-bare-review | | R | | 2 | none (no `/sc:bare-review`; helper skill) |
| sc-brainstorm-protocol | | R | | 4 | brainstorm |
| sc-cleanup-audit-protocol | S | | T | 12 | cleanup-audit |
| sc-cli-eval-protocol | | R | T | 8 | cli-eval |
| sc-closeout-protocol | S | R | T | 13 | closeout |
| sc-coordinator-protocol | S | R | T | 15 | coordinator |
| sc-crash-recovery | S | R | | 6 | none (utility skill) |
| sc-git-protocol | S | R | | 10 | git |
| sc-graph-protocol | | | | 1 | graph |
| sc-impact-protocol | | | | 1 | impact |
| sc-implement-protocol | S | R | | 7 | implement |
| sc-init-lite-protocol | | | | 1 | init-lite |
| sc-issue-protocol | S | R | T | 38 | issue |
| sc-pm-protocol | | | | 1 | pm |
| sc-post-release-protocol | | R | T | 9 | post-release |
| sc-pr-submit-protocol | S | R | | 23 | pr-submit |
| sc-recommend | | R | | 4 | recommend (utility skill, no -protocol suffix) |
| sc-reflect-protocol | | R | | 14 | reflect |
| sc-release-split-protocol | | R | | 5 | release-split |
| sc-spec-panel-stoprule-protocol | S | R | | 4 | spec-panel-stoprule |
| sc-swarm-wizard-protocol | | R | T | 5 | swarm-wizard |
| sc-sweep-protocol | | | | 1 | sweep |
| sc-task-protocol | | | | 2 | task |
| sc-troubleshoot-protocol | | R | | 19 | troubleshoot |
| sc-validate-tests-protocol | | | | 3 | validate-tests |
| sc-workflow-protocol | S | R | | 9 | workflow |

Skills with no matching command (4): ccsession-tag, confidence-check, sc-bare-review, sc-crash-recovery. (Loop: strip `sc-` and `-protocol`, test `commands/<b>.md`.)
Commands with no matching skill: the 12 in S1.
Both directions of the pairing are CI-checked by `make verify-sync` Check 1 (command with `## Activation` needs a skill dir) and Check 2 (every `skills/sc-*-protocol/` needs `commands/<name>.md`), Makefile lines 368-396; run in the CI `lint` job.

### Plugin copy (plugins/superclaude/skills/)
`ls plugins/superclaude/skills | wc -l` prints 8 = 7 skills + `__init__.py`: confidence-check, sc-closeout-protocol, sc-git-protocol, sc-implement-protocol, sc-recommend, sc-spec-panel-stoprule-protocol, sc-workflow-protocol. **7 of 30.**
The plugin sc-recommend copy must equal src plus `refs/HOW-WE-WORK.md` (tests/commands/test_routing_plugin_parity.py:29-38).

## S3 Agents

Count command: `ls src/superclaude/agents/*.md | grep -v README | wc -l` prints **45** (`ls src/superclaude/agents | wc -l` prints 47 with `README.md` and `__init__.py`). `superclaude install --list`: "Agents: 45 available". Installed to `~/.claude/agents/<name>.md`. The pinned-body test lists the same 45 (tests/agents/test_agent_frontmatter_policy.py:245-291).

The 45: audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator, auggie-reviewer, backend-architect, confidence-calibrator, debate-orchestrator, deep-research, deep-research-agent, devops-architect, eval-docs-loader, eval-run-reporter, eval-suite-author, evidence-validator, finding-grader, implement-retry-adviser, issue-estimator, issue-judge-t1, issue-judge-t2, issue-judge-t3, issue-worker-t1, issue-worker-t2, issue-worker-t3, merge-executor, performance-engineer, pm-agent, python-expert, quality-engineer, refactoring-expert, reflect-reviewer, repo-index, requirements-analyst, reuse-auditor, rf-qa, rf-qa-qualitative, root-cause-analyst, security-engineer, self-review, socratic-mentor, system-architect, technical-writer, troubleshoot-analyst, workflow-reviser.

Plugin copy: `ls plugins/superclaude/agents | wc -l` prints 21 = **20 agents** + `__init__.py`: backend-architect, deep-research, deep-research-agent, devops-architect, finding-grader, implement-retry-adviser, performance-engineer, pm-agent, python-expert, quality-engineer, refactoring-expert, repo-index, requirements-analyst, root-cause-analyst, security-engineer, self-review, socratic-mentor, system-architect, technical-writer, workflow-reviser. 25 of the 45 are not in the plugin (the policy test allows only debate-orchestrator and merge-executor to lack a plugin copy among the artifact-blocked set, tests/agents/test_agent_frontmatter_policy.py:52).
Agent-owned hook: `issue-estimator` declares a PreToolUse hook (`~/.claude/hooks/estimate-agent-guard.sh`, matcher `Read|Grep|Glob|Write`) in its own frontmatter (src/superclaude/agents/issue-estimator.md:7-12); it is not in settings.json.
The installed ~/.claude on this host lists "52 installed" agents because 7 retired ones remain there; that is host state, not repo state.

## S4 Hooks

Sources: `find src/superclaude/hooks -type f | grep -v __pycache__ | wc -l` prints 24 files = 20 scripts in `hooks/scripts/` (19 `.sh` + 1 `.js`), `hooks.json`, `README.md`, `__init__.py`, `auggie-projects.txt.example` (seed data). Plus 1 script in `src/superclaude/scripts/session-init.sh` and 2 in `src/superclaude/skills/ccsession-tag/hooks/` (session-start.sh, session-name.sh). **23 hook scripts in total** (20 + 1 + 2).
Installer list: `_FRESHNESS_SCRIPTS` (20 names) + `_LEGACY_SCRIPTS = ["session-init.sh"]` at src/superclaude/cli/install_hooks.py:42-106; deployed to `~/.claude/hooks/` with chmod 755. Seed file `auggie-projects.txt.example` -> `~/.claude/auggie-projects.txt` only when absent (install_hooks.py:112-114). ccsession hooks stay in `~/.claude/skills/ccsession-tag/hooks/`.
`make verify-sync` "Installer Registration" (Makefile lines 307-326) fails if `hooks/scripts/*.sh|*.js` and `_FRESHNESS_SCRIPTS` differ.

Registrations. `src/superclaude/hooks/hooks.json`: `jq '[.hooks[][].hooks[]]|length'` = **19 registrations** over 8 events (SessionStart, UserPromptSubmit, SessionEnd, PreToolUse, PostToolUse, SubagentStart, SubagentStop, Stop), 17 distinct scripts (launch-level-guard.sh and ccsession session-name.sh are each registered twice). The installer merges these additively into `~/.claude/settings.json` (backup `settings.json.bak.<ISO>`, atomic write, refuses a malformed file; install_hooks.py header lines 1-19).
Project-local `.claude/settings.json` (tracked, `git ls-files .claude`): 2 PreToolUse registrations (reject-workspace-writes.sh, sc-recommend-phase0.sh), commands resolved through `$CLAUDE_PROJECT_DIR/.claude/hooks/`.

### Freshness group (edit-time freshness, read-before-edit, session-context envelope)
| script | event / matcher | what it does |
|---|---|---|
| freshness-session-start.sh | SessionStart `*` | Emits the `<session-context>` envelope at startup/resume; compacts reads.jsonl. |
| freshness-user-prompt.sh | UserPromptSubmit | Per-turn `<session-context>` envelope (turn, delta, git state, changed_since_last_turn). |
| freshness-pre-edit.sh | PreToolUse `Edit\|Write` | Read-before-edit gate: exit 2 when the target was not Read or changed since (it blocked my own first Edit this session). |
| freshness-post-read.sh | PostToolUse `Read`, async | Records successful Reads (reads.jsonl, tool-call counter). |
| freshness-subagent-start.sh | SubagentStart | Subagent counter + injects the Bash inspection batching policy unless CLAUDE.md already carries it. |
| freshness-subagent-stop.sh | SubagentStop, async | Decrements the subagent counter. |
| freshness-file-changed.sh | NOT registered | Kept on disk for a future FileChanged design (install_hooks.py:35-41). |
| auggie-flag-clear.sh | PostToolUse matcher `mcp__auggie__.*\|...\|mcp__litellm__augment_code-.*` | Clears the "auggie first" sticky flag after an Augment search call. Grouped with freshness by the installer (install_hooks.py:50-53). |

### Everything else (15)
| script | event / matcher | what it does |
|---|---|---|
| session-init.sh (src/superclaude/scripts/) | SessionStart | Prints git status, a token-budget reminder and a core-services list. |
| codegraph-session-start.sh | SessionStart `startup` | Starts one detached `codegraph init --yes` in a checkout lacking `.codegraph/codegraph.db`; fail-open, silent. |
| ccsession-tag/hooks/session-start.sh | SessionStart `startup\|resume` | Exports CLAUDE_SESSION_ID, hands payload to session-name.sh. |
| ccsession-tag/hooks/session-name.sh | UserPromptSubmit and SessionEnd | Keeps ccsession's name list in step with the Claude Code session name. |
| pragmatic-subagent.js | SubagentStart (needs node) | Injects `~/.claude/output-styles/pragmatic.md` into every subagent. |
| block-bare-python.sh | PreToolUse `Bash` | UV-only gate: exit 2 on bare python/python3/pip/pip3 (issue 357). |
| require-orca-worktree-agent.sh | PreToolUse `Bash` | Exit 2 on `orca worktree create` without `--agent`. |
| launch-level-guard.sh | UserPromptSubmit and PreToolUse (broad matcher) | L1 launch-level guard for sessions the issue-claim script bound (issue 394); ordinary sessions pass. |
| launch-job-identity.sh | PreToolUse `Bash` | Same-user job identity adapter for governed sessions (prepare/run/identify). |
| launch-level-pre-push.sh | NOT in settings; git `pre-push` hook placed in a worktree by the Orca launcher (L2, issue 441) | Refuses a governed push to main, master or integration (exit 1); an ordinary push exits 0 silently. |
| worker-stop-guard.sh | Stop | Log-only worker Stop guard (issue 950); always exit 0. |
| run-ledger-record.sh | NOT registered (header says a separate change registers it) | PostToolUse(Bash) appender: records new Orca Runs in the Run ledger via `superclaude sweep ledger --add`. |
| estimate-agent-guard.sh | agent frontmatter of issue-estimator only | Confines the estimator to its two input files and one output file (issue 721). |
| reject-workspace-writes.sh | project `.claude/settings.json` PreToolUse `Write\|Edit` | Denies writes to `.claude/skills/*-workspace/**` with a redirect to `.dev/eval-workspaces/`. |
| sc-recommend-phase0.sh | project `.claude/settings.json` PreToolUse `Skill` | Advisory reminder when `sc-recommend` is invoked; always exit 0. |

Registered in global hooks.json: 17 distinct scripts. Not in hooks.json: freshness-file-changed (unregistered), launch-level-pre-push (git hook), run-ledger-record (unregistered), estimate-agent-guard (agent frontmatter), reject-workspace-writes and sc-recommend-phase0 (project-local). 17 + 6 = 23.

### Plugin copy (plugins/superclaude/hooks/)
`ls plugins/superclaude/hooks/scripts | wc -l` prints 15 (src has 20). Missing from plugin: estimate-agent-guard.sh, pragmatic-subagent.js, reject-workspace-writes.sh, sc-recommend-phase0.sh, worker-stop-guard.sh (`diff <(ls src/.../scripts) <(ls plugins/.../scripts)`). Plugin hooks.json has 14 registrations over 6 events (no SessionEnd, no Stop, no pragmatic-subagent, no ccsession hooks). Observed drift: plugin registers freshness-subagent-start.sh with `async: true`; src registers it synchronously. Not investigated further.

## S5 CLI

Entry points (pyproject.toml lines 70-76): console scripts `superclaude = superclaude.cli.main:main` and `ic = superclaude.cli.ic:main`; pytest plugin `superclaude = superclaude.pytest_plugin` (entry point group pytest11). Registration of the groups: src/superclaude/cli/main.py lines 18-608 (`@main.command()` for install, mcp, update, install-skill, doctor, version; `main.add_command(...)` lines 559-608 for the 13 groups/commands).
Method: `.venv/bin/superclaude --help`, then a recursive walk of every `Commands:` block to depth 4 (`walk()` over `--help`, output saved as /tmp/sc-tree.txt, 104 lines). `wc -l /tmp/sc-tree.txt` = 104 entries: 19 top-level, 85 below them. 19 of the 104 are group nodes that only hold subcommands, so **85 runnable leaf commands** (leaf test: no other line starts with "<line> ").

Top-level (19): asks, contract, doctor, estimate, eval, init-lite, install, install-skill, issue-pipeline, issue-watch, mcp, observe, recommend, reflect, review, swarm, sweep, update, version.

Full tree (g = group node):
- asks (g): install-net, net-status, relay
- contract (g): keep
- doctor; init-lite; install; install-skill; mcp; observe; update; version (leaf, 8 top-level leaves)
- estimate (g): acquire, build-dataset, build-table, collect, rebuild, survey, table
- eval (g): describe, doctor, list, run
- issue-pipeline (g): adopt-create, adopt-mark, advance, check-approval, claim-status, complete, handoff-create, handoff-mark, handoff-show, init, pending-list, plan-hash, publish-ok, record-create, record-mark, record-show, release-worker, route-floor (g: check), stage-status, steps-check
- issue-watch (g): check-config, init-state, once, reset, run-all, slo, status
- recommend (g): cache (g: get, put), dispatch, eval (g: plugin, run), telemetry (g: append)
- reflect (g): contract-status, run
- review (g): cluster, fixcheck, ledger (g: capture, defer, revise, verdict), manifest (g: advance, init, validate), merge, panel (g: resolve, validate), safety-scan, telemetry (g: append, load, taskvars), verify-citations
- swarm (g): attach, kill, logs, run, scaffold, status, validate, validate-lenses
- sweep (g): ledger, run

Group nodes (19): 11 top-level (asks, contract, estimate, eval, issue-pipeline, issue-watch, recommend, reflect, review, swarm, sweep) + 8 nested (issue-pipeline route-floor, recommend cache, recommend eval, recommend telemetry, review ledger, review manifest, review panel, review telemetry).
CLI groups removed in 6.0.0 (CHANGELOG.md lines 122-132): prd, cleanup-audit, cli-portify, roadmap, tasklist, sprint. Only `prd` is asserted absent by a test (tests/cli/test_cli_registration.py:103); the others are absent from the walked tree above. `superclaude uninstall` does NOT exist (no such command in the tree; `grep -rIl uninstall src/superclaude/cli/*.py` only hits install_retired_mcp.py).
Flags worth a row each (from `--help`): `install [--target][--force][--list]`, `update [--target]`, `doctor [--verbose]`, `install-skill SKILL_NAME [--target][--force]`, `mcp [-s/--servers][--list][--scope local|project|user][--dry-run]`, `init-lite --context-optimized [--project-root][--output][--dry-run][--scaffold][--force]`, `sweep run [--run][--window][--root][--output]`, `observe [--once][--width][--ascii][--fixture][--run][--snapshot][--questions]`.
Offline behaviour: all `--help` calls above ran offline and wrote nothing. `install --list` and `mcp --list` are read-only. `install` (without `--list`), `update`, `mcp --servers ...` write under ~/.claude and call `claude` / the network, so I did not run them.

## S6 Installer and upgrade paths

Code: src/superclaude/cli/main.py (`install` line 46, `update` line 356, `install_skill` line 476, `doctor` line 509) and the `install_*.py` modules in src/superclaude/cli (agents, ccsession, codegraph, commands, core, hooks, keep, mcp, retired_data, retired_files, retired_mcp, skill, skills, templates, user_setup).

| path | what it does | what it writes |
|---|---|---|
| `superclaude install --list` | Read-only list of core files, commands, agents, skills, templates, codegraph MCP state, retired MCP names with installed/not-installed marks (main.py:89-174). | nothing |
| `superclaude install` | 10 steps (main.py:176-296): 1 core files; 2 commands; 3 agents; 4 skills; `wire_ccsession`; 5 hooks (scripts + settings merge); 6 templates; 7 user setup; 8 codegraph (required; failure exits 1); 9 retire stale MCP registrations; 10 retire commands/skills/agents no longer shipped. Existing files are kept unless `--force`; `--force` is not forwarded to codegraph. | see list below |
| `superclaude install --force` | Same, overwrites existing framework files (user data such as auggie-projects.txt is still never overwritten, install_hooks.py:108-111). | same |
| `superclaude install --target DIR` | Redirects only the commands folder (default `~/.claude/commands/sc`). | commands in DIR |
| `superclaude update` | Same components as install with `force=True` for core, commands, agents, skills, hooks, templates, user setup, plus the retire-files step; read-only MCP notice; no codegraph phase (main.py:356-461). | same |
| `superclaude install-skill NAME [--target][--force]` | Installs one skill (default `~/.claude/skills`). | `~/.claude/skills/NAME/` |
| `superclaude mcp [--list][--servers X][--scope][--dry-run]` | Registers MCP servers through the `claude` CLI (default scope user). | `~/.claude.json` entries via `claude mcp add` |
| `superclaude doctor [--verbose]` | 7 checks (src/superclaude/cli/doctor.py:30-49): pytest plugin loaded; agents installed; skills installed (commands resolve their skills); configuration; ccsession; codegraph; retired MCP. Exit 1 if any fails. | nothing |
| uninstall | **Does not exist.** Retirement only removes items a past release shipped and whose sha256 proves IronClaude wrote them (install_retired_files.py module docstring). | n/a |
| `./update.sh` (repo root, 8 lines) | `pipx install --force ./`, `superclaude install --force`, `make sync-dev`, `superclaude doctor`. | pipx env, ~/.claude, repo `.claude/` mirrors |
| `make install` (Makefile:5-11) | `uv pip install -e ".[dev]"` only: editable dev install into the venv. | venv only, nothing under ~/.claude |
| `make sync-dev` / `make verify-sync` | Copies src skills/agents/commands/hooks/templates to repo `.claude/` (gitignored mirrors) / checks they agree. | repo `.claude/` |
| `make doctor`, `make verify`, `make test-plugin` | Wrappers over `superclaude doctor`, version/plugin checks. | nothing |

What `install` / `update` write (all under the user's home):
- `~/.claude/*.md`: 15 core docs (S9). `superclaude install --list`: "Core: 15 available".
- `~/.claude/commands/sc/*.md`: 38 commands.
- `~/.claude/agents/*.md`: 45 agents.
- `~/.claude/skills/<30 dirs>/`.
- `~/.local/bin/ccsession` and companion links, `~/.claude/ccsession.env` seeded when absent (`wire_ccsession` in install_ccsession.py).
- `~/.claude/hooks/` (20 scripts + session-init.sh), merge into `~/.claude/settings.json` with `settings.json.bak.<ISO>`, seed `~/.claude/auggie-projects.txt` when absent.
- `~/.claude/templates/` (53 files: documents 14, modularization-template-review 28, workflow 11).
- `~/.claude/rules/{core,contextual,prompts}/` (21 files) plus exact-path `claudeMdExcludes` entries in settings.json so rules are not auto-loaded (install_user_setup.py lines 1-12).
- `~/.claude/output-styles/pragmatic.md`.
- settings.json defaults only for keys the user has not set (src/superclaude/cli/user_settings_defaults.json: outputStyle Pragmatic, model, effort, env, enabledPlugins, extraKnownMarketplaces, `ironclaudeMarketplace` catalog with ponytail v5.3.3 and typesafe v0.6.2 pinned by sha).
- `~/.claude/ironclaude-marketplace/.claude-plugin/marketplace.json` on every run; plugins installed with the `claude` CLI.
- Orca skills `computer-use`, `orca-cli`, `orchestration` into `~/.claude/skills`, generated by the Orca CLI when it is installed (install_user_setup.py, `_ORCA_SKILLS`).
- Playwright plugin turned off once per machine (marker `~/.claude/.superclaude-playwright-off`).
- codegraph: pinned v1.6.2 binary under `~/.codegraph/` (receipt `~/.codegraph/.superclaude-receipt.json`), link `~/.local/bin/codegraph`, user-scope MCP registration (install_codegraph.py:26, 54-68).
Network use: codegraph download, Orca skills, plugin installs (bounded 30 s, install_user_setup.py `_NETWORK_BUDGET`). `superclaude install` has a 60-second limit in Coder workspaces (same file, comment above `_ORCA_TIMEOUT`).
Retire steps: install_retired_files.py (commands/skills/agents, sha256-proven) and install_retired_mcp.py (`serena`, `codebase-memory-mcp` user-scope registrations); both are non-fatal and never change the exit code (install_retired_mcp.py behaviour is pinned by tests/cli/test_install_retired_mcp.py:538).

## S7 MCP surface

Registry: `superclaude mcp --list` (read-only, run) prints: AIRIS MCP Gateway (`airis-mcp-gateway`, recommended) plus 7 individual servers: context7, playwright, morphllm-fast-apply (needs MORPH_API_KEY), tavily (needs TAVILY_API_KEY), auggie, codegraph, litellm (hosted Augment search, Tavily and Context7 behind one endpoint). Registry code: src/superclaude/cli/install_mcp.py (`list_available_servers` line 1317, `install_mcp_servers` line 1362, `install_airis_gateway` line 243, `install_codegraph_mcp` line 922).
- `superclaude install` registers only **codegraph** (user scope, required phase). All other servers are opt-in through `superclaude mcp`.
- codegraph: pinned v1.6.2, SHA-256 per platform (linux-x64, linux-arm64, darwin-x64, darwin-arm64) in src/superclaude/cli/install_codegraph.py:26-35 (`VERSION` line 26, `SHA256` line 28); tool list `node,search,callers,callees,impact,files,status` (line 35); receipt-backed removal. Binary discovery: PATH, then `~/.local/bin`; on this host `install --list` reports `/opt/codegraph/v1.6.2/bin/codegraph (1.6.2)`, "User registration: matches".
- Retired MCP registrations (user scope) checked and removed by install only when provably IronClaude's: `serena`, `codebase-memory-mcp` (`install --list` shows both "absent" here). Serena is retired, not shipped. Docs: docs/user-guide/mcp-installation.md.
- No project `.mcp.json` is tracked (`git ls-files | grep '^\.mcp'` prints nothing); tests/cli/test_mcp_project_config.py:14-16 passes vacuously when the file is absent and fails if it registers `auggie-mcp`.
- Shipped MCP docs and configs inside the package (not installed by `install`): src/superclaude/mcp/MCP_Airis-Agent.md, MCP_Auggie.md, MCP_Context7.md, MCP_Mindbase.md, MCP_Morphllm.md, MCP_Playwright.md, MCP_Tavily.md (7 `.md`) and configs/{airis-agent,auggie,context7,mindbase,morphllm,playwright}.json (6). Plugin copy has 4 `.md` (Context7, Morphllm, Playwright, Tavily) plus `configs/`.
- Framework default plugins (not MCP servers): ponytail, typesafe (pinned marketplace), frontend-design, notion, dropbox, google-cloud-storage, understand-anything enabled; playwright plugin disabled (user_settings_defaults.json:31-40).
- CI proves codegraph install end to end: the `doctor-check` job runs `superclaude install` then `superclaude doctor --verbose` (S10).

## S8 ccsession and other launchers and scripts

- **ccsession** (shipped inside the `ccsession-tag` skill folder, 16 files): `ccsession` (bash launcher), `ccsession-orca` (the command Orca's "Claude (CLI)" agent must be configured with; CLAUDE.md "Orca session launches"), `ccsession-models.json`, `ccsession.env.example`, `install.sh`, `local-gateway-alias-proxy.py`, `models.py`, `retention.py`, `scan_sessions.py`, `session_keep.py`, `unseed-env.py`, `hooks/session-start.sh`, `hooks/session-name.sh`, `MODEL-TIERS.md`, `README.md`, `SKILL.md` (`find src/superclaude/skills/ccsession-tag -type f | wc -l` = 16). `superclaude install` wires it to `~/.local/bin/ccsession`; `doctor` has a ccsession check.
- **ic** (second console script): `src/superclaude/cli/ic.py` execs `src/superclaude/scripts/ic` (bash: launches claude with `--dangerously-skip-permissions` and model-alias presets from `~/.aienv`; `-p`, `-H/-S/-O`, `--no-yolo`). Test: tests/cli/test_ic_launcher.py.
- **Repo-root launchers**: `./superclaude` (3-line wrapper, `uv run superclaude "$@"`), `./update.sh` (S6).
- **src/superclaude/scripts/** (package data): `ic`, `session-init.sh`, `clean_command_names.py`, `README.md`.
- **Repo `scripts/`** (dev tooling, not installed): ab_test_workflows.py, analyze_workflow_metrics.py, apply_org_rulesets.py, build_superclaude_plugin.py (`make build-plugin`), cleanup.sh, complexity_facts.py, gen_retired_install_data.py, githubhttps.sh, merged_pr_log.py, precommit_block_claude_mirrors.sh, precommit_verify_bare_review_sync.sh, reflect_cluster_pairs.py, reflect_consumer_inventory.py, reflect_shadow_exit.py, reflect_stage0a_replay.py, reflect_verdict_replay.py, run_swarm_real_e2e.sh, swarm_env_readiness.sh, verify_deps.py (`make verify-deps`), worktree_cleanup.py, plus README.md and notes (`ls scripts`).
- **Skill-owned scripts** (run by skills, listed as S in the S2 table): cleanup-audit, closeout, coordinator, crash-recovery, git, implement, issue (largest), pr-submit, spec-panel-stoprule, workflow.
- **Python packages that back shipped behaviour** (src/superclaude/): pytest plugin `pytest_plugin.py` (fixtures confidence_checker, self_check_protocol, reflexion_pattern, token_budget, pm_context, checked in CI lint job "Check available fixtures"), `pm_agent/` (confidence, reflexion, self_check, token_budget), `execution/` (parallel, reflection, self_correction), `pr_submit/` (fsm, ci, classifier, conflicts, detection, loop_guard, merge_guard, recovery, reviewers, run_log, severity_router), `tools/arch_lint.py` (`make lint-architecture`), `contracts/`, `examples/` (3 files).

## S9 Core docs, templates, rules, output style

- **Core docs** (`ls src/superclaude/core/*.md | wc -l` = **15**; installed to `~/.claude/` by `install_core_files`, list `KNOWN_CORE_FILES` in src/superclaude/cli/install_core.py): BASH_INSPECTION_POLICY.md, BUSINESS_PANEL_EXAMPLES.md, BUSINESS_SYMBOLS.md, CLAUDE.md, CODEGRAPH.md, HOW-WE-WORK.md (the routing guide; canonical copy; its level table is copied into core/CLAUDE.md; byte copy also lives at plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md), ISSUE-BACKLOG.md, ISSUE-FULL.md, ISSUE-HANDOFF.md, ISSUE-STANDARD.md, ISSUE-TIERS.md, PRINCIPLES.md, RESEARCH_CONFIG.md, RULES.md, WORKER-CONTRACT.md. `superclaude install --list` prints "Core: 15 available". Plugin copy `plugins/superclaude/core/` holds only 6 of them (BUSINESS_PANEL_EXAMPLES, BUSINESS_SYMBOLS, CODEGRAPH, PRINCIPLES, RESEARCH_CONFIG, RULES).
- **Templates** (`find src/superclaude/templates -type f | wc -l` = **53**; installed to `~/.claude/templates/`; `install --list` "Templates: 53 available"): documents/ 14, modularization-template-review/ 28, workflow/ 11 (counts by `find ... | wc -l` per folder).
- **Rules** (`find src/superclaude/rules -type f | wc -l` = **21**): core/ 10, contextual/ 1, prompts/ 10. Installed to `~/.claude/rules/<group>/` and excluded from auto-load by exact path in settings `claudeMdExcludes` (src/superclaude/cli/install_user_setup.py docstring; tests/cli/test_install_user_setup.py:22 and :52).
- **Output styles**: 1 file, src/superclaude/output-styles/pragmatic.md, installed to `~/.claude/output-styles/`; default `outputStyle: Pragmatic` in user_settings_defaults.json; injected into subagents by pragmatic-subagent.js.
- **Modes** (7, src/superclaude/modes/MODE_*.md: Brainstorming, Business_Panel, DeepResearch, Introspection, Orchestration, Task_Management, Token_Efficiency): shipped in the package and the plugin, not written by `install` (not in `install --list`).
- **Examples** (3): src/superclaude/examples/{deep_research_workflows.md, release-spec-template.md, tdd_template.md}; not installed.
- Docs: `docs/testing/v5.0.0` and `docs/testing/v6.0.0` already hold earlier release-test records (README.md, c-e2e-run.sh, c-e2e-transcript.txt, post-release-manifest.json, post-release-report.md; v5.0.0 also `impact-validation`, `sysop`, `user`; v6.0.0 also `audit.log`). `docs/developer-guide/release-procedure.md` (220 lines) is the release procedure. Not read in depth.

## S10 Existing automated coverage and CI

Totals: `git ls-files tests | grep -c 'test_.*\.py$'` = **802** test files in 31 folders plus one root file (tests/test_precommit_evidence_exclusions.py). Folder counts (same command per folder): cli 138 (of which cli/eval 74, cli/reflect 39, top-level 25), swarm 119, skills 76, audit 71, pr_submit 47, troubleshoot 43, pipeline 34, observe 32, issue_watch 30, review 26, issue_pipeline 26, hooks 21, vcs 18, commands 17, estimate 16, unit 12, sweep 12, worktree_cleanup 10, core 10, recommend 8, docs 8, run_ledger 6, org_rulesets 6, paid 4, agents 4, complexity_facts 2, one each in merged_pr_log, integration, contracts, audit-trail, asks.
`tests/audit` (71) and `tests/pipeline` (34) test internal libraries (`src/superclaude/cli/audit`, `cli/pipeline`) that no CLI command in S5 exposes any more; they are not a shipped surface.
The suites are static text and unit tests. No test starts a Claude session and runs a `/sc:` command; the only live tests are `tests/paid/` (4 files; `test_harness.py` is "free tests of the paid suite's mechanics, no session starts") and cliEval real evals. A release test that drives a command through a model is new ground.

### CI (.github/workflows/test.yml, read in full)
Triggers: `push` and `pull_request` to `master` and `integration`, plus `workflow_dispatch`. Python 3.10, uv.
- `test`: `uv pip install -e ".[dev]" "pytest-xdist>=3.5,<4"`, `make sync-dev`, `pytest -v --tb=short --color=yes -n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py`. No marker filter, so everything under tests/ runs.
- `swarm-marker-matrix`: `pytest tests/swarm/ -m imm` and `-m inv` (marker maps in tests/swarm/conftest.py).
- `lint`: ruff check and format on src/ and tests/; pytest plugin loaded; fixtures listed; `make verify-deps`; `make sync-dev`; `make verify-sync`; `make lint-architecture`; then `pytest tests/cli/test_verify_sync_hooks.py` serially.
- `doctor-check`: installs Node 22, `npm install -g @anthropic-ai/claude-code@2.1.286`, `superclaude install`, `superclaude doctor --verbose` (the only job that exercises the real installer and codegraph download).
- `test-summary`: fails when any of the four failed or was cancelled.
Other workflows: `.github/workflows/boundary-guard.yml` (PR only, paths swarm/merge.py and its test), `.github/workflows/contract3-generator-constraint-lint.yml` (PR only, paths `**/gates.py`, `**/structural_checkers.py`, `**/*_validator.py`). Neither covers a shipped surface.
No workflow runs on a tag or release, and none installs from the built wheel (`grep -n releas .github/workflows/*.yml` hits only a comment). The `build-plugin` target and `sync-plugin-repo` are not run in CI.

### Tests that enumerate a shipped surface and fail when a new item is not registered
| test | what it enumerates | fails when | file:line |
|---|---|---|---|
| test_every_agent_file_has_a_body_pin_and_every_pin_a_file | `src/superclaude/agents/*.md` (minus README) vs `_BODY_SHA256` | a new agent has no sha pin, or a pin has no file | tests/agents/test_agent_frontmatter_policy.py:298 (dict at 245-291; helper `_agent_names` at :84-85) |
| test_agent_body_is_unchanged | the 45 pinned agents | any agent body edit | tests/agents/test_agent_frontmatter_policy.py:307-313 |
| test_command_dispositions_trace_appendix_c_and_inventory | `commands/*.md` (minus README) minus `_POST_REFRESH_ADDITIONS` equals the frozen active set minus `_POST_REFRESH_REMOVALS` | a new command is not added to `_POST_REFRESH_ADDITIONS` (lines 37, 43-56 hold the sets) | tests/recommend/test_routing_refresh.py:631-679 (assert at :661-662) |
| test_retired_identities_have_no_shipped_command | retired set `{estimate, sc, select-tool, task-mcp}` | a retired name ships as a command | tests/recommend/test_routing_refresh.py:617-628 |
| test_other_commands_membership_and_live_references | the routing guide's "Other commands" table must equal `_OTHER_COMMANDS` (10 commands: closeout, coordinator, git, graph, impact, issue, sweep, worktrees, agent, pm) | the table or the set changes without the other | tests/core/test_how_we_work_routing_table.py:283-299 (set at :27-38) |
| test_every_command_and_skill_token_exists | every `/command` token in guide routing rows must resolve to a real primitive | a routed command or skill is removed | tests/core/test_how_we_work_routing_table.py:205-209 |
| test_distributable_commands_have_opening_frontmatter_delimiters | `commands/*.md` | a new command lacks `---` first line | tests/commands/test_frontmatter_delimiters.py:11-28 |
| test_model_alias_policy (several) | all `agents/*.md`, `skills/*/SKILL.md`, `commands/*.md` | a new primitive hardcodes a model id | tests/skills/test_model_alias_policy.py:172-174, 196, 228 |
| test_sc_recommend_plugin_tree_mirrors_src_plus_guide | sc-recommend skill tree | the plugin copy drifts | tests/commands/test_routing_plugin_parity.py:29-38 |
| test_readme_listed_command_mirrors_match_src | help, recommend, workflow, implement, git | plugin copy drifts | tests/commands/test_routing_plugin_parity.py:41-47 |
| test_eval_group_registers_m1_subcommands / test_pre_existing_command_help_still_invokable | a frozen set of 9 top-level CLI commands (set at :31-43) and the eval M1 subcommands | one of the 9 is removed or breaks `--help`. **A new top-level command does NOT fail**: the set lacks asks, contract, estimate, issue-pipeline, issue-watch, observe, reflect, review, swarm, sweep (10 of 19 unlisted) | tests/cli/test_cli_registration.py:31-43, 89-100 |
| test_worker_stop_guard registration tests | `worker-stop-guard.sh` in `_FRESHNESS_SCRIPTS` once and in hooks.json | the hook is unregistered | tests/hooks/test_worker_stop_guard_registration.py:13-53 |
| launch-level guard registration | `launch-level-guard` in both src and plugin hooks.json | unregistered in either | tests/hooks/test_launch_level_guard_registration.py:1-19 |
| auggie flag-clear prefix tests | hooks.json matcher vs script case body, src vs plugin matcher | prefix drift | tests/hooks/test_auggie_flag_clear_mcp_prefix.py:154,234 |
| test_data_names_are_absent_from_the_shipped_sources etc. | retired-name data vs shipped names | a shipped name appears in the retired data | tests/cli/test_install_retired_files.py:99-128, :408 |
| test_retired_docs_absent | `.md` under several roots | a retired doc reappears | tests/docs/test_retired_docs_absent.py:42 |
| test_agent_directories_are_populated + artifact-block tests | src and plugin agent folders | an agent loses the Artifact-tool block | tests/agents/test_agent_frontmatter_policy.py:111-160 |

Mechanical (non-pytest) enumerators in `make verify-sync` (CI `lint` job): Skills/Agents/Commands/Hooks/Templates src vs `.claude/` sync (Makefile lines 170-300); "Installer Registration": `hooks/scripts/*.sh|*.js` must equal `_FRESHNESS_SCRIPTS` (lines 307-326); Check 1/2 command-skill pairing (368-396); Check 3/4 command size limits (398); Check 6 `## Activation` present (413); Check 8 skill frontmatter (429); Check 9 `-protocol` naming (441); Check 10 no `*-workspace` dir (453); Check 11 contract-constant anti-duplication (467).
Not enumerated anywhere I found: the CLI top-level roster (see the gap in the table), skills as a roster (only pairings and frontmatter), hooks.json registrations as a whole (only per-hook registration tests), core-doc roster beyond `KNOWN_CORE_FILES` use, templates, rules (only that references resolve), output styles.

### Existing test coverage per group (group ids from S12)
"Command-text" tests read the markdown and pin wording; they do not run the command.
| group | tests that already cover it (under /home/coder/workspaces/worktrees/IronClaude/release-testing-skill/tests) | gap |
|---|---|---|
| G01 routing, help | recommend/ (8 files: best_model, cache, cli_registration, dispatch, eval_pipeline, plugin_eval, routing_refresh, telemetry); core/test_how_we_work_routing_table.py, test_claude_md_routing_block.py; commands/test_help_command.py, test_help_text_fixes.py, test_routing_plugin_parity.py; skills/test_sc_recommend_routing_contract.py; cli/test_how_we_work_install.py | no live routing run (the suite pins text; commands/README.md step 5 says so) |
| G02 plan, implement | commands/test_workflow_command.py; skills/ 9 `test_implement_*`, `test_workflow_archive|criteria_citation|remediation`, 3 `test_plan_gate*`, test_task_workspace_lifecycle/smoke; agents/test_workflow_reviser_readonly.py | no run of workflow then implement |
| G03 review, reflect | cli/reflect/ (39 files), review/ (26 files), commands/test_auggie_review_remediation_chain.py, test_auggie_review_revagent.py; skills/test_reflect_*, 6 `test_review_*`; agents/test_codegraph_rosters.py | sc-bare-review: only sync script check (scripts/precommit_verify_bare_review_sync.sh) |
| G04 troubleshoot, analyze | troubleshoot/ (43 files); skills/test_codegraph_adoption.py | `/sc:analyze`: no dedicated test (7 files mention it by name) |
| G05 ideation, panels | skills/test_brainstorm_protocol.py, test_spec_panel_review_loop.py, test_spec_panel_diffgate_fold.py, test_spec_panel_stoprule.py, test_stoprule_script.py | adversarial, design, release-split, business-panel have no dedicated test file |
| G06 pr, git, worktrees, closeout, post-release | pr_submit/ (47), vcs/ (18), worktree_cleanup/ (10); commands/test_git_command.py, test_worktrees_command.py, test_closeout_command.py; skills/test_git_protocol.py, test_closeout_protocol.py, test_post_release_base_branch.py | no test opens a real PR (by design) |
| G07 issue pipeline | skills/ 24 `test_issue_*`; commands/test_issue_command.py; issue_pipeline/ (26), issue_watch/ (30), estimate/ (16); cli/test_issue_pipeline_registered.py, test_estimate_registered.py, test_issue_body_templates.py; hooks/test_estimate_agent_guard.py | none structural; GitHub writes are stubbed |
| G08 coordination | commands/test_coordinator_command.py, test_sweep_command.py; skills/ 4 `test_coordinator_*`, `test_api_error_*` (3), test_worker_contract.py, test_run_use_procedure.py, test_confirmation_channels.py; sweep/ (12), observe/ (32), asks/ (1), run_ledger/ (6); cli/test_contract_keep.py; unit/test_crash_recovery_bootstrap.py | `/sc:pm`, `/sc:agent`: only name mentions |
| G09 swarm | swarm/ (119 files; CI lane `swarm-marker-matrix`), scripts/run_swarm_real_e2e.sh | `/sc:swarm-wizard` text: not checked beyond swarm tests |
| G10 eval | cli/eval/ (74 files), agents (eval agents pinned by the body-pin test); skills `sc-validate-tests-protocol` named in 1 test | `/sc:validate-tests` has 1 reference only |
| G11 quality, docs, audit | audit/ (71, library); skills cleanup-audit referenced in 5 files | `/sc:test`, `/sc:document`, `/sc:explain`: no dedicated test; `/sc:cleanup` partial |
| G12 code graph, init-lite | commands/test_graph_command.py, test_impact_command.py; core/test_codegraph_guide.py; skills/test_codegraph_adoption.py; cli/test_init_lite.py, test_install_codegraph.py, test_codegraph_session_start_hook.py; agents/test_codegraph_rosters.py | live codegraph run only in CI `doctor-check` |
| G13 research | commands/test_research_command.py; core/test_research_config.py, test_research_routing_rule.py; agents/test_tavily_tool_parity.py; skills/test_tier2_tavily_consistency.py; docs/test_tavily_doc_alignment.py | no live search (needs network keys) |
| G14 specialist agents, confidence | agents/test_agent_frontmatter_policy.py (policy + pins); unit/test_confidence.py, test_reflexion.py; integration/test_pytest_plugin.py | personas are pinned text only; confidence-check skill has no dedicated test (`install-skill` path covered by cli/test_help_examples.py:38) |
| G15 freshness hooks | hooks/test_freshness_pre_edit_create_case.py, test_freshness_subagent_start_policy.py, test_auggie_first.py, test_auggie_flag_clear_mcp_prefix.py; cli/test_install_hooks.py; unit/test_cli_install.py; cli/test_verify_sync_hooks.py (serial, `lint` job) | freshness-session-start, -user-prompt, -post-read, -subagent-stop, -file-changed are named only in tests/cli/test_install_hooks.py and tests/unit/test_cli_install.py (`grep -rl <name> tests`), i.e. install/copy checks, no behaviour test |
| G16 guard and launch hooks | hooks/ test_block_bare_python, test_require_orca_worktree_agent(+_governed), 7 `test_launch_level_*`, test_launch_job_identity, test_estimate_agent_guard, test_worker_stop_guard(+_identity,+_registration); run_ledger/test_hook.py | reject-workspace-writes.sh: named in tests/cli/test_verify_sync_hooks.py, test_install_hooks.py, pr_submit/test_validation_gate.py; sc-recommend-phase0.sh: test_install_hooks.py, skills/test_sc_recommend_routing_contract.py; run-ledger-record.sh: run_ledger/test_hook.py. No behaviour test file named after the first two |
| G17 session, ccsession | unit/test_ccsession_tag.py, test_ccsession_tiers.py, test_install_ccsession.py, test_session_keep.py; cli/test_codegraph_session_start_hook.py; cli/test_ic_launcher.py | session-init.sh and pragmatic-subagent.js are named only in tests/cli/test_install_hooks.py and tests/unit/test_cli_install.py (install checks, no behaviour test) |
| G18 installer and core | cli/ 25 top-level files (test_install_*, test_update_command, test_update_script, test_help_examples, test_install_failures, test_bash_inspection_policy, test_cli_registration); unit/test_cli_install.py, test_cli_doctor.py; core/ (10 files); docs/ (8) | no test installs into a clean HOME from the built wheel; CI `doctor-check` runs the real installer once |

### Method note for the per-group table
Group-level facts above come from `git ls-files tests` names and `grep -rlE` of skill/command paths in tests (reference counts: issue 95 files, git 75, implement 61, workflow 40, reflect 36, recommend 29, pr-submit 28, troubleshoot 27, worktrees 27; business-panel 2, document 2, explain 1, validate-tests 1, swarm-wizard 2, release-split 3, cli-eval 3). They are name-mention counts, not coverage measures.

## S11 Named-group existence check (present, deprecated, removed)

Method: loop over names testing `src/superclaude/commands/<n>.md`, `src/superclaude/skills/sc-<n>-protocol` and `src/superclaude/skills/sc-<n>` (output captured), then CHANGELOG.md sections `[Unreleased]`, `[6.1.0]`, `[6.0.0]`. No command or skill in the current tree carries a "deprecated" marker that I found; things are either shipped or removed.

### Present (command and skill both exist)
| name | command | skill |
|---|---|---|
| pr-submit | src/superclaude/commands/pr-submit.md | skills/sc-pr-submit-protocol |
| workflow | commands/workflow.md | skills/sc-workflow-protocol |
| implement | commands/implement.md | skills/sc-implement-protocol |
| reflect | commands/reflect.md | skills/sc-reflect-protocol |
| graph | commands/graph.md | skills/sc-graph-protocol |
| impact | commands/impact.md | skills/sc-impact-protocol |
| eval (as `cli-eval`) | commands/cli-eval.md | skills/sc-cli-eval-protocol; CLI group `superclaude eval` also present |
| init-lite | commands/init-lite.md | skills/sc-init-lite-protocol; CLI `superclaude init-lite` |
| recommend | commands/recommend.md | skills/sc-recommend (no `-protocol` suffix); CLI group `superclaude recommend` |
| closeout | commands/closeout.md | skills/sc-closeout-protocol |
| issue | commands/issue.md | skills/sc-issue-protocol |
| post-release | commands/post-release.md | skills/sc-post-release-protocol |
| troubleshoot | commands/troubleshoot.md | skills/sc-troubleshoot-protocol |
| brainstorm | commands/brainstorm.md | skills/sc-brainstorm-protocol |
| adversarial | commands/adversarial.md | skills/sc-adversarial-protocol |
| cleanup-audit | commands/cleanup-audit.md | skills/sc-cleanup-audit-protocol (CLI runner `superclaude cleanup-audit` removed in 6.0.0; command and skill stayed) |
| task | commands/task.md (frontmatter version 2.0.0) | skills/sc-task-protocol. Not routed by the guide: `grep -c 'sc:task\b' src/superclaude/core/HOW-WE-WORK.md` = 0, and tests/core/test_how_we_work_routing_table.py:415-421 asserts `/task` is out of the guide. It is a shipped but unrouted command; the 6.1.0 removal was the different MDTM `task` skill. |

### Present, command only (no protocol skill)
design (commands/design.md), analyze (commands/analyze.md). Same as the 12 command-only items in S1.

### Removed (absent today)
| name | state today | removed in |
|---|---|---|
| sprint | no command, no skill, no CLI group | 6.0.0, CLI group (CHANGELOG.md:128; PR #632) |
| roadmap | no command, no skill (`sc-roadmap-protocol` absent), no CLI | 6.0.0 command and CLI (CHANGELOG.md:128, 132); a roadmap *skill* also listed in 6.1.0 |
| tasklist | no command, no skill (`sc-tasklist-protocol` absent), no CLI | 6.0.0 (same PR) |
| validate-roadmap | absent | 6.0.0 (tests/recommend/test_routing_refresh.py:43-56 removal set) |
| cli-portify | absent (command, skill, CLI) | 6.0.0 (PR #629) |
| save, load | absent | 6.0.0 (PR #620) |
| spawn | absent | 6.0.0 (PR #617, replaced by Orca) |
| build, improve, index, index-repo, review-translation | absent | 6.0.0 (PRs #622, #627, #631, #621) |
| prd (CLI) | absent; asserted by tests/cli/test_cli_registration.py:103 | 6.0.0 (PR #616) |
| tdd | absent | 6.1.0 |
| task-file (MDTM) route and levels 4 to 6 of the routing guide | gone from the guide; the five MDTM *templates* still ship under src/superclaude/templates/workflow/ (`ls ... | grep -i mdtm` prints 5) | 6.1.0 (CHANGELOG.md:74-76; tests/core/test_how_we_work_routing_table.py:415) |
| 6.1.0 skills prd, tdd, tech-research, tech-reference, operational-guide, readme, task, task-builder, roadmap | none present (`ls skills | grep -E 'prd|tdd|tech-|operational|readme|task-builder|roadmap'` empty) | 6.1.0 |
| 9 agents: business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-researcher, rf-task-executor, rf-task-builder, rf-team-lead | absent from src and plugin | `[Unreleased]` (CHANGELOG.md:5-16, issues 1188 and 572). The agent list in this chat's environment still shows them because ~/.claude here is not retired yet. rf-qa and rf-qa-qualitative remain. |
Retired command identities that tests pin as "never ships": estimate, sc, select-tool, task-mcp (tests/recommend/test_routing_refresh.py:91).
Retire step: install/update remove an unchanged installed copy of each removed item (`install_retired_files.py`); tests/cli/test_install_retired_files.py:678 covers "all twelve commands and five skills".

## S12 Surface groups proposal

18 groups. The five enumerable kinds (commands, skills, agents, hooks, CLI top-level commands) are each placed exactly once. I checked this with a script against the live listings (`/tmp/inv-check/groups.txt`, compared with `ls` and `/tmp/sc-tree.txt`): for each kind `grouped == actual`, and the duplicate, missing and extra lists were all empty:
cmd 38 = 38, skill 30 = 30, agent 45 = 45, hook 23 = 23, cli 19 = 19.
A coverage test can assert the same: for each kind, the union of the group lists equals the glob, with no name in two groups. Hook names below use file names; the two ccsession hooks are `ccsession-session-start.sh` and `ccsession-session-name.sh` (files `skills/ccsession-tag/hooks/session-start.sh` and `session-name.sh`).

| id | group | commands | skills | agents | hooks | CLI top-level |
|---|---|---|---|---|---|---|
| G01 | Routing and help | help, recommend | sc-recommend | | | recommend |
| G02 | Plan and implement | workflow, implement, task | sc-workflow-protocol, sc-implement-protocol, sc-task-protocol | workflow-reviser, implement-retry-adviser | | |
| G03 | Review and reflect | reflect, auggie-review | sc-reflect-protocol, sc-auggie-review-protocol, sc-bare-review | reflect-reviewer, auggie-reviewer, reuse-auditor | | reflect, review |
| G04 | Troubleshoot and analyze | troubleshoot, analyze | sc-troubleshoot-protocol | troubleshoot-analyst, confidence-calibrator, evidence-validator, root-cause-analyst | | |
| G05 | Ideation, adversarial and panels | brainstorm, adversarial, design, release-split, spec-panel, spec-panel-stoprule, business-panel | sc-brainstorm-protocol, sc-adversarial-protocol, sc-release-split-protocol, sc-spec-panel-stoprule-protocol | debate-orchestrator, merge-executor, finding-grader | | |
| G06 | PR, git and release follow-through | pr-submit, git, worktrees, closeout, post-release | sc-pr-submit-protocol, sc-git-protocol, sc-closeout-protocol, sc-post-release-protocol | | | |
| G07 | Issue pipeline | issue | sc-issue-protocol | issue-estimator, issue-judge-t1, issue-judge-t2, issue-judge-t3, issue-worker-t1, issue-worker-t2, issue-worker-t3 | | issue-pipeline, issue-watch, estimate |
| G08 | Coordination and observability | coordinator, sweep, pm, agent | sc-coordinator-protocol, sc-sweep-protocol, sc-pm-protocol, sc-crash-recovery | pm-agent | | sweep, asks, contract, observe |
| G09 | Swarm | swarm-wizard | sc-swarm-wizard-protocol | | | swarm |
| G10 | Eval and tier validation | cli-eval, validate-tests | sc-cli-eval-protocol, sc-validate-tests-protocol | eval-docs-loader, eval-run-reporter, eval-suite-author | | eval |
| G11 | Code quality, docs and audit | test, cleanup, cleanup-audit, document, explain | sc-cleanup-audit-protocol | audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator | | |
| G12 | Code graph and project context | graph, impact, init-lite | sc-graph-protocol, sc-impact-protocol, sc-init-lite-protocol | repo-index | | init-lite |
| G13 | Research | research | | deep-research, deep-research-agent | | |
| G14 | Specialist agents and confidence | | confidence-check | backend-architect, devops-architect, performance-engineer, python-expert, quality-engineer, refactoring-expert, requirements-analyst, security-engineer, self-review, socratic-mentor, system-architect, technical-writer, rf-qa, rf-qa-qualitative | | |
| G15 | Freshness hooks | | | | freshness-session-start.sh, freshness-user-prompt.sh, freshness-pre-edit.sh, freshness-post-read.sh, freshness-file-changed.sh, freshness-subagent-start.sh, freshness-subagent-stop.sh, auggie-flag-clear.sh | |
| G16 | Guard and launch-level hooks | | | | block-bare-python.sh, require-orca-worktree-agent.sh, reject-workspace-writes.sh, sc-recommend-phase0.sh, launch-job-identity.sh, launch-level-guard.sh, launch-level-pre-push.sh, estimate-agent-guard.sh, worker-stop-guard.sh, run-ledger-record.sh | |
| G17 | Session start and ccsession | | ccsession-tag | | session-init.sh, codegraph-session-start.sh, pragmatic-subagent.js, ccsession-session-start.sh, ccsession-session-name.sh | |
| G18 | Installer, doctor and core docs | | | | | install, install-skill, update, doctor, mcp, version |

Support assets (not counted in the totals, each tied to one group so a row can include them):
- G01: core/HOW-WE-WORK.md, core/CLAUDE.md, plugin copy of sc-recommend (refs/HOW-WE-WORK.md).
- G02: templates/workflow/ (11 files).
- G05: core/BUSINESS_PANEL_EXAMPLES.md, core/BUSINESS_SYMBOLS.md, modes/MODE_Brainstorming.md, MODE_Business_Panel.md.
- G07: core/ISSUE-BACKLOG.md, ISSUE-FULL.md, ISSUE-HANDOFF.md, ISSUE-STANDARD.md, ISSUE-TIERS.md.
- G08: core/WORKER-CONTRACT.md.
- G12: core/CODEGRAPH.md, `install_codegraph.py`, codegraph MCP registration (S7).
- G13: core/RESEARCH_CONFIG.md, mcp/MCP_Tavily.md, MCP_Context7.md, modes/MODE_DeepResearch.md.
- G14: pytest plugin and fixtures, `pm_agent/`, `execution/`.
- G15: core/BASH_INSPECTION_POLICY.md (injected by freshness-subagent-start.sh).
- G17: `ic` launcher, `ccsession`, `ccsession-orca`, output-styles/pragmatic.md.
- G18: core/PRINCIPLES.md, RULES.md; templates/documents (14) and modularization-template-review (28); rules (21 files); other modes (Introspection, Orchestration, Task_Management, Token_Efficiency); other mcp docs and configs (S7); examples (3); `update.sh`, `make install`, `make sync-dev`.
Suggested catalogue shape: one row per group (18 rows) plus one install-from-clean-HOME row (the installer paths of S6) and one plugin-copy row (plugins/superclaude has 22 of 38 commands, 7 of 30 skills, 20 of 45 agents, 15 of 20 scripts; the observed drift is in S4 and S1).

## Total

38 commands, 30 skills, 45 agents, 23 hooks, 85 CLI commands (19 top-level; 104 entries counting 19 group nodes).
