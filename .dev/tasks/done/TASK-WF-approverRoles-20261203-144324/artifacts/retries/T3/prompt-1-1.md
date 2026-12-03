f2e7037337c353be2d4acdfaff4b60b652d95331
Review one task for spec compliance.

Task brief: ## Task 3: Extend the audit schema with the approver detail keys and the `approver_roles_unreadable` warning

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/audit.py` and `tests/issue_watch/test_audit.py`. Source sections: 5 (audit changes), FR-015, DD-11; T-AUDIT.

- Add `"approver_roles_unreadable": ("warning", 0)` to `REASON_TABLE` beside the other warning reasons (about lines 119-123). It is the only new reason.
- In `_KEYS` (about lines 331-344) add `approver_source`, `approver_detail`, `role_read_kind` to the optional keys of `decision`, and `role_read_kind`, `wait_s` to the optional keys of `warning`. In `_TYPES` (about lines 347-366) add the three string keys as non-null `str` and `wait_s` as non-null `int`.
- Check the closed values with the module's own pattern, the `_RULES` table and `_check_value` (about lines 398-427), not with new branches in `line()` (about lines 430-455): `approver_source` (`role`, `static`, `none`), `approver_detail` (`allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`) and `role_read_kind` (the eight kind words in the Constraints). `audit.py` imports nothing, so it holds its own copies of these sets.
- Extend `decision_line` (about lines 491-520) with optional keyword parameters `approver_source`, `approver_detail`, `role_read_kind`, and `warning_line` (about lines 523-547) with `role_read_kind` and `wait_s`, passed through `_optional(...)` so absent values are omitted.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T3.AC1: `audit.line("warning", ...)` with reason `approver_roles_unreadable`, `role_read_kind="rate_limited"` and `wait_s=120` is accepted; an unknown `role_read_kind`, a non-int `wait_s` or an unknown `approver_detail` raises `ValueError`.
T3.AC2: A decision line without the new keys is built exactly as today. The tests that pin the reason count (76) and the ordered reason list (`test_audit.py:250-256`) and `EXPECTED_TABLE` (`test_audit.py:286-290`) are updated for the one new reason; every other existing audit test passes unchanged.
T3.AC3: A test in `tests/issue_watch/test_audit.py` asserts the audit closed sets equal `predicates.VERDICT_REASONS`, `VERDICT_SOURCES` and `ROLE_READ_KINDS` from Task 1, so the two copies cannot drift.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: f2e7037337c353be2d4acdfaff4b60b652d95331
Diff against the start snapshot: (reviewed tree 992dd4ed77ef72f5e762f34ff5c259c8cb4acc02; touched files: src/superclaude/cli/issue_watch/audit.py, tests/issue_watch/test_audit.py)
diff --git a/src/superclaude/cli/issue_watch/audit.py b/src/superclaude/cli/issue_watch/audit.py
index 1243a06fc..55fd88be8 100644
--- a/src/superclaude/cli/issue_watch/audit.py
+++ b/src/superclaude/cli/issue_watch/audit.py
@@ -121,6 +121,7 @@ REASON_TABLE: dict[str, tuple[str, int]] = {
     "clock_skew": ("warning", 0),
     "dry_run_shadow_reset": ("warning", 0),
     "reset_refused": ("warning", 2),
+    "approver_roles_unreadable": ("warning", 0),
     # Operator reset: decision line for an entry, warning line for the rate limit.
     "operator_reset": ("skip/warning", 0),
 }
@@ -335,11 +336,21 @@ _KEYS: dict[str, tuple[frozenset[str], frozenset[str]]] = {
     ),
     "decision": (
         _COMMON | {"issue", "approver_id", "approval_event_id", "approved_at"},
-        frozenset({"state", "note"}),
+        frozenset(
+            {
+                "state",
+                "note",
+                "approver_source",
+                "approver_detail",
+                "role_read_kind",
+            }
+        ),
     ),
     "warning": (
         _COMMON,
-        frozenset({"issue", "discovery_count", "clock_skew_s"}),
+        frozenset(
+            {"issue", "discovery_count", "clock_skew_s", "role_read_kind", "wait_s"}
+        ),
     ),
 }
 
@@ -363,8 +374,39 @@ _TYPES: dict[str, tuple[type, bool]] = {
     "discovery_count": (int, False),
     "clock_skew_s": (int, False),
     "note": (str, False),
+    "approver_source": (str, False),
+    "approver_detail": (str, False),
+    "role_read_kind": (str, False),
+    "wait_s": (int, False),
 }
 
+# Closed value sets of the approver keys. audit.py imports nothing, so these are
+# copies of predicates.VERDICT_SOURCES, VERDICT_REASONS and ROLE_READ_KINDS; a
+# test in test_audit.py pins them equal.
+_APPROVER_SOURCES = frozenset({"role", "static", "none"})
+_APPROVER_DETAILS = frozenset(
+    {
+        "allowed",
+        "invalid_actor",
+        "excluded",
+        "launch_account",
+        "roles_unreadable",
+        "not_member",
+    }
+)
+_ROLE_READ_KINDS = frozenset(
+    {
+        "rate_limited",
+        "incomplete",
+        "non_json",
+        "gh_timeout",
+        "budget_exhausted",
+        "auth_failed",
+        "failed",
+        "cannot_list",
+    }
+)
+
 
 _UTC_TS_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
 _UTC_TS_SHAPE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
@@ -409,6 +451,9 @@ _RULES: dict[str, Callable[[Any], bool]] = {
     "gh_calls": lambda v: v >= 0,
     "duration_ms": lambda v: v >= 0,
     "discovery_count": lambda v: v >= 0,
+    "approver_source": lambda v: v in _APPROVER_SOURCES,
+    "approver_detail": lambda v: v in _APPROVER_DETAILS,
+    "role_read_kind": lambda v: v in _ROLE_READ_KINDS,
 }
 
 
@@ -502,6 +547,9 @@ def decision_line(
     approval_event_id: int | None = None,
     approved_at: str | None = None,
     note: str | None = None,
+    approver_source: str | None = None,
+    approver_detail: str | None = None,
+    role_read_kind: str | None = None,
 ) -> dict:
     """Build a ``decision`` line; ``state`` only when an entry was written."""
     return line(
@@ -516,7 +564,13 @@ def decision_line(
         approver_id=approver_id,
         approval_event_id=approval_event_id,
         approved_at=approved_at,
-        **_optional(state=state, note=note),
+        **_optional(
+            state=state,
+            note=note,
+            approver_source=approver_source,
+            approver_detail=approver_detail,
+            role_read_kind=role_read_kind,
+        ),
     )
 
 
@@ -531,6 +585,8 @@ def warning_line(
     issue: int | None = None,
     discovery_count: int | None = None,
     clock_skew_s: int | None = None,
+    role_read_kind: str | None = None,
+    wait_s: int | None = None,
 ) -> dict:
     """Build a ``warning`` line."""
     return line(
@@ -542,7 +598,11 @@ def warning_line(
         dry_run=dry_run,
         reason=reason,
         **_optional(
-            issue=issue, discovery_count=discovery_count, clock_skew_s=clock_skew_s
+            issue=issue,
+            discovery_count=discovery_count,
+            clock_skew_s=clock_skew_s,
+            role_read_kind=role_read_kind,
+            wait_s=wait_s,
         ),
     )
 
diff --git a/tests/issue_watch/test_audit.py b/tests/issue_watch/test_audit.py
index a1f734b20..7637e5933 100644
--- a/tests/issue_watch/test_audit.py
+++ b/tests/issue_watch/test_audit.py
@@ -1,10 +1,11 @@
 """Tests for the audit log: reason table pin, line builders, writer, rotation.
 
-The 76 reason names and the (kind, exit) table below are literal copies of the
+The 77 reason names and the (kind, exit) table below are literal copies of the
 closed reason table (spec lines 330-358 plus the five proposals DF-02, DF-03,
 DF-22 and DF-57, and the two Gate C proposals ``cycle_complete`` (exit 0) and
 ``cycle_crashed`` (exit 1), fix findings C-2 and C-3, ``ready_level_none``
-of issue 1057, and the nine W11 retry reasons of the retry design, section 5).
+of issue 1057, the nine W11 retry reasons of the retry design, section 5, and
+``approver_roles_unreadable`` of issue 753).
 They are never imported
 from the module under test and never read from the design or spec (decision
 DF-31), so adding or removing a name in ``audit.py`` fails the pin test.
@@ -37,7 +38,7 @@ from .conftest import FakeClock
 MIB = 1024 * 1024
 ROTATE_AT = 5 * MIB
 
-# The 76 reason names, in the order of the reason table.
+# The 77 reason names, in the order of the reason table.
 EXPECTED_NAMES = [
     "config_invalid",
     "approvers_invalid",
@@ -114,6 +115,7 @@ EXPECTED_NAMES = [
     "clock_skew",
     "dry_run_shadow_reset",
     "reset_refused",
+    "approver_roles_unreadable",
     "operator_reset",
 ]
 
@@ -194,6 +196,7 @@ EXPECTED_TABLE = {
     "clock_skew": ("warning", 0),
     "dry_run_shadow_reset": ("warning", 0),
     "reset_refused": ("warning", 2),
+    "approver_roles_unreadable": ("warning", 0),
     "operator_reset": ("skip/warning", 0),
 }
 
@@ -247,12 +250,12 @@ def names_in(directory) -> list[str]:
 # ---------------------------------------------------------------- reason table
 
 
-def test_reasons_pin_76_names__ac14_fr020_nfr006():
-    assert len(EXPECTED_NAMES) == 76
-    assert len(set(EXPECTED_NAMES)) == 76
+def test_reasons_pin_77_names__ac14_fr020_nfr006():
+    assert len(EXPECTED_NAMES) == 77
+    assert len(set(EXPECTED_NAMES)) == 77
     assert isinstance(REASONS, frozenset)
     assert REASONS == frozenset(EXPECTED_NAMES)
-    assert len(REASON_TABLE) == 76
+    assert len(REASON_TABLE) == 77
     assert list(REASON_TABLE) == EXPECTED_NAMES
     assert REASON_TABLE["ready_level_none"] == ("skip", 0)
 
@@ -906,6 +909,69 @@ def test_warning_line_reset_refused__ac17_fr026(ts):
     assert REASON_TABLE["reset_refused"] == ("warning", 2)
 
 
+def test_warning_line_approver_roles_unreadable__issue753(ts):
+    built = warning_line(
+        **common(ts, reason="approver_roles_unreadable"),
+        role_read_kind="rate_limited",
+        wait_s=120,
+    )
+    assert built["role_read_kind"] == "rate_limited"
+    assert built["wait_s"] == 120
+    assert REASON_TABLE["approver_roles_unreadable"] == ("warning", 0)
+    bare = warning_line(**common(ts, reason="approver_roles_unreadable"))
+    assert "role_read_kind" not in bare
+    assert "wait_s" not in bare
+
+
+@pytest.mark.parametrize(
+    "extra",
+    [
+        {"role_read_kind": "bogus"},
+        {"role_read_kind": "failed", "wait_s": "120"},
+        {"role_read_kind": "failed", "wait_s": True},
+        {"wait_s": None},
+    ],
+)
+def test_warning_line_rejects_bad_role_keys__issue753(ts, extra):
+    with pytest.raises(ValueError):
+        line(
+            "warning",
+            **common(ts, reason="approver_roles_unreadable"),
+            **extra,
+        )
+
+
+def test_decision_line_approver_keys__issue753(ts):
+    built = decision_line(
+        **common(ts, reason="not_approved"),
+        issue=5,
+        approver_source="role",
+        approver_detail="allowed",
+        role_read_kind="gh_timeout",
+    )
+    assert built["approver_source"] == "role"
+    assert built["approver_detail"] == "allowed"
+    assert built["role_read_kind"] == "gh_timeout"
+    plain = decision_line(**common(ts, reason="not_approved"), issue=5)
+    for key in ("approver_source", "approver_detail", "role_read_kind"):
+        assert key not in plain
+    for key, bad in (
+        ("approver_detail", "nope"),
+        ("approver_source", "nope"),
+        ("role_read_kind", "nope"),
+    ):
+        with pytest.raises(ValueError):
+            decision_line(**common(ts, reason="not_approved"), issue=5, **{key: bad})
+
+
+def test_audit_closed_sets_equal_predicates__issue753():
+    from superclaude.cli.issue_watch import predicates
+
+    assert audit._APPROVER_DETAILS == predicates.VERDICT_REASONS
+    assert audit._APPROVER_SOURCES == predicates.VERDICT_SOURCES
+    assert audit._ROLE_READ_KINDS == predicates.ROLE_READ_KINDS
+
+
 def test_warning_line_dry_run_shadow_reset__ac13_fr019(ts):
     built = warning_line(**common(ts, reason="dry_run_shadow_reset", dry_run=True))
     assert built["reason"] == "dry_run_shadow_reset"

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep floor over src and tests): the diff adds one reason (approver_roles_unreadable) to audit.REASON_TABLE, new optional keys to _KEYS and _TYPES, _RULES entries, and optional keyword parameters to decision_line and warning_line. Existing dependents not in the diff: src/superclaude/cli/issue_watch/cycle.py (calls decision_line, warning_line and line with the old arguments, unchanged behaviour), tests/issue_watch/test_dispatch.py (pins reasons, kept consistent by plan Task 13), tests/issue_watch/test_no_text.py (own closed key copy, updated by plan Task 10). Callers of the REASON_TABLE count: tests/issue_watch/test_audit.py (in the diff).

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
