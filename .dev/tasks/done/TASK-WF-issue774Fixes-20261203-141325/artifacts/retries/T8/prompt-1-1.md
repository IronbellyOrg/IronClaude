978cdf0d64c20cb763cd69d61897b73c11bbcd62
Review one task for spec compliance.

Task brief:
## Task 8: Amend the unconditional None statements in sc-issue-claim-pipeline-flag.md

Edit `docs/designs/sc-issue-claim-pipeline-flag.md` at lines 21, 43, 45, 66, 78 and 87 (line 162 is covered by Task 15): each unconditional claim that the watcher always passes None becomes the conditional rule (the watcher selects the Pipeline and the Status; Ready carries no stage), or is dated as the earlier design. Keep the conditional None rules.

Acceptance criteria:
T8.AC1: `grep -n -i "always none\|always passes .--pipeline none\|only none" docs/designs/sc-issue-claim-pipeline-flag.md` finds no unqualified current statement.
T8.AC2: The text agrees with `src/superclaude/cli/issue_watch/launch.py:176-210`.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: 978cdf0d64c20cb763cd69d61897b73c11bbcd62
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/docs/designs/sc-issue-claim-pipeline-flag.md b/docs/designs/sc-issue-claim-pipeline-flag.md
index 153811275..e4f78d6a0 100644
--- a/docs/designs/sc-issue-claim-pipeline-flag.md
+++ b/docs/designs/sc-issue-claim-pipeline-flag.md
@@ -18,7 +18,7 @@ Today `/sc:issue --claim` assigns the issue, checks its accuracy, writes `next-s
 
 | Level | Flag | What happens after the claim's Waves 0-6 | Agent stops at |
 |---|---|---|---|
-| `worktree` (default) | `--pipeline worktree` or nothing | An Orca worktree `issue-<N>` is created (or reused) and a Claude Code agent is launched in it. It runs `next-steps.md` up to the plan boundary. | An approved plan: it prints the plan path and "Waiting for approval" until a human approves. Amended 2026-11-18: `worktree` is no longer the default; a person who types the command with no `--pipeline` gets `full`, and the issue watcher always passes `--pipeline none`. Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher always passes `--pipeline none`) |
+| `worktree` (default) | `--pipeline worktree` or nothing | An Orca worktree `issue-<N>` is created (or reused) and a Claude Code agent is launched in it. It runs `next-steps.md` up to the plan boundary. | An approved plan: it prints the plan path and "Waiting for approval" until a human approves. Amended 2026-11-18: `worktree` is no longer the default; a person who types the command with no `--pipeline` gets `full`, and the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue). Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue)) |
 | `full` | `--pipeline full` | Same, but the agent runs every step including `/sc:implement` or `/task`. | Finished implementation, unstaged, uncommitted, unpushed |
 | `full` + `--submit` | `--pipeline full --submit` | Same, then the agent commits, pushes a feature branch to `origin` and runs `/sc:pr-submit --monitor 3`. | A pushed branch with an open PR on the fork |
 | `none` | `--pipeline none` | The claim ends after the comments (amended 2026-11-08): no worktree is created, no agent is launched. | The claim itself runs nothing. Without a coordinator, the user runs `next-steps.md` from the main checkout's `.dev/issues/<N>/`. With a coordinator that owns the issue (amended 2026-11-17), the coordinator creates the worktree with `orca_worktree.py worktree` and starts a worker in it with `worker-start`; see the "Coordinator handoff for `--pipeline none`" paragraph of `src/superclaude/commands/issue.md` |
@@ -40,9 +40,9 @@ No level merges anything. Humans only review and merge; nobody opens a PR by han
 | # | Decision | Source |
 |---|---|---|
 | P1 | Orca is a dependency. No code, warning, option or document text exists only for a project without Orca. | Owner, AD 1.2 |
-| P2 | One flag, `--pipeline worktree\|full\|none`, default `worktree`. The `--worktree` flag of MR does not exist. Amended 2026-11-18: the default is `full` when a person types the command, and the issue watcher always passes `--pipeline none`. Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher always passes `--pipeline none`). | Owner, AD 1.6; owner, 2026-11-18 |
+| P2 | One flag, `--pipeline worktree\|full\|none`, default `worktree`. The `--worktree` flag of MR does not exist. Amended 2026-11-18: the default is `full` when a person types the command, and the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue). Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue)). | Owner, AD 1.6; owner, 2026-11-18 |
 | P3 | `--submit` is a second flag, valid with `--pipeline full` only. It turns on commit, push of a feature branch and `/sc:pr-submit --monitor 3`. It never merges. | Owner, AD 1.4 |
-| P4 | The default stop is an approved plan. `full` adds implementation. `none` launches no agent. Amended 2026-11-08: `none` also creates no worktree, because every worktree gets an agent. Amended 2026-11-18 (second): the default stop is no longer always an approved plan; with no `--pipeline` the level is picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`, which stops at an approved plan; an explicit `--pipeline` always wins; the issue watcher always passes `--pipeline none`). | Owner, AD 1.3; owner, 2026-11-08 |
+| P4 | The default stop is an approved plan. `full` adds implementation. `none` launches no agent. Amended 2026-11-08: `none` also creates no worktree, because every worktree gets an agent. Amended 2026-11-18 (second): the default stop is no longer always an approved plan; with no `--pipeline` the level is picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`, which stops at an approved plan; an explicit `--pipeline` always wins; the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue)). | Owner, AD 1.3; owner, 2026-11-08 |
 | P5 | The launched agent is Claude Code behind the ccsession shim, always. | Owner, AD 1.5 |
 | P6 | **B2 is rewritten (new text below).** B16 (worktree after `next-steps.md`), B17 (launch levels) and B18 (`--submit`) are new design decisions in `docs/designs/sc-issue-command.md`. | Owner, AD 1.1 and 3 |
 | P7 | The agent is started with `orca agent launch --agent claude --surface terminal`, a Claude CLI session. Never a plain terminal, and never `--surface chat` (a chat is not behind the shim). | #412 (merged), AD FR-22 |
@@ -63,7 +63,7 @@ No level merges anything. Humans only review and merge; nobody opens a PR by han
 | Create JSON shape | MR R2 UNVERIFIED | AD observed `result.worktree.{id, path, branch, ...}`. FR-20 (path from a row-id difference) stays; the field is not relied on. | The set difference works with an opaque create result. |
 | `worktree_warning` holds one code | MR open item | The code that set the status wins; any other goes in `detail`. Launch codes use their own field `launch_warning`. | Two independent steps can each warn. |
 | Statuses | MR: `created \| reused \| skipped \| failed` | `created \| reused \| failed` | AD 4.2 and 4.4: `skipped` existed only for a missing `orca`. |
-| Unflagged claim | MR FR-3: byte-identical to today | Dropped. An unflagged claim is `--pipeline worktree`. Amended 2026-11-18: an unflagged claim typed by a person is now `--pipeline full`; the issue watcher always passes `--pipeline none`. Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher always passes `--pipeline none`). | AD 4.3. |
+| Unflagged claim | MR FR-3: byte-identical to today | Dropped. An unflagged claim is `--pipeline worktree`. Amended 2026-11-18: an unflagged claim typed by a person is now `--pipeline full`; the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue). Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue)). | AD 4.3. |
 | `--worktree` with `--create` | MR FR-2 | `--pipeline` or `--submit` with `--create`: STOP `E-CLAIM-ONLY-FLAG`. | AD section 2. |
 
 ## 4. Command interface
@@ -75,7 +75,7 @@ No level merges anything. Humans only review and merge; nobody opens a PR by han
 
 | Flag | Mode | Default | Values | Meaning |
 |---|---|---|---|---|
-| `--pipeline` | claim | `worktree` | `worktree`, `full`, `none` | How far the launched agent goes (section 1). `worktree` and `full` create the worktree and launch an agent; `none` creates no worktree and launches no agent. Amended 2026-11-18: the default is now `full` for a person; the issue watcher always passes `--pipeline none`. Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher always passes `--pipeline none`) |
+| `--pipeline` | claim | `worktree` | `worktree`, `full`, `none` | How far the launched agent goes (section 1). `worktree` and `full` create the worktree and launch an agent; `none` creates no worktree and launches no agent. Amended 2026-11-18: the default is now `full` for a person; the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue). Amended 2026-11-18 (second): the default is now picked from the issue (a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; an explicit `--pipeline` always wins; the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue)) |
 | `--submit` | claim | off | no value | With `--pipeline full` only: after implementation the agent commits, pushes the feature branch to `origin` and runs `/sc:pr-submit --monitor 3`. Never merges |
 
 STOP rules added to the command file, checked in this order after the existing ones (before Activation, no external call):
@@ -84,7 +84,7 @@ STOP rules added to the command file, checked in this order after the existing o
 2. A `--pipeline` value that is not one of the three: STOP, list `worktree`, `full`, `none`. `--pipeline` with no value: the same STOP.
 3. `--submit` with a value, or with `--pipeline worktree` or `--pipeline none` or no `--pipeline`: STOP `E-SUBMIT-NEEDS-FULL` ("--submit needs --pipeline full").
 
-Examples: `/sc:issue --claim 302` (worktree level; amended 2026-11-18: now the `full` level when a person types it, and the issue watcher always passes `--pipeline none`; amended 2026-11-18 (second): the level is now picked from the issue, `full` for a bug or a simple or medium feature of 16 hours or less and `worktree` otherwise), `/sc:issue --claim 302 --pipeline none`, `/sc:issue --claim 302 --pipeline full`, `/sc:issue --claim 302 --pipeline full --submit`.
+Examples: `/sc:issue --claim 302` (worktree level; amended 2026-11-18: now the `full` level when a person types it, and the issue watcher passed `--pipeline none` (dated 2026-11-18; it now selects the Pipeline level per issue); amended 2026-11-18 (second): the level is now picked from the issue, `full` for a bug or a simple or medium feature of 16 hours or less and `worktree` otherwise), `/sc:issue --claim 302 --pipeline none`, `/sc:issue --claim 302 --pipeline full`, `/sc:issue --claim 302 --pipeline full --submit`.
 
 `commands/issue.md` gets `version: "1.1.0"` (8 of 47 commands carry one; the claim behaviour changes for every user). `argument-hint`, Usage, Options table, Examples, Outputs, Boundaries and the claim paragraph are updated. Boundaries, Will Not: replace "Run any next-step command" with "Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself (the launched agent may, at the level the user chose)", and add "Pass an Orca link flag" and "Merge anything". `SKILL.md` Will / Will Not mirror this.
 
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
