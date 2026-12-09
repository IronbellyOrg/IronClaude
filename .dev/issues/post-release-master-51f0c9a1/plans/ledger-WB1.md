# Ledger WB1
Anchor: 51f0c9a1 (untagged, version metadata 6.1.0). Writer WB1, technical docs. Docs read from WT, code from `/tmp/pr-anchor-51f0c9a1`.

## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
|---|---|---|
| docs/developer-guide/technical-architecture.md | Counts fixed to 45 agents, 38 commands, 30 skills, with a note that tag v6.1.0 has 48/34/26/17 hook scripts and master has 20 | `ls` counts at the anchor: agents 45, commands 38, skills 30, hook scripts 20; `git ls-tree v6.1.0`: 48, 34, 26, 17; `cli/install_agents.py:14`, `cli/install_commands.py:13` (README excluded) |
| same | Hook list: added `worker-stop-guard.sh` (Stop), `run-ledger-record.sh`, `estimate-agent-guard.sh`; reworded `freshness-subagent-start.sh` (also injects the Bash policy unless CLAUDE.md already gives it) | `hooks/hooks.json:189-196`; `cli/install_hooks.py:97-104`; `hooks/scripts/freshness-subagent-start.sh:1-4`; `agents/issue-estimator.md:7-12` |
| same | Agent template gets `model: inherit`; command template `complexity:` lists the values in use | `agents/python-expert.md:1-7`; `grep -h '^complexity:' commands/*.md` = basic 5, standard 8, enhanced 3, advanced 13, low 2, moderate 2, high 2, meta 1; `tests/skills/test_model_alias_policy.py` (per dev guide :414) |
| same | New paragraph: `install --force` and `update` save a differing core, command, agent, template, rule or output-style file as `<name>.bak.<UTC stamp>` | `cli/install_keep.py:1-10,42-56`; `backup_if_differs` users: install_core, install_commands, install_agents, install_templates, install_user_setup |
| same | "What Runs Code": 19 top-level commands named (16 at v6.0.0), master-only `asks`/`contract`/`estimate`, Stop hook, link to the new internals page | `superclaude --help` at the anchor (19 rows); `git show v6.0.0:src/superclaude/cli/main.py` = 16 registrations; `cli/main.py:591,595,608` |
| same | Note outside the pinned fences listing the stale lines inside the pinned archive (dependencies, `docs/plugin-reorg.md`, `tests/pm_agent/`) | `pyproject.toml:34-43` (8 dependencies); `ls docs/plugin-reorg.md` and `ls tests/pm_agent` fail at the anchor |
| docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md | Skill name `sc-adversarial` to `sc-adversarial-protocol` (and a stray em dash on that line removed) | `commands/adversarial.md:148`; `ls src/superclaude/skills/` |
| same | Section 1 no longer says the framework "consists entirely of Markdown" and "is NOT ... executable"; it names the CLI and hook scripts as the code parts | `superclaude --help` (19 commands); `hooks/hooks.json`; the same fact is in technical-architecture "What Runs Code" |
| same | `complexity:` comment in the command frontmatter lists the values in use | same grep as above |
| same | 4.1: added the frontmatter policy a test pins (17 agents with `disallowedTools`, `omitClaudeMd` on 3 validators, no `memory: project`, one body sha256 pin per agent) | `tests/agents/test_agent_frontmatter_policy.py:19-60,120-211,283-300` |
| same | 7.7: added `/sc:coordinator` to the never-as-worker list and a bullet on the command and skill | `core/WORKER-CONTRACT.md:24` (list holds `/sc:coordinator`); `tests/skills/test_worker_contract.py:978-990` (11 entries); `commands/coordinator.md:1-14`; `ls skills/sc-coordinator-protocol` |
| same | 7.7 sweep: `ALLOWED_ORCA` 12 templates over 7 verbs (10 at v6.1.0), modules `asks.py`, `ledger.py`, `scope.py` listed, read-only sentence corrected (ledger JSON plus `run-ledger.lock` written only by `sweep ledger`), `SECTIONS` 13 (12 at v6.1.0) | `cli/sweep/probes.py:61-87` ("# 12 templates, 7 verbs"); `git show v6.1.0:.../probes.py:60` says 10; `cli/sweep/report.py:767-781` (13; `awk` count 13 vs 12 at v6.1.0); `cli/sweep/ledger.py:1-7,176,218-235,325-342,389-390,470-480`; `git diff --name-status v6.0.0 51f0c9a1 -- cli/sweep` |
| same | 8.5 plugin note: "not part of 6.0.0" to "6.1.0 (the version in `pyproject.toml` at master commit 51f0c9a1)" | `pyproject.toml:7` `version = "6.1.0"` |
| same | Header "Last Updated" date to 2026-12-08 | edit date |
| docs/developer-guide/codegraph-integration.md | Intro re-checked against master `51f0c9a1`; CHANGELOG line cites (87, 92, 93, 113) replaced by section headings; `test_update_command.py:367` to `:506` | `git diff v6.0.0 51f0c9a1` is empty for install_codegraph, install_mcp, install_retired_mcp, doctor, codegraph-session-start.sh, CODEGRAPH.md, graph.md, SKILL.md files; `main.py` hunks only at 589+ and 606+; `CHANGELOG.md:444-475` (the `[5.0.0]` headings); `tests/cli/test_update_command.py:506` |
| docs/developer-guide/README.md | "Technical Notes" list now has the dev guide, agent-dispositions, the two new pages, branch-protection-multi-repo and git-standards-protocols | loop over `docs/developer-guide/*.md` against the list |
| docs/developer-guide/documentation-index.md | Added entries for the dev guide, agent-dispositions and the two new pages; heading "Design Notes (5.0.0)" renamed "Design and Procedure Notes"; test-suite and component-development topic links | same loop; link-existence loop printed no break; pin test `tests/org_rulesets/test_page.py:172-180` still passes |
| docs/developer-guide/agent-dispositions.md | NOT edited: already correct | table rows (54; 42 keep, 3 refactor, 9 removed) and the 45 non-removed names equal `ls src/superclaude/agents/*.md` minus README (diff empty) |

## CREATED
| file | purpose | evidence base |
|---|---|---|
| docs/developer-guide/paid-tests.md | The `tests/paid` real-model suite: files, two switches, caps and env overrides, what a paid run does, what is unverified | `tests/conftest.py:34-60`; `tests/paid/budget.py:1-80,153-211`; `tests/paid/harness.py:1-60`; `tests/paid/test_terminal_asks_real.py:1-30`; `pyproject.toml:149`; free run `uv run pytest tests/paid -q` = 158 passed, 8 skipped (no paid run made) |
| docs/developer-guide/orchestration-cli-internals.md | Internals of `superclaude contract keep`, `asks` (relay, ledger, install-net, net-status) and `estimate` (7 verbs) | `cli/contract.py`, `cli/asks/*.py`, `cli/estimate/cli.py` and module docstrings; `superclaude <group> --help` at the anchor; `git ls-tree -r v6.1.0` finds none of these files |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
|---|---|---|
| `technical-architecture.md` pinned archive: "Package Information" lists 3 dependencies | `pyproject.toml:34-43` lists 8 | Inside a four-backtick fence pinned by sha256: `tests/core/test_project_claude_md_absolute_rules.py` (`_REMOVED_PART_SHA256`). Owner's yes for issue 769 needed. A note outside the fences records it |
| same archive: `docs/plugin-reorg.md` pointer | file absent at the anchor and in WT | same pin |
| same archive: `uv run pytest tests/pm_agent/` (two places) | `tests/pm_agent` absent at the anchor and in WT | same pin |
| `contributing-code.md:124-128,264-269,304` agent template lacks `model:`; `complexity: basic\|standard\|advanced` | `tests/skills/test_model_alias_policy.py`; `grep complexity` over commands | Not my file (contributing-code.md is owned by another writer) |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (guard version 3 vs 5; contract 327 vs 531 lines; 25 vs 23 unattended commands; no mention of `/sc:coordinator`, `/sc:closeout`, `worker-stop-guard`) | S5 section 2 rows `:81,196,1446,2233` | Not in my file list; the doc is a dated snapshot ("Last Verified 2026-11-12") |
| `docs/developer-guide/testing-debugging.md` has no section on `tests/paid` | S5 section 5; `grep paid` returns nothing | Not my file; the new `paid-tests.md` is linked from the README and the index instead |
| `docs/developer-guide/review-severity-rule.md` and `session-memory.md` line cites are shifted | S5 section 2 rows | Not my files (other writer's files; both show as modified in `git status`) |
| `docs/designs/*` status lines (sc-closeout, sc-issue-command, spec-panel-review-loop, surgical-remediation, orchestrator-mode) | S5 section 2 | `docs/designs/**` is out of scope |
| `docs/developer-guide/git-standards-protocols.md` is imported, with broken links | S5 section 5 | Owner decision (rewrite or delete); the index already warns, and the README now marks it "do not follow" |
| `tests/docs/test_tavily_doc_alignment.py::test_docs_no_default_params_duplication` fails | Seen in my verification run: it names `docs/testing/master-51f0c9a1/user/D02-mcp-servers.md`, a guide written by another writer | Not my file; report to the orchestrator |
| `core/CLAUDE.md` and the dev guide say plugin system "not yet available" while `plugins/superclaude/` and `make build-plugin` exist | `ls plugins/superclaude`; `Makefile` target | Wording kept as the pinned archive and the dev guide state it (6.1.0); product wording question, not verified further |

## UNVERIFIED (claims left out or marked, and why)
| item | why |
|---|---|
| Whether any test restricts the command `complexity:` value set | not searched exhaustively; I list the values in use only and claim nothing about enforcement |
| `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` sections 2, 5, 6, 9, 10 | not read line by line (templates and examples); only the sections listed in EDITED were re-checked |
| `paid-tests.md`: that the paid command completes, and the per-case pass/fail evidence | no paid run made; the task file named by the test docstring was not read; marked UNVERIFIED in the page |
| `orchestration-cli-internals.md`: end-to-end use of `estimate` in `/sc:issue --claim`, and `.dev/estimation/` contents | not in the anchor checkout; marked UNVERIFIED in the page |
| `orchestration-cli-internals.md`: behaviour of `asks`, `contract`, `estimate` was read from code only | no command was run with live Orca or GitHub (needs Orca or network); `--help` outputs were run |
| Line numbers inside `codegraph-integration.md` for `tests/*` and `.dev/codegraph-migration/evidence` | only the ones whose files changed since v6.0.0 were re-pointed (test_update_command); the rest were checked by diff of the file, not line by line |
