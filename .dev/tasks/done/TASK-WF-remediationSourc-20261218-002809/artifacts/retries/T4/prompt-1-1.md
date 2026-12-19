63caffe406e47ca978fa9fb76c3354c74466b702
Review one task for spec compliance.

Task brief: Task 4 of the plan. Its text and acceptance criteria (AC ids T4.AC1, T4.AC2, ... in source order, one per bullet under "Acceptance criteria:") follow.
## Task 4: Narrow the unread rule for settled rows in src/superclaude/cli/coord_watch/observation.py

Depends on: Task 1, Task 2, Task 3

In `src/superclaude/cli/coord_watch/observation.py`:

- Add the module constant `WORKTREE_GONE_REASON = "worktree removed: contract gone"` with a comment that it must equal `probes.WORKTREE_GONE_REASON` (the test of Task 1 pins this) and that `observation.py` does not import `probes`.
- In `_parse_row`, add `"lifecycle": dims.get("lifecycle")` to the returned field dict (use `None` when `dims` is not a dict); do not add it to the validity clause `ok`, to `Row.fields()` or to `FINGERPRINT_FIELDS`, so an absent or non-string value never makes the payload unusable.
- In `_unread_rows`, build `reasons`, a mapping from dispatch id to the set of unscanned texts of its `contract <dispatch>` sources, and `gone_only`, the dispatches whose set equals `{WORKTREE_GONE_REASON}`. For each row compute `settled = row.get("lifecycle") == "settled"`. Collect the trigger notes `[n for n in row["notes"] if n.startswith(UNREAD_NOTES)]`; when `settled`, drop the notes equal to `NOTE_EXITED_UNREADABLE`, and when also the dispatch is in `gone_only`, drop the notes equal to `NOTE_CONTRACT_UNREADABLE`. If trigger notes remain, the row is unread. Otherwise the row is unread when its dispatch is in `cut_shows`, or in `contract_gaps` unless it is `settled` and in `gone_only`; the `transcript:` rule is unchanged.
- Add a short comment above `UNREAD_NOTES` and a line in the module docstring recording that rule 1 of section 6.3 is narrowed for settled rows by exact text (issue 1443) and why: the sweep never fills in `fenced_evidence`, and a removed worktree's contract can never be read again.

Acceptance criteria:
- `uv run pytest tests/coord_watch tests/sweep/test_watch_contract.py tests/sweep/test_classify.py` passes, including the read cases of Task 1 and the tick cases of Task 2 that failed before.
- Replaying the reduced live payload with `uv run python replay_tick.py live-payload-reduced.json` (both files in `./artifacts/`) prints `complete = True` and `tick outcome = None`, and the unread count of the same payload is 0 of 23.
- `Row.fields()`, `FINGERPRINT_FIELDS`, the `Unusable` checks of `observe` and the `gap` rule (`orca worker-list` and `ASK_SOURCE_PREFIXES`) are byte-for-byte unchanged, and a grep of the diff shows no prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned` and the unchanged `startswith(UNREAD_NOTES)` trigger are allowed (MF-2).
- `uv run ruff check src/superclaude/cli/coord_watch/observation.py tests/coord_watch tests/sweep/test_watch_contract.py tests/sweep/test_classify.py` reports no new finding.

Global constraints: the plan Constraints section follows.
## Constraints

- Edit only the files named in the tasks: `src/superclaude/cli/coord_watch/observation.py`, `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_watch_contract.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/cli/sweep/probes.py`, `classify.py`, `contract.py`, `models.py`, `src/superclaude/cli/coord_watch/changes.py`, `pending.py`, `module.py` or any documentation file in this change; the issue says to stop and ask first if another file is needed.
- Every exemption compares by exact equality: the lifecycle value `"settled"`, the note strings `NOTE_EXITED_UNREADABLE` and `NOTE_CONTRACT_UNREADABLE`, and the reason text `worktree removed: contract gone`. No prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only. Exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed (MF-2).
- Do not change the rule for a transcript or `claude project` source, a worker-list source, a cut worker-show, `outside root`, `kept copy refused: ...`, or any other note; do not touch `ASK_SOURCE_PREFIXES`.
- Reading the Git state of a large worktree (the 8 MiB `check-attr` output limit in `probes.py`) is deferred: an unscanned `git status` source already does not block seeding, and the deferral is recorded in the pull request, not fixed here.
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The reduced live payload `./artifacts/live-payload-reduced.json`, the replay script `./artifacts/replay_tick.py` and the unfixed-code witness `./artifacts/hc1-negative-witness-unfixed.txt` already exist there.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include every file listed in these tasks.

Start sha: 63caffe406e47ca978fa9fb76c3354c74466b702

Diff against the start snapshot: output of `git diff 63caffe406e47ca978fa9fb76c3354c74466b702 -- src/superclaude/cli/coord_watch/observation.py` follows, then the full contents of any untracked file in the touched set, then the Codegraph context block.
diff --git a/src/superclaude/cli/coord_watch/observation.py b/src/superclaude/cli/coord_watch/observation.py
index 505c5a1c1..1233b222c 100644
--- a/src/superclaude/cli/coord_watch/observation.py
+++ b/src/superclaude/cli/coord_watch/observation.py
@@ -5,6 +5,11 @@ and returns the rows the watcher compares, or ``Unusable`` with the reason token
 There is no file read here, so the age and lock rules of the file design do not apply. The names the
 read flag looks for are imported from the sweep package, so a renamed constant breaks an import in the
 unit test instead of silently changing what counts as "read".
+
+Issue 1443 narrows rule 1 of section 6.3 for a row whose ``detail.dimensions.lifecycle`` is exactly
+``"settled"``, by exact text only: the sweep never fills in ``fenced_evidence``, so every exited row carries
+the exit note, and the contract of a removed worktree can never be read again. Without the exemption the
+first scan never completes and the watcher never seeds. See ``_unread_rows``.
 """
 
 from __future__ import annotations
@@ -32,8 +37,16 @@ INPUT_UNUSABLE = "input_unusable"
 RUN_MISMATCH = "run_mismatch"
 KNOWN_SCHEMA_VERSIONS = frozenset({JSON_SCHEMA_VERSION})
 
+# The lifecycle value of a row whose worker has finished (``classify._lifecycle``).
+SETTLED = "settled"
+# The reason the sweep gives a dispatch whose worktree is gone, so its contract can never be read again.
+# It must equal ``probes.WORKTREE_GONE_REASON``; this module does not import ``probes``, and
+# ``tests/coord_watch/test_observation.py`` pins the two equal.
+WORKTREE_GONE_REASON = "worktree removed: contract gone"
+
 # A row note that says the row was not read completely (section 6.3, rule 1): the five named
-# constants and every ``NOTE_ORIGIN_*`` value of the classifier.
+# constants and every ``NOTE_ORIGIN_*`` value of the classifier. For a settled row ``_unread_rows``
+# sets two of them aside by exact text (issue 1443).
 UNREAD_NOTES = (
     NOTE_CONTRACT_UNREADABLE,
     NOTE_TRANSCRIPT_UNREADABLE,
@@ -139,6 +152,9 @@ def _parse_row(raw: object) -> dict[str, Any] | None:
         "policy": raw.get("policy"),
         "person_started": raw.get("person_started"),
         "result": dims.get("result") if isinstance(dims, dict) else None,
+        # not in the validity clause below, in ``Row.fields()`` or in the fingerprint: an absent or odd
+        # value only leaves the row on the plain read rule
+        "lifecycle": dims.get("lifecycle") if isinstance(dims, dict) else None,
         "notes": notes,
     }
     ok = (
@@ -170,7 +186,15 @@ def _unscanned(sources: list[dict[str, Any]]) -> list[tuple[str, str]]:
 def _unread_rows(
     rows: list[dict[str, Any]], unscanned: list[tuple[str, str]]
 ) -> set[str]:
-    """The ids of rows the sweep did not read completely (section 6.3)."""
+    """The ids of rows the sweep did not read completely (section 6.3).
+
+    Issue 1443: a row whose lifecycle is exactly ``"settled"`` is read although it carries the exit note
+    (``NOTE_EXITED_UNREADABLE``: the sweep puts it on every exited row), and although its contract note
+    (``NOTE_CONTRACT_UNREADABLE``) and ``contract <dispatch>`` gap stay, provided every unscanned
+    ``contract <dispatch>`` source of that dispatch reads exactly ``WORKTREE_GONE_REASON``. Both are exact
+    equality. A row with any other unread note, a cut worker-show, any other lifecycle or any other reason
+    (``outside root``, ``kept copy refused: ...``, a mixed set) stays unread.
+    """
     unread: set[str] = set()
     transcript_gap = any(name.startswith("transcript ") for name, _ in unscanned)
     cut_shows = {
@@ -179,18 +203,27 @@ def _unread_rows(
         if name.startswith("orca worker-show ")
         and any(reason in why for reason in CUT_SHOW_REASONS)
     }
-    contract_gaps = {
-        name.removeprefix("contract ")
-        for name, _ in unscanned
-        if name.startswith("contract ")
-    }
+    # why each dispatch's contract could not be read: the texts of its unscanned ``contract`` sources
+    reasons: dict[str, set[str]] = {}
+    for name, why in unscanned:
+        if name.startswith("contract "):
+            reasons.setdefault(name.removeprefix("contract "), set()).add(why)
+    contract_gaps = set(reasons)
+    gone_only = {d for d, why in reasons.items() if why == {WORKTREE_GONE_REASON}}
     for row in rows:
         row_id = row["row_id"]
         dispatch = row_id.removeprefix("orca:") if row_id.startswith("orca:") else None
-        if any(note.startswith(UNREAD_NOTES) for note in row["notes"]):
+        settled = row.get("lifecycle") == SETTLED
+        gone = settled and dispatch in gone_only
+        triggers = [note for note in row["notes"] if note.startswith(UNREAD_NOTES)]
+        if settled:
+            triggers = [note for note in triggers if note != NOTE_EXITED_UNREADABLE]
+        if gone:
+            triggers = [note for note in triggers if note != NOTE_CONTRACT_UNREADABLE]
+        if triggers:
             unread.add(row_id)
         elif dispatch is not None and (
-            dispatch in cut_shows or dispatch in contract_gaps
+            dispatch in cut_shows or (dispatch in contract_gaps and not gone)
         ):
             unread.add(row_id)
         elif row_id.startswith("transcript:") and transcript_gap:

Codegraph context
index_state: fresh
checked_at: 2026-12-18T00:33:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1443
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b):
- `_unread_rows` (src/superclaude/cli/coord_watch/observation.py): signature and return type unchanged (still returns the set of unread row ids); its one caller is `observe` in the same file (codegraph_callers: 1 found). Not in the diff and unchanged: `Row`, `Row.fields()`, `FINGERPRINT_FIELDS`, `observe`, `diff_fields`, `fold`.
- `_parse_row`: the field dict gains the key `lifecycle`; its only reader is `observe` (the validity clause, `Row(...)` construction and `Row.fields()` do not read it). Anything else that consumes the row dicts: none found (Grep for `_parse_row` and `_unread_rows` over src and tests).
- `diff_fields` has one production caller, `detect` in src/superclaude/cli/coord_watch/changes.py (unchanged by this task).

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
