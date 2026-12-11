033a9ae3211cd2d6f00423282cb4a65466f97819
Review one task for spec compliance.

Task brief: ## Task 9: Update the two user guides

Depends on: Task 8

Covers: REQ-1088003, REQ-1088005

In `docs/user-guide/commands.md`: the table row near line 103 (settle the issue, then the Orca task; "updates the task" instead of "the entry and the task"); the "When to use" paragraph near line 383 ("settles two items: the issue and the worker's Orca task"); the syntax line near line 388 and the example near line 419 (drop `--entry-key`); delete the `--entry-key <key>` row of the options table near line 398; step 3 of "What it does" near line 406 (the task only, set to completed after a read, escalated when the Orca Run is missing); "What it writes" near line 408 (drop the work report entry); "The result" paragraph near line 410 (the status of the issue and the task). In `docs/user-guide/orchestrator-mode.md`: the table row near line 15, the example near line 84, the `--entry-key` row near line 92, step 3 near line 98 and the result sentence near line 100, with the same rewording.

Acceptance criteria:
- A search of both closeout sections for `--entry-key`, `work report entry` and `entry` finds nothing, and both say closeout settles two items.
- The documented option list equals the command file's: `<PR>`, `--issue`, `--dispatch`.
- No em dash or en dash was added.

AC ids (source order):
T9.AC1: A search of both closeout sections for `--entry-key`, `work report entry` and `entry` finds nothing, and both say closeout settles two items.
T9.AC2: The documented option list equals the command file's: `<PR>`, `--issue`, `--dispatch`.
T9.AC3: No em dash or en dash was added.
Global constraints: 
- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.
Start sha: 033a9ae3211cd2d6f00423282cb4a65466f97819
Diff against the start snapshot: diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 2a349f221..02ed9cdf4 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -100,7 +100,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 | `/sc:help` | List installed commands, skills, process levels | `help.md` | No |
 | [`/sc:graph`](#scgraph---code-graph-index-status) | Code-graph index status; builds the index only on `init` | `graph.md` | Only with `init` |
 | [`/sc:issue`](#scissue---github-issue-claim-and-create) | Claim a GitHub issue (assign, accuracy check, summary, next-step prompt, then an Orca worktree and a coordinator-started agent) or create a templated issue | `issue.md` | Yes (posts to GitHub; writes `.dev/issues/`) |
-| [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) | Settle a merged pull request: decide whether its issue is done, then settle the work report entry and the worker's Orca task | `closeout.md` | Yes (posts to GitHub: one note, then one close or one not-done note; updates the entry and the task) |
+| [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) | Settle a merged pull request: decide whether its issue is done, then settle the worker's Orca task | `closeout.md` | Yes (posts to GitHub: one note, then one close or one not-done note; updates the task) |
 | [`/sc:sweep`](#scsweep---read-only-run-worktree-and-session-report) | Read-only snapshot of a Run, its worktrees and person sessions | `sweep.md` | Report only (writes `.dev/sweeps/`) |
 | [`/sc:worktrees`](#scworktrees---remove-merged-worktrees) | List the git worktrees of our repos with the reason each is kept or removable, and remove the ones whose work is finished | `worktrees.md` | Yes with `--apply` (removes worktrees, closes their Orca terminals, writes to the evidence repo); without it plain `archive` writes to the evidence repo, `archive --as` does not (a dry run), and `prune` writes only its local report files |
 | `/sc:recommend` | Paste-ready prompt for the right command | `recommend.md` | Report only (inside an IronClaude checkout it writes its cache and telemetry under `.claude/cache/`) |
@@ -380,12 +380,12 @@ The task is found by the issue URL in its description or a custom field, or else
 
 ### `/sc:closeout` - Settle a Merged Pull Request
 
-**When to use:** After a pull request merged on the repository that `origin` points at, whether the orchestrator merged it or a person did. The command checks that the pull request really merged, decides whether its issue is done, and settles three items: the issue, the work report entry and the worker's Orca task. Each item ends with a stated final status or an escalation that says why, so nothing is left silently in progress. It starts after a merge and never merges.
+**When to use:** After a pull request merged on the repository that `origin` points at, whether the orchestrator merged it or a person did. The command checks that the pull request really merged, decides whether its issue is done, and settles two items: the issue and the worker's Orca task. Each item ends with a stated final status or an escalation that says why, so nothing is left silently in progress. It starts after a merge and never merges.
 
 **Syntax:**
 
 ```
-/sc:closeout <PR> [--issue <N>] [--dispatch <id>] [--entry-key <key>]
+/sc:closeout <PR> [--issue <N>] [--dispatch <id>]
 ```
 
 **Options:**
@@ -395,7 +395,6 @@ The task is found by the issue URL in its description or a custom field, or else
 | `<PR>` | yes | A pull request number (`661` or `#661`) or its URL on the origin repo; a URL for another repo is refused |
 | `--issue <N>` | no | The issue to settle, when the pull request names none or more than one |
 | `--dispatch <id>` | no | The worker's Dispatch id; used only to find the worker's task |
-| `--entry-key <key>` | no | The work report entry key; the default is `<owner>__<repo>__<issue number>` |
 
 There is no repository option (the repo is always `origin`), no dry-run option and no close option. A bad or missing argument, an unknown, repeated or value-less flag prints the usage and stops with no write.
 
@@ -403,11 +402,11 @@ There is no repository option (the repo is always `origin`), no dry-run option a
 
 1. A script reads the pull request state first. Only a merged pull request goes on; any other state stops the run with nothing written. It also compares the files the pull request held with the files the merge changed, and never uses commit ancestry.
 2. The issue: the skill reads the issue's own criteria (Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion) against what the pull request and its linked pull requests delivered, and writes a verdict. `done` closes the issue once, with a note that says why it is done, what merged and who merged it. `not_done` leaves it open with one short note of what remains and hands the unmet criteria back to the orchestrator in the result. A case it still cannot tell after investigating is escalated with one question for a person. The words `Fixes`, `Closes` and `Refs` in the pull request body are shown but decide nothing. An issue that is already closed is left alone, and an issue that a person reopened after the note is not closed again.
-3. The entry and the task: the entry is settled through the orchestrator's report command and the task is set to completed, each only after a read. Where the report command or the Orca Run is missing, that item says so and is escalated; it is not skipped.
+3. The task: the worker's Orca task is set to completed, only after a read. Where the Orca Run is missing, that item says so and is escalated; it is not skipped.
 
-**What it writes:** one note on the issue and, for a done issue, one close; or one not-done note and no close. It updates the work report entry and the worker's Orca task when those exist. The skill's working files (an evidence file and a verdict file) live in a private temporary directory outside the checkout. It never edits or deletes a comment, never reopens an issue, and never stops, releases or messages a worker. It never writes the word "deployed": completed means merged.
+**What it writes:** one note on the issue and, for a done issue, one close; or one not-done note and no close. It updates the worker's Orca task when there is one. The skill's working files (an evidence file and a verdict file) live in a private temporary directory outside the checkout. It never edits or deletes a comment, never reopens an issue, and never stops, releases or messages a worker. It never writes the word "deployed": completed means merged.
 
-**The result:** one YAML block, printed last and also after a stop. It holds the verdict of the truth check, who merged, `status` (`complete`, `partial` or `stopped`), the status of the issue, the entry and the task, the unmet criteria when the issue is not done, and one fixed sentence for each escalation. People are credited by name; the agent and the model are never named.
+**The result:** one YAML block, printed last and also after a stop. It holds the verdict of the truth check, who merged, `status` (`complete`, `partial` or `stopped`), the status of the issue and the task, the unmet criteria when the issue is not done, and one fixed sentence for each escalation. People are credited by name; the agent and the model are never named.
 
 **Who may run it:** a person or the orchestrator. It is never dispatched as a worker, because it writes to GitHub and to the coordinator's task.
 
@@ -416,7 +415,7 @@ There is no repository option (the repo is always `origin`), no dry-run option a
 ```bash
 /sc:closeout 661
 /sc:closeout #661 --issue 651
-/sc:closeout 661 --dispatch <id> --entry-key <key>
+/sc:closeout 661 --dispatch <id>
 ```
 
 **MCP servers:** none
diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index ade01730f..cc1add3f3 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -12,7 +12,7 @@ This guide covers what each piece does and how to use it. The rules the coordina
 | Worker session | Orca starts it for a Task | Runs one IronClaude command and reports with a contract file and a `worker_done` message | Its own report directory, plus any project files its command is allowed to edit (for example `/sc:implement`, or the auto-fix list of `/sc:cleanup`); a local commit only when the brief grants it |
 | `superclaude observe` | You | Read-only dashboard of the workers and the coordinator's questions | Only the record and snapshot files you ask for |
 | `/sc:sweep` (`superclaude sweep run`) | The coordinator or you | One read-only report on a Run, its worktrees and sessions | One dated report file (and, in the default folder, `latest.json` and its backup `latest.json.bak`; it removes its own reports older than one hour) |
-| `/sc:closeout` | The coordinator or you | Settles a pull request that already merged: the issue, the work report entry and the worker's Orca task | Comments and a close on GitHub; updates the entry and task |
+| `/sc:closeout` | The coordinator or you | Settles a pull request that already merged: the issue and the worker's Orca task | Comments and a close on GitHub; updates the task |
 
 ## Roles in one minute
 
@@ -81,7 +81,7 @@ Run it after a pull request merged, whether the coordinator or a person merged i
 ```bash
 /sc:closeout 673
 /sc:closeout #673 --issue 606
-/sc:closeout 673 --dispatch <id> --entry-key <key>
+/sc:closeout 673 --dispatch <id>
 ```
 
 | Argument | Required | Meaning |
@@ -89,15 +89,14 @@ Run it after a pull request merged, whether the coordinator or a person merged i
 | `<PR>` | yes | A pull request number or its URL on the origin repo; a URL for another repo is refused |
 | `--issue <N>` | no | The issue to settle, when the pull request names none or more than one |
 | `--dispatch <id>` | no | The worker's Dispatch id, used only to find the worker's task |
-| `--entry-key <key>` | no | The work report entry key; default `<owner>__<repo>__<issue number>` |
 
 What it does, in order:
 
 1. Reads the pull request state first. Only a merged pull request goes on; any other state stops the run with nothing written.
 2. Decides whether the issue is done by reading the issue's own criteria (Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion) against what the pull request delivered. The words `Fixes`, `Closes` and `Refs` decide nothing. A done issue is closed once with a note saying why and who merged. An issue that is not done stays open with one short note of what remains, and the unmet criteria come back in the result. A case it cannot tell is escalated.
-3. Settles the work report entry and sets the worker's Orca task to completed, each after a read. If the report command or the Run is missing, that item says so and is escalated, not skipped.
+3. Sets the worker's Orca task to completed, after a read. If the Run is missing, that item says so and is escalated, not skipped.
 
-It prints one YAML result block last, with the status of the issue, the entry and the task. It never merges, never reopens an issue, never edits or deletes a comment, and never stops or messages a worker. "Completed" means merged: it never says "deployed".
+It prints one YAML result block last, with the status of the issue and the task. It never merges, never reopens an issue, never edits or deletes a comment, and never stops or messages a worker. "Completed" means merged: it never says "deployed".
 
 ## A typical session
 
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
