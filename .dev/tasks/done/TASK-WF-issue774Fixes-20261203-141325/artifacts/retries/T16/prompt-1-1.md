d6c15917a10f4428f82e5fa20975662500cf185c
Review one task for spec compliance.

Task brief:
## Task 16: Add text pins for the new wording

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 11, Task 12, Task 13, Task 14, Task 15

In `tests/skills/test_worker_contract.py`, replace the pin at lines 443-447 (`1 per rolling 60 minutes, 2 per lineage`) with assertions for the new restart rule (five restarts per worker counted across the lineage, no hourly limit, positive Orca proof, sleeping is not dead, a stalled live worker waits for a person, no "rolling 60 minutes"), keep the pins at lines 334 and 449, and add an assertion for the Full Submit sentence beside lines 468-473 and the qualification in HOW-WE-WORK.md (line 463 stays pinned as it is). The byte-identity of the HOW-WE-WORK.md plugin copy is already covered by `tests/commands/test_routing_plugin_parity.py` line 38, so add no new parity test. In `tests/skills/test_issue_protocol.py` or a new file `tests/docs/test_watcher_docs_wording.py`, add assertions that `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md` and `docs/user-guide/commands.md` hold no unqualified watcher-always-None sentence, and that `docs/designs/issue-watcher.md` no longer says "never run live".

Acceptance criteria:
T16.AC1: Each new assertion fails when the old sentence is put back (check by temporarily restoring one old phrase, then reverting it).
T16.AC2: `uv run pytest tests/skills tests/issue_pipeline tests/issue_watch tests/commands -q` passes, then `make test`, `make lint` and `make verify-sync` pass; if the full suite has a failure that was already there on integration, it is named in the final report.
Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: d6c15917a10f4428f82e5fa20975662500cf185c
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index e8a573650..c55ec9878 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -444,12 +444,23 @@ RULE_PHRASES = {
         None,
         [
             "Every sweep; at most 2 costly probes per triggered worker per sweep",
-            "1 per rolling 60 minutes, 2 per lineage",
+            "5 per lineage (the original Task plus every replacement), no hourly limit",
+            "Only with Orca's positive proof that the worker exited",
+            "A sleeping worker is not dead.",
+            "waits for the person (L5); that alone is never proof of death",
             "Nudges, asks, heartbeats, repeated identical reads and context exhaustion are never stall proofs",
             "the same class twice means no plain restart",
             "An L4 restart puts this note in the new Task's brief, after the guard line and before the `Command:` lines",
         ],
     ),
+    "full-submit-go-is-not-the-coordinators": (
+        None,
+        [
+            "except the governed Full Submit agent's own scoped commit, push and pull request (A5 in section 1; never a merge)",
+            "The coordinator cannot reuse that agent's go for its own push or merge, which still need the person's go.",
+            "The two full-submit lines replace those two lines only for the governed Full Submit agent",
+        ],
+    ),
     "liveness-never-on-silence": (
         None,
         [
@@ -1393,6 +1404,10 @@ def test_contract_states_rule(rule):
     _check_rule(_contract(), rule)
 
 
+def test_contract_has_no_hourly_restart_limit():
+    assert "rolling 60 minutes" not in _contract()
+
+
 _OLD_LOCK_SENTENCE = "reports `blocked` with the path."
 _LOCK_NO_MUTATION = "never deletes, moves or edits the lock"
 
NEW FILE (untracked) tests/docs/test_watcher_docs_wording.py:
diff --git a/tests/docs/test_watcher_docs_wording.py b/tests/docs/test_watcher_docs_wording.py
new file mode 100644
index 000000000..b5539ebfe
--- /dev/null
+++ b/tests/docs/test_watcher_docs_wording.py
@@ -0,0 +1,32 @@
+"""Pin the watcher wording of issue 774: no stale "watcher always passes none", no "never run live",
+and the Full Submit exception in HOW-WE-WORK.md (its plugin copy is pinned by test_routing_plugin_parity)."""
+
+from pathlib import Path
+
+import pytest
+
+_REPO = Path(__file__).resolve().parents[2]
+_WATCHER_NONE_DOCS = [
+    "docs/designs/sc-issue-claim-pipeline-flag.md",
+    "docs/designs/sc-issue-command.md",
+    "docs/user-guide/commands.md",
+]
+
+
+def _text(rel: str) -> str:
+    return (_REPO / rel).read_text(encoding="utf-8")
+
+
+@pytest.mark.parametrize("rel", _WATCHER_NONE_DOCS)
+def test_no_unqualified_watcher_always_none(rel):
+    assert "watcher always passes `--pipeline none`" not in _text(rel)
+
+
+def test_watcher_design_no_longer_says_never_run_live():
+    assert "never run live" not in _text("docs/designs/issue-watcher.md")
+
+
+def test_how_we_work_qualifies_outward_actions_with_full_submit():
+    text = _text("src/superclaude/core/HOW-WE-WORK.md")
+    assert "The one exception is the governed Full Submit agent's own scoped commit, push and pull request" in text
+    assert "the coordinator cannot reuse that go for its own push or merge" in text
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
