# IronClaude Flags Guide 🏁

**Flags do not activate automatically.** No keyword or pattern matching runs in code, and no mode files ship. A mode flag such as `--brainstorm` is a hint Claude may honour. Where this page says a flag "auto-activates" or lists "Auto-Triggers", it describes when Claude is guided to apply it from your request, not code that switches it on.

Most flags on this page are hints Claude may honour; the System Flags section lists real `superclaude` terminal options. A command's own options are defined in its file under `~/.claude/commands/sc/` (listed in the [Commands Reference](commands.md)); a flag that a command does not list may be ignored or rejected, so check there before passing one.

## Essential Auto-Activation Flags (90% of Use Cases)

Since 5.0.0 `FLAGS.md` and `MODES.md` are no longer shipped, and old copies left in `~/.claude/` are not loaded. The only hint flags an installed file still names are `--c7`, `--tavily` and `--play`, listed as advisory flags in the MCP table of the shipped `~/.claude/CLAUDE.md`. No installed file defines the other hint flags in this section or in Advanced Control Flags; Claude knows them only if you explain them in your request.

### Core Analysis Flags

| Flag | When Activated | What It Does |
|------|---------------|--------------|
| `--think` | 5+ files OR complex analysis | Standard structured analysis |
| `--think-hard` | Architectural analysis, system dependencies | Deep analysis with enhanced tools |
| `--ultrathink` | Critical system redesign, legacy modernization | Maximum depth analysis with all tools |

### MCP Server Flags

| Flag | Server | Purpose | Auto-Triggers |
|------|---------|---------|---------------|
| `--c7` / `--context7` | Context7 | Official docs, framework patterns | Library imports, framework questions |
| `--play` / `--playwright` | Playwright | Browser testing, E2E validation | Testing requests, visual validation |
| `--tavily` | Tavily | Web search, real-time info | Web search requests, research queries |
| `--morph` / `--morphllm` | Morphllm | Bulk transformations, pattern edits | Bulk operations, style enforcement |
| (no flag) | codegraph | Symbols, callers, impact and file outlines of the indexed worktree | Used automatically for symbol, caller and impact questions; `SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off` switches it off in commands, skills and agents |

`--morph` is not in the MCP table of the shipped `~/.claude/CLAUDE.md`; Morphllm is an optional server you install with `superclaude mcp --servers morphllm-fast-apply` (needs `MORPH_API_KEY`).

### Behavioral Mode Flags

| Flag | When Activated | What It Does |
|------|---------------|--------------|
| `--brainstorm` | Vague requests, exploration keywords | Collaborative discovery mindset |
| `--introspect` | Self-analysis, error recovery | Expose reasoning process with transparency |
| `--task-manage` | >3 steps, complex scope | Orchestrate through delegation |
| `--orchestrate` | Multi-tool operations, performance needs | Optimize tool selection and parallel execution |
| `--token-efficient` / `--uc` / `--ultracompressed` | Context >75%, efficiency needs | Symbol-enhanced communication (token savings not measured) |

### Execution Control Flags

| Flag | When Activated | What It Does |
|------|---------------|--------------|
| `--loop` | "improve", "polish", "refine" keywords | Iterative enhancement cycles |
| `--safe-mode` | Production, >85% resource usage | Maximum validation, conservative execution |
| `--validate` | Risk >0.7, production environment | Pre-execution risk assessment |
| `--delegate [auto\|files\|folders]` | >7 directories OR >50 files | Sub-agent parallel processing |

## Command-Specific Flags

### Analysis Command Flags (`/sc:analyze`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--focus` | Target specific domain | `security`, `performance`, `quality`, `architecture` |
| `--depth` | Analysis thoroughness | `quick`, `deep` |
| `--format` | Output format | `text`, `json`, `report` |

### Design Command Flags (`/sc:design`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--type` | Design target | `architecture`, `api`, `component`, `database` |
| `--format` | Output format | `diagram`, `spec`, `code` |

### Explain Command Flags (`/sc:explain`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--level` | Complexity level | `basic`, `intermediate`, `advanced` |
| `--format` | Explanation style | `text`, `examples`, `interactive` |
| `--context` | Domain context | Any domain (e.g., `react`, `security`) |

### Task Command Flags (`/sc:task`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--strategy` | Task approach | `systematic`, `agile`, `enterprise` |
| `--parallel` | Parallel execution | Boolean |
| `--delegate` | Sub-agent coordination | Boolean |

### Workflow Command Flags (`/sc:workflow`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--strategy` | Workflow approach | `systematic`, `agile`, `enterprise` |
| `--depth` | Analysis depth | `quick`, `standard`, `deep` |
| `--handoff` | Next command | `none`, `design`, `implement` |
| `--remediate` | How the findings of the plan's advisory review are handled | `none` (print the counts and the chosen route, change nothing), `surgical`, `regenerate`; omitted means the route the routing rule picks. A forced route the rules do not allow is printed as not forced: `regenerate` after a plan's first review is dropped, and `surgical` with no blocking finding gives the Medium pass or nothing |
| `--revise <package-dir>` with `--review <REPORT.md>` | Repair a package that was reviewed outside `/sc:workflow`; no source is needed | An existing package under `.dev/tasks/to-do/` and a review report; both flags are required together |

`--output` is retired (`E-LEGACY`): plans are always written to a new `.dev/tasks/to-do/TASK-WF-…/` package. `--parallel`, `--validate` and `--depth shallow|normal` are `E-LEGACY` too. Blocking findings are repaired first, in at most 3 fix cycles (2 in 6.4.0 and earlier; it stops earlier when the same blocker returns twice); once none is open, Medium findings get one Medium-only pass and one final review. Note findings are never repaired. Details: [`/sc:workflow`](commands.md#scworkflow---implementation-plan-generator).

### Implement Command Flags (`/sc:implement`)

| Flag | Purpose | Values |
|------|---------|--------|
| `<path>` or `<prompt>` | The source to execute (`--spec`, `--prd` and `--tasklist` are aliases that take one path) | A spec, PRD, task list or notes file, or inline text |
| `--resume` | Continue from the first task that is not complete | Boolean; implicit when a matching ledger exists |
| `--ledger` | Progress ledger path | Path under `.dev/implement/` (default `.dev/implement/<slug>/progress.md`); a `/sc:workflow` plan always uses the `progress.md` beside it |
| `--skip-final-review` | Skip the final whole-list review | Boolean; on a `/sc:workflow` plan it also blocks the archive |
| `--commit-tasks` | Commit each finished task or batch on the current branch | Boolean; honoured only when you type it yourself |
| `--unattended` | Worker mode for a coordinator: no person present, one contract file written; the four flags below are valid only with it | Boolean |
| `--report-dir` | The one directory that receives `return-contract.yaml` (inside the checkout's `.dev/`, not inside `.dev/implement/` or `.dev/tasks/`) | Path; required with `--unattended` |
| `--plan-review` | The final report of the review panel on this plan (verdict PASS, no blocking finding, plan text unchanged) | Path; required with `--unattended` unless `--plan-only` or `--waive-plan-review` is given; without a passing one the run stops `E-PLAN-NOT-REVIEWED` |
| `--plan-only` | Run every start check and build nothing | Boolean; only with `--unattended` |
| `--waive-plan-review` | Start without a review report; passed only by the coordinator after the owner approved the waiver for that issue; a finished run ends `partial` at best | Boolean; never together with `--plan-review` |

A person never needs the five worker flags; a coordinator uses them. See [`/sc:implement`](commands.md#scimplement---feature-implementation).

### Brainstorm Command Flags (`/sc:brainstorm`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--proposals` | Parallel proposal variants (`quick` caps it at 2, `deep` allows 7) | `2`-`7` (default `3`) |
| `--depth` | Dialogue and debate depth | `quick`, `standard` (default), `deep` |
| `--strategy` | Approach (`enterprise` implies `deep` unless overridden) | `systematic`, `agile`, `enterprise`, `auto` (default) |
| `--codebase` / `--no-codebase` | Force or skip codebase enrichment | Boolean |
| `--research` / `--no-research` | Research enrichment | `light`, `deep`, `none`; or skip it |
| `--personas` | Override persona detection | Comma-separated list |
| `--models` | Model aliases rotated across proposals | Default `opus,sonnet,haiku` |
| `--blind` | Strip model names before comparing | Boolean |
| `--convergence` | Agreement threshold for the debate | Number (default `0.75`) |
| `--interactive` | Pause for you at decision points | Boolean |
| `--handoff` | Action after the merge | `none` (default), `design`; `task` was removed in 6.1.0 and is refused |
| `--output` | Output folder | Path (default `.dev/brainstorms/<ts>-<slug>/`) |
| `--dry-run` | Run Waves 0 to 2B, print the agent-spec preview, skip the rest | Boolean |
| `--resume-from` / `--force-stale` | Resume from a saved seed brief; allow it even if the domain classification differs | Path; Boolean |
| `--unattended` / `--report-dir` | Worker mode: no step waits for a person (`--interactive` is refused); the contract goes to the report folder | Boolean; Path (with `--unattended` give exactly one of `--output` or `--report-dir`) |

The full guide is [brainstorm.md](brainstorm.md).

### Troubleshoot Command Flags (`/sc:troubleshoot`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--type` | Issue category | `bug`, `build`, `performance`, `deployment`, `security`, `test` |
| `--fix` | After a diagnosis, offers a remediation plan (`/sc:workflow` → you run `/sc:implement`); never applies fixes itself | Boolean |

### Cleanup Command Flags (`/sc:cleanup`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--type` | Cleanup target | `code`, `imports`, `files`, `all` |
| `--safe` / `--aggressive` | Cleanup intensity | Boolean |
| `--interactive` | User guidance | Boolean |

### Reflect Command Flags (`/sc:reflect`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--mode` | Reflection mode | `pre` (UC-1 coverage/gap audit), `post` (UC-2 deviation audit); auto-detected if omitted |
| `--spec` | Driving spec/PRD/objectives doc | Path — **required for `--mode pre`** |
| `--tasklist` | Tasklist file | Path — **strongly recommended for `--mode post`** (does not STOP if omitted) |
| `--diff` | Completed work to audit | Git ref (e.g. `HEAD~1..HEAD`) or diff file — **required for `--mode post`** (unless `--task-log`) |
| `--task-log` | Completed work to audit | Path — UC-2 alternative to `--diff` (satisfies the `--mode post` input requirement when no diff is available) |
| `--depth` | Tier control | `quick` (Tier 1 only), `standard` (default), `deep` (force Tier 2) |
| `--tier` | Explicit tier pin | `1`, `2`, `auto` (default) |
| `--reviewers` | Tier 2 reviewer count | `2`–`3` (default `3`) |
| `--output` | Output directory | Path (default `.dev/reflect/<mode>-<slug>-<ts>/`); MUST NOT be under `.claude/skills,agents,commands/` |
| `--no-promote` | Suppress UC-2 Wave 7 promotion mutation | Boolean (UC-2 default-on) |
| `--remediate` | Offer the Tier 3 remediation chain after the audit | Boolean |
| `--no-verify` | Disable the UC-2 verification triangle (scoped tests/linters/type-checkers/build) | Boolean (UC-2 default-on) |
| `--t2-engine` | Tier 2 engine for a pre-execution (UC-1) audit; read only when the final tier is 2 | `panel` (default), `shadow`, `legacy` (the opt-out); any other value stops. Named in the skill, not in the command file's argument hint |

> This table lists the most-used flags. For the full surface (promotion controls, `--coverage-floor`, tier pins, MCP toggles, etc.) read `~/.claude/commands/sc/reflect.md` or see the `/sc:reflect` command reference.

**CLI wrapper:** The `superclaude reflect run` CLI wrapper layers its own flags on top of this skill surface, `--fix/--no-fix`, `--max-fix-iterations`, and `--base`, and has a `--promote` flag that defaults to on. On the current review route (every CLI run) a reviewer's regression or drift finding halts the check, but no remediation plan is written there, so `--fix` only prints a warning and nothing is fixed. `--depth`, `--promote` / `--no-promote`, `--reachability` / `--no-reachability` and `--max-fix-iterations` have no effect on this command, which never promotes the task; a run says so when you type one. That route sends the task file and the change itself to the configured external reviewer models, leaving out files whose names mark them as secrets. It has 17 options besides `--help`; the Tier 2 ones are `--transport openai_compat|stub` (default `openai_compat`), `--reviewers N` (default `3`), `--reachability/--no-reachability` (default on), `--isolate-reviewers/--no-isolate-reviewers` (default off) and `--tier2-fallback/--no-tier2-fallback` (default on); `--timeout` defaults to 3600 seconds. They are described in [the commands reference](commands.md#superclaude-reflect-run-cli-wrapper). See [docs/guides/reflect-cli-tools-guide.md](../guides/reflect-cli-tools-guide.md) for the full CLI surface.

**Legacy grammar (preserved for v1 callers):**

| Flag | Purpose | Maps to |
|------|---------|---------|
| `--type task --analyze` | Pre-execution analysis audit | `--mode pre` |
| `--type task --validate` | Post-execution validation audit | `--mode post` |

### Git Command Flags (`/sc:git`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--message` | Commit message text, used by `commit` and `submodule commit-pointer` | Quoted text; give this or `--smart-commit`, never both |
| `--smart-commit` | Draft a Conventional Commits message from the staged diff and show it before committing | Boolean; give this or `--message`, never both |
| `--url` | With `submodule update`: your own URL for one submodule path | `<path>=<url>`, repeatable |

Operations: `status`, `add <path>...`, `commit [<path>...]`, `branch [list | create <name> | switch <name> | cleanup]`, `submodule [status | update <path>... | commit-pointer <path>]`. A write runs only on a line you type. `merge` and `--interactive` were removed. Pull requests go through `/sc:pr-submit`, and branch cleanup goes through `/sc:worktrees`.

### Test Command Flags (`/sc:test`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--coverage` | Include coverage | Boolean |
| `--type` | Test type | `unit`, `integration`, `e2e` |
| `--watch` | Watch mode | Boolean |

### Impact Command Flags (`/sc:impact`)

| Flag | Purpose | Values |
|------|---------|--------|
| `<symbol>...` | Symbols to report on | 1-30 bare names; either symbols or `--diff`, never both |
| `--diff [<base>]` | Report on the symbols a diff touches | Git ref; `HEAD` when given without a value |
| `--depth` | Transitive impact depth | `1`-`3` (default `2`) |
| `--limit` | Caller rows per symbol | `1`-`100` (default `20`) |
| `--tests` | Add an advisory test list | Boolean |
| `--test-depth` | Test search depth (only with `--tests`) | `1`-`5` |
| `--output-dir` | Where `impact.md` and `return-contract.yaml` go | Path (default `.dev/impact/<slug>-<timestamp>/`) |
| `--caller` | Name of the calling skill; shortens chat output | Name |
| `--unattended` / `--report-dir` | Worker mode: no step waits for a person; the contract goes to the report folder | Boolean; Path (use `--report-dir` instead of `--output-dir`, never both) |

### Graph Command Flags (`/sc:graph`)

| Flag | Purpose | Values |
|------|---------|--------|
| `status` \| `init` | What to do | `status` (default) reports readiness; `init` indexes this worktree, only when you type it |
| `--worktree-local` | Build a nested worktree's own index | Boolean, only with `init` |
| `--output-dir` | Also write `return-contract.yaml` there | Path |
| `--unattended` / `--report-dir` | Worker mode: no step waits for a person; the contract goes to the report folder | Boolean; Path (use `--report-dir` instead of `--output-dir`, never both) |

### PR Submit Command Flags (`/sc:pr-submit`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--monitor` | Autonomy ceiling | `0` (open the PR only), `1`, `2`, `3` (default `3`) |
| `--pr` | Attach to an existing PR instead of opening one | PR number |
| `--resume` | Rebuild state from a run log | Path to `monitor-run-<N>.jsonl` |
| `--max-rounds` | Remediation cycles; at monitor `3` one extra Medium-only fix push may follow the last round | Number (default `4`, hard cap `6`) |
| `--conflict-max-tier` | Highest merge-conflict tier permitted, subject to the monitor ceiling | `0` (default: detect and report only), `1` (also root `uv.lock` regeneration, opt-in), `2` (also initial intent-based text/tree resolution at monitor `3`) |
| `--merge-guard` | Hold the PR as a draft from create or attach until the final decision, at monitor `3` only | `draft` (default), `off` |
| `--frozen-head` | Review a PR whose head must not change: caps the effective monitor at `1` (`0` stays `0`), forces the conflict tier to `0` and skips the plan gate; no edit, commit, push, reply, resolve, re-trigger or draft change | Switch with no value (default off); type it with `--monitor 3`; the run log records the freeze, so `--resume` keeps it |
| `--worktree` | Run the whole job in another worktree of the same repository (coordinator use); halts `worktree_invalid` if the path is not one; the run log and output directory stay in the starting folder | Path; type it again with `--resume` |
| `--head` / `--base` / `--title` / `--body` | PR details | Branch names, text |

The monitor ceiling and conflict cap are independent: monitor defaults to `3`, conflict cap to `0`. Raising the cap does not authorize Tier 3 resolution or bypass monitor limits; monitor `0` skips conflict handling entirely. Eligible Tier 1 cases at monitor `1` propose, at `2` leave a validated uncommitted merge, and at `3` may push. Tier 2 requires monitor `3`, cap `2`, at least two remaining rounds and at most eight text-conflict files, and runs only before the first review. Thus `--max-rounds 1` cannot fund Tier 2 resolution. Only one conflict cycle is allowed per run; late text conflicts halt. A conflict that first appears while the CI wait is running gets one more Tier 1 sync only when no conflict cycle started earlier in the run; it needs `--conflict-max-tier` of at least 1 at every monitor level (with the default cap of 0 it ends with `tier_above_cap`), and with a cap of at least 1 monitor 1 only proposes and monitor 2 only leaves a validated uncommitted merge, both only after a `clean` or `report_only` review, and only monitor 3 pushes; a late text (Tier 2) conflict halts.

The merge guard keeps the PR a draft from the moment the run creates or attaches to it until one final decision, which marks it ready once when CI is clean on the final head and every thread is answered, also when a review never answered or the round cap was reached (the report and one pull request comment name the review that is missing). It is left a draft when the run never reaches a clean CI, or when a verified finding on the pull request's own lines is neither fixed nor answered. Its limits: no compare-and-set (a push that lands between the read and the ready call is detected afterwards, not prevented); a same-direction toggle by a person during an uncertain call looks like the run's own; concurrent guard writers are unsupported; and a repository whose workflows skip drafts always holds, so `--merge-guard off` is its supported path.

Opt in only for PRs from collaborators trusted with your credentials: lock regeneration, validation and commit hooks execute project code. The lock trust gate is not a sandbox and does not cover Git/URL dependency sources; without a TOML parser (including Python 3.10) it fails closed. See [the command guide](commands.md#scpr-submit---pr-review-auto-remediation-monitor) for examples, review/CI behavior, safety and recovery.

`--yes` was removed from `/sc:pr-submit` in 5.0.0 (it was accepted but never read).

### Issue Command Flags (`/sc:issue`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--claim` | Claim an existing issue on the origin repo | Issue number (`302`, `#302`) or issue URL |
| `--create` | File a new issue | Text, or `@path` to a file holding the description |
| `--depth` | How hard create mode checks your flags and fills the body (create only) | `quick` (default), `standard`, `deep` |
| `--mode` | Feature or bug template, issue type (Feature or Bug) and mode label (create only) | `feature`, `bug`; chosen by a worker when omitted |
| `--type` | Area of the change; a feature in `tests` gets the issue type Test, otherwise it is recorded in `flags.md` and no label is applied (create only) | `cicd`, `command`, `skill`, `agent`, `hook`, `cli`, `core`, `docs`, `tests`, `install`, `other`; chosen by a worker when omitted |
| `--pipeline` | How far the coordinator-started agent goes (claim only) | `worktree`, `full`, `none`; omitted means `full` or `worktree`, picked from the issue |
| `--submit` | Also commit, push a feature branch and open a PR through `/sc:pr-submit --monitor 3` (claim only) | Boolean; needs an explicit `--pipeline full` (`E-SUBMIT-NEEDS-FULL` otherwise) |
| `--stage` | The Project Status the issue is in; the issue watcher sends it (claim only) | `research`, `spec`, `plan`, `implement`, `debug`; the claim then skips `/sc:recommend` |
| `--prepare` | Your yes to four setup writes: assign, apply the watcher's trigger label, set the Project Status, set the Project Pipeline (both modes) | Boolean; never sets `Approved`; a claim with `--prepare` and no `--pipeline` runs at level `none` |
| `--prepare-status` | The Project Status to set; only with `--prepare` | `backlog`, `research`, `spec`, `plan`, `debug`, `ready`; set only when the current Status is empty or Backlog |
| `--prepare-level` | The Project's `Pipeline` field value the watcher reads later; only with `--prepare` (not the same as `--pipeline`) | `none`, `worktree`, `full`, `full-submit` |

Pass exactly one of `--claim` and `--create`. There is no repository flag: the repository is always `origin`. `--depth`, `--mode` and `--type` are for `--create` only; `--pipeline`, `--submit` and `--stage` are for `--claim` only. A claim stops with `E-BLOCKED` while the issue has an open "blocked by" link. The full text, including the stop codes, is in the [commands reference](commands.md#scissue---github-issue-claim-and-create).

On `--create` the command sets the GitHub issue type and the Complexity issue field of your organization (Simple, Medium or Complex, from `--depth`: quick, standard or deep), applies the `enhancement` or `bug` mode label when the repository has it, and lists anything it could not set in the final output. It never creates a label, an issue type or an issue field.

### Closeout Command Flags (`/sc:closeout`)

| Argument | Purpose | Values |
|----------|---------|--------|
| `<PR>` | The merged pull request to settle (required) | Number (`661`, `#661`) or its URL on the origin repo |
| `--issue` | The issue to settle when the pull request names none or more than one | Issue number |
| `--dispatch` | The worker's Dispatch id; finds the worker's task and, after a done closeout, releases its terminal | Id |
| `--handback-clear` | Attests that you read the coordinator's run note and found no open hand-back round, stop, keep order or terminal ask; without it closeout keeps the terminal | Boolean (takes no value) |

There is no repository, dry-run or close option. A person or the orchestrator runs it; a dispatched worker never does.

### Release-Prep Command Flags (`/sc:release-prep`)

| Argument | Purpose | Values |
|----------|---------|--------|
| `[X.Y.Z]` | The version to prepare; with none the run only proposes one | Three numbers, no leading `v` |
| `--pr` | The prep pull request, when its title is not the fixed one; needs a version | Pull request number |

There is no dry-run, yes or unattended option, because running it with no argument is the dry run. A person runs it; a dispatched worker never does.

### Release-Testing Command Flags (`/sc:release-testing`)

| Argument | Purpose | Values |
|----------|---------|--------|
| `--commit` | The development commit to test | 7 to 40 hex digits; default the merge commit of the merged prep pull request |
| `--fast` | File and run only the catalogue tests whose safety column is yes; a resumed run keeps the mode the parent was filed with | Boolean (takes no value) |

An unknown or repeated flag, a valueless flag other than `--fast`, a bad sha, or any non-flag argument prints the usage and stops with no write. A person runs it; a dispatched worker never does.

### Release Command Flags (`/sc:release`)

| Argument | Purpose | Values |
|----------|---------|--------|
| `<X.Y.Z>` | The version to release (required) | Three numbers, no leading `v`; the tag is `v` plus it |
| `--check` | Read-only: print the state and, before the merge, the pre-merge checks; the result block says `status: checked` and nothing is written | Boolean (takes no value) |

A missing or malformed version (a leading `v` included), an unknown or repeated flag, or a flag given a value prints the usage and stops. A person runs it; a dispatched worker never does.

### Sweep Command Flags (`/sc:sweep`)

| Flag | Purpose | Values |
|------|---------|--------|
| `--run` | Orca Run to read; repeat for several | `run_` plus 12 lowercase hex digits. Default: the Run bound to this terminal, else the Runs of the Run ledger (`superclaude sweep ledger` builds it); with no usable ledger the command exits 2 |
| `--window` | How far back a session counts as active | `<N>h` or `<N>d`, at most `720h` or `30d` (default `6h`) |
| `--root` | The checkout root; it also decides which project is read | Folder holding `.git` (default: found by walking up from the current folder) |
| `--output` | The report folder | `<root>/.dev/sweeps/` or a folder below it (the default) |

It only reads. The report has 13 sections and puts every session in one of 9 classes; see [the commands reference](commands.md#scsweep---read-only-run-worktree-and-session-report). It is for a coordinator or a person, never a dispatched worker.

### Worktrees Command Flags (`/sc:worktrees`)

| Argument | Purpose | Values |
|----------|---------|--------|
| `list`, `archive <worktree>`, `retire <worktree>`, `prune` | The operation (required) | One of the four |
| `--apply` | Actually remove (`retire`, `prune`; with `archive --as`, actually save) | Boolean; without it `list`, `retire` and `prune` are dry runs |
| `--as` | Save and remove a worktree that has no merged pull request, with a reason a person states (`archive` and `retire` only) | `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>` |
| `--out` | Folder for the table files and lock files; never inside a worktree | Path (default `~/.local/state/worktree-cleanup`) |

A person, or the coordinator after the person's yes for that exact worktree (never `prune`, never `--as`).

### Coordinator Command (`/sc:coordinator`)

No flags: any argument prints the usage block and stops with nothing written. Operator only, and a skeleton: Wave 0 (the guide loader), the Run rule step, the Decide step of Wave 5 and the result block of Wave 9 are built; the other steps are placeholders. See [the commands reference](commands.md#sccoordinator---project-coordinator-session-skeleton).

### Spec Panel Stoprule Command Flags (`/sc:spec-panel-stoprule`, experimental)

The same flags as `/sc:spec-panel` (`--mode`, `--experts`, `--focus` including `correctness`, `--iterations`, `--format`, `--re-review` with `--baseline`, `--target-release`, `--output`, `--improve`), and it also takes `--unattended` and `--report-dir <dir>` (with `--mode critique` only) to run as a worker. See [the commands reference](commands.md#scspec-panel-stoprule---experimental-spec-panel-variant).

## Advanced Control Flags

Like the flags at the top of this page, the flags under Scope and Focus and Execution Control are hints Claude may honour, not options every command accepts. No installed file defines them since 5.0.0 (`FLAGS.md` is no longer shipped and an old copy in `~/.claude/` is not loaded), so Claude knows them only if you explain them. Check a command's own entry in the [Commands Reference](commands.md) before passing one. The System Flags further down are different: System Flags are options of the `superclaude` command (run in a terminal), not slash-command flags; the table names the command or subcommand for each.

### Scope and Focus

| Flag | Purpose | Values |
|------|---------|--------|
| `--scope` | Analysis boundary | `file`, `module`, `project`, `system` |
| `--focus` | Domain targeting | `performance`, `security`, `quality`, `architecture`, `accessibility`, `testing` |

### Execution Control

| Flag | Purpose | Values |
|------|---------|--------|
| `--concurrency [n]` | Control parallel ops | 1-15 |
| `--iterations [n]` | Improvement cycles | 1-10 |
| `--all-mcp` | Enable all MCP servers | Boolean |
| `--no-mcp` | Native tools only | Boolean |
| `--frontend-verify` | UI testing, frontend debugging, layout validation | Enable Playwright + Chrome DevTools |

### System Flags (`superclaude` terminal command)

| Flag | Command | Purpose |
|------|---------|---------|
| `--version` | `superclaude --version` | Show the installed version |
| `--help` | `superclaude --help`, or `superclaude <subcommand> --help` | Show the options of the command or subcommand |
| `--verbose` | `superclaude doctor --verbose` | Show detailed diagnostic information |
| `--dry-run` | `superclaude mcp --dry-run` | Show what would happen without doing it |
| `--force` | `superclaude install --force`, `superclaude install-skill <name> --force` | Reinstall even if the files already exist. `install --force` is required to refresh existing files (for example in the upgrades to 5.0.0 and 6.0.0), because a plain `install` skips existing files; it saves a differing command, rule, output-style, core, agent or template file as `<name>.bak.<UTC time>` first, re-copies skill folders, and overwrites hook scripts, with no copy of either |
| `--list` | `superclaude install --list` | List the framework components without installing |

## Flag Interactions

### Compatible Combinations

- `--think` + `--c7`: Analysis with documentation
- `--safe-mode` + `--validate`: Maximum safety
- `--loop` + `--validate`: Iterative improvement with validation

### Conflicting Flags

- `--all-mcp` vs individual MCP flags (use one or the other)
- `--no-mcp` vs any MCP flags (--no-mcp wins)
- `--safe` vs `--aggressive` (cleanup intensity)

### Hint Relationships (not automatic)

- `--safe-mode`: Claude is asked to also apply `--uc` and `--validate`
- `--ultrathink`: Claude is asked to also use all MCP servers
- `--think-hard`: Claude is asked to also apply `--c7`

## Troubleshooting Flags

### Common Issues

- **Too many tools**: Use `--no-mcp` to test with native tools only
- **Operation too slow**: Add `--uc` to compress output
- **Validation blocking**: Use `--validate` instead of `--safe-mode` in development
- **Context pressure**: Ask for `--token-efficient` output (nothing switches it on automatically)

### Debug Flags

```bash
/sc:analyze . --depth deep                   # Deeper analysis pass (an option /sc:analyze defines)
/sc:reflect --mode pre --spec docs/spec.md --tasklist <plan> --tier 1   # Quick Tier-1 coverage second opinion
```

### Quick Fixes

```bash
# Options for one command: read ~/.claude/commands/sc/<name>.md (slash commands have no --help flag)
/sc:analyze . --no-mcp                       # Native execution only
```

## Flag Priority Rules

1. **Safety First**: `--safe-mode` > `--validate` > optimization flags
2. **Explicit Override**: User flags > auto-detection
3. **Depth Hierarchy**: `--ultrathink` > `--think-hard` > `--think`  
4. **MCP Control**: `--no-mcp` overrides all individual MCP flags
5. **Scope Precedence**: system > project > module > file

## Related Resources

- [Commands Guide](commands.md) - Commands that use these flags
- [MCP Servers Guide](mcp-servers.md) - Understanding MCP flag activation
- [Session Management](session-management.md) - Using flags with persistent sessions
