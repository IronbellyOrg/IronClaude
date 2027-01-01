# Which parts of SuperClaude start a Claude process (issue 1082)

A worker session must not start a separate Claude process. It asks its coordinator instead (rules
WC-24 and WC-25 in `src/superclaude/core/WORKER-CONTRACT.md`). This page records where that change
was made and what was surveyed. Line numbers are those of 2026-12-30; the `caller-eval` and `ic`
rows cite lines of 2026-12-31.

`tests/skills/test_launch_survey.py` fails when a file under `src/superclaude/` that matches a
launcher pattern is not named here.

## Placement decision

| Candidate | Decision | Evidence |
|---|---|---|
| Worker contract | **Changed.** Every worker follows it, so the worker rule and the coordinator rule live there. | `src/superclaude/core/WORKER-CONTRACT.md:82` (WC-24), `src/superclaude/core/WORKER-CONTRACT.md:431` (WC-25) |
| Coordinator skill | **Changed.** The coordinator is the session that may open a terminal, so the checks and the start line are there. | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:99`, `src/superclaude/skills/sc-coordinator-protocol/refs/launch-request.md:45` |
| Plan template, implement skill, launch prompt | **Wording only**, so that plans and workers use the route. | `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md:19`, `src/superclaude/skills/sc-implement-protocol/SKILL.md:128`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:30` |
| Launch guard hook | **Not changed.** The issue requires the guard to stay as it is, and a bound worker can already send the ask and read the reply. | `src/superclaude/hooks/scripts/launch-level-guard.sh:721` |
| Orca helper (`orca_worktree.py`) | **Not changed.** It prepares worktrees and starts a claimed issue's agent; it runs no evaluation or prompt. | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2313` |
| New package code | **Not changed.** Every step can be written as text plus one shell line. | `src/superclaude/skills/sc-coordinator-protocol/refs/launch-request.md:45` |

## Survey

One read-only helper looked at each surface: a command under `src/superclaude/commands/` together
with the skill it loads, or a skill with no command (50 surfaces). Every "yes" answer was then
checked by hand. "Yes" means the surface starts a `claude` program, directly or through a command.
Helpers inside one session (the Agent or Task tool) do not count.

### Surfaces that start Claude

| Surface | Starts Claude | Evidence | Route or change |
|---|---|---|---|
| `/sc:coordinator` | Yes, the coordinator only | `src/superclaude/skills/sc-coordinator-protocol/refs/launch-request.md:49`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:99` | This is the route itself. The command is never a worker. |
| `/sc:issue` | Yes: the coordinator starts the worker; a person may launch by hand or run the model test | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:162`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2313`, `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:713` | None. A claim session starts no agent itself; a worker is covered by WC-24 and the launch prompt. |
| `/sc:release-testing` | Yes, live test and fix sessions | `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:217`, `src/superclaude/skills/sc-release-testing-protocol/refs/fix.md:7` | Never a worker. **Follow-up:** the script itself holds no worker check, so only written rules stop a worker that runs it. |
| `/sc:release-pipeline` | Yes, through `/sc:release-testing` | `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:16` | None. It refuses workers before any action. |
| `ccsession-tag` skill (`src/superclaude/skills/ccsession-tag/ccsession`) | Yes, the `ccsession` script starts Claude | `src/superclaude/skills/ccsession-tag/ccsession:166`, `src/superclaude/skills/ccsession-tag/ccsession:2566` | A person runs it, or Orca for a session it starts. **Follow-up:** the script does not refuse a worker; WC-24 and, for guarded workers, the launch guard cover it. |
| `/sc:recommend` | Only a settings lookup (`claude mcp get`), no agent or model session | `src/superclaude/skills/sc-recommend/SKILL.md:310`, `src/superclaude/cli/install_mcp.py:334` | None. |

### Named candidates that start nothing themselves

| Surface | Starts Claude | Evidence | Route or change |
|---|---|---|---|
| `/sc:implement` | No | `src/superclaude/skills/sc-implement-protocol/SKILL.md:128` | A task with a `Launch request:` line is settled under WC-24 before it starts. |
| `/sc:reflect` | No, its reviewers run inside the session | `src/superclaude/skills/sc-reflect-protocol/SKILL.md:158` | None. The command-line runner is a separate row below. |
| `/sc:cli-eval` | No today: `eval run` has no executor connected | `src/superclaude/cli/eval/commands.py:1462` | None now. **Follow-up:** classify it when an executor is connected. |

### The other surfaces

In the evidence column, `commands/` and `skills/` paths are under `src/superclaude/`. Each note says
only what the survey found about starting Claude. A call to another command is covered by that
command's own row.

| Surface | Starts Claude | Evidence | Route or change |
|---|---|---|---|
| `/sc:adversarial` | No | `commands/adversarial.md`, `skills/sc-adversarial-protocol/`: its helpers run inside the session | None. |
| `/sc:agent` | No | `commands/agent.md`: its helpers run inside the session | None. |
| `/sc:analyze` | No | `commands/analyze.md`: no launch step | None. |
| `/sc:auggie-review` | No | `commands/auggie-review.md`, `skills/sc-auggie-review-protocol/`: its reviewer runs inside the session | None. |
| `/sc:brainstorm` | No | `commands/brainstorm.md`, `skills/sc-brainstorm-protocol/`: its helpers run inside the session | None. |
| `/sc:business-panel` | No | `commands/business-panel.md`: no launch step | None. |
| `/sc:cleanup` | No | `commands/cleanup.md`: no launch step | None. |
| `/sc:cleanup-audit` | No | `commands/cleanup-audit.md`, `skills/sc-cleanup-audit-protocol/`: its helpers run inside the session | None. |
| `/sc:closeout` | No | `commands/closeout.md`, `skills/sc-closeout-protocol/`: its Orca calls start no agent | None. |
| `/sc:decide` | No | `commands/decide.md`, `skills/sc-decide-protocol/`: its helpers run inside the session | None. |
| `/sc:design` | No | `commands/design.md`: no launch step | None. |
| `/sc:document` | No | `commands/document.md`: no launch step | None. |
| `/sc:explain` | No | `commands/explain.md`: its helper runs inside the session | None. |
| `/sc:git` | No | `commands/git.md`, `skills/sc-git-protocol/`: its scripts start no Claude | None. |
| `/sc:graph` | No | `commands/graph.md`, `skills/sc-graph-protocol/`: no launch step | None. |
| `/sc:handoff` | No | `commands/handoff.md`, `skills/sc-handoff-protocol/`: the programs it runs start no Claude | None. |
| `/sc:help` | No | `commands/help.md`: no launch step | None. |
| `/sc:impact` | No | `commands/impact.md`, `skills/sc-impact-protocol/`: no launch step | None. |
| `/sc:init-lite` | No | `commands/init-lite.md`, `skills/sc-init-lite-protocol/`: the program it runs starts no Claude | None. |
| `/sc:iteration-clickup` | No | `commands/iteration-clickup.md`, `skills/sc-iteration-clickup-protocol/`: its scripts start no Claude | None. |
| `/sc:iteration-plan` | No | `commands/iteration-plan.md`, `skills/sc-iteration-plan-protocol/`: starts nothing itself; its approved GitHub write can lead the issue watcher to start an agent later | None. Workers are told not to run it. |
| `/sc:pm` | No | `commands/pm.md`, `skills/sc-pm-protocol/`: its delegation runs inside the session | None. |
| `/sc:post-release` | No | `commands/post-release.md`, `skills/sc-post-release-protocol/`: its helpers and scripts start no Claude | None. |
| `/sc:pr-submit` | No | `commands/pr-submit.md`, `skills/sc-pr-submit-protocol/`: no launch step of its own; the target repository's checks were not surveyed | None. |
| `/sc:release` | No | `commands/release.md`, `skills/sc-release-protocol/`: its scripts start no Claude | None. |
| `/sc:release-prep` | No | `commands/release-prep.md`, `skills/sc-release-prep-protocol/`: its scripts start no Claude | None. |
| `/sc:release-split` | No | `commands/release-split.md`, `skills/sc-release-split-protocol/`: its calls run inside the session | None. |
| `/sc:research` | No | `commands/research.md`: no launch step | None. |
| `/sc:spec-panel` | No | `commands/spec-panel.md`: no launch step; the review programs its prompt file names start no Claude | None. |
| `/sc:spec-panel-stoprule` | No | `commands/spec-panel-stoprule.md`, `skills/sc-spec-panel-stoprule-protocol/`: its helpers run inside the session | None. |
| `/sc:swarm-wizard` | No | `commands/swarm-wizard.md`, `skills/sc-swarm-wizard-protocol/`: `swarm run` reaches models over HTTP | None. |
| `/sc:sweep` | No | `commands/sweep.md`, `skills/sc-sweep-protocol/`: the program it runs starts no Claude | None. |
| `/sc:task` | No | `commands/task.md`, `skills/sc-task-protocol/`: its helper runs inside the session | None. |
| `/sc:test` | No | `commands/test.md`: no launch step of its own; the project's tests were not surveyed | None. |
| `/sc:troubleshoot` | No | `commands/troubleshoot.md`, `skills/sc-troubleshoot-protocol/`: its helpers run inside the session | None. |
| `/sc:validate-tests` | No | `commands/validate-tests.md`, `skills/sc-validate-tests-protocol/`: no launch step | None. |
| `/sc:workflow` | No | `commands/workflow.md`, `skills/sc-workflow-protocol/`: no launch step | Done here: its template and gate route a launch through the coordinator. |
| `/sc:worktrees` | No | `commands/worktrees.md`: its cleanup script starts no agent | None. |
| `confidence-check` | No | `skills/confidence-check/`: its script starts no Claude | None. |
| `sc-bare-review` | No | `skills/sc-bare-review/`: `swarm run` reaches models over HTTP | None. |
| `sc-crash-recovery` | No | `skills/sc-crash-recovery/`: its scripts start no Claude | None. |

### Commands and programs behind the surfaces

| Surface | Starts Claude | Evidence | Route or change |
|---|---|---|---|
| `superclaude reflect run` | Yes, live | `src/superclaude/cli/reflect/runner.py:669`, `src/superclaude/cli/reflect/ensemble.py:612` | Person route. |
| `superclaude review decide eval` (`calibrate`, `run`, `judge`) | Yes, live | `src/superclaude/cli/review/decide/eval/runner.py:352`, `src/superclaude/cli/review/decide/eval/runner_env.py:132` | `review-eval` launch request. |
| `superclaude review decide eval case-audit` | Yes, live | `src/superclaude/cli/review/decide/eval/case_audit.py:473` | Person route: not one of the `review-eval` subcommands. |
| `superclaude review handoff eval` | Yes, live | `src/superclaude/cli/review/handoff/eval/runner.py:143` | Person route. |
| `superclaude review grader-eval` (`preflight`, `run`) | Yes, live | `src/superclaude/cli/review/grader_eval/runner.py:370` | `review-eval` launch request. |
| `superclaude review caller-eval` (`run`, and `score` without `--replies`) | Yes, live | `src/superclaude/cli/review/caller_eval/run.py:415`, `src/superclaude/cli/review/caller_eval/score.py:68` | Person route: not one of the `review-eval` commands. |
| Pipeline execution (`src/superclaude/cli/pipeline/process.py`) | Shared process builder, not a command | `src/superclaude/cli/pipeline/process.py:218` | Follows the command that uses it. |
| `src/superclaude/cli/eval/claude_process.py` | Builds the process; not reached today | `src/superclaude/cli/eval/claude_process.py:294` | None now; see `/sc:cli-eval`. |
| `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py` | Yes, live | `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:713` | Person route. |
| Issue watcher (`superclaude issue-watch`) | Yes, run by the host | `src/superclaude/cli/issue_watch/launch.py:245` | None: it is not a worker. |
| MCP server installer | `claude mcp` settings commands, no session | `src/superclaude/cli/install_mcp.py:789` | None. |
| `tests/paid` suite | Yes, live, behind two switches | `tests/paid/harness.py:1` | Person route. |
| `ic` launcher (`src/superclaude/scripts/ic`, installed as the `ic` command) | Yes, the script starts Claude | `src/superclaude/scripts/ic:128`, `src/superclaude/scripts/ic:130`, `src/superclaude/cli/ic.py:15` | A person runs it. **Follow-up:** the script does not refuse a worker, and the launch guard has no rule for the name `ic`, so only WC-24 stops a worker. |

The launch guard does not refuse the `superclaude` wrapper commands above, so for them only the
written rule WC-24 stops a worker. **Follow-up:** decide whether the guard should refuse them.

## Files that match a launcher pattern but start nothing

| File | Why it matches |
|---|---|
| `src/superclaude/agents/reflect-reviewer.md` | Text about the runner's process class. |
| `src/superclaude/cli/eval/__init__.py` | Exports names only. |
| `src/superclaude/cli/eval/commands.py` | Runs `claude --version` for `eval doctor`; `eval run` has no executor. |
| `src/superclaude/cli/eval/runner.py` | Comments naming the adapter; no executor is connected. |
| `src/superclaude/cli/pipeline/__init__.py` | Exports names only. |
| `src/superclaude/cli/reflect/_diversity.py` | A table of model-name prefixes and vendors. |
| `src/superclaude/cli/reflect/config.py` | Text about the process class; its one subprocess runs git. |
| `src/superclaude/cli/reflect/models.py` | Text about the process class. |
| `src/superclaude/cli/review/decide/eval/freeze.py` | Runs `claude --version` to record the version. |
| `src/superclaude/cli/review/handoff/roles.py` | A model-name prefix check. |
| `src/superclaude/cli/swarm/models.py` | A list of allowed values. |
| `src/superclaude/commands/reflect.md` | Text about the runner. |
| `src/superclaude/core/CLAUDE.md` | Rules on how a person or orchestrator launches sessions. |
| `src/superclaude/core/HOW-WE-WORK.md` | The same rules in the routing guide. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Rules text. |
| `src/superclaude/skills/ccsession-tag/README.md` | Documentation. |
| `src/superclaude/skills/ccsession-tag/models.py` | A model-name prefix check. |
| `src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py` | A list of names to leave out. |
| `src/superclaude/skills/sc-reflect-protocol/SKILL.md` | Text about the runner. |
| `src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md` | Explains the release testing script. |
