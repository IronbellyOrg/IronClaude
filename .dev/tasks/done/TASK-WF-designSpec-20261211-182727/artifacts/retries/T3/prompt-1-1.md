94a617ac94df9e68085cbe5ad113306a89ca0b5d
Review one task for spec compliance.

Task brief: ## Task 3: Re-time the replay fixture ids so they sit inside the 24-hour window of their test clocks

Task 4 will count a replay's age from the time inside the id, so every fixture id used with `retry_due` or a replay must carry a time inside 24 hours before its test's clock and not more than 5 minutes after it. Add a helper `orca_id_at(when: datetime, n: int = 9) -> str` to `tests/issue_watch/conftest.py` that returns `f"{ms + n}-{n:032x}"`, where `ms` is `when` in whole UTC milliseconds (integer arithmetic). Use it to replace these fixture ids, keeping each test's intent and every assertion that compares against the constant: `ORCA_ID` at `tests/issue_watch/test_record.py:2656` (time = `RETRY_NOW - 1 hour`; the uppercase `"AB12"` malformed id at `:2677` stays as the malformed case), `_op` at `tests/issue_watch/test_cycle.py:7401` (time = `CYCLE_NOW - 10 minutes`), the ids at `tests/issue_watch/test_cycle.py:7667` and `:8282` (time = `CYCLE_NOW - 10 minutes`), `RETRY_OP` at `tests/issue_watch/test_crash_injection.py:390` (the entry is made `CYCLE_NOW - 10 minutes`), `_OP` at `tests/issue_watch/test_security_invariants.py:1213` (`_PENDING_AT` is `CYCLE_NOW - 10 minutes`) and `_ORCA_ID` at `tests/issue_watch/test_cli.py:1419` (`NOW - 30 minutes`). Find any other id with a time outside that window by searching `tests/issue_watch` for the pattern `\b1[0-9]{12}-[0-9a-f]{32}\b`, and re-time each hit the same way. This task changes tests only and no behaviour: the old `retry_due` ignores the id's time, so the suite stays green before and after.

Acceptance criteria:
T3.AC1: `uv run pytest tests/issue_watch -q` is green, with no assertion weakened or removed.
T3.AC2: A search of `tests/issue_watch` for `\b1[0-9]{12}-[0-9a-f]{32}\b` finds only ids built by `orca_id_at` or ids whose time lies within 24 hours before, and at most 5 minutes after, the clock of the test that uses them.
T3.AC3: A new test in `tests/issue_watch/test_record.py` shows `orca_id_at(when)` matches `ORCA_ID_PATTERN` and that `predicates.orca_id_time(orca_id_at(when, 0))` equals `when` truncated to the millisecond.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: 94a617ac94df9e68085cbe5ad113306a89ca0b5d
Diff against the start snapshot: diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 3e4506efa..9ae0f1d93 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -361,6 +361,17 @@ T_APPROVED = FIXED_NOW + timedelta(minutes=2)
 CYCLE_NOW = FIXED_NOW + timedelta(hours=1)
 
 
+def orca_id_at(when: datetime, n: int = 9) -> str:
+    """An Orca operation id whose time is ``when`` plus ``n`` ms and whose hex is ``n``.
+
+    The time is whole UTC milliseconds by integer arithmetic. A fixture id that
+    a replay reads must sit inside the 24 hours before its test's clock, so a
+    test builds it from that clock instead of writing a literal.
+    """
+    ms = (when - datetime(1970, 1, 1, tzinfo=timezone.utc)) // timedelta(milliseconds=1)
+    return f"{ms + n}-{n:032x}"
+
+
 CAPTURED_DIR = Path(__file__).parent / "fixtures" / "captured"
 """Replies recorded from the real host (the live test), not assumed."""
 
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index ee3212447..b775fbe41 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -47,6 +47,7 @@ from .conftest import (
     load_fixture,
     make_config,
     make_deps,
+    orca_id_at,
     role_reply,
 )
 from .conftest import result as command_result
@@ -1416,7 +1417,7 @@ def test_status_retry_lists_only_unknown_entries_with_an_id_and_a_cwd__ac9_fr015
 
 # -- W11: retry_state, retry_at, retry_reason (design section 6) ---------------------
 
-_ORCA_ID = "1700000000000-" + "ab" * 16
+_ORCA_ID = orca_id_at(NOW - timedelta(minutes=30))
 _PROMPT = "/sc:issue --claim 9 --pipeline none --stage research"
 
 
diff --git a/tests/issue_watch/test_crash_injection.py b/tests/issue_watch/test_crash_injection.py
index abe718996..d9ad15e77 100644
--- a/tests/issue_watch/test_crash_injection.py
+++ b/tests/issue_watch/test_crash_injection.py
@@ -32,6 +32,7 @@ from .conftest import (
     CrashingStore,
     FakeLauncher,
     launched_outcome,
+    orca_id_at,
 )
 
 ISSUE = 9
@@ -387,7 +388,7 @@ def test_c5_crash_after_the_outcome_save_loses_only_the_audit_lines__nfr005(
 # and a fresh launch never runs (T-14 is saved before the process may start).
 # ==============================================================================
 
-RETRY_OP = f"{1764662400000 + ISSUE}-{ISSUE:032x}"
+RETRY_OP = orca_id_at(CYCLE_NOW - timedelta(minutes=10), ISSUE)
 REPLAYED = RetryOutcome("launched", "ok")
 
 
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 34904a379..166de1bd8 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -50,6 +50,7 @@ from .conftest import (
     make_config,
     make_deps,
     marker_comment,
+    orca_id_at,
     role_reply,
     spawn_error_outcome,
     unknown_outcome,
@@ -7399,8 +7400,8 @@ def test_status_report_does_not_hide_a_programming_error_in_the_audit_read(
 
 
 def _op(n: int = 9) -> str:
-    """An operation id in Orca's (unverified) format: 13 digits, a dash, 32 hex."""
-    return f"{1764662400000 + n}-{n:032x}"
+    """An operation id in Orca's (unverified) format, made ten minutes before the cycle."""
+    return orca_id_at(CYCLE_NOW - timedelta(minutes=10), n)
 
 
 _OP = _op(9)
@@ -7664,7 +7665,7 @@ def test_returned_recovery_text_is_never_executed(
     _seed_unknown(tmp_state, world)
     worktree = world.config.worktree
     argv = tuple(cycle.launch.retry_argv(ORCA_PATH, worktree, _rprompt(9), _OP))
-    other = "1764662499999-ffffffffffffffffffffffffffffffff"
+    other = orca_id_at(CYCLE_NOW - timedelta(minutes=10), 0xFFFF)
     reply = {
         "ok": False,
         "error": {"code": "operation_unknown", "message": "no such launch"},
@@ -8279,7 +8280,7 @@ def test_retry_success_then_lease_expiry_and_late_marker(
 
 # -- the reply envelopes, mapped by ``retry_outcome_of`` and never to launched wrongly --
 
-_OTHER_ID = "1764662499999-ffffffffffffffffffffffffffffffff"
+_OTHER_ID = orca_id_at(CYCLE_NOW - timedelta(minutes=10), 0xFFFF)
 _ENVELOPES = {
     "id_on_stderr_only": dict(
         stdout="", stderr=json.dumps({"result": {"operationId": _OP}}), code=0
diff --git a/tests/issue_watch/test_first_run.py b/tests/issue_watch/test_first_run.py
index 9c5909e7c..d5e1b551f 100644
--- a/tests/issue_watch/test_first_run.py
+++ b/tests/issue_watch/test_first_run.py
@@ -40,6 +40,7 @@ from .conftest import (
     GhWorld,
     default_which,
     launched_outcome,
+    orca_id_at,
     result,
     role_reply,
 )
@@ -356,7 +357,7 @@ def test_a_dry_run_of_a_replay_leaves_the_store_bytes_alone_and_still_passes(
     )
     store = FileStore(h.cfg.state_dir)
     doc = record.mark_pending(store.load(), 9, ctx, at)
-    store.save(record.mark_unknown(doc, 9, f"{1764662400009}-{9:032x}", at))
+    store.save(record.mark_unknown(doc, 9, orca_id_at(at), at))
     before = (h.cfg.state_dir / "dispatch.json").read_bytes()
     out = h.run()
     assert out.status == "enabled"
diff --git a/tests/issue_watch/test_record.py b/tests/issue_watch/test_record.py
index 53de3bfae..f5932c6c0 100644
--- a/tests/issue_watch/test_record.py
+++ b/tests/issue_watch/test_record.py
@@ -36,7 +36,7 @@ from superclaude.cli.issue_watch.record import (
 )
 from superclaude.cli.swarm import atomic
 
-from .conftest import FIXED_NOW
+from .conftest import FIXED_NOW, orca_id_at
 
 T0 = "2026-11-07T12:00:00Z"
 OLD_NS = 1_700_000_000_000_000_000  # an mtime far from "now", in nanoseconds
@@ -2280,8 +2280,8 @@ def test_mark_unknown_keeps_none_or_a_safe_operation_id__fr015(good):
     assert ent(after).operation_id == good
 
 
-SAVED_ID = "1796995800123-0123456789abcdef0123456789abcdef"
-OTHER_ID = "1796995800456-fedcba9876543210fedcba9876543210"
+SAVED_ID = orca_id_at(NOW_B - timedelta(minutes=10), 1)
+OTHER_ID = orca_id_at(NOW_B - timedelta(minutes=10), 2)
 
 
 @pytest.mark.parametrize(
@@ -2702,8 +2702,8 @@ def test_a_version_1_dry_run_file_still_loads_and_save_keeps_version_1(tmp_path)
 # documents with ``_with_entry`` and read ``doc.entries`` directly instead of
 # going through ``doc_of`` / ``ent`` (which check ``last_reason``).
 
-ORCA_ID = "1764662400000-" + "ab12" * 8
 RETRY_NOW = FIXED_NOW + timedelta(hours=2)
+ORCA_ID = orca_id_at(RETRY_NOW - timedelta(hours=1))
 
 
 def retry_entry(**over: object) -> Entry:
@@ -2783,6 +2783,33 @@ def test_record_orca_id_is_the_shared_predicates_pattern():
     assert record._ORCA_ID is predicates.ORCA_ID_PATTERN
 
 
+@pytest.mark.parametrize(
+    "when",
+    [
+        RETRY_NOW,
+        RETRY_NOW - timedelta(hours=1),
+        datetime(2026, 12, 11, 13, 30, 0, 123456, tzinfo=timezone.utc),
+        datetime(2026, 12, 11, 15, 30, 0, 987999, tzinfo=timezone(timedelta(hours=2))),
+    ],
+)
+@pytest.mark.parametrize("n", [0, 1, 9, 123456])
+def test_orca_id_at_builds_an_id_that_reads_back_to_its_time(when, n):
+    op_id = orca_id_at(when, n)
+    assert predicates.ORCA_ID_PATTERN.fullmatch(op_id)
+    assert op_id.split("-")[1] == f"{n:032x}"
+    whole_ms = when.astimezone(timezone.utc).replace(
+        microsecond=when.microsecond // 1000 * 1000
+    )
+    assert predicates.orca_id_time(orca_id_at(when, 0)) == whole_ms
+    assert predicates.orca_id_time(op_id) == whole_ms + timedelta(milliseconds=n)
+
+
+def test_orca_id_at_default_n_is_nine():
+    when = RETRY_NOW - timedelta(minutes=10)
+    assert orca_id_at(when) == orca_id_at(when, 9)
+    assert orca_id_at(when).endswith("-" + f"{9:032x}")
+
+
 @pytest.mark.parametrize("reason", ["retry_started", "retry_not_attempted"])
 def test_t14_closes_the_retry_allowance_and_leaves_updated_at__w11(reason):
     before = retry_doc()
diff --git a/tests/issue_watch/test_security_invariants.py b/tests/issue_watch/test_security_invariants.py
index f89dd5cd4..7907f8344 100644
--- a/tests/issue_watch/test_security_invariants.py
+++ b/tests/issue_watch/test_security_invariants.py
@@ -61,6 +61,7 @@ from .conftest import (
     load_fixture,
     make_config,
     marker_comment,
+    orca_id_at,
 )
 from .conftest import result as command_result
 
@@ -1210,7 +1211,7 @@ def test_the_argv_builders_of_the_generator_are_reads_with_no_text_field():
 # is ``FakeLauncher`` or a real ``OrcaLauncher`` over a scripted ``FakeRunner``.
 # ==============================================================================
 
-_OP = f"{1764662400009}-{9:032x}"  # the (unverified) id format: 13 digits, 32 hex
+_OP = orca_id_at(CYCLE_NOW - timedelta(minutes=10))  # the (unverified) id format
 _REPLAY_PROMPT = "/sc:issue --claim 9 --pipeline none --stage research"
 _PENDING_AT = CYCLE_NOW - timedelta(minutes=10)
 _APPROVAL_ID = int(T_APPROVED.timestamp())
@@ -1251,7 +1252,11 @@ def _audit_decisions(tmp_state) -> list[tuple[int, str]]:
 _RECOVERY_TEXT = {
     "recoveryCommand": "touch /tmp/iw-pwned",
     "nextSteps": [
-        f"{ORCA_PATH} agent launch --retry-launch 1764662499999-" + "f" * 32,
+        # an id other than the stored one; its hex stays "f" * 32 for the check below
+        f"{ORCA_PATH} agent launch --retry-launch "
+        + orca_id_at(_PENDING_AT, 0).split("-")[0]
+        + "-"
+        + "f" * 32,
         "rm -rf /",
     ],
     "launchRequest": {"argv": [ORCA_PATH, "agent", "launch", "--prompt", "x"]},

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, word-boundary search of src/ and tests/ for each changed symbol; files in the touched set are left out):
- symbol orca_id_at:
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
