1a6386f63db6ba4eab6dfd77cf23533b7433e055
Review one task for spec compliance.

Task brief: Task 6 of the plan. Its text and acceptance criteria (AC ids T6.AC1, T6.AC2, ... in source order, one per bullet under "Acceptance criteria:") follow.
## Task 6: Add the cleaned row state and the guard to src/superclaude/cli/coord_watch/observation.py

Depends on: Task 5

In `src/superclaude/cli/coord_watch/observation.py`: add `cleaned: bool = False` to `Row` after `unread` (not in `fields()` or `FINGERPRINT_FIELDS`); make `_unread_rows` return both the unread set and the cleaned set, where a row is cleaned only when it is settled, its dispatch is in `gone_only` (the removed-worktree exemption applied) and nothing else keeps it unread; the exit-note-only exemption never sets `cleaned`; make `observe` build each `Row` with `cleaned=row_id in cleaned` and keep `complete=not unread and not gap`; make `diff_fields(record, row)` return `[]` when `row.cleaned and record.get("class") == "finished"`, before building `now`. Add a comment that this mirrors how an unread row is skipped in `changes.detect` but pops the pending candidate instead of freezing it, and that `changes.py` is deliberately not edited.

Acceptance criteria:
- `uv run pytest tests/coord_watch tests/sweep/test_watch_contract.py tests/sweep/test_classify.py tests/sweep/test_probes_allowlist.py tests/sweep/test_report.py tests/sweep/test_relay_contract.py tests/asks tests/sweep/test_quiet_publication.py tests/engine/test_quiet_tick.py` passes.
- `diff_fields` still has the single production caller `detect` in `src/superclaude/cli/coord_watch/changes.py` (line 305) and `changes.py` is unchanged in the diff.
- `uv run ruff check` and `uv run ruff format --check` report no finding for the changed files, and `make lint` passes.

Global constraints: the plan Constraints section follows.
## Constraints

- Edit only the files named in the tasks: `src/superclaude/cli/coord_watch/observation.py`, `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_watch_contract.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/cli/sweep/probes.py`, `classify.py`, `contract.py`, `models.py`, `src/superclaude/cli/coord_watch/changes.py`, `pending.py`, `module.py` or any documentation file in this change; the issue says to stop and ask first if another file is needed.
- Every exemption compares by exact equality: the lifecycle value `"settled"`, the note strings `NOTE_EXITED_UNREADABLE` and `NOTE_CONTRACT_UNREADABLE`, and the reason text `worktree removed: contract gone`. No prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only. Exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed (MF-2).
- Do not change the rule for a transcript or `claude project` source, a worker-list source, a cut worker-show, `outside root`, `kept copy refused: ...`, or any other note; do not touch `ASK_SOURCE_PREFIXES`.
- Reading the Git state of a large worktree (the 8 MiB `check-attr` output limit in `probes.py`) is deferred: an unscanned `git status` source already does not block seeding, and the deferral is recorded in the pull request, not fixed here.
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The reduced live payload `./artifacts/live-payload-reduced.json`, the replay script `./artifacts/replay_tick.py` and the unfixed-code witness `./artifacts/hc1-negative-witness-unfixed.txt` already exist there.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include every file listed in these tasks.

Start sha: 1a6386f63db6ba4eab6dfd77cf23533b7433e055

Diff against the start snapshot: output of `git diff 1a6386f63db6ba4eab6dfd77cf23533b7433e055 -- src/superclaude/cli/coord_watch/observation.py` follows, then the full contents of any untracked file in the touched set, then the Codegraph context block.
diff --git a/src/superclaude/cli/coord_watch/observation.py b/src/superclaude/cli/coord_watch/observation.py
index 1233b222c..e0feeb352 100644
--- a/src/superclaude/cli/coord_watch/observation.py
+++ b/src/superclaude/cli/coord_watch/observation.py
@@ -85,6 +85,9 @@ class Row:
     result: str | None
     notes: tuple[str, ...]
     unread: bool
+    # The removed-worktree exemption of ``_unread_rows`` applied to this row and nothing else keeps it
+    # unread (issue 1443). Not in ``fields()`` or the fingerprint, so a stored record never holds it.
+    cleaned: bool = False
 
     @property
     def terminal_ask(self) -> bool:
@@ -185,8 +188,11 @@ def _unscanned(sources: list[dict[str, Any]]) -> list[tuple[str, str]]:
 
 def _unread_rows(
     rows: list[dict[str, Any]], unscanned: list[tuple[str, str]]
-) -> set[str]:
-    """The ids of rows the sweep did not read completely (section 6.3).
+) -> tuple[set[str], set[str]]:
+    """The ids of rows the sweep did not read completely (section 6.3), and the ids of ``cleaned`` rows.
+
+    A cleaned row is a settled row whose dispatch has only the removed-worktree reason and that nothing
+    else keeps unread; the change detector treats it as the worktree going away, not as a change.
 
     Issue 1443: a row whose lifecycle is exactly ``"settled"`` is read although it carries the exit note
     (``NOTE_EXITED_UNREADABLE``: the sweep puts it on every exited row), and although its contract note
@@ -196,6 +202,7 @@ def _unread_rows(
     (``outside root``, ``kept copy refused: ...``, a mixed set) stays unread.
     """
     unread: set[str] = set()
+    cleaned: set[str] = set()
     transcript_gap = any(name.startswith("transcript ") for name, _ in unscanned)
     cut_shows = {
         name.removeprefix("orca worker-show ")
@@ -228,7 +235,9 @@ def _unread_rows(
             unread.add(row_id)
         elif row_id.startswith("transcript:") and transcript_gap:
             unread.add(row_id)  # coarse on purpose: it errs towards unread
-    return unread
+        elif gone:
+            cleaned.add(row_id)
+    return unread, cleaned
 
 
 def observe(
@@ -278,7 +287,7 @@ def observe(
         return _unusable("runs")
 
     unscanned = _unscanned(sources)
-    unread = _unread_rows(rows, unscanned)
+    unread, cleaned = _unread_rows(rows, unscanned)
     # Positive proof that a row that is absent is really gone: nothing is unread, the Run-level
     # worker list was read in full and no transcript source was left unscanned.
     gap = any(
@@ -300,6 +309,7 @@ def observe(
                 result=r["result"],
                 notes=tuple(r["notes"]),
                 unread=r["row_id"] in unread,
+                cleaned=r["row_id"] in cleaned,
             )
             for r in rows
         },
@@ -311,7 +321,16 @@ def observe(
 
 
 def diff_fields(record: dict[str, Any], row: Row) -> list[str]:
-    """The fingerprint fields where ``row`` differs from a stored ``record``."""
+    """The fingerprint fields where ``row`` differs from a stored ``record``.
+
+    A ``cleaned`` row (issue 1443) against a baseline of ``finished`` differs in nothing: the worker's
+    worktree was removed, which turns it into "could not determine", and that is not a change of the
+    worker. ``changes.detect`` takes the empty answer as "no difference", so it drops a pending candidate,
+    where an unread row is skipped and keeps its candidate frozen; ``changes.py`` is deliberately not
+    edited. A baseline of anything else (a worker that was still ``working``) does change and is reported.
+    """
+    if row.cleaned and record.get("class") == "finished":
+        return []
     now = row.fields()
     return [name for name in FINGERPRINT_FIELDS if record.get(name) != now[name]]
 

Codegraph context
index_state: fresh
checked_at: 2026-12-18T00:33:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1443
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b):
- `_unread_rows` (src/superclaude/cli/coord_watch/observation.py): its return type changes from one set to a tuple of two sets; its one caller is `observe` in the same file (codegraph_callers: 1 found), which this diff updates to unpack the tuple. No test calls `_unread_rows` directly (Grep over tests).
- `Row`: gains `cleaned: bool = False` with a default, so every keyword-built `Row(...)` stays valid; the only builder under src is `observe`; tests/coord_watch/test_changes.py and tests/coord_watch/test_pending.py build `Row` by keyword without it and are not edited (they pass: see the saved log of this task).
- `diff_fields`: one production caller, `detect` in src/superclaude/cli/coord_watch/changes.py:305 (grep `diff_fields(` under src: 1 hit), not edited; `git diff` shows no change to changes.py, pending.py, module.py or anything under src/superclaude/cli/sweep. `detect` treats an empty list as "no difference" (changes.py:306-308).
- The full test list of the Task 6 acceptance ran green after the change: 1484 passed (saved at .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-002809/artifacts/t6-test.log, not a retry folder; you may read it), ruff and `make lint` pass (t6-lint.log, t6-make-lint.log in the same folder).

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
