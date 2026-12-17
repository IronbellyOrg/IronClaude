# IronClaude history, January to June 2026 (lane 1 findings)

- **Lane:** 1 of 5 (IronClaude, first half)
- **Period:** 2026-01-01 to 2026-06-30
- **Date written:** 2026-12-08 (UTC)
- **Codegraph:** index_state=fresh, checked_at=2026-12-08T19:11:35Z; degraded: none. Codegraph shows today's files only, so every dated claim below comes from `git` history and GitHub, not from the graph.

### Sources used

- Local clone `/home/coder/workspaces/IronClaude`, read with `git -C ...` against `origin/master` and `origin/integration` (both current on 2026-12-08). The clone holds the upstream SuperClaude history back to the first commit on 2025-07-14.
- GitHub, read with `gh ... --repo IronbellyOrg/IronClaude` only: the merged pull request list for January to June (numbers 1 to 206); pull request bodies for 1, 3 to 12, 23, 28, 32, 37, 40, 41, 50, 83, 99 and 216; commit lists or titles for the others cited; number, state and merge time for all 66 cited pull request numbers and 2 issues (checked one by one); a direct lookup of the 14 numbers from 1 to 206 that are not merged pull requests of the period; and issues 2, 60 and 201 in full (issues 29 and 143 were listed and not opened). The upstream repository was not contacted.
- Planning records kept in the repository itself: `.roadmaps/` and `.dev/releases/` (each release folder holds a generated `roadmap.md`, a spec, a tasklist and execution logs), `docs/mistakes/`, `docs/memory/`. Of roughly 50 release folders from this period, the folders for v1.05, v1.7, v2.05, v2.25, v3.0 and the v3.7 turnledger release were opened; the rest were dated by file-add and not read.

### What this file establishes

1. What the framework looked like at the start of January 2026, split into what came from upstream and what Ironbelly had added.
2. What changed in each month from January to June, with dates and links.
3. The turning points, the failures, and a milestone table an engineer can check from the links.
4. Commit and merged pull request counts per month, with the commands used.

### How to read the dates

Three kinds of date appear, and they are not the same thing:

- **Author date**: when someone wrote a change.
- **Merge date**: when it landed on the main line. Several February and March pull requests were merged in bursts, so the merge date can be days or weeks after the work.
- **"First appeared" date**: the day a file first shows up on the main line, found with `git log --diff-filter=A`. This is the closest the repository comes to "planned on".

Where only the merge date is known, the table says "merged". Nothing in this file is marked "adopted" unless a source shows it was used on real work.

## 2. January baseline

The baseline is the tree as of commit `ad6b2e998` (2026-01-18, the last upstream commit before the first Ironbelly merge).

### Inherited from upstream SuperClaude (version 4.2.0)

The upstream project started on 2025-07-14 ("Initial commit: SuperClaude v3 Beta clean architecture") and had 339 commits on the main line by 2026-01-18 (`git rev-list --count ad6b2e998`). What it gave a person:

- **30 slash commands**, each a Markdown file that tells a Claude Code session how to do one kind of work: `analyze`, `brainstorm`, `business-panel`, `cleanup`, `design`, `document`, `estimate`, `explain`, `implement`, `improve`, `index-repo`, `load`, `pm`, `recommend`, `reflect`, `research`, `save`, `spawn`, `spec-panel`, `task`, `test`, `troubleshoot`, `workflow`, `select-tool`, `agent`, `build`, `git`, `help`, `index`, `sc`. Source: `git ls-tree 310136c16 -- src/superclaude/commands/`.
- **20 agent definitions**: single-purpose helpers such as `system-architect`, `security-engineer`, `quality-engineer`, `root-cause-analyst`, `deep-research-agent`, `self-review`. Source: `git ls-tree 310136c16 -- src/superclaude/agents/`.
- **Seven "modes"** (short instruction files loaded on demand) for brainstorming, business panel, deep research, introspection, orchestration, task management and token efficiency. Source: `git ls-tree 310136c16:src/superclaude/modes/`.
- **One skill only**: `confidence-check`. Skills are packages that hold a longer procedure plus scripts; upstream had not built more.
- **An installer** with six commands: `install`, `mcp`, `update`, `install-skill`, `doctor`, `version`. The `mcp` command could register six helper servers: sequential-thinking, context7, playwright, serena, morphllm-fast-apply and tavily. Source: `git show 310136c16:src/superclaude/cli/main.py` and `install_mcp.py`.
- **A three-step discipline in prose**: check confidence before starting, check yourself after, learn from errors (the `pm_agent` Python module and the pytest plugin). These were prompts and a test plugin, not a tool that watched a session.
- **One hook**: a session-start script. Source: `git show 310136c16:src/superclaude/hooks/hooks.json`.

What the inherited "debate" and "review" commands were:

- `/sc:spec-panel`: a prompt that asks one session to act as a panel of named experts and review a specification in discussion, critique or Socratic mode. One session, role-played experts. Source: `git show 310136c16:src/superclaude/commands/spec-panel.md`.
- `/sc:reflect`: "Task reflection and validation using Serena MCP analysis capabilities", with `--type task|session|completion`. It was a prompt for the same session to look back at its own work. Source: `git show 310136c16:src/superclaude/commands/reflect.md`.
- `/sc:spawn`: a prompt for "meta-system task orchestration" that tells the session to decompose, orchestrate and monitor, with no runner behind it. Source: `git show 310136c16:src/superclaude/commands/spawn.md`.

Measured negatives, from a search of the commands, core files, agents and modes at that commit (`git grep -c -i <term> 310136c16 -- src/superclaude/{commands,core,agents,modes}`):

| Term | Mentions | Meaning |
|---|---|---|
| `worktree` | 0 | No rule about working in parallel copies of the repository |
| `swarm` | 0 | No multi-worker pattern |
| `orchestrat` (any form) | 43 | "Orchestration" existed as a word for tool choice inside one session, not for coordinating several sessions |
| `Auggie` | 0 | No codebase retrieval helper |
| `codegraph` | 0 | No code graph |
| `Serena` (any case) | 65 | Serena was named often, as a symbol-editing helper |
| `reflect` | 32 | The word was in use, as a self-review prompt |

A later check confirms two of those negatives for the whole half-year: the first commit in which `codegraph` appears anywhere under `src/superclaude`, `.claude` or `.roadmaps` is dated 2026-10-30, and `codebase-memory` first appears 2026-10-20. Neither belongs to January to June.

### What Ironbelly had added by the start of January 2026

Nothing. The first commit by an Ironbelly author is `9a38d894a` on 2026-01-27 ("Initial commit with IRonbelly Improvements"), merged the same day as pull request 1. Before that date every author on the main line is an upstream contributor. The fork's own numbering starts at that pull request.

So "what Ironbelly had added by the start of January" is: a copy of upstream 4.2.0, plus work in progress that was not yet in the repository. The first commit shows what that work in progress was:

- A `.roadmaps/` folder with planning packages for releases `v1.0-mcp-installer`, `v1.1-task-unified`, `v1.2-analyze-auggie`, `v1.3-task-unified-accountability` and `v1.4-roadmap-gen`. Their generation dates run from 2026-01-21 to 2026-01-26. Source: `git show 9a38d894a:.roadmaps/v1.4-roadmap-gen/roadmap.md` (Generated 2026-01-26) and `git show 9a38d894a:.roadmaps/v1.0-mcp-installer/roadmap.md`.
- Three skills under `.claude/skills/`: `sc-roadmap` (turn a specification into a release roadmap), `sc-task-unified` (one task command that sorts work into strict, standard, light and exempt tiers), and `sc-validate-tests` (a way to test that tier sorting). Source: `git show 9a38d894a --stat`.

The size of that first commit is a fact worth keeping: 104 files and 54,705 lines added, of which 3 skill files and 101 planning documents.

### What a person could do with it in January

- Type a slash command and get a longer, more structured prompt for planning, designing, reviewing a specification, debugging or implementing.
- Ask a session to split a large job into sub-tasks and hand them to helper agents inside that same session (`/sc:spawn`), while watching one terminal.
- Install helper servers one at a time by name.

What a person could not do in January: run a tasklist phase by phase without driving it (the first script for that appears in March), or get a plan checked by anything other than the session that wrote it.

### What a person still did by hand

Evidence for each item is given with it.

1. **Write the plan, the tasklist and the execution prompt by hand, or paste them between sessions.** The first Ironbelly commit is exactly that: plans written in one session and saved as files. Issue 2 (written 2026-01-28, the day after the first merge) says the owner had to interrupt the agent and re-specify: "Use Serena and /sc:analyze to determine how much of the tasklist functionality (if any) was implemented before I interrupted the agent." Source: https://github.com/IronbellyOrg/IronClaude/issues/2
2. **Review the work between steps, and ask for the review.** The same issue says the roadmap "is missing 2 types of milestones devoted to reviewing the work done in the previous Milestone", one at code level and one for "consistency against the paradigms and coding standards established within the larger codebase". In January, review was a step a person had to insist on.
3. **Check that review findings were real.** The issue asks that review findings "be validated and verified through adversarial debate, implementing a steelman strategy". That was a request, not a feature.
4. **Merge, and open the pull request, with no tool's help.** No command in the repository opened, watched or repaired a pull request in this period before June (the `/sc:pr-submit` monitor is 2026-06-12). The pull request record shows the work was thin: of the first twelve pull requests (January to early March), most bodies are an untouched template (for example [pull request 4](https://github.com/IronbellyOrg/IronClaude/pull/4), merged 2026-02-13, has an empty Japanese template) or a single character ([pull request 7](https://github.com/IronbellyOrg/IronClaude/pull/7), body "q"). Who merged each one and from where is not recorded in the sources read.
5. **Keep the release history tidy by hand.** Release folders were moved between `current/`, `complete/` and `backlog/` in ordinary commits (for example 2026-02-25, "Massive Archive Cleanup (244 deleted files, ~80K lines removed)").
6. **Carry the always-loaded instruction weight.** The files a session loaded on every start came to 105,641 bytes, about 26,410 tokens, across eight files, with a further 37,274 bytes loaded on demand. Source: `git show f3ba7c21c:.roadmaps/v1.05-MemoryOpt/token-measurements.md`, measured 2026-02-13.

One more January fact: the last upstream release, version 4.2.0 (`1bd92c91f`), landed on 2026-01-18. After that, exactly two more commits by upstream contributors reached the fork's main line, each through a merge of upstream's master branch: `55c658c77` (a fix to the MCP gateway installer, upstream pull request 525) in `0ceb29553` on 2026-02-13, and `b061b2f7b` (a pull-sync workflow fix, upstream pull request 530) in `1e8c6e162` on 2026-03-06. Source: `git log <merge>^1..<merge>^2` for each merge. So 2026-03-06 is the last day an upstream-authored change reached this repository in this period. From March onward the authors are Ironbelly staff (`RyanW`, `Ironbelly`, `Ironbelly Ryan`, `Alireza`, `clayphi`, all with ironbelly.com addresses), plus two commits authored as "Claude" and one by a GitHub Actions bot.

## 3. Month by month

Counts per month are in section 9. January was quiet (9 commits, 1 merged pull request). February picked up (37 commits, 3 merged). March was the first heavy month (83 commits, 15 merged, several of them very large).

### January 2026 (9 commits, 1 merged pull request)

- **2026-01-18**: the last upstream release, version 4.2.0 (`1bd92c91f`). On the same day a change (`e61aaba77`) added "explicit boundaries and handoff instructions" to 14 command files and the command reference page. This is the last time upstream work is the main source of change.
- **2026-01-21 to 2026-01-26**: planning packages for five releases are written in sessions and saved under `.roadmaps/` (`v1.0-mcp-installer` generated 2026-01-21, `v1.4-roadmap-gen` generated 2026-01-26). Source: the `Generated:` lines in those roadmap files at commit `9a38d894a`.
- **2026-01-27**: first Ironbelly merge, [pull request 1](https://github.com/IronbellyOrg/IronClaude/pull/1) ("Progress with 1.4 - Roadmap Generator", body text). It adds 104 files, 54,705 lines: three skills (`sc:roadmap`, `sc:task-unified`, `sc:validate-tests`) and 101 planning documents.
- **2026-01-28**: [issue 2](https://github.com/IronbellyOrg/IronClaude/issues/2) ("v1.4 Feedback") is filed. It is the owner's own list of what was wrong with the first attempt, and it sets the agenda for the next five months. In substance: plans need review milestones; review findings need to be checked by adversarial debate; the roadmap generator must stop also writing tasklists; the work should be a proper command, not one large skill file.

What January shows about the way of working: the first Ironbelly change was a **plan generator**. The first thing built was a tool that writes release plans from a specification. The feedback the next day shows the limit: the plan had no built-in review, and the agent had run further than the person wanted before being stopped.

### February 2026 (37 commits, 3 merged pull requests)

- **2026-02-01**: [pull request 3](https://github.com/IronbellyOrg/IronClaude/pull/3) adds the `review-translation` command for localization quality checks (two files). The same day, a "monolithic roadmap skill" is committed (`034477824`), so the roadmap skill was rewritten once already.
- **2026-02-13**: [pull request 4](https://github.com/IronbellyOrg/IronClaude/pull/4) ("v1.05 memory opt"). Always-loaded instruction files were cut from 163,324 bytes to 80,827 bytes, a 50.5% reduction (about 40,831 to 20,206 tokens). The last step merged three small mode files into one and removed nine file references from `CLAUDE.md`. Source: commit `430948a6` ("M5 satellite merging — 50.5% context reduction achieved"). The same day the fork pulled in two upstream fixes (`0ceb29553`).
- **2026-02-19**: the component sync mechanism is added (`4ba7a8906`, "add install pipeline for agents/skills + component sync mechanism"), which lets skills live in one place and be copied into `.claude/`. The `/sc:cleanup-audit` skill is added the same day (`8cc65e931`).
- **2026-02-20**: the adversarial debate specification is written (`SC-ADVERSARIAL-SPEC.md`, dated 2026-02-20). It is the direct answer to issue 2.
- **2026-02-21**: [pull request 5](https://github.com/IronbellyOrg/IronClaude/pull/5) ("Feature/1.7 adversarialdebate") merges: 393 files, +38,928 and -55,016 lines. It adds `/sc:adversarial`, a pipeline that takes 2 to 10 documents, finds where they disagree, runs a debate between advocates, scores them, picks the strongest as a base and merges the best of the rest into it. It is described in its own roadmap as "foundational infrastructure" that other commands can call.
- **2026-02-21 to 2026-02-25**: rapid succession. `sc:roadmap` is renamed from `sc-roadmap` (2026-02-20, `da97aa103`), rewritten as v2 (first appeared 2026-02-22), then v3 (2026-02-25). The planning loop is being used to plan itself.
- **2026-02-25**: the tier sorting of `sc:task-unified` is tested on both Haiku and Sonnet: "8/8 passed. 100% pass rate across both models" (commit `59fe1a990`). This is an early example of checking a prompt's behaviour with a fixed test set, on more than one model.
- **2026-02-25**: `.dev/releases/execute-sprint.sh` is in use (first appeared on the main line 2026-03-02). See section 5.

What February shows: two constraints were named and attacked in the same month. One was **weight** (too much instruction text loaded on every start). The other was **trust** (generated plans contained wrong statements, and helpers agreed too readily). The adversarial specification states the second in one sentence: "To verify and validate the accuracy and validity of any statement in generated artifacts, weeding out hallucinations and sycophantic agreement through structured adversarial pressure." Source: `git show c5642f78c:.dev/releases/current/v1.7-adversarial/SC-ADVERSARIAL-SPEC.md`.

### March 2026 (83 commits, 15 merged pull requests)

March is the month the work changed from "prompts" to "programs". Almost every release is about turning a skill (a long Markdown procedure) into a Python command with gates.

| First appeared | Release | What it is |
|---|---|---|
| 2026-03-02 | v2.03 CLI Sprint diag | Diagnosis of the sprint runner |
| 2026-03-02 | v2.05 sprint CLI specification | Design for `superclaude sprint` (see below) |
| 2026-03-05 | v2.06 RoadmapCLI, v2.07 tasklist-v1, v2.08 adversarial-v2, v2.09 spec-panel-v2, v2.10 roadmap-v4 | Five releases planned in one day |
| 2026-03-06 | v2.13 CLIRunner PipelineUnification, [pull request 8](https://github.com/IronbellyOrg/IronClaude/pull/8) | 1,112 files, +141,669 lines: one pipeline substrate shared by roadmap, sprint and audit |
| 2026-03-07 | v2.17 roadmap-reliability, v2.18 roadmap-validate | Checks that a roadmap is faithful to its specification |
| 2026-03-09 | v2.20 WorkflowEvolution, [pull request 11](https://github.com/IronbellyOrg/IronClaude/pull/11) | Sprint outputs for six phases, with sign-off and checkpoint evidence |
| 2026-03-10 | v2.22 RoadmapRemediate, [pull request 12](https://github.com/IronbellyOrg/IronClaude/pull/12) | "remediation and certify gates" |
| 2026-03-08 to 03-16 | v2.18 cli-portify-v2, v2.23 to v2.25.7 | "cli-portify": moving skills into the command-line tool, four tries (v2, v3, v4, v5) |
| 2026-03-15 to 03-21 | v2.26 roadmap-v5, v3.0, v3.05, v3.1, v3.2 | Gates: checking that a roadmap is faithful to its specification, and checking that the pieces connect |
| 2026-03-23 | v3.7 turnledger-integration, [pull request 19](https://github.com/IronbellyOrg/IronClaude/pull/19) | Checks that a token-budget ledger (the "TurnLedger") is wired into the roadmap and sprint paths, plus a fidelity checker; see section 8, item 7 |
| 2026-03-29 | v3.8 CliPatch, [pull request 20](https://github.com/IronbellyOrg/IronClaude/pull/20) | Fixes and a documentation reorganisation |

Source for the "first appeared" column: first commit on `origin/master` that adds the release folder's `roadmap.md` under `.dev/releases/` (script in section 9). Release names are the repository's own; "v3.1 Anti-instincts" is kept as a name only, because its content is not established by the sources read.

One housekeeping event in the same week matters for anyone reading this history later: on 2026-03-23 the fork deleted upstream's `CHANGELOG.md`, `CONTRIBUTING.md` and `install.sh`, the translated user guides and a set of legacy documents (commit `4e5e3759b`). They were replaced from 2026-05-13. There is therefore no changelog covering February to mid-May.

Dated highlights:

- **2026-02-25 (spec) to 2026-03-02 (first code)**: the sprint runner. The specification says it "Replaces: `.dev/releases/execute-sprint.sh`". It defines `superclaude sprint` with `run`, `attach`, `status`, `logs` and `kill`, a tmux session per phase, a dashboard, a monitor thread and desktop notifications. Source: `git show 1e8c6e162:.dev/releases/complete/v2.05-sprint-cli-specification/sprint-cli-specification.md`. The first 13 runner files appear on the main line on 2026-03-02 in commit `8e23032ee` (part of [pull request 6](https://github.com/IronbellyOrg/IronClaude/pull/6), merged 2026-03-03): `git log --diff-filter=A -- src/superclaude/cli/sprint/*.py`. The shell script it replaced was deleted on 2026-03-14 (`2206cd7c3`). So design to first code took about five days.
- **2026-03-06**: Auggie (the codebase retrieval helper) is wired into `/sc:brainstorm` for "automatic codebase awareness" (`fa4016aa3`), and `/sc:tasklist` gets mandatory plan validation after generation (`9e63d47c5`, "stages 7-10").
- **2026-03-08**: a new roadmap validation pipeline (v2.19, `2a6ff8dc0`), the first of several "is the plan faithful to the spec?" checks.
- **2026-03-14 and 2026-03-15 (author dates; both merged 2026-03-16 in [pull request 15](https://github.com/IronbellyOrg/IronClaude/pull/15))**: a failure. Commit `2c6e59b73` (2026-03-15): "v2.25 - Partially finished, errored out at Phase 3 - Prompted a deep analysis a refactoring of 2.2". The runner stopped part way through its own release. A commit dated one day earlier, `2206cd7c3` (2026-03-14), says the plan is "Ripping out half finished cli-portify runner implementation to try again". The two dates are given as recorded; a commit's date does not show when the decision was made, so this file does not claim which came first.
- **2026-03-18**: the release-split skill is built "to split up releases into smaller chunks if value is deemed" (`6c8482649`). The releases were too big to finish reliably, so a tool was made to make them smaller.
- **2026-03-19**: [pull request 17](https://github.com/IronbellyOrg/IronClaude/pull/17) (v3.0, titled "unified audit gating: wiring integrity, convergence engine, eval suite"; the original title uses a long dash). Its plan was produced by a two-model debate (see section 5). This is also the first commit in the framework that mentions worktrees, and it mentions them as a rejected idea (see section 6).

What March shows: the way of working gained a **runner**. Before, a person drove each step. From 2026-03-02, a program could read a tasklist, start a fresh session for each phase, watch it and record the result. The cost was a month of failures while the runner was made reliable, and the runner's own release failed part way (v2.25, "Prompt is too long"). The reaction to that failure was to split releases smaller and to add gates.

### April 2026 (73 commits, 7 merged pull requests)

April had two threads and one new pair of hands. Alireza (an Ironbelly address) made his first commits on 2026-04-13. clayphi (also an Ironbelly address) made his first on 2026-03-25 (`5f08296a2`: agents, new skills for PRD, task, TDD and tech research) and continued on 2026-04-02 with a `--prd-file` input for the roadmap and tasklist pipelines (`a9cf7ee3e`).

Thread one: make the runner survive its own mistakes (release v3.7 "task-unified-v2").

- **2026-04-02**: planning documents for v3.7 are merged ([pull request 21](https://github.com/IronbellyOrg/IronClaude/pull/21), "Updating with 3.7 planning docs").
- **2026-04-22**: four waves of work in one day. Wave 1 makes the prompt tell the agent to write a checkpoint report at the end of each phase, and logs a warning when one is missing (warning only, it "does not alter phase status"). Wave 2 makes a missing checkpoint fail the phase. Wave 3 adds a checkpoint manifest, a `verify-checkpoints` command, and auto-recovery that rebuilds a missing report from evidence files. Wave 4 turns the runner's two-pane display into three panes: dashboard, a plain-language summary of each phase, and the raw output. Source: commits `183f8f8d4`, `2a60667eb`, `965213ba9`, `08addac8c`. The commit for wave 3 names the design: "prevention (W1) / detection (W2) / remediation (W3)".
- **2026-04-23**: three names for the same thing (`/sc:task`, `task-unified`, and a protocol skill) collapse into one, `/sc:task`. Source: commit `de04670a8`, "Resolves the three-layer naming collision".
- **2026-04-30**: merged as [pull request 28](https://github.com/IronbellyOrg/IronClaude/pull/28) (116 files, +10,413 and -1,112).

Thread two: move the long skills for writing a product requirements document (PRD) and for test-driven work (TDD) into smaller pieces and into the command-line tool.

- **2026-04-03**: the TDD skill file loses most of its bulk to a `refs/` folder loaded only when needed (`f787fef94`: `tdd/SKILL.md` loses 990 lines and gains 41; 1,763 lines are added across reference files for TDD and PRD). This applies the February "on-demand loading" idea to skills.
- **2026-04-13**: the PRD skill is modularised and moved to the command line (`09e2ccc0d`). The same day, one attempt at the TDD refactor is archived with the words "archiving this as it is a deadend" (`8943f82ce`), a release called v3.66.
- **2026-04-16 to 2026-04-21**: [pull request 23](https://github.com/IronbellyOrg/IronClaude/pull/23) (`/sc:recommend` v2), [pull request 25](https://github.com/IronbellyOrg/IronClaude/pull/25) and [pull request 26](https://github.com/IronbellyOrg/IronClaude/pull/26) (TDD and spec merge with compression), [pull request 24](https://github.com/IronbellyOrg/IronClaude/pull/24) (PRD skill).
- **2026-04-30**: Auggie, the codebase retrieval helper, can be installed from `superclaude install` ([pull request 27](https://github.com/IronbellyOrg/IronClaude/pull/27), commits `8291dafac` and `208a5ba68`), and the Tavily search helper's installation is fixed.

A count worth noting for April: a keyword search of the 61 commit messages that month finds none that reports a test or evaluation result (the count is in section 9). The release folders from April do hold per-phase result files, so evidence was being recorded, but in the release folders and not in the commit text. Whether that is why the commit messages are silent is an inference, not something a source states.

### May 2026 (111 commits, 76 merged pull requests)

May is the turning point of the half-year. It is also the month the merging method changed: from mid-May nearly every pull request is squash-merged, so a pull request no longer leaves a merge commit and one month can hold 76 merged pull requests but only 111 commits. The month has four distinct movements.

**1. The session starts protecting itself against its own stale memory (2026-05-13).**

- [Pull request 32](https://github.com/IronbellyOrg/IronClaude/pull/32), "ship v1 context freshness hooks". Seven hook scripts now run on session start, on each prompt, before each edit, after each read, and when a helper agent starts and stops. The purpose, in the commit's words: to stop agents "citing file:line numbers, IPs, hostnames, or other source-tied facts from working memory after the underlying file has been modified". The edit gate blocks an edit to a file not read in the last 30 minutes. Source: commit `d90bed680`.
- This is a change from rules written in prose to a rule a program enforces. Before it, "re-read before you cite" was advice. After it, a stale edit is refused.
- The commit also records what did not work: a planned file-changed watcher "silently watched nothing", because the hook matcher accepts only literal file names. It was removed and left as a "v1.5 starting point".
- By 2026-06-30 the hooks file registered 16 hook commands (`git show 156f28292:src/superclaude/hooks/hooks.json`), up from one in January.

**2. Debugging and self-review become tiered procedures with independent checkers (2026-05-21 and 2026-05-27).**

- **2026-05-21**: [pull request 70](https://github.com/IronbellyOrg/IronClaude/pull/70) rebuilds `/sc:troubleshoot` as a tiered procedure: a fast first look, then parallel hypotheses with an adversarial debate, then a fix plan. It adds two helper agents. One, `evidence-validator`, re-reads every cited file and line in a report and drops the ones that do not hold. The other, `confidence-calibrator`, grades a hypothesis without seeing how it was formed. The commit reports a before-and-after result: on 6 test cases, including one real bug, "100% pass with new skill vs 89% with old command".
- **2026-05-27**: [pull request 95](https://github.com/IronbellyOrg/IronClaude/pull/95) rebuilds `/sc:reflect` the same way. The stated problem: a session reflecting on its own work cannot supply "heterogeneous reviewer ensemble" or "blind calibration". The new version sends the work to reviewers on different model classes and requires the evidence validator before any report is final. Its plan was itself produced by five parallel model-written variants, three debate rounds and a merge (the commit reports convergence of 0.941 over 51 points of difference).
- **2026-06-04**: these reflect checks are wired into the two plan-generating pipelines as gates before and after the work ([pull request 138](https://github.com/IronbellyOrg/IronClaude/pull/138)), with a `--no-reflect` escape hatch.

**3. Each new skill is tested in fixed rounds, and the result is written down (from mid-May).**

- **2026-05-20**: [pull request 64](https://github.com/IronbellyOrg/IronClaude/pull/64) adds `/sc:auggie-review`, a code review where Auggie does the deep retrieval and Claude checks the file and line references. The commit records "3 iterations", "6 runs, 100% pass" and a check that the skill does not fire on 7 ordinary phrases such as "review" and "PR".
- **2026-05-21**: the `cliEval` tool lands ([pull request 66](https://github.com/IronbellyOrg/IronClaude/pull/66)), a way to run a skill against a fixed set of cases and record the outcome.
- **2026-05-25**: [pull request 85](https://github.com/IronbellyOrg/IronClaude/pull/85) rebuilds `/sc:brainstorm` as a thin command plus a procedure with parallel proposals and adversarial merges. Two days later a follow-up ([pull request 100](https://github.com/IronbellyOrg/IronClaude/pull/100)) restores "iteration-2 baseline strengths" (where a requirement came from, concrete thresholds, and a check that the result fits what was asked). The rebuild had dropped things an earlier test round had proved valuable. The follow-up re-ran the fixed test set and reports the aggregate score going from 73.87% to 82.42% across 8 cases, with 6 of 8 improved. It also notes that one case, number 12, could not be run ("Unknown skill").
- The measured effect is in section 9: commit messages that report test evidence go from 6 matching lines in March and 0 in April to 94 in May.

**4. Housekeeping that changed where the source of truth lives.**

- **2026-05-27**: [pull request 101](https://github.com/IronbellyOrg/IronClaude/pull/101) stops tracking the `.claude/` folder in git (only `settings.json` stays). Skills now live in `src/superclaude/` and are copied across by `make sync-dev`. Source: commit `700f6c7cd`.
- **2026-05-17 to 2026-05-27**: CI repair. The main line's checks had been failing. On 2026-05-17, [pull request 37](https://github.com/IronbellyOrg/IronClaude/pull/37), [pull request 39](https://github.com/IronbellyOrg/IronClaude/pull/39) and [pull request 40](https://github.com/IronbellyOrg/IronClaude/pull/40) fix lint and broken tests. [Pull request 83](https://github.com/IronbellyOrg/IronClaude/pull/83) (2026-05-25) clears 441 lint errors "441 → 0". [Pull request 99](https://github.com/IronbellyOrg/IronClaude/pull/99) (2026-05-27) "restore[s] master CI", and says why it had been red (see section 6, item 8).
- **2026-05-28**: `9b5a7c969` "adding make sync-dev" (the first commit by the author name "Ryan wiancko").
- **2026-05-30**: a launcher script that picks a model alias (`74bf717dc`, pull request 105), and the default model in many places changes from Haiku to Sonnet (`70ef6486e`).

**The v3.9 tag (2026-05-18) needs care.** An annotated tag `v3.9` was created on 2026-05-18T16:04:01Z with the message "Task-Builder Convergence v3.9: GA Release" (the original uses a long dash; this file does not). Its message records measured pass gates (a token-cost ratio of 1.0515 against a ceiling of 1.10). But the tagged commit (`efaa33db9`) is the head of [pull request 50](https://github.com/IronbellyOrg/IronClaude/pull/50), which was closed without being merged on the same day. It is not on `master` or `integration`. There is no GitHub release for v3.9. So "tagged" is true and "promoted" is not shown. See section 8, item 1.

### June 2026 (90 commits, 90 merged pull requests)

June is different in shape from every earlier month: almost every change is one pull request, squash-merged, with a conventional title. The package version was last changed in this period on 2026-06-04, to 4.3.5 ([pull request 124](https://github.com/IronbellyOrg/IronClaude/pull/124)).

**The runner is used hard, and fails in ways that only real use shows.**

- **2026-06-02**: per-task rerun ([pull request 116](https://github.com/IronbellyOrg/IronClaude/pull/116), "v4.3.0 — granular per-task rerun").
- **2026-06-03**: [pull request 120](https://github.com/IronbellyOrg/IronClaude/pull/120) wires a "dead per-task execution path" that had never worked, adds typed handoff and bounded parallelism.
- **2026-06-04**: [pull request 124](https://github.com/IronbellyOrg/IronClaude/pull/124). Auto-resume becomes the default: an interrupted run finds where it stopped from an on-disk result file and continues.
- **2026-06-17 to 2026-06-19**: a cluster of crashes. [Pull request 181](https://github.com/IronbellyOrg/IronClaude/pull/181) (2026-06-17) adds diagnostics for a render-thread crash. [Pull request 183](https://github.com/IronbellyOrg/IronClaude/pull/183) (2026-06-18) handles an account running out mid-run: instead of waiting, the runner switches account or model and continues. [Pull request 184](https://github.com/IronbellyOrg/IronClaude/pull/184) (2026-06-18) adds a run lock because two runs on the same release folder "collided on shared state ... producing a SIGSEGV". [Pull request 187](https://github.com/IronbellyOrg/IronClaude/pull/187) (merged 2026-06-19) gives each phase its own turn budget.

**The pull request itself becomes a watched, repaired thing.**

- **2026-06-12**: [pull request 162](https://github.com/IronbellyOrg/IronClaude/pull/162) adds the `/sc:pr-submit` review auto-remediation monitor: after a pull request is opened, the session polls for the automated reviews, grades the findings, fixes them and pushes. Its own commit ends with "address 5 Augment review findings on PR #162": the first use of the monitor was on the pull request that built it.
- **2026-06-15**: the first version did not work as designed. [Pull request 174](https://github.com/IronbellyOrg/IronClaude/pull/174) states why: "a push does NOT auto-trigger an Augment re-review, so V1.0's optimistic loop never advanced". The automated reviewer does not look at a pull request again by itself after a fix is pushed, so the monitor waited for a review that never came. Version 1.1 makes it post a comment asking for a second review, notice when the reviewer declines a pull request as too large, and fall back to an in-session review at most once per pull request.
- **2026-06-17 to 2026-06-19**: the default level of autonomy was raised in steps while it was proved. [Pull request 177](https://github.com/IronbellyOrg/IronClaude/pull/177) sets the default monitor level to 1 (open the pull request and watch it, with a 600 second timeout). [Pull request 192](https://github.com/IronbellyOrg/IronClaude/pull/192) raises it to 2 (also fix findings locally). [Pull request 176](https://github.com/IronbellyOrg/IronClaude/pull/176) (2026-06-16) removes the hard-coded repository name so the monitor can run on any repository, while still refusing to push to a protected branch or to act on a pull request opened on the wrong repository.

**Review and reflection are hardened and made cheaper.**

- **2026-06-03**: [pull request 122](https://github.com/IronbellyOrg/IronClaude/pull/122) adopts eight low-complexity Serena features into the reflect procedure, from a research comparison.
- **2026-06-10**: [pull request 159](https://github.com/IronbellyOrg/IronClaude/pull/159) turns the reflect command from a check-only wrapper into a "bounded auto-fix engine". [Pull request 160](https://github.com/IronbellyOrg/IronClaude/pull/160) documents it.
- **2026-06-12**: [pull request 168](https://github.com/IronbellyOrg/IronClaude/pull/168) adds the `/sc:cli-eval` skill for running a suite of such cases, and [pull request 164](https://github.com/IronbellyOrg/IronClaude/pull/164) hardens how reflect extracts what it needs to check.
- **2026-06-25**: [pull request 203](https://github.com/IronbellyOrg/IronClaude/pull/203) "harden reviewer isolation", and [pull request 205](https://github.com/IronbellyOrg/IronClaude/pull/205) adds a gate that checks a cited sink is actually reachable.
- **2026-06-04**: [pull request 131](https://github.com/IronbellyOrg/IronClaude/pull/131) adds `sc-bare-review`, which sends work to two to four reviewers built on other companies' models (the design names DeepSeek, Qwen, Kimi and GLM), with each suspect finding checked before it is used. [Pull request 178](https://github.com/IronbellyOrg/IronClaude/pull/178) finishes the move on 2026-06-17.

**Many workers at once.**

- **2026-06-08**: [pull request 148](https://github.com/IronbellyOrg/IronClaude/pull/148) adds the multi-model swarm orchestrator (the title itself says "WIP draft"). [Pull request 152](https://github.com/IronbellyOrg/IronClaude/pull/152) lets each worker use a different model (2026-06-09).
- **2026-06-19**: [pull request 188](https://github.com/IronbellyOrg/IronClaude/pull/188) wires a live dashboard for the swarm, and [pull request 191](https://github.com/IronbellyOrg/IronClaude/pull/191) adds `/sc:swarm-wizard`, "a plain-language interactive wizard ... for non-experts". The commit reports a five-round skill test, "with-skill 100% pass".
- **2026-06-25**: [pull request 199](https://github.com/IronbellyOrg/IronClaude/pull/199) makes the second tier of reflect dispatch run headless through the swarm.

**Smaller signs of the direction.**

- **2026-06-03**: [pull request 123](https://github.com/IronbellyOrg/IronClaude/pull/123) adds the `ccsession-tag` skill for naming and keeping sessions (clayphi).
- **2026-06-18**: [pull request 186](https://github.com/IronbellyOrg/IronClaude/pull/186) adds the first worktree-location rule and a git standards document (title: "worktree-location rule, archive Reflect releases, add git-standards doc").
- **2026-06-25**: [pull request 202](https://github.com/IronbellyOrg/IronClaude/pull/202) pins the Tavily helper to one version to end "a 3-way version conflict", and adds tests after a reviewer found that an earlier test had passed without checking anything ("the vacuous-pass class the PR was already bitten by once").
- **2026-06-22**: [issue 201](https://github.com/IronbellyOrg/IronClaude/issues/201) is opened. It is the owner's own summary of where the half-year ended: "We have gotten to the point of good phase reflect gates, good QA task gates, the next step would be TDD driven release test-gates". It names the next constraint: there was no test-driven gate for a release as a whole.

What June shows: for the first time the tools were used enough to break in ways a plan had not predicted (crashes, exhausted accounts, colliding runs), and four such fixes were merged in three days (2026-06-17 to 2026-06-19). The pull request gained a monitor. And a person who was not an expert could, in principle, start a swarm through a wizard.

## 4. Turning points

Each turning point has four parts: what was holding work back, what changed and when, what that made possible, and how it set up the next change. The order is chronological.

### Turning point 1: the problem is named in public (2026-01-28, issue 2)

- **Previous constraint**: the first Ironbelly release was built with no review built in. The person had to watch, interrupt, and re-specify.
- **What changed**: [issue 2](https://github.com/IronbellyOrg/IronClaude/issues/2) was filed one day after the first merge. It lists what a plan must contain: review milestones at two levels, findings checked by adversarial debate with a "steelman strategy", and a separation between writing a plan and writing its tasklist.
- **What it made possible**: the next four months can be read as the working-through of that list. The debate tool (February) answers the "validate findings" item. The plan validators (March) answer the "consistency" item. The split of roadmap and tasklist (February to March, `sc:roadmap` and `sc:tasklist`) answers the third.
- **How it set up the next change**: it made "review" a required part of every release, which created the need for review that did not depend on a person asking for it.

### Turning point 2: always-loaded instructions are halved (2026-02-13, pull request 4)

- **Previous constraint**: 163,324 bytes of instruction files loaded on every start, about 40,831 tokens, before any work began. Source: `git show f3ba7c21c:.roadmaps/v1.05-MemoryOpt/token-measurements.md`.
- **What changed**: nine small mode files merged into one and nine references removed from `CLAUDE.md`; the result was 80,827 bytes, "50.5% reduction" (`430948a6`). The commit `155f0771c` describes the method: "YAML → inline configs, verbose → tables, cross-references".
- **What it made possible**: more room in each session for real work, and a measured baseline to defend. It also established the habit of measuring context weight before and after a change.
- **How it set up the next change**: the same "load only when needed" idea was applied to skills two months later, when the TDD skill was split into a short file plus a `refs/` folder (`f787fef94`, 2026-04-03).

### Turning point 3: plans are checked by a debate between models (2026-02-20 to 2026-03-02)

- **Previous constraint**: one session wrote a plan and the same session judged it. The adversarial specification's own words: the aim is "weeding out hallucinations and sycophantic agreement". Its risk assessment calls "sycophantic convergence" the top risk (score 6, medium-high), with the note that "LLMs exhibit sycophantic agreement, especially same-model debates".
- **What changed**: the specification on 2026-02-20, [pull request 5](https://github.com/IronbellyOrg/IronClaude/pull/5) on 2026-02-21 adding `/sc:adversarial`.
- **What it made possible**: a plan could be written several times by different models, argued over, scored and merged. The record survives in the repository. In the v3.0 release (2026-03-19) the base selection records two roadmaps, one by Opus and one by Haiku, scored 81 against 75 on six weighted criteria, with notes such as "Haiku conceded in Round 3 that 'task IDs are necessary for tooling'". Source: `git show c5a874e3a:.dev/releases/complete/v3.0_unified-audit-gating/adversarial/base-selection.md`.
- **How fast it spread**: measured by release folders on the main line that hold an `adversarial/` debate record, against all release folders first added in the same month (rule and command in section 9): February 1 of 10, March 30 of 37. The February one is `v2.02-Roadmap-v3`, first on the main line 2026-02-24, three days after the tool merged: the roadmap generator's own third version was planned through a debate. By March, four out of five release plans that reached the main line carry a debate record.
- **How it set up the next change (partly inferred)**: the release names of mid-March (v2.17 "roadmap-reliability", v2.19 "roadmap-validate", v3.05 "DeterministicFidelityGates", v3.2 "fidelity-refactor") show that attention moved from "which plan is best" to "is the plan true to its specification". That debate produced that shift is an inference from names and dates. The second effect is shown in commit messages: the same helper-agrees-too-readily problem and the same fix (different model classes plus an independent checker) were reused for troubleshoot (2026-05-21) and reflect (2026-05-27).

### Turning point 4: a program runs the tasklist instead of a person (2026-02-25 to 2026-03-02)

- **Previous constraint**: each phase of a tasklist was started by hand in a fresh session. A throwaway shell script, `.dev/releases/execute-sprint.sh`, did this: it read a tasklist index and ran each phase "in a fresh Claude Code session". Its own example runs the v2.02 release of 2026-02-25. It defaulted to `--dangerously-skip-permissions`.
- **What changed**: the `superclaude sprint` specification dated 2026-02-25 ("Replaces: `.dev/releases/execute-sprint.sh`"), and the first 13 runner files on the main line on 2026-03-02 (`8e23032ee`, part of [pull request 6](https://github.com/IronbellyOrg/IronClaude/pull/6)).
- **What it made possible**: a person could point at a tasklist, walk away, and come back to a log. The runner started a session per phase, showed a dashboard, and recorded a result per phase.
- **How it set up the next change**: it moved the failure from "person gets tired" to "runner breaks part way". That produced the next three turning points: release splitting and gates (March), checkpoints and recovery (April and June).

### Turning point 5: releases get smaller and get gates (2026-03-10 to 2026-03-21)

- **Previous constraint**: no way to certify that a finished release did what its specification asked, and no tool for making an over-large release smaller. The runner's own release, v2.25, "errored out at Phase 3" because one session grew too large (`2c6e59b73`, 2026-03-15; section 5, item 7).
- **What changed**: three things in twelve days, 2026-03-10 to 2026-03-21. Remediation and "certify" gates for the roadmap ([pull request 12](https://github.com/IronbellyOrg/IronClaude/pull/12), 2026-03-10). A release-split skill, built "to split up releases into smaller chunks if value is deemed" (`6c8482649`, author date 2026-03-18). And a static check that the pieces of the pipeline were actually connected ([pull request 17](https://github.com/IronbellyOrg/IronClaude/pull/17), 2026-03-19), whose plan describes three classes of defect it was built to catch: "unwired injectable callables, orphan modules, and broken dispatch registries".
- **A link that is inferred**: the release-split skill was built three days after the v2.25 stop. The sources do not say that the stop caused the split tool; the dates and the tool's purpose make it likely.
- **What it made possible**: a release could be certified against a specification before it was called done, and an unfinishable release could be turned into several smaller ones.
- **How it set up the next change**: the gates answered "is this release wired up?" but not "did the agent do what the phase asked?". That question produced the per-phase checkpoints of April.

### Turning point 6: each phase leaves a checkpoint that can be checked and rebuilt (2026-04-22, pull request 28)

- **Previous constraint**: a phase could end with no written proof of what was verified, and nothing noticed.
- **What changed**: four waves on 2026-04-22 by Alireza. A missing checkpoint first warns, then fails the phase; a manifest lists the expected checkpoints; `verify-checkpoints` checks them; missing ones are rebuilt from evidence files. The display gains a plain-language summary pane.
- **What it made possible**: the runner's output could be audited without reading the raw log, and a crashed run left a clean record of how far it got.
- **How it set up the next change**: that per-phase record is what auto-resume in June relies on. The 2026-06-04 commit says the interrupted phase "is detected from on-disk state (atomic phase-N-result.json as truth anchor)".

### Turning point 7: the session enforces its own rules (2026-05-13, pull request 32)

- **Previous constraint**: rules such as "re-read a file before citing a line" were prose. An agent could cite a line number or edit a file from memory after the file had changed, and nothing stopped it.
- **What changed**: seven hook scripts wired into Claude Code's own hook points (`d90bed680`). An edit to a file not read in the last 30 minutes is refused.
- **What it made possible**: a rule that holds without a person watching. The hooks file grew from 1 hook command in January to 16 by the end of June.
- **How it set up the next change**: once rules could be enforced by code, the next step was to enforce a review, which is what the reflect gates ([pull request 138](https://github.com/IronbellyOrg/IronClaude/pull/138)) and the pull request monitor (June) did.

### Turning point 8: review stops being the session grading itself (2026-05-21 to 2026-05-27)

- **Previous constraint**: `/sc:reflect` was "Task reflection and validation using Serena MCP analysis capabilities", a prompt for the same session to look at its own work (the January file). The May commit names the gap: "structural mechanisms single-model self-reflection cannot supply".
- **What changed**: troubleshoot v2 ([pull request 70](https://github.com/IronbellyOrg/IronClaude/pull/70)) and the reflect rebuild ([pull request 95](https://github.com/IronbellyOrg/IronClaude/pull/95)). Both add an evidence validator that re-reads every cited line and a grader that scores without seeing how the conclusion was reached. The reflect version sends work to reviewers on different model classes.
- **What it made possible**: a review whose verdict did not depend on the worker's own judgement, and reports with no unsupported file and line references.
- **How it set up the next change**: with a trusted review in place, it could be made a gate. On 2026-06-04 it was wired into both plan-generating pipelines before and after the work.

### Turning point 9: test results are written into the record (from 2026-05-20)

- **Previous constraint**: a commit message said what was done, and the evidence for it, if any, sat in a release folder. By a keyword count, no commit message in April reports a test result.
- **What changed**: with the Auggie review skill ([pull request 64](https://github.com/IronbellyOrg/IronClaude/pull/64), 2026-05-20), commits began to carry "iterations", pass counts and negative tests. The `cliEval` tool ([pull request 66](https://github.com/IronbellyOrg/IronClaude/pull/66)) gave the practice a home.
- **What it made possible**: a claim such as "100% pass with new skill vs 89% with old command" could be checked by re-running the cases. A rebuild that lost quality (brainstorm, 2026-05-27) was caught because an earlier round existed to compare against.
- **The measured effect**: commit messages with test evidence, 6 lines in March (68 commits), 0 in April (61 commits), 94 in May (102 commits). The count is by a keyword search on commit bodies (command in section 9), so it shows a change of habit, not a count of tests.
- **How it set up the next change**: the owner's June 22 issue says what was still missing at the end of this period: "TDD driven release test-gates". Skills were tested; a release as a whole was not.
- **A counterweight to keep in view**: this habit applied to the framework's own procedures, not yet to its own test suite. On 2026-05-17 the fork wrote down a rule that allowed the main line's existing failures to stay (section 6, item 8). Reporting test results in commits and having a green main line are two different things, and in this period only the first was true.

### Turning point 10: the pull request is watched and repaired after it is opened (2026-06-12, pull request 162)

- **Previous constraint**: after opening a pull request, a person read the automated reviews, decided which findings were real, fixed them and asked for another look.
- **What changed**: the `/sc:pr-submit` monitor. Its first version never advanced (the reviewer does not re-review after a push), fixed on 2026-06-15 by [pull request 174](https://github.com/IronbellyOrg/IronClaude/pull/174). The default level of autonomy was then raised in steps, to 1 on 2026-06-17 and 2 on 2026-06-19.
- **What it made possible**: the last hand-run step of a change, seeing it through review, could be handed to the session that opened it.
- **How it set up the next change**: it is the direct ancestor of today's `/sc:pr-submit --monitor 3`, which the project instructions now call "the mandatory way to open a PR". Lane 2 covers its later growth.

## 5. First examples of a different way of working

Dated examples, earliest first. Each is something a person did that they could not have done with the January framework.

1. **2026-01-28: a person writes down what is wrong with the plan they just got.** [Issue 2](https://github.com/IronbellyOrg/IronClaude/issues/2). Not a tool, but the first record of the loop that drives everything after it: build, get feedback, build the feedback into the tool.

2. **2026-02-25: a prompt is tested on two models with a fixed set of cases.** Commit `59fe1a990`: "8/8 passed. 100% pass rate across both models", with a table of four cases for Haiku and four for Sonnet. The tier sorting of the task command is checked, not assumed.

3. **Late February: a tasklist is run phase by phase by a script, each phase in a fresh session.** `.dev/releases/execute-sprint.sh` (first on the main line 2026-03-02, deleted 2026-03-14). Its header: "Sequential phase executor with fresh context per phase ... executes each phase in a fresh Claude Code session". This is the first time work stopped depending on one long conversation.

4. **2026-02-24: a plan is produced by a debate.** The first release folder on the main line that holds an `adversarial/` record is `v2.02-Roadmap-v3`, first added on 2026-02-24, three days after the debate tool merged: the roadmap generator planned its own next version by debate. In March, 30 of the 37 release folders first added that month hold a debate record.

5. **2026-03-19: the debate record shows a model changing its mind.** The v3.0 base selection records "Haiku conceded in Round 3 that 'task IDs are necessary for tooling'". A plan decision has a traceable reason.

6. **2026-03-19: a proposal is rejected inside a plan review, with a reason.** The v3.0 review record flags "BF-4: Worktree Isolation Doesn't Isolate Input Files (HIGH)": three checker agents were to run in separate git worktrees, but "Roadmap files are in output_dir (not git-tracked)", so the agents could not have read them. The final merged roadmap contains no worktree step. Source: `git show f4d9035fb` (the review text, lines beginning "BF-4") and `git show c5a874e3a:.dev/releases/complete/v3.0_unified-audit-gating/roadmap.md` (no "worktree" in the final text).

7. **2026-03-15: a failure is written down in a commit title, and the runner writes down its cause.** `2c6e59b73`: "v2.25 - Partially finished, errored out at Phase 3". The runner's ordinary error-capture file for that phase, `phase-3-errors.txt`, is empty (0 bytes), but the runner's own diagnostics step wrote `phase-3-diagnostic.md` (`src/superclaude/cli/sprint/executor.py` at that commit, line 773). That file classifies the stop as a "crash", exit code 1, after 18 minutes 47 seconds, and keeps the last lines of output. They show the agent had finished the work ("All 11 acceptance criteria commands pass") and was writing its result file when the session ended after 114 turns with the error "Prompt is too long". Source: `git show c4fa7f423:.dev/releases/backlog/v2.25-cli-portify-cli/results/phase-3-diagnostic.md`. The work was done and could not be handed over, because one session had grown too large.

8. **2026-04-22: a phase cannot pass without a written checkpoint.** Commit `2a60667eb` (warning becomes a gate). A person no longer has to ask "did you actually check?" at the end of each phase.

9. **2026-05-13: a session refuses an edit because the file was not read recently.** The freshness commit reports: "Gate organically caught Write attempts during this session's own work". The tool corrected the session that was building it. The same gate still fired during the writing of this file, on 2026-12-08.

10. **2026-05-17: a quality rule is written down, including what it does not enforce.** The first `CONTRIBUTING.md` of the fork states "the rot-budget rule": no pull request may add a new lint or test failure, and existing failures on `master` may remain. It says of itself: "social convention, NOT a CI-enforced gate". It is the first time the fork wrote down how much failure it would live with, instead of leaving that to each person's judgement. Source: `git show abdc4cdf4:CONTRIBUTING.md`, [pull request 41](https://github.com/IronbellyOrg/IronClaude/pull/41).

11. **2026-05-21: a commit states a before-and-after result against a test set.** Troubleshoot v2: "100% pass with new skill vs 89% with old command" on 6 cases, one of them a real bug from an earlier pull request (number 66).

12. **2026-05-27: a rebuild is corrected by re-running an earlier test round.** Brainstorm remediation reports the score going from 73.87% to 82.42% and lists which case could not be run. Phase gates are reported as counts: "PG-1 9/9, PG-2 15/15, PG-3 18/18".

13. **2026-06-12: a pull request is reviewed by its own new monitor.** The commit for the monitor ends "address 5 Augment review findings on PR #162".

14. **2026-06-17 to 2026-06-19: two runs collide, and three other runner failures get fixes in the same three days.** [Pull request 184](https://github.com/IronbellyOrg/IronClaude/pull/184) adds the run lock. A collision can only happen when more than one run is going at once, so it is also evidence that the runner was in real use. The commits do not say when each failure was first seen, so this file does not claim how fast the response was.

15. **2026-06-22: the owner states the next gap.** [Issue 201](https://github.com/IronbellyOrg/IronClaude/issues/201): "the next step would be TDD driven release test-gates".

## 6. Failures, reversals, abandoned approaches

Failures are listed by what they tell us, not only by date. "Abandoned" is used only where a source says so.

### 1. The first Ironbelly release was re-specified after one day

The roadmap generator merged on 2026-01-27. On 2026-01-28 [issue 2](https://github.com/IronbellyOrg/IronClaude/issues/2) asked for tasklist generation to be removed from it, and for it to be re-released as "a v1.4.1 release that maintains consistency with other custom commands". The roadmap skill was then rewritten at least three times in its first month (`034477824` "Monolithic roadmap skill" on 2026-02-01, v2 first appeared 2026-02-22, v3 on 2026-02-25). Issue 2 stayed open until 2026-05-20.

### 2. The runner's own release stopped part way, because one session grew too large

Commit `2c6e59b73` (author date 2026-03-15): "v2.25 - Partially finished, errored out at Phase 3". The cause, from the diagnostic file: "Prompt is too long" after 114 turns, while writing the result file. A commit dated one day earlier in the same pull request, `2206cd7c3` (2026-03-14), says the half-finished runner was pulled out to try again; both were merged on 2026-03-16 in [pull request 15](https://github.com/IronbellyOrg/IronClaude/pull/15). The "cli-portify" effort went through versions v2, v3, v4 and v5 between 2026-03-08 and 2026-03-16, which is four tries in nine days.

### 3. Three checker agents in separate worktrees: proposed, then dropped

The v3.0 plan review (2026-03-19) flagged "BF-4: Worktree Isolation Doesn't Isolate Input Files (HIGH)" and marked it BLOCKING. The files the agents needed were not tracked by git, so separate worktrees would not have contained them. The final roadmap has no worktree step. The first appearance of the word "worktree" in this repository's framework files is therefore a rejected design.

### 4. A TDD skill refactor was archived as "a deadend"

`8943f82ce` (2026-04-13, by author date): "archiving this as it is a deadend". The release was v3.66 "tdd-skill-refactor-v2". The TDD and specification work continued by another route in the same weeks ([pull request 25](https://github.com/IronbellyOrg/IronClaude/pull/25) and [pull request 26](https://github.com/IronbellyOrg/IronClaude/pull/26), "tdd spec merge with compression", merged 2026-04-21). The next numbered release, v3.67, was for the PRD skill, not TDD ([pull request 24](https://github.com/IronbellyOrg/IronClaude/pull/24), "v3.67 prd skill portify").

### 5. The brainstorm rebuild lost quality, and was repaired two days later

[Pull request 85](https://github.com/IronbellyOrg/IronClaude/pull/85) (2026-05-25) rebuilt `/sc:brainstorm`. [Pull request 100](https://github.com/IronbellyOrg/IronClaude/pull/100) (2026-05-27) "restores ... iteration-2 baseline strengths". A rebuild replaced proved behaviour with new wording until the earlier test round was re-run. The repair itself reports one case that could not run ("Unknown skill").

### 6. The first version of the pull request monitor never advanced

[Pull request 174](https://github.com/IronbellyOrg/IronClaude/pull/174) (2026-06-15): "a push does NOT auto-trigger an Augment re-review, so V1.0's optimistic loop never advanced". The design had assumed the automated reviewer looks again after each push. It does not.

### 7. A planned file-change watcher "silently watched nothing"

The freshness release (`d90bed680`, 2026-05-13) planned a hook that fires when a file changes. Live testing found that the hook matcher "only accepts |-separated literal filenames, not regex", so the pattern `.*` matched nothing. The watcher was removed before release and left as a "v1.5 starting point". The release notes say so openly.

### 8. The main line's checks were red for weeks, and a written rule allowed them to stay red

- **The size of the problem.** [Pull request 37](https://github.com/IronbellyOrg/IronClaude/pull/37) (2026-05-17) states a measured baseline: "1037 pre-existing ruff errors on master (from CI run 25979540639 on PR #35)". It was the first of five repair pull requests grouped as "CI rot" tracks.
- **A scheduled job had been failing for weeks.** [Pull request 41](https://github.com/IronbellyOrg/IronClaude/pull/41) (2026-05-17): "The workflow had been failing every 6h on cron because this repo's default branch is `master` (no `main` exists)". The job inherited from upstream pushed to a branch that does not exist in the fork.
- **The written rule.** The same pull request created `CONTRIBUTING.md` with "the rot-budget rule": "No PR may introduce a *new* lint or test failure. Pre-existing failures on `master` are allowed to remain." The document says what it is: "social convention, NOT a CI-enforced gate ... CI will still pass PRs that violate the rot-budget". Source: `git show abdc4cdf4:CONTRIBUTING.md`. This is the first written quality policy of the fork, and it is a hold-the-line rule: stop things getting worse, clean up the rest separately.
- **The state after the first cleanup.** [Pull request 83](https://github.com/IronbellyOrg/IronClaude/pull/83) (2026-05-25) reports the test baseline as "88 failed, 7277 passed, 110 skipped, 1 error before and after", and keeps it unchanged on purpose. [Pull request 99](https://github.com/IronbellyOrg/IronClaude/pull/99) (2026-05-27): "Master CI has been red since #94 + #95 merged. This PR ... drop[s] master's failure count from ~120 to ~80."
- **Pre-commit checks were skipped.** Eleven commit bodies in this period say the pre-commit chain was run with `--no-verify` (9 in May, 2 in June). The reason given is a missing secrets-baseline file in the local pre-commit setup.

This matters for how the period is described. May and June added many gates for the agents' work (reflect gates, checkpoints, evidence validators) while the repository's own test suite was not green, by written agreement. The gates were for the work the framework does; they were not a gate on the framework itself. The rule was honest about that, and it dates the intent to fix it: 2026-07-05, [pull request 216](https://github.com/IronbellyOrg/IronClaude/pull/216) "unblock master CI baseline".

### 9. A test that passed without checking anything

The Tavily pin ([pull request 202](https://github.com/IronbellyOrg/IronClaude/pull/202), 2026-06-25) had to add "non-empty-collection guards" after a reviewer found its drift tests passed on an empty scan: "the vacuous-pass class the PR was already bitten by once".

### 10. The sprint runner crashed in several ways once it was used hard (2026-06-17 to 2026-06-19)

A render-thread crash ([pull request 181](https://github.com/IronbellyOrg/IronClaude/pull/181)), an account running out mid-run ([pull request 183](https://github.com/IronbellyOrg/IronClaude/pull/183)), two runs colliding with a segmentation fault ([pull request 184](https://github.com/IronbellyOrg/IronClaude/pull/184)), and a turn budget that had to be reset per phase ([pull request 187](https://github.com/IronbellyOrg/IronClaude/pull/187)). The four fixes were merged between 2026-06-17 and 2026-06-19. The commits do not say when each failure was first seen.

### 11. A learning record with nothing learned

`docs/mistakes/test_reflexion_with_real_exception-2026-04-03.md` (commit `ab8db32eb`) is a "Mistake Record" with a division-by-zero error. Four of its six sections read "Not analyzed" or "Not documented". The habit of writing a lesson down existed in April; filling it in did not.

### 12. A tag that says "GA Release" on the head of a pull request that was closed unmerged

The `v3.9` tag (2026-05-18) certifies "released for production use". Its commit is the tip of [pull request 50](https://github.com/IronbellyOrg/IronClaude/pull/50), which was closed without merging on the same day, and it is not on `master` or `integration`. See section 8, item 1.

### Approaches tried and not continued in this period

- The shell-script sprint runner: it and the first 13 files of the Python runner appeared on the main line on the same day (2026-03-02), and the script was deleted on 2026-03-14.
- The "monolithic roadmap skill": replaced by a modular version the same day it was committed.
- Three names for one task command: collapsed into `/sc:task` on 2026-04-23.
- A separate file-change watcher hook: removed before release.
- The first monitor loop: replaced by a comment-based re-trigger.

### Eight pull requests of this period were closed without merging

Numbers 22, 50, 103, 157, 163 and 196 were opened and closed unmerged inside the period (section 9 has the full list of numbers that are not merged). Only number 50 was read (section 8, item 1). The others were not, so what they tried and why they were closed is a gap for anyone who wants the full failure record.

### A reversal that falls after this period (for lane 2)

Of the 45 commands on the main line at the end of June, 16 are not there on 2026-12-08, among them `roadmap`, `tasklist`, `tdd`, `spawn`, `build`, `improve`, `load` and `save`. So much of what this half-year built as commands was later removed or folded into skills. The turning points in section 4 describe what changed at the time and why; they do not claim that each change survived the year.

## 7. Milestone table

Evidence status uses only these words: proposed, merged, tagged, promoted, tested on real work, broadly adopted. "Merged" means it reached `master`. "Promoted" is used only where the change is on the main line and part of a later release; nothing in this period is marked promoted, because the only tag (v3.9) is not on the main line and the package version stayed at 4.x. "Tested on real work" means a source shows a run on this repository's own work. "Broadly adopted" means a counted pattern, not an impression.

| Date | Project (IronClaude) | Milestone | Previous constraint | Capability unlocked | Practical implication | Evidence status | Source URL | Limitation |
|---|---|---|---|---|---|---|---|---|
| 2026-01-27 | IronClaude | First Ironbelly merge: roadmap generator skill, unified task skill, tier test skill, plus five release plans | Fork was an unchanged copy of upstream 4.2.0 | A release plan can be generated from a specification file | A person can ask for a plan instead of writing it, but must still review and interrupt by hand | merged | https://github.com/IronbellyOrg/IronClaude/pull/1 | 54,705 lines, of which 101 are planning documents; re-specified the next day |
| 2026-01-28 | IronClaude | Owner feedback issue lists what plans must contain (review milestones, adversarial validation, separate tasklist) | No review built into a plan | An explicit standard for what a plan is | Sets the agenda for February to June | proposed | https://github.com/IronbellyOrg/IronClaude/issues/2 | An issue, not a change; stayed open to 2026-05-20 |
| 2026-02-13 | IronClaude | Always-loaded instruction files halved (163,324 to 80,827 bytes) | About 40,831 tokens of instructions loaded before any work | Room for real work in each session; a measured baseline | Sessions start lighter; the method (load on demand) is reused for skills in April | merged | https://github.com/IronbellyOrg/IronClaude/pull/4 | Measured by bytes and estimated tokens, not by task outcome |
| 2026-02-21 | IronClaude | `/sc:adversarial`: compare 2 to 10 documents, debate, score, merge | One session wrote and judged a plan; helpers agreed too readily | Competing plans can be written and merged with a record | Plans gain a checked, traceable decision history | broadly adopted (30 of the 37 release folders first added in March hold a debate record; 1 of 10 in February) | https://github.com/IronbellyOrg/IronClaude/pull/5 | The "10-15% accuracy gain" in its specification is cited from research, not measured here |
| 2026-02-25 | IronClaude | Tier sorting of the task skill tested on Haiku and Sonnet (8 of 8) | Prompt behaviour assumed | A fixed test set run on two models | Prompt changes can be checked before trust | tested on real work | (commit `59fe1a990`, no pull request of its own) | Small set (8 cases); Haiku showed "minor tier confusion" |
| 2026-02-25 | IronClaude | Shell script runs each phase of a tasklist in a fresh session | A person started each phase by hand | Work stops depending on one long conversation | A person can hand a tasklist to a script | tested on real work (its own example runs the v2.02 release) | (file `.dev/releases/execute-sprint.sh`, deleted 2026-03-14) | Defaulted to `--dangerously-skip-permissions`; replaced by the Python runner |
| 2026-03-02 | IronClaude | `superclaude sprint` runner: first 13 files on the main line | Hand-driven phases; a throwaway script | Read a tasklist, run a session per phase, show a dashboard, log a result per phase | A person can walk away and return to a log | merged (https://github.com/IronbellyOrg/IronClaude/pull/6) | https://github.com/IronbellyOrg/IronClaude/pull/6 | The runner's own first releases failed part way (v2.25) |
| 2026-03-05 | IronClaude | Separate `/sc:tasklist` command; Auggie wired into brainstorm | Roadmap and tasklist written together; brainstorm had no codebase awareness | Plans and tasklists made in separate steps | Each step can be validated on its own | merged | https://github.com/IronbellyOrg/IronClaude/pull/8 | Dates are first-appearance dates of files inside large pull requests |
| 2026-03-10 | IronClaude | Remediation and certify gates for the roadmap; release-split skill (2026-03-18) | Releases too big to finish; no way to certify a release against its specification | A release can be certified, or split into smaller ones | Fewer abandoned releases | merged | https://github.com/IronbellyOrg/IronClaude/pull/12 | Split skill date is by author date of commit `6c8482649` |
| 2026-03-19 | IronClaude | Plan for v3.0 produced by a two-model debate; static check that pipeline pieces are wired | Plans written once; pieces could be unwired without anyone knowing | Review findings rejected with reasons; wiring defects found before release | Plan decisions have a recorded reason | tested on real work (debate record and scoring in the release folder) | https://github.com/IronbellyOrg/IronClaude/pull/17 | The worktree idea it rejected was not retried in this period |
| 2026-04-22 | IronClaude | Per-phase checkpoints: warn, then gate, manifest, verify command, auto-recovery; three-pane display | A phase could end with no written proof of what was checked | A runner's output can be audited without the raw log | "Did you check?" no longer has to be asked | merged (https://github.com/IronbellyOrg/IronClaude/pull/28) | https://github.com/IronbellyOrg/IronClaude/pull/28 | Merged 2026-04-30; work dated 2026-04-22 |
| 2026-04-23 | IronClaude | Three names collapse into `/sc:task` | Three layers of naming for one command | One command to learn | Less confusion for people and for prompts | merged | https://github.com/IronbellyOrg/IronClaude/pull/28 | Naming only |
| 2026-05-13 | IronClaude | Freshness hooks: an edit to a file not read in the last 30 minutes is refused | "Re-read before you cite" was advice in prose | A rule enforced by the session itself | Stale edits and citations are blocked without a person watching | tested on real work ("Gate organically caught Write attempts during this session's own work"; still firing on 2026-12-08) | https://github.com/IronbellyOrg/IronClaude/pull/32 | The planned file-change watcher did not work and was removed; 30 minute window is a design choice |
| 2026-05-17 | IronClaude | First written quality policy for the fork: the "rot-budget rule" (no pull request may add a new lint or test failure; existing failures on `master` may remain) | 1,037 lint errors on the main line; a scheduled job failing every 6 hours; no stated rule | A stated line that changes must not cross, while old failures are cleaned up separately | Changes stop making the main line worse; the cleanup becomes its own tracked work | merged (the rule calls itself "social convention, NOT a CI-enforced gate") | https://github.com/IronbellyOrg/IronClaude/pull/41 | The main line stayed red by agreement; whole-suite repair is after this period (pull request 216, 2026-07-05) |
| 2026-05-18 | IronClaude | Tag `v3.9` "Task-Builder Convergence v3.9: GA Release" | No tagged release in the fork | A named, gated release with measured pass criteria | In practice, none shown: the tag sits on the head of a pull request that was closed unmerged the same day | tagged (not promoted: the tagged commit is not on `master` or `integration`; pull request 50 was closed unmerged) | https://github.com/IronbellyOrg/IronClaude/pull/50 | Whether the tagged work reached the main line in rewritten form is UNVERIFIED (matching subjects suggest it did) |
| 2026-05-20 | IronClaude | `/sc:auggie-review`: Auggie does deep retrieval, Claude checks file and line references; each new skill tested in fixed rounds | Review depended on the same session's reading | Independent code review with grounded citations; a test round recorded per skill | Review findings can be trusted more; skill changes are compared to an earlier round | merged | https://github.com/IronbellyOrg/IronClaude/pull/64 | "3 iterations, 6 runs, 100% pass" is the commit's own report |
| 2026-05-21 | IronClaude | Troubleshoot v2: tiers, parallel hypotheses, adversarial debate; `evidence-validator` and `confidence-calibrator` agents | One session triaged, judged and reported | Reports with unsupported citations dropped; hypotheses graded blind | Debug reports become checkable | tested on real work ("100% pass with new skill vs 89% with old command" on 6 cases, one a real bug) | https://github.com/IronbellyOrg/IronClaude/pull/70 | 6 cases is a small set |
| 2026-05-25 | IronClaude | Brainstorm rebuilt as parallel proposals plus adversarial merge | One session brainstorming | Several proposals debated and merged | Ideas are challenged before they become plans | merged | https://github.com/IronbellyOrg/IronClaude/pull/85 | Lost proved behaviour, repaired 2026-05-27 (pull request 100: 73.87% to 82.42% on 8 cases) |
| 2026-05-27 | IronClaude | Reflect rebuilt: reviewers on different model classes, blind calibration, mandatory evidence check | The session graded its own work | A review verdict that does not rest on the worker's judgement | Self-review becomes independent review | merged | https://github.com/IronbellyOrg/IronClaude/pull/95 | Two of its own high-priority items were left partial ("vendor heterogeneity, sufficiency claim") |
| 2026-05-27 | IronClaude | `.claude/` no longer tracked; `src/superclaude/` is the single source, copied by `make sync-dev` | Two copies of every skill could drift | One place to edit | Less drift between the source and what sessions read | merged | https://github.com/IronbellyOrg/IronClaude/pull/101 | Itself the cause of a CI failure until the test workflow ran the sync step |
| 2026-06-04 | IronClaude | Reflect gates wired into both plan-generating pipelines, before and after the work | Review happened only when asked for | A plan is reflected on before work starts and after it ends, by default | Review becomes a step, not a request | merged | https://github.com/IronbellyOrg/IronClaude/pull/138 | Has a `--no-reflect` escape hatch |
| 2026-06-04 | IronClaude | Sprint auto-resume by default; package version 4.3.5 | An interrupted run had to be restarted by hand | A run continues from an on-disk result file | Long runs survive interruption | tested on real work (22 deterministic tests and 4 real end-to-end resume runs reported) | https://github.com/IronbellyOrg/IronClaude/pull/124 | Last version change of the period |
| 2026-06-08 | IronClaude | Multi-model swarm orchestrator; per-worker model (2026-06-09) | Parallel work meant a few helper agents inside one session | Many workers, each on its own model, with normalising and merging | Larger parallel jobs | merged (title says "WIP draft") | https://github.com/IronbellyOrg/IronClaude/pull/148 | Not in Orca; that integration is later (lane 2) |
| 2026-06-12 | IronClaude | `/sc:pr-submit` monitor: poll reviews, grade, fix, push | A person read reviews, fixed findings and asked for re-review | The session that opened a pull request sees it through review | The last hand-run step can be handed over | tested on real work (its first run was on pull request 162, which built it) | https://github.com/IronbellyOrg/IronClaude/pull/162 | Version 1.0 never advanced; fixed 2026-06-15 (pull request 174); default autonomy raised in steps to 2 by 2026-06-19 |
| 2026-06-18 | IronClaude | Run lock, account-exhaustion recovery, per-phase turn budget | Two runs could collide; an exhausted account stopped a run | Runs are safe to start at the same time; a run switches account or model and continues | Long and parallel runs are less likely to be lost | tested on real work (each fix describes a failure found in use; the commits do not date the failures) | https://github.com/IronbellyOrg/IronClaude/pull/184 | Four fixes merged 2026-06-17 to 2026-06-19 |
| 2026-06-19 | IronClaude | `/sc:swarm-wizard`, a plain-language guide to starting a swarm | The swarm command line was expert-only | A non-expert can be interviewed and given a running swarm | Parallel work opens to more people | merged (a five-round skill test reported, "with-skill 100% pass") | https://github.com/IronbellyOrg/IronClaude/pull/191 | No source shows use by a non-expert |
| 2026-06-22 | IronClaude | Owner names the next gap: test-driven gates for releases | Skills were tested; a release as a whole was not | An agreed next objective | Defines the work after June | proposed | https://github.com/IronbellyOrg/IronClaude/issues/201 | An issue; closed 2026-11-17 |

## 8. Conflicting evidence and unresolved questions

Each item says what each source actually establishes, and what remains open.

### 1. The v3.9 tag says "GA Release", but its commit is not on the main line

- **The tag establishes**: an annotated tag `v3.9` was created on 2026-05-18T16:04:01Z with the message "Task-Builder Convergence v3.9: GA Release (MIG-007b)" (the original has a long dash before "GA Release"). The message says it "certifies that the six FR-CONV.X converged Task-Builder migrations are released for production use", lists pass gates with measured values, and says the tag target is "branch feat/hook-sync-and-matcher-fix". Source: `git tag -n40 v3.9`.
- **Git establishes**: the tagged commit `efaa33db9` is not an ancestor of `origin/master` or `origin/integration` (`git merge-base --is-ancestor`). Fifteen commits are on the tagged line and not on `master` (`git rev-list --count origin/master..efaa33db9`), and `git cherry origin/master efaa33db9` shows none of the 15 as an exact equivalent on `master`. No remote branch contains the commit; the tag is the only thing holding it. The task-builder skill file differs between the tagged tree and `master` at the end of May by 863 insertions and 467 deletions.
- **GitHub establishes**: there is no GitHub release for v3.9. The releases are v5.0.0, v6.0.0 and v6.1.0, all in November (`gh release list --repo IronbellyOrg/IronClaude`).
- **What remains open, and what is now shown**: whether the same features reached `master` in rewritten form. Shown: the tagged commit is the tip of [pull request 50](https://github.com/IronbellyOrg/IronClaude/pull/50), "chore(hooks): resolve OQ-2 ... and OQ-3", opened from branch `feat/hook-sync-and-matcher-fix` and **closed without being merged on 2026-05-18, the same day, with 16 commits** (`gh pr view 50`: state CLOSED, merged never). So the tag was placed on the head of a pull request that was not accepted as it stood. Still inferred: that the work was then re-landed in smaller pieces. `master` has pull requests with matching subjects merged the same evening (for example [pull request 49](https://github.com/IronbellyOrg/IronClaude/pull/49), "widen auggie-flag-clear matcher", which matches commit `5439ea13c` inside pull request 50, and pull requests 53 to 57). No file-by-file comparison was made.
- **How to state it**: "tagged on 2026-05-18 on the head of a pull request that was closed unmerged the same day; not on the main line". Do not write "v3.9 was released" or "promoted" without that qualifier.

### 2. The package version and the internal release numbers disagree

- The package version in `pyproject.toml` went 4.1.9 (2025-11-14) to 4.2.0 (2026-01-18) to 4.3.5 (2026-06-04). It did not change for four and a half months (`git log -G'^version = ' -- pyproject.toml`).
- In the same four and a half months about 50 named internal releases were planned under `.dev/releases/` and `.roadmaps/`, numbered v1.0 to v3.9 and v2.0 to v2.26.
- **What each establishes**: the package version says what a person installing `superclaude` would get. The internal numbers were a way of naming units of work, mostly for the repository itself. They are not the same scale and should not be put on one timeline.
- **Open**: whether any of the internal releases were installed by anyone outside the repository before 2026-11-02. No source read shows it.

### 3. The per-month pull request counts depend on the query

- The `merged:<range>` search filter gave February as 0 in a one-month query. Reading `mergedAt` from each pull request gives 3 (numbers 3, 4 and 5, merged 2026-02-01, 2026-02-13 and 2026-02-21).
- **Established**: the `mergedAt` values, read one by one. **Not reliable**: narrow `merged:` ranges. The counts in section 9 use `mergedAt`.

### 4. April's commit messages are silent on testing, while April's release folders hold result files

- **Commit messages establish**: no commit body in April matches the test-evidence keywords (0 of 61).
- **Release folders establish**: per-phase result and output files were still being written in April (for example the v3.7 release folder).
- **Open**: why the commit text changed in May. The troubleshooting rebuild on 2026-05-21 is the first commit read that reports a before-and-after result, and it lands with the Auggie review and cliEval work in the same week. That is a coincidence of dates, not a shown cause.

### 5. "Sycophantic agreement" is named as the problem, but the fix is not measured in this period

- The adversarial specification (2026-02-20) names "sycophantic agreement" and "hallucinations" as the target, and its risk assessment gives "sycophantic convergence" the highest risk score.
- **Not established**: that debate reduced wrong statements in plans. The specification's figures ("10-15% accuracy gains ... 30%+ reduction in factual errors") are cited from outside research, with no measurement on this repository. The base-selection records show that models conceded points, which shows the debate was real, not that the plans were more accurate.

### 6. Gates for the agents' work grew while the repository's own checks were red

- [Pull request 99](https://github.com/IronbellyOrg/IronClaude/pull/99) (2026-05-27) says the main line's checks "ha[ve] been red since #94 + #95 merged" and reduces failures "from ~120 to ~80". [Pull request 83](https://github.com/IronbellyOrg/IronClaude/pull/83) (2026-05-25) reports "88 failed, 7277 passed" and keeps that baseline.
- The same weeks added reflect gates, checkpoint gates and evidence validators.
- **What this establishes**: the gates were for the work the framework does for a person, not yet for the framework's own code. Both facts are true at once and the report should say both. **Open**: when the suite next went green. That falls after this period.

### 7. "TurnLedger": resolved from a test file, not from a definition

- Commit `4e5e3759b` (2026-03-23, merged as [pull request 19](https://github.com/IronbellyOrg/IronClaude/pull/19)) uses the words "reachability and fidelity validation for TurnLedger wiring". A search of the source code at the pipeline commit of 2026-03-06 (`a606727cc`) finds no definition, and the full commit subject does not explain the name.
- **What a source establishes**: the test file added by that commit, `tests/v3.3/test_turnledger_lifecycle.py`, describes it in its opening lines. It is a budget ledger: it "debit[s] CHECKER_COST -> run checkers -> credit CONVERGENCE_PASS_CREDIT", records a "budget_snapshot", and holds "available() = initial_budget - consumed + reimbursed ... at every phase checkpoint".
- **Established**: the v3.7 release of 2026-03-23 checked that a token-budget ledger was really wired into the roadmap and sprint paths. The same commit made the wiring check "fail when files_analyzed == 0 on non-empty source trees", an early guard against a check that passes because it looked at nothing.
- **Still open**: a first-hand definition in the design documents of the time. The description above is taken from a test file.

### 7a. There is no changelog for February to mid-May

- The fork deleted upstream's `CHANGELOG.md` and `CONTRIBUTING.md` on 2026-03-23 (commit `4e5e3759b`, with the translated user guides and `install.sh`), and re-added a `CHANGELOG.md` on 2026-05-13 (`d90bed680`) and a `CONTRIBUTING.md` on 2026-05-17 (`abdc4cdf4`). Source: `git log --diff-filter=D` and `--diff-filter=A` on each file.
- **What this establishes**: for February, March, April and early May, the only records of why a change was made are the release folders, the commit messages and a handful of pull request bodies. Many pull request bodies from that stretch are an untouched template or a single character. The "why" in this file for those months therefore rests mainly on the planning documents, which say what was intended, not always what people thought afterwards.

### 8. The owner's statement of June and what the repositories show

- [Issue 201](https://github.com/IronbellyOrg/IronClaude/issues/201) (2026-06-22) says: "We have gotten to the point of good phase reflect gates, good QA task gates, the next step would be TDD driven release test-gates."
- This is the owner's own judgement and it agrees with the merge record: reflect gates were wired in on 2026-06-04, checkpoint gates on 2026-04-22, and no release-level test gate was merged in this period.
- **Open**: how much of this was in daily use by people other than the author of each change. The merge record shows one or two named authors per change; it does not show how many people used the result.

### 9. "Parallel work" meant something narrower than it does now

- In this period "parallel" meant: several helper agents inside one session, then a runner with one session per phase, then (June) a swarm of model workers started by a script.
- The first commit in which "Orca" appears anywhere under `src/superclaude` is dated 2026-09-25, and "codegraph" 2026-10-30. Neither is part of January to June.
- The first "worktree" in framework files (2026-03-19) is a rejected proposal. The first worktree rule in a commit title is 2026-06-18 ([pull request 186](https://github.com/IronbellyOrg/IronClaude/pull/186)). That commit "mandate[s] ./.dev/worktrees/<name>" as the worktree location, rewrites the project instructions to forbid the built-in worktree tool because it writes under `.claude/worktrees/`, and adds a git standards document. So at the end of June, parallel copies of the repository were a written rule with a home-grown location, and no tool in this repository created them. (The same location was later retired: the project instructions in force on 2026-12-08 call `.dev/worktrees/` "the retired location". Lane 2 covers that.)
- **Open**: how often worktrees were used in practice before July. No count was made for this lane.

## 9. Monthly counts for this period

All figures below were taken on 2026-12-08 (UTC). `origin/master` and `origin/integration` hold the same 403 commits for this period, so one table serves both.

### Commits on the main line, per month

| Month | All commits | Of which merge commits | Of which ordinary commits |
|---|---|---|---|
| 2026-01 | 9 | 1 | 8 |
| 2026-02 | 37 | 4 | 33 |
| 2026-03 | 83 | 15 | 68 |
| 2026-04 | 73 | 11 | 62 |
| 2026-05 | 111 | 9 | 102 |
| 2026-06 | 90 | 0 | 90 |
| **Total** | **403** | **40** | **363** |

Command: `git -C /home/coder/workspaces/IronClaude log origin/master --since=2026-01-01 --until=2026-06-30T23:59:59 --format='%ad' --date=format:%Y-%m | sort | uniq -c` (add `--no-merges` for the ordinary-commit column; subtract for the merge column).

The merge commits are of three kinds, and only the first is a fork pull request:

- "Merge pull request #N" (a fork pull request merged with a merge commit): 1 in January, 3 in February, 14 in March, 7 in April, 8 in May, 0 in June. Command: the same log with `--merges --grep='^Merge pull request #'`.
- "Merge branch 'SuperClaude-Org:master' into master" (pulling upstream in): 2, on 2026-02-13 and 2026-03-06. These read the upstream history that was already inside the fork. They are the reason February shows 4 merge commits but 3 merged pull requests.
- Branch-to-branch merges inside a feature (5, between 2026-04-02 and 2026-05-12).

### Merged pull requests, per month (by the date GitHub records as merged)

| Month | Merged pull requests | First and last number of the month |
|---|---|---|
| 2026-01 | 1 | 1 to 1 |
| 2026-02 | 3 | 3 to 5 |
| 2026-03 | 15 | 6 to 20 |
| 2026-04 | 7 | 21 to 28 |
| 2026-05 | 76 | 30 to 110 |
| 2026-06 | 90 | 111 to 206 |
| **Total** | **192** | |

Command: `gh pr list --repo IronbellyOrg/IronClaude --state merged --search "merged:2026-01-01..2026-06-30" --limit 400 --json number,mergedAt`, then group by the first seven characters of `mergedAt` after `unique_by(.number)`. The single query returned 192 rows, under the 1,000 result cap of GitHub search, and the numbers run from 1 to 206 with no duplicates, so no pull request is counted twice.

**A warning for anyone recounting.** One query per calendar month with the `merged:` filter gave wrong answers at the month edges: it returned 0 for February (the true count is 3: pull requests 3, 4 and 5, merged on 2026-02-01, 2026-02-13 and 2026-02-21) and 15, 7, 76 and 90 for March to June. The `mergedAt` field read from each pull request is the reliable figure. Lane 5 should group by `mergedAt` and not trust `merged:` ranges narrower than the whole period.

**Why the numbers run to 206 but only 192 are merged.** The fork numbers issues and pull requests from one sequence. Fourteen numbers from 1 to 206 are not merged pull requests of this period, and each was looked up directly (`gh api repos/IronbellyOrg/IronClaude/issues/<n>`):

| Numbers | What they are |
|---|---|
| 2, 29, 60, 143, 201 | Issues (the five issues of the period) |
| 22, 103, 157, 163, 196 | Pull requests opened in the period and closed without being merged |
| 50 | A pull request opened and closed unmerged on 2026-05-18: the one the `v3.9` tag sits on (section 8, item 1) |
| 80, 81 | No record is returned for these two numbers (the fork's issues endpoint answers "Not Found"). What they were is UNVERIFIED |
| 197 | A pull request opened on 2026-06-20 and merged on 2026-07-06, so it counts for July |

So eight pull requests opened in this period were closed without merging. They are a small failure record of their own and were not read for this lane, apart from number 50.

### What the two tables show together

- **January was quiet** (9 commits, 1 pull request). Most of the month was upstream's last release.
- **February and early March** were planned and merged in large bursts: 15 pull requests in March, several with 400 to 1,100 files each.
- **May is the change of shape.** Merge commits for fork pull requests fall from 7 in April to 8 in May, while merged pull requests jump from 7 to 76. From mid-May almost every pull request is squash-merged, so one pull request is one commit with a number in its title. In June there are no merge commits at all and 90 pull requests for 90 commits.
- **May and June are the busy months** by pull requests (76 and 90) and May by commits (111). March is busy by effort per pull request, not by count.

### Two other dated counts used in this file

Release folders that hold an adversarial debate record, set against all release folders first added on the main line in the same month, with one rule for both counts:

| Month | Release folders with a `roadmap.md` | Of which hold an `adversarial/` record |
|---|---|---|
| 2026-02 | 10 | 1 |
| 2026-03 | 37 | 30 |
| 2026-04 | 4 | 2 |
| 2026-05 | 4 | (not countable this way) |
| 2026-06 | 3 | (not countable this way) |

Only February and March should be read from this table. From mid-May pull requests were squash-merged, which hides the date a file was added, and May and June kept debate records under other folder names (for example `task-builder-merge`), so a raw count for those months counts artefacts of the layout, not debates. Command: `git -C /home/coder/workspaces/IronClaude log origin/master --since=2026-01-01 --until=2026-07-15 --diff-filter=A --format='@%ad' --date=short --name-only -- '.dev/releases'`, then for each path count a release folder (`.dev/releases/<state>/<name>`) once, on the first file that is either a `roadmap.md` outside `artifacts/`, `eval-runs/` and `test-runs/`, or a `.md` file directly inside an `adversarial/` folder. An earlier draft of this file gave "0 in February" and used a different rule for the two counts; the table above replaces it.

Commit messages that report test or evaluation evidence (a keyword search on subject and body for "iter-N", "iteration N", "N/N pass", "eval", "pass rate" or "% pass"):

| Month | Ordinary commits | Matching lines |
|---|---|---|
| 2026-03 | 68 | 6 |
| 2026-04 | 61 or 62 (see note) | 0 |
| 2026-05 | 102 | 94 |
| 2026-06 | 90 | 36 |

Command: `git -C /home/coder/workspaces/IronClaude log origin/master --since=<month>-01 --until=<last-day>T23:59:59 --no-merges --format='%H%n%b' | grep -c -i -E 'iter-?[0-9]|iteration [0-9]|[0-9]+/[0-9]+ (pass|PASS)|eval(s|uated)?[: ]|pass rate|% pass'`.

Note on the command. The count of ordinary commits for April comes out as 61 with this form and 62 with the form used for the table above. The difference is one commit at the end of 2026-04-30, which the two date filters place on different sides of the month end. An earlier draft of this paragraph gave 69 and 91 for March and June; those came from a filter ending on the first of the next month and should not be used. The matching-line counts (6, 0, 94, 36) are the same under every form tried. This is a count of lines that match, not of tests, and it shows a change of habit.

## 10. Gaps

What this lane could not establish, and what would settle it.

1. **Whether anyone outside the repository used any of this.** No source read shows the framework being installed or used by a second person or team in this period. Every "tested on real work" mark in section 7 means a run on this repository's own work, reported by the author of the change. To settle it: Coder's history of IronClaude version bumps (lane 3), which would show when a version reached the workspace image.

2. **Why people changed their habits.** The sources show what was built and, often, what problem the author says it solved. They do not show how many people used a change, or how daily work felt. The statement that habits changed needs the requester's own account (lane 4), kept separate from the merge record.

3. **The content of most March and April pull requests.** Fifteen March pull requests carry 400 to 1,100 files each. Their bodies are mostly empty templates or a title. The release folders inside them were sampled (v1.05, v1.7, v2.05, v3.0, v2.25), not read in full. About 50 release folders from this period were not opened.

4. **Whether the v3.9 features reached the main line.** Fifteen tagged commits are not on `master`. Subjects suggest the same work landed in rewritten form, but no file-by-file comparison was made. To settle it: compare the task-builder skill in the tagged tree with `master` at the end of May, change by change.

5. **What "v3.1 Anti-instincts", "v3.2 fidelity-refactor" and several other numbered releases contained.** Their names are recorded; their specs were not read.

6. **The content of the reflect, troubleshoot and swarm procedures as instructions.** This lane establishes when they appeared and what their commit messages say they do. It does not judge whether the instructions are sound.

7. **The status of the whole test suite after 2026-05-27.** [Pull request 99](https://github.com/IronbellyOrg/IronClaude/pull/99) left about 80 failures on 2026-05-27. June commit bodies report parts of the suite as green, each time for the folders that change touched: "Full tests/cli/reflect+tests/swarm suite green (2358 passed)" ([pull request 199](https://github.com/IronbellyOrg/IronClaude/pull/199), 2026-06-25) and "full tests/swarm/ suite green (2234 passed, 26 skipped)" ([pull request 188](https://github.com/IronbellyOrg/IronClaude/pull/188), merged 2026-06-19). No commit body found in this period states the status of the whole repository suite after the May repair. To settle it: read the check runs on `master` through the GitHub API for June, or search July's pull requests for a whole-suite statement.

8. **The September to December half of every thread in this file.** Not in scope for lane 1.

9. **Dates inside large pull requests.** For February to mid-May, a change was often written days or weeks before it was merged, and sat in a feature branch. "First appeared" dates in this file are the day a file reached `master`. The author dates on branch commits were used only where stated (for example the release-split skill, 2026-03-18).

10. **Time-zone effects on dates.** GitHub records merge times in UTC. Commit timestamps are mixed: in this period 156 ordinary commits by the author named "Ironbelly" carry a `-0400` offset, 152 by "RyanW" and 25 by "Alireza" carry `+0000`, and 16 by "clayphi" carry `-0500`. So a few items have an author date one day after their merge date (for example the adversarial command file: merged 2026-02-21 by GitHub, author date 2026-02-22). Dates are given as recorded, not normalised. Where a day-level date decides a claim in this file, the claim says which clock it used.

11. **Counts of test-evidence lines** (section 9) come from a keyword search. They show a change in what commit messages contain. They are not a count of tests, and a commit that reports tests without using any of the keywords is missed.

12. **The "codebase-memory" and "Serena" part of the context question.** Serena was named 65 times in the January framework files as a symbol-editing helper, and the reflect procedure adopted eight "low-complexity Serena features" on 2026-06-03. "codebase-memory" does not appear in framework files until 2026-10-20. For January to June, the context story is Auggie (first in brainstorm 2026-03-06, installable 2026-04-30, a review skill 2026-05-20) and the instruction-weight reduction of February. The deeper Serena and codebase-memory history belongs to lane 2.

## Lanes 2 and 4 should know

Facts from January to June that matter for July to December (lane 2) or for the cross-repository story (lane 4).

**Where lane 2 picks up**

1. The last commit of this period on `master` is `cda6e2d45` (merged 2026-06-28T00:13:03Z by GitHub's clock, which is the evening of 2026-06-27 local time; [pull request 206](https://github.com/IronbellyOrg/IronClaude/pull/206), "archive shipped v3.8 RFMerger package"). The next one is `156f28292` (merged 2026-07-01, [pull request 208](https://github.com/IronbellyOrg/IronClaude/pull/208)). The state at `156f28292` is a good "end of June" snapshot.
2. **Package version at the end of June: 4.3.5** (`pyproject.toml`). The next version change found in the version history is 5.0.0 on 2026-11-02 ([pull request 349](https://github.com/IronbellyOrg/IronClaude/pull/349)). So July to October has no package version bump at all, which matches the scope notes' "quiet stretch between 2026-06-04 and 2026-11-02".
3. **Size at the end of June** (at `156f28292`, README files excluded): 45 commands, 43 agents, 30 skill folders, 16 hook commands. In January: 30 commands, 20 agents, 1 skill, 1 hook command. **16 of those 45 commands are not on `master` on 2026-12-08**: `build`, `cli-portify`, `estimate`, `improve`, `index-repo`, `index`, `load`, `review-translation`, `roadmap`, `save`, `sc`, `select-tool`, `spawn`, `tasklist`, `tdd`, `validate-roadmap`. Nine were added later, leaving 38. Command: `comm -23 <(git ls-tree --name-only 156f28292:src/superclaude/commands/ | grep '\.md$' | sort) <(git ls-tree --name-only origin/master:src/superclaude/commands/ | grep '\.md$' | sort)`. So the first half built a command set and the second half removed a third of it. Lane 2 has that reversal; the v6.0.0 release note is titled "the headless pipelines and twelve commands are removed".
4. **The pull request monitor ended June at default level 2** (`--monitor {0,1,2,3}`, "default 2", in `src/superclaude/commands/pr-submit.md` at `156f28292`). The level 3 default that the project instructions in force on 2026-12-08 call "the mandatory way to open a PR" is a later change. The first pull request after the period that touches the monitor is [pull request 209](https://github.com/IronbellyOrg/IronClaude/pull/209) (merged 2026-07-06, "locked detection-contract setup flow").
5. **The red test suite continues into July.** After [pull request 99](https://github.com/IronbellyOrg/IronClaude/pull/99) left about 80 failures (2026-05-27), the first whole-suite repair found is [pull request 216](https://github.com/IronbellyOrg/IronClaude/pull/216) (merged 2026-07-05, "unblock master CI baseline"; its body was not read, only its title). On 2026-07-06, [pull request 213](https://github.com/IronbellyOrg/IronClaude/pull/213) "close[s] POST-gate false-GREEN via honest ensemble contract": by its title, the after-work reflect gate could report a pass that was not earned. That concerns a gate this file lists as a turning point (2026-06-04), and lane 2 should read it.
6. **Worktrees.** The first worktree rule is 2026-06-18 ([pull request 186](https://github.com/IronbellyOrg/IronClaude/pull/186)): location `./.dev/worktrees/<name>`, the built-in worktree tool forbidden. The project instructions in force on 2026-12-08 call `.dev/worktrees/` "the retired location" and require Orca. Lane 2 has the move from a hand-made location to Orca.
7. **Orca and codegraph are not mentioned in this half.** First "Orca" anywhere under `src/superclaude`: 2026-09-25 (`41355c989`). First "codegraph": 2026-10-30 (`2f10a0e1e`). First "codebase-memory": 2026-10-20 (`d594babb0`). The scope notes date Orca's own orchestration system to 2026-04-28 (in the IronOrca repository). So about five months pass between that system existing in IronOrca and the first mention of Orca in this repository's framework files. A first mention is not adoption; when IronClaude's procedures began to depend on Orca is for lane 2.
8. **The v3.9 tag is a loose end.** Its commit is the head of [pull request 50](https://github.com/IronbellyOrg/IronClaude/pull/50), which was closed unmerged on 2026-05-18, and it is not on `master` or `integration`; only the tag holds it. If lane 2 or the reviewer sees "v3.9" used as a release name, it should carry the qualifier from section 8, item 1.
9. **Issue 201** ([test-driven release gates](https://github.com/IronbellyOrg/IronClaude/issues/201), opened 2026-06-22) was closed 2026-11-17. What closed it belongs to lane 2.

**For lane 4 (integration and operating history)**

10. In this half-year this lane found no link between the two products other than the package version, which ended June at 4.3.5. Whether 4.3.5 (or any version of this period) reached the Coder workspace image is not shown by anything read here. Lane 3 can answer it from Coder's IronClaude version bumps: that would be the first evidence of a user outside this repository.
11. The people in the merge record, by commit address on `master` up to 2026-06-30, are three `ironbelly.com` addresses: `ryan@ironbelly.com` (347 commits, under the author names "Ironbelly", "RyanW" and "Ironbelly Ryan"), `ali.fz@ironbelly.com` (27 commits, author name "Alireza", first commit 2026-04-13) and `clay@ironbelly.com` (18 commits, author name "clayphi", first commit 2026-03-25). Command: `git log origin/master --until=2026-06-30T23:59:59 --format='%ae' | grep -i ironbelly | sort | uniq -c`. No other Ironbelly address appears before July. The requester's statement that Gundy, William and Phillippe joined in November is consistent with that and is theirs to source, not this lane's.
12. The lead author uses two names on the same address, and which one appears depends on the kind of commit, not the month: "RyanW" on ordinary branch commits through May (for example 63 in March, 26 in April, 32 in May), "Ironbelly" on merge commits from January and on the squash merges from mid-May (76 in May, 86 in June). `git shortlog` by author name will show them as different people; group by email address instead. Command: `git log origin/master --until=2026-06-30T23:59:59 --author='ryan@ironbelly.com' --format='%an %ad' --date=format:%Y-%m | sort | uniq -c`.
13. The June swarm ([pull request 148](https://github.com/IronbellyOrg/IronClaude/pull/148), 2026-06-08) is the first "many workers" mechanism in this repository, and it starts workers through its own transport, not through Orca. The integration of IronClaude's coordination with Orca is a later story.
14. Two dates for "review stops being self-review" may be quoted: 2026-05-21 (troubleshoot, the evidence validator appears) and 2026-05-27 (reflect rebuilt). Both are merges of procedure into this repository. Neither is a date when people's habit changed.
