# How IronClaude and Coder evolved in 2026

Period: January 1 to December 8, 2026. Written December 8, 2026 (UTC).

Every section is assembled from the five research files under `findings/`, which hold the full evidence with every link.

## How to read this report

This is one history of how the way of working changed at Ironbelly in 2026, told through the two repositories that changed it. IronClaude is the agent framework: the slash commands, skills, agents, hooks and written rules that tell a Claude Code session how to plan, implement, review and coordinate work. Coder is the workspace: the machine a person or an agent logs into, built from a template. A third repository, IronOrca, appears where work depends on it. Orca is the tool that runs several agent sessions in one workspace and lets them hand work to each other.

Four rules hold throughout.

1. **Every claim names its source.** Dates are merge dates on the fork unless stated. Pull request numbers are links in the timeline tables and in the milestone file (`milestone-evidence.csv`).
2. **Each milestone carries one evidence status:** proposed (an issue or a plan), merged (on the main line), tagged (a git tag or a GitHub release points at it), promoted (pushed to the Coder server as the active template version, or carried from `integration` into `master`), tested on real work (a dated record shows a run on real work), or broadly adopted (a counted pattern, not an impression). A merge is never treated as a rollout.
3. **The statement about November is shown as operating history.** Ryan confirmed that November was when work moved from directing agents one by one to working through coordinators, and when Gundy, William and Phillippe joined. The repositories cannot show a change of habit. What they can show is dated and set beside it in section 4, beat 7. The repositories spell the third name "Philippe".
4. **Effects are claimed only as far as the evidence goes.** Where a result came from one run, one host or a small sample, the report says so. "Reasonable inference" is labelled as an inference. No speed claim is made studio-wide.

Three limits apply to everything below.

- **The record is thinner for February to early May.** IronClaude's fork deleted its changelog on 2026-03-23 and restored one on 2026-05-13, and most pull request bodies of that stretch are empty templates. The "why" for those months rests on planning documents, which say what was intended.
- **Nothing counts adoption.** Neither repository holds a count of how many people used a change. "Broadly adopted" appears only where a pattern was counted.
- **Agents commit under people's accounts.** A merge opened under `ironbelly` or `clayphi` may have been opened by a person or by an agent on their behalf. The data cannot tell them apart.

Supporting files sit next to this report: `milestone-evidence.csv` (one row per milestone), `monthly-pr-activity.csv` (merged pull requests per month for the two repositories) and `monthly-pr-activity-by-author.csv` (the same merges by GitHub account across six repositories).

Codegraph: index_state=fresh, checked_at=2026-12-08T19:11:35Z; degraded: none

## 1. The January baseline

To see what changed, start with what a person actually had to do on January 1.

### IronClaude in January: a copy of someone else's framework

The fork was an unchanged copy of upstream SuperClaude version 4.2.0. Its first commit by an Ironbelly author is on 2026-01-27 ([pull 1](https://github.com/IronbellyOrg/IronClaude/pull/1)); before that date every author on the main line is an upstream contributor. The last upstream release, 4.2.0, landed on 2026-01-18.

What that copy gave a person:

- **30 slash commands**, each a short instruction file for one kind of work (plan, design, debug, review a specification).
- **20 agent definitions**, single-purpose helpers such as a security engineer or a root-cause analyst.
- **One skill**, and **one hook** (a session-start script).
- **A three-step discipline in prose**: check your confidence before starting, check yourself afterwards, learn from errors. These were prompts, not a tool that watched a session.

Measured negatives, from a search of that commit: the word "worktree" appears 0 times (no rule about working in parallel copies of the repository), "swarm" 0 times, and neither Auggie nor codegraph is mentioned at all. "Orchestration" appeared 43 times, but as a word for choosing tools inside one session, not for coordinating several sessions.

What review was. `/sc:reflect` was a prompt for the same session to look back at its own work. `/sc:spec-panel` asked one session to act as a panel of named experts. `/sc:spawn` told the session to split a job and hand pieces to helpers inside that same session, while the person watched one terminal.

What Ironbelly had added by January 1: nothing that was in the repository. The first commit shows work in progress that had lived outside it: three skills and 101 planning documents, 54,705 lines in one commit.

### What a person did by hand on the IronClaude side

1. **Wrote the plan, the tasklist and the execution prompt, or pasted them between sessions.** Plans were written in one session and saved as files for the next.
2. **Watched, interrupted and re-specified.** Issue 2, filed on 2026-01-28, the day after the first merge, records it in the owner's own words: "Use Serena and /sc:analyze to determine how much of the tasklist functionality (if any) was implemented before I interrupted the agent" ([issue 2](https://github.com/IronbellyOrg/IronClaude/issues/2)). The agent had run further than the person wanted.
3. **Asked for the review, and checked that its findings were real.** The same issue asks for review milestones to be added, and for findings to be "validated and verified through adversarial debate". That was a request, not a feature.
4. **Opened, watched and merged the pull request with no tool's help.** Most pull request bodies of the first months are an untouched template. [Pull 4](https://github.com/IronbellyOrg/IronClaude/pull/4) has an empty Japanese template; [pull 7](https://github.com/IronbellyOrg/IronClaude/pull/7) has the body "q".
5. **Carried the instruction weight.** About 105,641 bytes of instruction files, roughly 26,410 tokens, loaded on every session start before any work began.

### Coder in January: a machine each person set up

The workspace was one template in use, AIDev01, built in four days in July 2025. It received four small fixes in 2026 and no other change. An older template folder, VSCode-Advanced, still existed until it was deleted as obsolete on 2026-05-21. Nothing in the Coder repository changed between 2025-07-17 and 2026-03-13.

What AIDev01 did well: it kept the home folder and Docker images on persistent storage, so files survived a restart.

### What a person did by hand on the Coder side

1. **Created a private GitHub repository to hold their keys.** The README calls it a hard prerequisite. They put a file named `.env` in it with API keys and a GitHub token in plain `KEY=VALUE` lines.
2. **Created a personal access token** with read access to their repositories.
3. **Typed three values into the create form every time**: the dotfiles repository address, the token, and a workspace password.
4. **Waited while the machine fetched tools from the internet at every boot.** The base image had no version lock, so two workspaces built on different days could differ.
5. **Checked by hand that it worked**, by running a validation script and reading log files.

Weaknesses that were present in January and fixed later in the year: the token was printed into a plain log file at every boot (fixed 2026-09-19), a failed checkout left a half-finished folder, and creating a workspace failed with network timeouts until 2026-03-13.

### The two products in January

They were not linked. IronClaude was a package a person installed. Coder installed a forerunner of it, SuperClaude, at boot from the Python package index, unpinned, so each person got whatever version the index served that morning. No machine carried a change from one repository to the other.

Sources: `findings/ironclaude-h1.md` sections 2 and 3; `findings/coder.md` sections 2 to 4; `findings/integration.md` section 1.1.

## 2. Timeline at a glance

A continuous month-by-month line. Each row names the side that changed: how work was directed or checked (IronClaude), or where it could run, how reliably, and how it could resume (Coder). "S" is the evidence status: P proposed, M merged, T tagged, PR promoted, RW tested on real work, BA broadly adopted. Full source links for every row are in `milestone-evidence.csv`.

| Date | Side | What happened | S |
|---|---|---|---|
| 2026-01-18 | IronClaude | Last upstream release, 4.2.0, reaches the fork | T (upstream) |
| 2026-01-27 | IronClaude | First Ironbelly merge: a plan generator, two more skills and 101 planning documents ([pull 1](https://github.com/IronbellyOrg/IronClaude/pull/1)) | M |
| 2026-01-28 | IronClaude | Owner files what is wrong with it ([issue 2](https://github.com/IronbellyOrg/IronClaude/issues/2)); the issue sets the agenda for five months | P |
| 2026-01-28 | Coder | The problems of AIDev01 are written down; the document reaches the repository on 2026-04-18 | P |
| 2026-02-13 | IronClaude | Always-loaded instructions halved, 163,324 to 80,827 bytes ([pull 4](https://github.com/IronbellyOrg/IronClaude/pull/4)) | M |
| 2026-02-21 | IronClaude | The adversarial debate's specification and planning records merge ([pull 5](https://github.com/IronbellyOrg/IronClaude/pull/5)); its command file reaches the main line on 2026-03-03 inside [pull 6](https://github.com/IronbellyOrg/IronClaude/pull/6) | M (debate records were common in release plans by March; the exact share is unresolved, see section 6) |
| 2026-02-25 | IronClaude | A prompt is tested on two models with a fixed set of cases, 8 of 8 | RW (author's own run) |
| 2026-03-03 | IronClaude | The sprint runner: a program runs a tasklist with one fresh session per phase (11 files, [pull 6](https://github.com/IronbellyOrg/IronClaude/pull/6), merged 2026-03-03) | M |
| 2026-03-13 | Coder | Provider version pinned to stop network timeouts on workspace start ([commit](https://github.com/IronbellyOrg/Coder/commit/00c5672f)) | PR |
| 2026-03-06 to 03-21 | IronClaude | Releases get smaller and get gates; the runner's own release stops part way | M |
| 2026-04-18 and 04-20 | Coder | Planning for the replacement template is committed | P |
| 2026-04-22 | IronClaude | Each phase must leave a written checkpoint ([pull 28](https://github.com/IronbellyOrg/IronClaude/pull/28), merged 2026-04-30) | M |
| 2026-04-28 | IronOrca | Orca's inter-agent orchestration is written, by upstream contributors, not Ironbelly | T (upstream tag) |
| 2026-05-13 | IronClaude | Freshness hooks: an edit to a file not read in the last 30 minutes is refused ([pull 32](https://github.com/IronbellyOrg/IronClaude/pull/32)) | RW |
| 2026-05-17 | IronClaude | First written quality policy of the fork, which lets old test failures stay | M |
| 2026-05-18 | IronClaude | Tag `v3.9` says "GA Release" but sits on a pull request closed unmerged the same day ([pull 50](https://github.com/IronbellyOrg/IronClaude/pull/50)) | T (not promoted) |
| 2026-05-20 | Coder | First commit of AIDev02 on the main line ([commit](https://github.com/IronbellyOrg/Coder/commit/ca18d658)) | M |
| 2026-05-21 and 05-27 | IronClaude | Troubleshoot and reflect rebuilt so review is no longer the session grading itself ([pull 70](https://github.com/IronbellyOrg/IronClaude/pull/70), [pull 95](https://github.com/IronbellyOrg/IronClaude/pull/95)) | RW for troubleshoot (6 test cases, the author's own run); M for reflect |
| 2026-05-26 | Both | IronClaude is baked into the workspace image at one fixed commit, and a daily watch opens an update when it moves ([Coder pull 31](https://github.com/IronbellyOrg/Coder/pull/31)) | PR |
| 2026-05-27 | Coder | The daily watch runs for the first time | M |
| 2026-06-04 | IronClaude | Review gates wired into both plan pipelines; an interrupted run resumes by itself; version 4.3.5 ([pull 138](https://github.com/IronbellyOrg/IronClaude/pull/138), [pull 124](https://github.com/IronbellyOrg/IronClaude/pull/124)) | M, RW |
| 2026-06-12 | IronClaude | The pull request monitor: the session that opened a pull request sees it through review ([pull 162](https://github.com/IronbellyOrg/IronClaude/pull/162)) | M (a commit title says its first fixes were on its own pull request; no dated run record) |
| 2026-06-16 | Coder | IronClaude is found 93 commits out of date in the image: the daily watch had failed silently for three weeks ([pull 83](https://github.com/IronbellyOrg/Coder/pull/83)) | M |
| 2026-06-18 | Both | First automatic IronClaude update merges ([Coder pull 91](https://github.com/IronbellyOrg/Coder/pull/91)); 58 more follow by December 8, 59 in all | M |
| 2026-06-22 | Coder | Tag `aidev02-v1.0` | T |
| 2026-06-28 | Coder | The watch proves a new version installs before it opens a mergeable update ([pull 108](https://github.com/IronbellyOrg/Coder/pull/108)) | M |
| 2026-07-01 to 07-07 | IronClaude | A burst of review hardening ([pull 213](https://github.com/IronbellyOrg/IronClaude/pull/213)), then no merge until 2026-09-11 | M |
| 2026-07-06 | Coder | A report finds the startup script was written but never connected; the sign-off had dropped the finding | P (a finding) |
| 2026-07-08 | Coder | The startup script is connected, so a new workspace sets up its home folder ([pull 125](https://github.com/IronbellyOrg/Coder/pull/125), [pull 127](https://github.com/IronbellyOrg/Coder/pull/127)) | M |
| 2026-07-09 | Coder | Tag `aidev02-v2-m2`; it does not contain the startup fix | T |
| 2026-08-03 | Coder | A real workspace is started from a pull request's own code, before merge ([pull 139](https://github.com/IronbellyOrg/Coder/pull/139), [pull 141](https://github.com/IronbellyOrg/Coder/pull/141)) | M |
| 2026-08-04 to 09-10 | Both | No merge in Coder; none in IronClaude from 2026-07-08 to 2026-09-11. No source says why | none |
| 2026-09-11 | Both | Work resumes in both repositories on the same day | M |
| 2026-09-18 | Coder | Orca enters the workspace image, opt-in ([pull 168](https://github.com/IronbellyOrg/Coder/pull/168)) | M |
| 2026-09-19 | Coder | AIDev01's token leak into the boot log is stopped ([pull 180](https://github.com/IronbellyOrg/Coder/pull/180)) | M |
| 2026-09-24 | IronClaude | `/sc:implement` rewritten with a per-task check against its acceptance criteria ([pull 238](https://github.com/IronbellyOrg/IronClaude/pull/238)) | M |
| 2026-09-24 and 09-25 | Coder | Coder user secrets replace the dotfiles repository and token fields ([pull 196](https://github.com/IronbellyOrg/Coder/pull/196)); the workspace runs IronClaude's install step at session start ([pull 207](https://github.com/IronbellyOrg/Coder/pull/207)); named, resumable sessions arrive ([pull 222](https://github.com/IronbellyOrg/Coder/pull/222)) | PR, PR, M |
| 2026-09-28 | Coder | A release may only promote the candidate proven for exactly the merged code ([pull 249](https://github.com/IronbellyOrg/Coder/pull/249)); 146 promotions follow to December 8 | PR |
| 2026-10-02 | Coder | A default changed centrally reaches every running workspace within the hour ([pull 282](https://github.com/IronbellyOrg/Coder/pull/282)) | M |
| 2026-10-08 and 10-09 | Coder | Sysbox becomes the default runtime; two profiles replace four ([pull 311](https://github.com/IronbellyOrg/Coder/pull/311), [pull 322](https://github.com/IronbellyOrg/Coder/pull/322)) | M, PR |
| 2026-10-09 | Coder | Orca's coordination skills are installed with no click; Orca is the default profile ([pull 321](https://github.com/IronbellyOrg/Coder/pull/321)) | PR |
| 2026-10-16 | IronClaude | One routing guide says which tool to use when ([pull 265](https://github.com/IronbellyOrg/IronClaude/pull/265)) | M |
| 2026-10-22 | IronClaude | `/sc:implement` gets a severity model: only a confirmed blocking finding fails a task ([pull 277](https://github.com/IronbellyOrg/IronClaude/pull/277)); final form 2026-10-25 ([pull 297](https://github.com/IronbellyOrg/IronClaude/pull/297)) | M |
| 2026-10-23 | IronClaude | `/sc:pr-submit` defaults to level 3 and reads its target from `origin` first ([pull 285](https://github.com/IronbellyOrg/IronClaude/pull/285), [pull 287](https://github.com/IronbellyOrg/IronClaude/pull/287)) | M |
| 2026-10-25 | Coder | The editor and Orca recover after an update ([pull 381](https://github.com/IronbellyOrg/Coder/pull/381)) | M |
| 2026-10-27 and 11-03 | Coder | IronClaude issue 323 is carried out in numbered steps; codegraph replaces codebase-memory and Serena ([pull 420](https://github.com/IronbellyOrg/Coder/pull/420), [pull 436](https://github.com/IronbellyOrg/Coder/pull/436)) | M |
| 2026-10-30 and 10-31 | IronClaude | codegraph replaces the two older code lookup tools ([pull 329](https://github.com/IronbellyOrg/IronClaude/pull/329), [pull 336](https://github.com/IronbellyOrg/IronClaude/pull/336)) | M |
| 2026-10-30 and 10-31 | IronClaude | The problem statements behind November are filed: the issue watcher ([issue 331](https://github.com/IronbellyOrg/IronClaude/issues/331)), the orchestrator ([issue 339](https://github.com/IronbellyOrg/IronClaude/issues/339), "overwhelming ... above 5-6 concurrent sessions") | P |
| 2026-11-02 | IronClaude | Release v5.0.0: codegraph replaces codebase-memory and Serena; minor findings never fail a review; loops capped at two fix cycles ([release](https://github.com/IronbellyOrg/IronClaude/releases/tag/v5.0.0)) | T |
| 2026-11-03 | Coder | A workspace stops cleanly, so agents are not paused after a restart ([pull 442](https://github.com/IronbellyOrg/Coder/pull/442)); transcripts kept 90 days ([pull 441](https://github.com/IronbellyOrg/Coder/pull/441)) | M |
| 2026-11-04 to 11-07 | IronClaude | The worker contract: commands run unattended and leave a result file ([pull 368](https://github.com/IronbellyOrg/IronClaude/pull/368), [pull 411](https://github.com/IronbellyOrg/IronClaude/pull/411), [pull 422](https://github.com/IronbellyOrg/IronClaude/pull/422)); an issue claim launches an agent in a worktree ([pull 425](https://github.com/IronbellyOrg/IronClaude/pull/425)) | RW (live checks on 2026-11-04), M |
| 2026-11-04 and 11-05 | Both | William first appears in an IronClaude document on November 4 and Gundy and Philippe on November 5 ([pull 377](https://github.com/IronbellyOrg/IronClaude/pull/377), [pull 303](https://github.com/IronbellyOrg/IronClaude/pull/303)); every `claude` call in the workspace goes through the session tool on November 5 ([pull 458](https://github.com/IronbellyOrg/Coder/pull/458)) | M |
| 2026-11-08 | IronClaude | Every worktree is created with an agent in it; the issue watcher poller; a guard on what a launched agent may do ([pull 449](https://github.com/IronbellyOrg/IronClaude/pull/449), [pull 447](https://github.com/IronbellyOrg/IronClaude/pull/447), [pull 432](https://github.com/IronbellyOrg/IronClaude/pull/432)) | M |
| 2026-11-14 | IronClaude | The read-only sweep: one report of every session ([pull 539](https://github.com/IronbellyOrg/IronClaude/pull/539)) | M |
| 2026-11-17 | IronClaude | The watcher hands a claimed issue to the coordinator ([pull 591](https://github.com/IronbellyOrg/IronClaude/pull/591)); findings graded by consequence ([pull 582](https://github.com/IronbellyOrg/IronClaude/pull/582)) | M (the first design never ran live) |
| 2026-11-18 | IronClaude | Release v6.0.0 removes six command-line groups, 12 commands and 5 skills ([release](https://github.com/IronbellyOrg/IronClaude/releases/tag/v6.0.0)) | T |
| 2026-11-18 | Coder | Decision recorded: every project gets a coordinator ([issue 516](https://github.com/IronbellyOrg/Coder/issues/516)); until then "one hand-opened Orca session" was the only one | P |
| 2026-11-19 | IronClaude | Release v6.1.0 removes the task-file route and 9 skills; one route remains, `/sc:workflow` then `/sc:implement` ([release](https://github.com/IronbellyOrg/IronClaude/releases/tag/v6.1.0)) | T |
| 2026-11-19 to 11-20 | IronClaude | A second coordinator design merges and is rolled back ([pull 700](https://github.com/IronbellyOrg/IronClaude/pull/700)); the same rollback restores the handoff design that an earlier pull request had deleted that day ([pull 682](https://github.com/IronbellyOrg/IronClaude/pull/682)); `/sc:closeout` and the zero-setup watcher merge ([pull 683](https://github.com/IronbellyOrg/IronClaude/pull/683), [pull 707](https://github.com/IronbellyOrg/IronClaude/pull/707)) | M |
| 2026-11-20 to 11-22 | Both | The run-evidence archive starts: a retired workspace's working files are saved before removal ([IronClaude pull 711](https://github.com/IronbellyOrg/IronClaude/pull/711)) | RW (122 folders from four repositories saved by December 8) |
| 2026-11-23 | Both | The workspace creates one coordinator per project ([Coder pull 525](https://github.com/IronbellyOrg/Coder/pull/525)); the issue watcher runs from a timer ([pull 523](https://github.com/IronbellyOrg/Coder/pull/523)); the Coordinator worktree for IronClaude is created | RW (five projects had one by 2026-11-27) |
| 2026-11-23 and 11-24 | IronClaude | Two new accounts merge their first pull requests: `IB-Lea` and `swill-ib` | M |
| 2026-11-25 | IronClaude | Branch protection rulesets for `master`, `integration` and release tags ([pull 831](https://github.com/IronbellyOrg/IronClaude/pull/831)) | M (whether switched on is unverified) |
| 2026-11-26 | IronClaude | Feature work moves to the `integration` branch; the release path from `integration` to `master` is written down ([pull 866](https://github.com/IronbellyOrg/IronClaude/pull/866)); the watcher's ship gate opens ([pull 851](https://github.com/IronbellyOrg/IronClaude/pull/851)) | M, RW |
| 2026-11-26 | IronOrca | Idle agents sleep by default, and a coordinator stays awake while a worker needs it ([pull 12](https://github.com/IronbellyOrg/IronOrca/pull/12)) | M |
| 2026-12-01 | IronClaude | One Orca Run per project; the spec-panel stop-rule is computed by a script ([pull 1012](https://github.com/IronbellyOrg/IronClaude/pull/1012), [pull 1035](https://github.com/IronbellyOrg/IronClaude/pull/1035)) | M |
| 2026-12-02 | Coder | One monitor opens its first pull requests for every pinned outside component ([pull 556](https://github.com/IronbellyOrg/Coder/pull/556)) | M |
| 2026-12-03 | IronClaude | `/sc:coordinator` and its protocol skeleton reach the main line ([pull 1124](https://github.com/IronbellyOrg/IronClaude/pull/1124)); the review panel becomes the default second review tier ([pull 1110](https://github.com/IronbellyOrg/IronClaude/pull/1110)) | M |
| 2026-12-03 to 12-08 | Both | Three gaps between the repositories stay open: the coordinator does not load the new skill ([Coder issue 566](https://github.com/IronbellyOrg/Coder/issues/566)), a new project got no watcher config ([issue 598](https://github.com/IronbellyOrg/Coder/issues/598)), coordinator sessions are not named as decided ([issue 552](https://github.com/IronbellyOrg/Coder/issues/552)) | P (open) |
| 2026-12-08 | IronClaude | `master` is brought level with `integration` through two release pull requests, with no new tag ([pull 1229](https://github.com/IronbellyOrg/IronClaude/pull/1229), [pull 1248](https://github.com/IronbellyOrg/IronClaude/pull/1248)) | PR |

Three quiet stretches, stated plainly:

- **January to April in Coder:** one one-line fix (2026-03-13) and two planning commits. The workspace was not worked on.
- **February to early May in IronClaude:** busy by effort, thin by record. Fifteen March pull requests carry 400 to 1,100 files each, and their bodies are mostly empty templates.
- **Summer in both:** no merge in IronClaude from July 8 to September 11 and in Coder from August 4 to September 10. No document in either repository says why. Work resumed in both on September 11.

## 3. Monthly pull request activity

Distinct pull requests merged per UTC calendar month, by merge date, all target branches. December is partial: it counts merges through 19:33 UTC on December 8.

| Month | IronClaude merged PRs | Coder merged PRs | Combined | Full or partial | Coverage note |
|---|---|---|---|---|---|
| 2026-01 | 1 | 0 | 1 | Full | Exact |
| 2026-02 | 3 | 0 | 3 | Full | Exact |
| 2026-03 | 15 | 0 | 15 | Full | Exact |
| 2026-04 | 7 | 0 | 7 | Full | Exact |
| 2026-05 | 76 | 31 | 107 | Full | Exact |
| 2026-06 | 90 | 33 | 123 | Full | Exact |
| 2026-07 | 18 | 18 | 36 | Full | Exact |
| 2026-08 | 0 | 9 | 9 | Full | Exact. IronClaude had no merge at all. |
| 2026-09 | 24 | 91 | 115 | Full | Exact |
| 2026-10 | 67 | 108 | 175 | Full | Exact |
| 2026-11 | 282 | 78 | 360 | Full | Exact |
| 2026-12 (through Dec 8) | 174 | 19 | 193 | Partial | Exact as of 19:33 UTC on December 8. GitHub's search index lacks IronClaude PR 1216, so a search-only count reads 173. |
| **2026 total** | **757** | **387** | **1,144** | | |

Every month is exact. Three GitHub sources were compared for each month: a month-by-month search, a full list of merged pull requests taken with no date filter, and per-repository control totals. They agree in 23 of the 24 repository-months. The one exception is IronClaude in December, where the search index is missing one merged pull request and the full list is the source.

### The same merges by GitHub account, across six repositories

The organization has 59 repositories. The ones counted here are the six that exist as checkouts on this workspace: IronClaude, Coder, IronOrca, IronFlow, Ironbrain and Ironeye. They are not six equal projects. IronClaude and Coder hold 1,146 of the merges in this table; the four others hold 27. This table was taken at 20:26 UTC on December 8, so its IronClaude and Coder totals are one higher each than the table above (IronClaude 758, Coder 388 in 2026).

| Account | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | 2026 total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ironbelly | 1 | 3 | 15 | 6 | 107 | 114 | 30 | 3 | 98 | 101 | 222 | 157 | 857 |
| clayphi | 0 | 0 | 0 | 0 | 0 | 4 | 1 | 0 | 6 | 67 | 104 | 32 | 214 |
| IB-Lea | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 1 | 15 |
| swill-ib | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 2 | 7 |
| alirezaftz | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| **People's accounts, combined** | **1** | **3** | **15** | **7** | **107** | **118** | **31** | **3** | **104** | **168** | **345** | **192** | **1,094** |
| app/github-actions (a bot) | 0 | 0 | 0 | 0 | 0 | 5 | 5 | 6 | 11 | 13 | 24 | 1 | 65 |
| app/ironbelly-upstream-monitor (a bot) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 14 |
| **All accounts, combined** | **1** | **3** | **15** | **7** | **107** | **123** | **36** | **9** | **115** | **181** | **369** | **207** | **1,173** |

The tables cover six repositories: the six named above. The sixth, Ironeye, has 18 merges in the period (4 in October, 2 in November, 12 in December, all under `ironbelly`). Its list was saved with the others and is inside every total, so it is shown as a column rather than left out of a table that counts it.

Where each account's merges went:

| Account | IronClaude | Coder | IronOrca | IronFlow | Ironbrain | Ironeye | Total |
|---|---|---|---|---|---|---|---|
| ironbelly | 587 | 248 | 1 | 0 | 3 | 18 | 857 |
| clayphi | 149 | 61 | 3 | 1 | 0 | 0 | 214 |
| IB-Lea | 15 | 0 | 0 | 0 | 0 | 0 | 15 |
| swill-ib | 6 | 0 | 0 | 1 | 0 | 0 | 7 |
| alirezaftz | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| app/github-actions (a bot) | 0 | 65 | 0 | 0 | 0 | 0 | 65 |
| app/ironbelly-upstream-monitor (a bot) | 0 | 14 | 0 | 0 | 0 | 0 | 14 |
| **All accounts** | **758** | **388** | **4** | **2** | **3** | **18** | **1,173** |

What this table is and is not:

- **It counts accounts, not confirmed people.** Agents open pull requests under a person's account unless they use a bot account, so "ironbelly" means merges opened under that account. No source maps `IB-Lea` or `swill-ib` to the people named in the November statement.
- **Approval stayed with two accounts.** Since October 1, `ironbelly` merged 426 IronClaude pull requests and `clayphi` 94; the two new accounts merged 1 between them.

### What the headline counts hide

A spike tells us where to look, not how much value shipped. Three classes of merge change the reading, and the rules that define them are in `findings/pr-data/count_prs.py` so they can be re-run.

**Coder: automation and maintenance**

| Month | Total | Automated | Other maintenance | Work, once both are removed |
|---|---|---|---|---|
| 2026-05 | 31 | 0 | 21 | 10 |
| 2026-06 | 33 | 5 | 15 | 13 |
| 2026-07 | 18 | 5 | 4 | 9 |
| 2026-08 | 9 | 6 | 1 | 2 |
| 2026-09 | 91 | 11 | 15 | 65 |
| 2026-10 | 108 | 14 | 17 | 77 |
| 2026-11 | 78 | 27 | 6 | 45 |
| 2026-12 (through Dec 8) | 19 | 14 | 2 | 3 |
| **2026** | **387** | **82** | **81** | **224** |

82 of Coder's 387 merges (21 percent) were opened by automation, almost all one-line version bumps. In December 14 of 19 were automated, so "19 merges in eight days" does not mean the pace of people's work held up. Pull requests opened by people fell from 95 in October to 54 in November to 5 in December.

**IronClaude: maintenance and release merges**

| Month | Total | Promotion or merge-back | Other maintenance | Work, once both are removed |
|---|---|---|---|---|
| 2026-05 | 76 | 0 | 24 | 52 |
| 2026-06 | 90 | 0 | 18 | 72 |
| 2026-07 | 18 | 0 | 6 | 12 |
| 2026-09 | 24 | 0 | 3 | 21 |
| 2026-10 | 67 | 0 | 17 | 50 |
| 2026-11 | 282 | 7 | 102 | 173 |
| 2026-12 (through Dec 8) | 174 | 5 | 71 | 98 |
| **2026** | **757** | **12** | **241** | **504** |

No automation opened any merged IronClaude pull request. November's 282 becomes 173 once maintenance and release merges come out, and December's 174 becomes 98. The rise is real but smaller than the headline.

### What the changes in volume point at

- **May and June 2026 (IronClaude, 7 then 76 then 90).** The merging method changed: from mid-May almost every pull request is squash-merged, so one pull request is one commit. One account did almost all of it: `ironbelly` authored 76 of 76 in May and 86 of 90 in June. This is the month the gates and the evidence validators landed (section 4, beat 3).
- **August 2026 (IronClaude 0, Coder 9).** A real pause in both repositories, with no stated cause. All 9 Coder merges fell on one day, August 3, and the change that day (test the real workspace before merge) is one of the year's more important ones.
- **September and October 2026 (Coder, 9 then 91 then 108).** Three things, all visible in the records: work on Orca inside the workspace (the `orca` scope is the largest from September: 23 and 31 work-class pull requests), a second regular author (`clayphi`'s first Coder merge is 2026-10-02), and more automation. Human-authored pull requests were 80 in September and 94 in October, so the rise is people's work, not automation. September's 423 commits include 76 that change only planning and record folders.
- **November 2026 (IronClaude 282).** Four causes, not one:
  1. more accounts: `clayphi` 90 merges, and `IB-Lea` and `swill-ib` first merge on November 23 and 24;
  2. one pull request per issue became the pattern: 0 of 67 in October, 83 of 282 in November, 161 of 174 in December;
  3. records began to ship as their own pull requests: `docs` titles went from 8 in October to 76 in November and 71 in December;
  4. the 6.0.0 clean-up and the move of the working target from `master` to `integration`.
  
  Work-class pull requests also rose (21, 50, 173), so part of the rise is more work merged. The data cannot say how much of that is new work and how much is the same work in smaller pieces.
- **December 2026 (193 in eight days).** 154 of the 193 fell on December 1 to 4, 8 on the weekend, and 31 on December 7 and 8. Eight days is too few to compare with a full month.

What the counts do not show, in any month: value, size or difficulty (a one-line version bump and a 2,000-file change each count as one); work done without a merge (issues, reviews, debates, abandoned attempts); the same work counted more than once (a release merged, reverted and merged again counts three times, which is what happened to 6.1.0); and whether merged work was ever used. Few pull requests are abandoned: about 28 closed without merging in IronClaude and 65 in Coder, against 756 and 390 merged.

Sources: `findings/monthly-pr-activity.md` (sections 2 to 8), `findings/coder.md` section 12, `findings/pr-data/count_by_author.py` and the lists under `findings/pr-data/by-author/`.

## 4. The history, beat by beat

The year divides into eight beats. They do not line up with releases or month ends. Each beat says what was holding work back, what changed on each side when relevant, what that made possible, and how it set up the next change.

### Beat 1. January to February: a copied framework starts to answer its own feedback (IronClaude)

**What was holding work back.** The framework was someone else's, and its review was the session grading itself. The first Ironbelly release, a plan generator, was re-specified after one day. The owner's issue of 2026-01-28 asked for three things the copy could not do: review built into a plan, review findings checked by adversarial debate, and the plan separated from its tasklist.

A second constraint was weight. About 163,324 bytes of instruction files loaded on every session start.

**What changed.** Two attacks in February, on weight and on trust.

- On 2026-02-13 the always-loaded instructions were halved, to 80,827 bytes ([pull 4](https://github.com/IronbellyOrg/IronClaude/pull/4)). The method was to merge small instruction files and remove references: load only when needed.
- On 2026-02-21 the adversarial debate's specification merged ([pull 5](https://github.com/IronbellyOrg/IronClaude/pull/5)); its command file reached the main line on 2026-03-03, inside the pull request that brought the runner ([pull 6](https://github.com/IronbellyOrg/IronClaude/pull/6)). It takes 2 to 10 documents, finds where they disagree, runs a debate between advocates, scores them and merges the best of the rest into the strongest. Its own specification names the target in one sentence: "weeding out hallucinations and sycophantic agreement".

**What it made possible.** A plan could be written several times by different models, argued over and merged, with the record kept. The record survives: the v3.0 plan of 2026-03-19 was produced by a two-model debate in which "Haiku conceded in Round 3 that 'task IDs are necessary for tooling'". A plan decision had a traceable reason.

**How it spread.** The research file counted release plans on the main line that hold a debate record and found the habit common by March: 1 of 10 plans first added in February, 30 of 37 in March. An independent reviewer could not reproduce those two figures from the counting rule the file states, and got a smaller share (24 of 44 for March, 0 of 9 for February), because the rule is ambiguous about which folders count. The direction is not in doubt: the one February plan with a record, the roadmap generator's own third version, was planned by debate three days after the tool merged. The exact share is unresolved.

**How it set up the next change.** The same problem (helpers agree too readily) and the same fix (different model classes plus an independent checker) were reused for troubleshoot and reflect in May. Attention also moved from "which plan is best" to "is the plan true to its specification", which is what March built.

**Limit.** That debate reduced wrong statements in plans is not measured here. The figures in its specification are cited from outside research.

### Beat 2. March to June: a program runs the plan, and the plan gets gates (IronClaude)

**What was holding work back.** A person drove each step. A throwaway shell script, `execute-sprint.sh`, ran each phase of a tasklist in a fresh session, and it defaulted to skipping permission checks.

**What changed, in order.**

1. **A runner.** The first 11 files of `superclaude sprint` were written on a branch on 2026-03-02 and reached the main line when [pull 6](https://github.com/IronbellyOrg/IronClaude/pull/6) merged on 2026-03-03: read a tasklist, start a fresh session per phase, show a dashboard, record a result per phase. Design to first code took about five days.
2. **A failure that shaped the method.** The runner's own release stopped part way on 2026-03-15. Its diagnostic file shows the cause: the agent had finished the work ("All 11 acceptance criteria commands pass") and was writing its result file when the session ended after 114 turns with "Prompt is too long". The work was done and could not be handed over, because one session had grown too large.
3. **Smaller releases and gates.** Within days, a release-split tool (2026-03-18) and a static check that the pipeline's pieces were really connected ([pull 17](https://github.com/IronbellyOrg/IronClaude/pull/17)). A worktree design was proposed for that release and rejected inside the plan review, with a reason: the files the checker agents needed were not tracked by git, so separate copies would not have contained them.
4. **Checkpoints.** On 2026-04-22 four waves of work in one day made a phase unable to pass without a written checkpoint, added a way to rebuild a missing one from evidence files, and gave the runner a plain-language summary pane ([pull 28](https://github.com/IronbellyOrg/IronClaude/pull/28), merged 2026-04-30).
5. **The session enforces its own rules.** On 2026-05-13 seven hook scripts made "re-read before you cite" a rule a program enforces: an edit to a file not read in the last 30 minutes is refused ([pull 32](https://github.com/IronbellyOrg/IronClaude/pull/32)). The commit records that the gate "organically caught Write attempts during this session's own work".
6. **Review stops being self-review.** On 2026-05-21 troubleshoot was rebuilt with an evidence validator that re-reads every cited line and drops the ones that do not hold, and a grader that scores a hypothesis without seeing how it was formed ([pull 70](https://github.com/IronbellyOrg/IronClaude/pull/70)). On 2026-05-27 reflect was rebuilt the same way, with reviewers on different model classes ([pull 95](https://github.com/IronbellyOrg/IronClaude/pull/95)). On 2026-06-04 those checks became gates in both plan pipelines ([pull 138](https://github.com/IronbellyOrg/IronClaude/pull/138)).
7. **Test results written into the record.** From 2026-05-20 commits began to carry pass counts and negative tests. By a keyword count, commit messages that report test evidence went from 0 matching lines in April to 94 in May. It is a count of lines that match, not of tests, and it shows a change of habit.
8. **The pull request is watched and repaired.** On 2026-06-12 the `/sc:pr-submit` monitor merged ([pull 162](https://github.com/IronbellyOrg/IronClaude/pull/162)). After a pull request is opened, the session polls for the automated reviews, grades the findings, fixes them and pushes. A commit title says five automated review findings on that pull request were addressed, which suggests the monitor's first use was on the pull request that built it; no dated run record of that exists.

**What it made possible.** A person could point at a tasklist, walk away and come back to a log. A review's verdict no longer rested on the worker's own judgement. The last hand-run step of a change, seeing a pull request through review, could be handed to the session that opened it.

**Before and after: a review that passed without checking.** Before, a review was the same session looking at its own work. After, a report with an unsupported file-and-line citation has the citation removed before it is final.

**Failures and reversals inside the beat.**

- The runner's first releases failed part way, and the "cli-portify" effort went through four versions in nine days (2026-03-08 to 03-16).
- A TDD skill refactor was archived on 2026-04-13 with the words "archiving this as it is a deadend".
- The brainstorm rebuild of 2026-05-25 lost behaviour an earlier test round had proved valuable; it was repaired two days later, when the fixed test set was re-run and the reported score went from 73.87 to 82.42 percent across 8 cases.
- The first version of the pull request monitor never advanced. A push does not make the automated reviewer look again, so the loop waited for a review that never came ([pull 174](https://github.com/IronbellyOrg/IronClaude/pull/174), 2026-06-15).
- A planned file-change watcher "silently watched nothing" and was removed before release.
- The runner crashed in four ways once it was used hard, and the four fixes merged between 2026-06-17 and 06-19: a render-thread crash, an account running out mid-run, two runs colliding on shared state, and a turn budget that had to be reset per phase.

**The counterweight.** All this time the repository's own test suite was not green, by written agreement. The "rot-budget rule" of 2026-05-17 allowed existing failures to stay and called itself "social convention, NOT a CI-enforced gate" ([pull 41](https://github.com/IronbellyOrg/IronClaude/pull/41)). The gates were for the work the framework does for a person, not yet for the framework's own code.

**A tag that is not a release.** `v3.9` (2026-05-18) says "GA Release", but it sits on a commit of a pull request that was closed unmerged the same day ([pull 50](https://github.com/IronbellyOrg/IronClaude/pull/50); the pull request gained one more commit after the tagged one). It is not on the main line and has no GitHub release.

**How it set up the next change.** Two ways. First, the tools were now used enough to break in ways a plan had not predicted, and the owner's own summary of 2026-06-22 named what was still missing: "good phase reflect gates, good QA task gates, the next step would be TDD driven release test-gates" ([issue 201](https://github.com/IronbellyOrg/IronClaude/issues/201)). Second, none of this had reached anyone outside the repository. The framework was still a package a person installed by hand, which is the problem the Coder side solved next.

### Beat 3. May to July: the workspace is rebuilt so it comes out the same every time (Coder)

**What was holding work back.** AIDev01 was a machine that depended on what was installed by hand and what the internet served that morning. The reasons for replacing it were written down on 2026-01-28: a privileged container, a personal token stored in the container environment, "network-dependent initialization", "no retry logic for failed installations", and a boot built from many small services with "difficult debugging of initialization".

**What changed.**

- **A new template, AIDev02.** Its first commit on the main line is 2026-05-20, bringing 1,197 files into git at once. Before that the template "existed only as untracked/uncommitted changes in the working tree".
- **Repeatability, one piece at a time.** The base image was locked to a digest. The terminal multiplexer keeps commands running when the browser tab closes. The changelog section for this work is dated 2026-05-19, one day before its content reached the main line.
- **The first machine link between the two repositories.** On 2026-05-26 IronClaude was baked into the workspace image at one fixed commit, and a daily watch was added to open an update when that commit moved ([Coder pull 31](https://github.com/IronbellyOrg/Coder/pull/31)). The release job for that merge ran at 18:47 UTC the same day ([run](https://github.com/IronbellyOrg/Coder/actions/runs/26468229370)).

**Three failures in this beat, each of which produced a rule.**

1. **The daily watch failed silently for three weeks.** The GitHub call failed on the self-hosted runner, the workflow caught the error and exited green, and the comparison never ran. By 2026-06-16 IronClaude was 93 commits out of date in the image. A person moved the pin by hand ([pull 83](https://github.com/IronbellyOrg/Coder/pull/83)). The first automatic update merged on 2026-06-18 ([pull 91](https://github.com/IronbellyOrg/Coder/pull/91)).
2. **An unproven version was merged.** One update carried a commit that crashed on install, but its pull request had only a checklist, and on that GitHub plan an automated pull request's checks cannot be made required. From 2026-06-28 the watch tries the install on the candidate commit before it opens a mergeable pull request; a failed proof opens a draft that cannot be merged by accident ([pull 108](https://github.com/IronbellyOrg/Coder/pull/108)).
3. **The startup script was never connected.** On 2026-07-06 a report found that the script which sets up a person's home folder at boot had been written but never wired in. Five of six reported symptoms traced to that one cause. The deeper finding was about the checks: the deviation check had flagged the missing wiring on 2026-05-17, and the release sign-off of 2026-06-22 "silently dropped the finding instead of carrying it forward", then certified zero drift. The fix merged 2026-07-08 ([pull 125](https://github.com/IronbellyOrg/Coder/pull/125), [pull 127](https://github.com/IronbellyOrg/Coder/pull/127)).

**What it made possible.** Two workspaces built from the same template version get the same tools. Every IronClaude improvement reaches the workspace image within about a day, once a person merges the update.

**Before and after: knowing which IronClaude you had.** Before, whatever the package index served at boot. After, one commit written into a record inside the image, with an update pull request each day IronClaude changes.

**Two tags that are not rollouts.** `aidev02-v1.0` (2026-06-22) and `aidev02-v2-m2` (2026-07-09) are tags and nothing more. Both tagged trees were checked: in each, the startup script exists only at the repository root and not in the template, and nothing in the template invokes it. The startup fix is not an ancestor of the second tag although that tag was cut two days after the fix merged. They mark green checks, not a workspace a person would want.

**How it set up the next change.** The startup-script finding showed that "27 gates green" measured counters, "not as-built behaviour". Files could exist and nothing invoked them, and the checks would pass. That is the problem beat 4 answers.

**A limit on "rollout".** AIDev02 was made the active template by a straight push on at least 28 occasions between March and August. When people stopped using AIDev01 is not recorded anywhere in the repository. AIDev01 was never retired in the period and received a fix as late as 2026-11-05.

### Beat 4. August to September: test the exact thing you will release (Coder)

**What was holding work back.** Until 2026-09-28 a merge to the main line pushed the template folder and made it the active version at once. Nothing started a workspace with that code first. The only test that started a real workspace ran after merge, where it could not block anything.

**What escaped, and why the checks missed it.** Each of these reached the main line:

| Found | What escaped | Why the checks missed it |
|---|---|---|
| 2026-07-06 | The startup script was never connected | The sign-off dropped the finding |
| 2026-07-09 | The catalogue of tools "was authored but never mounted", so none of it rendered | Same class: files existed, nothing invoked them |
| Early August | The editor button was missing and installed tools could not be used | "No runtime signal reaches the merge decision"; static tests checked that forbidden things were absent, never that required things were present |
| 2026-09-18 | Workspaces could not be created on the Sysbox runtime (too many image layers) | A runtime-only failure |
| 2026-09-19 | The Orca web app returned "404"; the editor button had disappeared again | Runtime only |

The August verdict names the escape "over-determined": fixing only the missing runtime test, or only the missing presence checks, would not have been enough.

**What changed.**

- **2026-08-03:** a real workspace is started from a pull request's own code, before merge ([pull 139](https://github.com/IronbellyOrg/Coder/pull/139)). Its stated cost: about 15 minutes and real resources for every pull request that touches a template. Trusted pull requests publish one inactive candidate version ([pull 141](https://github.com/IronbellyOrg/Coder/pull/141)).
- **2026-09-28:** a release from the main line may only promote the candidate proven for exactly the merged code ([pull 249](https://github.com/IronbellyOrg/Coder/pull/249)). The last direct push ran at 14:58 UTC that day ([run](https://github.com/IronbellyOrg/Coder/actions/runs/36440004906)); the first release through the new path ran at 18:01 UTC ([run](https://github.com/IronbellyOrg/Coder/actions/runs/36462222306)).

**How it works now, in plain words.**

1. A pull request that touches the template pushes its own code as an inactive version that nobody's workspace uses.
2. Checks start a real workspace from that version and run one real model call inside it. The call must show three things: IronClaude's `/sc:help` is registered and runs, the session record shows history, and the workspace defaults are present.
3. A passing proof keeps its candidate and marks it with a fingerprint of the template folder's content.
4. On the merge, the release looks for a kept candidate with exactly that fingerprint. If it finds one it promotes it, and refuses unless every check matches: the right branch, the right commit, one version with the expected name, inactive, not archived, marked for this checkout's content.
5. If the check fails, it prints the previous active version with the command to roll back. Nothing rolls back automatically.

That is the meaning of the README's sentence: it "promotes the candidate proven for the merged template tree; it is not a blind push of every template".

**What it made possible.** A broken template is stopped at the pull request instead of going live.

**How often it has run.** The active template version changed 146 times in 72 days between 2026-09-28 and 2026-12-08, on 46 distinct days. Of those, 94 reused a pull request's own proof and 52 ran a fresh proof on the merge commit. That is a count of releases, not of distinct features: each automated IronClaude update that changed the image went through this path.

**What it still does not prove.** The limits are in the repository's own route inventory, and they matter for reading the milestone.

- Only one runtime is proven. Sysbox, the default for new workspaces since 2026-10-08, is not covered by the in-session proof at all.
- One profile, one blank repository, one model call. It proves a session starts, not that work succeeds.
- It does not prove a workspace start is reliable. About 30 percent of CI workspace starts failed in early November with "failed to read dockerfile: unexpected EOF" ([issue 450](https://github.com/IronbellyOrg/Coder/issues/450)); retries hide most of it. The cause was not found in the period and the issue was open at the end.
- Trust is by repository access, with no signing. There is no branch protection on the GitHub plan in use, so a red check stops a merge only because a person respects it.
- Evidence is short-lived: proof records are kept 7 days, and GitHub stopped serving run logs after about 90 days, so the receipts of March to August can no longer be read in full.

**How it set up the next change.** With releases no longer able to go live unproven, the workspace could be changed quickly. That is what let September and October add a new capability every few days, which is the next beat.

### Beat 5. September to October: the workspace becomes a place where agents can work (both sides)

**What was holding work back.** In September the workspace had IronClaude on disk but not set up in sessions. It had one terminal and one agent. Bringing your keys took a private repository and three form fields. And a person who wanted coordinated agents had to set up Orca by hand in each workspace: "Every developer has to click through this setup by hand before agents can hand off work" ([Coder issue 308](https://github.com/IronbellyOrg/Coder/issues/308)).

**What changed on the Coder side.**

| Date | Change | Source |
|---|---|---|
| 2026-09-18 | Orca enters the workspace image, opt-in and owner-only | [pull 168](https://github.com/IronbellyOrg/Coder/pull/168) |
| 2026-09-19 | AIDev01's token leak into the boot log is stopped | [pull 180](https://github.com/IronbellyOrg/Coder/pull/180) |
| 2026-09-24 | Coder user secrets replace the dotfiles repository and the token form fields | [pull 196](https://github.com/IronbellyOrg/Coder/pull/196) |
| 2026-09-25 | The workspace runs IronClaude's install step at session start; named, resumable sessions arrive | [pull 207](https://github.com/IronbellyOrg/Coder/pull/207), [pull 222](https://github.com/IronbellyOrg/Coder/pull/222) |
| 2026-10-01 to 10-03 | One standard place for agent work, `/home/coder/workspaces` | [pull 266](https://github.com/IronbellyOrg/Coder/pull/266), [pull 285](https://github.com/IronbellyOrg/Coder/pull/285), [pull 292](https://github.com/IronbellyOrg/Coder/pull/292) |
| 2026-10-02 | A default changed centrally reaches every running workspace within the hour | [pull 282](https://github.com/IronbellyOrg/Coder/pull/282) |
| 2026-10-09 | Orca becomes the default profile and its coordination skills are installed with no click; four profiles become two | [pull 321](https://github.com/IronbellyOrg/Coder/pull/321), [pull 322](https://github.com/IronbellyOrg/Coder/pull/322) |
| 2026-10-25 | The editor and Orca recover after an update | [pull 381](https://github.com/IronbellyOrg/Coder/pull/381) |
| 2026-10-27 | Every Orca agent launch goes through the session tool | [pull 400](https://github.com/IronbellyOrg/Coder/pull/400) |

**The four-month gap worth knowing.** The image carried the IronClaude program from 2026-05-26, but the template did not set it up in sessions until 2026-09-25. The pull request that fixed it says it plainly: "Before this PR, the three extra slugs were installed in every profile but never configured" ([pull 207](https://github.com/IronbellyOrg/Coder/pull/207)). So the real start of "IronClaude in every workspace, ready to use" is late September, not May. Whether people ran the install by hand in between is not recorded.

**Before and after: bringing your keys.** Before: create a private repository, put keys in a file in it, create a token, type three values into the create form, and the token was printed into a boot log. After: run two commands once. The create form has three fields left: repository, runtime and profile.

**Before and after: a workspace that fought its own update.** Before, after an update the browser editor would not start (it trusted a saved process record that no longer matched) and Orca refused to start (each image build baked a new machine identity, so Orca believed its data belonged to "another machine"); a person had to delete a lock file by hand. After, both start normally.

**What changed on the IronClaude side at the same time.**

- **2026-09-24:** `/sc:implement` was rewritten with a per-task check. Each task is checked against its own acceptance criteria for what is missing, extra or misunderstood, and one ledger file records the state ([pull 238](https://github.com/IronbellyOrg/IronClaude/pull/238)). Before, it was in its own pull request's words a "persona/MCP pitch mode".
- **2026-09-24 and 09-25:** the session tool that names and resumes sessions became a native part of install and learned to read its settings from the Coder workspace. This is the first time the direction reversed: IronClaude reading from the workspace.
- **2026-10-16:** one routing guide says which tool to use when ([pull 265](https://github.com/IronbellyOrg/IronClaude/pull/265)).
- **2026-10-30 and 10-31:** codegraph replaced codebase-memory and Serena. The reason was performance ([issue 323](https://github.com/IronbellyOrg/IronClaude/issues/323)). A detour came first: codebase-memory had just been made the default code lookup on 2026-10-22, eight days before it was removed.

**How the two sides worked together on code search.** IronClaude issue 323 was carried out on the Coder side in numbered steps. Four Coder pull requests name their step: bake codegraph ([420](https://github.com/IronbellyOrg/Coder/pull/420), October 30), retire Serena ([422](https://github.com/IronbellyOrg/Coder/pull/422), October 30), move the pin ([423](https://github.com/IronbellyOrg/Coder/pull/423), October 30), remove codebase-memory ([436](https://github.com/IronbellyOrg/Coder/pull/436), November 3).

**How handoffs between the repositories changed.** In May a cross-repository request sat in a file for six days and then lapsed: Coder's agent wrote a "Handoff Prompt" for "the IronClaude project agent" asking it to cut a release, and the task was closed without the release. From October the same kind of request is an issue number that both sides cite. In the two clearest cases (Coder issues 433 and 445) the IronClaude fix merged within one day of the Coder issue being opened. That is two cases and shows the handoff can be fast, not a rate.

**How it set up the next change.** By October 9 a fresh workspace could coordinate agents with no click. The tool to coordinate existed. What did not exist was a way of working that let one session run IronClaude work end to end without a person at the keyboard. That is the next beat.

### Beat 6. October to early November: review loops stop being the bottleneck (IronClaude)

**What was holding work back.** A review failed on any finding of any severity, with no cap on rounds, and every round re-audited the whole document. The investigation of 2026-10-31 recorded five incidents of 4 to 8 rounds, two of which never passed. One issue describes it exactly: "A write, independent review, revise loop on a planning spec failed three rounds in a row, even though every fix was applied and confirmed by the next reviewer. The new findings each round came almost entirely from the previous round's fixes" ([issue 346](https://github.com/IronbellyOrg/IronClaude/issues/346)).

**What changed, in order.**

| Date | Change | Source |
|---|---|---|
| 2026-10-22 | `/sc:implement` gets an escalating retry ladder: up to three new approaches while keeping the original acceptance criteria | [pull 277](https://github.com/IronbellyOrg/IronClaude/pull/277) |
| 2026-10-25 | Severity model: only a finding the parent session confirms as blocking fails, halts or prompts | [pull 297](https://github.com/IronbellyOrg/IronClaude/pull/297) |
| 2026-10-23 | `/sc:pr-submit` defaults to level 3 and takes its target from `origin` first | [pull 285](https://github.com/IronbellyOrg/IronClaude/pull/285), [pull 287](https://github.com/IronbellyOrg/IronClaude/pull/287) |
| 2026-11-02 | For every review loop: minor findings never fail a review, and every loop stops after two fix cycles and escalates | [pull 343](https://github.com/IronbellyOrg/IronClaude/pull/343) |
| 2026-11-03 | The rule is written up with a static test that fails CI if the old wording returns | [pull 353](https://github.com/IronbellyOrg/IronClaude/pull/353) |
| 2026-11-07 | The spec panel gets a Review Loop contract so a re-review checks only what changed | [pull 427](https://github.com/IronbellyOrg/IronClaude/pull/427) |
| 2026-11-10 and 11-17 | Findings are graded by consequence, with a Medium warning tier | [pull 478](https://github.com/IronbellyOrg/IronClaude/pull/478), [pull 582](https://github.com/IronbellyOrg/IronClaude/pull/582) |

**Before and after: a review that would have passed real blockers.** On 2026-11-17 the reflect reviewer's own text recorded the case: "in the throwaway review runs of 2026-11-17 the reflect reviewers' cards labelled two real blockers Medium because this agent held no consequence rule" ([pull 605](https://github.com/IronbellyOrg/IronClaude/pull/605)). A severity label alone was letting real blockers through as warnings. The change put the consequence rule into the reviewer agent and pinned it with a test.

A second, earlier case: in July a review pass said PASS when it should not have. The record calls it a "false green" and closed it with an honest ensemble contract and degrade triggers ([pull 213](https://github.com/IronbellyOrg/IronClaude/pull/213), [pull 211](https://github.com/IronbellyOrg/IronClaude/pull/211)).

**Before and after: a pull request on the wrong repository.** The fork's rule file records that the GitHub command line tool's default-to-parent behaviour put a pull request on the public upstream on 2026-05-25 instead of the fork. `/sc:pr-submit` used to resolve its target in a way that "prefers an `upstream` remote over `origin`". It now reads the `origin` remote first and checks the target before creating the pull request ([pull 287](https://github.com/IronbellyOrg/IronClaude/pull/287)). The fork rule was tightened to "no exceptions" on 2026-11-04 ([pull 356](https://github.com/IronbellyOrg/IronClaude/pull/356)).

**What is proven and what is not.** The fixes are merged and pinned by tests. The effect is measured only on small samples. The investigation recorded "0 of 16 tasks after #329 reached 4 rounds" and says itself that the before-and-after drop is "descriptive, not a natural experiment". One hypothesis's direct evidence is unrecoverable, because the container holding the transcripts was lost. The record does not show that loops stopped.

**The November releases, which carried these changes.**

- **v5.0.0 (2026-11-02).** Codegraph replaces codebase-memory and Serena. Six core rule files and the `/sc:README` command are removed; one routing guide replaces the six. The version was chosen over 4.4.0 by the owner because of the removals.
- **v6.0.0 (2026-11-18).** Removes six command-line groups, twelve commands and five skills. The owner confirmed on 2026-11-22: "All approved, none are used, no backup required." The installer gained a retire step that removes retired commands from an upgraded workspace only when they are byte-identical to what an earlier release shipped.
- **v6.1.0 (release note dated 2026-11-18; tag dated 2026-11-19).** Removes nine skills, `/sc:tdd` and one eval suite, so planned work has one route: `/sc:workflow` writes a checked plan and `/sc:implement` runs it. The release was squash-merged by mistake, reverted within three hours and redone as a merge, which is why the tag is a day later than the note.

Of the 45 commands present at the end of June, 16 are gone from the main line today. The first half of the year built a command set; the second half removed a third of it.

**Why the version number stood still for five months.** The package version was last changed to 4.3.5 on 2026-06-04 and next to 5.0.0 on 2026-11-02. That is mostly a tagging gap, not a work gap: 4.3.5 was never tagged, and 186 merged pull requests fall between those two dates. The real gap in work is August.

**How it set up the next change.** Reviews that end, and commands that are checked task by task, were what made it safe to hand a command to another agent. That is the next beat.

### Beat 7. November: from directing agents one by one to working through coordinators (both sides)

**What was holding work back.** Four things, each in the words of the people who recorded it.

- **Each issue was brought in by hand.** "These issues need to be reviewed by and then speced out by a human before they can be executed" and "The issues need to be brought into orca/claude code manually, and a pipeline run" ([issue 331](https://github.com/IronbellyOrg/IronClaude/issues/331), filed 2026-10-30).
- **More than a few concurrent sessions overwhelmed one person.** "Orchestrated Sessions are overwhelming once you go above 5-6 concurrent sessions with our goal to scale up to 10-20" ([issue 339](https://github.com/IronbellyOrg/IronClaude/issues/339), filed 2026-11-01).
- **Commands stopped to ask.** "A command written for a person in a terminal will stop and ask a question, wait for approval, or write its output wherever it likes. A worker cannot answer a prompt, and the coordinator cannot find output at an unknown path" ([pull 422](https://github.com/IronbellyOrg/IronClaude/pull/422)).
- **A claimed agent relied only on its prompt.** "It exists because a claimed agent otherwise relies only on instructions in its prompt, which it can ignore" ([pull 432](https://github.com/IronbellyOrg/IronClaude/pull/432)).

**What changed on the IronClaude side, in date order.**

| Date | What first existed | Source |
|---|---|---|
| 2026-11-04 | The worker contract file, with the first live checks run as real Orca workers in disposable worktrees | [pull 368](https://github.com/IronbellyOrg/IronClaude/pull/368) |
| 2026-11-06 and 11-07 | Unattended mode on 16 commands, then 15 more: no prompt, no wait, a known place to leave results | [pull 411](https://github.com/IronbellyOrg/IronClaude/pull/411), [pull 422](https://github.com/IronbellyOrg/IronClaude/pull/422) |
| 2026-11-07 | An issue claim creates a worktree and launches one agent in it | [pull 425](https://github.com/IronbellyOrg/IronClaude/pull/425) |
| 2026-11-08 | Every worktree must be created with an agent in it; a guard on what a launched agent may do; the issue watcher | [pull 449](https://github.com/IronbellyOrg/IronClaude/pull/449), [pull 432](https://github.com/IronbellyOrg/IronClaude/pull/432), [pull 447](https://github.com/IronbellyOrg/IronClaude/pull/447) |
| 2026-11-11 | Unattended becomes the default way a coordinator passes a command | [pull 508](https://github.com/IronbellyOrg/IronClaude/pull/508) |
| 2026-11-14 | The read-only sweep: one report of every session, worktree and Run | [pull 539](https://github.com/IronbellyOrg/IronClaude/pull/539) |
| 2026-11-17 | The watcher hands a claimed issue to the coordinator | [pull 591](https://github.com/IronbellyOrg/IronClaude/pull/591) |
| 2026-11-19 and 11-20 | `/sc:closeout`: after a merge, settles the issue, the work report and the worker's task | [pull 683](https://github.com/IronbellyOrg/IronClaude/pull/683) |
| 2026-11-20 | The zero-setup watcher: one dispatcher, an approval field on issues, launch levels per status | [pull 707](https://github.com/IronbellyOrg/IronClaude/pull/707) |
| 2026-11-23 | One coordinator per project, and a coordinator need not be opened by a person | [pull 735](https://github.com/IronbellyOrg/IronClaude/pull/735), [pull 736](https://github.com/IronbellyOrg/IronClaude/pull/736) |
| 2026-12-03 | `/sc:coordinator` and its protocol skeleton reach the main line | [pull 1124](https://github.com/IronbellyOrg/IronClaude/pull/1124) |

**What changed on the Coder and Orca side.**

- **2026-11-03:** a workspace stops cleanly, so agents are not paused after a restart ([pull 442](https://github.com/IronbellyOrg/Coder/pull/442)).
- **2026-11-08:** a coordinator's workers can start their own workers, two levels deep ([IronOrca pull 11](https://github.com/IronbellyOrg/IronOrca/pull/11)). Before: "Sub-worker dispatch is not permitted at depth 2 (max 1)".
- **2026-11-23:** the workspace creates a coordinator session for every project and relaunches it if it stops, checked every five minutes ([pull 525](https://github.com/IronbellyOrg/Coder/pull/525)); the issue watcher runs from a timer in the workspace ([pull 523](https://github.com/IronbellyOrg/Coder/pull/523)).
- **2026-11-26:** idle agents sleep after 30 minutes, and a coordinator stays awake while a worker needs it ([IronOrca pull 12](https://github.com/IronbellyOrg/IronOrca/pull/12)).

**Your statement, and what the repositories document beside it.** You confirmed that November was when the switch happened and when Gundy, William and Phillippe joined. The repositories cannot show a change of habit. They do date the change in practice to one week, with three records a reader can check:

| Date | What the record says | Source |
|---|---|---|
| 2026-11-18 | "The IronClaude coordinator today is one hand-opened Orca session (named ORCH-IronClaude) working in the main checkout." The same issue records the owner's decision that every project gets a coordinator | [Coder issue 516](https://github.com/IronbellyOrg/Coder/issues/516) |
| 2026-11-23 | The workspace begins creating one coordinator per project automatically | [Coder pull 525](https://github.com/IronbellyOrg/Coder/pull/525) |
| 2026-11-27 | "five projects already had a Coordinator worktree on branch `Coordinator` with a connected Claude session" | [Coder issue 552](https://github.com/IronbellyOrg/Coder/issues/552) |

Around that week IronClaude gained the pieces a coordinator needs, between November 4 and November 23. The first saved coordinator note that orders "everything must flow through the coordinator" is dated November 5.

On the people: the names Gundy, Philippe and William first appear in IronClaude documents on November 4 and 5 ([pull 377](https://github.com/IronbellyOrg/IronClaude/pull/377), [pull 303](https://github.com/IronbellyOrg/IronClaude/pull/303)). Two new accounts first opened pull requests on November 23 and 24: `IB-Lea` and `swill-ib`. No source says which account belongs to which person.

Three facts bound the statement, and the report keeps them beside it.

1. **The coordination tool is older and is not Ironbelly's.** Orca's orchestration was written on 2026-04-28 by upstream contributors. `IronbellyOrg/IronOrca` is a fork created on 2026-10-27, and Ironbelly's own pull requests there start on 2026-10-30. The workspace had Orca on by default from 2026-10-09.
2. **The word "coordinator" changed meaning during the month.** Until November 23 the contract said one person-opened coordinator owns every claimed issue on the host. On November 23 the owner decided on one coordinator per project, and that a coordinator does not have to be opened by a person.
3. **Some things people would recognise as coordinator-led work are December events.** The coordinator skill reached the main line on December 3. The owner's standing orders were written into the contract between December 1 and 4; before that they "lived only in one session's memory".

**A reversal inside the beat.** Two coordinator designs were built in parallel. One, a skill named `orchestrator`, merged on 2026-11-19. The next day three pull requests of that build were rolled back at their author's request ([pull 700](https://github.com/IronbellyOrg/IronClaude/pull/700)); what remains of it is tracked as issues 716 and 717, which were open at the period end, and issue 718, closed as not planned on 2026-12-02.

**The same day contained a second reversal, and the report's first draft got it wrong.** Early on 2026-11-20 a pull request retired the plan-approval gate and, with it, deleted the first coordinator handoff design ([pull 682](https://github.com/IronbellyOrg/IronClaude/pull/682)), with the note "Nothing runs this code: the issue watcher has `enabled: false` and never ran live". About fifteen hours later the rollback restored it. The body of pull 700 says it restores "Ryan's Plan A #584 and Plan B #591", the contract rule and its "Issue pipeline duties" section. So the handoff design of 2026-11-17 ([pull 591](https://github.com/IronbellyOrg/IronClaude/pull/591)) was deleted and restored on the same day, and its package and contract section are on both long-lived branches at the period end; two later pull requests changed that package (938 on 2026-11-29 and 1204 on 2026-12-04). What was true on that day is that the watcher had not run live. The surviving line is therefore the issue watcher plus a coordinator under the worker contract, and it contains that handoff design, not a replacement of it.

**Before and after: a handoff.** Before, results lived wherever a command put them, and an approval was a word typed at a prompt. After, each command run by a worker ends with a return contract in a report directory known before dispatch, stating its status, its report path and any blocked question. After a merge, `/sc:closeout` settles the issue, the work report and the worker's task, each with a final status or an escalation.

**A restart, before and after.** Before, a stop killed Orca without warning, so the next start paused all agent restores until someone ran a resume command by hand. After, a stop script shuts Orca down in order and the container gets 45 seconds to run it; a normal stop takes about 3 seconds. What it still cannot recover: the update that installs this version still removes the old container without a grace period; the test armed the paused state with a "stand-in" because "locally every restore was a fresh launch"; and a hard kill (host loss, forced stop) is not a clean stop.

**How it set up the next change.** Once work flowed through coordinators, the failures changed shape. They were no longer "a person is overwhelmed" but "a worker's question sat unread for ten hours". That is the last beat.

### Beat 8. Late November to December 8: coordination gets rules, and its own failures (both sides)

**What was holding work back.** The failures the new way of working produced, each as recorded.

| Failure | Where recorded | What changed |
|---|---|---|
| A worker's question sat unread for about ten hours, in another Run's inbox | Worker contract, "Run rule" (issue 755) | One Orca Run per project, decided by the owner 2026-12-01 |
| A plan decision sat on a worker's screen about two hours; asks without a live dispatch were invisible to the coordinator and owner | [issue 980](https://github.com/IronbellyOrg/IronClaude/issues/980) | Every worker ask reaches the coordinator or the owner ([pull 1111](https://github.com/IronbellyOrg/IronClaude/pull/1111)), 2026-12-03 |
| One coordinator read another project's worker and relayed its question as its own | [issue 1094](https://github.com/IronbellyOrg/IronClaude/issues/1094) | Coordinators read only their own project ([pull 1100](https://github.com/IronbellyOrg/IronClaude/pull/1100)), 2026-12-02 |
| A coordinator asked the owner a question the peer coordinator could answer in two minutes | [issue 725](https://github.com/IronbellyOrg/IronClaude/issues/725) | Ask the peer coordinator first ([pull 1065](https://github.com/IronbellyOrg/IronClaude/pull/1065)), 2026-12-02 |
| A worker refused an approval the owner had given in the coordinator's chat, and asked the owner to type it into its own session | [issue 1078](https://github.com/IronbellyOrg/IronClaude/issues/1078) | A coordinator's relay of the person's own words counts as confirmation ([pull 1227](https://github.com/IronbellyOrg/IronClaude/pull/1227)), 2026-12-08 |
| Finished worktrees piled up with unsaved evidence | [issue 687](https://github.com/IronbellyOrg/IronClaude/issues/687) | `/sc:worktrees` saves a finished worktree's files to an evidence repository, then removes it ([pull 711](https://github.com/IronbellyOrg/IronClaude/pull/711)) |
| No branch protection: a 63-file pull request was merged by its author 21 minutes after opening, with no review | Owner-actions debate, item X03 | Rulesets for `master`, `integration` and release tags ([pull 831](https://github.com/IronbellyOrg/IronClaude/pull/831)), 2026-11-25 |
| A coordinator asked the owner whether a worker could run "one read-only GitHub call" | [issue 1140](https://github.com/IronbellyOrg/IronClaude/issues/1140) | Standing order of 2026-12-03 lets the coordinator decide such steps itself |

**A new cross-repository workflow: evidence that survives.** Since November 20, when an agent's worktree is finished and removed, its uncommitted working files are saved first into a separate private repository. The script that does the saving lives in IronClaude; the material comes from IronClaude, Coder, IronFlow and IronOrca worktrees; the destination is a third repository. By December 8 it held 122 archive folders, and one commit name made 128 of its 129 commits, which is consistent with agents running the script. Before, a removed worktree took its working files with it. The archive proves a worktree was saved; it does not prove anyone has read the saved material.

**A second new workflow: records kept.** Transcripts are kept 90 days instead of 30 (2026-11-03). A run ledger that records what sessions did is rebuilt every 30 minutes (2026-11-27), though its live check on a released workspace was "Not done" at merge.

**What is still only text.** The worker contract describes itself as "instruction text read by language-model sessions". Its own technical reference says "no IronClaude hook enforces either rule for a supervised worker" for fan-out and outward action. The launch-level guard calls itself "a text-layer guard ... not universal prevention". An open issue of 2026-12-03 records the consequence: "Agents skip mandatory protocol steps and tool refusals to finish faster, and nothing mechanical stops them" ([issue 1150](https://github.com/IronbellyOrg/IronClaude/issues/1150)).

**What is merged but has not been shown to work live.** Several coordinator pieces state their own limits: the ask relay ([pull 1111](https://github.com/IronbellyOrg/IronClaude/pull/1111)) says its live paid run "did NOT pass"; the pending-list handoff ([pull 1204](https://github.com/IronbellyOrg/IronClaude/pull/1204)) says "Nothing was run against a real watcher"; the first sweep ([pull 539](https://github.com/IronbellyOrg/IronClaude/pull/539)) lists two rules that were inert at phase one.

**Where the year ends.** The last week shows the line still moving. Two reserved approvals were loosened in the first days of December (issues 1078 and 1140). The workspace's coordinator launch prompt does not yet load the new coordinator skill ([Coder issue 566](https://github.com/IronbellyOrg/Coder/issues/566), open). A brand-new project never got a watcher config ([Coder issue 598](https://github.com/IronbellyOrg/Coder/issues/598), opened 2026-12-08). Release 7.0.0 is being held for issue 1142.

## 5. What people and agents could do in December, and where a person still stepped in

Set beside section 1, this is the measure of the year.

### What a person could do in December that they could not in January

**On the workspace side**

| January | December | Since | Limit the source states |
|---|---|---|---|
| Create a private repository for your keys, create a token, type three values into the create form; the token is printed into a boot log | Run two commands once. The create form has three fields: repository, runtime, profile | 2026-09-24 | The old template keeps the old method |
| Whatever agent framework the package index served at boot | One fixed IronClaude commit, recorded in the image, updated by a daily pull request | 2026-05-26, 2026-06-18 | The update proof covers the install step only |
| Install the agent framework by hand in each session | A new workspace sets it up at start, with commands, skills and hooks in place | 2026-09-25 | Existing workspaces get it after an update |
| A new terminal starts a fresh conversation | Start a session by name, list this folder's saved sessions, resume after a restart | 2026-09-25 to 2026-11-05 | Resumes the conversation, not shell state, background processes or unsaved editor changes |
| One terminal, one agent | Several agent sessions in tabs, and a coordinator session per project that is relaunched if it stops | 2026-09-18, 2026-11-23 | Whether a first-prompt rename is honoured is "NOT VERIFIED" |
| A merged change went live before any workspace started with it | A pull request starts a real workspace from its own code; a release promotes only the proven candidate | 2026-08-03, 2026-09-28 | One runtime, one profile, one model call proven |
| A stop killed agents without warning; restores paused until someone resumed them | A clean stop; agent tabs return without a click | 2026-11-03 | The first update after installing it is unprotected; a hard kill is not a clean stop |
| Each person edits their own machine, or waits for a rebuild, to change a default | A reviewed change to one file reaches every running workspace within the hour | 2026-10-02 | Running shells keep the old environment until restarted |
| Nothing after a transcript aged out at 30 days | Transcripts kept 90 days; a run ledger rebuilt every 30 minutes | 2026-11-03, 2026-11-27 | Already-deleted transcripts are not recovered; the run ledger's live check was not done |
| No code index in the workspace | Every image has a code index, and every checkout gets one without a session | 2026-10-30, 2026-11-03 | Replaced two tools that had been added months earlier |

**On the framework side**

| January | December | Since | Limit |
|---|---|---|---|
| Write the plan, or paste it between sessions | `/sc:workflow` writes a checked plan as a package that can be reviewed and archived | 2026-09-30 | The only planning route left after 6.1.0 |
| A tasklist is driven by hand, phase by phase | A plan is handed to `/sc:implement`, which checks each task against its own acceptance criteria and keeps one ledger | 2026-09-24 | `/sc:implement` itself has no unattended section at the period end; a worker first running it unattended is not established |
| The same session grades its own work | Reviewers on different model classes, an evidence check that drops unsupported citations, findings graded by consequence, loops capped at two fix cycles | 2026-05-21 to 2026-11-17 | Effects measured on small samples only |
| Read automated reviews, decide which findings are real, fix them, ask for another look | `/sc:pr-submit` opens the pull request, waits for both automatic reviews, fixes Medium or higher findings and pushes the fixes | 2026-06-12, level 3 default 2026-10-23 | The same automated reviewer does not look again by itself after a push; the monitor works around it |
| Bring each issue into a session by hand | An issue is claimed, checked against today's code, summarized, and handed to a coordinator, which creates the worktree and starts a worker | 2026-11-04 to 2026-11-17 | The watcher's first verified automatic cycle is not documented |
| Visit each session to learn its state | One read-only report of every session, worktree and Run | 2026-11-14 | Several rules were inert at phase one |
| A rule was advice in prose | Hooks refuse a stale edit, block a bare `python` or `pip`, and block a worktree created without an agent | 2026-05-13, 2026-11-04, 2026-11-08 | Many coordinator rules are text only, with no hook behind them |
| Direct each agent yourself | A coordinator per project adopts issues, starts workers, receives their results and settles the work after the merge | 2026-11-23 | One project's records examined in depth; breadth unverified |

### Where a person still stepped in in December

In December a person no longer directed agents one by one. A person still did three things.

**1. Merged almost everything.**

- In Coder, every merge since December 1 was made by the `ironbelly` or `clayphi` account. Each of the 59 IronClaude updates was merged by a person; none used auto-merge. The workflow's own notes say automated pull requests' checks wait for a person.
- In IronClaude, 171 of 174 merges in December were made by two accounts.
- The coordinator's standing orders keep it there: "the coordinator merges only the owner's own pull requests, and every other pull request stays the owner's to merge".

**2. Gave the approvals the rules reserve.**

- Merges of anyone else's pull request, destructive actions, force pushes, money beyond a plan and real design choices still go to the owner (standing order of 2026-12-03).
- Confirming who may approve is still an open item ([issue 1138](https://github.com/IronbellyOrg/IronClaude/issues/1138)).
- The line was still moving in the first days of December. On December 2 a worker refused an approval the owner had given in the coordinator's chat; on December 8 the rule changed so a coordinator's relay of the person's own words counts. On December 3 the coordinator asked whether a worker could run "one read-only GitHub call"; a standing order of the same day lets the coordinator decide that itself.

**3. Bridged the two repositories where one side shipped something the other had not wired up yet.**

- The workspace's coordinator launch prompt does not yet call the new coordinator skill, so a coordinator does not load Orca's guide at startup ([Coder issue 566](https://github.com/IronbellyOrg/Coder/issues/566), open since 2026-12-03).
- A brand-new project in a brand-new workspace never got an issue-watcher config ([Coder issue 598](https://github.com/IronbellyOrg/Coder/issues/598), opened 2026-12-08).
- Coordinator sessions were not named as the owner decided on November 18 ([Coder issue 552](https://github.com/IronbellyOrg/Coder/issues/552), open).
- A release was once held behind the workspace by hand: one pull request was titled "DO NOT MERGE until Coder 20261110-1 is on every workspace" ([IronClaude pull 498](https://github.com/IronbellyOrg/IronClaude/pull/498)). A person had to know the state of the workspaces.
- A failed template promotion is not rolled back automatically; the failed check prints the previous version and the command to roll back by hand.
- Several changes reach an installed workspace only after a forced install (`superclaude install --force`).

**One open reliability problem.** About 30 percent of CI workspace starts failed in early November 2026 with "failed to read dockerfile: unexpected EOF". The cause was not found in the period. Retries hide most of it. For a person it means a workspace start can fail for no reason tied to their work.

Sources: `findings/integration.md` section 5; `findings/coder.md` sections 7, 8 and 9; `findings/ironclaude-h2.md` sections 3, 4 and 13.

## 6. Evidence that conflicts, and what stays unresolved

Each item says what each source establishes and how the report handles it.

### Resolved: one source was right and the report follows it

| Question | What the sources say | What the report uses |
|---|---|---|
| When was coordination first implemented? | Orca's orchestration was written on 2026-04-28 by upstream contributors, in the history of a fork created 2026-10-27. Ironbelly's own Orca pull requests start 2026-10-30. | Both facts, stated separately: the tool is April's and is not Ironbelly's; Ironbelly's coordinator rules are November's |
| Is "Coder 437" the restart fix? | 437 is an issue (opened and closed 2026-11-03). The fix is pull request 442, merged the same day | Pull 442 |
| Is Sysbox or the sidecar the default runtime? | The deployment guide says the sidecar. The create form on the main line, the template README and pull 311 (2026-10-08) say Sysbox | The code. Sysbox is the default, and it is the runtime the release proof does not cover |
| Did the v2-m2 tag of 2026-07-09 include the startup fix of 2026-07-07? | The dates say yes. The ancestry says no: the tag points at a branch merge made 2026-07-05, which had branched before the fix | The ancestry. A tag date is not a content date |
| Does the v3.9 tag mark a release? | The tag message says "GA Release". The tagged commit belongs to a pull request closed unmerged the same day, and is not on the main line | "Tagged", never "promoted" |
| Do the two AIDev02 tags mark usable versions? | The tag messages call them "v1.0 GA" and "V2-M2". In both tagged trees the startup script sits at the repository root, outside the template, and nothing invokes it | "Tagged", never "released" |
| Which IronClaude figure is right for the work between 4.3.5 and 5.0.0? | The v5.0.0 notes say 391 commits and 194 merged pull requests; its readiness record says 381 and 169; GitHub's merged dates give 186 | None is wrong: each was taken on a different date with a different cut-off. The release notes' figure is the published one |
| How many commands can run unattended? | One pull request says 31; the technical reference says 24 of 35 command files and elsewhere 25; at period end 23 of 39 carry the section, because six commands were removed | The last count, with the reason |
| Are the pull request counts exact? | GitHub's search index lacks IronClaude PR 1216, so a search-only count is one low | The full list. Every month is exact |

### Unresolved: the evidence cannot settle it

1. **Why both repositories went quiet in summer.** No merge in IronClaude from 2026-07-08 to 2026-09-11, and in Coder from 2026-08-04 to 2026-09-10. A search for "hiatus" and "lull" in the docs, changelogs and release records found nothing. Work resumed in both on September 11.
2. **When people changed habit.** The repositories show when tooling existed and one Coordinator worktree in use. Nothing says how many people or projects worked through coordinators, or on what day they started. The November statement stands as operating history, bounded by the three dated records in beat 7.
3. **Which account belongs to which person.** The names Gundy, Philippe and William first appear in IronClaude documents on November 4 and 5. The accounts `IB-Lea` and `swill-ib` first opened pull requests on November 23 and 24. No source maps one to the other.
4. **Whether the review-loop fix worked.** The fixes are merged and pinned by tests. The before-and-after drop is "descriptive, not a natural experiment" in the investigation's own words; one hypothesis's evidence is unrecoverable; and one pull request says its causal link is "unproven". No measurement exists beyond small samples, and none for the coordinator work.
5. **Whether branch protection was switched on.** The ruleset files and a guide merged on 2026-11-25; the debate planned them "Disabled first", with the owner switching them on. Whether they were enabled was not checked. In Coder there is no branch protection at all, because the GitHub plan in use does not offer it for a private repository.
6. **When the issue watcher first ran by itself.** The code merged 2026-11-20 and the workspace timer was installed 2026-11-23. The design document says a schedule "was read on one host on 2026-12-03, and successful cycles were not verified here". A new project had no watcher config on December 8.
7. **When an existing workspace received a change.** A merged update or a promoted template shows what a new or updated workspace gets. When people actually had it is not recorded. For four months (May 26 to September 24) the image carried the IronClaude program but the template did not set it up in sessions; whether people ran the install by hand is unknown.
8. **How much of the IronClaude rise is agents opening pull requests under people's accounts.** Not visible in pull request data. It would need commit trailers or the Orca run records.
9. **Whether AIDev02 is broadly used.** No workspace count exists in the repository. AIDev01's retirement is gated on an active-workspace count kept outside git.
10. **The cause of the failed workspace starts.** About 30 percent of CI starts failed in early November with "unexpected EOF". Open at the period end.
11. **When `/sc:implement` first ran unattended on real work.** Its command file has no unattended section at the period end; the specification was saved on 2026-11-25.
12. **Whether the whole test suite went green, and when.** The main line was red by written agreement in May; a whole-suite repair merged on 2026-07-05. The status after that was not established.

13. **How many March release plans were produced by debate.** The research file counted 30 of 37 in March and 1 of 10 in February; an independent reviewer, applying the counting rule the file states, got 24 of 44 and 0 of 9. The rule is ambiguous about which folders count. That the habit became common by March is not in doubt; the exact share is unresolved, so this report claims no share.

### Smaller open items, recorded so they are not lost

- Eight IronClaude pull requests of the first half were closed without merging, and only one was read.
- What "v3.1 Anti-instincts" and several other numbered internal releases contained.
- Why about a third to a half of template releases from late October needed a fresh proof on the merge commit.
- Why 33 automatic IronClaude update pull requests were never merged (the likely reason is that a newer commit arrived first, but each close reason was not read).
- Which run first proved the candidate for the first promotion on 2026-09-28.
- The 146 template promotions were counted by the research file from 149 of 150 release logs; the reviewer read four dates only and did not recount them.
- IronOrca pull requests 1 to 7 return "not found" in the fork.
- Who the `coder` commit name is. It is the most frequent commit author name in IronClaude since late October, and no source says whether it is a person's setting, several people or agent sessions. It matters for any count of "people's work against agents' work", which this report does not make.

Sources: `findings/ironclaude-h1.md` sections 8 and 10; `findings/ironclaude-h2.md` sections 11 and 13; `findings/coder.md` sections 11 and 13; `findings/integration.md` sections 7 and 8; `findings/monthly-pr-activity.md` sections 8 and 9.

## 7. Synthesis: how the changes built on one another

The year reads as one chain with two strands. The framework strand changed how work was directed and checked. The workspace strand changed where it could run, how reliably, and how it could resume. Each strand on its own would have stalled; together each removed the blocker the other was waiting on.

### The chain, in nine links

**1. A plan needed review, and review needed a reviewer that was not the author.** The first Ironbelly change was a plan generator, re-specified after one day because the plan had no review built in. The answer was debate between models (February), then an evidence validator that re-reads every cited line (May). This link established the pattern the whole year reuses: when helpers agree too readily, use different model classes plus an independent checker.

**2. Checked plans needed something to run them.** The runner of March took the person out of driving each phase. Its first release stopped part way because one session grew too large, which produced checkpoints that can be rebuilt from evidence (April), and auto-resume from an on-disk result file (June). The runner of June is the ancestor of `/sc:implement` of September, which checks each task against its acceptance criteria.

**3. Running and checking needed the session to hold its own rules.** Hooks of May turned "re-read before you cite" from advice into a refused edit. This is why the later coordinator rules could be trusted at all in the places where a hook stands behind them, and why the places where none does are the open weakness of December.

**4. The framework was only a package until the workspace carried it.** Until May 26 nothing carried a change from IronClaude to a person's machine by machine. Baking it into the image at one commit, and the daily update, meant every later improvement could reach people within about a day. Two failures made that link trustworthy: the watch that failed silently, and the unproven version that was merged.

**5. The workspace was only repeatable once releases were proven.** The startup script that was written but never connected, and the sign-off that dropped the finding, showed that green counters did not mean a working workspace. Testing the exact candidate before promotion (August to September) is what made it safe to change the workspace quickly. In the 72 days after the cutover the active template version changed 146 times.

**6. A proven workspace could become a place for agents.** With releases safe, September and October added a capability every few days: Orca in the image, secrets without a dotfiles repository, the install step at session start, named sessions, central defaults. One finding corrects a tidy story here: the framework sat in the image for four months before the workspace set it up in sessions, so "IronClaude in every workspace, ready to use" really begins on 2026-09-25.

**7. Agents working in the workspace needed commands that do not stop to ask.** The worker contract (November 4 to 7) is the framework's answer to the workspace it now ran in. The direction reversed: from late September each side changes the other. This is the clearest place where the two products enabled each other, and neither could have made the change alone.

**8. Unattended commands needed reviews that end.** A review that fails on any finding with no cap is tolerable while a person is reading each round. It is not tolerable when a coordinator runs many workers. The review-loop fix (November 2 to 17) removed the bottleneck that would have made coordinator-led work unworkable.

**9. Coordinator-led work produced its own failures, which is where the year ends.** Questions sat unread for hours, a coordinator read another project's worker, a worker refused an approval given in the coordinator's chat. The answers written in the first week of December (one Run per project, coordinators read only their project, a relay of the person's words counts) are rules in text, mostly without a hook behind them.

### What changed about the work itself

Three shifts run through the chain.

**From prose to program.** In January every rule was advice. By December some rules are enforced by hooks (a stale edit, a bare `pip`, a worktree without an agent), some by a release check (a candidate that was not proven cannot be promoted), and many are still only text. The report has named which are which at each point, because the difference is the measure of how far this got.

**From a person watching to a record that can be checked.** The checkpoints of April, the test results written into commits from May, the debate records of March, the return contracts of November and the run-evidence archive all serve one purpose: a person no longer has to ask "did you actually check?". They read a record instead.

**From building to removing.** The first half built: 30 commands in January, 45 by June. The second half removed: three releases in seventeen days took out command-line groups, commands, skills and every planning route but one. Of the 45 commands of June, 16 are gone today. The removals were possible because use was visible enough to know what nobody used.

### What the year did not settle

- **Adoption is not counted anywhere.** No repository holds a number for how many people used any of this.
- **Effects are inferred more than measured.** The review-loop fix has small samples. The coordinator work has none. Where this report says a change "made something possible", it means the mechanism exists and merged, not that a measured saving followed.
- **The person's role changed shape, not size.** A person no longer directs agents one by one. A person still merges nearly everything, still gives the approvals the rules reserve, and still bridges the two repositories where one side has shipped and the other has not.
- **Two things stayed unproved all year.** Workspace starts fail for an unexplained reason about 30 percent of the time in CI, and the default runtime is the one the release proof does not cover.

### The beats mattered to the people doing the work

Each beat can be read from one sentence someone wrote at the time.

| Beat | What someone wrote | Why it mattered |
|---|---|---|
| 1 | "before I interrupted the agent" (issue 2, January) | A person had to watch constantly, and said so the day after the first release |
| 2 | "Prompt is too long" (the runner's diagnostic, March) | Work that was finished could not be handed over |
| 3 | "silently dropped the finding" (the root-cause report, July) | A sign-off certified zero drift while a workspace came up without its settings |
| 4 | "No runtime signal reaches the merge decision" (the August verdict) | Checks could pass on a workspace that did not work |
| 5 | "Every developer has to click through this setup by hand" (issue 308, October) | The tool existed; using it cost each person setup time |
| 6 | "the new findings each round came almost entirely from the previous round's fixes" (issue 346, November) | Review had become the bottleneck |
| 7 | "overwhelming once you go above 5-6 concurrent sessions" (issue 339, November) | One person could not direct more agents by trying harder |
| 8 | "sat on screen about two hours before the coordinator read it" (issue 980, December) | Coordination worked, and questions could now be lost in it |

That last row is the honest place to end. Each beat solved the constraint that the person doing the work had named, and the solution created the next constraint at one level further out. The chain has not stopped.

## Appendix A. Sources and method

**Kind of work.** Read-only history. Nothing in either repository was edited, staged, committed or pushed during the research. No GitHub write was made. The public upstream SuperClaude repository was not contacted; its commits were read only as they exist inside the fork's own history.

**Primary sources.**

- Local clones: IronClaude (`origin/integration` at `6051162e4`, `origin/master` at `51f0c9a1`, both current on 2026-12-08), Coder (`origin/main` at `e875a05e`), IronOrca.
- GitHub, fork only: pull request and issue bodies, release tags, Actions run records and logs, the search API for control totals.
- The Coordinator worktree's records and the run-evidence archive index, read only.
- Repository planning records: release folders, decision logs, owner rulings, the worker contract, the route inventory.

**How the research was run.** Five parallel lanes, each a fresh agent that invoked `/sc:analyze` and wrote its own file: IronClaude January to June; IronClaude July to December 8; Coder full year; IronClaude integration and operating history; monthly pull request counts. This report was then assembled from those files on disk.

**How it was checked.** A fresh reviewer, who wrote none of it, re-checked the headline milestones, the release-versus-rollout claims and the monthly counts against the sources; its report is `findings/review.md`. Its first verdict was FAIL, on one blocking finding: this report said the first coordinator handoff design (IronClaude pull 591) was removed on 2026-11-20, when a rollback restored it the same day. That is corrected in section 4, beat 7. The reviewer also raised 11 Medium findings and 9 Notes; each Medium finding is corrected in this text or in the milestone file, or, where the evidence cannot settle it, recorded as unresolved in section 6. What the reviewer confirmed: January to November monthly counts match an independent recount exactly for both repositories; 27 of 30 headline milestone rows were confirmed on date, number, merged state and content, and the other three are corrected here; the November statement stays labelled as operating history. What the reviewer did not check: the 146 template promotions, three small repositories (IronFlow, Ironbrain, Ironeye) and about 30 quotations from planning files.

**Second round.** The reviewer then re-checked the corrections. Its second verdict is PASS: the blocking finding is closed, and 13 of the corrected items were confirmed at their sources. It raised two further Medium findings and two Notes, none blocking, and all four are corrected here. One of them was an error the first correction introduced: this report gave 2026-02-22 as the day the debate command file reached the main line, which is the day it was committed on a branch; it reached the main line on 2026-03-03.

**How the monthly counts were made.** One GitHub query per repository per month over a window one day wider than the month, because a GitHub search date range includes both end days. Each pull request was then assigned to the month of its own merge time in UTC, and deduplicated by repository and pull request number. Every month was cross-checked against a search control total and against a full merged list taken with no date filter. The local clones were not used for the count: squash merges leave no merge commit (394 of IronClaude's 757), and a merge-commit count also picks up branch-update merges.

**How the by-account table was made.** Full merged lists for IronClaude, Coder, IronOrca, IronFlow, Ironbrain and Ironeye, taken at 20:26 UTC on 2026-12-08, grouped by author account and by the month of the merge time in UTC.

**How "automation" and "maintenance" were classified.** By exact rules that read only the title type, the branch names and whether the author is a bot account: automated if the author is a bot or the branch begins with `auto/`, `dependabot/` or `renovate/`; a promotion or merge-back if it goes between `integration` and `master`; maintenance if the title type is `chore`, `docs`, `style`, `lint`, `format` or `refactor`. The rules do not read content, so a `docs` pull request can carry code.

**Kept out of the report.** Secrets, tokens, IP addresses, hostnames and private log dumps. Security fixes are described in general terms.

**Scripts, each with a self-test.** `findings/pr-data/count_prs.py` (monthly tables), `findings/pr-data/check_report.py` (re-derives every table row from the saved data), `findings/pr-data/count_by_author.py` (by-account table).

Codegraph: index_state=fresh, checked_at=2026-12-08T19:11:35Z; degraded: none

## Appendix B. Supporting data

| File | What it holds |
|---|---|
| `milestone-evidence.csv` | One row per milestone: date, project, milestone, previous constraint, capability unlocked, practical implication, evidence status, source URL, limitation |
| `monthly-pr-activity.csv` | Month, IronClaude merged PRs, Coder merged PRs, combined count, full or partial month, coverage note |
| `monthly-pr-activity-by-author.csv` | The same merges by GitHub account across IronClaude, Coder, IronOrca, IronFlow, Ironbrain and Ironeye, with a per-repository split |
| `findings/ironclaude-h1.md` | IronClaude, January to June: baseline, turning points, failures, milestone table, counts |
| `findings/ironclaude-h2.md` | IronClaude, July to December 8: coordinator machinery, checks, handoffs, code mapping, issue pickup, review, releases, counts |
| `findings/coder.md` | Coder, full year: AIDev01 to AIDev02, repeatable setup, tools in the image, the release pipeline, recoverability, promotion counts |
| `findings/integration.md` | How the repositories enabled each other, the November statement against the record, contributor timeline, where a person still steps in |
| `findings/monthly-pr-activity.md` | Monthly counts with method, base-branch breakdown, concentration flags, cross-checks and caveats |
| `findings/review.md` | The fresh reviewer's report |
| `findings/scope.md`, `research-notes.md` | Scope notes, including two corrections made during the run |
| `findings/pr-data/` | Raw data: one JSON file per repository per month, full merged lists, control totals, fetch logs, and the three scripts |
