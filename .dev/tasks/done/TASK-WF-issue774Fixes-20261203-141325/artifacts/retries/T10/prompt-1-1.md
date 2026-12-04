acafdd9b9b39ca9101321c4c437da9317494492a
Review one task for spec compliance.

Task brief:
## Task 10: Describe the approval as an organization issue field in the issue_pipeline docstrings

Edit the docstrings (no code) at `src/superclaude/cli/issue_pipeline/cli.py:538` and `src/superclaude/cli/issue_pipeline/stage_predicates.py` lines 1, 17 and 25. Explain that the approval is the organization issue field `Approved` and that the label-shaped value is only the internal representation, without describing a new event model. Do not edit line 267 of `cli.py` (obsolete reference in the issue).

Acceptance criteria:
T10.AC1: `git diff` of both files shows only docstring and comment lines changed.
T10.AC2: `uv run pytest tests/issue_pipeline -q` passes.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: acafdd9b9b39ca9101321c4c437da9317494492a
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 21a0ef14f..94816f146 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -537,6 +537,8 @@ def advance_command(
 def _load_stage_inputs(config_path: Path) -> tuple[str, frozenset[int], str]:
     """The approval label, the approver ids and the repo of the watcher's configuration.
 
+    The approval is the organization issue field ``Approved``; the label-shaped value
+    here is only the code's internal representation of it.
     The repo is the config's ``repo`` key, or ``IronbellyOrg/IronClaude`` when it is absent.
     The approver ids are the approvers file minus the config's
     ``approval_excluded_ids``, the same set the watcher uses (``issue_watch/cycle.py``),
diff --git a/src/superclaude/cli/issue_pipeline/stage_predicates.py b/src/superclaude/cli/issue_pipeline/stage_predicates.py
index 551b48db7..f9459faa4 100644
--- a/src/superclaude/cli/issue_pipeline/stage_predicates.py
+++ b/src/superclaude/cli/issue_pipeline/stage_predicates.py
@@ -1,5 +1,8 @@
 """Stage predicates for the plan stage: the approval label and the ``approved`` comment.
 
+The approval is the organization issue field ``Approved``; "the approval label" below is
+the code's internal, label-shaped representation of it.
+
 Pure functions over the evidence types of ``issue_watch.predicates``
 (``LabelEvent``, ``CommentEdit``, ``EditEvidence``) and one projected-comment type
 defined here (``CommentFact``, filled by the jq projection of ``reads.py``).
@@ -14,9 +17,9 @@ Rules, written once:
 * The plan reply is the latest comment by the host login that carries the hidden marker
   ``<!-- sc:stage:plan id=<record-id> plan=<64 hex> -->``. It must be unedited since it
   was posted, and the plan files must still hash to the marker's value.
-* Label channel: applied after the plan reply, still applied, the actor is a ``User`` (not
-  a bot) and is listed in the approvers file (by id); an assignee who is not listed does
-  not approve.
+* Label channel (the approval, as the label-shaped value): applied after the plan reply,
+  still applied, the actor is a ``User`` (not a bot) and is listed in the approvers file
+  (by id); an assignee who is not listed does not approve.
 * Comment channel: the whole comment is ``approved`` or the long form; its author is a
   listed approver (by id) and a ``User``; every other commenter is ignored (the
   repository is public); created after the latest plan reply; never edited; a long form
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
