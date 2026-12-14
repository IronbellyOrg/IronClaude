8db2b4514f41e6d39be313b340683f8ca6465b88
Review one task for spec compliance.

Task brief: ## Task 12: Register the command in HOW-WE-WORK.md, its plugin copy and the two routing tests

Depends on: Task 7

Add one row for `/sc:release-prep` to the Other-commands table of `src/superclaude/core/HOW-WE-WORK.md` (between `<!-- other-commands:v1 -->` and `<!-- /other-commands -->`; the closeout row is near line 297). The row, in plain English, says: prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs the early check, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at the owner's hand merge; it is not `/sc:release-split` (planning only); the order is prep, then release testing, then release, then `/sc:post-release`; for a person, never a worker. Every backticked slash token in the Other-commands block must have a command file in `src/superclaude/commands/`, because `test_other_commands_membership_and_live_references` checks them (F1); so the row writes release testing and release in plain words, and only `/sc:release-prep`, `/sc:release-split`, `/sc:pr-submit` and `/sc:post-release` may be backticked. Copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (`cp`, then `cmp`; `tests/commands/test_routing_plugin_parity.py` pins the equality). In `tests/core/test_how_we_work_routing_table.py` add `"sc:release-prep"` to `_OTHER_COMMANDS` (the set near line 27; `test_other_commands_membership_and_live_references` compares it to the table members and checks the command file exists). In `tests/recommend/test_routing_refresh.py` add `"release-prep"` to `_POST_REFRESH_ADDITIONS` (the set near line 37; the test near line 662 fails without it). Do not touch `src/superclaude/core/CLAUDE.md` (the level table does not change) or `tests/recommend/fixtures/routing_refresh_cases.json`.

Acceptance criteria (ids added by the orchestrator):
T12.AC1: `uv run pytest tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/commands/test_routing_plugin_parity.py -v` passes.
T12.AC2: `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` prints nothing.
T12.AC3: The new row is plain English with no em dash or en dash and gives the order prep, release testing, release, post-release in plain words, with no backticked slash token for release testing or release (F1).
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: 8db2b4514f41e6d39be313b340683f8ca6465b88
Diff against the start snapshot: diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index b38acb2d0..0dfafe1ca 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -301,6 +301,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:impact` | Report what depends on named symbols or on a diff (`--diff <base>`), production and test dependents with call-site checks, plus an advisory test list with `--tests`; it writes `impact.md` and `return-contract.yaml` and changes no code. |
 | `/sc:issue` | Claim an existing GitHub issue on the origin repo (`--claim <number or url>`): it first stops, naming each open blocker, while a GitHub "blocked by" issue is still open (a blocked-by list it cannot read does not stop the claim); otherwise it assigns the issue to you, checks its accuracy against today's code, writes a summary and a next-step prompt, then creates an Orca worktree and launches an agent in it at the `--pipeline` level (with no `--pipeline` the level is picked from the issue: `full` for a bug or a simple or medium feature of 16 hours or less, `worktree` for a complex feature, one over 16 hours or one it cannot classify; `full`: implement, with no commit or push; `worktree`: plan, then wait for approval; `--submit` with `full`: also commit, push and open a PR; `none`: no worktree and no agent, you run the steps yourself) and never merges. Create (`--create "<description>"`) files a templated GitHub issue on the origin repo with an issue type, the Complexity field and a mode label. Both post directly to GitHub and write `.dev/issues/`. |
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
+| `/sc:release-prep` | Prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs an early check, opens the prep pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge and then prints the commit to test. The order is prep, then release testing, then release, then `/sc:post-release`. Every backticked slash command in this table must have a command file, so release testing and release are named in plain words here. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
 | `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also rewrites `latest.json` in place with the same JSON (old content kept in `latest.json.bak`) and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
 | `/sc:worktrees` | Remove git worktrees whose work is finished (`/sc:worktrees list`, `archive`, `retire` or `prune`): a worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it and it has been idle for 7 days. `list`, `retire` and `prune` are dry runs that list each worktree with its reason; `--apply` removes, and the `.dev` files are first saved to the evidence repo. `archive` is the one verb that writes without `--apply` (to the evidence repo only; it removes nothing). When to remove a worktree: after its pull request merges, the lessons are written (see Worktrees and branches below) and every rule of the cleanup holds. For a person, never a worker. |
 
diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index b38acb2d0..0dfafe1ca 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -301,6 +301,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:impact` | Report what depends on named symbols or on a diff (`--diff <base>`), production and test dependents with call-site checks, plus an advisory test list with `--tests`; it writes `impact.md` and `return-contract.yaml` and changes no code. |
 | `/sc:issue` | Claim an existing GitHub issue on the origin repo (`--claim <number or url>`): it first stops, naming each open blocker, while a GitHub "blocked by" issue is still open (a blocked-by list it cannot read does not stop the claim); otherwise it assigns the issue to you, checks its accuracy against today's code, writes a summary and a next-step prompt, then creates an Orca worktree and launches an agent in it at the `--pipeline` level (with no `--pipeline` the level is picked from the issue: `full` for a bug or a simple or medium feature of 16 hours or less, `worktree` for a complex feature, one over 16 hours or one it cannot classify; `full`: implement, with no commit or push; `worktree`: plan, then wait for approval; `--submit` with `full`: also commit, push and open a PR; `none`: no worktree and no agent, you run the steps yourself) and never merges. Create (`--create "<description>"`) files a templated GitHub issue on the origin repo with an issue type, the Complexity field and a mode label. Both post directly to GitHub and write `.dev/issues/`. |
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
+| `/sc:release-prep` | Prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs an early check, opens the prep pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge and then prints the commit to test. The order is prep, then release testing, then release, then `/sc:post-release`. Every backticked slash command in this table must have a command file, so release testing and release are named in plain words here. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
 | `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also rewrites `latest.json` in place with the same JSON (old content kept in `latest.json.bak`) and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
 | `/sc:worktrees` | Remove git worktrees whose work is finished (`/sc:worktrees list`, `archive`, `retire` or `prune`): a worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it and it has been idle for 7 days. `list`, `retire` and `prune` are dry runs that list each worktree with its reason; `--apply` removes, and the `.dev` files are first saved to the evidence repo. `archive` is the one verb that writes without `--apply` (to the evidence repo only; it removes nothing). When to remove a worktree: after its pull request merges, the lessons are written (see Worktrees and branches below) and every rule of the cleanup holds. For a person, never a worker. |
 
diff --git a/tests/core/test_how_we_work_routing_table.py b/tests/core/test_how_we_work_routing_table.py
index b80dac2e8..c8f57a52a 100644
--- a/tests/core/test_how_we_work_routing_table.py
+++ b/tests/core/test_how_we_work_routing_table.py
@@ -31,6 +31,7 @@ _OTHER_COMMANDS = {
     "sc:graph",
     "sc:impact",
     "sc:issue",
+    "sc:release-prep",
     "sc:sweep",
     "sc:worktrees",
     "sc:agent",
diff --git a/tests/recommend/test_routing_refresh.py b/tests/recommend/test_routing_refresh.py
index f7dfab337..6b3632b7b 100644
--- a/tests/recommend/test_routing_refresh.py
+++ b/tests/recommend/test_routing_refresh.py
@@ -34,7 +34,7 @@ _PACKAGE = "TASK-RESEARCH-recommend-refresh-20261024-044336"
 # issue #302 adds /sc:issue, issue #668 adds /sc:closeout and issue #687 adds
 # /sc:worktrees, and issue #785 adds /sc:coordinator. The package is frozen, so the
 # shipped set is compared minus these additions.
-_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "impact", "issue", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
+_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "impact", "issue", "release-prep", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
 # Commands removed after the frozen package was written: /sc:spawn (replaced by
 # Orca), build, save, load, improve, cli-portify, index, index-repo and
 # review-translation (moved to the snapshot fork) went in 6.0.0, as did the roadmap,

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
