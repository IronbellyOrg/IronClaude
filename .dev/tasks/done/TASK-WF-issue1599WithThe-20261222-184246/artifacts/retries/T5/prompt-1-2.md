3c4fddfbac592898c1ecf87b187afc2e94052aa0
Review one task for spec compliance.

Task brief:
## Task 5: Add progress to the fields the watcher compares

Depends on: Task 2

Edit `src/superclaude/cli/coord_watch/observation.py`: import `PROGRESS_ADVANCING` and `PROGRESS_QUIET` from `superclaude.cli.sweep.models` (the file already imports from that module, so a renamed constant breaks an import in the unit test); add `progress: str = PROGRESS_ADVANCING` as the last field of the frozen dataclass `Row`; add `"progress": self.progress` to `Row.fields()`; append `"progress"` to `FINGERPRINT_FIELDS`; make `_parse_row` read `dims.get("progress")` and store `PROGRESS_QUIET` only when the value is exactly `quiet` and `PROGRESS_ADVANCING` for anything else (absent, `unknown`, `advancing`, `None`, odd types), outside the validity clause so an old payload stays valid; make `observe` pass `progress=` to `Row`; and make `diff_fields` read a baseline record that has no `progress` key as `PROGRESS_ADVANCING` (an absent-key default for that one name), so a baseline file written before this change produces no change for a row that is not quiet. Update the module docstring where it lists the compared fields. Leave `changes.py`, `pending.py`, `state.py` and `module.py` unchanged: a progress-only difference is reported through the existing `class_changed` kind (`kind` is `result_changed` only for a `result`-only difference), whose wake line reads `class_changed <row id> {"progress":"advancing"} -> {"progress":"quiet"}`, and `class_changed` is not a kept obligation (`OBLIGATION_KINDS` in `pending.py`). Because `announce()` in `changes.py` copies `row.fields()` into the `to` value of every `new_row`, `pr_new` and `inbox_new` change, those changes now carry a `progress` key too; Task 6 updates the tests that pin that shape.

Covers: REQ-1599002

Acceptance criteria:
- T5.AC1: `FINGERPRINT_FIELDS` is `class, waiting_kind, rule, policy, person_started, result, progress`, and `Row.fields()` holds exactly those names.
- T5.AC2: Observing a payload whose row has `detail.dimensions.progress` `quiet` gives `Row.progress == "quiet"`; a payload with the key missing gives `advancing`, and `observe` returns a usable `Observation` for it.
- T5.AC3: `diff_fields` of a stored record without a `progress` key against an `advancing` row is `[]`, and against a `quiet` row is `["progress"]`.
- T5.AC4: `changes.py`, `pending.py`, `state.py` and `module.py` are unchanged, and the callers of `diff_fields` and `fold` (`detect` in `changes.py`, the tests in `tests/coord_watch/test_observation.py`) keep working.
- T5.AC5: Start state: none, launch path unchanged: src/superclaude/cli/coord_watch/module.py:1

Global constraints:

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

Start sha: 3c4fddfbac592898c1ecf87b187afc2e94052aa0
Diff against the start snapshot:
diff --git a/src/superclaude/cli/coord_watch/observation.py b/src/superclaude/cli/coord_watch/observation.py
index 7fa9acf1c..9b6d521c9 100644
--- a/src/superclaude/cli/coord_watch/observation.py
+++ b/src/superclaude/cli/coord_watch/observation.py
@@ -14,6 +14,10 @@ first scan never completes and the watcher never seeds. See ``_unread_rows``.
 Issue 1347, stage 2, widens that for a settled row that the payload proves ended (``_ended``: a settled
 lifecycle in a fully read Run worker list): its contract note and any contract-source reason are waived,
 except the reasons that keep blocking (``_blocks_ended``). Such a row is ``waived``, not ``cleaned``.
+
+Issue 1599 adds ``progress`` to the compared fields: it is ``quiet`` only when the row's
+``detail.dimensions.progress`` is exactly ``"quiet"``, and ``advancing`` for every other value (absent,
+``unknown`` or odd), so an old payload or baseline never produces a change.
 """
 
 from __future__ import annotations
@@ -33,6 +37,8 @@ from superclaude.cli.sweep.classify import (
 from superclaude.cli.sweep.contract import ASK_SOURCE_PREFIXES
 from superclaude.cli.sweep.models import (
     JSON_SCHEMA_VERSION,
+    PROGRESS_ADVANCING,
+    PROGRESS_QUIET,
     SHOW_CAP_REASON,
     TIME_BUDGET_REASON,
 )
@@ -104,6 +110,7 @@ FINGERPRINT_FIELDS = (
     "policy",
     "person_started",
     "result",
+    "progress",
 )
 # The fields that move when a finished worker's worktree is removed (issue 1443): its row becomes
 # "could not determine", so ``diff_fields`` ignores these three for a ``cleaned`` row and no others.
@@ -130,6 +137,9 @@ class Row:
     # source gap stays (issue 1347, stage 2). Not in ``fields()`` or the fingerprint, and never ``cleaned``:
     # the row compares normally, so a contract that becomes readable later is a real change.
     waived: bool = False
+    # ``detail.dimensions.progress`` of the sweep row (issue 1599). A payload without it reads as
+    # ``advancing``, so a sweep that does not publish it never produces a change.
+    progress: str = PROGRESS_ADVANCING
 
     @property
     def terminal_ask(self) -> bool:
@@ -148,6 +158,7 @@ class Row:
             "policy": self.policy,
             "person_started": self.person_started,
             "result": self.result,
+            "progress": self.progress,
         }
 
 
@@ -194,6 +205,11 @@ def _str_or_none(value: object) -> bool:
     return value is None or isinstance(value, str)
 
 
+def _progress_of(dims: object) -> str:
+    value = dims.get("progress") if isinstance(dims, dict) else None
+    return PROGRESS_QUIET if value == PROGRESS_QUIET else PROGRESS_ADVANCING
+
+
 def _parse_row(raw: object) -> dict[str, Any] | None:
     """The fields of one JSON row, or None when the row is malformed."""
     if not isinstance(raw, dict):
@@ -212,6 +228,8 @@ def _parse_row(raw: object) -> dict[str, Any] | None:
         # not in the validity clause below, in ``Row.fields()`` or in the fingerprint: an absent or odd
         # value only leaves the row on the plain read rule
         "lifecycle": dims.get("lifecycle") if isinstance(dims, dict) else None,
+        # anything but ``quiet`` reads as ``advancing`` (no change), so it is not in the validity clause
+        "progress": _progress_of(dims),
         "notes": notes,
     }
     ok = (
@@ -451,6 +469,7 @@ def observe(
                 unread=r["row_id"] in unread,
                 cleaned=r["row_id"] in cleaned,
                 waived=r["row_id"] in waived,
+                progress=r["progress"],
             )
             for r in rows
         },
@@ -482,10 +501,17 @@ def diff_fields(record: dict[str, Any], row: Row) -> list[str]:
     return [
         name
         for name in FINGERPRINT_FIELDS
-        if name not in ignored and record.get(name) != now[name]
+        if name not in ignored and _stored(record, name) != now[name]
     ]
 
 
+def _stored(record: dict[str, Any], name: str) -> Any:
+    """A stored field; a record written before ``progress`` existed reads as ``advancing`` (issue 1599)."""
+    if name == "progress":
+        return record.get(name, PROGRESS_ADVANCING)
+    return record.get(name)
+
+
 def fold(previous: dict[str, Any] | None, row: Row, seen_at: str) -> dict[str, Any]:
     """The baseline record to keep for ``row`` after this observation.
 
diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
index 27362f594..b468b6300 100644
--- a/tests/coord_watch/test_observation.py
+++ b/tests/coord_watch/test_observation.py
@@ -877,6 +877,7 @@ def test_cleaned_is_not_a_fingerprint_field_and_a_row_without_it_is_valid():
         "policy",
         "person_started",
         "result",
+        "progress",
     )
     assert set(built(cleaned=True).fields()) == set(observation.FINGERPRINT_FIELDS)
     assert built().cleaned is False  # a Row built without it, as the other tests do
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): src/superclaude/cli/coord_watch/changes.py:394 calls diff_fields(prev, row) and builds the "to" value from row.fields() at line 400; changes.py:311 copies row.fields() for a new row; observation.py fold() stores row.fields() into the record. None of them is edited (git status shows only observation.py under src/superclaude/cli/coord_watch/). The new-row pin in tests/coord_watch/test_changes.py (near line 119) fails by design and is Task 6; the FINGERPRINT_FIELDS pin in tests/coord_watch/test_observation.py (line 872) was updated in this task so the file passes (137 passed). The whole of tests/coord_watch has 383 passed and 1 failed (the Task 6 pin).
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/src/superclaude/cli/coord_watch/observation.py b/src/superclaude/cli/coord_watch/observation.py
index 14d0155be..9b6d521c9 100644
--- a/src/superclaude/cli/coord_watch/observation.py
+++ b/src/superclaude/cli/coord_watch/observation.py
@@ -14,6 +14,10 @@ first scan never completes and the watcher never seeds. See ``_unread_rows``.
 Issue 1347, stage 2, widens that for a settled row that the payload proves ended (``_ended``: a settled
 lifecycle in a fully read Run worker list): its contract note and any contract-source reason are waived,
 except the reasons that keep blocking (``_blocks_ended``). Such a row is ``waived``, not ``cleaned``.
+
+Issue 1599 adds ``progress`` to the compared fields: it is ``quiet`` only when the row's
+``detail.dimensions.progress`` is exactly ``"quiet"``, and ``advancing`` for every other value (absent,
+``unknown`` or odd), so an old payload or baseline never produces a change.
 """
 
 from __future__ import annotations
@@ -34,6 +38,7 @@ from superclaude.cli.sweep.contract import ASK_SOURCE_PREFIXES
 from superclaude.cli.sweep.models import (
     JSON_SCHEMA_VERSION,
     PROGRESS_ADVANCING,
+    PROGRESS_QUIET,
     SHOW_CAP_REASON,
     TIME_BUDGET_REASON,
 )
@@ -202,7 +207,7 @@ def _str_or_none(value: object) -> bool:
 
 def _progress_of(dims: object) -> str:
     value = dims.get("progress") if isinstance(dims, dict) else None
-    return value if isinstance(value, str) and value else PROGRESS_ADVANCING
+    return PROGRESS_QUIET if value == PROGRESS_QUIET else PROGRESS_ADVANCING
 
 
 def _parse_row(raw: object) -> dict[str, Any] | None:
@@ -223,7 +228,7 @@ def _parse_row(raw: object) -> dict[str, Any] | None:
         # not in the validity clause below, in ``Row.fields()`` or in the fingerprint: an absent or odd
         # value only leaves the row on the plain read rule
         "lifecycle": dims.get("lifecycle") if isinstance(dims, dict) else None,
-        # an absent or non-text value reads as ``advancing`` (no change), so it is not in the validity clause
+        # anything but ``quiet`` reads as ``advancing`` (no change), so it is not in the validity clause
         "progress": _progress_of(dims),
         "notes": notes,
     }
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=T5.AC2 at=src/superclaude/cli/coord_watch/observation.py:205 anchor="store `PROGRESS_QUIET` only when the value is exactly `quiet` and `PROGRESS_ADVANCING` for anything else (absent, `unknown`, `advancing`, `None`, odd types)" chk=amiss=y,false=n,harm=n,constraint=y family=progress-normalisation fix=make `_progress_of` return `PROGRESS_QUIET` only when `value == PROGRESS_QUIET`, otherwise `PROGRESS_ADVANCING`, and import `PROGRESS_QUIET` in the `superclaude.cli.sweep.models` import block covers="a baseline file written before this change produces no change for a row that is not quiet" first=A1 origin=new: `_progress_of` returned any non-empty string unchanged, so a row with `unknown` got `Row.progress == "unknown"`, and an old baseline read as `advancing` differed from it, so a `class_changed` wake for every non-running row; `PROGRESS_QUIET` was not imported although the task text says to import it.
Saved-probe re-check hit locations (may be empty):
src/superclaude/cli/coord_watch/observation.py:40
src/superclaude/cli/coord_watch/observation.py:41
src/superclaude/cli/coord_watch/observation.py:100
src/superclaude/cli/coord_watch/observation.py:142
src/superclaude/cli/coord_watch/observation.py:205
src/superclaude/cli/coord_watch/observation.py:210
src/superclaude/cli/coord_watch/observation.py:511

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
