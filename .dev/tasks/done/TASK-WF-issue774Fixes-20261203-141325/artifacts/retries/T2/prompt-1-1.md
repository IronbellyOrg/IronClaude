45da51b7aa4858b9b443dd21bcd4b8e04c8fb97e
Review one task for spec compliance.

Task brief:
## Task 2: Qualify the coordinator sentence at line 77 and add the Full Submit sentence beside the brief variants

Depends on: Task 1

Edit `src/superclaude/core/WORKER-CONTRACT.md` in two places. First, the coordinator sentence at line 77 ("performs every outward action"): qualify it with the governed Full Submit exception of lines 23-24 and 300-301 (that agent may run its own scoped commit, push and pull request, never a merge, and the coordinator cannot reuse that go for its own push or merge, which still need the person's go). Second, add one prose sentence directly after the code block that shows the full-submit brief lines (lines 468-473), in a sentence that does not start with the words "Outward actions": the default brief line at line 463 applies to an ordinary worker, the two full-submit lines replace it only for the governed Full Submit agent, and the coordinator cannot reuse that agent's go. Do not edit line 463 itself, because `tests/issue_pipeline/test_brief.py` (lines 388-408) requires it to equal `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:26` and `src/superclaude/cli/issue_pipeline/brief.py` (lines 121-127) uses it as the key it swaps at level full-submit. Do not touch lines 23-24 and 300-301.

Acceptance criteria:
T2.AC1: Line 77 no longer claims without qualification that the coordinator performs every outward action, and points to the Full Submit exception.
T2.AC2: The new sentence beside lines 468-473 states the ordinary-worker versus Full Submit distinction and does not begin with "Outward actions".
T2.AC3: Line 463 (`Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.`) and lines 23-24 and 300-301 are byte-for-byte unchanged.
T2.AC4: `uv run pytest tests/issue_pipeline/test_brief.py -q` passes.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: 45da51b7aa4858b9b443dd21bcd4b8e04c8fb97e
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 992ba7a4f..6fad84240 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -74,7 +74,7 @@ These bind the top-level session that received the dispatch preamble. This secti
 
 ## 4. Coordinator rules
 
-These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it. It plans, creates Tasks, starts workers, reads their reports and performs every outward action.
+These bind the coordinator: an Orca coordinator session, whether a person opened it or a script started it. It plans, creates Tasks, starts workers, reads their reports and performs every outward action, except the governed Full Submit agent's own scoped commit, push and pull request (A5 in section 1; never a merge). The coordinator cannot reuse that agent's go for its own push or merge, which still need the person's go.
 
 ### WC-6. Every retry is a new Task
 
@@ -472,6 +472,8 @@ Local commit: authorized only for the submit steps of the launch prompt, after i
 Outward actions: only the push of your own feature branch and the pull request through /sc:pr-submit --monitor 3 that the launch prompt names, including that run's own review replies, thread resolutions, re-trigger comments and clean-review summary comment; the coordinator performs every other push, merge, comment, install and paid run.
 ```
 
+The default brief above (its `Local commit:` and `Outward actions:` lines) applies to an ordinary worker. The two full-submit lines replace those two lines only for the governed Full Submit agent, and the coordinator cannot reuse that agent's go for its own push or merge.
+
 Slot rules:
 
 - `On a blocked gate:` is `report blocked` (the default) or `ask the coordinator` (WC-3).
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
