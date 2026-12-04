5a02bfac5d2d3bd9e9bc319c22570d2d346a8477
Review one task for spec compliance.

Task brief: ## Task 8: Test the slo verb and keep the verb list pin and the no-text pin true

Depends on: Task 7

Change `tests/issue_watch/test_cli.py`: add `"slo"` to `EXPECTED_COMMANDS` (line 56, kept sorted), rename `test_the_group_lists_exactly_the_six_commands__df06` (lines 290 to 294) to say seven commands and change its `len(_listed(result.output)) == 6` assertion to 7 (B-2), and add tests beside the status tests that run the verb through the file's `run` and `run_readonly` helpers: the text form and the `--json` form over a fixture state directory, exit 6 for a missing store, exit 6 for an unreadable store (the pattern of `test_status_exits_6_for_an_unreadable_store`, line 1494: `dispatch.json` set to mode 0), exit 2 for a config error, and a run over a read-only state directory that changes no mtime. Change `tests/issue_watch/test_no_text.py`: run the `slo` verb over the hostile-reply scenarios that already run `status` (see `test_status_after_an_unknown_launch_prints_no_canary`, line 589, and `test_rotated_audit_files_are_scanned_and_stay_clean`, line 608) and require that the canary `PWNED-TITLE` appears in none of its output.

Acceptance criteria (ids added):
T8.AC1: `uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_no_text.py -v` passes, including the verb-list test that compares `EXPECTED_COMMANDS` with the group.
T8.AC2: The renamed seven-command test in `tests/issue_watch/test_cli.py` (lines 290 to 294) passes (B-2).
T8.AC3: A test fails if `slo` output carries any text key outside the closed set of `slo_report`.
T8.AC4: `uv run pytest tests/issue_watch -q` passes as a whole (the module-boundary, security-invariant and e2e files are dependents of the files changed in Tasks 1 to 7).
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: 5a02bfac5d2d3bd9e9bc319c22570d2d346a8477
Diff against the start snapshot: diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 9b351017d..ec2df2cd4 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -14,6 +14,7 @@ therefore found as the JSON line in the output.
 
 from __future__ import annotations
 
+import fcntl
 import hashlib
 import json
 import os
@@ -53,7 +54,15 @@ from .conftest import result as command_result
 # test can run it (Gate C fix C-12).
 _REAL_BUILD_DEPS = cli.build_deps
 
-EXPECTED_COMMANDS = ["check-config", "init-state", "once", "reset", "run-all", "status"]
+EXPECTED_COMMANDS = [
+    "check-config",
+    "init-state",
+    "once",
+    "reset",
+    "run-all",
+    "slo",
+    "status",
+]
 LOCAL_MOUNTINFO = "1 0 0:1 / / rw - ext4 /dev/sda1 rw\n"
 NFS_MOUNTINFO = "1 0 0:1 / / rw - nfs4 server:/export rw\n"
 NOW = CYCLE_NOW  # 2026-11-07T13:00:00Z
@@ -287,11 +296,11 @@ def _listed(output: str) -> list[str]:
     ]
 
 
-def test_the_group_lists_exactly_the_six_commands__df06():
+def test_the_group_lists_exactly_the_seven_commands__df06():
     result = CliRunner().invoke(main, ["issue-watch", "--help"])
     assert result.exit_code == 0, result.output
     assert sorted(_listed(result.output)) == EXPECTED_COMMANDS
-    assert len(_listed(result.output)) == 6
+    assert len(_listed(result.output)) == 7
     direct = CliRunner().invoke(issue_watch_group, ["--help"])
     assert direct.exit_code == 0
     assert _listed(direct.output) == _listed(result.output)
@@ -1533,6 +1542,220 @@ def test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021(
         assert snapshot(tmp_path) == before
 
 
+# -- slo: the read-only service-level report (issue 820, design 10.3) ----------
+
+SLO_KEYS = {
+    "approval_to_launch_p95_s",
+    "cycle_exit0_share",
+    "claimed_within_lease_share",
+    "stale_count",
+    "window_days",
+    "lines_read",
+    "skipped_lines",
+    "files_read",
+    "oldest_line_ts",
+    "evidence",
+    "read_error",
+}
+
+
+def _write_audit_file(path: Path, *lines: dict) -> None:
+    path.write_text(
+        "".join(json.dumps(ln, sort_keys=True) + "\n" for ln in lines), encoding="utf-8"
+    )
+
+
+def _slo_decision(ts: str, reason: str, issue: int, approved_at: str) -> dict:
+    return audit.decision_line(
+        ts=ts,
+        host="test-host",
+        login="owner-login",
+        cycle_id=f"{issue:032x}",
+        dry_run=False,
+        reason=reason,
+        issue=issue,
+        state=reason,
+        approver_id=1001,
+        approval_event_id=2,
+        approved_at=approved_at,
+    )
+
+
+def seed_slo_state(config: cycle.Config) -> None:
+    """A store with one stale entry, and audit lines in the current file and ``.2``."""
+    seed_store(
+        config,
+        entries=(
+            entry(
+                5,
+                "unknown",
+                NOW - timedelta(hours=25),
+                launches=1,
+                consumed_at=NOW - timedelta(hours=25),
+                pending_at=NOW - timedelta(hours=25),
+                operation_id="op-5",
+                launch_cwd=_CWD,
+                last_reason="launch_unknown",
+            ),
+        ),
+    )
+    cycle_ok = audit.cycle_line(
+        ts="2026-11-07T12:00:00Z",
+        host="test-host",
+        login="owner-login",
+        cycle_id=f"{1:032x}",
+        dry_run=False,
+        exit_code=0,
+        reason="cycle_complete",
+        gh_calls=1,
+        duration_ms=1,
+    )
+    cycle_bad = {
+        **cycle_ok,
+        "ts": "2026-11-07T12:30:00Z",
+        "exit": 3,
+        "reason": "gh_timeout",
+    }
+    _write_audit_file(
+        config.state_dir / "audit.jsonl.2",
+        _slo_decision("2026-11-06T10:00:00Z", "launched", 6, "2026-11-06T09:00:00Z"),
+    )
+    _write_audit_file(
+        config.state_dir / "audit.jsonl",
+        _slo_decision("2026-11-07T11:00:00Z", "launched", 7, "2026-11-07T10:50:00Z"),
+        _slo_decision("2026-11-07T11:20:00Z", "claimed", 7, "2026-11-07T10:50:00Z"),
+        cycle_ok,
+        cycle_bad,
+    )
+
+
+def test_slo_json_reduces_every_audit_file_to_the_four_numbers(
+    tmp_path, config, config_file, fixed_clock
+):
+    seed_slo_state(config)
+    result = run_readonly(tmp_path, "slo", "--json", "--config", str(config_file))
+    assert result.exit_code == 0, result.output
+    report = json.loads(result.output)
+    # Launch 6 (in ``audit.jsonl.2``) waited 3600 s and was never claimed; launch 7
+    # waited 600 s and was claimed 20 min later: waits 600 and 3600 give the nearest
+    # rank ceil(0.95 * 2) = 2, so 3600 s, and 1 of 2 launches claimed in time. Of 2
+    # counted cycles 1 exits 0. Entry 5 (unknown for 25 h) is the one stale entry.
+    assert set(report) == SLO_KEYS
+    assert report == {
+        "approval_to_launch_p95_s": 3600.0,
+        "cycle_exit0_share": 0.5,
+        "claimed_within_lease_share": 0.5,
+        "stale_count": 1,
+        "window_days": 7,
+        "lines_read": 5,
+        "skipped_lines": 0,
+        "files_read": ["audit.jsonl.2", "audit.jsonl"],
+        "oldest_line_ts": "2026-11-06T10:00:00Z",
+        "evidence": "complete",
+        "read_error": None,
+    }
+    assert result.output == json.dumps(report, indent=2, sort_keys=True) + "\n"
+
+
+def test_slo_text_prints_one_key_value_line_per_field(
+    tmp_path, config, config_file, fixed_clock
+):
+    seed_slo_state(config)
+    result = run_readonly(tmp_path, "slo", "--config", str(config_file))
+    assert result.exit_code == 0, result.output
+    assert result.output == (
+        "approval_to_launch_p95_s: 3600\n"
+        "cycle_exit0_share: 0.5000\n"
+        "claimed_within_lease_share: 0.5000\n"
+        "stale_count: 1\n"
+        "window_days: 7\n"
+        "evidence: complete\n"
+        "lines_read: 5\n"
+        "skipped_lines: 0\n"
+        "files_read: audit.jsonl.2, audit.jsonl\n"
+        "oldest_line_ts: 2026-11-06T10:00:00Z\n"
+        "read_error: none\n"
+    )
+
+
+def test_slo_without_samples_prints_none_and_still_exits_0(
+    tmp_path, config, config_file, fixed_clock
+):
+    seed_store(config)  # a store and no audit file at all
+    result = run_readonly(tmp_path, "slo", "--config", str(config_file))
+    assert result.exit_code == 0, result.output
+    assert result.output.startswith(
+        "approval_to_launch_p95_s: none\n"
+        "cycle_exit0_share: none\n"
+        "claimed_within_lease_share: none\n"
+        "stale_count: 0\n"
+    )
+    assert "evidence: missing\n" in result.output
+    assert "files_read: none\n" in result.output
+    assert "oldest_line_ts: none\n" in result.output
+    assert not (config.state_dir / "audit.jsonl").exists()  # the reader created none
+
+
+def test_slo_never_takes_the_lock_or_changes_a_file(
+    tmp_path, config, config_file, fixed_clock
+):
+    seed_slo_state(config)
+    before = snapshot(tmp_path)
+    with config.state_dir.joinpath("lock").open("a") as held:
+        fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)  # a cycle holds the lock
+        for args in (["slo"], ["slo", "--json"]):
+            result = run(*args, "--config", str(config_file))
+            assert result.exit_code == 0, result.output
+        fcntl.flock(held, fcntl.LOCK_UN)
+    assert snapshot(tmp_path) == before
+
+
+def test_slo_exits_6_for_a_missing_store(tmp_path, config, config_file):
+    config.state_dir.mkdir()
+    result = run_readonly(tmp_path, "slo", "--config", str(config_file))
+    assert result.exit_code == 6
+    assert result.output == "issue-watch: store_missing\n"
+
+
+def test_slo_exits_6_for_an_invalid_store(tmp_path, config, config_file):
+    config.state_dir.mkdir()
+    (config.state_dir / "dispatch.json").write_text("{not json", encoding="utf-8")
+    result = run_readonly(tmp_path, "slo", "--json", "--config", str(config_file))
+    assert result.exit_code == 6
+    assert result.output == "issue-watch: store_invalid\n"
+
+
+@pytest.mark.skipif(os.geteuid() == 0, reason="root reads any file")
+def test_slo_exits_6_for_an_unreadable_store(tmp_path, config, config_file):
+    seed_store(config)
+    store_file = config.state_dir / "dispatch.json"
+    store_file.chmod(0)
+    try:
+        result = run_readonly(tmp_path, "slo", "--config", str(config_file))
+    finally:
+        store_file.chmod(0o600)
+    assert result.exit_code == 6
+    assert result.output == "issue-watch: store_invalid\n"
+
+
+def test_slo_exits_6_when_the_store_path_cannot_be_read_as_a_file(
+    tmp_path, config, config_file
+):
+    config.state_dir.mkdir()
+    (config.state_dir / "dispatch.json").mkdir()  # reading it raises OSError
+    result = run_readonly(tmp_path, "slo", "--config", str(config_file))
+    assert result.exit_code == 6
+    assert result.output == "issue-watch: store_invalid\n"
+
+
+def test_slo_exits_2_for_a_config_error_and_touches_nothing(tmp_path, config):
+    seed_slo_state(config)
+    path = write_config(tmp_path / "bad.json", config, schema_version=2)
+    result = run_readonly(tmp_path, "slo", "--config", str(path))
+    assert result.exit_code == 2
+    assert_fallback(result.output, "config_invalid")
+
+
 # -- AC-9: the retry command's first element, with PATH pinned (OQ-50) ---------
 
 
diff --git a/tests/issue_watch/test_no_text.py b/tests/issue_watch/test_no_text.py
index 46b24e796..87e47e424 100644
--- a/tests/issue_watch/test_no_text.py
+++ b/tests/issue_watch/test_no_text.py
@@ -83,6 +83,20 @@ CLOSED_KEYS = {
     | {"issue", "discovery_count", "clock_skew_s", "role_read_kind", "wait_s"},
 }
 FALLBACK_KEYS = {"kind", "ts", "host", "exit", "reason"}
+# The closed key set of ``slo --json``, written out here for the same reason.
+SLO_KEYS = {
+    "approval_to_launch_p95_s",
+    "cycle_exit0_share",
+    "claimed_within_lease_share",
+    "stale_count",
+    "window_days",
+    "lines_read",
+    "skipped_lines",
+    "files_read",
+    "oldest_line_ts",
+    "evidence",
+    "read_error",
+}
 
 
 def hostile_stderr(sign: str = "") -> str:
@@ -311,6 +325,12 @@ class Run:
     def status(self):
         self.command("status", "status")
         self.command("status --json", "status", "--json")
+        self.slo()
+
+    def slo(self):
+        """The read-only SLO report in both forms; it must exit 0 over a valid store."""
+        for label, args in (("slo", ("slo",)), ("slo --json", ("slo", "--json"))):
+            assert self.command(label, *args).exit_code == 0, label
 
     def check(self, skip: tuple[str, ...] = ()) -> None:
         assert_no_text(self.state_dir, self.outputs, self.spy, self.launcher, skip)
@@ -624,6 +644,7 @@ def test_rotated_audit_files_are_scanned_and_stay_clean(
     run.once(label="once 2")
     rotated = run.state_dir / "audit.jsonl.1"
     assert rotated.exists(), "the second cycle did not rotate the audit log"
+    run.slo()  # reads the rotated file too, and its padding line
     in_rotated = {
         json.loads(raw)["cycle_id"]
         for raw in rotated.read_text("utf-8").splitlines()
@@ -635,6 +656,46 @@ def test_rotated_audit_files_are_scanned_and_stay_clean(
     run.check()
 
 
+def test_slo_prints_only_the_closed_key_set_over_audit_lines_that_carry_text(
+    tmp_path, tmp_state, monkeypatch
+):
+    """Extra text keys and values on audit lines never reach ``slo`` output."""
+    run = Run(tmp_path, tmp_state, monkeypatch)
+    hostile_cycle = {
+        "kind": "cycle",
+        "ts": "2026-11-07T11:00:00Z",
+        "reason": "cycle_complete",
+        "exit": 0,
+        "dry_run": False,
+        "title": SENT,
+        "body": SENT,
+        "text": SENT,
+    }
+    hostile_decision = {
+        "kind": "decision",
+        "ts": "2026-11-07T10:00:00Z",
+        "reason": "launched",
+        "issue": 7,
+        "approved_at": "2026-11-07T09:55:00Z",
+        "dry_run": False,
+        "login": SENT,
+        "note": SENT,
+    }
+    (run.state_dir / "audit.jsonl").write_text(
+        "".join(json.dumps(ln) + "\n" for ln in (hostile_decision, hostile_cycle)),
+        encoding="utf-8",
+    )
+
+    run.slo()
+
+    report = json.loads(run.outputs["slo --json"])
+    assert set(report) == SLO_KEYS
+    assert report["lines_read"] == 2  # the lines were read, their text was not printed
+    assert report["files_read"] == ["audit.jsonl"]
+    for label, text in run.outputs.items():
+        assert STEM not in text.upper(), f"the canary reached {label}: {text!r}"
+
+
 # ==============================================================================
 # Errors and the crash line
 # ==============================================================================


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes tests only (tests/issue_watch/test_cli.py and tests/issue_watch/test_no_text.py). No production symbol changed. The tests call the slo verb (src/superclaude/cli/issue_watch/cli.py:256, Task 7) and cycle.slo_report (cycle.py:2393, Task 5). Dependents of the renamed test test_the_group_lists_exactly_the_six_commands__df06: none (a test function; Grep for the old name finds no other reference). EXPECTED_COMMANDS (test_cli.py:56) is used by the verb-list test and by the parametrised test_every_command_takes_the_shared_config_option, which now also covers `slo`. Run.status() in test_no_text.py now also calls the new Run.slo(); every scenario that already ran status therefore runs slo too, and Run.check() scans those outputs for the canary.
Orchestrator checks: ruff check and ruff format clean on both files; tests/issue_watch/test_cli.py plus test_no_text.py: 358 passed; the whole `uv run pytest tests/issue_watch -q`: 3971 passed. Mutation check (production file restored byte for byte): adding a `"title": "PWNED-TITLE"` key to the dict of cycle.slo_report fails 141 tests of test_cli.py, test_no_text.py and test_slo_helper.py. The unreadable-store test with mode 0 is skipped when the tests run as root (same as the existing status test); a second test uses a directory at dispatch.json to cover the same exit 6 as root.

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
