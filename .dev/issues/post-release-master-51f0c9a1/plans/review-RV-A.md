# Review RV-A: workstream A user docs (README, CHANGELOG, getting-started, reference, user-guide, swarm, guides, ccsession.md)
Verdict: PASS

Anchor: master 51f0c9a1 at /tmp/pr-anchor-51f0c9a1 (tag v6.1.0 read with `git show v6.1.0:<path>`), real CLI /tmp/pr-anchor-venv/bin/superclaude run with `HOME=/tmp/pr-RV-A` (guarded). The diff was read in full for every file of the partition; docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md changed while I was reviewing and was read in its final state.

## Checked (62 claims)
| # | file:line (approx.) | claim | how verified | result |
|---|---|---|---|---|
| 1 | installation.md "How much is installed" | master 15 core / 38 commands / 45 agents / 30 skills / 53 templates | `superclaude install --list` (Core 15, Commands 38, Agents 45, Skills 30, templates 53) and transcript lines 348-530 | holds |
| 2 | same table | tag v6.1.0: 12 core, 34 commands, 48 agents, 26 skills | `git ls-tree v6.1.0` counts (agents 48, commands 34, skills 26) plus transcript "Installed 34/48/26" | holds |
| 3 | same table, upgrading.md:113-120 | hook scripts 21 (master) vs 18 (tag); rules 21; output style 1 | transcript "Copied 21 hook script(s)" / "Copied 18"; "Rules: 21 installed"; scripts dir has 20 files + session-init.sh | holds |
| 4 | installation.md, upgrading.md | master is 1005 commits past v6.1.0; version prints 6.1.0 at both | `git rev-list --count v6.1.0..HEAD` = 1005; `superclaude --version`; pyproject at both refs | holds |
| 5 | installation.md "Settings the installer fills in" | 27 entries = 10 + 3 env + 4 modelSettings + 8 plugins + 2 marketplaces, values as tabled | read user_settings_defaults.json; transcript "Settings defaults: added 27" | holds |
| 6 | same | first master install over a real 6.1.0 install added exactly 3 entries and turned Playwright off | transcript line 1532 | holds |
| 7 | same | `ironclaude` marketplace written to `~/.claude/ironclaude-marketplace/` and registered with `claude plugin marketplace add` | install_user_setup.py lines 54, 472 | holds |
| 8 | installation.md Node row, mcp-servers.md | Node 18+ for npx servers, Auggie 20+ | install_mcp.py lines 87, 515 | holds |
| 9 | installation.md, README, how-we-work.md | v6.1.0 saves copies of commands/rules/output styles only; core, agent, template copies are after the tag | `git grep backup_if_differs v6.1.0` (commands, user_setup) vs HEAD (adds agents, core, templates) | holds |
| 10 | upgrading.md "Removed after 6.1.0" | nine agents named; six are rf-*; only rf-qa and rf-qa-qualitative remain | tag vs master agent file lists; `"<name>"` present in install_retired_data.py for all nine; SOURCE_TAGS = v5.0.0, v6.0.0, v6.1.0 | holds |
| 11 | upgrading.md e2e paragraphs | 6.1.0 -> master: eight removed, rf-team-lead kept, 46 agents then 45; healthy | transcript lines 1546-1559, 1753, 1874, 1938 | holds |
| 12 | upgrading.md e2e paragraphs | 5.0.0 -> master: 45/45/38 start; 39 commands and 31 skills after; doctor fails on `sc:roadmap-protocol` until `rm`; then 38/45/30 healthy | transcript lines 1976-2080, 2656-2657, 2826, 2909, 2986, 3022, 3062 | holds |
| 13 | upgrading.md saved copies | 5 core, 13 commands, 37 agents, 19 templates, 1 rule, 1 output style saved; 15 copies in the three folders | transcript lines 1217-1531; 13+1+1 = 15 | holds |
| 14 | upgrading.md:427-430 | the four find commands are scoped to ~/.claude subfolders and `*.bak.*` / `*.md.bak.*` | read the commands (pre-existing text, referenced by the new paragraph) | holds |
| 15 | README, upgrading.md | v6.0.0 removed six groups/12 commands/5 skills; 6.1.0 removed 9 skills and /sc:tdd | tag counts (commands 35 -> 34, skills 35 -> 26), transcript "Removed /sc:tdd" | holds |
| 16 | README, freshness-hooks.md | six active freshness hooks; seventh script `freshness-file-changed.sh` copied, not registered | hooks.json events and scripts | holds |
| 17 | freshness-hooks.md | master hooks.json: 19 entries over 8 events (4/3/1/5/2/2/1/1); tag 18 over 7 | parsed hooks.json at both refs | holds |
| 18 | freshness-hooks.md | 20 scripts + session-init = 21; 17 at tag; three came after (worker-stop-guard, run-ledger-record, estimate-agent-guard) | `ls` scripts dir, `git ls-tree v6.1.0` (17), install_hooks.py | holds |
| 19 | freshness-hooks.md | worker-stop-guard: Stop, timeout 5, always exit 0, mode log/off/enforce, newest three logs kept | hooks.json line 196; script header and lines 70-110, 279-310 | holds |
| 20 | freshness-hooks.md | run-ledger-record.sh not registered; estimate-agent-guard declared in the agent's frontmatter | grep hooks.json / install_hooks.py / issue-estimator.md line 12 | holds |
| 21 | CHANGELOG "Six agents added" | six new agents; tools: judges Read/Grep/Glob, workflow-reviser Read/Edit/Grep/Glob; 48 + 6 - 9 = 45 | agent frontmatter, install --list | holds |
| 22 | CHANGELOG model lines | 32 agents had no `model:`, 12 said sonnet | tag scan without pipefail: 32 NOMODEL, 11 sonnet (+ workflow-reviser = 12 at PR 1020) | holds |
| 23 | CHANGELOG installer settings / TypeSafe | 0.006, false, Playwright off + marker file, TypeSafe tag v0.6.2 sha 302eea66... | user_settings_defaults.json, install_user_setup.py line 66 | holds |
| 24 | CHANGELOG pr-submit | `--max-rounds` default 4, cap 6, error text "--max-rounds hard cap is 6", monitor default 3 | pr-submit.md, fsm.py line 46; tag shows default 2 / cap 5 | holds |
| 25 | CHANGELOG reflect, flags.md, commands.md | `--t2-engine` legacy/shadow/panel, default panel | SKILL.md line 87 (tag line says default legacy) | holds |
| 26 | flags.md, commands.md reflect run | 17 options besides --help; defaults transport openai_compat, reviewers 3, timeout 3600, isolate off, fallback on, reachability on | `superclaude reflect run --help` | holds |
| 27 | CHANGELOG asks | three ask shapes; automation `ironclaude-ask-net`, every 5 min; 600 s lapse | sweep/asks.py docstring and MARKER; asks/net.py lines 17-26 | holds |
| 28 | cli-groups.md asks / contract / estimate tables | subcommands and options exactly as listed | `--help` of asks, asks relay, install-net, net-status, contract keep, estimate (7 verbs), collect, rebuild, build-table | holds |
| 29 | cli-groups.md sweep ledger | options `--ledger --dry-run --json --accept-empty --add` | `sweep ledger --help` | holds |
| 30 | cli-groups.md observe | `--sweep-dir`, `--sweep-max-age` default 1200, >0 | `observe --help`; commands.py line 104 | holds |
| 31 | cli-groups.md issue-pipeline | 19 subcommands + 1 subgroup; ten old + nine new + route-floor | `issue-pipeline --help` | holds |
| 32 | cli-groups.md issue-watch | slo / run-all / check-config --roles; slo exits 0/2/6; run-all options and default worktrees dir | `--help` of each | holds |
| 33 | cli-groups.md, "master only" labels for asks, contract, estimate, sweep ledger, `--roles`, slo, run-all, `--sweep-dir` | not in v6.1.0 | `git grep` at v6.1.0 finds none | holds |
| 34 | commands.md, orchestrator-mode.md sweep | allowlist: 12 command templates over 7 verbs; four allowed but not called | probes.py lines 61-86 | holds |
| 35 | commands.md, orchestrator-mode.md | sweep report has 13 sections, eight classes; `working` rule exists | report.py section list; classify.py `_rule_working` | holds |
| 36 | orchestrator-mode.md | never-as-worker list (11 commands) | WORKER-CONTRACT.md line 24 | holds |
| 37 | run-ledger.md | zero-Runs guard: old ledger had Runs and a Run under 24 h | sweep/ledger.py lines 28, 370 | holds |
| 38 | observer.md | tries `orca-ide` then `orca`, accepts one that answers `skills list` with the `orca-cli` topic; sweep run never uses bare `orca` | install_user_setup.py `_find_orca`; probes.py line 55, 291 | holds |
| 39 | observer.md | fixture lines "sweep file: age 731h, stale", "source counts ...", "new baseline at ..." | ran `observe --fixture base --once --width 116` | holds |
| 40 | commands.md /sc:coordinator | ten waves, Wave 0 loader, E-COORD-NO-GUIDE on exit 3 or 4, eight placeholder refs, session name COORD-<Repo>, not in plugin copy | SKILL.md, load-guide.sh, refs placeholders, plugins/superclaude/commands listing | holds (see Note N2) |
| 41 | commands.md /sc:workflow | `--remediate`, `--revise`/`--review`, E-LEGACY for --parallel/--validate/--depth shallow|normal, E-BAD-FLAG | workflow.md lines 7, 44-49 | holds |
| 42 | flags.md, commands.md /sc:implement | flags `--resume --ledger --skip-final-review --commit-tasks` and their rules | implement.md lines 7, 59-61 | holds |
| 43 | flags.md, commands.md /sc:issue | `--stage`, `--prepare*`, E-CREATE-ONLY-FLAG, E-CLAIM-ONLY-FLAG, E-BLOCKED, E-SUBMIT-NEEDS-FULL | grep in issue.md / SKILL.md | holds |
| 44 | flags.md /sc:closeout, /sc:worktrees | argument tables | closeout.md and worktrees.md argument-hint and flag table | holds |
| 45 | commands.md spec-panel / stoprule | `--focus correctness` experts, no `--unattended`, `E-SKILL-MISSING`, cap 2 fix cycles / 3 reviews | spec-panel.md lines 175-177, 258-261; stoprule.md line 18 | holds |
| 46 | flags.md, brainstorm.md | `--unattended`, `--report-dir`, proposals 2-7 default 3, models default, convergence 0.75, `--handoff task` refused | brainstorm.md lines 34-73, 150-158 | holds |
| 47 | codegraph.md, flags.md | `/sc:graph` and `/sc:impact` `--unattended`/`--report-dir`; init refused under `--unattended` | graph.md line 66, impact.md lines 40-41 | holds |
| 48 | agents.md | 13 specialist sections; counts 48 at v6.0.0 and v6.1.0, 45 on master | heading count; tag ls-tree | holds |
| 49 | agents.md, CHANGELOG | removed agents kept (not removed) by the retire step unless byte-identical to a v5.0.0/v6.0.0/v6.1.0 copy | install_retired_data.py; transcript "Kept agent rf-team-lead" | holds |
| 50 | ccsession.md | every option in "All options at a glance", `--prune` floor 30 (exit 2 for `--days 10`), `--check-name` exit codes, `--auto-name` stamp, 30 s ask timeout | `ccsession --help` and runs with throwaway HOME | holds |
| 51 | ccsession.md | retention MIN_DAYS = 90 at retention.py:63; 365 at v6.0.0; markers and `--prune` exist at v6.1.0; typed confirmation and `--yes` only on master | retention.py line 63; `git show v6.0.0/v6.1.0` of retention.py and ccsession | holds |
| 52 | session-management.md | `--agents`, `--mark`, hidden-count line | ccsession --help | holds |
| 53 | README | AIRIS gateway marked Recommended, installs through Docker, `superclaude mcp --servers airis-mcp-gateway` | `superclaude mcp --list`; install_mcp.py lines 25-33 | holds |
| 54 | README | PROJECT_INDEX.md generated 2026-10-14 for version 4.3.5; KNOWLEDGE.md roadmap/sprint entries | head of PROJECT_INDEX.md; grep count 2 | holds |
| 55 | swarm/command-reference.md | `swarm validate -` fails with "File '-' does not exist", exit 2 | ran it | holds |
| 56 | swarm/README.md | eight subcommands; group added in main.py with `add_command(swarm_group, name="swarm")` | `swarm --help`; main.py line 563 | holds |
| 57 | swarm/lens-catalog.md | only /sc:adversarial documents `--compare`/`--suspect-source`; reflect, research, troubleshoot, document do not list `--merge`, `--extend`, `--merge-hypotheses`, `--apply` | grep of command files (only nested-call mentions of adversarial) | holds |
| 58 | reflect-cli-tools-guide.md | `--base` fallback is `git merge-base HEAD integration` (default base branch integration) | reflect/config.py lines 90-104, 281 | holds |
| 59 | reference/review-panel-callers.md | rf-qa.md line 400, rf-qa-qualitative.md line 807; SOURCE_TAGS | `sed -n` of both lines; install_retired_data.py line 11 | holds |
| 60 | reference/complexity-framework.md, README | ISSUE-TIERS/STANDARD/FULL ship on master; rule 10 of distributed CLAUDE.md reads ISSUE-TIERS | core dir listing; core/CLAUDE.md line 43 | holds |
| 61 | CHANGELOG guard stamp | stamp reads 5 on master; an older stamp fails the preflight | launch-level-guard.sh line 10; orca_worktree.py line 1021 | holds (see Note N1) |
| 62 | all changed lines | relative links, anchors and backticked repo paths exist | script over added lines: 29 files, 0 missing files, 0 missing anchors; path check clean | holds |

## Blocking findings
None.

## Medium (follow-up candidates)
| id | file:line | weakness | evidence | suggested text |
|---|---|---|---|---|
| M1 | CHANGELOG.md, heading "`/sc:issue`: `--prepare`, a claim stops while a blocker is open, and a feature claim must brainstorm and design (issues 773 and 1083, pull request #850)" | One pull request number is attached to three features. #850 delivered only the blocked-by check. `--prepare` came through #1203 (feat, issue 773) and #1236 (level none, issue 773). The route floor came through #1107 (issue 1083). | `git log` at the anchor: fe6f932c5 (#850, branch claim-blocked-by-848, "the claim stops while a blocked-by issue is open"), ee360cb74 (#1203), addf392cd (#1236), 3442522bb (#1107) | "(issues 773 and 1083; pull requests #1203 and #1236 for `--prepare`, #850 for the blocker stop, #1107 for the route floor)" |
| M2 | CHANGELOG.md, estimate entry ("the figure is the class median (p50) when the class has at least 3 records (the floor) and the worker's breakdown total otherwise") | Leaves out the middle step: when the exact class is below the floor the lookup uses the coarser key (same structural word) if that reaches the floor, and only then the breakdown total. | sc-issue-protocol/refs/estimate.md line 63 | "...the median (p50) of the exact class when it has at least 3 records, else of the coarser key when that has at least 3, and the worker's breakdown total otherwise." |
| M3 | docs/user-guide/flags.md (no version statement on the page); orchestrator-mode.md lines 52 and 63; commands.md lines 645 and 656; run-ledger.md (page is absent at the tag) | Master-only behaviour is stated without "master only" while sibling pages label it. flags.md rows for `--commit-tasks`, `--stage`, `--prepare*`, `/sc:closeout`, `/sc:worktrees`, `/sc:coordinator`, `/sc:spec-panel-stoprule`, `--t2-engine` default `panel` (tag: `legacy`) and `--max-rounds` default 4/cap 6 (tag: 2/5) carry no label. The sweep Run-ledger fallback for `--run`, the 13-section report and the asks section are not in v6.1.0. A reader on the tag would act on wrong defaults or commands that do not exist. | tag checks: no `sweep ledger`, no "Asks waiting for the owner" in cli/sweep at v6.1.0; no `--commit-tasks`, `--stage`, `--prepare` in tag command files; tag SKILL.md line 87 default legacy; tag pr-submit.md default 2 / cap 5 | Add one sentence at the top of flags.md and run-ledger.md ("describes `master` commit 51f0c9a1, untagged; the `v6.1.0` tag differs where marked") and "(master only)" on the sweep lines named. |

## Notes
- N1 (CHANGELOG guard stamp): "3 for issue 825, then 4 and 5 for issue 1143" is only partly traceable. Stamp 4 was set in parallel by issue 1143 (1dd334ccc) and by issue 1147 (3621637cc); 5 first appears in merge history and none of the issue 1143 commits sets it. The final value (5 at the anchor) and the preflight consequence are correct. Suggest "later fixes raised it again; it reads 5 at master commit 51f0c9a1".
- N2 ("Only Wave 0 is built", CHANGELOG, flags.md, orchestrator-mode.md, commands.md): the coordinator skill also ships a built Wave 9 result block (refs/return-contract.md: "The result block is built by issue 784"; SKILL.md description). The command file's own sentence says only Wave 0, so the docs quote it faithfully. commands.md already names the eight placeholder refs correctly, which omits return-contract.md.
- N3: the freshness-hooks.md "21 files" and installation.md "21 hook scripts copied" are both right; the installer's own count includes `session-init.sh`, which is not in the 20-file scripts folder. The doc says so.
- N4: `/sc:help` command text still says "six process levels" (four places in help.md); commands.md reports this honestly.
- N5: commands.md sweep list item "at Phase 1 ... `stalled (proved)` and `fenced` never observed" is carried over from before and was not re-derived (not in the changed lines).

## What I could not check
- That the e2e transcript (docs/testing/master-51f0c9a1/c-e2e-transcript.txt) was actually produced by the run it describes. I re-derived its counts from `install --list`, the anchor source and the tag; I did not repeat the installs (writes).
- Live behaviour of `asks relay --send`, `install-net`, `contract keep` and the `estimate` verbs (they need Orca, GitHub and session transcripts); the docs mark them UNVERIFIED, which is right.
- GitHub-side state of issues 898/930 (marked UNVERIFIED in complexity-framework.md) and Coder issue 545 (cited in run-ledger.md).
- Issue/PR numbers were matched to merge commits and commit subjects at the anchor, not on GitHub; "issue 848" for #850 is inferred only from the branch name.
- Non-diff text on each page (for example the unchanged parts of commands.md) was not re-verified.
