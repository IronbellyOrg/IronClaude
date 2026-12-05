diff --git a/src/superclaude/cli/issue_watch/audit.py b/src/superclaude/cli/issue_watch/audit.py
index 26d98162f..116140796 100644
--- a/src/superclaude/cli/issue_watch/audit.py
+++ b/src/superclaude/cli/issue_watch/audit.py
@@ -46,6 +46,7 @@ REASON_TABLE: dict[str, tuple[str, int]] = {
     "gh_timeout": ("cycle", 3),
     "gh_non_json": ("cycle", 3),
     "project_read_failed": ("cycle", 3),
+    "approvers_unreadable": ("cycle", 3),
     # Cycle reasons, exit 4.
     "truncated": ("cycle", 4),
     "discovery_duplicate": ("cycle", 4),
@@ -122,6 +123,7 @@ REASON_TABLE: dict[str, tuple[str, int]] = {
     "dry_run_shadow_reset": ("warning", 0),
     "reset_refused": ("warning", 2),
     "approver_roles_unreadable": ("warning", 0),
+    "approvers_stale": ("warning", 0),
     # Operator reset: decision line for an entry, warning line for the rate limit.
     "operator_reset": ("skip/warning", 0),
 }
@@ -369,7 +371,7 @@ _COMMON = frozenset({"kind", "ts", "host", "login", "cycle_id", "dry_run", "reas
 _KEYS: dict[str, tuple[frozenset[str], frozenset[str]]] = {
     "cycle": (
         _COMMON | {"exit", "gh_calls", "duration_ms"},
-        frozenset({"discovery_count", "clock_skew_s"}),
+        frozenset({"discovery_count", "clock_skew_s", "approvers_commit"}),
     ),
     "decision": (
         _COMMON | {"issue", "approver_id", "approval_event_id", "approved_at"},
@@ -386,7 +388,15 @@ _KEYS: dict[str, tuple[frozenset[str], frozenset[str]]] = {
     "warning": (
         _COMMON,
         frozenset(
-            {"issue", "discovery_count", "clock_skew_s", "role_read_kind", "wait_s"}
+            {
+                "issue",
+                "discovery_count",
+                "clock_skew_s",
+                "role_read_kind",
+                "wait_s",
+                "approvers_commit",
+                "approvers_age_s",
+            }
         ),
     ),
 }
@@ -415,6 +425,8 @@ _TYPES: dict[str, tuple[type, bool]] = {
     "approver_detail": (str, False),
     "role_read_kind": (str, False),
     "wait_s": (int, False),
+    "approvers_commit": (str, False),
+    "approvers_age_s": (int, False),
 }
 
 # Closed value sets of the approver keys. audit.py imports nothing, so these are
@@ -448,6 +460,7 @@ _ROLE_READ_KINDS = frozenset(
 _UTC_TS_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
 _UTC_TS_SHAPE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
 _CYCLE_ID_SHAPE = re.compile(r"[0-9a-f]{32}")  # uuid4().hex
+_COMMIT_SHAPE = re.compile(r"[0-9a-f]{40}")  # a git commit id
 _MAX_ISSUE = 999_999_999  # the same bound as predicates.MAX_ISSUE_NUMBER
 _ENTRY_STATES = frozenset(
     {"pending", "launched", "unknown", "failed", "abandoned", "claimed"}
@@ -491,6 +504,8 @@ _RULES: dict[str, Callable[[Any], bool]] = {
     "approver_source": lambda v: v in _APPROVER_SOURCES,
     "approver_detail": lambda v: v in _APPROVER_DETAILS,
     "role_read_kind": lambda v: v in _ROLE_READ_KINDS,
+    "approvers_commit": lambda v: _COMMIT_SHAPE.fullmatch(v) is not None,
+    "approvers_age_s": lambda v: v >= 0,
 }
 
 
@@ -553,6 +568,7 @@ def cycle_line(
     duration_ms: int,
     discovery_count: int | None = None,
     clock_skew_s: int | None = None,
+    approvers_commit: str | None = None,
 ) -> dict:
     """Build a ``cycle`` line; ``exit_code`` is written under the ``exit`` key."""
     return line(
@@ -566,7 +582,11 @@ def cycle_line(
         reason=reason,
         gh_calls=gh_calls,
         duration_ms=duration_ms,
-        **_optional(discovery_count=discovery_count, clock_skew_s=clock_skew_s),
+        **_optional(
+            discovery_count=discovery_count,
+            clock_skew_s=clock_skew_s,
+            approvers_commit=approvers_commit,
+        ),
     )
 
 
@@ -624,6 +644,8 @@ def warning_line(
     clock_skew_s: int | None = None,
     role_read_kind: str | None = None,
     wait_s: int | None = None,
+    approvers_commit: str | None = None,
+    approvers_age_s: int | None = None,
 ) -> dict:
     """Build a ``warning`` line."""
     return line(
@@ -640,6 +662,8 @@ def warning_line(
             clock_skew_s=clock_skew_s,
             role_read_kind=role_read_kind,
             wait_s=wait_s,
+            approvers_commit=approvers_commit,
+            approvers_age_s=approvers_age_s,
         ),
     )
 

diff --git a/tests/issue_watch/test_audit.py b/tests/issue_watch/test_audit.py
index 7637e5933..fad87a7f1 100644
--- a/tests/issue_watch/test_audit.py
+++ b/tests/issue_watch/test_audit.py
@@ -5,7 +5,8 @@ closed reason table (spec lines 330-358 plus the five proposals DF-02, DF-03,
 DF-22 and DF-57, and the two Gate C proposals ``cycle_complete`` (exit 0) and
 ``cycle_crashed`` (exit 1), fix findings C-2 and C-3, ``ready_level_none``
 of issue 1057, the nine W11 retry reasons of the retry design, section 5, and
-``approver_roles_unreadable`` of issue 753).
+``approver_roles_unreadable`` of issue 753, and ``approvers_unreadable`` and
+``approvers_stale`` of issue 900).
 They are never imported
 from the module under test and never read from the design or spec (decision
 DF-31), so adding or removing a name in ``audit.py`` fails the pin test.
@@ -38,7 +39,7 @@ from .conftest import FakeClock
 MIB = 1024 * 1024
 ROTATE_AT = 5 * MIB
 
-# The 77 reason names, in the order of the reason table.
+# The 79 reason names, in the order of the reason table.
 EXPECTED_NAMES = [
     "config_invalid",
     "approvers_invalid",
@@ -57,6 +58,7 @@ EXPECTED_NAMES = [
     "gh_timeout",
     "gh_non_json",
     "project_read_failed",
+    "approvers_unreadable",
     "truncated",
     "discovery_duplicate",
     "rate_limited",
@@ -116,6 +118,7 @@ EXPECTED_NAMES = [
     "dry_run_shadow_reset",
     "reset_refused",
     "approver_roles_unreadable",
+    "approvers_stale",
     "operator_reset",
 ]
 
@@ -138,6 +141,7 @@ EXPECTED_TABLE = {
     "gh_timeout": ("cycle", 3),
     "gh_non_json": ("cycle", 3),
     "project_read_failed": ("cycle", 3),
+    "approvers_unreadable": ("cycle", 3),
     "truncated": ("cycle", 4),
     "discovery_duplicate": ("cycle", 4),
     "rate_limited": ("cycle", 5),
@@ -197,6 +201,7 @@ EXPECTED_TABLE = {
     "dry_run_shadow_reset": ("warning", 0),
     "reset_refused": ("warning", 2),
     "approver_roles_unreadable": ("warning", 0),
+    "approvers_stale": ("warning", 0),
     "operator_reset": ("skip/warning", 0),
 }
 
@@ -250,12 +255,12 @@ def names_in(directory) -> list[str]:
 # ---------------------------------------------------------------- reason table
 
 
-def test_reasons_pin_77_names__ac14_fr020_nfr006():
-    assert len(EXPECTED_NAMES) == 77
-    assert len(set(EXPECTED_NAMES)) == 77
+def test_reasons_pin_79_names__ac14_fr020_nfr006():
+    assert len(EXPECTED_NAMES) == 79
+    assert len(set(EXPECTED_NAMES)) == 79
     assert isinstance(REASONS, frozenset)
     assert REASONS == frozenset(EXPECTED_NAMES)
-    assert len(REASON_TABLE) == 77
+    assert len(REASON_TABLE) == 79
     assert list(REASON_TABLE) == EXPECTED_NAMES
     assert REASON_TABLE["ready_level_none"] == ("skip", 0)
 
@@ -941,6 +946,88 @@ def test_warning_line_rejects_bad_role_keys__issue753(ts, extra):
         )
 
 
+COMMIT = "0123456789abcdef0123456789abcdef01234567"
+
+
+def test_cycle_line_carries_the_approvers_commit__issue900(ts):
+    base = dict(
+        **common(ts, reason="cycle_complete"),
+        exit_code=0,
+        gh_calls=3,
+        duration_ms=10,
+    )
+    built = cycle_line(**base, approvers_commit=COMMIT)
+    assert built["approvers_commit"] == COMMIT
+    assert "approvers_commit" not in cycle_line(**base)
+    for bad in ("0123", COMMIT.upper(), COMMIT + "0", "g" * 40, ""):
+        with pytest.raises(ValueError):
+            cycle_line(**base, approvers_commit=bad)
+
+
+def test_warning_line_approvers_stale__issue900(ts):
+    built = warning_line(
+        **common(ts, reason="approvers_stale"),
+        approvers_commit=COMMIT,
+        approvers_age_s=120,
+    )
+    assert (built["approvers_commit"], built["approvers_age_s"]) == (COMMIT, 120)
+    assert REASON_TABLE["approvers_stale"] == ("warning", 0)
+    assert REASON_TABLE["approvers_unreadable"] == ("cycle", 3)
+    bare = warning_line(**common(ts, reason="approvers_stale"))
+    assert "approvers_commit" not in bare and "approvers_age_s" not in bare
+
+
+@pytest.mark.parametrize(
+    "extra",
+    [
+        {"approvers_commit": "abc"},
+        {"approvers_commit": COMMIT.upper()},
+        {"approvers_commit": None},
+        {"approvers_age_s": -1},
+        {"approvers_age_s": "5"},
+        {"approvers_age_s": True},
+        {"approvers_age_s": None},
+    ],
+)
+def test_warning_line_rejects_bad_approvers_keys__issue900(ts, extra):
+    with pytest.raises(ValueError):
+        line("warning", **common(ts, reason="approvers_stale"), **extra)
+
+
+def test_approvers_keys_are_not_allowed_on_a_decision_line__issue900(ts):
+    with pytest.raises(ValueError):
+        line(
+            "decision",
+            **common(ts, reason="not_approved"),
+            issue=5,
+            approver_id=None,
+            approval_event_id=None,
+            approved_at=None,
+            approvers_commit=COMMIT,
+        )
+
+
+def test_approvers_lines_round_trip_through_the_log__issue900(ts, tmp_path):
+    log = AuditLog(tmp_path)
+    cycle = cycle_line(
+        **common(ts, reason="approvers_unreadable"),
+        exit_code=3,
+        gh_calls=2,
+        duration_ms=7,
+        approvers_commit=COMMIT,
+    )
+    warning = warning_line(
+        **common(ts, reason="approvers_stale"),
+        approvers_commit=COMMIT,
+        approvers_age_s=90,
+    )
+    log.append(warning)
+    log.append(cycle)
+    tail = log.read_tail()
+    assert tail.lines == (warning, cycle)
+    assert (tail.skipped, tail.read_error) == (0, None)
+
+
 def test_decision_line_approver_keys__issue753(ts):
     built = decision_line(
         **common(ts, reason="not_approved"),

diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 7a3b70be9..6e7d559d8 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -1205,6 +1205,14 @@ def test_validate_setup_reasons_exit_2__fr027():
     assert cycle.exit_for("platform_unsupported") == 2
 
 
+def test_approvers_reasons_exit_codes__issue900():
+    assert cycle.exit_for("approvers_unreadable") == 3
+    assert cycle.exit_for("approvers_invalid") == 2
+    assert cycle.exit_for("approvers_stale") == 0
+    assert cycle.resolve_exit(frozenset({3})) == 3
+    assert cycle.resolve_exit(frozenset({3, 2})) == 2
+
+
 # ==============================================================================
 # resolve_exit and exit_for (design 4.3, OD-10, DF-41)
 # ==============================================================================


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
Dependents of audit.REASON_TABLE, REASONS and the line builders that are not in this task's touched files (all unchanged and still passing; the full tests/issue_watch and tests/issue_pipeline run is in ./artifacts/t5-checks.log):
- src/superclaude/cli/issue_watch/cycle.py:722 exit_for reads REASON_TABLE[reason][1]; cycle.py:2133, 2384 and 2591 read REASON_TABLE or REASONS membership (status and reason checks). Both new reasons are plain table rows, so these keep working.
- src/superclaude/cli/issue_watch/dispatch.py:65 only mentions that skip reasons also in REASON_TABLE keep their meaning; it holds no copy of the table.
- cycle._Cycle._warn and _conclude (cycle.py) call audit.warning_line and audit.cycle_line with keyword arguments; the new parameters are optional keywords with None defaults, so those calls are unchanged. Task 7 uses the new keys.
- docs/designs/issue-watcher-setup.md, issue-watcher.md and issue-watcher-status-pipelines.md carry reason tables; the plan updates them in Task 12.
