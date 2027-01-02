# SC Commands Reference

<!-- markdownlint-disable MD040 MD051 -->

**IronClaude command reference**

> This file serves two purposes: quick navigation for Claude Code and learning resource for humans.

**Last Updated**: 2026-12-18, release `v6.5.0` (checked against the release-prep commit `52558486a`, before the tag exists). The per-command sections below were last checked against tag `v6.4.0` (commit `f06c16c61`) except where a line says 6.4.1 or 6.5.0; between `v6.4.0` and `v6.4.1` the changed command files are `handoff` (new), `pr-submit`, `release`, `release-prep`, `release-testing` and `workflow`; between `v6.4.1` and `v6.5.0` the new command files are `iteration-plan` and `iteration-clickup`, and the changed ones are `issue`, `post-release`, `release`, `release-prep` and `release-testing`.

**Command count**: `v6.5.0` ships 44 commands: the 42 of `v6.4.1` plus `/sc:iteration-plan` and `/sc:iteration-clickup` (counted from the command files in the source at the release-prep commit, 45 files less the `README.md`; no install run was made before the tag, so the install count is UNVERIFIED until release testing's install rows run). `v6.4.1` shipped 42 commands: the 41 of `v6.4.0` plus `/sc:handoff` (the count is the number of command files `superclaude install` lays down; the run record is `docs/testing/v6.4.1/c-e2e-transcript.txt`). `v6.4.0` shipped 41 commands. `v6.1.0` shipped 34 (`/sc:tdd` was removed in 6.1.0), and `v6.0.0` shipped 35. The seven added after `v6.1.0` are `/sc:closeout`, `/sc:coordinator`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:spec-panel-stoprule` and `/sc:worktrees`; a machine installed from the `v6.1.0` tag does not have them. No `v6.2.0` or `v6.3.0` tag exists, so 6.4.0 is the first release after 6.1.0. `/sc:iteration-plan` and `/sc:iteration-clickup` are new in 6.5.0, so a machine installed from the `v6.4.1` tag does not have them. The table rows newer than tag `v6.5.0` are `/sc:decide` and `/sc:release-pipeline`; they are not in the 44.

---

## 📑 Table of Contents

- [📋 How to Use This Document](#-how-to-use-this-document)
- [🗂️ Command Categories](#️-command-categories)
- [📖 Detailed Description of Each Command](#-detailed-description-of-each-command)

---

## 📋 How to Use This Document

This page is the per-command reference: exact syntax, options, and what each command produces. It does not say which command to use for a job; for that, see [How We Work](how-we-work.md), or run `/sc:recommend "<what you want to do>"`.

| Section | Purpose |
|---------|---------|
| [`🗂️ Command Categories`](#️-command-categories) | Every command by category, and whether it changes files |
| [`📖 Detailed Descriptions`](#-detailed-description-of-each-command) | Syntax, options, and examples for each command |

---

## 🗂️ Command Categories

### 1. ORCHESTRATION (Meta-level)

| Command | Purpose | File | Changes files? |
|---------|---------|------|----------------|
| [`/sc:pm`](#scpm---project-manager-agent) | Project Manager agent | `pm.md` | Yes |
| [`/sc:task`](#sctask---enhanced-task-management) | One small, direct change (level 2) | `task.md` | Yes |
| [`/sc:workflow`](#scworkflow---implementation-plan-generator) | Checked implementation plan (level 3, the default for planned work) | `workflow.md` | Only with `--handoff implement` |
| `/sc:agent` | Session controller for investigate, build, review | `agent.md` | Yes |
| `/sc:release-split` | Two-phase release split analysis | `release-split.md` | Report only |
| [`/sc:iteration-plan`](#sciteration-plan---plan-the-next-iteration) | Person or coordinator only: plan the next iteration of a team from its GitHub issues, up to an approval brief and, after the approval, the board write (new in 6.5.0) | `iteration-plan.md` | Writes its run folder; after the approver's exact line is recorded, `apply --approved` writes the approved rows to GitHub |
| [`/sc:iteration-clickup`](#sciteration-clickup---build-the-clickup-items-of-an-iteration) | Person or coordinator only: read an approved iteration plan, live ClickUp and live GitHub and write a preview of the ClickUp items to create and the old items to settle (new in 6.5.0) | `iteration-clickup.md` | Writes its run folder under `state_root`; writes to ClickUp only on the approver's exact line (create items, comment on and close old ones); nothing is written to GitHub |
| [`/sc:handoff`](#schandoff---session-log-to-handoff-document) | Turn one session log into a handoff document for the agent that resumes the work (new in 6.4.1) | `handoff.md` | Writes one handoff document |
| [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton) | Operator only: open the coordinator session of one project. A skeleton (new in 6.4.0): Wave 0 (the guide loader), the Run rule step, the Decide step of Wave 5 and the result block of Wave 9 are built; the other steps are placeholders | `coordinator.md` | Wave 0 writes nothing; the placeholder steps are not built yet |

### 2. DISCOVERY

| Command | Purpose | File | Changes files? |
|---------|---------|------|----------------|
| [`/sc:brainstorm`](#scbrainstorm---orchestrated-multi-agent-brainstorm) | Clarify requirements (Socratic) | `brainstorm.md` | Report only |
| [`/sc:research`](#scresearch---deep-web-research) | Web research via Tavily | `research.md` | Report only |

### 3. IMPLEMENTATION

| Command | Purpose | File | Changes files? |
|---------|---------|------|----------------|
| [`/sc:implement`](#scimplement---feature-implementation) | Write code | `implement.md` | Yes |
| [`/sc:design`](#scdesign---system-and-component-design) | Architecture, API, schemas | `design.md` | Report only |

### 4. QUALITY

| Command | Purpose | File | Changes files? |
|---------|---------|------|----------------|
| [`/sc:analyze`](#scanalyze---code-analysis) | Code analysis (quality/security/perf) | `analyze.md` | Report only |
| [`/sc:troubleshoot`](#sctroubleshoot---issue-diagnosis) | Root cause analysis | `troubleshoot.md` | Report only (`--fix` offers a `/sc:workflow` plan you run with `/sc:implement`) |
| [`/sc:impact`](#scimpact---change-impact-report) | What depends on a symbol or a diff, from the code graph | `sc-impact-protocol/SKILL.md` (a skill only) | Report only |
| [`/sc:test`](#sctest---testing) | Tests + coverage | `test.md` | Only with `--fix` |
| `/sc:adversarial` | Adversarial debate, compare, merge of artifacts | `adversarial.md` | Report only |
| `/sc:auggie-review` | Grounded code review of PRs, diffs and snapshots | `auggie-review.md` | Report only |
| `/sc:cleanup-audit` | Read-only multi-pass repository cleanup audit | `cleanup-audit.md` | Report only |
| `/sc:swarm-wizard` | Plain-language guide to the swarm CLI | `swarm-wizard.md` | Report only |
| `/sc:validate-tests` | Validate tier classification against YAML specs | `validate-tests.md` | Report only |
| `/sc:cli-eval` | Author or run cliEval eval suites | `cli-eval.md` | Yes |

### 5. IMPROVEMENT

| Command | Purpose | File | Changes files? |
|---------|---------|------|----------------|
| [`/sc:cleanup`](#sccleanup---code-cleanup) | Dead code, unused imports | `cleanup.md` | Yes |

### 6. DOCUMENTATION

| Command | Purpose | File | Changes files? |
|---------|---------|------|----------------|
| [`/sc:explain`](#scexplain---code-explanation) | Code explanation | `explain.md` | No |
| [`/sc:document`](#scdocument---documentation-generation) | Generate documentation | `document.md` | Yes |
| `/sc:post-release` | Sync docs and install surface; run by release prep, or as an after-tag repair | `post-release.md` | Yes |

### 7. EXPERT PANELS

| Command | Purpose | File | Changes files? |
|---------|---------|------|----------------|
| [`/sc:spec-panel`](#scspec-panel---expert-specification-review) | Specification review (Wiegers, Fowler...) | `spec-panel.md` | Report only |
| [`/sc:spec-panel-stoprule`](#scspec-panel-stoprule---experimental-spec-panel-variant) | Experimental variant of `/sc:spec-panel`: a script computes the review verdict (new in 6.4.0) | `spec-panel-stoprule.md` | Report only |
| [`/sc:business-panel`](#scbusiness-panel---business-analysis-panel) | Business analysis (Porter, Drucker...) | `business-panel.md` | Report only |

### 8. UTILITIES

| Command | Purpose | File | Changes files? |
|---------|---------|------|----------------|
| [`/sc:git`](#scgit---git-operations) | Local git: status, add, commit, branch, submodule | `git.md` | Yes (only on a line you type) |
| [`/sc:reflect`](#screflect---tiered-reflection) | Pre/post-execution audit | `reflect.md` | Only with `--mode post` (moves the work folder on a pass unless you add `--no-promote`) |
| `/sc:help` | List installed commands, skills, the process-level table | `help.md` | No |
| [`/sc:graph`](#scgraph---code-graph-index-status) | Code-graph index status; builds the index only on `init` | `graph.md` | Only with `init` |
| [`/sc:issue`](#scissue---github-issue-claim-and-create) | Claim a GitHub issue (assign, accuracy check, summary, next-step prompt, then an Orca worktree and a coordinator-started agent) or create a templated issue | `issue.md` | Yes (posts to GitHub; writes `.dev/issues/`) |
| [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) | Settle a merged pull request: decide whether its issue is done, settle the worker's Orca task, then release the finished worker's terminal after a done closeout | `closeout.md` | Yes (posts to GitHub: one note, then one close or one not-done note; updates the task; releases the terminal) |
| [`/sc:release-pipeline`](#screlease-pipeline---run-a-whole-release) | Start or resume prep, testing, release and the Coder pin update | `release-pipeline.md` | Yes (runs the release stages and starts the Coder workflow if needed) |
| [`/sc:release-testing`](#screlease-testing---test-a-release-candidate) | Put a chosen development commit on the staging branch through a pinned pull request, file and run the release regression tests, loop fixes, then record the owner's go or no-go for `/sc:release` (new in 6.4.0) | `release-testing.md` | Yes (opens and merges pull requests, files issues and posts comments on GitHub; writes a private temporary folder) |
| [`/sc:release-prep`](#screlease-prep---prepare-a-release) | Prepare a release before testing: run the release page's prep items in a fixed order, run an early check, run the docs update, open the prep pull request and stop at your hand merge | `release-prep.md` | Yes (edits five files and commits them on the current branch, runs the docs update and commits it as a second commit, and opens a pull request through /sc:pr-submit) |
| [`/sc:release`](#screlease---release-a-tested-candidate) | Release a tested candidate: open the release pull request, wait in the background for its approval or merge, then tag, publish the GitHub release, settle the merge-back and close the issues; it asks nothing | `release.md` | Yes (merges and tags; posts to GitHub; opens pull requests through /sc:pr-submit) |
| [`/sc:sweep`](#scsweep---read-only-run-worktree-and-session-report) | Read-only snapshot of a Run, its worktrees and person sessions | `sweep.md` | Report only (writes `.dev/sweeps/`) |
| [`/sc:worktrees`](#scworktrees---remove-merged-worktrees) | List the git worktrees of our repos with the reason each is kept or removable, and remove the ones whose work is finished | `worktrees.md` | Yes with `--apply` (removes worktrees, closes their Orca terminals, writes to the evidence repo); without it plain `archive` writes to the evidence repo, `archive --as` does not (a dry run), and `prune` writes only its local report files |
| [`/sc:decide`](#scdecide---recommendation-for-open-decisions) | Recommend a pick for each open decision; never an owner decision (added after tag `v6.5.0`) | `decide.md` | Report only (writes the run files) |
| `/sc:recommend` | Paste-ready prompt for the right command | `recommend.md` | Report only (inside an IronClaude checkout it writes its cache and telemetry under `.claude/cache/`) |
| `/sc:init-lite` | Safe audit of project-local context surfaces | `init-lite.md` | Report only |
| `/sc:pr-submit` | Open fork PR and monitor review fixes | `pr-submit.md` | Yes |

"Report only" means the command only answers, or saves its report under `.dev/`, `claudedocs/` or its own output folder, and never edits your code or docs. "Yes" follows the routing guide's rule: writing docs into your repository, a commit, or moving a task folder to `done/` all count as changes, so `/sc:document` is "Yes". `/sc:workflow --handoff implement` hands the plan to `/sc:implement`, which edits code. `/sc:reflect --mode post` also moves the work folder on a pass unless you add `--no-promote`; `/sc:auggie-review` posts to the PR unless you add `--no-post-pr`; `/sc:pr-submit --monitor 0` only opens the PR.

---

## 📖 Detailed Description of Each Command

---

### `/sc:adversarial` - Adversarial Debate and Merge

**When to use:** Compare 2-10 artifacts (or generate variants from one source) through a structured adversarial debate and get a documented, scored merge. It plans and merges only; it does not check domain correctness or run the merged output (see [How We Work](how-we-work.md)).

**Syntax:**

```
/sc:adversarial --compare file1.md,file2.md[,...,fileN.md] [options]
```

Other input forms (use exactly one): `--source <file> --generate <type> --agents <model[:persona]>,...` generates variants from one file and compares them; `--pipeline "<shorthand>"` or `--pipeline @pipeline.yaml` runs a multi-phase pipeline.

**Options:**

| Flag | Default | What it does |
|------|---------|--------------|
| `--depth quick\|standard\|deep` | `standard` | Debate depth |
| `--convergence <0.50-0.99>` | `0.80` | Agreement threshold that ends the debate |
| `--interactive` | off | Pause for your input at decision points |
| `--output <dir>` | auto | Where the six output files go |
| `--focus <areas>` | all | Comma-separated debate focus areas |
| `--blind` | off | Strip model names before comparing |

Full option list: `~/.claude/commands/sc/adversarial.md`.

**Examples:**

```bash
/sc:adversarial --compare draft-a.md,draft-b.md --depth standard
/sc:adversarial --source auth-spec.md --generate roadmap --agents opus:architect,sonnet:security --depth deep
```

**MCP servers:** context7

---

### `/sc:agent` - Session Controller

**When to use:** Start a session controller that clarifies scope, plans the investigation, and drives implementation and review for the task you describe. It waits silently after its startup checklist until you describe the task. For choosing how much process a job needs, prefer the levels in [How We Work](how-we-work.md).

**Syntax:**

```
/sc:agent
```

**MCP servers:** none

---

### `/sc:auggie-review` - Grounded Code Review

**When to use:** Review a PR, a local diff, or a file snapshot for narrow bugs, architectural risks and anti-patterns. The session's own model reads the change, and code search gives background about pushed code. It is advisory only (it never edits the code under review) and posts the report to the PR unless you pass `--no-post-pr`.

**Syntax:**

```
/sc:auggie-review [<PR-num|PR-URL>|--diff <base>...HEAD|--snapshot <path>] [--focus security,architecture,quality,performance,all] [--depth quick|standard|deep] [--force] [--post-pr|--no-post-pr] [--remediation-offer|--no-remediation-offer] [--revagent opus|sonnet|haiku|fable]
```

**MCP servers:** litellm, codegraph

**Secret scan (optional):** with the scanner library installed, the review checks the reviewed files for secrets offline, reports each hit as a finding, saves only masked copies of its inputs, and is instructed to read only those. Install it with `pipx install --force "superclaude[secret-scan] @ git+https://github.com/IronbellyOrg/IronClaude"`, or `uv pip install -e ".[dev,secret-scan]"` in a checkout. Without it the review works as before and the report says the scan was not run. A scan with no hit is not proof that there is no secret; see [the limits](../developer-guide/auggie-review-secret-scan.md).

---

### `/sc:cleanup-audit` - Multi-Pass Repository Audit

**When to use:** Run a read-only, multi-pass audit of a repository or path that classifies each file with evidence and recommends cleanup. It never modifies, deletes, moves or renames files; acting on the recommendations is a separate, human-reviewed step.

**Syntax:**

```
/sc:cleanup-audit [target-path] [--pass surface|structural|cross-cutting|all] [--batch-size N] [--focus infrastructure|frontend|backend|all]
```

**MCP servers:** codegraph, context7

---

### `/sc:cli-eval` - cliEval Suite Lifecycle

**When to use:** Author a new cliEval suite (`create`) or interactively pick and supervise a run of an existing suite (`run`). It adds no flags to the `superclaude eval` CLI and never reports a non-green run as green.

**Syntax:**

```
/sc:cli-eval create [--name <stem>] [--from @<design-or-spec>.md] [--agents opus,sonnet,haiku]
/sc:cli-eval run    [--suite <name>] [--eval <id>]
```

**MCP servers:** context7

---

### `/sc:decide` - Recommendation for Open Decisions

**Status:** added after tag `v6.5.0`, so a machine installed from that tag or an older one does not have it.

**When to use:** Get a recommended pick for each open decision of a `decide-request/1` file, or for one question with its options. The answer is a recommendation, never an owner decision, and the command reads and writes no GitHub state.

**Syntax:**

```
/sc:decide <absolute path of a decide-request/1 file>
/sc:decide "<question>" --option "<text>" [--option "<text>" ...]
/sc:decide --request <absolute path of a decide-request/1 file>
```

Only the single-model `v0` prompt runs for now: `--depth` without `--config v0`, and every other `--config`, end with exit 2 before any model call.

---

### `/sc:graph` - Code-Graph Index Status

**When to use:** Check whether this worktree's code-graph index is ready (codegraph version, pin match, index state, worktree relation, counts, pending files, telemetry and one next action). The session-start hook already starts indexing in every new checkout; type `/sc:graph init` only when it did not cover this worktree: a nested worktree that answers from its parent's index, the hook switched off with `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0`, or an init that failed or was interrupted.

**Syntax:**

```
/sc:graph [status|init] [--worktree-local] [--output-dir <dir>]
```

**Options:**

| Flag | Default | What it does |
|------|---------|--------------|
| `status` \| `init` | `status` | `status` prints the readiness report. `init` builds the index for this worktree and runs only when you type it; no skill, agent or automatic flow runs it |
| `--worktree-local` | off | Only with `init`: give a nested worktree its own index instead of its parent's |
| `--output-dir <dir>` | screen only | Also write `return-contract.yaml` there |
| `--unattended` | off | Worker mode for a coordinator or script: no step waits for a person; the worker contract is written to `--output-dir` or `--report-dir` |
| `--report-dir <dir>` | unset | With `--unattended`, the folder that holds the worker contract (use it or `--output-dir`, never both) |

**Examples:**

```bash
/sc:graph                        # readiness report
/sc:graph init                   # index this worktree
/sc:graph init --worktree-local  # nested worktree: build its own index
```

It never rebuilds an existing index, never runs `init` while another init or index is running, and never changes MCP registration or installs codegraph. See the [codegraph guide](codegraph.md).

**MCP servers:** codegraph

---

### `/sc:handoff` - Session Log to Handoff Document

**When to use:** The coordinator restarts an agent in a worktree and gives the new agent a handoff document made from the prior agent's session log. Merging several logs, scoring and an unattended mode are a separate issue and are not part of this command. The command first shipped in 6.4.1.

**Syntax:**

```
/sc:handoff <session-log-path> [--output <file>]
```

- `<session-log-path>` is one session log: a Claude transcript (`.jsonl`) or any text log.
- `--output <file>` is where the document is written. Without it the document goes to `.dev/handoffs/<log file name>.md` under the current directory. The command prints the path it wrote, as an absolute path.

**How it works:** your session never reads the log. A helper program (`superclaude review handoff`) reads it, removes the secrets it recognizes, cuts the result into chunks and decides each next step. Your session starts the agents the program names and hands their replies back to it: first agents that summarize the chunks, up to three at a time, then an agent that writes a draft, then a review panel that checks the draft against the redacted log. The redacted log text is therefore sent to several models through the gateway. The run's working files go to the hidden folder `.handoff-runs/` beside the output.

**Requirements:** a session that runs against the gateway, and enough models that have passed the live route check recorded in the handoff roles file, with their agent files installed. The Haiku agent asks for its model by family name (`claude-gw-current-claude-haiku`), so the session's local gateway proxy must be the one installed with this version: an older proxy does not know family names, and the command does not check this before it starts.

**What it writes:** one document for the agent that resumes the work: the goal and current status, the next steps, a pending question, the person's standing instructions, the decisions made and why, what was ruled out, the files and branches touched, the commands and tests run with their results, and the open problems. Each bullet in these parts carries a mark (observed, reported or unknown) and cites log lines. The secret removal covers known formats only; a secret in an unfamiliar format can get through.

**Result line:** the command ends by printing a line that starts `handoff:`. On success it says `status=COMPLETE` or `status=PARTIAL` (part of the log was not summarized by a model, which the document's Gaps section lists, or a reviewer failed once), and the next line is the document's absolute path. On failure it gives an exit code and a reason. If the `superclaude` command is not installed, you see the shell's error instead.

| Code | Meaning |
|---|---|
| 0 | The document was written, or the document of an earlier run was still current and was kept |
| 2 | Wrong arguments; the log cannot be read, is empty or is a transcript with no conversation; the output folder cannot be written; or a step of the helper program itself failed (`reason=internal_usage`, which wrong arguments also give) |
| 3 | The covered part of the log changed, or the log disappeared during the run |
| 4 | The final scan still found a secret, so the document was not written |
| 5 | The result is not good enough to publish: too little was summarized or reviewed, a serious review finding stayed open, the draft could not be completed or fitted to the size limits, the document failed its final check, or the run reached its time or token limit first; nothing is written to the output path and the line names a diagnostic file |
| 6 | The session is not on the gateway, a model the run needs has not passed the route check, or its agent file is not installed |
| 7 | The output file was changed while the run was working, or edited since the last run |

**It does not:** change the log, the code or git, or write anything at the output path other than the handoff document; merge several logs, score a log or pick the most relevant one (the caller picks one log first); or write a document when the log cannot be read, is empty or is a transcript with no conversation (the result line gives the reason).

**MCP servers:** none

---

### `/sc:help` - Installed Commands and Process Levels

**When to use:** List the SuperClaude commands and skills installed here, show the process-level table (three levels in the routing guide), and point to the routing guide. The command's own text still says "six process levels" in four places (`help.md` at tag `v6.4.0`); the table it prints has three rows, and the three-level table is the correct one. It is read-only and does not recommend a workflow; for that, see [How We Work](how-we-work.md).

**Syntax:**

```
/sc:help
```

**MCP servers:** none

---

### `/sc:impact` - Change Impact Report

**When to use:** Before you change a symbol, see what depends on it: for named symbols, or for the symbols a diff touches, it lists their definitions and their production and test dependents (direct callers plus transitive impact), and with `--tests` adds an advisory list of test files. It never edits code, runs tests or builds an index (use `/sc:graph` for index status).

**Syntax:**

```
/sc:impact <symbol>... | --diff [<base>] [--depth 1-3] [--limit N] [--tests] [--test-depth N] [--output-dir <dir>] [--caller <name>]
```

**Options:**

| Flag | Default | What it does |
|------|---------|--------------|
| `<symbol>...` | none | 1-30 bare names (no `Class.method` or path); use either symbols or `--diff`, never both |
| `--diff [<base>]` | `HEAD` when given without a value | Map the changed hunks of the diff to the symbols they touch |
| `--depth 1-3` | `2` | Transitive depth for impact |
| `--limit N` | `20` | Caller rows per symbol (1-100) |
| `--tests` | off | Add an advisory test list; it can add tests to a selection, never remove any |
| `--test-depth N` | codegraph's own | 1-5, only with `--tests` |
| `--output-dir <dir>` | `<worktree>/.dev/impact/<slug>-<timestamp>/` | Where `impact.md` and `return-contract.yaml` are written |
| `--caller <name>` | unset | Name of the calling skill; shortens the chat output to three lines |
| `--unattended` | off | Worker mode for a coordinator or script: no step waits for a person |
| `--report-dir <dir>` | unset | With `--unattended`, the folder that holds the worker contract (use it instead of `--output-dir`, never both) |

**Examples:**

```bash
/sc:impact parse_config                      # dependents of one symbol
/sc:impact --diff origin/integration --tests      # symbols a branch changed, plus advisory tests
```

When codegraph, the index or its lookup tools are not usable, it falls back to Grep, keeps going and reports `status: partial`. See the [codegraph guide](codegraph.md).

**MCP servers:** codegraph

---

### `/sc:init-lite` - Safe Context Audit

**When to use:** Audit the project-local SuperClaude context surfaces (`CLAUDE.md`, `.mcp.json`, `.claude/` settings, commands, skills, agents), estimate their context weight, and write a non-destructive report under `.dev/superclaude/`. It never modifies those context inputs and writes nothing with `--dry-run`.

**Syntax:**

```
/sc:init-lite --context-optimized [--project-root <dir>] [--output <path>] [--dry-run] [--scaffold] [--force]
```

**MCP servers:** none

---

### `/sc:issue` - GitHub Issue Claim and Create

**When to use:** Take an existing GitHub issue on the repository `origin` points at, or file a new one. `--claim` assigns the issue to you, checks whether its text is still accurate against today's code and the pull requests merged since it was opened, writes a summary (with an effort estimate in hours) and a next-step prompt under `.dev/issues/<N>/`, posts an accuracy-check comment and a claim comment, then creates (or reuses) an Orca worktree named `issue-<N>` and writes a handoff for the project's primary coordinator, which starts one Claude Code agent in it. How far that agent goes is the `--pipeline` level (below); nothing ever merges. Orca must be running: without it the claim stops with `E-ORCA-REQUIRED` before it assigns or posts anything. The claim also first reads the issue's GitHub "blocked by" links and stops with `E-BLOCKED`, naming each open blocker, while any is open (again before anything is assigned or posted); a list it cannot read does not stop the claim, and the final output says the check could not run. `--create` turns a description into an issue built from one of four templates (feature or bug, simple or complex). It sets the GitHub issue type (Feature, Bug or Test) and the Complexity issue field of your organization (Simple, Medium or Complex, from `--depth`), and applies the `enhancement` or `bug` label when the repository has it. Anything it could not set is listed in the final output.

**Syntax:**

```
/sc:issue --claim <number|url> [--pipeline worktree|full|none] [--submit] [--stage research|spec|plan|implement|debug] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]
/sc:issue --create "<description>" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]
```

**Options:**

| Flag | Mode | Default | What it does |
|------|------|---------|--------------|
| `--claim <number\|url>` | claim | - | The issue to claim: a number (`302`, `#302`) or an issue URL on the origin repo |
| `--create "<description>"` | create | - | The feature or bug description, as text or `@path` to a file |
| `--depth quick\|standard\|deep` | create | `quick` | How hard the command checks your flags and fills the body; `deep` uses the complex template |
| `--mode feature\|bug` | create | chosen by a worker | Picks the feature or bug template, the Feature or Bug issue type and the `enhancement` or `bug` label |
| `--type <type>` | create | chosen by a worker | Area of the change: `cicd`, `command`, `skill`, `agent`, `hook`, `cli`, `core`, `docs`, `tests`, `install` or `other`; a feature in `tests` gets the issue type Test, otherwise the area is recorded in `flags.md` and no label is applied for it |
| `--pipeline worktree\|full\|none` | claim | `full` or `worktree`, picked from the issue | How far the coordinator-started agent goes (see the levels below); omitted means the level is picked from the issue: a bug or a simple or medium feature of 16 hours or less gets `full`, a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; `worktree` and `full` create the worktree and write a handoff, and the coordinator starts the agent in it; `none` creates no worktree and launches no agent |
| `--submit` | claim | off | Only with `--pipeline full`: the agent also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`. Takes no value |
| `--stage research\|spec\|plan\|implement\|debug` | claim | none (the recommended chain) | The Project Status the issue is in; the issue watcher sends it, a person rarely types it. Step 1 of the next steps becomes that stage's command (`/sc:research`, `/sc:design` or `/sc:brainstorm`, `/sc:workflow`, `/sc:implement` on the issue's existing tasklist, `/sc:troubleshoot`; `--fix` only with `--pipeline full`) and the claim skips `/sc:recommend`. Valid with every `--pipeline` value; the work agent's last step is writing `.dev/issues/<N>/result.md`. With `--create` it stops with `E-CLAIM-ONLY-FLAG` |
| `--prepare` | both | off | Your yes to four setup writes for this issue: assign it, apply the watcher's trigger label, set the Project Status, set the Project Pipeline. It never sets `Approved` and records no grant row or approval. Takes no value |
| `--prepare-status <word>` | both | not requested | The Project Status to set, only with `--prepare`: `backlog`, `research`, `spec`, `plan`, `debug` or `ready`. It is set only when the current Status is empty or Backlog; `implement`, `in-progress`, `in-review` and `done` are not settable |
| `--prepare-level <word>` | both | not requested | The value of the Project's `Pipeline` field that the watcher reads later, only with `--prepare`: `none`, `worktree`, `full` or `full-submit` (the option Full Submit). It is not `--pipeline` |

`--depth`, `--mode` and `--type` work with `--create` only (`E-CREATE-ONLY-FLAG` with `--claim`); `--pipeline`, `--submit` and `--stage` work with `--claim` only (`E-CLAIM-ONLY-FLAG`), and `--submit` with `--pipeline worktree`, with `--pipeline none` or with no `--pipeline` stops with `E-SUBMIT-NEEDS-FULL` (write `--pipeline full --submit`). An explicit `--pipeline` always wins over the picked level. The issue watcher never relies on the default: it passes the Pipeline value of the issue as `--pipeline <level>`, with a `--stage` unless the issue is in Ready (`none` is one level among them). There is no repository option: the repository is always `origin`.

`--prepare` sets an issue up for the watcher in one command: it assigns the issue to you, applies the watcher's trigger label when the repository already has it, and sets the Project Status and Pipeline you name, reading each value back and listing anything it could not set. `Approved` stays the owner's: `--prepare` never sets it, records no grant row, and writes no Status or Pipeline on an issue that is already approved. Status is written only when a requested Pipeline is already in place or was set and read back; if the Pipeline could not be set, Status is reported as `Pipeline not set` and left alone, so the watcher never sees an acting Status beside the old Pipeline. A claim with `--prepare` and no `--pipeline` runs at level `none` (no worktree, no agent), because a manual start would block the watcher's later claim; `--pipeline worktree` or `--pipeline full` together with `--prepare` stops with `E-PREPARE-PIPELINE-CLASH`. An issue that is not on the Project yet is reported (`issue is not in the Project`), never added.

**Claim levels (`--pipeline`):**

With no `--pipeline` the claim picks `full` or `worktree` from the issue (see the options table above); an explicit `--pipeline` always wins.

| Level | What the coordinator-started agent does | Commit, push, PR |
|-------|------------------------------|------------------|
| `worktree` | Runs the steps of `next-steps.md` up to the plan boundary, prints the plan path and `Waiting for approval`, then waits until you run the printed implement command (a plain `approved` reply no longer releases it). For the stage `plan`: The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement. | No |
| `full` | Runs every step, implementation included, and leaves the changes in the working tree; the commands it runs may stage `.dev/tasks/` and nothing else is staged | No |
| `full` with `--submit` | Does the same, then commits, pushes a feature branch to `origin` and opens a PR through `/sc:pr-submit --monitor 3` | Yes; never merges |
| `none` | Stops after the comments: no worktree, no agent. You run `.dev/issues/<N>/next-steps.md` yourself from this checkout | No |

No level merges anything: people review and merge. The coordinator starts the agent with `worker-start`, behind the ccsession shim. The claim itself starts no agent: it ends after it writes the handoff record (`superclaude issue-pipeline handoff-create`, result `written`, `already` or `blocked`). The launch-level guard (issue 394) checks the routes its design lists for a claimed agent; it is not universal prevention, and several of its live observations were not run (OB-H1 items 2, 3, 4, 6, 7, 8 and 9, `/clear`, auto mode, persistent cwd, PID reuse, the L2 hook's own live refusal; see `docs/designs/sc-issue-launch-level-hook.md` section 19.8). When the guard is missing or not effective (for example not installed, not registered, or `jq` missing) the coordinator's `enforce` step refuses the start with `W-ENFORCEMENT-ABSENT`: no agent starts; run `superclaude install` and claim again. The coordinator also installs an L2 git `pre-push` hook in the clone's shared hooks directory (`git rev-parse --git-path hooks`, used by every worktree of the clone; issue 441). It refuses a push to `main` or `master` from a claimed agent with `L2-PROTECTED`; your own pushes as a person are not restricted. When the hook cannot tell who is pushing it refuses only pushes to `main` and `master`, with `L2-UNKNOWN` and the reason; when the reason is `stale` (a job record left behind by a killed session), run the `rm` command the message prints and push again. To remove the hook, delete both `pre-push` and `pre-push.launch-level` from that hooks directory. When the hook is not in effect the coordinator warns with `W-L2-ABSENT` and the start continues: the IR-7 refusal arrives switched off in the separate last #441 commit (`IR7_REFUSE = False`), so only the L1 guard enforces the limits for that worktree. The ship gate is open: OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, so a governed claim (`worktree` or `full`) may be used on a real issue. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure; the three seen in run FS are in `docs/designs/sc-issue-launch-level-hook.md` section 19.8).

**Examples:**

```bash
/sc:issue --claim 302
/sc:issue --claim 302 --pipeline worktree
/sc:issue --claim 302 --pipeline none
/sc:issue --claim 302 --pipeline full
/sc:issue --claim 302 --pipeline full --submit
/sc:issue --claim 302 --pipeline worktree --stage plan
/sc:issue --create "The sync check misses deleted skill files" --mode bug --type cli --depth standard
/sc:issue --create @notes/new-command.md --depth deep
/sc:issue --create "The sync check misses deleted skill files" --mode bug --type cli --prepare --prepare-status research --prepare-level worktree
/sc:issue --claim 302 --prepare
```

It posts directly to GitHub, without showing the comment or the issue body for approval first. The one exception is `--create`: it first checks every existing issue of the repository (a script reads them all, agents that have no shell tool screen a one-line summary of every issue and then read the whole body of every issue they flag, because other people wrote that text; no limit is set on how many issues are read or judged), and it asks one question only when the drafted issue contradicts what you said (your description, an instruction or a flag you passed), when an existing issue already asks for the same outcome (a Duplicate: nothing is posted, and you can have your details added as a comment on that issue instead) when one already covers part of the work (an Overlap: it recommends posting with the overlap stated or commenting instead, and you can overrule it), or when the new issue would block an existing one or be blocked by it (for each pair you choose "record the dependency", which writes it through GitHub's issue dependencies, or "name it in the body only"; with nobody to answer, every pair is named in the body only and listed as not confirmed). All of these go in that one question. It keeps and lists everything else it added. An existing issue that is only in the same area (Related) is never linked or listed, so loose links are not posted. It never creates labels, issue types or issue fields: a mode label that the repository does not have, and an issue type or Complexity field it cannot set, are skipped and listed in the final output. On claim it also assigns the matching ClickUp task, only when `CLICKUP_API_TOKEN` and `CLICKUP_WORKSPACE_ID` are set; `--create` never touches ClickUp. The claim itself never runs a step of `.dev/issues/<N>/next-steps.md`: the coordinator-started agent does, at the level you chose (with `--pipeline none` there is no worktree and you run them yourself from this checkout). A re-claim reuses the existing worktree and starts no second agent, also when you re-claim from inside the worktree: an earlier handoff of the issue that is not yet settled makes the new one `blocked`, and only the coordinator starts an agent. Worktree or handoff problems are warnings: the issue stays assigned and the comments stay posted.

**ClickUp settings (claim only, environment variables):**

| Variable | Required | What it does |
|----------|----------|--------------|
| `CLICKUP_API_TOKEN` | yes | Your own ClickUp personal token (`pk_...`); never printed or written to disk |
| `CLICKUP_WORKSPACE_ID` | yes | The ClickUp workspace (team) to search |
| `CLICKUP_LIST_IDS` | no | Comma-separated list IDs that narrow the search |
| `CLICKUP_MAX_PAGES` | no | Pages of 100 tasks to search, default `20` |

The task is found by the issue URL in its description or a custom field, or else by `#<N>` in its title, and is assigned only when exactly one task matches. The ClickUp result appears in the claim comment and never stops the claim: `not found`, `ambiguous (<count> candidates)`, `already assigned` and `error (<reason>)` all leave the GitHub assignment in place. `error (page_cap)` means the search reached `CLICKUP_MAX_PAGES` before it saw every task, so nothing was assigned; raise `CLICKUP_MAX_PAGES` or set `CLICKUP_LIST_IDS` and claim again.

**MCP servers:** auggie, codegraph

---

### `/sc:closeout` - Settle a Merged Pull Request

**When to use:** After a pull request merged on the repository that `origin` points at, whether the orchestrator merged it or a person did. The command checks that the pull request really merged, decides whether its issue is done, and settles two items: the issue and the worker's Orca task. Each item ends with a stated final status or an escalation that says why, so nothing is left silently in progress. After a done closeout of a merged pull request it also releases the finished worker's terminal, or keeps the terminal and says why. It starts after a merge and never merges.

**Syntax:**

```
/sc:closeout <PR> [--issue <N>] [--dispatch <id>] [--handback-clear]
```

**Options:**

| Argument | Required | What it does |
|----------|----------|--------------|
| `<PR>` | yes | A pull request number (`661` or `#661`) or its URL on the origin repo; a URL for another repo is refused |
| `--issue <N>` | no | The issue to settle, when the pull request names none or more than one |
| `--dispatch <id>` | no | The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal |
| `--handback-clear` | no | Attests that you read the coordinator's run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order to keep or not release this terminal or issue, and no open terminal ask. Without it closeout keeps the terminal. |

There is no repository option (the repo is always `origin`), no dry-run option and no close option. A bad or missing argument, an unknown or repeated flag, or a flag that needs a value and has none (`--handback-clear` takes none) prints the usage and stops with no write.

**What it does:**

1. A script reads the pull request state first. Only a merged pull request goes on; any other state stops the run with nothing written. It also compares the files the pull request held with the files the merge changed, and never uses commit ancestry.
2. The issue: the skill reads the issue's own criteria (Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion) against what the pull request and its linked pull requests delivered, and writes a verdict. `done` closes the issue once, with a note that says why it is done, what merged and who merged it. `not_done` leaves it open with one short note of what remains and hands the unmet criteria back to the orchestrator in the result. A case it still cannot tell after investigating is escalated with one question for a person. The words `Fixes`, `Closes` and `Refs` in the pull request body are shown but decide nothing. An issue that is already closed is left alone, and an issue that a person reopened after the note is not closed again.
3. The task: the worker's Orca task is set to completed, only after a read. Where the Orca Run is missing, that item says so and is escalated; it is not skipped.
4. The terminal: when the issue was closed as done, the pull request is merged, no hand-back is pending, the worker's Dispatch reads completed and you passed `--dispatch` and `--handback-clear`, closeout releases the finished worker's terminal through Orca's release operation, once, and reads the worker list again to check. In every other case it keeps the terminal and says why in the `terminal` field of the result. A kept terminal is released later by the coordinator, only after any hand-back round has ended or on the person's own order.

**What it writes:** one note on the issue and, for a done issue, one close; or one not-done note and no close. It updates the worker's Orca task when there is one, and after a done closeout it releases the finished worker's terminal through Orca's release operation. The skill's working files (an evidence file and a verdict file) live in a private temporary directory outside the checkout. It never edits or deletes a comment, never reopens an issue, and never stops, abandons or messages a worker; the release of the terminal is the only action it takes on a worker, and only on the Dispatch you passed. It never writes the word "deployed": completed means merged.

**The result:** one YAML block, printed last and also after a stop. It holds the verdict of the truth check, who merged, `status` (`complete`, `partial` or `stopped`), the status of the issue and the task, a `terminal` field (the terminal's status, the reason, the Dispatch id, the terminal handle and its state; a kept or failed terminal never changes `status`), the unmet criteria when the issue is not done, an `audit` field (a merged pull request that names the issue with a closing word while the done-check lists criteria not delivered is flagged; the audit only reports), and one fixed sentence for each escalation. People are credited by name; the agent and the model are never named.

**Who may run it:** a person or the orchestrator. It is never dispatched as a worker, because it writes to GitHub and to the coordinator's task.

**Examples:**

```bash
/sc:closeout 661
/sc:closeout #661 --issue 651
/sc:closeout 661 --dispatch <id>
/sc:closeout 661 --dispatch <id> --handback-clear
```

**MCP servers:** none

---

### `/sc:release-pipeline` - Run a Whole Release

Run `/sc:release-pipeline [--tests fast|full]` in your own IronClaude session, never as a worker. `--tests` sets the release testing mode: without it a patch release runs only the safety tests and a minor or major release runs them all, and a resumed run needs the same option again. It chooses the version, prepares a temporary checkout and waits for you to merge the prep pull request. Approval alone does not start testing.

Testing reports any workspace work left to you and asks for a decision after two failed fix rounds. A verified GO starts release immediately. After the merge-back and issue closure, the pipeline starts the Coder pin update if needed. Approve its held checks and merge the Coder pull request to finish. If interrupted, repeat the same command to resume, including during the pin wait.

---

### `/sc:release-prep` - Prepare a Release

**When to use:** At the start of a release, before release testing. The command runs the release page's prep items in a fixed order (choose the version, bump it, cut the changelog, write the release notes, regenerate the retire data), runs an early check of the result and makes one commit, then runs the docs update itself (user docs, technical docs, install and deploy scripts, brought current before the merge and with no tag needed), checks that the update left the five prep files as they were, makes a second commit, opens ONE prep pull request through `/sc:pr-submit --monitor 3` and stops at your hand merge. It never prints a command for you to run for the docs. Run it again after the merge with the version typed to get the commit to test (with no version it only prints the version and pull request number to check). It is for a person and is never dispatched as a worker.

**Syntax:**

```
/sc:release-prep [X.Y.Z] [--pr <n>]
```

**Options:**

| Argument | Required | What it does |
|----------|----------|--------------|
| `[X.Y.Z]` | no | The version to prepare: three numbers and no leading `v`. With no version the run only proposes one and writes nothing |
| `--pr <n>` | no | The number of the prep pull request, when its title is not the fixed one; needs a version |

A bad version, `--pr` without a version, an unknown flag, a flag with no value or a repeated flag prints the usage and stops with no write.

**The last line:** every run ends with one line, `RELEASE_PREP <WORD> ... next: <text>`. The word says where prep stands and the text says what to do next. `PROPOSED`: no version was given or prep has not started. `PREP_IN_PROGRESS`: edits exist in the tree and prep is unfinished; its `state` field says `committed` once the prep commit exists and `synced` once the docs commit exists too. `PREP_PR_OPEN`: the prep pull request is open and waits for your hand merge; prep ends here and prints no command for you to run. `PREP_PR_MERGED`: it has merged and prep has nothing left to run. `CHECKED_OK`: the early check passed. `PREP_MERGED`: the merge commit passed the check and the line carries the commit to test (release testing runs this check). `REFUSED`: the run was refused and nothing was written. `CHECK_FAILED`: a check leg failed. The skill prints `STOPPED` when it stops itself, as `RELEASE_PREP STOPPED code=<code> next: <text>` (from 6.4.1 each stop has a code): `E-BAD-ARGS` (bad arguments reached the skill directly), `E-NO-SCRIPT` (the checkout has no `scripts/release_prep.py`), `E-NO-ORIGIN` (`origin` is missing or not GitHub), `E-GH-AUTH` (`gh` is not signed in), `E-NO-LINE` (the script printed no `RELEASE_PREP` line), `E-CHECK` (a check leg still fails after two repairs, or no edit can repair it), `E-COMMIT` (the prep commit was refused, or a hook changed files), `E-SYNC` (the docs update did not finish; the stop names its report), `E-PROTECT` (the docs update changed a file prep owns, or its check failed a leg), `E-DOCS-COMMIT` (the docs commit was refused, or a hook changed files) and `E-SUBMIT` (there is no head branch, or pr-submit did not start or ended with no pull request). The check has nine legs; the ninth, `scope`, reads the index before the commit and, after the merge, the paths the merge changed, and fails on any path outside the five prep paths (task files under `.dev/tasks/` pass). Before the docs commit the check runs with `--docs` and the scope leg reads the staged docs paths; after the merge (in release testing's check) it also accepts the paths any commit of the pull request changed, the docs commit or a review fix; a path in a product-code folder never passes.

**Where it ends:** prep ends when its one pull request is open, green and clean (the pr-submit monitor has finished). The owner merges it by hand and prep is not run again after the merge. `/sc:release-testing` starts with the check of the merged prep pull request, and its merge commit is the commit to test.

**What it writes:** the five prep paths (version files, changelog, release notes and retire data) and one commit `chore(release): prepare X.Y.Z`; then the docs the update wrote, in a second commit `docs(release): sync the docs of X.Y.Z` that leaves the five prep paths alone, so a prep makes two commits; then the pull request that `/sc:pr-submit` opens. It never pushes by itself, never merges, never tags and never makes a worktree. A release prepped without the docs update is repaired after the tag with `/sc:post-release`.

**Examples:**

```bash
/sc:release-prep
/sc:release-prep 6.2.0
/sc:release-prep 6.2.0 --pr 1400
```

**Related:** `/sc:release-testing`, `/sc:release`, `/sc:post-release`

**MCP servers:** none

---

### `/sc:release` - Release a Tested Candidate

**When to use:** After `/sc:release-prep` merged the release data and release testing recorded a go for the exact commit. The command takes that commit from the staging branch to a merged release pull request, an annotated tag, a GitHub release and a merge-back. It is for a person and is never dispatched as a worker.

**Syntax:**

```
/sc:release <X.Y.Z> [--check]
```

**Options:**

| Argument | Required | What it does |
|----------|----------|--------------|
| `<X.Y.Z>` | yes | The version: three numbers and no leading `v`; the tag is `v` plus it |
| `--check` | no | Read-only: print the state and, in `NO_PR` or `PR_OPEN`, the checks before any write, then the result block with `status: checked` |

A bad version, an unknown flag or a repeated flag prints the usage only, with no result block and no write.

**How a run goes:** the command reads where the last run stopped (`NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED` or `DONE`) from git and GitHub, then checks the record, that the release branch holds nothing the candidate lacks, the release data and the CI checks. It opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head` and **waits in the background** for an approval or your merge in GitHub (the Merge commit button); it asks nothing. It then tags the merge commit (the script creates, compares, pushes and proves the tag), publishes the GitHub release from the merge commit's notes, opens the merge-back pull request (and waits the same way for its merge), posts the evidence on the parent issue and closes the issues.

**The result block:** one fixed YAML block printed after everything else the run prints, also after a stop. It holds the status (`complete`, `partial`, `stopped` or `checked`), the stop code, the record commit and parent issue, the release pull request, the merge commit and its two parents, the tag and what it points to, the GitHub release, the merge-back and one next step; a finished run ends with `next: none`. `next` is `none` only when the status is `complete`; after a stop or a failed read it holds the reason, and a tag that could not be made after the merge leaves the status `partial`.

**Stops:** eight codes, `ORIGIN`, `RECORD`, `NOT_ANCESTOR`, `PREP`, `REVIEW`, `CHECKS`, `PR_SELECT` and `MERGE_SHAPE`. `REVIEW` means the pull request waits for an approval or your merge, not a fault. A `PREP` stop says the prep stage (`/sc:release-prep`) has to finish first.

**What it writes:** one merge commit pinned to the tested head (never a squash, a rebase or an administrator merge), one annotated tag, the GitHub release, comments and closes on the parent issue and its open row issues, and the temporary checkouts it makes for `/sc:pr-submit`. It never approves a pull request, never moves or deletes a tag and never runs `/sc:post-release`.

**Examples:**

```bash
/sc:release 6.2.0 --check
/sc:release 6.2.0
```

**Related:** `/sc:release-prep`, `/sc:release-testing`, `/sc:post-release` (the repair after a tag), `/sc:pr-submit`

**MCP servers:** none

---

### `/sc:coordinator` - Project Coordinator Session (Skeleton)

**Status:** Operator only, and a skeleton. It is new in 6.4.0, so a machine installed from the `v6.1.0` tag does not have it. Wave 0 (the guide loader), the Run rule step, the Decide step of Wave 5 and the result block of Wave 9 are built; the other steps are placeholders. The command file says: "The other wave bodies arrive with later items." Today it is useful to the person who runs the Orca coordinator, not to everyday users.

**When to use:** You run the long-lived coordinator session of one project: the session that plans the work, creates one Orca Task per unit of work, starts one worker per Task and reads each worker's report. A person types it, or a script starts it on the person's recorded authorization. It is never a worker, and an assignment, a wake file or a message from another session does not start it.

**What is built:** the skill (`~/.claude/skills/sc-coordinator-protocol/`) fixes the layout: a file table, ten numbered waves whose reference files are read one at a time, and two output templates that are written as a stub first and filled section by section. Wave 0 runs a loader first, before any Run lookup or worker start. The loader reads the orchestration guide of the Orca version that is running, keeps its text in context only (never in a file), and stops without starting any worker when the guide cannot be read (`E-COORD-NO-GUIDE`, loader exit 3 or 4). A Run rule step follows Wave 0: before any worker start the session finds the project's existing Orca Run and rebinds to it, on every start, restart and resume, and it never creates a Run on its own judgement. The Decide step of Wave 5 (`watch`) and the result block of Wave 9 are built. The other seven wave files (`wake`, `start-worker`, `plan-approval`, `chain`, `pull-request`, `merge-gate`, `closeout`) each say "this file is a placeholder"; their first versions belong to issue 1158 and their full designs to issue 1159. Do not expect `/sc:coordinator` to start workers by itself yet.

**Syntax:**

```
/sc:coordinator
```

It takes no flags. Any argument prints the usage block and stops with nothing written. The session is named `COORD-<RepoName>`.

**Rules it holds (from the command file):** it never stores or paraphrases the Orca guide in a file; `~/.claude/WORKER-CONTRACT.md` and the approved plan win over any broader permission in the guide; it never tags or publishes a release, never interrupts a worker or answers its permission prompts, never reads or relays the sessions of another project, and does not restart work that was handed back without a new approval. It shows the merge-gate output and waits for the person's typed go, except on the owner's own pull requests under standing order O5.

**Related:** [`/sc:issue`](#scissue---github-issue-claim-and-create) (the claim writes the handoff the coordinator reads), [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) (wave 8 calls it), [`/sc:sweep`](#scsweep---read-only-run-worktree-and-session-report) (a read-only snapshot), and the [Orchestrator mode guide](orchestrator-mode.md).

**MCP servers:** none

---

### `/sc:iteration-plan` - Plan the Next Iteration

**Status:** For a person, or a coordinator session on the person's recorded authorization; never a worker, and it has no `--unattended` mode. It is new in 6.5.0, so a machine installed from the `v6.4.1` tag or an older one does not have it. It plans up to an approval brief and, after the approver's exact line, writes the approved board and issue rows with read-back (`apply --approved`), then closes the run and hands the plan to `/sc:iteration-clickup`.

**When to use:** You run the planning of one iteration for a team whose people, repositories and board are named in a team file (`~/.config/superclaude/iteration-plan.json` by default; `templates/team.example.json` in the skill shows the shape and is refused as it stands).

**What it does:** a driver script reads the team file and live GitHub and does every counting and checking step. Fixed-prompt workers (the `iterplan-worker` agent, which can only read and fill one stub file) write one judgment card per open issue of an in-scope repository, group the issues into themes and features and report the links between issues (a card is reused when its issue did not change). The session then selects and assigns the stories, builds a work map and the owner, feature and story handoff files, re-reads GitHub, plans the board writes, has one fresh reviewer check the plan against live GitHub and builds `approval-brief.md`. The approver answers with one exact line, `approved ap-<run id>-plan-<plan code>`, which may be followed by `without <kind>[,<kind>]`. After the approval the driver writes the approved rows in order and reads each back, and never writes over a value a person set. The session then runs `/sc:iteration-clickup` on the run folder and relays its result.

**Syntax:**

```
/sc:iteration-plan [--config <path>] [--iteration "<title>"]
/sc:iteration-plan --resume <run-id> [--refresh]
/sc:iteration-plan --status <run-id>
```

Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--config`, or `--refresh` without `--resume` prints the usage block and stops with nothing written.

**Options:**

| Flag | Takes | Default | What it does |
|------|-------|---------|--------------|
| `--config` | a path | the install default team file | Names the team file, in the start form only. |
| `--iteration` | a title in quotes | the first iteration that starts after today | Names the target iteration by its exact title, in the start form only. |
| `--resume` | a run id | none | Continues that run at its first wave not ended, never with `--config`; a run closed with `status --final` is not continued. |
| `--refresh` | nothing | off | With `--resume`: reads GitHub again, writes `refresh.md` and reruns from the cards, so only new and changed issues get workers. |
| `--status` | a run id | none | Prints the first wave not ended and the result block of the run. |

**Examples:**

```bash
/sc:iteration-plan
/sc:iteration-plan --iteration "<title>"
/sc:iteration-plan --config <path> --iteration "<title>"
/sc:iteration-plan --resume <run-id>
/sc:iteration-plan --resume <run-id> --refresh
/sc:iteration-plan --status <run-id>
```

**Output:** a run folder with the run record, the plan files, the handoff files, the plan review report and `approval-brief.md`, and one result block with nine keys printed last (not after a usage stop, a start as a worker or a wait). A wait ends with one `DECISION NEEDED:` line.

**Related:** [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton), [`/sc:issue`](#scissue---github-issue-claim-and-create), [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) (its not-done note is read as carry-over), [`/sc:iteration-clickup`](#sciteration-clickup---build-the-clickup-items-of-an-iteration) (reads the plan this command makes).

**MCP servers:** none

---

### `/sc:iteration-clickup` - Build the ClickUp Items of an Iteration

**Status:** For a person, or a coordinator session on the person's recorded authorization; never a worker, and it has no `--unattended` mode. It is new in 6.5.0, so a machine installed from the `v6.4.1` tag or an older one does not have it. It writes to ClickUp only through `apply`, on the approver's exact line.

**When to use:** You have an approved iteration plan made by `/sc:iteration-plan` and want it in ClickUp: one feature item per feature and, under it, one task item per person and feature, each with one assignee and the iteration's due date. You need a team file (`~/.config/superclaude/iteration-clickup.json` by default) that names the workspace, the list, the department field, the people and a `state_root` folder for the run folders, and a ClickUp personal token in the environment (the skill never asks for it in chat and never prints it).

**What it does:** a driver script does every step that can be counted or checked: it reads the plan, live ClickUp and live GitHub, works out the wanted items, reviews the previous iteration's items (each story is done, cancelled, moved, rolled over to the same or another person, dropped or newly planned) and lists the hand-made tasks. The session writes two short text fields per item from a template. The run stops at a preview and waits. On the approver's exact line `apply` creates the items, reads each back and reports anything that did not read back as planned, then settles old items only as approved (a comment, a comment then a close, or leave). It never deletes anything and never touches logged time. A hand-made task changes only when its action id is in the line. `apply --dry-run` lists every write it would make and sends none.

**Syntax:**

```
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir>|--previous none] [--config <path>]
/sc:iteration-clickup --resume <run id> [--config <path>]
```

Give exactly one of the two. Any other flag, no start form or two of them, `--plan-run` without `--iteration`, or a relative path prints the usage block and stops with nothing written. A run id with no run folder stops with `E-CLK-RUN-NOT-FOUND`.

**Output:** a run folder under the team's `state_root` (the plan, the live reads, the wanted items, `preview.md`, the approval, `record.jsonl` and `result.md`) and one result block printed last by the preview, by `apply` and after any stop. The preview waits with one `DECISION NEEDED:` line.

**Related:** [`/sc:iteration-plan`](#sciteration-plan---plan-the-next-iteration) (makes the plan this command reads and calls this command at its close), [`/sc:issue`](#scissue---github-issue-claim-and-create) (its `--claim` adds an assignee in ClickUp, which this command leaves alone). The design is `docs/designs/sc-iteration-clickup.md`.

### `/sc:pm` - Project Manager Agent

**Status:** A command. It runs only when you invoke it; nothing activates it automatically.

**When to use:** Agent-coordinated work when you want the PM agent's PDCA cycle. For choosing a workflow, prefer the levels in [How We Work](how-we-work.md): a vague idea goes to `/sc:brainstorm`, multi-file work to `/sc:workflow` then `/sc:implement`, and a new product or major feature to the full-specification workflow in How We Work (section 3.1), then `/sc:workflow`.

**What it does:**

- Loads project memory from `.superclaude/memory/` (not a way to resume work)
- Delegates to specialist agents (backend, frontend, security...)
- Runs PDCA cycle: Plan → Do → Check → Act
- Saves notes to project memory in `.superclaude/memory/` (not a way to resume work)

**Workflow:**

```
User: "I want to add authentication"
PM Agent:
  1. Activates Brainstorming Mode (if request is vague)
  2. Delegates to requirements-analyst
  3. Delegates to system-architect
  4. Delegates to security-engineer
  5. Delegates to backend-architect
  6. Delegates to quality-engineer
  7. Documents in CLAUDE.md
```

**Syntax:**

```
/sc:pm [request] [--strategy brainstorm|direct|wave] [--verbose]
```

**MCP servers:** context7, playwright, morphllm, tavily

**Key patterns:**

- Session Start Protocol (context restoration)
- Self-Correcting Execution (root cause first!)
- PDCA Document Structure (`docs/pdca/[feature]/`)

---

### `/sc:post-release` - Post-Release Follow-Through

**When to use:** Bring a release's external surface current: user docs, technical docs and install and deploy scripts. Because release prep runs this command itself, before the prep pull request opens and with no tag needed, you do not run it as a step of a normal release. Run it yourself only as the repair after a tag, for a release that was prepped without the docs update or for docs that drifted since. The command needs an existing release tag unless `--anchor` is given, and a repair run keeps the anchor that an earlier run stored.

**Syntax:**

```
/sc:post-release <version> [options]
/sc:post-release drift --manifest <path> --head <ref>
```

**Options:**

| Flag | Default | What it does |
|------|---------|--------------|
| `<version>` | required | A release version, for example `v1.4.1`: an existing tag, unless `--anchor` is given |
| `--output <dir>` | `docs/testing/<version>/` | Where the report and manifest go |
| `--anchor <commit>` | none | Run before the tag, anchored on this commit; it runs no install and commits nothing |
| `--since <commit>` | none | Start the delta at this commit instead of the stored anchor or the tag |
| `--protect <paths>` | none | One comma-separated value; a path ending in `/` is a folder. The run treats the listed paths as read-only |
| `drift` | none | First word: only print the read-only list of files changed since the docs update; it writes nothing |
| `--manifest <path>` | with `drift` | The manifest whose docs commit is the base of the list |
| `--head <ref>` | with `drift` | The commit to compare with |

**Examples:**

```bash
/sc:post-release v1.4.1
/sc:post-release v1.4.1 --output docs/testing/v1.4.1/
/sc:post-release drift --manifest docs/testing/v1.4.1/post-release-manifest.json --head <sha>
```

**Who runs it:** a person, in their own session. It is on the never-as-worker list, so a worker agent never runs it, and it has no `--unattended` mode.

**What it writes:** the report (`post-release-report.md`) and the manifest (`post-release-manifest.json`) in the output directory, plus the doc and script changes it makes. Both files exist from the start of a run and say `incomplete` until the last step marks them `complete`, so a run that stops half way leaves a stub that the next run never uses as its baseline. To resume or redo a run, run the same command again: an unfinished stub is replaced, and a finished version gets a `.new` pair that replaces the old pair only at the end.

**MCP servers:** none

---

### `/sc:pr-submit` - PR Review Auto-Remediation Monitor

**When to use:** Open a PR on the fork and, at `--monitor 1` or higher, arm an in-session monitor that polls for the Augment and Codex reviews (a reviewer that never shows activity on the PR is skipped), verifies findings, and sends verified ones to `/sc:troubleshoot`; higher levels also fix, push, reply and resolve. With no `--monitor` it runs level 3. `--monitor 0` only opens the PR; it never pushes to an upstream parent or to a protected branch.

**Syntax:**

```
/sc:pr-submit [--monitor {0,1,2,3}] [--max-rounds N≤6] [--poll-interval ≥30] [--timeout 600] [--silence-timeout 300] [--base <branch>] [--head <branch>] [--title ...] [--body ...] [--pr <N>] [--conflict-max-tier {0,1,2}] [--merge-guard {draft,off}] [--frozen-head] [--worktree <path>] [--output-dir <dir>] [--resume <run-log.jsonl>]
```

**Round cap:** at `--monitor 3`, when the review rounds are used up and only verified Medium findings are left, the run fixes them in one more validated commit and push without asking and without requesting a re-review, then waits for CI and reports that push. It happens at most once per run, never after the oversized-PR fallback, and not with `--max-rounds 0`; a High or Critical finding left stops the run as before.

**Merge conflicts:** `--monitor` defaults to `3`, but `--conflict-max-tier` defaults to `0` (detect and report only). These are independent ceilings: raising the conflict cap does not grant more monitor authority. Monitor 0 skips conflict handling; monitor 1 and above detect conflicts before the first review and report a per-file plan before editing. A branch that is merely behind the base is reported, not automatically rebased.

| Conflict cap | What it permits |
|---|---|
| `0` (default) | Detect and report only. Unresolved conflicts can still halt the run or skip CI; this is not a promise of a clean result. |
| `1` (opt-in) | Also regenerate a conflicted root `uv.lock` before CI. For eligible Tier 1 cases after a clean or report-only review, monitor 1 proposes and monitor 2 leaves a validated, uncommitted merge in progress; monitor 3 may push one validated merge of the recorded base tip. |
| `2` (opt-in) | Also resolve text/tree conflicts by stated intent, only before the first review at monitor 3. Requires at least two remaining review rounds, at most eight text-conflict files, a resolution record, a read-only grounding check and full tests. Re-triggers configured reviewers; an attributed re-review spends a round. |

Tier 3 conflicts need human resolution: for example protected/migration paths, binary files, symlinks, mode changes, unsupported lock/generated files or unclear intent. They are reported at monitor 1 or 2 and halt at monitor 3. There is at most one conflict cycle per run; late text conflicts halt rather than triggering continuous repair. A conflict that first appears while the CI wait is running gets one more Tier 1 sync only when no conflict cycle started earlier in the run; it needs `--conflict-max-tier` of at least 1 at every monitor level (with the default cap of 0 it ends with `tier_above_cap`), and with a cap of at least 1 monitor 1 only proposes and monitor 2 only leaves a validated uncommitted merge, both only after a `clean` or `report_only` review, and only monitor 3 pushes; a late text (Tier 2) conflict halts. A Tier 1 sync push uses no review round and sends no reviewer re-trigger, reply or thread resolution; it does not clear a non-clean review outcome. After a merge push, CI follows the new head: expected-but-missing checks keep polling and may time out as `ci_not_started`; unresolved conflicts skip CI as `pr_conflicting`.

**Merge guard:** `--merge-guard` defaults to `draft` and acts only at monitor `3`. The PR is a draft from the moment the run creates it or attaches to it until the final decision, so nobody can merge it by mistake while reviews, fixes, pushes and replies are in progress. It becomes ready once, at the final decision, after the reviewers and the CI checks on the final head are all answered; no fix cycle makes it ready. After that call the run watches for late reviews and puts the PR back to a draft when a late review finds something, a check on the final head fails, or the head moves; a check that is not proven green by the end of the window also leaves the PR a draft. A PR that was already a draft is never made ready by the run. If the run ends before the final decision, the final decision holds, or the run cannot read the PR's draft and ready history, the PR stays a draft and the output reports `merge_guard: held` with the reason and the clear command, `gh pr ready <N> --repo <REPO>`, which marks it ready by hand. `--merge-guard off` leaves the PR untouched and prints "Remediation is unprotected: --merge-guard off." once. Limits: the guard has no compare-and-set (a push that lands between its read and the ready call is detected afterwards, not prevented); a same-direction toggle by a person during an uncertain call looks like the run's own; concurrent guard writers are unsupported; and a repository whose workflows skip drafts never reaches a CI proof and always holds, so `--merge-guard off` is its supported path. A draft is a workflow barrier, not a universal lock. Drafts and ready transitions change which reviews run. The owner's run of 2026-12-14 on a disposable PR observed, on this fork: Codex reviews a draft only when asked with `@codex review` and starts no new review at the ready call; CI runs on a draft and starts nothing at the ready call. Augment is not settled: of two draft PRs, one answered an `auggie review` comment within about 3 minutes and the other did not within 10 minutes and reviewed after the ready call. These are two PRs on one day. Not verified: Augment's draft behaviour, that a draft blocks a merge through the web button, the API, auto-merge or a merge queue, and what happens to an armed auto-merge when the PR is turned into a draft. Read `isDraft` to tell a draft from a ready PR: where a review is required the merge state reads `BLOCKED` for both.

**Frozen head:** `--frozen-head` is for a pull request whose head must not change, such as a promotion or release pull request. Type it with `--monitor 3`, as the repo rule requires: `/sc:pr-submit --monitor 3 --frozen-head --head <branch> --base <branch>`. Before any step it caps the effective monitor at 1 (0 stays 0), forces `--conflict-max-tier` to 0 and skips the plan gate. The run still waits for the Augment and Codex reviews, verifies findings and records them in the run log (`finding_verified` and `route_decision`), and waits for CI only when the review outcome arms the CI wait (a run that ends proposed with verified findings does not), but it never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles draft state. Its report says the head is frozen instead of asking "fix these? y/n". A fix goes in a separate pull request, or the candidate is dropped and a new commit is promoted. This is a rule the model follows, not a mechanical push block; the run log records the freeze, so `--resume` keeps it. When Augment declines a very large pull request, one fallback review comment may still be posted; the head does not change.

**Worktree:** `--worktree <path>` is for a coordinator that runs the job for a branch checked out in another worktree of the same repository. Every git step, the validation commands, the plan gate and the script starts act on that folder; the run log and the output directory stay in the folder the command was started from. The branch and commit of that folder are compared with the pull request head, and a mismatch still halts with `pr_head_mismatch`. A path that is not a worktree of the same repository halts with `worktree_invalid` before anything is created or touched. Type the flag again with `--resume`.

**Examples (run in Claude Code, not a shell):**

```text
/sc:pr-submit --pr 42 --monitor 3                         # conflicts detected and reported only
/sc:pr-submit --pr 42 --monitor 3 --conflict-max-tier 1   # opt in to root uv.lock regeneration
/sc:pr-submit --pr 42 --monitor 3 --conflict-max-tier 2 --max-rounds 2
/sc:pr-submit --monitor 3 --pr 42 --worktree <path>       # coordinator: the PR branch is checked out in another worktree
```

**Safety and recovery:** use conflict resolution only on PRs from collaborators you trust with your credentials. Regeneration, tests and commit hooks execute project code. The lock trust gate is a narrow check, not a sandbox: Git/URL dependency sources are not covered, and Python 3.10 has no built-in TOML parser so that gate fails closed. The tracked tree must be clean and no foreign operation may be in progress. The skill does not stash changes, rebase a published head or force-push. At monitor 2, review and finish the uncommitted merge yourself, or abort it. Other halt messages say whether the owned merge was aborted or left for inspection; resume checks its recorded ownership and push state, never aborting a foreign merge or blindly publishing an uncovered local commit. Undo a published merge with a new revert commit, not rewritten history.

The run reports the highest conflict tier, the conflict outcome and a separate Tier 1 sync-push count (`sync_tier`, `sync_outcome`, `sync_push_count`). See [PR Submit Command Flags](flags.md#pr-submit-command-flags-scpr-submit) and the shipped protocol's `refs/conflict-mechanical.md` (cycle/recovery) and `refs/conflict-intent.md` (Tier 2) for details. This is an attended skill workflow, not a background conflict-resolution service.

`--yes` was removed in 5.0.0 (it was accepted but never read); drop it from your scripts.

**MCP servers:** auggie

---

### `/sc:recommend` - Refined-Prompt Builder

**When to use:** Describe a goal and get a paste-ready prompt that hands it to the right local skill, command, agent or native-tool sequence, checked against the source files; with `--plugin` it searches the Claude plugin and community skill ecosystem instead. It reads [How We Work](how-we-work.md) first and only recommends commands and flags that exist.

**Syntax:**

```
/sc:recommend <goal description> [--plugin] [--eval <mode>] [--minstar <N>]
```

**MCP servers:** auggie, tavily

---

### `/sc:release-split` - Release Split Analysis

**When to use:** Analyze a release artifact (spec, roadmap, tasklist or refactor plan) for natural split points and get a neutral split or no-split recommendation with fidelity verification. It does not execute the resulting release plans or produce tasklists or roadmaps directly.

**Syntax:**

```
/sc:release-split <spec-file-path> [options]
```

**Options:**

| Flag | Default | What it does |
|------|---------|--------------|
| `--output <dir>` | `<spec-dir>/release-split/` | Where all artifacts go (paths under `.claude/skills/`, `.claude/agents/` or `.claude/commands/` are refused) |
| `--depth quick\|standard\|deep` | `standard` | Analysis depth |
| `--interactive` | off | Pause for your confirmation between parts |
| `--resume-from <proposal>` | - | Start from an already validated split proposal |
| `--no-split` | off | Skip split analysis; check the release as one piece |
| `--agents <specs>` | `opus:architect,sonnet:analyzer` | Agents that write competing split proposals (at least 2) |

Full option list: `~/.claude/commands/sc/release-split.md`.

**Examples:**

```bash
/sc:release-split path/to/release-spec.md
/sc:release-split path/to/release-spec.md --depth deep --interactive
```

**MCP servers:** context7

---

### `/sc:release-testing` - Test a Release Candidate

**When to use:** When you decide to test a release candidate. Typing the command is the owner's "promote now". On the repository that `origin` points at it puts one development commit on the staging branch through a pull request pinned to that commit, files and runs the release regression tests, loops fixes, then records your go or no-go for `/sc:release`. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run. Its first step is the check of the merged prep pull request: only the allowed release and docs files, and its merge commit is the commit to test (release prep is not run again after the merge).

**Syntax:**

```
/sc:release-testing [--commit <sha>] [--fast] [--coder-repo <owner/repo>] [--coder-workflow <file>]
```

**Options:**

| Argument | Required | What it does |
|----------|----------|--------------|
| `--commit <sha>` | no | The development commit to test: 7 to 40 hex digits. Without it, the merge commit of the merged prep pull request (found by the prep check). A run in progress for another commit is not replaced |
| `--fast` | no | No value. Files and runs only the catalogue tests whose safety column is yes. The mode is fixed when the parent is filed: a resumed run keeps it, and `--fast` against an open full parent stops |
| `--coder-repo <owner/repo>` | no | The Coder repository that holds the staging template workflow. Without it, the skill setting `CODER_REPO` is used |
| `--coder-workflow <file>` | no | The workflow file of that repository that builds the Coder test template. Without it, the skill setting `CODER_WORKFLOW` is used. The branch the workflow runs from is the skill setting `CODER_REF` |

An unknown flag, a flag with no value (`--fast` is the one flag that takes none), a repeated flag, a `--commit` that is not 7 to 40 hex digits, a `--coder-repo` that is not `owner/repo` or names the public upstream project, a `--coder-workflow` that is not a `.yml` or `.yaml` file name or any argument that is not a flag prints the usage and stops with no write.

**What it does:**

1. Intake: one script (`scripts/preflight.sh`) reads the three branch roles (development, staging, release), checks that `gh` is signed in and `jq` is installed, and checks the merged prep pull request. A missing role or tool stops the run with nothing written.
2. Promote: `file-tests.sh open` opens the candidate parent issue (every issue is filed unassigned, and nothing is asked first), and `scripts/promote.sh run` puts the commit on the staging branch through a pull request pinned to it. A person approves or merges that pull request by hand when a rule asks for it, and the command waits for that in the background and goes on by itself. Once the commit is on the staging branch, the command starts the Coder test template build for that commit (`scripts/build-template.sh run`): one dispatch of the staging template workflow, the run read back, and the new template version reported. A failed build is reported and the tests go on; the schedule of that workflow stays as a backstop.
3. File and run: `file-tests.sh rows` opens one issue per catalogue test (with `--fast`, only the tests whose safety column is yes). The command runs every `agent` and `live` row, grades each finding by its consequence and posts each result, with its commands and exit codes, as one comment on the row's issue (`scripts/record.sh result`). Rows of kind `human` are listed in the result and never run.
4. Fix loop: a failed row with a Blocking finding becomes a bug issue and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3`), merged through `promote.sh merge` once it has landed (the command waits for it) and settled with `/sc:closeout`. Rows the fix touches run again. There are at most 2 fix cycles (3 passes) per candidate.
5. Record: `scripts/record.sh build` writes the Release Candidate Record and its verdict (PASS, FAIL or ESCALATE) from the evidence. On a PASS verdict the command files one issue for each Medium finding, shows a read-only list of the files changed since the docs update (a prompt for you, not a gate), posts GO with `record.sh post` and asks nothing. GO is posted only over a PASS verdict; NO-GO is posted only on your word. The command then runs `record.sh check`, the one check `/sc:release` runs, and prints `next` in words (the release stage is next) only after that check passes.

**What it writes:** the candidate parent issue, one issue per test, a comment of evidence on each, bug issues and fix pull requests for Blocking failures, the promotion pull request and its merge, one dispatch of the Coder staging template workflow, and the posted record. Working files live in a private temporary directory outside the checkout. It sets no trigger label, no `Approved` value and no Pipeline on a test issue, so the issue watcher never claims one.

**Waiting on you (6.4.1):** the one time the session waits on the owner (the escalation after two failed fix rounds, or a waiver that needs your own words) its message ends with a last line that starts exactly `DECISION NEEDED:` and holds the question; on a wait, that line is the only text after the result block. The command never edits product source in your checkout: a fix is written by an agent in its own worktree.

**The result:** one fixed block, printed last and also after a stop (a usage stop prints only the usage). It names the candidate, the parent issue, the promotion pull request, the passes, the rows, the verdict, your decision, the line of the record check, the open `human` rows, any escalation, the stop code and `next`.

**What it will not do:** merge anything by hand, approve a pull request, bypass a rule or push anywhere but `origin`; type a branch name; run a `human` row, waive a `safety` row or waive any row without your own quoted words; record a PASS over an open Blocking finding; type the verdict, edit a posted record or post GO over a FAIL verdict; start a fourth pass on one candidate; write to the Coder repo except the one dispatch of the staging template workflow; or show or post a secret. It does not build the identity file that holds the branch roles or the staging branch: those are separate items.

**Who may run it:** a person or the orchestrator. It is never dispatched as a worker, because it opens issues and merges pull requests.

**Examples:**

```bash
/sc:release-testing
/sc:release-testing --commit 3f2a9c1
```

**Related:** [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) (settles the bug issue of a fix) and [`/sc:post-release`](#scpost-release---post-release-follow-through) (its read-only `drift` route runs at the go decision). The skill is `~/.claude/skills/sc-release-testing-protocol/` and the design is `docs/designs/sc-release-testing.md`.

**MCP servers:** none

---

### `/sc:swarm-wizard` - Guided Swarm Launcher

**When to use:** Run the `superclaude swarm` multi-model review without being a swarm expert: it interviews you about what to review and why, picks the lens and flags, proves the pipeline with a stub dry-run, then asks before launching a real run and summarizes the outcome. It never launches a real-model run without your go-ahead and a passing dry-run.

**Syntax:**

```
/sc:swarm-wizard [--goal <text>] [--target <path>] [--output <dir>] [--real] [--detached] [--advanced] [--yes]
```

**MCP servers:** none

---

### `/sc:sweep` - Read-only Run, Worktree and Session Report

**When to use:** A coordinator (or you) wants one snapshot of what the sessions of a supervised Orca Run are doing: which wait on a person, which look idle or finished, which worktrees hold changed or unpushed work, and what could not be read. It only reads. The coordinator runs it in its liveness sweep when the report `latest.json` is not fresh and scoped to its Run, at most once every 5 minutes (rule WC-16 in `~/.claude/WORKER-CONTRACT.md`); you can also type it. The sweep module also declares a 300-second cadence (`cadence_s`, shown by `superclaude engine status`); nothing in the package schedules that tick (a cron line you install does, see `docs/developer-guide/sweep-engine-runbook.md`), so the five-minute rule stays the live rule. A dispatched worker never runs it.

**Syntax:**

```
/sc:sweep [--run <id>]... [--window <N>h|<N>d] [--root <dir>] [--output <dir>]
```

| Flag | Default | Meaning |
|---|---|---|
| `--run <id>` | the Run bound to this terminal, else the Runs of the Run ledger | An Orca Run id (`run_` plus 12 lowercase hex digits). Repeat it to read several Runs; duplicates are read once. With no bound Run and no `--run`, the Run ids come from the Run ledger that `superclaude sweep ledger` builds (the report header says so, and adds the ledger's age when it is over 90 minutes old; see the [Run ledger guide](run-ledger.md)). With no usable ledger the command exits 2 with a message that asks for `--run <id>` and says to run `superclaude sweep ledger` first. |
| `--window <N>h\|<N>d` | `6h` | How far back a session counts as active (at most `720h` or `30d`). It bounds activity only; open Tasks, questions and unread reports are listed whatever their age. |
| `--root <dir>` | the checkout above the current folder | The checkout root; it must hold `.git`. It also decides which project is read. |
| `--output <dir>` | `<root>/.dev/sweeps/` | The report folder: that folder or one below it. |

**Which project it reads.** The sweep reads only the project of `--root`: that project's main checkout and the worktrees Orca keeps for it under `<workspaces>/worktrees/<Repo>/`. It reads no other project's worktrees, transcripts or Runs, and its report names none of them. It opens each ccsession tab file to see which folder the tab was launched in (a file name does not name a project), and keeps only the entries of this project. There is no flag to read every project; to sweep another project, run it with that project's `--root`. When the checkout is not recognised, the sweep reads the root alone and the report says `Project folders: <root> only`. A Run found only through the ledger is kept when one of its workers works inside the project; a ledger Run with no worker rows is not listed, and the ready Tasks of ledger Runs are not shown. A Run named with `--run` is always listed, but its ready Tasks that no worker holds are not shown (the report counts the ones it hides); to see them, leave out `--run` so the sweep reads the Run bound to this terminal. The ledger lists Runs by their worker identifiers, so the sweep still asks Orca about a ledger Run that has no worker identifiers (it publishes nothing from it unless one of its workers works inside the project). The ready Tasks of the bound Run are shown without an ownership check, because the bound Run is the project's own.

**What it reads:** Orca through a fixed allowlist of 12 read-only command forms over 7 verbs (`run-current`, `worker-list` with and without paging, `worker-show`, `task-list`, `worktree ps`, `worktree list` and `worktree current`; four of the twelve, `worktree list`, `worktree current` and the two `worktree ps --agent-wait` forms, are allowed but not called in Phase 1), `git status` in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder it also rewrites `latest.json` in place with the same JSON (the file `superclaude observe` reads; the old content is first copied to `latest.json.bak`, so a tab kept open on the file follows it) and deletes its own reports older than one hour.

**What you get:**

- One report, `<root>/.dev/sweeps/<YYYYMMDD-HHMMSS>-sweep.md`, ending with `Report complete`. It has thirteen sections: header, source coverage, waiting on a person (a), asks waiting for the owner (always printed), waiting on a person (b), could not determine, retained problems, sessions, worktrees, historical, shift brief, what could not be determined, and a footer. Every session lands in one of nine classes (waiting on a person, stalled (proved), fenced, working, finished, idle, person session (active), could not determine, live but silent). Workers that settled in Orca, have no readable contract and match no other rule are listed under "Settled workers with no contract read" inside could not determine, and having no readable contract never makes a worker finished or safe to close; the one exception is a worker whose Orca body starts with `guard refused:`, which its own rule can class as finished without a contract, and which is not in that group. The sessions table also states `Safe to close`, `Removable` and `Next inspection`; these are observations, not advice, and the coordinator or person decides.
- One JSON object on standard output. By default it is the compact one (`schema_version` 2, `report_path` and `summary`). `superclaude sweep run --json-version 1` prints the full one (schema version, scope, window, `orca_available`, sources, rows, worktrees, `summary`, `report_path` and more).
- Exit codes: `0` the report was published; `1` an internal error or a publish failure (the message starts with `[sweep <stage>]`); `2` a usage error, with nothing written.
- A chat reply that prints the session counts and the report path. It follows the normal reply format, except for the one narrowly defined reply that an assigned coordinator session sends after a successful run (see the sweep chat-summary exception in the `pragmatic` output style).

**Phase 1 limits (read these before you trust a count):**

- The classes `stalled (proved)` and `fenced` are never observed in Phase 1, so a zero there means nothing. The counts carry the mark `(not observed in Phase 1)`.
- `working` rests first on the session's own log: a reply, its own or a helper's, in the last 45 minutes can make a session `working`, even when Orca reports its job as succeeded, partial, failed or stopped (a closed job). The rules for `waiting on a person` are tried before it and can take the row. Without such a reply, a worker can still be `working` when Orca's liveness verdict is `live`, its outcome is `in_progress`, and its `agentWait` field is present and null. The names of those fields were captured from a running worker on 2026-11-16. What a non-null `agentWait` means was never captured and stays UNVERIFIED: an earlier rule takes such a row before `working` is tried.
- `live but silent` is a request to look at a worker, never a stall verdict. Only a worker with an Orca row and a readable log joined to it can get it, when the sweep read no reply from the session in the last 45 minutes and either Orca still calls the worker live, or a reply, its own or a helper's, came after Orca closed the job. One exception to the 45 minutes: when the session's log shows that its turn ended with nothing left to wait for (no unfinished background job or helper, no wakeup, cron, scheduled task or `worker-start`) and no helper log is newer, a live worker whose job is not closed, or one that replied after the close as above, is reported `live but silent` at once. When the log cannot show that, the 45 minutes apply. One command that runs longer than 45 minutes can look the same. A silent session with no Orca row, a doubtful join between a row and its log, or a job that is not closed and that Orca does not call live is not reported silent.
- `Safe to close` and `Removable` never say `yes`.
- Remote hosts are never scanned, so every total is a lower bound.
- During an Orca outage on an exit 0 run, the report states the outage, but the coordinator's short chat reply prints the counts and the path alone.
- The size limits (1 MiB for a contract, 8 MiB of command output) and the transcript read limits below are proposed values. A transcript up to 4 MiB is read whole. A larger one is read back from its end in 1 MiB chunks to the last person's reply, at most 32 MiB per file. A file that reaches that cap without a person's reply is shown as an unscanned ask source (a `claude project ... scan cap` row), and its session is listed in `unknown_rows` when the file is readable, so the scan is not reported as complete. The one exception is an old session that the stale rule (issue 1285) leaves out of ask coverage: its scan-cap row stays in Source coverage but does not count against `ask_coverage.complete`. The 8 MiB output limit is checked after a command exits, and the 10 second per-call timeout stops a runaway.

**MCP servers:** none

**Related:** [Orchestrator mode guide](orchestrator-mode.md) (how the coordinator, sweep and closeout fit together), [Observer guide](observer.md) (the live dashboard), [How We Work](how-we-work.md) (routing rows for supervising a Run), `docs/designs/orchestrator-mode.md` (the design), and the Phase 1 follow-up issue IronbellyOrg/IronClaude#534.

---

### `superclaude project-setup` - Set Up a New GitHub Project

**When to use:** a repository is new to the agent workflows and you want to see, and create, what it still lacks. It is a terminal command, not a slash command.

**Syntax:**

```
superclaude project-setup check [--repo-dir PATH] [--project N] [--json]
superclaude project-setup apply --confirm DIGEST [--repo-dir PATH] [--project N]
superclaude project-setup apply --files --development B [--staging B] [--release B] [--repo-dir PATH]
superclaude project-setup finish [--repo-dir PATH] [--project N]
```

`check` writes nothing. `apply --confirm` writes to GitHub after a typed confirmation, `apply --files` writes absent starter files into the checkout (no issue form when the form folder already holds files, or the owner supplies default forms or they cannot be read), and `finish` records a local sign-off. Rows, manual steps and limits: `docs/designs/project-setup.md`.

---

### `/sc:worktrees` - Remove Merged Worktrees

**When to use:** Git worktrees pile up after their pull requests merge. This command lists every worktree of our repos with the reason it is kept or removable, saves the untracked and ignored `.dev/` files of a finished worktree to the evidence repo, and removes the worktrees whose work is safe. A worktree with no merged pull request can be saved and removed with a reason a person states (`--as <label>` on `archive` or `retire`). `list`, `retire` and `prune` are dry runs unless you type `--apply`. Plain `archive` writes to the evidence repository without `--apply` and removes nothing; `archive --as` does not (it is a dry run without `--apply`); and `prune` without `--apply` writes only its local report files. Use it after a pull request merges; the answer to "when do I remove a worktree after its pull request merges" is: after the pull request merges and every rule below holds.

**Syntax:**

```
/sc:worktrees <list|archive|retire|prune> [<worktree>] [--as <label>] [--apply] [--skip <path>] [--out <dir>]
```

**Options:**

| Argument | What it does |
|----------|--------------|
| `list` | Prints the table of every worktree of every repo of ours, with its decision and reason. Removes nothing |
| `archive <worktree>` | Runs only the save step for one worktree and prints `VERIFIED` when the saved copy matches GitHub. Plain `archive` writes to the evidence repo without `--apply`; `archive --as` does not (see `--as`); neither removes anything. Without `--as`, saving tracked edits or later commits as a patch and a bundle is not built; such a worktree is kept |
| `retire <worktree>` | Removes one worktree whose work is safe. Run it from outside that worktree. It takes a path or a unique folder name |
| `prune` | Applies the same decision to every worktree. Without `--apply` it prints the table and writes `prune-<UTC stamp>.md` and `.json` under `--out`; with `--apply` it removes the removable ones |
| `--apply` | Actually removes (`retire` and `prune`). Without it nothing is removed, closed or cleared |
| `--as <label>` | `archive` and `retire` only, never `prune` or `list`. The label is one of `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>`. The reason is typed by a person. `archive --as` is a dry run until `--apply`; with it, it also saves tracked edits as patches and commits on no remote branch as a bundle. A possible secret refuses the save, and an open issue refuses both verbs. A process inside, or a failed process scan, refuses `archive --as` even with an Orca terminal open; `retire --as` treats a process inside as it does without `--as`. `retire --as` keeps the idle floor and the pinning keeps. `archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
| `--skip <path>` | `archive` and `retire` only, for a person only, like `--as`; the coordinator and workers never pass it. Leaves this worktree-relative file or folder out of the save; it is listed in the saved copy's manifest and deleted at retire, unless a committed file under `.dev/tasks/` holds its SHA-256: then `retire` keeps the worktree and names the file and the record (an empty file and a file whose contents are also in the saved copy do not count); copy the file into `.dev/evidence/` or delete it, then run again. Repeat it for more paths. A path that matches no file to save, or that lies inside a folder that is saved or left out whole, refuses the save |
| `--out <dir>` | The folder for the table files and the per-repo lock files. Never inside a worktree. Default `~/.local/state/worktree-cleanup` |

**The nine rules.** A worktree is removed only when all of these hold, and the first one that fails is the reason shown: (1) it is a linked worktree of one of our repos, not the main checkout, not the folder you run in, not locked and not detached; (2) its own pull request is merged, judged from the pull request and not from commit ancestry; (3) nothing was added after that pull request; (4) every issue it relates to is closed; (5) nothing unsaved is in it, which means no changed tracked file, no untracked file outside `.dev/` and no ignored file that is not build output; (6) nothing but its own Orca terminals is using it; (7) it has been idle for the idle floor (7 days) and is not new; (8) it is not pinned in Orca and has no keep file; (9) every results file of Decide's side-by-side trial under its `.dev/decide/shadow/` is on the development branch on GitHub (the role in `.github/branch-roles.conf`; any remote-tracking branch where none is named), else the reason is `shadow results not on GitHub`. Anything the command cannot read counts as a reason to keep the worktree. Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files or untracked files outside `.dev/`; untracked files outside `.dev/` are saved under `--as`, with the token and URL-password checks. For `retire --as` the other rules apply as written. `archive` stops only for rules 1 to 5; under `--as` it also stops for a process inside the worktree or a failed process scan; the idle floor and pinning never block a save.

Rule 4 counts only an issue named by the pull request's closing reference, the branch name or the folder name; an issue only mentioned elsewhere (the pull request title or body, the Orca card comment, the Orca linked issue) is shown but never keeps the worktree. Rule 5 treats these ignored files as generated, judged by content: the issue claim's `.claude/settings.local.json` when it holds exactly what the claim writes, a file in `.claude/output-styles/` that is byte for byte its sync-dev source, a `.claude/scheduled_tasks.lock` whose process is gone (a dead session's lock), and the folders a fixed table lists as build or test output for that repo (for IronOrca `.tmp/vitest-zod-cache`, `.anti-slop-plugin`, `.cache/typecheck` and `out`); any other ignored file still keeps the worktree. Rule 6 no longer keeps a worktree for an unreadable process that is one of Orca's own helpers (its command under `/opt/Orca/` with a `--type=` argument) when its command line does not name the worktree. A save counts at most 200 files per package, and the evidence spool is counted by owner folder: each `.dev/evidence/<owner>/` folder counts as one file, all its files are saved inside the archive and never dropped, and a `--skip` that matches a file under `.dev/evidence/` refuses the save. Files outside `.dev/` and `.superclaude/` and the spool folders always count first, and when they alone pass the limit the save is refused and a person passes `--skip` for files outside `.dev/`; of the rest, small summaries (`.md`, `.txt`, `.json`, `.yaml` and `.patch` under 1 MiB) are kept first, then shallower and smaller files, and what does not fit is not saved, is listed in the saved copy's manifest and is deleted at retire. Gate logs (`gate-*.log` and `gate-*.txt` under `.dev/issues/<number>/`) are never saved and are deleted at retire. One exception covers every file left out of the save, gate logs and `--skip` paths included: when a committed file under `.dev/tasks/` holds the SHA-256 of a left-out file, `retire` keeps the worktree and names the file and the record. An empty file, and a file whose contents are also in the saved copy, do not count. Copy the file into `.dev/evidence/` or delete it, then run again. A left-out file that cannot be read stops the removal as failed, also when the same contents are in the saved copy: delete it or make it readable, then run again. The check costs little: each non-empty left-out file is read once and the committed records are searched once per 1000 checksums (a few seconds in this repository), and nothing is read when no file is left out. A checksum that a record writes in mixed upper and lower case is not matched. A `<worktree>` is a path, a unique folder name or `REPO/FOLDER` (the repo folder's name and the worktree folder's name).

**What a removal does, in order:**

1. Saves the untracked and ignored `.dev/` files to the evidence repo, checks the saved copy against GitHub and prints `VERIFIED`.
2. Closes the worktree's Orca terminals, only after every rule passed and the save was verified.
3. Checks the worktree again; a change or a process still inside keeps it.
4. Clears exactly the saved files and the files left out of the save (paths named with `--skip`, files over the limit and the not-saved gate logs), and nothing else. Before any terminal is closed it reads the left-out files: when a committed file under `.dev/tasks/` holds the SHA-256 of one, the worktree is kept and the run names the file and the record (an empty file and a file whose contents are also in the saved copy do not count; this holds for a `--skip` path too); copy the file into `.dev/evidence/` or delete it, then run again.
5. Removes the worktree without force, removes its local branch with the safe form of the branch delete (a branch that git says is not fully merged, as after a squash merge, is reported as kept), and reads the result back.

A failure at any step keeps the worktree and shows the cause.

**Environment** (names only; the command never prints a value): `GH_TOKEN` (GitHub access for the checks and the evidence push), `RUN_EVIDENCE_REPO` (the evidence repo, default `IronbellyOrg/run-evidence`), `RUN_EVIDENCE_DIR` (the local clone of it) and `WORKTREE_CLEANUP_IDLE_DAYS` (the idle floor, default 7).

**Exit codes:** `0` the run completed; `64` a usage error, or a `retire` of a worktree that is not removable; `69` a lookup or a removal failed (the table still shows what happened).

**The daily automation:** `scripts/worktree_cleanup_orca_automation.md` holds the definition of an Orca automation that would run the cleanup once a day. It is written and not switched on. When it is switched on, its first week should report only. Nothing here creates or runs it.

**Stops outside a checkout:** the command runs only inside an IronClaude checkout that has `scripts/worktree_cleanup.py`; anywhere else it prints that and runs nothing.

**Who may run it:** a person, or the coordinator after the person's yes in chat for that exact worktree (`archive` first, then `retire --apply`, never `prune`, and the coordinator or a worker never passes `--as` or `--skip`). It closes terminals and removes work, so a dispatched worker never runs it: it is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`.

**Examples:**

```bash
/sc:worktrees list
/sc:worktrees archive issue-687
/sc:worktrees retire issue-687 --apply
/sc:worktrees prune --out ~/worktree-reports
```

**MCP servers:** none

---

### `/sc:task` - Enhanced Task Management

**When to use:** A small, direct change: one source file plus its test, five edits or fewer, and you know exactly what it should be (level 2 in [How We Work](how-we-work.md)). Work that touches more than one source file or needs more than five edits needs a written plan (`/sc:workflow`, level 3).

**What it does:**

- Prints a `Tier:` line at the start (`STRICT`, `STANDARD`, `LIGHT` or `EXEMPT`)
- `STANDARD` and `STRICT` run the full protocol, including the affected tests
- `LIGHT` (typos, comments, formatting) and `EXEMPT` (no code change) skip its checks, so run the test yourself afterwards

**Syntax:**

```
/sc:task [operation] [target] [--strategy systematic|agile|enterprise] [--compliance strict|standard|light|exempt] [--verify] [--skip-compliance] [--force-strict] [--parallel] [--delegate] [--no-escalation]
```

**Examples:**

```bash
# One small, direct change (level 2)
/sc:task "Rename recieved_at to received_at in src/jobs/runner.py and update its tests"
# Prints its Tier: line, makes the change, and (STANDARD/STRICT) runs the affected tests
```

**MCP servers:** context7, playwright, morphllm

---

### `/sc:validate-tests` - Behavioral Test Validation

**When to use:** Validate tier classification behavior against YAML test specifications and report pass and fail counts. It does not modify the test specifications or the classification algorithm.

**Syntax:**

```
/sc:validate-tests <target> [flags]
```

`target` is a test file or folder. It is required.

**Options:**

| Flag | What it does |
|------|--------------|
| `--all` | Run every test file in the target folder |
| `--category <name>` | One category: classification, routing, compound, boosters, comparison, edge, integration |
| `--verbose` | Detailed trace for each test |
| `--summary` | Pass/fail counts only (the default) |
| `--stop-on-fail` | Stop at the first failure |
| `--report <path>` | Save the report to a file |

**Examples:**

```bash
/sc:validate-tests path/to/tier-tests/ --all
/sc:validate-tests path/to/tier-tests/ --category classification --verbose
```

**MCP servers:** none

---

### `/sc:workflow` - Implementation Plan Generator

**When to use:** Any change that needs a written plan, including work across many files or several sessions, with or without a spec, PRD or TDD (level 3 in [How We Work](how-we-work.md), the ordinary default for planned work). The default is `--depth standard`; use `--depth quick` for a smaller checked plan. It writes a phased plan (`<id>.md`, named like its package directory).

**What it does:**

- Parses a PRD, spec, or inline prompt
- Creates a new package `.dev/tasks/to-do/TASK-WF-<subject>-<YYYYMMDD>-<HHMMSS>/` (`<subject>` = lower camelCase, max 16 chars, e.g. `authLogin`) with `<id>.md` (schema `workflow-plan/1.2`), a `source.md` snapshot and `return-contract.yaml`; never overwrites an existing package
- Checks the plan against your request when it is written (`/sc:reflect --mode pre`, advisory) and prints the result with the plan path
- Run it with `/sc:implement .dev/tasks/to-do/<id>/<id>.md`; on completion `/sc:implement` archives the package to `.dev/tasks/done/` on Linux; on any other system (including macOS) the archive is refused on purpose, the folder stays in `.dev/tasks/to-do/` and the run reports archive-blocked. That is expected; never move the folder by hand
- **Does NOT implement code**

**Syntax:**

```
/sc:workflow <path-or-prompt> [--strategy systematic|agile|enterprise] [--depth quick|standard|deep] [--handoff none|design|implement] [--remediate none|surgical|regenerate]
/sc:workflow --revise <package-dir> --review <REPORT.md>
```

**Options:**

| Flag | Default | What it does |
|------|---------|--------------|
| `<path>` or `<prompt>` | required (one of the two) | A file (`@path` is fine) or an inline prompt. A bare `/sc:workflow` stops with `E-NO-SOURCE` |
| `--strategy` | `systematic` | `systematic`, `agile` or `enterprise`; enterprise with no `--depth` means `deep` |
| `--depth` | `standard` | `quick`, `standard` or `deep` |
| `--handoff` | `none` | `none` and `design` print text; `implement` invokes `/sc:implement` |
| `--remediate none\|surgical\|regenerate` | the route the routing rule picks, run after Wave 4 | After the advisory review of the plan, the command routes the review's findings. `none` prints the finding counts and the chosen route and changes nothing; `surgical` and `regenerate` force that route (the forced route is printed, not stored in any contract field). A forced route that the rules do not allow is printed as not forced: `regenerate` after a plan's first review is dropped, and `surgical` with no blocking finding gives the Medium pass or nothing |
| `--revise <package-dir>` with `--review <REPORT.md>` | off | Given together: run the same route for a package that was reviewed outside `/sc:workflow`, using that review report. No source is needed; Waves 0 to 4 are skipped and the run goes straight to the repair step (Wave 4R) with the package, which must already exist under `.dev/tasks/to-do/` with a plan, `source.md` and a contract (else `E-BAD-FLAG`) |

**How the repair route works:** after the advisory review, Wave 4R repairs the blocking findings first, in the surgical route (at most 3 fix cycles since 6.4.1, 2 in 6.4.0 and earlier, so a plan review is at most 4 reviews; it stops earlier when the same blocker returns twice; a regeneration counts as one). Once no blocking finding is open, Medium findings get one Medium-only pass and one final review, and Note findings are never repaired. The regenerate route builds one replacement package, and a plan is regenerated only after its first review; every later review is repaired surgically, whatever the counts. The routing rule and the repair steps are in the protocol (`~/.claude/skills/sc-workflow-protocol/SKILL.md`), and the repairs are done by the `workflow-reviser` agent.

`--depth shallow|normal`, `--parallel`, `--validate` and the retired `--output` are `E-LEGACY` (use `quick|standard`, omit `--parallel`; every plan goes to a new `.dev/tasks/to-do/<id>/` package, there is no destination override). The command also has a worker mode (`--unattended --report-dir <dir>`) that the coordinator uses; it writes a `return-contract.yaml` in the report directory.

**Examples:**

```bash
/sc:workflow "Add a retry limit to the job runner: stop after 3 failures. Files: src/jobs/runner.py, src/jobs/config.py" --depth standard --handoff none
# Repair a package that was reviewed outside /sc:workflow (the review report is the input)
/sc:workflow --revise .dev/tasks/to-do/<id> --review <REPORT.md>
```

**Difference from `/sc:implement` / `/sc:task`:**

- workflow = planning (`.dev/tasks/to-do/TASK-WF-<subject>-<YYYYMMDD>-<HHMMSS>/<id>.md`: one plan folder, and the plan file is named like its folder)
- implement / task = execution

---

### `/sc:brainstorm` - Orchestrated Multi-Agent Brainstorm

**When to use:** Topic is ambiguous and needs perspectives surfaced via parallel proposals and adversarial merge — not just Socratic dialogue.

**What it does:**

- Runs a depth-tiered Socratic dialogue → `seed-brief.md`
- Auto-routes codebase + research enrichment (`/sc:analyze`, `/sc:research`)
- Composes a `--agents` spec spanning 3 model aliases × domain-detected personas (in a ccsession tier workspace the launcher sets each `ANTHROPIC_DEFAULT_*_MODEL` for a tier the owner may use, so the matching aliases `opus`, `sonnet` and `haiku` map to `claude-gw-tier1a`, `claude-gw-tier1b` and `claude-gw-tier2`; see [model-aliases](../reference/model-aliases.md))
- Delegates to `/sc:adversarial` for N parallel proposals + debate + merge → `merged-requirements.md`
- Optionally hands off to `/sc:design`

**Syntax:**

```
/sc:brainstorm "<topic>" [--proposals N] [--depth quick|standard|deep] \
  [--strategy systematic|agile|enterprise|auto] \
  [--codebase|--no-codebase] [--research light|deep|none|--no-research] \
  [--personas p1,p2,...] [--models opus,sonnet,haiku] \
  [--blind] [--convergence FLOAT] [--interactive] \
  [--handoff none|design] [--output DIR] \
  [--dry-run] [--resume-from PATH] [--force-stale]
/sc:brainstorm "<topic>" --unattended --report-dir DIR   # worker mode (coordinator or script)
```

`--handoff` accepts only `none` and `design`; `--handoff task` was removed in 6.1.0 and is refused. Deep research calls `/sc:research --depth deep`.

**Examples:**

```bash
# Codebase feature discovery (auto: Auggie enrichment + 3 proposals)
/sc:brainstorm "add rate limiting to public API endpoints" --depth standard

# Deep incident post-mortem
/sc:brainstorm "deployment broke staging at 3am" --depth deep --strategy systematic

# Product idea with research + a design handoff
/sc:brainstorm "AI-powered changelog summarizer" --strategy agile --handoff design

# Blind multi-model comparison (strips model identity before scoring)
/sc:brainstorm "consolidate three duplicate auth modules" --depth deep --blind --proposals 4

# Dry-run: preview composed agent-spec without spending tokens on adversarial
/sc:brainstorm "improve onboarding workflow" --dry-run --strategy enterprise
```

**MCP servers:** `mcp__litellm__augment_code-augment_code_search` (else `mcp__auggie__codebase-retrieval`), codegraph, tavily  
**Personas:** architect, analyzer, scribe (auto-selected per detected domain)

→ Full guide: [brainstorm.md](brainstorm.md)

---

### `/sc:research` - Deep Web Research

**When to use:** Need up-to-date information from the internet.

**What it does:**

- Parallel web searches via Tavily
- Multi-hop exploration (following link chains)
- Evidence-based synthesis
- Saves report to `claudedocs/research_*.md`

**Syntax:**

```
/sc:research "[query]" [--depth quick|standard|deep|exhaustive] [--strategy planning|intent|unified]
```

**Examples:**

```bash
/sc:research "latest developments in quantum computing 2024" --depth deep
/sc:research "competitive analysis of AI coding assistants" --depth exhaustive
```

**MCP servers:** tavily, playwright

---

### `/sc:implement` - Feature Implementation

**When to use:** Execute a written plan, spec or task list (or an inline prompt) one step at a time, with a reviewer check of each step against its acceptance criteria. For work that spans more than one session or many files, see [How We Work](how-we-work.md).

**What it does:**

- Splits the source into tasks and, after each task, checks that task against its acceptance criteria (the source text itself when the source is informal); lint and tests are recorded as extras, never the pass/fail
- Keeps one progress ledger: for a `/sc:workflow` plan it is `progress.md` beside the plan; otherwise `.dev/implement/<slug>/progress.md` (override with `--ledger`)
- `--resume` continues from the first task that is not complete
- On a `/sc:workflow` plan, once every task passes it runs a final independent review and archives the plan folder to `.dev/tasks/done/`; on macOS (any system other than Linux) the archive is refused on purpose and the folder stays in `.dev/tasks/to-do/`. `--skip-final-review` skips the final review and, on such a plan, also blocks the archive
- Never commits on its own, opens PRs, or releases
- `--commit-tasks` is an opt-in between-task commit: only when you type it on the `/sc:implement` line, each finished task or batch is committed on the current branch, one commit per boundary
- Review loops: it keeps its own severity model instead of the general 3-fix-cycle rule (4 reviews). Minor and note findings never change a task's verdict; only blocking findings fail it, and each attempt gets at most one in-place repair before the next attempt or a halt that asks you to decide

**Syntax:**

```
/sc:implement <path-or-prompt> [--resume] [--ledger <path>] [--skip-final-review] [--commit-tasks]
/sc:implement --unattended --report-dir <dir> --plan-review <report> <path>
/sc:implement --unattended --report-dir <dir> --plan-only <path>
/sc:implement --unattended --report-dir <dir> --waive-plan-review <path>
```

**Options:**

| Flag | Default | What it does |
|------|---------|--------------|
| `<path>` (or `--spec`, `--prd`, `--tasklist` plus a path) or `<prompt>` | one of the two is required | An existing file, formal or informal, or an inline prompt (saved under `.dev/implement/<slug>/source.md`). The three `--` forms are aliases for one file. A bare `/sc:implement` stops |
| `--resume` | implicit when a matching ledger exists | Continue from the first task that is not complete |
| `--ledger <path>` | `.dev/implement/<slug>/progress.md` | Override the ledger path. It must live under `.dev/implement/`; a plan made by `/sc:workflow` always uses the `progress.md` beside the plan, and any other value stops the run |
| `--skip-final-review` | off | Skip the whole-list review at the end when there is more than one task. On a `/sc:workflow` plan it also blocks the archive, because the final review is mandatory there |
| `--commit-tasks` | off | Commit each finished task or batch on the current branch, one commit per boundary. Honoured only when you type it yourself on the `/sc:implement` line; the rules are in the protocol skill's `refs/commit-step.md` |
| `--unattended` | off | Worker mode for a coordinator: run with no person present and write one contract file. The four flags below are valid only with it; without it they are refused before any work |
| `--report-dir <dir>` | none | The one directory that receives `return-contract.yaml`; required with `--unattended`. It must lie inside the checkout's `.dev/` (not inside `.dev/implement/` or `.dev/tasks/`) |
| `--plan-review <report>` | none | The final report of the review panel on this plan; required with `--unattended` unless `--plan-only` or `--waive-plan-review` is given |
| `--plan-only` | off | Run every start check and build nothing; the contract says whether a real run would start |
| `--waive-plan-review` | off | Start without a review report; the coordinator passes it only after the owner approved the waiver for that issue; never together with `--plan-review`. A run that finishes under it ends `partial` at best |

Removed flags stop with `E-LEGACY`, even when a path is also present; pass a spec path instead.

**Worker mode (coordinator only):** `--unattended` lets a coordinator run `/sc:implement` as a dispatched worker. A person types the plain form above and never needs this. The run starts only when a passing review of the plan exists: `--plan-review` must name the final report of the plan's review panel, with verdict PASS and no blocking finding, for the plan text as it is now (the panel allows at most 4 reviews). Without one, and with neither `--plan-only` nor `--waive-plan-review`, the run stops with `E-PLAN-NOT-REVIEWED` and builds nothing. The run takes a file as its source; an inline prompt is refused with `E-NO-SOURCE`. It never commits, pushes or stages anything, and no question goes to a person: a point that would ask one ends the run `blocked` with the question in the contract. It ends `succeeded`, `partial`, `blocked` or `failed`, and writes `<report-dir>/return-contract.yaml` (once, last, by the protocol's helper script `unattended_report.py`) on every outcome that has a report directory. The shared rules are in `~/.claude/WORKER-CONTRACT.md`, and the step-by-step run is in `~/.claude/skills/sc-implement-protocol/refs/unattended.md`.

**Examples:**

```bash
# Run a /sc:workflow plan
/sc:implement .dev/tasks/to-do/<id>/<id>.md

# Inline prompt
/sc:implement Add logout to the header and wire it to /logout

# Continue an interrupted task list
/sc:implement .dev/plans/auth-tasklist.md --resume
```

**MCP servers:** none

---

### `/sc:design` - System and Component Design

**When to use:** Need to draft one design (an API, a component, a schema) and have it reviewed, without implementing it. When other people will build against the design, save it as a document. If the saved document differs from the reviewed design (you edited it, or wrote it from your own template), have it critiqued with `/sc:spec-panel` (see [How We Work](how-we-work.md), section 3.1).

**What it does:**

- Architecture diagrams
- API specifications
- Database schemas
- Component interfaces

**Review:** After the draft, separate reviewers check it. The command fixes the findings that would block and has the design reviewed again. The review ends as **passed**, **escalated** (blocking findings are still open at the review limit: they are listed and you decide) or **not run** (the review could not be completed: the design has not passed review, and the run says why). If a reviewer itself stops with a question, the run shows you that question. After any ending other than passed, do not start the next step. Because of the review, each run costs more time and model use than a draft alone.

**Where the design is kept:** with `--output <file>`, in that file. Without it, an attended run keeps the design in a new temporary folder and prints its path, and an `--unattended` run writes `design-report.md` in its report directory.

**Syntax:**

```
/sc:design [target] [--type architecture|api|component|database] [--format diagram|spec|code]
```

**Examples:**

```bash
/sc:design user-management-system --type architecture --format diagram
/sc:design payment-api --type api --format spec
/sc:design e-commerce-db --type database --format diagram
```

**Difference from `/sc:implement`:**

- design = blueprint (documentation)
- implement = code (implementation)

---

### `/sc:analyze` - Code Analysis

**When to use:** Need a code audit.

**What it does:**

- Quality: code smells, maintainability
- Security: vulnerabilities, OWASP
- Performance: bottlenecks
- Architecture: technical debt

**Syntax:**

```
/sc:analyze [target] [--focus quality|security|performance|architecture] [--depth quick|deep] [--format text|json|report]
```

**Examples:**

```bash
/sc:analyze src/auth --focus security --depth deep
/sc:analyze --focus performance --format report
/sc:analyze src/components --focus quality --depth quick
```

---

### `/sc:troubleshoot` - Issue Diagnosis

**When to use:** Something is broken, need to find the cause.

**What it does:**

- Root cause analysis
- Stack trace examination
- Log analysis
- Suggests fixes
- `--fix` offers a `/sc:workflow` plan you run with `/sc:implement`. Code changes never apply automatically

**Syntax:**

```
/sc:troubleshoot [<issue description>] [--type bug|build|performance|deployment|security|test] [--depth quick|standard|deep] [--scope <path|symbol>] [--no-escalate] [--fix] [--models <tier:model,...>] [--output-dir <path>] [--no-doc-discovery] [--no-mcp] [--context <path>] [--caller <name>]
```

**Examples:**

```bash
/sc:troubleshoot "Null pointer exception in user service" --type bug --depth deep --fix
/sc:troubleshoot "TypeScript compilation errors" --type build --fix
/sc:troubleshoot "API response times degraded" --type performance
```

**MCP servers:** auggie, codegraph, context7, tavily

---

### `/sc:cleanup` - Code Cleanup

**When to use:** Need to remove dead code and unused imports. Run `/sc:cleanup-audit` first, commit, then clean up and review `git diff` afterwards (see [How We Work](how-we-work.md), section 3.7).

**What it does:**

- Dead code detection
- Import optimization
- Structure cleanup
- Safety validation

**Syntax:**

```
/sc:cleanup [target] [--type code|imports|files|all] [--safe|--aggressive] [--interactive]
```

**Examples:**

```bash
/sc:cleanup src/ --type code --safe
/sc:cleanup --type all --interactive
```

**MCP servers:** context7

---

### `/sc:test` - Testing

**When to use:** Need to run tests.

**What it does:**

- Detects test runner
- Coverage reports
- Playwright for E2E
- Failure analysis

**Syntax:**

```
/sc:test [target] [--type unit|integration|e2e|all] [--coverage] [--watch] [--fix]
```

**Examples:**

```bash
/sc:test
/sc:test src/components --type unit --coverage
/sc:test --type e2e  # Activates Playwright MCP
/sc:test --watch --fix
```

**MCP servers:** playwright

---

### `/sc:explain` - Code Explanation

**When to use:** Need to understand how code works.

**What it does:**

- Explains code at different levels (basic/advanced)
- Framework-specific explanations via Context7
- For code targets, a one-hop view of the symbol's direct callers and callees from codegraph (Read and Grep alone when codegraph is not usable)
- Interactive examples

**Syntax:**

```
/sc:explain [target] [--level basic|intermediate|advanced] [--format text|examples|interactive] [--context domain]
```

**Examples:**

```bash
/sc:explain authentication.js --level basic
/sc:explain react-hooks --level intermediate --context react
/sc:explain microservices-system --level advanced --format interactive
```

**MCP servers:** context7, codegraph

---

### `/sc:document` - Documentation Generation

**When to use:** Need to create documentation.

**What it does:**

- Inline comments (JSDoc)
- API documentation
- User guides
- External docs

**Syntax:**

```
/sc:document [target] [--type inline|external|api|guide] [--style brief|detailed]
```

**Examples:**

```bash
/sc:document src/auth/login.js --type inline
/sc:document src/api --type api --style detailed
/sc:document payment-module --type guide --style brief
```

---

### `/sc:spec-panel` - Expert Specification Review

**When to use:** Need specification, API, or requirements review from "experts".

**What it does:**
Simulates a panel discussion of renowned software engineering experts.

**Expert Panel (10 personas):**

| Expert | Specialization | Typical Question/Critique |
|--------|---------------|---------------------------|
| **Karl Wiegers** | Requirements Engineering | "Requirement lacks measurable criteria" |
| **Gojko Adzic** | Specification by Example | "Can you provide Given/When/Then?" |
| **Alistair Cockburn** | Use Cases | "Who is the primary stakeholder?" |
| **Martin Fowler** | Architecture & Design | "This violates single responsibility" |
| **Michael Nygard** | Production Systems | "What happens when this fails?" |
| **Sam Newman** | Microservices | "How handle backward compatibility?" |
| **Gregor Hohpe** | Enterprise Integration | "What's the message exchange pattern?" |
| **Lisa Crispin** | Agile Testing | "How would QA validate this?" |
| **Janet Gregory** | Collaborative Testing | "Did whole team participate?" |
| **Kelsey Hightower** | Cloud Native | "How handle cloud deployment?" |

**Three Operating Modes:**

| Mode | What Happens |
|------|--------------|
| `--mode discussion` | Experts build on each other's ideas (collaborative) |
| `--mode critique` | Systematic review with severity and priorities |
| `--mode socratic` | Questions for deep understanding (learning) |

**Focus Areas:**

| Focus | Lead Expert | Analyzes |
|-------|-------------|----------|
| `--focus requirements` | Wiegers | Clarity, testability, acceptance criteria |
| `--focus architecture` | Fowler | Interfaces, boundaries, patterns |
| `--focus testing` | Crispin | Test strategy, edge cases, coverage |
| `--focus compliance` | Wiegers + Nygard | Security, audit, regulatory |
| `--focus correctness` | Nygard (lead), Fowler, Adzic, Crispin, Whittaker | State variables, guard conditions and their boundaries, pipeline counts, degenerate inputs |

**Syntax:**

```
/sc:spec-panel [specification_content|@file] [--mode discussion|critique|socratic] [--experts "name1,name2"] [--focus area1,area2,...] [--iterations N] [--format standard|structured|detailed] [--re-review <prior-findings-file> --baseline <saved-copy>]
/sc:spec-panel [specification_content|@file] [--target-release <release>] [--output <file>] [--unattended] [--report-dir <dir>] [--improve]
```

`--re-review` (critique mode only) checks a revised spec against the findings of the previous review: give it the prior findings file and a saved copy of the spec as it was (`--baseline`); one without the other is a first review. A review loop runs at most 3 fix cycles (4 reviews) and then escalates to you with the open blocking findings. `--target-release` names the release a TDD input is scoped to, so the command does not ask. `--output <file>` is a file, not a folder. `--unattended --report-dir <dir>` is the worker mode: it writes its report and contract in that folder, and runs the Improve step only with `--improve`, writing `<report-dir>/improved-spec.md` and never changing the input specification.

**Examples:**

```bash
# API specification review
/sc:spec-panel @auth_api.spec.yml --mode critique --focus requirements,architecture

# Requirements workshop
/sc:spec-panel "user story content" --mode discussion --experts "wiegers,adzic,cockburn"

# Learning through questions
/sc:spec-panel @my_first_spec.yml --mode socratic --iterations 2

# Iterative improvement (3 rounds)
/sc:spec-panel @complex_system.spec.yml --iterations 3 --format detailed
```

**Example output (critique mode):**

```
KARL WIEGERS - Requirements Quality:
❌ CRITICAL: Requirement R-001 lacks acceptance criteria
📝 RECOMMENDATION: Replace "handle gracefully" with "open circuit after 5 failures"
🎯 PRIORITY: High
📊 QUALITY IMPACT: +40% testability

MARTIN FOWLER - Interface Design:
⚠️ MINOR: CircuitBreaker couples state with execution
📝 RECOMMENDATION: Separate CircuitBreakerState from Executor
```

**MCP servers:** context7

---

### `/sc:spec-panel-stoprule` - Experimental Spec-Panel Variant

**Status:** Experimental, and new in 6.4.0 (a machine installed from the `v6.1.0` tag does not have it). Use `/sc:spec-panel` unless you are taking part in the trial of this variant. Design notes: `docs/designs/spec-panel-stoprule.md`.

**When to use:** You want the same expert-panel review as `/sc:spec-panel`, but with the review-loop verdict computed by a script instead of written by the reviewer. In critique mode the skill `sc-spec-panel-stoprule-protocol` keeps a sealed ledger of claims inside the report. A script (`stoprule.py`) computes the severity, the review cap, the Reviser brief and the final `verdict: PASS` or `verdict: FAIL` line from that ledger. A separate blind grading agent (`finding-grader`) decides only whether each claim is blocking under a frozen rubric, and a hand-typed `verdict:` line fails the final check.

**Syntax:**

```
/sc:spec-panel-stoprule [specification_content|@file] [--mode discussion|critique|socratic] [--experts "name1,name2"] [--focus area1,area2,...] [--iterations N] [--format standard|structured|detailed] [--re-review <prior-findings-file> --baseline <saved-copy>]
/sc:spec-panel-stoprule [specification_content|@file] [--target-release <release>] [--output <file>] [--improve]
/sc:spec-panel-stoprule @<file> --mode critique --unattended --report-dir <dir> [--re-review <prior-report> --baseline <saved-copy>] [--focus area1,area2,...] [--experts "name1,name2"]
```

The flags are the same as `/sc:spec-panel`, with one addition: under `--unattended --report-dir <dir>` (with `--mode critique` only) it runs as a worker. The review cap is the same as for `/sc:spec-panel` (at most 3 fix cycles, 4 reviews, then it escalates to you; the report header reads `review: N of 4`). If its skill is missing it stops with `E-SKILL-MISSING` and never falls back to the plain `/sc:spec-panel` loop under this name.

**MCP servers:** context7 (the command file also lists litellm)

---

### `/sc:business-panel` - Business Analysis Panel

**When to use:** Need business analysis of strategy, plan, or idea.

**What it does:**
Simulates a panel discussion of legendary business thinkers.

**Expert Panel (9 personas):**

| Expert | Framework | Typical Question |
|--------|-----------|------------------|
| **Clayton Christensen** | Disruption, Jobs-to-be-Done | "What job is customer hiring this for?" |
| **Michael Porter** | Five Forces, Competitive Strategy | "What's your sustainable advantage?" |
| **Peter Drucker** | Management by Objectives | "What results are you measuring?" |
| **Seth Godin** | Tribe Building, Permission Marketing | "Who is your tribe? What story?" |
| **Kim & Mauborgne** | Blue Ocean Strategy | "Competing or creating new market?" |
| **Jim Collins** | Good to Great, Flywheel | "What's your hedgehog concept?" |
| **Nassim Taleb** | Antifragility, Black Swan | "Does this benefit from volatility?" |
| **Donella Meadows** | Systems Thinking | "Where are the leverage points?" |
| **Jean-luc Doumont** | Structured Communication | "Is the message clear and actionable?" |

**Three Operating Modes:**

| Mode | What Happens |
|------|--------------|
| `--mode discussion` | Collaborative — experts build on each other's ideas |
| `--mode debate` | Adversarial — experts argue, stress-test ideas |
| `--mode socratic` | Question-driven — deep questions for understanding |

**Syntax:**

```
/sc:business-panel [content|@file] [--experts "porter,christensen"] [--mode discussion|debate|socratic] [--focus domain] [--synthesis-only]
```

**Examples:**

```bash
# Business plan analysis
/sc:business-panel @business_plan.md

# Competitive analysis
/sc:business-panel @market_analysis.md --experts "porter,christensen" --focus "competitive-analysis"

# Strategy debate (stress-test)
/sc:business-panel @strategy.md --mode debate

# Synthesis only (without detailed analysis)
/sc:business-panel @pitch_deck.md --synthesis-only
```

**Example output (discussion mode):**

```
PORTER: "The competitive position relies on cost leadership..."
CHRISTENSEN: "But cost leadership is vulnerable to disruption from below..."
KIM/MAUBORGNE: "Consider creating new market space instead..."
TALEB: "The real question: does this benefit from uncertainty?"
```

**MCP servers:** context7

---

### When to Use Which Panel

| Document | Panel |
|----------|-------|
| API specification | [`/sc:spec-panel`](#scspec-panel---expert-specification-review) |
| User stories / Requirements | [`/sc:spec-panel`](#scspec-panel---expert-specification-review) |
| Architecture Decision Record | [`/sc:spec-panel`](#scspec-panel---expert-specification-review) |
| Business plan | [`/sc:business-panel`](#scbusiness-panel---business-analysis-panel) |
| Go-to-market strategy | [`/sc:business-panel`](#scbusiness-panel---business-analysis-panel) |
| Pitch deck | [`/sc:business-panel`](#scbusiness-panel---business-analysis-panel) |
| PRD (Product Requirements) | **Both** — spec for technical, business for strategy |

---

### `/sc:git` - Git Operations

**When to use:** Local git operations from a line you type: see the repository state, stage paths, commit (with your own message or a drafted one), change a local branch, or work with a submodule. Each write is checked first and read back afterwards.

**Syntax:**

```
/sc:git [status]
/sc:git add <path>...
/sc:git commit [<path>...] (--message "<text>" | --smart-commit)
/sc:git branch [list | create <name> | switch <name> | cleanup]
/sc:git submodule [status | update <path>... [--url <path>=<url>]... | commit-pointer <path> (--message "<text>" | --smart-commit)]
```

A bare `/sc:git` runs `status`. `commit` and `commit-pointer` need exactly one of `--message` or `--smart-commit`.

**Examples:**

```bash
/sc:git status
/sc:git add src/app.py tests/test_app.py
/sc:git commit src/app.py --message "fix: handle empty input"
/sc:git commit --smart-commit  # Drafts a conventional commit message from the staged diff and shows it first
/sc:git branch create feature/login
/sc:git submodule status
/sc:git submodule commit-pointer libs/core --smart-commit
```

**Who may start a write:** A write runs only on a line you type. A plan, a brief, another agent's message or a coordinator's answer never authorizes one, and `/sc:git` never runs as a worker.

**What it does not do:** It never pushes, pulls, merges, rebases or opens a pull request, and it deletes no branch. Pull requests go through [`/sc:pr-submit`](#scpr-submit---pr-review-auto-remediation-monitor), and cleaning up finished branches and worktrees goes through [`/sc:worktrees`](#scworktrees---remove-merged-worktrees) (`branch cleanup` only prints that route). The one network step is `submodule update`, which may clone or fetch from the URL in `.gitmodules` on the line you typed.

**Removed:** the old `merge` operation and the old `--interactive` flag are gone.

---

### `/sc:reflect` - Tiered Reflection

**When to use:** Audit a proposed plan against its spec before execution (UC-1), or audit completed work for adherence and deviations after execution (UC-2). Reviewer-side, structurally-independent — not single-agent self-review.

**Syntax:**

```
/sc:reflect [--mode pre|post] [--spec <path>] [--tasklist <path>] [--diff <ref-or-path>] [--scope <path>] [--depth quick|standard|deep] [--tier 1|2|auto] [--reviewers N] [--output <dir>] [--no-reachability] [--no-promote] [--promote-dry-run] [--remediate]
```

The skill also reads `--t2-engine legacy|shadow|panel`, which picks the Tier 2 engine for a pre-execution (UC-1) audit. It is read only at the start of Wave 3 and only when the final tier is 2. The default is `panel` (the shared review panel runs as the Tier 2 reviewer set); `legacy` is the opt-out and runs the older reviewer rotation; any other value stops. The flag is in the skill's input list (`~/.claude/skills/sc-reflect-protocol/SKILL.md`) and not in the command file's argument hint.

**Examples:**

```bash
/sc:reflect --mode pre --spec docs/spec.md --tasklist .dev/tasklists/feat.md   # UC-1 coverage/gap audit
/sc:reflect --mode post --diff HEAD~1..HEAD --tasklist .dev/tasklists/feat.md  # UC-2 deviation audit
/sc:reflect --mode post --diff HEAD~1..HEAD --depth deep --remediate           # force Tier 2 + offer remediation
```

**Legacy grammar** (preserved for `/sc:troubleshoot` Wave 6 and other v1 callers):

```bash
/sc:reflect --type task --analyze    # maps to --mode pre
/sc:reflect --type task --validate   # maps to --mode post
```

> The post-mapped legacy form (`--type task --validate`) still requires `--diff` or `--task-log`, so standalone callers must add `--diff <ref>`.

**MCP servers:** auggie, codegraph, context7, tavily

#### `superclaude reflect run` (CLI wrapper)

**When to use:** Run the post-execution reflect gate non-interactively (CI, hooks, headless pipelines) when you want a fail-closed exit code (`--fix` only prints a warning and nothing is fixed; `--depth`, `--promote`, `--reachability` and `--max-fix-iterations` have no effect, and it never promotes the task). This is the CLI **engine**, distinct from the `/sc:reflect` **skill** above.

**Engine vs. skill:** The wrapper does not re-implement reflection. It launches `/sc:reflect --mode post` as a **top-level `claude --print` subprocess** (so Tier-2 heterogeneous fan-out is preserved — a nested call would collapse it), parses the resulting `return-contract.yaml`, derives a fail-closed 4-state verdict, and writes a `reflect_post:` block back into the task file's frontmatter. The process exit code is the verdict code: **pass `0`, halted `10`, degraded `11`, blocked `2`**. Only a clean, full, non-degraded Tier-2 pass exits `0`.

**Syntax:**

```
superclaude reflect run <tasklist> [--fix/--no-fix] [--max-fix-iterations N] [--base <ref>] [--promote/--no-promote] [--depth standard|deep] [--tmux] [--resume] [--dry-run] [--print-command] [--output <dir>] [--timeout <sec>] [--allow-single-vendor] [--transport openai_compat|stub] [--reviewers N] [--reachability/--no-reachability] [--isolate-reviewers/--no-isolate-reviewers] [--tier2-fallback/--no-tier2-fallback]
```

That is 17 options besides `--help`, all listed by `superclaude reflect run --help` at tag `v6.4.0`. The ones that pick the Tier 2 behaviour:

| Flag | Default | Purpose |
|------|---------|---------|
| `--transport openai_compat\|stub` | `openai_compat` | How the Tier 2 reviewers are reached: the live proxy, or `stub`, a credit-free lane for CI |
| `--reviewers N` | `3` | Tier 2 reviewer slots; `1` is the degraded single-reviewer case |
| `--reachability` / `--no-reachability` | on | No effect: this route runs no reachability check |
| `--isolate-reviewers` / `--no-isolate-reviewers` | off | Opt in to reviewer isolation: the Wave 3 reviewers read an isolated git worktree snapshot, and the run stops on a target that cannot be committed (a dirty or uncommitted tree). Off keeps the dirty-tree audit |
| `--tier2-fallback` / `--no-tier2-fallback` | on | The Tier 2 fallback model ladder that tops up the quorum; `--no-tier2-fallback` forces the credit-free, deterministic lane |
| `--timeout <sec>` | `3600` | Subprocess timeout in seconds |
| `--depth standard\|deep` | `standard` | No effect: both values run the same review |

**Wrapper-specific flags:**

| Flag | Default | Purpose |
|------|---------|---------|
| `--fix` / `--no-fix` | `--no-fix` | Does nothing: nothing is fixed. With `--fix` the run prints a warning and reviews as usual, because the current review route writes no remediation plan to apply. |
| `--max-fix-iterations N` | `2` | No effect: it bounds the apply loop, which does not run |
| `--base <ref>` | (none) | Explicit audit base ref (single ref vs. working tree). Highest precedence — overrides frontmatter `start_commit` + merge-base. |
| `--promote` / `--no-promote` | `--promote` | No effect: this command never promotes the task. |

**Headless auto-authoring:** Because the wrapper launches the skill under `claude --print` (no TTY), the skill's `--remediate` handoff **auto-accepts and authors** the corrective artifact without the interactive yes/no prompt (a `/sc:workflow` plan, emitted as `remediation_plan_path`, at every depth) — but only for AUTO-FIXABLE registers (Drift / Necessary). HUMAN-REQUIRED registers (any Regression, or `needs_human_decision: true`) author nothing auto-runnable, and the wrapper terminal-HALTs rather than auto-applying a human-decision change. Today no plan is written on this route, so none of this runs. The skill never runs `/sc:implement` itself; the wrapper's auto-fix loop is the sole consumer that runs the authored path. The loop reads only `remediation_plan_path` (the older `remediation_task_path` field stays in the contract so old reports load, but it is ignored) — it never guesses a plan directory.

**Examples:**

```bash
superclaude reflect run path/to/TASK.md                                  # audit-only gate, fail-closed exit code
superclaude reflect run path/to/TASK.md --base origin/integration
superclaude reflect run path/to/TASK.md --tmux                           # watch live in a detached window
```

> Full reference (verdict matrix, sentinel/`--tmux` mechanics, recursion breaker, sidecar, and the state machine): see `docs/guides/reflect-cli-tools-guide.md`.

---

*This document is updated as the project evolves.*
