201aadea2fbd95532f9a853bf769f133b9401a43
Review one task for spec compliance.

Task brief: ## Task 1: Write the scope decision record (brainstorm step)

Write `./artifacts/scope-decision.md`. It compares three options for the fix, chooses one, and fixes the wording that Tasks 3 to 7 reuse.

Options to compare: wording only in the contract and guide (the issue's assumption); wording plus a project filter in the sweep CLI; wording plus a recorded Coder launch-prompt requirement. Chosen: wording in the contract and guide plus the recorded Coder requirement, with the sweep CLI isolation named as a separate follow-up for the owner (state why: the CLI's host-wide discovery in `src/superclaude/cli/sweep/probes.py` is real, but changing it is a different subsystem and a larger effort than the 8 hours this issue covers).

The record defines "own project" per listing: for inbox messages the Run the coordinator is bound to (`run_id` equals the output of `orca orchestration run-current`); for terminals, worktrees and prompt-wait rows the project's own worktree folder, or the project's repo id when that is reliable (Task 2 settles which). A row whose project cannot be established is treated as foreign. The record also fixes the clause list that the rule in the contract must hold, one clause per line: own-project-only reading; message filter by own Run; terminal, worktree and prompt-wait filter by own project; filter before any screen, transcript or worker read and before any relay; the `/sc:sweep` report is filtered the same way because its discovery is host-wide; a title match such as `issue-` never establishes a project; a foreign session is ignored and never monitored, relayed for, resumed or started; the only exception is the read-only peer question of WC-18; a foreign worker's question is never relayed as the coordinator's own project's.

Acceptance criteria:
- `./artifacts/scope-decision.md` exists, holds the three-option comparison with the chosen option and the reason, and lists the clause list above verbatim as the single source for later tasks.
- The record states the two corrections from the accuracy check (sweep CLI not checkout-scoped; PR 1087 unrelated) and cites `src/superclaude/cli/sweep/probes.py` and `src/superclaude/core/WORKER-CONTRACT.md` by path.
- The record names the sweep CLI isolation as an owner decision and does not change any file under `src/superclaude/cli/`.

AC ids, in the order of the Acceptance criteria bullets: T1.AC1, T1.AC2, T1.AC3
Global constraints: ## Constraints

- Wording and tests only. The sweep CLI (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/commands.py`) and `tests/sweep/test_readonly.py` stay unchanged. The accuracy check showed that the sweep CLI is not limited to the checkout it is given (it reads every worktree that the host-wide `worktree ps` lists), so no sentence written by this plan calls the sweep checkout-scoped. Project isolation inside the CLI is a follow-up the owner decides; if the owner includes it, effort and subsystem scope are reassessed first.
- PR 1087 (command frontmatter fix) is unrelated and is cited nowhere.
- The Coder launch prompt (`/usr/local/bin/coordinator-ensure`, Coder issue 516) is outside this repository: it is read as evidence and never edited, and this plan makes no Coder change.
- Edit `src/superclaude/` first, then run `make sync-dev`; never stage anything under `.claude/`. Do not pass Orca link flags (`--issue`, `--pr`) to any command.
- Use installed paths (`~/.claude/WORKER-CONTRACT.md`) inside primitives, never `src/superclaude/...`. The contract was read from `origin/integration`; the checkout has no diff against it (both at 94e9ca1a98d20e246655e4d9730222e899ec665b).
- The new rule text uses MUST and never the word "may", as WC-18 does.
Start sha: 201aadea2fbd95532f9a853bf769f133b9401a43
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/scope-decision.md b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/scope-decision.md
new file mode 100644
index 000000000..8f443ef37
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/scope-decision.md
@@ -0,0 +1,47 @@
+# Scope decision record for issue 1094 (Task 1)
+
+Source: `./source.md`. This record fixes the option, the meaning of "own project" and the clause list that Tasks 3 to 7 reuse.
+
+## The three options
+
+| Option | What changes | Effort | Weakness |
+|---|---|---|---|
+| A. Wording only | Add a project-scope rule to `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/core/HOW-WE-WORK.md`, pinned by tests | about 8 hours (the issue's estimate) | A coordinator that ignores the wording still sees foreign rows; nothing enforces it |
+| B. Wording plus a project filter in the sweep CLI | A also changes `src/superclaude/cli/sweep/probes.py` (`_worktree_paths`, `collect`) and `tests/sweep/test_readonly.py` | clearly more than 16 hours, another subsystem, needs two-project fixtures | `/sc:sweep` is a different subsystem from the instructions this issue covers; the summary says to reassess effort and scope rather than expand silently |
+| C. Wording plus a recorded Coder launch-prompt requirement | A, plus a note of what the Coder-owned standing prompt must say (Task 7) | A plus a small note | The Coder change is made elsewhere and is not verified here |
+
+**Chosen: C** (which includes A). The sweep CLI isolation of B is named as a separate follow-up and is **an owner decision**, not made here: no file under `src/superclaude/cli/` changes in this work.
+
+Why the CLI stays out: `src/superclaude/cli/sweep/probes.py` builds its path list in `_worktree_paths` from the checkout root plus every canonical path that the host-wide `orca worktree ps --json` call returns (called from `collect`), then reads those worktrees and their transcripts. Run-specific `worker-list` reads are scoped, but filesystem discovery is not, so the sweep is not limited to the checkout it is given. Because that is true, the contract wording must also tell a coordinator to ignore other-project rows in a `/sc:sweep` report.
+
+## Corrections from the accuracy check (followed, not the issue text)
+
+- The sweep CLI is **not** checkout-scoped (above). Nothing written for this issue calls it checkout-scoped or says `--root` filters by project.
+- Pull request 1087 (command frontmatter fix) is unrelated to project scope and is cited nowhere.
+
+## "Own project" per listing
+
+Provisional until Task 2 records the live fields in `./artifacts/live-listing-fields.md`; Task 3 uses what Task 2 settles.
+
+- Inbox messages: the Run the coordinator is bound to. A message is kept only when its `run_id` equals the output of `orca orchestration run-current`.
+- Terminals, worktrees and prompt-wait rows (`orca terminal list`, `orca worktree ps`, `orca worktree ps --agent-wait`): the project's own worktree folder (primary), with the repo id only as a second check. A row whose project cannot be established is treated as foreign.
+- `orca orchestration worker-list`: always with `--run <the bound Run>`.
+- A `/sc:sweep` report: its rows are filtered the same way; rows of another project are ignored.
+
+## Clause list (single source for Tasks 3 to 7)
+
+One clause per line. Task 3 writes each in MUST wording; Tasks 5 and 6 pin each.
+
+- own-project-only: a coordinator reads only its own project's sessions.
+- inbox-own-run: it keeps only inbox messages whose `run_id` equals the Run it is bound to and never reads, relays or acts on any other message.
+- listings-own-project: it keeps only terminal, worktree and prompt-wait rows of its own project (worktree folder, repo id as second check) and a row whose project cannot be established is treated as foreign.
+- filter-before-read: it filters before any screen, transcript or worker read and before any relay.
+- sweep-report-filtered: the `/sc:sweep` report is filtered the same way, because its discovery is host-wide.
+- title-not-identity: a title match such as `issue-` never establishes a project.
+- foreign-ignored: a foreign session is ignored and never monitored, relayed for, resumed or started.
+- wc18-only-exception: the only exception is the read-only peer question of WC-18.
+- no-foreign-relay: a foreign worker's question is never relayed as the coordinator's own project's.
+
+## Open for the owner
+
+Whether to add project isolation to the sweep CLI (option B) as its own issue. Not decided here.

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
