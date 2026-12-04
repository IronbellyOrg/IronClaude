727a882d985ac40a519c758045494a3f3e5976c7
Review one task for spec compliance.

Task brief: ## Task 4: Add the rule to the routing guide, the plugin copy and the dev copy

Depends on: Task 3

Edit the `## Orca coordination` section of `src/superclaude/core/HOW-WE-WORK.md`. Add one bullet, outside the three marker-delimited machine-read blocks (level table, routing table, other commands), directly before the bullet `- **A coordinator asks the peer project's coordinator, read-only, before it asks a human.**` so the peer group that `_peer_group` in `tests/core/test_how_we_work_routing_table.py` reads is unchanged. The bullet starts with a bold lead sentence (a coordinator reads only its own project's sessions), carries the same clauses as WC-19 in short form, points to `WC-19 in ~/.claude/WORKER-CONTRACT.md` for the full rule, names the WC-18 read-only peer question as the only exception, is ASCII only and contains no `src/superclaude` path.

Then copy the edited guide byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, and run `make sync-dev` so the project `.claude/` dev copies follow (they are gitignored; stage nothing under `.claude/`).

Acceptance criteria:
- `src/superclaude/core/HOW-WE-WORK.md` has the new bullet inside `## Orca coordination`, before the peer bullet, and none of the three marker blocks changed.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical to the source guide (`uv run pytest tests/commands/test_routing_plugin_parity.py` passes).
- `make verify-sync` passes, and `uv run pytest tests/core/test_how_we_work_routing_table.py tests/cli/test_how_we_work_install.py tests/recommend tests/core/test_claude_md_routing_block.py` passes with the guide edited.

AC ids, in the order of the Acceptance criteria bullets: T4.AC1, T4.AC2, T4.AC3
Global constraints: ## Constraints

- Wording and tests only. The sweep CLI (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/commands.py`) and `tests/sweep/test_readonly.py` stay unchanged. The accuracy check showed that the sweep CLI is not limited to the checkout it is given (it reads every worktree that the host-wide `worktree ps` lists), so no sentence written by this plan calls the sweep checkout-scoped. Project isolation inside the CLI is a follow-up the owner decides; if the owner includes it, effort and subsystem scope are reassessed first.
- PR 1087 (command frontmatter fix) is unrelated and is cited nowhere.
- The Coder launch prompt (`/usr/local/bin/coordinator-ensure`, Coder issue 516) is outside this repository: it is read as evidence and never edited, and this plan makes no Coder change.
- Edit `src/superclaude/` first, then run `make sync-dev`; never stage anything under `.claude/`. Do not pass Orca link flags (`--issue`, `--pr`) to any command.
- Use installed paths (`~/.claude/WORKER-CONTRACT.md`) inside primitives, never `src/superclaude/...`. The contract was read from `origin/integration`; the checkout has no diff against it (both at 94e9ca1a98d20e246655e4d9730222e899ec665b).
- The new rule text uses MUST and never the word "may", as WC-18 does.
Start sha: 727a882d985ac40a519c758045494a3f3e5976c7
Diff against the start snapshot: diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 0cb435195..4c9d02b29 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -375,6 +375,13 @@ Orca can run IronClaude commands as workers. The rules live in `~/.claude/WORKER
 - **The coordinator runs `/sc:sweep` on every wake, at most once every 5 minutes, beside "The sweep."** WC-16 in `~/.claude/WORKER-CONTRACT.md` has the coordinator run `/sc:sweep` in that same pass and read its report before it acts. `/sc:sweep` adds to that sweep and does not replace it. It is read-only and is itself never a worker.
 - **Orca creates the worktrees.** Feature and child worktrees are created by Orca at its default paths, not with raw `git worktree add` and not under `.dev/worktrees/`.
 - **Outward actions stay with the coordinator.** Every push, PR, merge, comment, install and paid run is done by the coordinator, on `IronbellyOrg/IronClaude` only, never on the SuperClaude upstream. PRs go through `/sc:pr-submit --monitor 3` as section 4 says.
+- **A coordinator reads only its own project's sessions.** WC-19 in `~/.claude/WORKER-CONTRACT.md` has the full rule. Orca's inbox, terminal, worktree and prompt-wait listings cover every project on the host, and so does the worktree discovery behind the `/sc:sweep` report, so the coordinator filters first. In short:
+  - Messages: a coordinator MUST keep only inbox messages whose `run_id` equals the Run it is bound to, and run `worker-list` with `--run <that Run>`.
+  - Terminals, worktrees and prompt-wait rows: a coordinator MUST keep only rows under its project's own worktree folder; the repo id is a second check only, and a row whose project cannot be established MUST be treated as foreign.
+  - A coordinator MUST filter before any screen, transcript or worker read and before any relay, and MUST filter the rows of the `/sc:sweep` report the same way.
+  - A title match such as `issue-` MUST NOT be taken as proof that a session belongs to the project.
+  - A coordinator MUST ignore a foreign session: it MUST NOT monitor it, relay for it, resume it or start it, and MUST NOT relay a foreign worker's question as its own project's.
+  - The only exception is the read-only peer question of WC-18, which reads none of the other project's sessions.
 - **A coordinator asks the peer project's coordinator, read-only, before it asks a human.** WC-18 in `~/.claude/WORKER-CONTRACT.md` has the full rule, the question template and the receiving-side refusal. In short:
   - A coordinator that needs information that lives in another project MUST list sessions (Orca or ListAgents), find the open coordinator session of that project, and MUST ask that coordinator before it asks a human.
   - The question MUST be read-only: it says it is read-only, asks for facts with file:line evidence, and asks the peer to change nothing, open no issue, post nothing, launch nothing and merge nothing.

diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index 0cb435195..4c9d02b29 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -375,6 +375,13 @@ Orca can run IronClaude commands as workers. The rules live in `~/.claude/WORKER
 - **The coordinator runs `/sc:sweep` on every wake, at most once every 5 minutes, beside "The sweep."** WC-16 in `~/.claude/WORKER-CONTRACT.md` has the coordinator run `/sc:sweep` in that same pass and read its report before it acts. `/sc:sweep` adds to that sweep and does not replace it. It is read-only and is itself never a worker.
 - **Orca creates the worktrees.** Feature and child worktrees are created by Orca at its default paths, not with raw `git worktree add` and not under `.dev/worktrees/`.
 - **Outward actions stay with the coordinator.** Every push, PR, merge, comment, install and paid run is done by the coordinator, on `IronbellyOrg/IronClaude` only, never on the SuperClaude upstream. PRs go through `/sc:pr-submit --monitor 3` as section 4 says.
+- **A coordinator reads only its own project's sessions.** WC-19 in `~/.claude/WORKER-CONTRACT.md` has the full rule. Orca's inbox, terminal, worktree and prompt-wait listings cover every project on the host, and so does the worktree discovery behind the `/sc:sweep` report, so the coordinator filters first. In short:
+  - Messages: a coordinator MUST keep only inbox messages whose `run_id` equals the Run it is bound to, and run `worker-list` with `--run <that Run>`.
+  - Terminals, worktrees and prompt-wait rows: a coordinator MUST keep only rows under its project's own worktree folder; the repo id is a second check only, and a row whose project cannot be established MUST be treated as foreign.
+  - A coordinator MUST filter before any screen, transcript or worker read and before any relay, and MUST filter the rows of the `/sc:sweep` report the same way.
+  - A title match such as `issue-` MUST NOT be taken as proof that a session belongs to the project.
+  - A coordinator MUST ignore a foreign session: it MUST NOT monitor it, relay for it, resume it or start it, and MUST NOT relay a foreign worker's question as its own project's.
+  - The only exception is the read-only peer question of WC-18, which reads none of the other project's sessions.
 - **A coordinator asks the peer project's coordinator, read-only, before it asks a human.** WC-18 in `~/.claude/WORKER-CONTRACT.md` has the full rule, the question template and the receiving-side refusal. In short:
   - A coordinator that needs information that lives in another project MUST list sessions (Orca or ListAgents), find the open coordinator session of that project, and MUST ask that coordinator before it asks a human.
   - The question MUST be read-only: it says it is read-only, asks for facts with file:line evidence, and asks the peer to change nothing, open no issue, post nothing, launch nothing and merge nothing.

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
