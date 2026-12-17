# Ledger WD1
Writer WD1, guides D02 to D05. Anchor 51f0c9a1 (code read at /tmp/pr-anchor-51f0c9a1, CLI at /tmp/pr-anchor-venv/bin/superclaude).
All real runs used a throwaway HOME under /tmp (per-command `HOME=...` or `env -i HOME=...`); no `superclaude install`/`update`; no git writes.

## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
|---|---|---|
| (none) | WD1 edits no existing file | n/a |

## CREATED
| file | purpose | evidence base |
|---|---|---|
| `docs/testing/master-51f0c9a1/user/D02-mcp-servers.md` | U02: `superclaude mcp` (supersedes v5.0.0 D02); 17 steps, Tiers A (11) and B (4) run for real at the anchor, Tier C (2) UNVERIFIED | `mcp --help`, `--list`, `--dry-run` (menu, `--servers serena`, `litellm`, `tavily`, `context7 --scope project`, `codegraph`), `--uninstall`, no-TTY, `--list --dry-run`, `--scope bogus`; real registration of context7 (project scope) and litellm (user scope) in a throwaway `env -i HOME` with Claude Code 2.1.337; no-node PATH run; `install_mcp.py:43-116,489,927,931,1110-1458`; `main.py:299-347` |
| `docs/testing/master-51f0c9a1/user/D03-codegraph-graph-impact.md` | U03: session-start hook, `/sc:graph`, `/sc:impact` (supersedes v5.0.0 D03); 20 steps | hook script run for real (switch off, new clone, skip existing db, non-git dir) with codegraph 1.6.2 in a throwaway HOME; `codegraph status/callers/impact/affected/node/query` outputs on the fixture; `graph.md`, `impact.md`, `sc-graph-protocol/SKILL.md`, `sc-impact-protocol/SKILL.md`, `CODEGRAPH.md`, `hooks.json:23-32`, `install_hooks.py:81`, `install_mcp.py:862-874` |
| `docs/testing/master-51f0c9a1/user/D04-routing-help-recommend.md` | U04: routing guide, `/sc:help`, `/sc:recommend`, 15 core files, issue tiers, `superclaude recommend` CLI (supersedes v5.0.0 D05, folds in the `recommend` part of D16); 17 steps; "Known defect" section for the six-level text | `install --list` (15/38/45/30/53); `awk` on `HOW-WE-WORK.md` (markers lines 11 and 25, 3 level rows); `help.md` listings simulated over a copy of anchor commands and skills (38 commands, 30 skills, 25 `-protocol`); `recommend cache/dispatch/telemetry/eval` run for real; `ISSUE-*.md` headings and markers; `ISSUE-TIERS.md` |
| `docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md` | U05: `/sc:workflow` then `/sc:implement`; `/sc:troubleshoot --fix`; `/sc:brainstorm --handoff task` refusal; Pragmatic review cap (supersedes v5.0.0 D06); 10 steps | Pragmatic hook run for real over anchor `pragmatic.md` (first lines, `241-246` rule lines, missing-style failure); fixture baseline outputs (`5`, `NameError`, `5`) run for real; `remediation-handoff.md`, `troubleshoot.md`, `workflow.md`, `implement.md`, `sc-workflow-protocol`, `sc-implement-protocol` refs, `archive_workspace.py:88-93`, `sc-brainstorm-protocol/SKILL.md:107` |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
|---|---|---|
| G-03 `/sc:help` text says "six" levels; guide has three | `src/superclaude/commands/help.md:3,65,73,103` ("six process levels", "six-level table"); `src/superclaude/core/HOW-WE-WORK.md:13-17` (header + 3 rows, markers at 11 and 25). Two more places with the same wording: `commands/recommend.md:74` ("not on the six-level scale") and `skills/sc-recommend/SKILL.md:226` | product text, out of scope; D04 has a "Known defect" section and expects three rows |
| `/sc:help` command list prints each description with its surrounding double quotes | listing command `d=$(grep -m1 '^description:' "$f"); echo "/sc:$n | ${d#description: }"` (`help.md:33`) run over the anchor's `help.md` printed `/sc:help | "List the SuperClaude ... routing guide"` | product text; D04 step 12 says the quotes come from the front matter. Whether Claude strips them when it lays out the list is UNVERIFIED |
| Version string cannot tell the anchor from tag `v6.1.0` | `superclaude --version` prints `SuperClaude, version 6.1.0` at the anchor (run) and at the tag (same `pyproject.toml:7`); plan G-08 | release-integrity note; guides use `Commands: 38 available` as a cross-check only and say so |
| Plain `superclaude install` keeps existing core files, so an upgraded home keeps an old `HOW-WE-WORK.md` and has no `ISSUE-TIERS.md` | `src/superclaude/cli/install_core.py:75-77` | not a defect to fix here; D04 and D05 preconditions tell the tester to refresh or record "older install" |
| `init-lite` and `ic` parts of v5.0.0 D16 are not covered by D04 | D04 folds in only the `recommend` CLI; D16 steps for `init-lite` and `ic` remain with whichever writer owns the guides for them | assignment named only the `recommend` CLI |
| v5 D06 optional halt/escalation step (conflicting acceptance criterion) dropped from D05 | would need a full `/sc:implement` run with model reviewers; `refs/retry.md` halt reasons not re-derived | kept out rather than carried unverified; recorded here |
| `/sc:implement` rename warning is one line of unspecified wording | `sc-implement-protocol/SKILL.md:139-141` says "print one warning line", no fixed text | D05 step 10 marks the wording UNVERIFIED |

## UNVERIFIED (claims left out or marked, and why)
- D02 steps 16 and 17 (LiteLLM gateway use, project-server approval in Claude): not run, need an operator gateway and a Claude login; marked UNVERIFIED in the guide. Two terminal-only edge rows (menu answers `2` and `9`) marked "not run, needs a terminal".
- D02: the Claude Code wording of `claude mcp get` (pending approval, needs authentication) is Claude Code 2.1.337's, not IronClaude's; the guide says to judge on meaning.
- D03 steps 2 and 3 (codegraph MCP registration and installed hook files in the real `~/.claude`): derived from `install_mcp.py:862-874` and `install_hooks.py:81`, not run (needs a real install).
- D03 steps 11 to 20 (all `/sc:graph` and `/sc:impact` sessions): derived from `graph.md`, `impact.md` and the two protocol skills; not run (need a Claude session). The raw codegraph answers they rely on (callers, impact list, affected, status text, pending changes) were run for real. Whether `/sc:graph init` works when `codegraph` is not on PATH: UNVERIFIED (stated in the guide).
- D04 steps 2 to 4 and 17 against a real installed `~/.claude`: counts and line numbers were verified on the anchor source files, not on an installed home. Steps 10 to 16 (`/sc:help`, `/sc:recommend`, tier question) derived from the command and skill text; not run. Counts for the `/sc:help` listing (38 commands, 30 skills, 25 `-protocol`) come from running the same `find`/`grep` listing over a copy of the anchor's commands and skills in a throwaway home, not from a real install (`install --list` also says 38 and 30).
- D04 step 16 relies on `ISSUE-TIERS.md` scoring: both example work items were scored by hand from the table (typo fix: sum 0, None; schema move: Consequence 3 and Authority 3, Full). Claude's own prose is not checked.
- D05 steps 4 to 10 (troubleshoot offer, quick+fix stop, brainstorm refusal, workflow package, implement run and archive): derived from the command, skill and reference text; not run (need a Claude session, model use, Linux for the archive). The exact stop wording for `--depth quick --fix` is not fixed in the text; the guide says so. The subject `renameTheFunctio` was computed by hand from `input-parse.md:24`.
- D05 step 1 registration lines in the real `~/.claude/settings.json`: not run. The hook output and the six `pragmatic.md` rule lines were run for real over the anchor files.
- Not claimed anywhere: wall-clock times for Tier C (marked as estimates).
