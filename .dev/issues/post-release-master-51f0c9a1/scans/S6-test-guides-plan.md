# Scan: S6 test guides plan (workstreams D and E)
Anchor: 51f0c9a1 | baseline: v6.0.0 | scanner: S6

Partition: workstreams D (user-facing human-test guides) and E (sysop-facing). Code read at `/tmp/pr-anchor-51f0c9a1`,
CLI run from `/tmp/pr-anchor-venv/bin/superclaude` with a throwaway HOME set per command. Every "real run" below was executed
by this scanner; "derived" means read from code or a command file, not run. Guide tags follow the v5.0.0 convention:
`[FREE]` (read only), `[LOCAL-WRITE]` (throwaway files), `[CLAUDE-SESSION]` (needs a Claude Code session, so model use).
Cells A and B are "-" because S4 and S5 own them.

## 0. Verdict on the 18 existing guides (v5.0.0, docs/testing/v5.0.0/{user,sysop})

| guide | verdict | evidence |
|---|---|---|
| D01 install, upgrade, doctor | partly stale | counts and version (section 2); doctor still 7 checks (real run; `1/7 checks failed` only because ccsession is not on PATH in a fresh home) |
| D02 mcp servers | current in behaviour, version strings stale | real: `mcp --dry-run --servers tavily` prints `[DRY RUN] Would run: claude mcp add --transport stdio --scope user tavily ...`; `--servers serena` prints `Unknown MCP server selection: serena`; `install_mcp.py` is not in the v6.0.0..anchor delta |
| D03 graph, impact | current in behaviour | `commands/graph.md` and `codegraph-session-start.sh` unchanged since v6.0.0; `impact.md` only one example line changed (`--diff origin/integration`) |
| D04 session memory | describes removed features | `/sc:save`, `/sc:load` removed in 6.0.0 (CHANGELOG [6.0.0] "Slash commands (12)"; both absent from `ls src/superclaude/commands`). Only `/sc:pm` still ships |
| D05 routing, core files, issue templates | partly stale | 11 core files now 15; six-level table now three levels (section 2) |
| D06 plan, implement | partly stale | `--fix --depth deep` offering `task-builder` is gone (D06:20,167; CHANGELOG [6.1.0]) |
| D07 pr-submit | partly stale | its own banner (D07:3) says defaults are historical; new flags (section 2) |
| D08 ccsession | partly stale | new `--agents`, `--mark`, `--classify`, `--prune`; retention 90 days; cited line numbers drifted |
| D09 hooks, freshness, pragmatic | mostly current | `freshness-pre-edit/post-read/user-prompt/session-start` and `pragmatic-subagent.js` have no diff v6.0.0..anchor (`git diff --stat` on hooks/scripts shows 8 files, none of these); registration list and "13 hooks" stale |
| D10 sprint | describes removed feature | `superclaude sprint` not in `superclaude --help`; removed in 6.0.0 (#632) |
| D11 roadmap, tasklist | describes removed feature | `roadmap` and `tasklist` groups removed, same PR |
| D12 reflect | partly stale | D12:267 says `--fix` uses the MDTM route with `--depth deep`; CHANGELOG [6.1.0]: plan route at every depth. Flags `--isolate-reviewers`, `--tier2-fallback`, `--base` still exist (real `reflect run --help`) |
| D13 prd, cli-portify, cleanup-audit | describes removed features | the three CLI groups were removed in 6.0.0. The slash command `/sc:cleanup-audit` still ships (`commands/cleanup-audit.md`) |
| D14 swarm | current | real runs match (U10); `validate-lenses` prints the `registry OK (9 entries inspected, 8 validated)` that D14:21 expects |
| D15 eval harness | partly stale | guide says 17 suites and 87 evals including `workflow_vs_task_builder` (D15:19,111); real `eval list` shows 15 suites, 59 evals |
| D16 init-lite, recommend, ic | current | `init_lite.py` and `recommend/commands.py` are not in the delta; real `init-lite --dry-run` and `ic --help` run fine |
| E01 ccsession tier policy | partly stale | tier list lacks `tier2b` (E01:254 example error); #932 exempts agent requests from the tier limit; cited `models.py` lines drifted |
| E02 model data publishing | current in substance | `SUPPORTED_SCHEMA = 2` (`models.py:58`), `_MAX_BYTES = 256 * 1024` (`models.py:64`), `DEFAULT_URL` is the fork master raw URL (`models.py:59`); its cited lines 54-57,298 drifted |

## 1. Delta inventory (D and E relevant rows only)

| id | capability | audience | change since v6.0.0 | code evidence | A | B | D guide cell | E guide cell | proposed remedy |
|---|---|---|---|---|---|---|---|---|---|
| cli-install | `install`, `update`, `install-skill`, retire step, backups | user | changed | `install --help`: "retires stale MCP registrations and the commands, skills and agents this release no longer ships"; CHANGELOG [Unreleased] #676 | - | - | D01 stale | n/a | U01 |
| cli-help | `superclaude --help` command list | user | changed (+asks, contract, estimate) | real `--help` lists 19 commands | - | - | D01:53 stale | n/a | U01 |
| cli-doctor | `doctor [--verbose]` | user | unchanged | real run, 7 checks | - | - | D01 current | n/a | U01 |
| cli-mcp | `mcp --list/--dry-run/--servers/--scope` | user | unchanged | real run | - | - | D02 current | n/a | U02 |
| hook-codegraph | session-start auto index | user | unchanged | `hooks/scripts/codegraph-session-start.sh:1-31` | - | - | D03 current | n/a | U03 |
| cmd-graph-impact | `/sc:graph`, `/sc:impact` | user | impact.md 1 line | `commands/graph.md:20-35`, `commands/impact.md:20-30` | - | - | D03 current | n/a | U03 |
| cmd-help-recommend | `/sc:help`, `/sc:recommend`, 15 core files, issue tiers | user | changed | `install --list` "Core: 15 available"; `core/ISSUE-TIERS.md` new | - | - | D05 stale | n/a | U04 |
| cmd-workflow-implement | `/sc:workflow`, `/sc:implement`, `/sc:troubleshoot --fix` | user | changed (MDTM route gone) | CHANGELOG [6.1.0] | - | - | D06 stale | n/a | U05 |
| cmd-pr-submit | `/sc:pr-submit` | user | changed | `commands/pr-submit.md` Options: `--max-rounds` 4, cap 6, `--merge-guard`, `--conflict-max-tier`, `--resume` | - | - | D07 stale | n/a | U06 |
| ccsession-user | naming, lists, markers, prune | user | changed (new `session_keep.py`) | `ccsession --help` real; `session_keep.py:1047-1066` | - | - | D08 stale | n/a | U07 |
| hooks-user | freshness, envelope, pragmatic, uv-only | user | unchanged except Stop hook added | `hooks.json` has 19 command registrations (counted) | - | - | D09 mostly current | n/a | U08 |
| cli-reflect | `reflect contract-status/run` | user | changed | real `reflect run --help` | - | - | D12 stale | n/a | U09 |
| cli-swarm | `swarm *`, `/sc:swarm-wizard` | user | changed (refactor_find lens) | real stub run | - | - | D14 current | n/a | U10 |
| cli-eval | `eval list/describe/doctor/run` | user | changed (suite removed) | real `eval list` | - | - | D15 stale | n/a | U11 |
| cli-init-lite-ic | `init-lite`, `ic` | user | unchanged | real runs | - | - | D16 current | n/a | U12 |
| cmd-cleanup-audit | `/sc:cleanup-audit` slash command | user | CLI group removed, command kept | `commands/cleanup-audit.md:31` | - | - | D13 removed | n/a | U13 |
| cli-review | `review panel/ledger/manifest/merge/cluster/...` | implementer | changed | real `review --help` | - | - | none | none | no guide (internal helper of review loops) |
| cli-issue-watch | `issue-watch` 7 subcommands | sysop | changed (run-all, defaults, repos new) | real help and runs | - | - | n/a | none | S03 |
| cli-issue-pipeline | `issue-pipeline` 19 verbs | sysop | changed (+claim-status, complete, handoff-*, route-floor, stage-status) | real help and local flow | - | - | n/a | none | S04 |
| cmd-issue | `/sc:issue --claim/--create/--prepare` | sysop | changed (v1.2.0, criteria, templates) | `commands/issue.md:38-48`; `issue_criteria.py` real run | - | - | n/a | none | S05 |
| hooks-launch | launch-level guard v5, pre-push, job identity | sysop | changed | `launch-level-guard.sh:10`; real matrix | - | - | n/a | none | S06 |
| hooks-orca | require-orca-worktree-agent, worker-stop-guard, run-ledger-record, estimate-agent-guard | sysop | new or changed | `install_hooks.py:85-104` | - | - | n/a | none | S07 |
| cli-observe | `observe` | sysop | changed (sweepfile, theme) | real fixture run | - | - | n/a | none | S08 |
| cli-sweep-asks-contract | `sweep run/ledger`, `asks`, `contract keep` | sysop | asks, contract new; sweep changed | real help | - | - | n/a | none | S09 |
| cmd-coordinator-closeout | `/sc:coordinator`, `/sc:closeout`, `WORKER-CONTRACT.md` | sysop | new | `commands/coordinator.md`, `commands/closeout.md` | - | - | n/a | none | S10 |
| cmd-worktrees | `/sc:worktrees`, `scripts/worktree_cleanup.py` | sysop | new | script `--help` real | - | - | n/a | none | S11 |
| script-rulesets | `scripts/apply_org_rulesets.py` | sysop | changed (3 fix commits) | `git log v6.0.0..51f0c9a1 -- scripts/apply_org_rulesets.py` | - | - | n/a | none | S12 |
| ccsession-tiers | tier policy, model data | sysop | changed (tier2b, #932) | `ccsession --models-status` real | - | - | n/a | E01, E02 partly stale | S01, S02 |
| cli-estimate | `estimate survey/acquire/build-dataset/table/...` | sysop | new | real `estimate --help` | - | - | n/a | none | deferred (section 4) |
| removed | sprint, roadmap, tasklist, prd, cli-portify, cleanup-audit CLI; 12 slash commands (6.0.0); `/sc:tdd` (6.1.0) | user | removed | CHANGELOG [6.0.0], [6.1.0] | - | - | D04, D10, D11, D13 | n/a | retire those guides |

## 2. Stale or wrong claims in existing docs

| doc path:line | what it says | what the code says | evidence | fix |
|---|---|---|---|---|
| docs/testing/v5.0.0/user/D01:20,145,199,285 | 11 core files, 45 commands, 45 agents, 38 skills, 13 hooks | 15 core, 38 commands, 45 agents, 30 skills, 53 templates | real `install --list`: `Core: 15 available`, `Commands: 38`, `Agents: 45`, `Skills: 30`, `Templates: 53` | recount in the new guide |
| D01:53 | `--help` lists 17 commands | 19 commands | real `superclaude --help` | list the 19 |
| D01 (all version strings) | `5.0.0` | `SuperClaude, version 6.1.0` | real `--version`; `pyproject.toml:7`. Note root `VERSION` file reads `3.7` | use the build version of the run |
| D05:3,41,86 | 11 core files | 15: adds `ISSUE-FULL.md`, `ISSUE-STANDARD.md`, `ISSUE-TIERS.md`, `WORKER-CONTRACT.md` | real `install --list` core block | update lists |
| D05:3 and `src/superclaude/commands/help.md:3,65,73,103` | `/sc:help` "shows the six process levels / six-level table" | `core/HOW-WE-WORK.md:13-17` level table has 3 rows (levels 1 to 3) | direct read; CHANGELOG [6.1.0] "The scale is now three levels" | CODE BUG in help.md (S2 should own); the guide must expect three rows, or the command text must be fixed first |
| D06:20,167 | `--fix --depth deep` offers `task-builder` | removed; plan route at every depth | CHANGELOG [6.1.0] "The MDTM route of ... `/sc:troubleshoot --fix --depth deep` is removed" | drop Step 6 |
| D07:3,21,23,38 | `--max-rounds` default 2, cap 5; `--max-rounds 6` refused | default 4, hard cap 6 (reject >6); also `--merge-guard {draft,off}` (default draft), `--conflict-max-tier {0,1,2}` (default 0), `--resume <jsonl>` | `commands/pr-submit.md` Options table | rewrite expected values |
| D08:3,5 | flags `--here`, `--list`, `--rm`, `--ask`; line cites `ccsession:7-93,...` | adds `--agents`, `--mark <name> <agent or human>`, `--classify [--apply]`, `--prune [--apply [--yes]] [--days N]`; retention target 90 days | real `ccsession --help`; `retention.py` `MIN_DAYS` (90) | add steps; re-anchor cites |
| D12:267 | `--fix` on the MDTM route with `--depth deep` | plan route at every depth; wrapper runs `/sc:implement <remediation_plan_path>` | `commands/reflect.md` diff v6.0.0..anchor; CHANGELOG [6.1.0] | rewrite |
| D15:19,111 | 17 suites, 87 evals, `workflow_vs_task_builder` (27 evals) | 15 suites, 59 evals; suite removed | real `eval list` (59 = 3+2+2+2+3+3+3+4+3+1+8+4+17+2+2) | update counts |
| D04 (whole), D10, D11, D13 (whole) | describe `/sc:save`, `/sc:load`, `superclaude sprint`, `roadmap`, `tasklist`, `prd`, `cli-portify`, `cleanup-audit` | none of these exist | real `--help`; `ls src/superclaude/commands` | retire; do not carry into the new run |
| E01:254 | tier error lists `tier0, tier1a, tier1b, tier2, tier3, tier4` | defined tiers now include `tier2b` | real `ccsession --models-status`: `tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4` | re-derive message text |
| E01:370-376 | a limited user's `/model` request to another tier gets HTTP 400 | requests made for an agent (header `x-claude-code-agent-id`) are served from any defined tier; person's own requests keep the limit | CHANGELOG [Unreleased] #932; `local-gateway-alias-proxy.py:711`, `models.py:218-249,443-450` | add an agent-request row |
| E01, E02 (line cites) | `models.py:54-57,298`, `models.py:104`, etc. | `DEFAULT_URL` now `models.py:59`; `SUPPORTED_SCHEMA` `:58`; `_MAX_BYTES` `:64`; `DEFAULTS_FILE` `:109` | grep at anchor | cite by symbol name |
## 3. Internal-only changes (considered, no surface impact for a hand tester)

- Agents added (`finding-grader`, `issue-estimator`, `issue-judge-t1/t2/t3`, `workflow-reviser`) and nine removed (`business-panel-experts`, `frontend-architect`, `learning-guide`, `rf-analyst`, `rf-assembler`, `rf-task-builder`, `rf-task-executor`, `rf-task-researcher`, `rf-team-lead`): only visible as the `Agents: 45 available` count in `install --list`; no hand step beyond that count.
- `cli/install_retired_data.py`, `install_keep.py` (#646 stale-compare fix), `install_core.py`: covered by U01 through the counts and the retire step, no separate guide.
- `cli/review/*`: helper commands called by skills (`review panel/ledger/manifest/merge/cluster/fixcheck/safety-scan/telemetry/verify-citations`). Real `review safety-scan rows.txt --unattended` printed `safety-scan: 3 rows read, 0 skipped, 0 hits` for a file containing `rm -rf /var/data` and `api_key=abc123`, so the scanner's vocabulary is not obvious; a hand guide would need its rubric first. Left to pytest.
- `skills/sc-git-protocol` (new, `commands/git.md` changed), `sc-spec-panel-stoprule-protocol` (experimental, `stoprule.py` has 14 subcommands for a review loop), `sc-workflow-protocol/scripts/remediate.py`: protocol internals.
- `cli/pipeline`, `cli/swarm/lenses/refactor_find.py`, `sweep/classify.py`: behaviour changes that only show through U10, S09.

## 4. Unverified / could not check

- Not run, by brief: `install`, `update`, `install-skill`, `./update.sh` (they write HOME). U01 Tier B steps are derived from `install --help` and the v6.0.0 C-run transcript (`docs/testing/v6.0.0/c-e2e-transcript.txt`), not run by this scanner.
- Anything needing a Claude Code session (all `/sc:` commands): expected results come from the command files and their protocol skills, not from a run. No model call was made.
- GitHub: `issue-watch once --dry-run` and `check-config --roles` read GitHub (not run, no auth); `/sc:issue`, `/sc:closeout`, `/sc:pr-submit`, `apply_org_rulesets.py` happy path, `estimate survey/acquire` (all UNVERIFIED beyond error paths).
- Orca: live `observe`, `sweep run` with a Run, `asks relay --send`, `asks install-net`, `contract keep`, `/sc:coordinator` beyond Wave 0, `worker-stop-guard.sh` open-dispatch path, `run-ledger-record.sh` happy path. Orca was on this host (`orca` and `orca-ide` resolve) but I did not call it, to keep the scan read-only.
- `scripts/worktree_cleanup.py list` not run (it reads PR state and Orca terminals per its own help); expected output is only what `--help` states.
- `eval run` output location: real run printed `run <id>: 0P/0F/3S/0E/0I/0T in 0.00s -> <output-dir>/.dev/eval-runs/<date>/<id>` and the warning `_NullLifecycleExecutor active`; I did not open `summary.md` (I cleaned my own scratch dir under `/tmp/eval-runs` before I could list it again). D15:22 says the summaries land directly in `--output-dir`; the writer must re-check.
- `reflect run --transport stub` (D12 used it) launches `claude --print`; not run.
- Launch-level guard: I used hand-made session records (`worktree`, `full`, `full-submit\nfeature/x`, format from `launch-level-guard.sh:348-367`). A record written by a real `/sc:issue --claim` was not seen. Note the guard also said "the launch record was invalid or unreadable, so the strictest level (worktree) applies" for my first, wrongly formatted record (`F\n`), which is itself a checkable behaviour.
- `ccsession --prune --apply` refusal with something to delete (`session_keep.py:1050-1066`, exit 2): no deletable session exists in a throwaway home, so only the zero-candidate path ran.
- Coder-only: tier mode is on in this workspace (`/etc/aidev02/aienv.d/defaults.sh` exists), so E01 Tier A and E02 can run here; on a non-Coder machine they cannot.
- Housekeeping: per-command throwaway homes and temp dirs created by `mktemp -d` remain under `/tmp` (the orchestrator removes them). My early commands used `export HOME=$(mktemp -d)` inside one Bash call each; the real `~/.claude`, `~/.local` and `~/.codegraph` were not touched. One `rm -rf` ran on my own scratch `/tmp/eval-runs/s6-scan-<pid>`.

## 5. Gaps (documents or guides that should exist and do not)

| gap | evidence | proposed file | audience |
|---|---|---|---|
| No D or E guide for 6.0.0 and 6.1.0 changes (workstreams skipped in v6.0.0) | v6.0.0 report gap list: "no hand-test guides for 6.0.0 changes", "no sysop guides for observe, issue-watch, issue-pipeline, launch-level hooks, WORKER-CONTRACT.md" | `docs/testing/master-51f0c9a1/user/*`, `.../sysop/*` (section 6) | user, sysop |
| `observe`, `issue-watch`, `issue-pipeline`, `sweep`, `asks`, `contract`, `estimate`, `review` have no hand guide | real `--help` of each | S03, S04, S08, S09 | sysop |
| Slash commands never covered by any guide at v5.0.0 or now: `agent`, `analyze`, `auggie-review`, `brainstorm`, `business-panel`, `cleanup`, `design`, `document`, `explain`, `git`, `release-split`, `research`, `spec-panel`, `spec-panel-stoprule`, `task`, `test`, `validate-tests`, `post-release`, `adversarial` (only touched by D12) | `ls src/superclaude/commands` (38) vs the 12 commands the D guides name | U13 smoke guide for the two with derivable output (cleanup-audit, swarm-wizard); the rest listed here as an owner decision: they are prompt protocols whose output is model text, so a hand guide can only check STOP rules and output paths | user |
| `help.md` says six levels, routing guide has three | `commands/help.md:3,65,73,103` vs `core/HOW-WE-WORK.md:13-17` | fix the command text first (S2), then U04 expects three rows | user |
| Root `VERSION` reads `3.7` while the CLI prints 6.1.0 | `cat VERSION`; `pyproject.toml:7` | S5 owns | implementer |

## 6. Proposed guide list

Output folder suggestion: `docs/testing/master-51f0c9a1/user/U01..U13` and `.../sysop/S01..S12`. Each block gives the writer what to read
and 3 to 6 steps whose expected result I already derived. "Safe local" means: no GitHub write, no paid model call, no Orca.
Steps marked (real) were run by this scanner at the anchor; (derived) were read from code or a command file.

### User guides

#### U01 Install surface, upgrade, doctor (updates D01)
- **Covers:** `--version`, `--help`, `install`, `update`, `install-skill`, `doctor`, retire step, backup of changed files.
- **Entry points:** `superclaude --version | --help | install --list | doctor [--verbose] | install [--force] [--target] | update | install-skill <name>`, `./update.sh`.
- **Safe local:** Tier A (read only) yes. Tier B (real install into a throwaway HOME) needs network to github.com for the pinned codegraph tarball and a `claude` CLI; no GitHub write, no model, no Orca.
- **UNVERIFIED without:** codegraph download (no network), `claude` CLI (install exits 1 when the codegraph phase fails, per `install --help`).
- **Read:** `cli/main.py`, `cli/install_core.py`, `install_commands.py`, `install_agents.py`, `install_skills.py`, `install_templates.py`, `install_hooks.py`, `install_retired_data.py`, `install_keep.py`, `install_mcp.py`, `install_codegraph.py`, `doctor.py`, `update.sh`, CHANGELOG [6.0.0] #633 #480, [Unreleased] #676.
- **Steps:**
  1. `superclaude --version` -> `SuperClaude, version 6.1.0` (real; `pyproject.toml:7`).
  2. `superclaude --help` -> 19 commands: asks, contract, doctor, estimate, eval, init-lite, install, install-skill, issue-pipeline, issue-watch, mcp, observe, recommend, reflect, review, swarm, sweep, update, version (real).
  3. Fresh HOME `superclaude install --list` -> `Core: 15 available, 0 installed`, `Commands: 38 available`, `Agents: 45 available`, `Skills: 30 available`, `Templates: 53 available`, then `codegraph MCP (pinned v1.6.2; user scope):` (real).
  4. Fresh HOME `superclaude doctor` -> seven check lines, `Configuration` ok, ends `1/7 checks failed` with `ccsession installed (warning: ~/.local/bin not on PATH)` (real; text depends on PATH).
  5. Tier B: `superclaude install` in a throwaway HOME -> installs to `~/.claude/` and registers codegraph at user scope; exit 1 if that phase fails (derived from `install --help`). A second `install --force` saves differing core files, agents and templates as `<name>.bak.<UTC time>` (derived, CHANGELOG #676).
  6. `superclaude install-skill nonesuch --target <tmp>` -> expected `Skill 'nonesuch' not found`, exit 1, target not created (derived from D01:358, re-check at the anchor).

#### U02 MCP server management (updates D02)
- **Covers:** `superclaude mcp`.
- **Safe local:** yes (`--list`, `--dry-run` change nothing). No GitHub, model or Orca.
- **Read:** `cli/install_mcp.py` (registry, scope rule), `cli/main.py` (`mcp` command).
- **Steps:**
  1. `superclaude mcp --help` -> options `-s/--servers`, `--list`, `--scope [local|project|user]`, `--dry-run`; no `--uninstall` (real).
  2. `superclaude mcp --list` -> `Available MCP Servers:`, the AIRIS gateway box, then context7, playwright, morphllm-fast-apply, tavily, auggie, codegraph, litellm, each `not installed` in a fresh HOME (real).
  3. `superclaude mcp --dry-run --servers tavily </dev/null` -> `[DRY RUN] Would request TAVILY_API_KEY during installation; no prompt or key change now.`, `[DRY RUN] Would run: claude mcp add --transport stdio --scope user tavily -e DEFAULT_PARAMETERS=... -- npx -y tavily-mcp@0.2.22`, `Successfully previewed 1 MCP server(s).` (real).
  4. `superclaude mcp --dry-run --servers serena` -> `Unknown MCP server selection: serena` (real).

#### U03 Code graph: session-start hook, `/sc:graph`, `/sc:impact` (updates D03)
- **Safe local:** hook yes; the two slash commands need a Claude session (`[CLAUDE-SESSION]`, no GitHub, no Orca). Needs the `codegraph` binary.
- **Read:** `hooks/scripts/codegraph-session-start.sh`, `commands/graph.md`, `commands/impact.md`, `skills/sc-graph-protocol/SKILL.md`, `skills/sc-impact-protocol/SKILL.md`, `core/CODEGRAPH.md`.
- **Steps (all derived):**
  1. Hook with `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` -> exit 0, no output (`codegraph-session-start.sh:10`). Without it, in a git checkout with no `.codegraph/codegraph.db`, one detached `codegraph init --yes <top>` starts and logs to `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/codegraph-init.log` (`:27-35`).
  2. `/sc:graph` -> status report of 8 lines (`graph.md` Usage comment); `/sc:graph bogus` -> STOP with `status: blocked` (`graph.md` Options table).
  3. `/sc:graph status --output-dir <dir>` -> writes `return-contract.yaml` there; a dir inside `.git/` or `.codegraph/` is refused (`impact.md` and `graph.md` Options).
  4. `/sc:impact parse_config --output-dir <dir>` -> writes `impact.md` (12 fixed sections) and `return-contract.yaml` (at most 40 dependent rows) (`impact.md` Outputs).
  5. `/sc:impact parse_config --diff` -> STOP: "Either symbols or `--diff`, never both" (`impact.md` Options).

#### U04 Routing, `/sc:help`, `/sc:recommend`, core files, issue tiers (updates D05; folds in the `recommend` CLI from D16)
- **Safe local:** `recommend` CLI and file checks yes; `/sc:help` and `/sc:recommend` need a Claude session.
- **Read:** `commands/help.md`, `commands/recommend.md`, `skills/sc-recommend/SKILL.md`, `core/HOW-WE-WORK.md`, `core/ISSUE-TIERS.md`, `core/ISSUE-BACKLOG.md`, `core/ISSUE-HANDOFF.md`, `core/ISSUE-STANDARD.md`, `core/ISSUE-FULL.md`, `cli/recommend/commands.py`.
- **Steps:**
  1. After install, `~/.claude/` holds 15 core files: BASH_INSPECTION_POLICY, BUSINESS_PANEL_EXAMPLES, BUSINESS_SYMBOLS, CLAUDE, CODEGRAPH, HOW-WE-WORK, ISSUE-BACKLOG, ISSUE-FULL, ISSUE-HANDOFF, ISSUE-STANDARD, ISSUE-TIERS, PRINCIPLES, RESEARCH_CONFIG, RULES, WORKER-CONTRACT (real `install --list`).
  2. `/sc:help` prints the text between `<!-- level-table:v1 -->` and `<!-- /level-table -->` verbatim (`help.md:73`). Expected rows at the anchor: levels 1, 2, 3 (`HOW-WE-WORK.md:13-17`) plus the "Hard limit" paragraph. The command's own text says "six-level" (`help.md:65,73,103`): record as FAIL of the command, or fix first.
  3. `superclaude recommend cache --help` -> subcommands `get`, `put`; `recommend telemetry --help` -> `append`; `recommend dispatch --help` -> "Option-P deterministic hot-path dispatch (scan/validate/budget)" (real).
  4. `/sc:recommend "Rename the parameter tz_offest to tz_offset in src/utils/timefmt.py (3 uses)"` -> routes to level 2 (small direct change) per the table row; a 12-file feature -> level 3 `/sc:workflow` (derived from `HOW-WE-WORK.md:19-21`).

#### U05 Plan then implement; `/sc:troubleshoot --fix` (updates D06)
- **Safe local:** `[CLAUDE-SESSION]` (model use); no GitHub, no Orca. Archive step is Linux only.
- **Read:** `commands/workflow.md`, `commands/implement.md`, `commands/troubleshoot.md`, `skills/sc-workflow-protocol/SKILL.md`, `skills/sc-implement-protocol/SKILL.md`, `core/HOW-WE-WORK.md:9-25,107-111`, `skills/sc-troubleshoot-protocol/refs/remediation-handoff.md`.
- **Steps (derived):**
  1. `/sc:workflow "<change>" --depth standard --handoff none` prints a plan path `.dev/tasks/to-do/<id>/<id>.md` and the check result (`HOW-WE-WORK.md:19`).
  2. `/sc:implement <that path>` runs each step, keeps `progress.md`; a plan with blockers is refused; an interrupted run resumes at the first unfinished step (`HOW-WE-WORK.md:19`).
  3. On Linux, a finished plan moves to `.dev/tasks/done/`; elsewhere it stays and the run reports archive-blocked (`HOW-WE-WORK.md:19`).
  4. `/sc:troubleshoot "<error>" --fix` offers the plan route only, at every depth; nothing is edited before you accept (CHANGELOG [6.1.0]; `commands/troubleshoot.md`).
  5. `/sc:brainstorm ... --handoff task` -> STOP naming the replacement; allowed values are `none`, `design` (CHANGELOG [6.1.0]).

#### U06 `/sc:pr-submit` (updates D07)
- **Safe local:** no. Every step opens or reads a pull request. Needs a sandbox repo you own, `gh` auth, a Claude session. Argument checks (steps 1 and 2) need only a session.
- **UNVERIFIED without GitHub:** steps 3 to 5.
- **Read:** `commands/pr-submit.md`, `skills/sc-pr-submit-protocol/SKILL.md` (`:235`), `skills/sc-pr-submit-protocol/scripts/*`, `cli/reflect/commands.py` (contract-status).
- **Steps (derived from the Options table):**
  1. `--max-rounds 7` -> rejected (default 4, hard cap 6, reject >6).
  2. `--poll-interval 10` -> rejected (minimum 30).
  3. `--monitor 0 --head <branch> --title ... --body ...` opens the PR only; the URL must be `https://github.com/<your sandbox>/pull/N`.
  4. `--monitor 1 --pr <N>` arms and proposes fixes only; `--monitor 2` fixes locally and halts before push (`status` `halt_before_push`).
  5. A checkout that is not the PR head stops with `pr_head_mismatch` (`pr-submit.md` Required Input).

#### U07 ccsession for users (updates D08)
- **Safe local:** yes (throwaway HOME; `--list`, dry runs). No GitHub, model or Orca. Tier-mode lines need a Coder workspace.
- **Read:** `skills/ccsession-tag/ccsession` (help block lines 1-120), `session_keep.py:955-1066`, `retention.py`, `hooks/session-name.sh`, `README.md`, `cli/install_ccsession.py`, `cli/doctor.py`.
- **Steps (real, fresh HOME):**
  1. `ccsession --list` -> `No labeled sessions yet.` / `Start one with: ccsession <topic>`.
  2. `ccsession --classify` -> `Would mark agent: 0 session names` ... `Dry run: nothing was written. Run with --apply to write the markers.`
  3. `ccsession --prune` -> `Would delete 0 agent sessions (0 B).` ... `LOWERS THE LIMIT: Claude Code keeps sessions 90 days here; ...` ... `Dry run: nothing was deleted. Run with --apply to delete.`
  4. `ccsession --mark foo bogus` -> `Usage: ccsession --mark <name> <agent|human>`.
  5. `ccsession --prune --apply </dev/null` with nothing to delete -> `Deleted 0 agent sessions (0 B) and 0 stale entries.`, exit 0. With something to delete and no terminal it must refuse with exit 2 unless `--yes` (`session_keep.py:1050-1066`; UNVERIFIED, needs seeded sessions).
  6. `ccsession --help` ends with "Profiles and the shim's model list come from ccsession-models.json" and names `CCSESSION_MODELS_REFRESH=0`.

#### U08 Hooks a user feels (updates D09)
- **Covers:** freshness gate, `<session-context>` envelope, Pragmatic subagent injection, UV-only gate, session-start hooks, the new Stop hook registration.
- **Safe local:** hook scripts take JSON on stdin, so Tier B is free (needs `jq`, `node`); a real Edit-blocked-by-freshness run needs a Claude session.
- **Read:** `hooks/hooks.json`, `hooks/scripts/freshness-*.sh`, `block-bare-python.sh`, `pragmatic-subagent.js`, `cli/install_hooks.py`.
- **Steps:**
  1. `hooks.json` registers 19 commands: SessionStart 4, UserPromptSubmit 3, SessionEnd 1, PreToolUse 5, PostToolUse 2, SubagentStart 2, SubagentStop 1, Stop 1 (counted by reading the file).
  2. `block-bare-python.sh` with `{"tool_name":"Bash","tool_input":{"command":"python3 x.py"}}` -> exit 2, stderr ``UV-ONLY BLOCK: this command runs bare `python3`. Use `uv run python ...` ...`` (real). With `uv run python x.py` -> exit 0 (real).
  3. Freshness gate, envelope and Pragmatic behaviour: reuse D09 steps; scripts unchanged since v6.0.0 (`git diff --stat`), re-run to confirm.
  4. `~/.claude/settings.json` after install lists `Stop ... worker-stop-guard.sh` (`hooks.json` Stop block).

#### U09 `reflect` (updates D12)
- **Safe local:** `contract-status` and `--help` yes. `run` launches `claude --print` (model use); `--transport stub` removes the proxy need but not the Claude launch (UNVERIFIED). No GitHub, no Orca.
- **Read:** `cli/reflect/commands.py`, `config.py`, `runner.py`, `commands/reflect.md`, `skills/sc-reflect-protocol/SKILL.md`.
- **Steps (real):**
  1. `superclaude reflect contract-status` in a repo with no override -> `state: missing`, `override_present: False`, `shipped_locked: True`, `blocker_count: 1`, blocker `No local locked detection contract override exists.`, `next_command: superclaude reflect contract-status --repo <owner/repo> --pr <number>`.
  2. `superclaude reflect run --help` -> ends "The process exit code is the fail-closed verdict code (pass 0 / halted 10 / degraded 11 / blocked 2)." and lists `--transport [openai_compat|stub]`, `--reviewers`, `--dry-run`, `--fix/--no-fix`, `--max-fix-iterations`, `--base`, `--isolate-reviewers`, `--tier2-fallback`.
  3. `reflect run <TASK.md> --dry-run` -> derives and preflights, builds the command, does not launch or edit the task file (derived from the option text).
  4. `--fix` applies a corrective plan with `/sc:implement <remediation_plan_path>` (CHANGELOG [6.1.0]).

#### U10 Swarm (updates D14)
- **Safe local:** yes with `--transport stub` (free, no proxy). No GitHub, model or Orca. Live transport and tmux paths need a proxy and tmux (UNVERIFIED).
- **Read:** `cli/swarm/commands.py`, `models.py`, `preflight.py`, `normalize.py`, `lenses/`, `commands/swarm-wizard.md`, `docs/swarm/`.
- **Steps (real):**
  1. `swarm validate-lenses` -> `validate-lenses: registry OK (9 entries inspected, 8 validated)`.
  2. A target of 19 bytes: `swarm run --lens bare-review --transport stub --target notes.md --output <dir>` -> `swarm run: preflight FAILED (1 rule(s))` / `imm4.target_too_small @ target.path: Target has 19 non-whitespace byte(s) after truncation; IMM-4 requires >=50. STOP before dispatch.`, exit 1.
  3. Same with a target of at least 50 bytes -> `swarm run: dispatched job (mode=lens, workers=3, results=3)`, exit 0; folder holds `bare-review-0{0,1,2}-lens-default-model-0.{raw.md,final.md,meta.json}`, `done.json`, `execution-log.jsonl`, `execution-log.md`, `manifest.json`, `merged.md`, `return-contract.yaml`.
  4. `swarm status --output <dir>` -> `status: phase=terminal job_id=lens-bare-review-<8 hex> updated=<ts> terminal_status=success`.
  5. `swarm logs --output <dir>` -> lines `wave_transition`, `worker_start worker=0: timeout_sec=180`, `worker_done ... http_code=200 ... status=success`.

#### U11 cliEval harness (updates D15)
- **Safe local:** yes for `list`, `describe`, `doctor`, and `run --no-pty` (the `_NullLifecycleExecutor` warns results are not authoritative). Output dir must be under `/tmp/eval-runs/` or `<repo>/.dev/eval-runs/` or the given `--output-dir`.
- **Read:** `cli/eval/commands.py`, `config.py`, `artifact_layout.py`, `suites/README.md`, `docs/eval/scratch-roots.md`.
- **Steps (real):**
  1. `eval list` -> 15 suites, 59 evals; names adversarial_merge_consistency ... task_classification_contract; `real` has 17; no `workflow_vs_task_builder`.
  2. `eval describe --suite nope` -> `eval describe: SuiteNotFound: no manifest matched --suite 'nope' in <site-packages>/superclaude/cli/eval/suites`, exit 2.
  3. `eval doctor --no-mcp` in a HOME with no `.claude` -> `[XX] ~/.claude/ directory exists (HARD)`, `HARD failures: filesystem.claude_home`, exit 2.
  4. `eval run --suite eval_smoke --no-pty --no-mcp --output-dir /tmp/eval-runs/<x> --junit` -> exit 0, prints the `_NullLifecycleExecutor` warning and `run <id>: 0P/0F/3S/0E/0I/0T in 0.00s -> <output-dir>/.dev/eval-runs/<date>/<id>`.
  5. `--output-dir` outside the allowed roots -> exit 2 with the three-root message.

#### U12 `init-lite` and `ic` (updates D16)
- **Safe local:** yes. No GitHub, model or Orca.
- **Read:** `cli/init_lite.py`, `cli/ic.py`, `skills/sc-init-lite-protocol/SKILL.md`, `commands/init-lite.md`.
- **Steps (real):**
  1. (derived) `superclaude init-lite --dry-run` without `--context-optimized` -> usage error: the option is marked `[required]` in `init-lite --help` (real help text; the failing run itself was not executed).
  2. `cd <empty proj> && superclaude init-lite --context-optimized --dry-run` -> report starts `<!-- generated-by: superclaude init-lite context-audit v1 -->`, `# SuperClaude Context Audit`, `Surfaces discovered: 0`, `No surfaces to optimize.`, last line `[dry-run] No files written; .dev/superclaude/ not created.`
  3. Without `--dry-run`: writes `.dev/superclaude/context-audit.md` and never edits `CLAUDE.md`, `.mcp.json`, `.claude/*` (derived from `--help`; D16 steps cover `--output`/`--force` refusals).
  4. `ic --help` -> first line names `ic` and says it launches claude with `--dangerously-skip-permissions` and configurable model aliases; then a Usage block listing `ic <alias-or-model>`, `ic -p <preset>`, `ic -H <m> -S <m> -O <m>`, `ic --no-yolo` (real).

#### U13 `/sc:cleanup-audit` and `/sc:swarm-wizard` (replaces D13; adds the wizard)
- **Safe local:** `[CLAUDE-SESSION]`; read-only audit; no GitHub, Orca. The wizard dry-runs first.
- **Read:** `commands/cleanup-audit.md`, `skills/sc-cleanup-audit-protocol/SKILL.md`, `commands/swarm-wizard.md`, `skills/sc-swarm-wizard-protocol/SKILL.md`.
- **Steps (derived):**
  1. `/sc:cleanup-audit` -> Pass 1, classifies every in-scope file DELETE/REVIEW/KEEP, writes per-batch reports and `.claude-audit/pass1-summary.md`; repository files untouched (`cleanup-audit.md:56,127`).
  2. `/sc:cleanup-audit src/ --pass structural --batch-size 25` -> Pass 2 only (`cleanup-audit.md:61`).
  3. `/sc:cleanup-audit --pass surface --unattended` with no `--report-dir` -> refused before any work (`cleanup-audit.md:95`).
  4. `/sc:swarm-wizard --goal "<text>" --target <file under 50 bytes>` -> STOP, target must hold >=50 non-whitespace bytes (`swarm-wizard.md:29`).

### Sysop guides (operator-only; each has a gate, quoted in the block)

Why these are operator-only: they act on GitHub Projects or issues, Orca, other people's sessions, org-wide rules or the
fork's master branch; and each one is gated by a flag, a config key, a file mode, a typed confirmation or a role.

#### S01 ccsession tier policy (updates E01)
- **Gate:** `CCSESSION_TIER_RULES` (or older `CCSESSION_ACCESS`) in the workspace env file `models.py:109` `/etc/aidev02/aienv.d/defaults.sh` (override for tests `AIDEV_AI_DEFAULTS_PATH`, `models.py:328`; README.md:762); changed only by template push.
- **Safe local:** yes with a throwaway env file (Tier B, as E01 does). Tier A needs a Coder workspace. No GitHub or Orca.
- **Read:** `skills/ccsession-tag/models.py`, `ccsession`, `MODEL-TIERS.md`, `README.md`, `local-gateway-alias-proxy.py:700-720`, CHANGELOG [Unreleased] #932, [6.0.0] tiers 2b/3/4.
- **Steps:**
  1. `ccsession --models-status` (real, this Coder host): `Tier mode: on (settings from /etc/aidev02/aienv.d/defaults.sh); tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4` and `Access: <user> starts on tier1b; tiers: ...; models listed (CCSESSION_TIER_RULES, role:user-admin)`.
  2. Env file not writable by a member: `[ -w /etc/aidev02/aienv.d/defaults.sh ] && echo WRITABLE || echo denied` -> `denied` (derived from E01:370).
  3. A rule naming an undefined tier -> `ccsession: CCSESSION_TIER_RULES entry 'alice=tier9': tier9 is not a defined tier (defined: ...)` now with `tier2b` in the list (E01:254 text, re-derive).
  4. Agent requests are served outside the person's tier limit; the person's own requests keep it (HTTP 400) (#932, `local-gateway-alias-proxy.py:711`). UNVERIFIED without a running shim and Claude.

#### S02 ccsession model-data publishing (updates E02)
- **Gate:** installs fetch `DEFAULT_URL` (the fork's master raw file) on every launch unless `CCSESSION_MODELS_REFRESH=0`; so publishing = merging a change to `ccsession-models.json` on master (`models.py:59`). The merge itself is a GitHub write (UNVERIFIED unless you have a sandbox).
- **Safe local:** the validation and `--models-status` yes.
- **Read:** `models.py:54-70,140-220`, `ccsession-models.json`, `README.md`, `MODEL-TIERS.md`.
- **Steps (real `ccsession --models-status`, fresh HOME):**
  1. First four lines: `Model data version: 2026-11-30.1 (bundled)`, `Source URL: https://raw.githubusercontent.com/IronbellyOrg/IronClaude/master/src/superclaude/skills/ccsession-tag/ccsession-models.json`, `Cache: <HOME>/.cache/ccsession/models.json`, `Last check: never`.
  2. `Profiles: claude, gpt, grok, muse, wonderfull, wonder, qwen, glm`.
  3. A candidate file with `"schema": 3` or larger than 256 KiB is rejected (derived: `SUPPORTED_SCHEMA = 2` `models.py:58`, `_MAX_BYTES` `:64`, check `:151,219`); re-check with a candidate file as E02 does.

#### S03 Issue watcher (`issue-watch`) (new)
- **Gate:** the config `enabled` defaults to false (`cycle.py:278`); a JSON config at `~/.config/superclaude/issue-watch.json` with `schema_version` 1, `project_id` `PVT_...`, absolute `worktree`, exactly one of `approvers_file` or `approvers_source` (`cycle.py:272-350`); the approvers file must be a regular file owned by you and not group or other writable (`cycle.py:407-437`); state on a network filesystem is refused (`:362`). `reset` forfeits a guarantee and needs an explicit flag.
- **Safe local:** yes for `check-config` (without `--roles`), `init-state`, `status`, `slo`, `reset` refusals. `once` and `run-all` need GitHub read and Orca (`once --dry-run` never calls Orca but reads GitHub).
- **Read:** `cli/issue_watch/cli.py`, `cycle.py`, `defaults.py`, `dispatch.py`, `first_run.py`, `repos.py`, `record.py`, `audit.py`, `docs/designs/issue-watcher-setup.md`.
- **Steps (real, throwaway state dir):**
  1. `issue-watch check-config` with no config -> exit 2, `issue-watch: config_invalid: the configuration file is missing or is not valid JSON` (plus one JSON audit line `"reason": "config_invalid"`).
  2. With a valid config: `configuration is valid`, `state_dir: <dir>`, `approvers_file static_ids: 1`, `approver_roles: off`, `launch_account: unknown`, exit 0.
  3. `init-state` -> `state created: <dir>`; the folder is mode 0700 and holds `dispatch.json` and `lock`, both 0600. Run it again -> `issue-watch: a store already exists; nothing changed`, exit 6.
  4. `status` -> `healthy: no`, `last completed cycle age: never`, `next permitted at: now`, `counts: none`, exit 1. `slo` -> `approval_to_launch_p95_s: none`, `window_days: 7`, `evidence: missing`, exit 0.
  5. `reset` with no flags -> exit 2, `issue-watch: reset needs ISSUE --forfeit-guarantee or --rate-limit, not both`.
  6. `run-all --dry-run --orca /nonexistent/orca` -> `sweep: error list_failed (dry run)`, exit 1 (real; shows the Orca dependency).

#### S04 Issue pipeline approval core (`issue-pipeline`) (new)
- **Gate:** `complete` is "coordinator only", run "only under the issue's grant row" (its `--help`); a plan approval cannot be recorded before the issue is adopted.
- **Safe local:** yes for `init`, `plan-hash`, `adopt-create`, `record-create/show`, `route-floor check`, `steps-check`. `complete`, `claim-status` and `stage-status` read or write GitHub.
- **Read:** `cli/issue_pipeline/cli.py`, `approval_record.py`, `handoff.py`, `route_floor.py`, `stage_steps.py`, `complete.py`, `core/WORKER-CONTRACT.md` "Issue pipeline duties" (line 424).
- **Steps (real):**
  1. `issue-pipeline init <dir>` -> `ok`; `<dir>` mode 0700 with an empty `lock` (0600).
  2. `issue-pipeline plan-hash <dir> plan.md` -> `file: plan.md` and `plan-sha256: <64 hex>`.
  3. `record-create <appr> --issue 7 --plan-hash <hex> --channel comment --evidence-id c1 --actor 99` before adoption -> `refused:no-adoption`.
  4. `adopt-create <appr> --issue 7` -> `{"result": "created", "row": {... "kind": "adoption", "stage": "plan", "state": "reserved"}}`; repeat step 3 -> `"result": "created"`, `"record_id": "ap-7-plan-<12 hex>"`, `"state": "recorded"`; `record-show` prints the same row. Files: `adoption-7-plan.json`, `approval-7-plan-<hash>.json`, `lock`.
  5. `route-floor check --summary ... --next-steps ...` -> exit 0 held or not applicable, 1 violated, 2 bad input (from its `--help`).

#### S05 `/sc:issue` claim, create, criteria (new)
- **Gate:** `--claim` assigns the issue on GitHub and creates an Orca worktree for a coordinator-started agent; `--prepare` is "the person's yes to the four setup writes", never sets `Approved` (`commands/issue.md:46`); a launched session cannot write issues (S06).
- **Safe local:** only the criteria script. Everything else writes GitHub and needs Orca: UNVERIFIED without both, or without a sandbox repo.
- **Read:** `commands/issue.md`, `skills/sc-issue-protocol/SKILL.md`, `refs/create.md`, `scripts/issue_criteria.py`, `issue_prepare.py`, `orca_worktree.py`, `templates/*`, `core/ISSUE-TIERS.md`.
- **Steps:**
  1. (real) `issue_criteria.py extract --body-file body.md --number 42 --out crit.md` -> `{"issue": 42, "items": 2, "body_sha256": "...", "dropped": []}`; `crit.md` has `REQ-42001`, `REQ-42002`.
  2. (real) `append --criteria crit.md --to summary.md` -> `{"status": "appended", "items": 2, "replaced": 0}`; `verify --document summary.md` -> `{"status": "verified", "issue": 42, "items": 2}`.
  3. (derived) `/sc:issue --create "<text>" --mode bug --type cli --depth quick` in a sandbox repo -> a GitHub issue with a type, the Complexity field and a mode label (`issue.md:17,40-42`).
  4. (derived) `/sc:issue --claim <N> --pipeline worktree` on an issue with an open "blocked by" issue -> STOP naming each blocker (`HOW-WE-WORK.md:302`).

#### S06 Launch-level guard and pre-push (new)
- **Gate:** governs only a session whose id has a record in `~/.claude/state/launch-level/sessions/<id>`; every other session is ordinary (`launch-level-guard.sh:3-6`). Record text is `worktree`, `full` or `full-submit` plus a branch line (`:348-367`). Version stamp 5 (`:10`); a host with an older guard fails the claim preflight (CHANGELOG [Unreleased]).
- **Safe local:** yes: pipe PreToolUse JSON into the script with a throwaway HOME. No GitHub, model or Orca.
- **Read:** `hooks/scripts/launch-level-guard.sh`, `launch-level-pre-push.sh`, `launch-job-identity.sh`, `docs/designs/sc-issue-launch-level-hook.md`.
- **Steps (real, per level, input `{"hook_event_name":"PreToolUse","tool_name":"Bash","session_id":"<sid>","tool_input":{"command":"<cmd>"}}`):**
  1. Ordinary session (no record): `gh issue create --title x` -> exit 0.
  2. Level `worktree` and `full`: `gh issue create`, `git commit -m x`, `git push origin feature/x`, `git push origin master`, `gh pr create --repo a/b` -> all exit 2; messages begin `Launch-level guard: this session was started by /sc:issue --claim at level worktree.` and `Blocked: a GitHub issue, label or project write (...)`. Level `full` gave the same exit codes and the same `Blocked:` line for these five commands (I did not capture its first header line).
  3. Level `full-submit` with branch `feature/x`: `git commit` exit 0, `git push origin feature/x` exit 0, `gh pr create --repo a/b` exit 0, `git push origin master` exit 2 (`Blocked: a push to master, main or integration.`), `gh issue create` exit 2.
  4. At any level `gh issue view 5` and `ls` -> exit 0.
  5. A badly formatted record (`F`) -> still governed at the strictest level with the note "the launch record was invalid or unreadable" (real).

#### S07 Orca worker hooks (new)
- **Gate:** PreToolUse(Bash) `require-orca-worktree-agent.sh`; Stop `worker-stop-guard.sh` (log-only); PostToolUse `run-ledger-record.sh` (installed, not registered by the installer, `install_hooks.py:97`); `estimate-agent-guard.sh` (declared in the `issue-estimator` agent's frontmatter, so it runs only while that agent runs).
- **Safe local:** yes by piping JSON; the Orca-reading paths need Orca (UNVERIFIED).
- **Read:** the four scripts in `hooks/scripts/`, `cli/install_hooks.py:85-104`, `docs/user-guide/run-ledger.md`.
- **Steps (real):**
  1. `{"tool_name":"Bash","tool_input":{"command":"orca worktree create --name foo"}}` into `require-orca-worktree-agent.sh` -> exit 2, `ORCA WORKTREE BLOCK: every Orca worktree gets an agent, and this command runs `orca worktree create` without `--agent`.` plus the correct form.
  2. Same command with `--agent claude --prompt x` -> exit 0.
  3. `worker-stop-guard.sh` with a Stop event and no Orca terminal handle -> exit 0, no output (header: never blocks, always exit 0).
  4. `estimate-agent-guard.sh` with `not json` -> exit 2, `ESTIMATE GUARD BLOCK (bad-input): the hook input is not valid JSON ...`; with empty input -> exit 0 (fail closed vs fail open per its header).
  5. `run-ledger-record.sh` with a `run-create` command and no run id -> exit 0, nothing printed, one line appended to `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude/run-ledger-hook.log` (real: the file appeared).

#### S08 `superclaude observe` (new)
- **Gate:** read-only; "no key and no option maps to an Orca call" (`observe --help`). Live mode needs Orca; `--fixture` needs nothing. `--questions` needs `--run`.
- **Safe local:** yes with `--fixture base --once`.
- **Read:** `cli/observe/commands.py`, `collector.py`, `render.py`, `sweepfile.py`, `snapshot.schema.json`, `docs/user-guide/observer.md`.
- **Steps (real):**
  1. `observe --fixture base --once --snapshot <file>` -> exit 0; stdout 87 lines starting `ORCA OBSERVER  mode=fixture  SYNTHETIC FIXTURE base, not Orca data  scope=all`; then `worker-list OK 0s  messages UNVERIFIED (not read)`, `collected 80 / reported 80`, `source counts: active 54 / reclaimable 0 / retained 13 / released 13`, and rows `dispatchId=w-001 | run=run-b | ...`.
  2. The snapshot file (mode 0600, ~60 KB) has top-level keys `collection,counts,cycle,generatedAt,page,producer,rows,schemaVersion,scope,source,sweepAgeSeconds,sweepState`.
  3. `--width 80 --ascii --once` -> boxed screen text starting `ORCA OBSERVER  SYNTHETIC FIXTURE base, not Orca data  scope=all        READ ONLY` with `+- COORDINATOR QUESTIONS ---` box.
  4. `--sweep-max-age 0` -> refused ("0 is refused, so the limit cannot be switched off", `--help`); (derived).

#### S09 Sweep, ask relay, contract keeping (new)
- **Gate:** `sweep` "read-only"; `asks relay --send` relays to an Orca Run; `asks install-net` creates a recurring Orca automation; `contract keep` copies into `.dev/run-contracts/<dispatch id>/`.
- **Safe local:** error paths and `net-status` only; the rest needs Orca (UNVERIFIED).
- **Read:** `cli/sweep/commands.py`, `ledger.py`, `scope.py`, `asks.py`; `cli/asks/*`; `cli/contract.py`; `docs/user-guide/run-ledger.md`; `commands/sweep.md`.
- **Steps (real):**
  1. `sweep run --root <git dir>` with no Run bound -> `no Run bound: pass --run <id> run "superclaude sweep ledger" first`, exit 2.
  2. `sweep ledger --ledger <missing> --add run_0123456789ab` -> `implausible: no readable ledger at <path>; run `superclaude sweep ledger` first`, exit 1.
  3. `asks net-status` with no automation -> JSON with `"installed": false`, `"enabled": null`, `"last_scan_at": null`, `"lapsed": null`.
  4. `/sc:sweep` flags: `--window` default `6h`, max `720h` or `30d`; `--output` must be `<root>/.dev/sweeps/` or below (derived, `commands/sweep.md:37-40`).

#### S10 Coordinator session, worker contract, closeout (new)
- **Gate:** `/sc:coordinator` Wave 0 must read the running Orca's orchestration guide or stop; "Will Not: Start a worker before Wave 0 has succeeded", no standing merge permission (`commands/coordinator.md` Boundaries). `/sc:closeout` first checks by script that the PR really merged.
- **Safe local:** only the Wave 0 refusal. Everything else needs Orca and GitHub: UNVERIFIED.
- **Read:** `commands/coordinator.md`, `skills/sc-coordinator-protocol/SKILL.md` and `refs/*`, `scripts/load-guide.sh`, `core/WORKER-CONTRACT.md`, `commands/closeout.md`, `skills/sc-closeout-protocol/scripts/settle.sh`, `branch-landed.sh`.
- **Steps:**
  1. (real) `env -i PATH=/usr/bin:/bin HOME=<tmp> bash load-guide.sh` with no `orca` on PATH -> stderr `E-COORD-NO-GUIDE: command failed (exit 127)`, exit 3. Empty guide text -> exit 4 (derived `load-guide.sh:3,28`).
  2. (derived) `LOAD_GUIDE_TIMEOUT=0` -> `E-COORD-NO-GUIDE: invalid LOAD_GUIDE_TIMEOUT (0)`, exit 3 (`load-guide.sh:9-14`).
  3. (derived) `/sc:coordinator` with Orca running: prints the loader result first, keeps the guide in context, writes no copy of it (`coordinator.md` Boundaries).
  4. (derived) `/sc:closeout <PR>` on an unmerged PR -> no issue is closed; the result says the PR did not merge (`commands/closeout.md`; UNVERIFIED, needs GitHub).

#### S11 Worktree cleanup (`/sc:worktrees`) (new)
- **Gate:** nothing is removed without a typed `--apply`; `list` never removes; `archive` writes only to the evidence repo; a worktree goes only when its PR is merged, nothing added after, issues closed, nothing unsaved, only its own Orca terminals, idle 7 days, not pinned (`commands/worktrees.md`, CHANGELOG [Unreleased] #687).
- **Safe local:** `--help` yes; real `list` reads PR state and Orca terminals (UNVERIFIED here).
- **Read:** `scripts/worktree_cleanup.py` (parser at `:4531-4575`), `scripts/worktree_cleanup_PROVENANCE.md`, `commands/worktrees.md`.
- **Steps:**
  1. (real) `worktree_cleanup.py --help` -> verbs `list`, `archive`, `retire`, `prune`; text "Nothing is removed unless --apply is given. archive is the one verb that writes without it".
  2. (derived) `list --out <dir>` prints the table and removes nothing; `prune` without `--apply` is a dry run.
  3. (derived) `retire <worktree>` without `--apply` removes nothing.

#### S12 Org ruleset script (`scripts/apply_org_rulesets.py`) (new)
- **Gate:** dry run by default; `--apply` needs `--confirm <digest the dry run printed>`; one repo per run; never edits or deletes a ruleset (module docstring `:1-10`, `parse_args` `:958-972`). Needs org admin on GitHub.
- **Safe local:** the argument gates only. The dry-run content and `--apply` need GitHub and admin rights: UNVERIFIED.
- **Read:** `scripts/apply_org_rulesets.py`, `.github/rulesets/*.json`, `docs/developer-guide/branch-protection*.md`.
- **Steps (real):**
  1. `--help` -> options `--org ORG`, `--repo REPO`, `--out OUT`, `--apply`, `--confirm DIGEST`.
  2. `--org example-org --repo demo` (no auth) -> `repo: example-org/demo (default branch: none, archived: no, admin: no)`, `would refuse --apply: repo cannot be read (HTTP 0)`, `no plan: the repo could not be planned`, exit 69.
  3. `--org example-org --repo demo --apply` -> `usage error: --apply needs --confirm DIGEST`, exit 64.
  4. `--confirm abc` without `--apply` -> `--confirm needs --apply` (derived `:969-970`).

### Writer hand-off order (suggested)

Cheap and fully derivable first: U02, U07, U10, U11, U12, S03, S04, S06, S07, S08, S12. Then U01, U03, U04, U08, U09, S01, S02. Last, the ones that need a live GitHub or Orca and will carry many UNVERIFIED cells: U05, U06, U13, S05, S09, S10, S11. Retire D04, D10, D11, D13 without replacement except U13.
