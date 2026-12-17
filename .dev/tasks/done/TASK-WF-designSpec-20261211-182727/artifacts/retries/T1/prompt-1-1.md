8a83bfa6e8fc3f256ac4c3287a016a9680f69db3
Review one task for spec compliance.

Task brief: ## Task 1: Add the strict operation-id pattern and the id-time reader to predicates.py

In `src/superclaude/cli/issue_watch/predicates.py` (it already imports `re` and `datetime`, `timedelta`, `timezone`) add `ORCA_ID_PATTERN`, the compiled pattern `^\d{13}-[0-9a-f]{32}$` with `re.ASCII`, and `orca_id_time(op_id: str) -> datetime`. `orca_id_time` returns the first 13 digits as UTC milliseconds since 1970-01-01, computed with integer arithmetic (`timedelta(milliseconds=...)` added to an aware epoch), and raises `ValueError` for any string that does not fullmatch the pattern. In `src/superclaude/cli/issue_watch/record.py` replace the private definition `_ORCA_ID` (line 524) with an import of `ORCA_ID_PATTERN` from `predicates` and keep `_ORCA_ID = ORCA_ID_PATTERN` as an alias, so `retry_due` and every test that reads `record._ORCA_ID` keep working. Add the cases to `tests/issue_watch/test_predicates.py`.

Acceptance criteria:
T1.AC1: `ORCA_ID_PATTERN.fullmatch` accepts `1796995800123-0123456789abcdef0123456789abcdef` and rejects an uppercase hex digit, a 12-digit time, a 14-digit time, 31 and 33 hex digits, a missing dash and a trailing newline.
T1.AC2: `orca_id_time("1796995800123-0123456789abcdef0123456789abcdef")` equals `datetime(2026, 12, 11, 13, 30, 0, 123000, tzinfo=timezone.utc)`, and `orca_id_time("op-1")` raises `ValueError`.
T1.AC3: `record._ORCA_ID is predicates.ORCA_ID_PATTERN` holds, and `tests/issue_watch/test_module_boundaries.py` and the `retry_due` tests at `tests/issue_watch/test_record.py:2688-2723` pass unchanged.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: 8a83bfa6e8fc3f256ac4c3287a016a9680f69db3
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index 2a5d8a47a..1595cac10 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -78,6 +78,22 @@ def valid_operation_id(value: object) -> bool:
     return isinstance(value, str) and OPERATION_ID_PATTERN.fullmatch(value) is not None
 
 
+ORCA_ID_PATTERN = re.compile(r"^\d{13}-[0-9a-f]{32}$", re.ASCII)
+"""Orca's operation-id shape: 13 digits of UTC milliseconds, a dash, 32 lowercase hex."""
+
+_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
+
+
+def orca_id_time(op_id: str) -> datetime:
+    """Return the UTC time held in the first 13 digits of an Orca operation id.
+
+    Raises ``ValueError`` for a string that does not fully match ``ORCA_ID_PATTERN``.
+    """
+    if ORCA_ID_PATTERN.fullmatch(op_id) is None:
+        raise ValueError(f"not an Orca operation id: {op_id!r}")
+    return _EPOCH + timedelta(milliseconds=int(op_id[:13]))
+
+
 @dataclass(frozen=True)
 class Login:
     """Own login, account id and the reply's ``Date`` header (G1)."""
diff --git a/src/superclaude/cli/issue_watch/record.py b/src/superclaude/cli/issue_watch/record.py
index 86ce27b77..3104d157b 100644
--- a/src/superclaude/cli/issue_watch/record.py
+++ b/src/superclaude/cli/issue_watch/record.py
@@ -21,6 +21,7 @@ from pathlib import Path
 from typing import Protocol
 
 from superclaude.cli.issue_watch.predicates import (
+    ORCA_ID_PATTERN,
     ApprovalResult,
     format_utc,
     parse_utc,
@@ -521,8 +522,8 @@ DAY_CAP_WINDOW = timedelta(hours=24)
 RETRY_MAX_AGE = timedelta(hours=24)
 """An ``unknown`` entry older than this (from ``pending_at``) is not replayed (W11)."""
 
-_ORCA_ID = re.compile(r"^\d{13}-[0-9a-f]{32}$", re.ASCII)
-"""Orca's operation-id format (UNVERIFIED until the live test); ``retry_due`` only."""
+_ORCA_ID = ORCA_ID_PATTERN
+"""Alias of ``predicates.ORCA_ID_PATTERN``, kept for ``retry_due`` and the tests."""
 
 _RETRY_CLOSE_REASONS = frozenset({"retry_started", "retry_not_attempted"})
 _RETRY_OUTCOME_REASONS = frozenset(
diff --git a/tests/issue_watch/test_predicates.py b/tests/issue_watch/test_predicates.py
index a0de27110..40c3e8254 100644
--- a/tests/issue_watch/test_predicates.py
+++ b/tests/issue_watch/test_predicates.py
@@ -15,6 +15,7 @@ from superclaude.cli.issue_watch.audit import REASONS
 from superclaude.cli.issue_watch.predicates import (
     ADVANCE_MARKER_PREFIX,
     IMPLEMENT_SOURCE_STATUSES,
+    ORCA_ID_PATTERN,
     ApproverPolicy,
     ApproverSnapshot,
     CommentEdit,
@@ -35,6 +36,7 @@ from superclaude.cli.issue_watch.predicates import (
     implement_source_check,
     is_intended_owner,
     marker_in_window,
+    orca_id_time,
     parse_utc,
     project_check,
     unchanged_since,
@@ -1043,6 +1045,45 @@ def test_valid_operation_id_rejects(value) -> None:
     assert valid_operation_id(value) is False
 
 
+_ORCA_ID_OK = "1796995800123-0123456789abcdef0123456789abcdef"
+
+
+def test_orca_id_pattern_accepts_a_13_digit_time_and_32_lowercase_hex() -> None:
+    """The strict Orca operation-id shape is accepted."""
+    assert ORCA_ID_PATTERN.fullmatch(_ORCA_ID_OK) is not None
+
+
+@pytest.mark.parametrize(
+    "value",
+    [
+        "1796995800123-0123456789ABCDEF0123456789abcdef",
+        "179699580012-0123456789abcdef0123456789abcdef",
+        "17969958001234-0123456789abcdef0123456789abcdef",
+        "1796995800123-0123456789abcdef0123456789abcde",
+        "1796995800123-0123456789abcdef0123456789abcdef0",
+        "17969958001230123456789abcdef0123456789abcdef",
+        _ORCA_ID_OK + "\n",
+    ],
+)
+def test_orca_id_pattern_rejects(value) -> None:
+    """Uppercase hex, wrong time or hex length, no dash and a trailing newline fail."""
+    assert ORCA_ID_PATTERN.fullmatch(value) is None
+
+
+def test_orca_id_time_reads_the_utc_milliseconds() -> None:
+    """The first 13 digits are UTC milliseconds since the epoch."""
+    assert orca_id_time(_ORCA_ID_OK) == datetime(
+        2026, 12, 11, 13, 30, 0, 123000, tzinfo=timezone.utc
+    )
+
+
+@pytest.mark.parametrize("value", ["op-1", "", _ORCA_ID_OK + "\n"])
+def test_orca_id_time_raises_for_a_non_matching_id(value) -> None:
+    """A string that does not fullmatch the pattern raises ``ValueError``."""
+    with pytest.raises(ValueError):
+        orca_id_time(value)
+
+
 # --- reason strings ----------------------------------------------------------
 
 
diff --git a/tests/issue_watch/test_record.py b/tests/issue_watch/test_record.py
index aa7211e7c..b5f1c5d74 100644
--- a/tests/issue_watch/test_record.py
+++ b/tests/issue_watch/test_record.py
@@ -18,7 +18,7 @@ from datetime import datetime, timedelta, timezone
 
 import pytest
 
-from superclaude.cli.issue_watch import record
+from superclaude.cli.issue_watch import predicates, record
 from superclaude.cli.issue_watch.audit import REASONS
 from superclaude.cli.issue_watch.predicates import ApprovalResult
 from superclaude.cli.issue_watch.record import (
@@ -2730,6 +2730,10 @@ def test_retry_due_takes_a_max_age_and_is_pure__w11():
     assert entry == before
 
 
+def test_record_orca_id_is_the_shared_predicates_pattern():
+    assert record._ORCA_ID is predicates.ORCA_ID_PATTERN
+
+
 @pytest.mark.parametrize("reason", ["retry_started", "retry_not_attempted"])
 def test_t14_closes_the_retry_allowance_and_leaves_updated_at__w11(reason):
     before = retry_doc()

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, `\b_ORCA_ID\b` and `ORCA_ID_PATTERN`): src/superclaude/cli/issue_watch/record.py:732 uses `_ORCA_ID.fullmatch` in retry_due (same file as the diff); no other production dependent. tests/issue_watch/test_cli.py:1419 defines its own unrelated local `_ORCA_ID` string constant.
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
