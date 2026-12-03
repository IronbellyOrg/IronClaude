46fe74e7a7eeb7fbfd8009ee2f48c743272793a4
Review one task for spec compliance.

Task brief:
## Task 9: Amend the watcher-None statements in sc-issue-command.md and commands.md

Edit `docs/designs/sc-issue-command.md` lines 66 and 68, and `docs/user-guide/commands.md` line 330, in the same way as Task 8. Do not change line 44 of the issue-command design (the shared Full description, delivered by PR 1130).

Acceptance criteria:
T9.AC1: Lines 66 and 68 of `docs/designs/sc-issue-command.md` and line 330 of `docs/user-guide/commands.md` no longer say the watcher always uses None.
T9.AC2: Line 44 of `docs/designs/sc-issue-command.md` is unchanged.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: 46fe74e7a7eeb7fbfd8009ee2f48c743272793a4
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/docs/designs/sc-issue-command.md b/docs/designs/sc-issue-command.md
index f6da98543..f62edcc59 100644
--- a/docs/designs/sc-issue-command.md
+++ b/docs/designs/sc-issue-command.md
@@ -63,9 +63,9 @@ Every row is binding. "Owner" is the issue author's comments of 2026-10-30; "Com
 
 > **Amended 2026-11-07:** `--claim` also takes `--pipeline worktree|full|none` (default `worktree`) and `--submit`; their STOP rules (`E-CLAIM-ONLY-FLAG`, `E-SUBMIT-NEEDS-FULL`) follow the existing ones. See `docs/designs/sc-issue-claim-pipeline-flag.md` section 4.
 
-> **Amended 2026-11-18:** the `--pipeline` default is `full` when a person types the command (not `worktree`); the issue watcher always passes `--pipeline none`. A `--submit` with no `--pipeline` still stops with `E-SUBMIT-NEEDS-FULL`.
+> **Amended 2026-11-18:** the `--pipeline` default is `full` when a person types the command (not `worktree`); the issue watcher then passed `--pipeline none` (dated 2026-11-18; it now passes the Pipeline value of the issue with its `--stage`, see B17 above). A `--submit` with no `--pipeline` still stops with `E-SUBMIT-NEEDS-FULL`.
 
-> **Amended 2026-11-18 (second):** with no `--pipeline` the level is picked from the issue: a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`. An explicit `--pipeline` always wins, and the issue watcher always passes `--pipeline none`. The rule lives in `refs/claim.md` Wave 5 of the skill.
+> **Amended 2026-11-18 (second):** with no `--pipeline` the level is picked from the issue: a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`. An explicit `--pipeline` always wins, and the issue watcher then passed `--pipeline none` (dated 2026-11-18; it now passes the Pipeline value of the issue with its `--stage`, see B17 above). The rule lives in `refs/claim.md` Wave 5 of the skill.
 
 ```text
 /sc:issue --claim <number|url>
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 88d6723fd..e731fcf37 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -327,7 +327,7 @@ When codegraph, the index or its lookup tools are not usable, it falls back to G
 | `--pipeline worktree\|full\|none` | claim | `full` or `worktree`, picked from the issue | How far the coordinator-started agent goes (see the levels below); omitted means the level is picked from the issue: a bug or a simple or medium feature of 16 hours or less gets `full`, a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree`; `worktree` and `full` create the worktree and write a handoff, and the coordinator starts the agent in it; `none` creates no worktree and launches no agent |
 | `--submit` | claim | off | Only with `--pipeline full`: the agent also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`. Takes no value |
 
-`--depth`, `--mode` and `--type` work with `--create` only; `--pipeline` and `--submit` work with `--claim` only (`E-CLAIM-ONLY-FLAG`), and `--submit` with `--pipeline worktree`, with `--pipeline none` or with no `--pipeline` stops with `E-SUBMIT-NEEDS-FULL` (write `--pipeline full --submit`). An explicit `--pipeline` always wins over the picked level. The issue watcher never relies on the default: it always passes `--pipeline none`. There is no repository option: the repository is always `origin`.
+`--depth`, `--mode` and `--type` work with `--create` only; `--pipeline` and `--submit` work with `--claim` only (`E-CLAIM-ONLY-FLAG`), and `--submit` with `--pipeline worktree`, with `--pipeline none` or with no `--pipeline` stops with `E-SUBMIT-NEEDS-FULL` (write `--pipeline full --submit`). An explicit `--pipeline` always wins over the picked level. The issue watcher never relies on the default: it passes the Pipeline value of the issue as `--pipeline <level>`, with a `--stage` unless the issue is in Ready (`none` is one level among them). There is no repository option: the repository is always `origin`.
 
 **Claim levels (`--pipeline`):**
 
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
