4fdceee8846d16c57e6bda78764cc3e1e1e51dee
Review one task for spec compliance.

Task brief: ## Task 13: Document the command in docs/user-guide/commands.md and flags.md

Depends on: Task 7

In `docs/user-guide/commands.md`: update the command count sentence on line 11 ("`master` ships 38 commands ...") the way that line is written, so it stays true for a tree that contains `/sc:release-prep` (the count goes up by one and the new command joins the list of commands added after the `v6.1.0` tag); add an index row beside the closeout row (near line 107) with the command, a one-line purpose, the file `release-prep.md` and "Yes (edits five files, commits on the current branch, and opens a pull request through /sc:pr-submit)"; and add a section `### /sc:release-prep - Prepare a Release` in the pattern of the closeout section (near line 391 to 431): purpose, usage `/sc:release-prep [X.Y.Z] [--pr <n>]`, an options table, examples (`/sc:release-prep`, `/sc:release-prep 6.2.0`, `/sc:release-prep 6.2.0 --pr 1400`), what the last line means (the eight words), that it stops at the owner's hand merge, and a Related line (`/sc:release-testing`, `/sc:release`, `/sc:post-release`). In `docs/user-guide/flags.md` add a short table `### Release-Prep Command Flags (/sc:release-prep)` after the closeout flags table (near line 251 to 259) with the two arguments `[X.Y.Z]` and `--pr`, and the sentence that there is no dry-run, yes or unattended option because no argument is the dry run.

Acceptance criteria (ids added by the orchestrator):
T13.AC1: `docs/user-guide/commands.md` holds the index row and the section for `/sc:release-prep`, and line 11's count reads one higher than before.
T13.AC2: `docs/user-guide/flags.md` holds the new table and nothing else changed in it.
T13.AC3: The new text has no em dash and no en dash.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: 4fdceee8846d16c57e6bda78764cc3e1e1e51dee
Diff against the start snapshot: diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 002a50bbc..45cde3ad1 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -8,7 +8,7 @@
 
 **Last Updated**: 2026-12-08, checked against `master` commit `51f0c9a1` (untagged; the version metadata still reads 6.1.0).
 
-**Command count**: `master` ships 38 commands. The `v6.1.0` tag shipped 34 (`/sc:tdd` was removed in 6.1.0), and `v6.0.0` shipped 35. The four commands that `master` added after the `v6.1.0` tag are `/sc:closeout`, `/sc:coordinator`, `/sc:spec-panel-stoprule` and `/sc:worktrees`; a machine installed from the `v6.1.0` tag does not have them.
+**Command count**: `master` shipped 38 commands at the checked commit, and a tree that also holds `/sc:release-prep` (issue 1321, not on `master` until its pull request merges) ships 39. The `v6.1.0` tag shipped 34 (`/sc:tdd` was removed in 6.1.0), and `v6.0.0` shipped 35. The five commands added after the `v6.1.0` tag are `/sc:closeout`, `/sc:coordinator`, `/sc:release-prep`, `/sc:spec-panel-stoprule` and `/sc:worktrees`; a machine installed from the `v6.1.0` tag does not have them.
 
 ---
 
@@ -105,6 +105,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 | [`/sc:graph`](#scgraph---code-graph-index-status) | Code-graph index status; builds the index only on `init` | `graph.md` | Only with `init` |
 | [`/sc:issue`](#scissue---github-issue-claim-and-create) | Claim a GitHub issue (assign, accuracy check, summary, next-step prompt, then an Orca worktree and a coordinator-started agent) or create a templated issue | `issue.md` | Yes (posts to GitHub; writes `.dev/issues/`) |
 | [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) | Settle a merged pull request: decide whether its issue is done, settle the worker's Orca task, then release the finished worker's terminal after a done closeout | `closeout.md` | Yes (posts to GitHub: one note, then one close or one not-done note; updates the task; releases the terminal) |
+| [`/sc:release-prep`](#screlease-prep---prepare-a-release) | Prepare a release before testing: run the release page's prep items in a fixed order, run an early check, open the prep pull request and stop at your hand merge | `release-prep.md` | Yes (edits five files, commits on the current branch, and opens a pull request through /sc:pr-submit) |
 | [`/sc:sweep`](#scsweep---read-only-run-worktree-and-session-report) | Read-only snapshot of a Run, its worktrees and person sessions | `sweep.md` | Report only (writes `.dev/sweeps/`) |
 | [`/sc:worktrees`](#scworktrees---remove-merged-worktrees) | List the git worktrees of our repos with the reason each is kept or removable, and remove the ones whose work is finished | `worktrees.md` | Yes with `--apply` (removes worktrees, closes their Orca terminals, writes to the evidence repo); without it plain `archive` writes to the evidence repo, `archive --as` does not (a dry run), and `prune` writes only its local report files |
 | `/sc:recommend` | Paste-ready prompt for the right command | `recommend.md` | Report only (inside an IronClaude checkout it writes its cache and telemetry under `.claude/cache/`) |
@@ -435,6 +436,43 @@ There is no repository option (the repo is always `origin`), no dry-run option a
 
 ---
 
+### `/sc:release-prep` - Prepare a Release
+
+**When to use:** At the start of a release, before release testing. The command runs the release page's prep items in a fixed order (choose the version, bump it, cut the changelog, write the release notes, regenerate the retire data), runs an early check of the result, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at your hand merge. Run it again after the merge to get the commit to test. It is for a person and is never dispatched as a worker.
+
+**Syntax:**
+
+```
+/sc:release-prep [X.Y.Z] [--pr <n>]
+```
+
+**Options:**
+
+| Argument | Required | What it does |
+|----------|----------|--------------|
+| `[X.Y.Z]` | no | The version to prepare: three numbers and no leading `v`. With no version the run only proposes one and writes nothing |
+| `--pr <n>` | no | The number of the prep pull request, when its title is not the fixed one; needs a version |
+
+A bad version, `--pr` without a version, an unknown flag, a flag with no value or a repeated flag prints the usage and stops with no write.
+
+**The last line:** every run ends with one line, `RELEASE_PREP <WORD> ... next: <text>`. The word says where prep stands and the text says what to do next. `PROPOSED`: no version was given or prep has not started. `PREP_IN_PROGRESS`: edits exist in the tree and prep is unfinished. `PREP_PR_OPEN`: the prep pull request is open and waits for your hand merge. `PREP_PR_MERGED`: it has merged and the merge commit is still to be read. `CHECKED_OK`: the early check passed. `PREP_MERGED`: the merge commit passed the check and the line carries the commit to test. `REFUSED`: the run was refused and nothing was written. `CHECK_FAILED`: a check leg failed. The skill prints `STOPPED` when it stops itself.
+
+**What it writes:** only the five prep paths (version files, changelog, release notes and retire data), then one commit on the current branch and the pull request that `/sc:pr-submit` opens. It never pushes by itself, never merges, never tags and never makes a worktree.
+
+**Examples:**
+
+```bash
+/sc:release-prep
+/sc:release-prep 6.2.0
+/sc:release-prep 6.2.0 --pr 1400
+```
+
+**Related:** `/sc:release-testing`, `/sc:release`, `/sc:post-release`
+
+**MCP servers:** none
+
+---
+
 ### `/sc:coordinator` - Project Coordinator Session (Skeleton)
 
 **Status:** Operator only, and a skeleton. It is on `master` after the `v6.1.0` tag, so a machine installed from the `v6.1.0` tag does not have it. Only Wave 0 is built. The command file says so: "Wave 0 is built. The other wave bodies arrive with later items." Today it is useful to the person who runs the Orca coordinator, not to everyday users, and it is not part of the plugin copy.
diff --git a/docs/user-guide/flags.md b/docs/user-guide/flags.md
index 25e84ab3d..84e6ef093 100644
--- a/docs/user-guide/flags.md
+++ b/docs/user-guide/flags.md
@@ -258,6 +258,15 @@ On `--create` the command sets the GitHub issue type and the Complexity issue fi
 
 There is no repository, dry-run or close option. A person or the orchestrator runs it; a dispatched worker never does.
 
+### Release-Prep Command Flags (`/sc:release-prep`)
+
+| Argument | Purpose | Values |
+|----------|---------|--------|
+| `[X.Y.Z]` | The version to prepare; with none the run only proposes one | Three numbers, no leading `v` |
+| `--pr` | The prep pull request, when its title is not the fixed one; needs a version | Pull request number |
+
+There is no dry-run, yes or unattended option, because running it with no argument is the dry run. A person runs it; a dispatched worker never does.
+
 ### Sweep Command Flags (`/sc:sweep`)
 
 | Flag | Purpose | Values |

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
