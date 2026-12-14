3f077e8c1fd5a4b1caa0a8799ad94de048644e7c
Review one task for spec compliance.

Task brief: ## Task 8: Update the routing guide row for `/sc:closeout`

Depends on: Task 7

Covers: REQ-1088003, REQ-1088005

In `src/superclaude/core/HOW-WE-WORK.md` (the `/sc:closeout` row near line 297), change "with optional `--issue`, `--dispatch` and `--entry-key`" to "with optional `--issue` and `--dispatch`" and change "then settles the work report entry and the worker's Orca task" to "then settles the worker's Orca task". Then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The level table copied into `src/superclaude/core/CLAUDE.md` does not hold this row and is not touched.

Acceptance criteria:
- The two HOW-WE-WORK files are byte-identical (`cmp` prints nothing) and neither names `--entry-key` or the work report entry.
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/cli/test_how_we_work_install.py` passes.

AC ids (source order):
T8.AC1: The two HOW-WE-WORK files are byte-identical (`cmp` prints nothing) and neither names `--entry-key` or the work report entry.
T8.AC2: `uv run pytest tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/cli/test_how_we_work_install.py` passes.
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
Start sha: 3f077e8c1fd5a4b1caa0a8799ad94de048644e7c
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index 95a1a7c8c..8d08b8b9c 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -294,7 +294,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | Command | When to use it |
 |---|---|
 | `/sc:agent` | Explicit session controller: inspect status, orient, then wait for the task. It is self-contained, not a missing protocol. Startup announcements do not prove automatic activation. |
-| `/sc:closeout` | Settle a pull request that already merged (`/sc:closeout <PR>`, with optional `--issue`, `--dispatch` and `--entry-key`): it checks the merge is real, decides whether the issue is done and closes it or leaves it open with a note of what remains, then settles the work report entry and the worker's Orca task and prints one result block. It starts after a merge and never merges. For a person or a coordinator, never a worker. |
+| `/sc:closeout` | Settle a pull request that already merged (`/sc:closeout <PR>`, with optional `--issue` and `--dispatch`): it checks the merge is real, decides whether the issue is done and closes it or leaves it open with a note of what remains, then settles the worker's Orca task and prints one result block. It starts after a merge and never merges. For a person or a coordinator, never a worker. |
 | `/sc:coordinator` | Open the coordinator session of one project (`/sc:coordinator`, no flags yet): it plans work, starts one worker per Task, reads each worker's report and waits for the person where the plan says so. This version is the layout skeleton only: wave bodies arrive with later items. A person opens it, or a script starts it on the person's recorded authorization; never a worker. |
 | `/sc:git` | Local git operations from a line a person types: `status` (the default), `add`, `commit` with `--message` or `--smart-commit`, `branch list`, `create` or `switch`, and `submodule status`, `update` (with `--url`) or `commit-pointer`. Status-only stays inspection; a commit needs authorization. Do not append push, merge or PR creation. `branch cleanup` only points to `/sc:worktrees`, which does the cleanup. For a person, never a worker. Native tools may be enough. |
 | `/sc:graph` | Check whether this worktree's code-graph index is ready (`/sc:graph status`, the default); `/sc:graph init` is the manual indexing path for a worktree the session-start hook did not index, since the hook indexes new checkouts by default. |
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 95a1a7c8c..8d08b8b9c 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -294,7 +294,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | Command | When to use it |
 |---|---|
 | `/sc:agent` | Explicit session controller: inspect status, orient, then wait for the task. It is self-contained, not a missing protocol. Startup announcements do not prove automatic activation. |
-| `/sc:closeout` | Settle a pull request that already merged (`/sc:closeout <PR>`, with optional `--issue`, `--dispatch` and `--entry-key`): it checks the merge is real, decides whether the issue is done and closes it or leaves it open with a note of what remains, then settles the work report entry and the worker's Orca task and prints one result block. It starts after a merge and never merges. For a person or a coordinator, never a worker. |
+| `/sc:closeout` | Settle a pull request that already merged (`/sc:closeout <PR>`, with optional `--issue` and `--dispatch`): it checks the merge is real, decides whether the issue is done and closes it or leaves it open with a note of what remains, then settles the worker's Orca task and prints one result block. It starts after a merge and never merges. For a person or a coordinator, never a worker. |
 | `/sc:coordinator` | Open the coordinator session of one project (`/sc:coordinator`, no flags yet): it plans work, starts one worker per Task, reads each worker's report and waits for the person where the plan says so. This version is the layout skeleton only: wave bodies arrive with later items. A person opens it, or a script starts it on the person's recorded authorization; never a worker. |
 | `/sc:git` | Local git operations from a line a person types: `status` (the default), `add`, `commit` with `--message` or `--smart-commit`, `branch list`, `create` or `switch`, and `submodule status`, `update` (with `--url`) or `commit-pointer`. Status-only stays inspection; a commit needs authorization. Do not append push, merge or PR creation. `branch cleanup` only points to `/sc:worktrees`, which does the cleanup. For a person, never a worker. Native tools may be enough. |
 | `/sc:graph` | Check whether this worktree's code-graph index is ready (`/sc:graph status`, the default); `/sc:graph init` is the manual indexing path for a worktree the session-start hook did not index, since the hook indexes new checkouts by default. |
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
