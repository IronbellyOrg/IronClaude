b6b17201641c14f46fb10aa3dc322d40e56fa09d
Review one task for spec compliance.

Task brief:
## Task 7: Publish a report when only progress changes

Depends on: Task 5

Add `rows[].detail.dimensions.progress` to `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`, so the quiet-tick fingerprint sees it.

Acceptance criteria:
- T7.AC1: Two scans that differ only in one row's progress are not a quiet tick; two identical scans still are.
- T7.AC2: `tests/sweep/test_watch_contract.py` and `tests/sweep/test_quiet_publication.py` pass with that path pinned.

Global constraints:

- Never run the whole test suite locally; CI runs it. Local checks are `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`.
- The classifier (`src/superclaude/cli/sweep/classify.py`) reads no clock and no file: every value arrives in its input.
- The sweep stays read-only: no new Orca verb.
- `quiet` and `live but silent` ask for inspection. They never say stalled.
- `make check-plugin-mirror`, named in the source, does not exist in the Makefile. The pull request says it was not run.
- Never stage anything under `.claude/` or `.dev/issues/`. One pull request into `integration` with `Refs` for issue 1599, not a closing line.

Start sha: b6b17201641c14f46fb10aa3dc322d40e56fa09d
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/contract.py b/src/superclaude/cli/sweep/contract.py
index 1589816f1..c8d7efd5c 100644
--- a/src/superclaude/cli/sweep/contract.py
+++ b/src/superclaude/cli/sweep/contract.py
@@ -61,6 +61,7 @@ WATCH_CONSUMED_FIELDS = (
     "rows[].person_started",
     "rows[].notes",
     "rows[].detail.dimensions.result",
+    "rows[].detail.dimensions.progress",  # a row going quiet must publish a report (issue 1599)
     "sources[].name",
     "sources[].unscanned",
     "ask_coverage.complete",
diff --git a/tests/sweep/test_watch_contract.py b/tests/sweep/test_watch_contract.py
index 3952ba7c5..3508f9c24 100644
--- a/tests/sweep/test_watch_contract.py
+++ b/tests/sweep/test_watch_contract.py
@@ -118,6 +118,7 @@ TYPES = {
         isinstance(v, list) and all(isinstance(n, str) for n in v)
     ),
     "rows[].detail.dimensions.result": _str_or_none,
+    "rows[].detail.dimensions.progress": _str_or_none,
     "sources[].name": lambda v: isinstance(v, str),
     "sources[].unscanned": _str_or_none,
     "ask_coverage.complete": lambda v: isinstance(v, bool),
@@ -172,27 +173,19 @@ def test_a_renamed_lifecycle_path_is_reported_by_the_presence_check(payload):
     assert missing_fields(rename(payload, LIFECYCLE), (LIFECYCLE,)) == [LIFECYCLE]
 
 
-# The change watcher reads ``rows[].detail.dimensions.progress`` too (issue 1599): ``quiet`` is one of the
-# compared fields, so a running worker that goes quiet sends one wake. Like ``lifecycle`` above, the path is
-# not in ``WATCH_CONSUMED_FIELDS`` (``contract.py`` is outside this change), so this file pins it alone. A quiet
-# publication tick still hands the watcher the fresh scan, so the watcher sees a change on that tick too
-# (see ``test_quiet_publication.py::test_on_a_quiet_tick_the_payload_is_this_ticks_scan_and_names_the_newest_pair``).
+# ``rows[].detail.dimensions.progress`` (issue 1599) is in ``WATCH_CONSUMED_FIELDS``, so the tests above
+# cover its presence; this one pins the words the watcher reads.
 PROGRESS = "rows[].detail.dimensions.progress"
 
 
 def test_every_row_carries_a_progress_the_watcher_can_read(payload):
     found = locations(payload, PROGRESS)
 
-    assert missing_fields(payload, (PROGRESS,)) == []
     assert payload["rows"] and len(found) == len(payload["rows"])
     for node, key in found:
         assert node[key] in {"advancing", "quiet", "unknown", None}, node[key]
 
 
-def test_a_renamed_progress_path_is_reported_by_the_presence_check(payload):
-    assert missing_fields(rename(payload, PROGRESS), (PROGRESS,)) == [PROGRESS]
-
-
 def test_the_quiet_list_is_the_watch_list_without_observed_at_or_a_subset_of_it():
     watch = set(contract.WATCH_CONSUMED_FIELDS)
     quiet = set(contract.QUIET_FINGERPRINT_FIELDS)
diff --git a/tests/sweep/test_quiet_publication.py b/tests/sweep/test_quiet_publication.py
index 3f6ca96ce..c6127a95a 100644
--- a/tests/sweep/test_quiet_publication.py
+++ b/tests/sweep/test_quiet_publication.py
@@ -421,3 +421,14 @@ def test_the_fingerprint_does_not_change_its_input():
 )
 def test_a_malformed_scan_is_fingerprinted_without_an_exception(data):
     assert len(contract.fingerprint(data)) == 64
+
+
+def test_scans_that_differ_only_in_one_rows_progress_are_not_a_quiet_tick():
+    def scan(progress):
+        row = {"row_id": "a", "detail": {"dimensions": {"progress": progress}}}
+        return {"window": "6h", "rows": [row]}
+
+    assert contract.fingerprint(scan("advancing")) != contract.fingerprint(
+        scan("quiet")
+    )
+    assert contract.fingerprint(scan("quiet")) == contract.fingerprint(scan("quiet"))

Codegraph context
index_state=error access=none checked_at=2026-12-23T06:43:00Z projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1599 worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor.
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
