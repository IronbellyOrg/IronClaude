0a8907e6cb42086288df4a33e0f928b546d6e30f
Review one task for spec compliance.

Task brief: ## Task 2: Add the `entry_recent` predicate to the ledger module

Depends on: Task 1

In `src/superclaude/cli/sweep/ledger.py`, next to `STALE_TASK_DAYS` and `_stale_flag`, add `entry_recent(entry, now)`, which returns True when a ledger entry should still be swept. Rules, in this order: a non-dict entry is kept; an entry whose `reasons` list holds `live_worktree` or `hook_added` is kept; an entry whose `last_active_at` parses is kept only when `now` minus that time is at most `STALE_TASK_DAYS` days (reuse that constant, there is no second rule); an entry with no usable `last_active_at` is dropped only when `stale_open_tasks_only` is True. `now` is the scan time. Add `IDLE_DAYS = STALE_TASK_DAYS` only if a second name makes a call site clearer; otherwise use the constant.

Acceptance criteria:
- Tests in `tests/run_ledger/test_rules.py` or a new `tests/run_ledger/test_recent.py`, named after the owner's two examples: a Run created 30 days ago and last active 5 days ago stays; a Run created 15 days ago and last active 10 days ago drops.
- A Run with a live worktree and 30 idle days stays; a Run with the reason `hook_added` and 30 idle days stays; an entry with no `last_active_at` follows `stale_open_tasks_only` (True drops, False and None stay); an unparseable `last_active_at` is treated as absent; an entry exactly 7 days old stays.
- `uv run pytest tests/run_ledger -q` passes. Mutation check: make the function return True always and the drop tests fail.
Global constraints: 
- Keep the 90 s sweep budget and its pins unchanged: `Budget` in `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py` (the two 90 s assertions), and `tests/engine/test_registry_modules.py` (the 190 s sum). Do not touch `QUIET_FINGERPRINT_FIELDS` or `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`; their pin in `tests/sweep/test_watch_contract.py` stays green.
- The cutoff never drops a ledger entry that has the reason `live_worktree` or `hook_added`. The first is the owner-approved exception for a live worktree. The second is an addition that the source does not state: `add_run` in `src/superclaude/cli/sweep/ledger.py` gives a Run that was just restarted by the hook the reason `hook_added` and a fresh `added_at` but keeps its old `last_active_at`, so without the exception a restarted Run would drop. Report it as a deviation from the source text.
- The age check is the function `entry_recent` in `src/superclaude/cli/sweep/ledger.py`, not `ledger_entry_recent` in `src/superclaude/cli/sweep/scope.py` as the source note names it: `scope.py` imports only the standard library, while the check needs `STALE_TASK_DAYS` and `_as_dt` from `ledger.py` (which imports `click` and the engine modules). Report it as a deviation from the source text, with this reason.
- The source note says `observe()` takes the Run id as an argument. The plan instead leaves the Run out of `observe` and sets it in the module's `process` stage, so the payload checks still run before the Run lookup (an invalid scan stays `input_unusable` whatever the lookup says, as today) and `Observation` keeps its shape for `src/superclaude/cli/coord_watch/pending.py` and `changes.py`. Report it as a deviation from the source text, with this reason.
- A ledger entry with no usable `last_active_at` (a ledger written before this change, or a Run added by hand) is dropped only when its existing flag `stale_open_tasks_only` is true. Worker times (`worker-show`) are not part of "last active".
- The watcher's lookup of the coordinator Run adds exactly two read-only argvs to its allowlist: `orchestration run-list --json` and `git -C <root> remote get-url origin`. Nothing else is added, and the send argv of `WATCH_SEND` is unchanged. Missing, ambiguous and unreadable all end the tick with the existing token `run_mismatch`: no send, no state change.
- Existing pins change only where the design changes on purpose, and only in the files the tasks name. Tests that pin the old exactly-one-Run rule are rewritten, not deleted.
- Out of scope: the cron line, the host, X-006, switching the wake on, the 90 s budget, reading `git status` in parallel, a timing record in the report, and `/usr/local/bin/superclaude`. The documents keep saying that stage two (the wake) is not switched on.
- Use `uv run` for every Python command and `uvx ruff@0.15.20` for lint and format checks (the version CI uses).
Start sha: 0a8907e6cb42086288df4a33e0f928b546d6e30f
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/ledger.py b/src/superclaude/cli/sweep/ledger.py
index e751fbc6e..0dea1585b 100644
--- a/src/superclaude/cli/sweep/ledger.py
+++ b/src/superclaude/cli/sweep/ledger.py
@@ -49,8 +49,9 @@ LEDGER_STALE_MINUTES = (
 _OBJECTIVE_CHARS = 120
 _STALE_STATUSES = frozenset({"ready", "blocked"})
 
-# shortcut: no age cutoff and no main-checkout exclusion (over-inclusion is the safe
-# direction), add one only if the owner decides
+# shortcut: no main-checkout exclusion (over-inclusion is the safe direction), add one only if
+# the owner decides. The age cutoff is `entry_recent` (7 days, applied when the sweep reads the
+# ledger, not when it is built, so the file still lists every Run that matches a rule).
 #
 # Time rule: every comparison parses both sides with ``parse_time`` (Orca emits the SQLite
 # form "2026-11-26 18:12:55" and the ISO form "2026-11-26T18:12:41Z"). A value that does
@@ -97,6 +98,25 @@ def _stale_flag(
     return all(stamp < cutoff for stamp in stamps)  # type: ignore[operator]
 
 
+def entry_recent(entry: object, now: datetime) -> bool:
+    """True when a ledger entry should still be swept (the 7-day inactivity cutoff, issue 1347).
+
+    A non-dict entry, a ``live_worktree`` or ``hook_added`` entry, and an entry whose
+    ``last_active_at`` is at most ``STALE_TASK_DAYS`` days before ``now`` are kept. An entry with
+    no usable ``last_active_at`` (a ledger built before the field existed) is dropped only when
+    ``stale_open_tasks_only`` is true, as before.
+    """
+    if not isinstance(entry, dict):
+        return True
+    reasons = entry.get("reasons")
+    if isinstance(reasons, list) and {"live_worktree", "hook_added"} & set(reasons):
+        return True
+    active = _as_dt(entry.get("last_active_at"))
+    if active is None:
+        return entry.get("stale_open_tasks_only") is not True
+    return now - active <= timedelta(days=STALE_TASK_DAYS)
+
+
 def _last_active(run: dict, tasks: list[dict]) -> datetime | None:
     """Latest of the Run's ``updated_at`` (``created_at`` when that is missing or unparseable) and
     every Task's ``created_at`` and ``completed_at``; times that do not parse are ignored."""
diff --git a/tests/run_ledger/test_recent.py b/tests/run_ledger/test_recent.py
new file mode 100644
index 000000000..41239ffa5
--- /dev/null
+++ b/tests/run_ledger/test_recent.py
@@ -0,0 +1,83 @@
+"""The 7-day inactivity cutoff of the Run ledger (``entry_recent``, issue 1347)."""
+
+from __future__ import annotations
+
+from datetime import datetime, timedelta, timezone
+
+import pytest
+
+from superclaude.cli.sweep.ledger import entry_recent
+
+NOW = datetime(2026, 12, 14, 12, 0, 0, tzinfo=timezone.utc)
+
+
+def ago(days: float) -> str:
+    return (NOW - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def entry(
+    last_active=None, reasons=("unfinished_task",), created=None, **extra
+) -> dict:
+    row = {"id": "run_aaaaaaaaaaaa", "reasons": list(reasons), **extra}
+    if created is not None:
+        row["created_at"] = created
+    if last_active is not None:
+        row["last_active_at"] = last_active
+    return row
+
+
+def test_a_run_created_30_days_ago_and_last_active_5_days_ago_stays():
+    assert entry_recent(entry(ago(5), created=ago(30)), NOW) is True
+
+
+def test_a_run_created_15_days_ago_and_last_active_10_days_ago_drops():
+    assert entry_recent(entry(ago(10), created=ago(15)), NOW) is False
+
+
+def test_an_entry_exactly_7_days_old_stays_and_one_second_older_drops():
+    assert entry_recent(entry(ago(7)), NOW) is True
+    assert (
+        entry_recent(entry((NOW - timedelta(days=7, seconds=1)).isoformat()), NOW)
+        is False
+    )
+
+
+@pytest.mark.parametrize("reason", ["live_worktree", "hook_added"])
+def test_a_live_worktree_or_hook_added_run_stays_however_idle(reason):
+    assert entry_recent(entry(ago(30), reasons=[reason]), NOW) is True
+    assert (
+        entry_recent(entry(ago(30), reasons=["unfinished_task", reason]), NOW) is True
+    )
+
+
+@pytest.mark.parametrize(
+    ("stale_flag", "kept"), [(True, False), (False, True), (None, True)]
+)
+def test_an_entry_without_last_active_follows_stale_open_tasks_only(stale_flag, kept):
+    assert entry_recent(entry(stale_open_tasks_only=stale_flag), NOW) is kept
+    assert (
+        entry_recent({"id": "run_a", "reasons": ["new"]}, NOW) is True
+    )  # no flag at all
+
+
+@pytest.mark.parametrize("bad", ["not a time", "", 12, ["x"]])
+def test_an_unparseable_last_active_is_treated_as_absent(bad):
+    row = entry(stale_open_tasks_only=True)
+    row["last_active_at"] = bad
+    assert entry_recent(row, NOW) is False
+    row["stale_open_tasks_only"] = False
+    assert entry_recent(row, NOW) is True
+
+
+def test_a_future_last_active_stays_and_a_non_dict_entry_is_kept():
+    assert entry_recent(entry((NOW + timedelta(days=2)).isoformat()), NOW) is True
+    assert entry_recent("run_aaaaaaaaaaaa", NOW) is True
+    assert entry_recent(None, NOW) is True
+
+
+def test_an_entry_held_in_by_an_unfinished_task_has_no_live_worktree_reason_and_follows_the_age():
+    """`build_ledger` fetches workers only for Runs not already in by a Task or `new`, so such an
+    entry has reasons ["unfinished_task"] and `live_worktree_ids` [] even when workers are live
+    (finding F-17 of the plan review); the 7-day rule applies to it as to any other entry."""
+    row = entry(ago(9), reasons=["unfinished_task"], live_worktree_ids=[])
+    assert entry_recent(row, NOW) is False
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
