ee6fa37a0d94cf1926d8e2703b2d8b90fea587ec
Review one task for spec compliance.

Task brief: ## Task 5: Add the id maker, the mismatch and local-refusal outcomes and the operation_id keyword to launch.py

Depends on: Task 1

In `src/superclaude/cli/issue_watch/launch.py`: add `import secrets`; add a strict pattern constant `ORCA_ID_PATTERN` next to `OPERATION_ID_PATTERN` (line 108) with the same text as the one in `predicates.py` (`launch.py` may not import `predicates`: `tests/issue_watch/test_module_boundaries.py` lets it import only `runner`); add `new_operation_id(now: datetime, entropy=...) -> str`. `now` must be an aware datetime or `ValueError`; milliseconds come from integer arithmetic on `timedelta` (never `timestamp() * 1000`); the id is `str(ms)` with no zero padding, a dash, then `entropy()` (default `secrets.token_hex(16)`); the result is checked against the strict pattern and `ValueError` is raised on a miss, so a time before 2001-09-09 (12 digits) or after 2286 (14 digits) fails instead of being padded. Add a constant for the local-refusal sentence `This host cannot replay` next to `OP_UNKNOWN_TEXT` (line 121). Add `operation_id_mismatch` and `replay_refused_locally` to `LAUNCH_DETAILS` (line 150; `LaunchOutcome.__post_init__` at line 407 raises for a detail outside the set). Add the keyword-only `operation_id: str | None = None` after `timeout` to `Launcher.launch` (line 445) and `OrcaLauncher.launch` (line 572): when set the argv is `retry_argv(orca, worktree, prompt, operation_id)` (14 elements, the id before `--json`), when None it is `launch_argv` (12 elements). Give `outcome_of` (line 502) the keyword `sent_id=None`: with None it is unchanged; with an id sent, after the existing `spawn_error` and `timed_out` rules, (a) the text `OP_UNKNOWN_TEXT` and the local-refusal sentence both present with a non-zero exit gives `unknown` with detail `replay_refused_locally` and no id, then the existing rules run, and finally (b) an exit-0 reply whose id differs from `sent_id` gives `unknown` with detail `operation_id_mismatch` and id None. `OrcaLauncher.launch` passes `sent_id=operation_id`. Leave `launch_argv`, `retry_argv`, `retry_outcome_of`, `OPERATION_ID_PATHS` and `AUTO_RETRY_ALLOWED` unchanged. Tests go in `tests/issue_watch/test_launch.py`.

Acceptance criteria:
T5.AC1: `new_operation_id` with a fixed aware `now` and a fixed entropy returns the exact expected string (for example `1796995800123-0123456789abcdef0123456789abcdef` for 2026-12-11T13:30:00.123Z); a 12-digit time, a 14-digit time, a naive datetime and an entropy that is not 32 lowercase hex digits each raise `ValueError`.
T5.AC2: `OrcaLauncher.launch` over a scripted `FakeRunner` runs exactly `retry_argv(...)` (14 elements) when an id is given and exactly `launch_argv(...)` (12 elements) when none is, with `cwd` equal to the worktree and the timeout unchanged.
T5.AC3: `outcome_of(result, sent_id=...)` is tested for a matching id (`launched`), a missing id, a malformed id, a mismatched id (`unknown`, detail `operation_id_mismatch`, id None), the local refusal sentence (`unknown`, detail `replay_refused_locally`), the same refusal sentence with a different wording (ordinary `unknown`/`op_unknown`) and a timeout (`unknown`/`timeout`); with `sent_id` None every existing result is unchanged.
T5.AC4: A test pins that `launch.ORCA_ID_PATTERN.pattern` equals `predicates.ORCA_ID_PATTERN.pattern`; the existing 12-element tests (`tests/issue_watch/test_launch.py:251-268`, `:1137`) and `tests/issue_watch/test_module_boundaries.py` pass unchanged.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: ee6fa37a0d94cf1926d8e2703b2d8b90fea587ec
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/launch.py b/src/superclaude/cli/issue_watch/launch.py
index 6592bd9a1..b95f7be3c 100644
--- a/src/superclaude/cli/issue_watch/launch.py
+++ b/src/superclaude/cli/issue_watch/launch.py
@@ -13,9 +13,11 @@ from __future__ import annotations
 import json
 import os
 import re
+import secrets
 import shutil
 from collections.abc import Callable
 from dataclasses import dataclass
+from datetime import datetime, timedelta, timezone
 from pathlib import Path
 from typing import Literal, Protocol
 
@@ -108,6 +110,11 @@ PIPELINE_ARGS = {
 OPERATION_ID_PATTERN = re.compile(r"^[A-Za-z0-9._:-]{1,128}$")
 """Operation ids that may be stored and printed in a retry command (design 9.2)."""
 
+# A copy of ``predicates.ORCA_ID_PATTERN``: this module may import only ``runner``
+# (``test_module_boundaries``), so a test pins the two pattern texts as equal.
+ORCA_ID_PATTERN = re.compile(r"^\d{13}-[0-9a-f]{32}$", re.ASCII)
+"""Orca's operation-id shape: 13 digits of UTC milliseconds, a dash, 32 lowercase hex."""
+
 # Key paths of the operation id in Orca's launch reply: the success reply first,
 # then the error reply. The first path is VERIFIED by the live test of 2026-12-02
 # (U2: ``result.operationId``, pinned by ``fixtures/captured/orca_launch_success.json``).
@@ -121,6 +128,10 @@ OPERATION_ID_PATHS: tuple[tuple[str, ...], ...] = (
 OP_UNKNOWN_TEXT = "agent_session_operation_unknown"
 """Orca's error code for a launch whose reply was lost (C16, UNVERIFIED)."""
 
+LOCAL_REFUSAL_TEXT = "This host cannot replay"
+"""The sentence of Orca's local replay refusal, thrown before any host call (UNVERIFIED
+as stable: source-read only). A changed wording leaves an ordinary ``op_unknown``."""
+
 AUTO_RETRY_ALLOWED = False
 """The retry gate (W11): while False the cycle never replays an ``unknown`` launch.
 No config key or environment variable is the switch, because the config directory is
@@ -157,6 +168,8 @@ LAUNCH_DETAILS: frozenset[str] = frozenset(
         "no_operation_id",
         "operation_id_invalid",
         "op_unknown",
+        "operation_id_mismatch",
+        "replay_refused_locally",
     }
 )
 """The fixed set of ``LaunchOutcome.detail`` values."""
@@ -268,6 +281,27 @@ def retry_argv(
     return [*argv[:-1], "--retry-launch", operation_id, argv[-1]]
 
 
+_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
+
+
+def new_operation_id(
+    now: datetime, entropy: Callable[[], str] = lambda: secrets.token_hex(16)
+) -> str:
+    """Return a watcher-made operation id: UTC milliseconds, a dash, 32 hex digits.
+
+    Raises ``ValueError`` for a naive ``now`` and for any id that misses
+    ``ORCA_ID_PATTERN``: a time before 2001-09-09 or after 2286 is refused, not
+    padded. The milliseconds use integer arithmetic, never ``timestamp() * 1000``.
+    """
+    if now.utcoffset() is None:
+        raise ValueError("now must be an aware datetime")
+    millis = (now - _EPOCH) // timedelta(milliseconds=1)
+    operation_id = f"{millis}-{entropy()}"
+    if ORCA_ID_PATTERN.fullmatch(operation_id) is None:
+        raise ValueError("the operation id fails the Orca id pattern")
+    return operation_id
+
+
 def _json_object(text: str) -> dict | None:
     """Return ``text`` parsed as a JSON object, or None for anything else."""
     try:
@@ -443,9 +477,18 @@ class Launcher(Protocol):
     """Starts one claim session and reports the outcome; writes no state."""
 
     def launch(
-        self, orca: str, worktree: Path, prompt: str, timeout: float
+        self,
+        orca: str,
+        worktree: Path,
+        prompt: str,
+        timeout: float,
+        *,
+        operation_id: str | None = None,
     ) -> LaunchOutcome:
-        """Launch ``prompt`` in ``worktree`` with ``orca`` within ``timeout``."""
+        """Launch ``prompt`` in ``worktree`` with ``orca`` within ``timeout``.
+
+        A given ``operation_id`` is sent as ``--retry-launch <id>``.
+        """
         ...
 
     def retry(
@@ -499,17 +542,27 @@ def _unknown(result: CommandResult, detail: str) -> LaunchOutcome:
     return LaunchOutcome("unknown", _unknown_id(result), detail)
 
 
-def outcome_of(result: CommandResult) -> LaunchOutcome:
+def outcome_of(result: CommandResult, *, sent_id: str | None = None) -> LaunchOutcome:
     """Map one launch ``CommandResult`` to a ``LaunchOutcome`` (design 629-634).
 
     Anything short of exit 0 with a JSON object carrying a valid operation id is
     ``unknown``; the ``agent_session_operation_unknown`` text anywhere in stdout
     or stderr is ``unknown`` even when an id is present (OQ-40).
+
+    With ``sent_id`` set (the watcher sent ``--retry-launch <id>``): that code
+    together with ``LOCAL_REFUSAL_TEXT`` and a non-zero exit is the host's local
+    refusal, ``unknown``/``replay_refused_locally`` with no id; and an exit-0 reply
+    whose id differs from ``sent_id`` is ``unknown``/``operation_id_mismatch`` with
+    no id (the saved id is the one worth keeping).
     """
     if result.spawn_error is not None:
         return LaunchOutcome("spawn_error", None, "spawn_error")
     if result.timed_out:
         return _unknown(result, "timeout")
+    if sent_id is not None and result.returncode != 0:
+        text = result.stdout + result.stderr
+        if OP_UNKNOWN_TEXT in text and LOCAL_REFUSAL_TEXT in text:
+            return LaunchOutcome("unknown", None, "replay_refused_locally")
     if OP_UNKNOWN_TEXT in result.stdout or OP_UNKNOWN_TEXT in result.stderr:
         return _unknown(result, "op_unknown")
     if result.returncode != 0:
@@ -522,6 +575,8 @@ def outcome_of(result: CommandResult) -> LaunchOutcome:
         return _unknown(result, "no_operation_id")
     if not isinstance(value, str) or not _valid_id(value):
         return _unknown(result, "operation_id_invalid")
+    if sent_id is not None and value != sent_id:
+        return LaunchOutcome("unknown", None, "operation_id_mismatch")
     return LaunchOutcome("launched", value, "ok")
 
 
@@ -570,18 +625,30 @@ class OrcaLauncher:
         self._runner = runner
 
     def launch(
-        self, orca: str, worktree: Path, prompt: str, timeout: float
+        self,
+        orca: str,
+        worktree: Path,
+        prompt: str,
+        timeout: float,
+        *,
+        operation_id: str | None = None,
     ) -> LaunchOutcome:
         """Run the launch argv with ``cwd=worktree`` and map the reply.
 
         The only call in the package that passes ``cwd`` (DF-01, design 625), so
-        an operator retry from ``launch_cwd`` matches Orca's rule. Raises
-        ``ValueError`` for a prompt ``build_claim_prompt`` could not have built
-        or a timeout that is not a positive number.
+        an operator retry from ``launch_cwd`` matches Orca's rule. With an
+        ``operation_id`` the argv is ``retry_argv`` (14 elements), else
+        ``launch_argv`` (12). Raises ``ValueError`` for a prompt
+        ``build_claim_prompt`` could not have built, an id that fails
+        ``OPERATION_ID_PATTERN`` or a timeout that is not a positive number.
         """
-        argv = launch_argv(orca, worktree, prompt)
+        if operation_id is None:
+            argv = launch_argv(orca, worktree, prompt)
+        else:
+            argv = retry_argv(orca, worktree, prompt, operation_id)
         seconds = _check_timeout(timeout)
-        return outcome_of(self._runner.run(argv, seconds, cwd=str(worktree)))
+        result = self._runner.run(argv, seconds, cwd=str(worktree))
+        return outcome_of(result, sent_id=operation_id)
 
     def retry(
         self,
diff --git a/tests/issue_watch/test_launch.py b/tests/issue_watch/test_launch.py
index 81c58240c..c984a0ae7 100644
--- a/tests/issue_watch/test_launch.py
+++ b/tests/issue_watch/test_launch.py
@@ -10,6 +10,7 @@ import copy
 import inspect
 import json
 import shutil
+from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
 import pytest
@@ -24,6 +25,7 @@ from superclaude.cli.issue_watch.launch import (
     check_origin,
     find_orca,
     launch_argv,
+    new_operation_id,
     outcome_of,
     parse_origin,
     retry_argv,
@@ -1352,3 +1354,213 @@ def test_the_launcher_protocol_and_both_implementations_have_retry():
     params = ["self", "orca", "worktree", "prompt", "operation_id", "timeout"]
     assert list(inspect.signature(launch.Launcher.retry).parameters) == params
     assert list(inspect.signature(OrcaLauncher.retry).parameters) == params
+
+
+# --- watcher-made operation id (issue 1062, task 5) -----------------------------
+
+ENTROPY = "0123456789abcdef0123456789abcdef"
+NOW = datetime(2026, 12, 11, 13, 30, 0, 123000, tzinfo=timezone.utc)
+SENT = "1796995800123-" + ENTROPY
+OTHER = "1796995800124-" + ENTROPY
+REFUSAL = f"{OP_UNKNOWN}: This host cannot replay a launch it did not make"
+
+
+def test_the_launch_id_pattern_text_equals_the_predicates_one():
+    """launch.py may not import predicates, so its copy is pinned to the original."""
+    assert launch.ORCA_ID_PATTERN.pattern == predicates.ORCA_ID_PATTERN.pattern
+    assert launch.ORCA_ID_PATTERN.flags == predicates.ORCA_ID_PATTERN.flags
+
+
+def test_new_operation_id_returns_the_exact_string_for_a_fixed_time_and_entropy():
+    assert new_operation_id(NOW, lambda: ENTROPY) == SENT
+
+
+def test_new_operation_id_floors_microseconds_and_honours_the_offset():
+    plus_two = timezone(timedelta(hours=2))
+    now = datetime(2026, 12, 11, 15, 30, 0, 123999, tzinfo=plus_two)
+    assert new_operation_id(now, lambda: ENTROPY) == SENT
+
+
+def test_new_operation_id_default_entropy_is_32_random_hex_digits():
+    first, second = new_operation_id(NOW), new_operation_id(NOW)
+    assert launch.ORCA_ID_PATTERN.fullmatch(first)
+    assert first.startswith("1796995800123-")
+    assert first != second
+
+
+def test_new_operation_id_accepts_the_first_and_last_valid_milliseconds():
+    low = datetime(2001, 9, 9, 1, 46, 40, tzinfo=timezone.utc)
+    high = datetime(2286, 11, 20, 17, 46, 39, 999000, tzinfo=timezone.utc)
+    assert new_operation_id(low, lambda: ENTROPY) == "1000000000000-" + ENTROPY
+    assert new_operation_id(high, lambda: ENTROPY) == "9999999999999-" + ENTROPY
+
+
+@pytest.mark.parametrize(
+    "now",
+    [
+        datetime(2001, 9, 9, 1, 46, 39, 999000, tzinfo=timezone.utc),  # 12 digits
+        datetime(2286, 11, 20, 17, 46, 40, tzinfo=timezone.utc),  # 14 digits
+        datetime(2026, 12, 11, 13, 30, 0, 123000),  # naive
+    ],
+    ids=["12-digit", "14-digit", "naive"],
+)
+def test_new_operation_id_refuses_a_time_it_cannot_write_in_13_digits(now):
+    with pytest.raises(ValueError):
+        new_operation_id(now, lambda: ENTROPY)
+
+
+@pytest.mark.parametrize(
+    "entropy",
+    ["", ENTROPY[:-1], ENTROPY + "0", ENTROPY.upper(), "g" * 32, ENTROPY[:-1] + "\n"],
+    ids=["empty", "31", "33", "upper", "non-hex", "newline"],
+)
+def test_new_operation_id_refuses_entropy_that_is_not_32_lowercase_hex(entropy):
+    with pytest.raises(ValueError):
+        new_operation_id(NOW, lambda: entropy)
+
+
+def test_launch_details_gain_the_two_new_outcomes():
+    assert {"operation_id_mismatch", "replay_refused_locally"} <= launch.LAUNCH_DETAILS
+    LaunchOutcome("unknown", None, "operation_id_mismatch")
+    LaunchOutcome("unknown", None, "replay_refused_locally")
+
+
+def test_the_launch_method_takes_a_keyword_only_operation_id_after_timeout():
+    for cls in (launch.Launcher, OrcaLauncher):
+        params = inspect.signature(cls.launch).parameters
+        assert list(params) == [
+            "self",
+            "orca",
+            "worktree",
+            "prompt",
+            "timeout",
+            "operation_id",
+        ]
+        assert params["operation_id"].kind is inspect.Parameter.KEYWORD_ONLY
+        assert params["operation_id"].default is None
+
+
+def test_launch_with_an_id_runs_exactly_the_fourteen_element_retry_argv(
+    fake_runner, tmp_path
+):
+    argv = retry_argv(ORCA, tmp_path, PROMPT, SENT)
+    runner = fake_runner({tuple(argv): result(stdout=_id_reply(SENT))})
+    got = OrcaLauncher(runner).launch(ORCA, tmp_path, PROMPT, 120.0, operation_id=SENT)
+    assert got == LaunchOutcome("launched", SENT, "ok")
+    assert len(argv) == 14
+    assert argv[-3:] == ["--retry-launch", SENT, "--json"]
+    assert runner.calls == [(tuple(argv), str(tmp_path))]
+    assert runner.timeouts == [120.0]
+
+
+def test_launch_without_an_id_still_runs_the_twelve_element_launch_argv(
+    fake_runner, tmp_path
+):
+    argv = launch_argv(ORCA, tmp_path, PROMPT)
+    runner = fake_runner({tuple(argv): _success_result()})
+    OrcaLauncher(runner).launch(ORCA, tmp_path, PROMPT, 120.0)
+    OrcaLauncher(runner).launch(ORCA, tmp_path, PROMPT, 120.0, operation_id=None)
+    assert len(argv) == 12
+    assert runner.calls == [(tuple(argv), str(tmp_path))] * 2
+
+
+def test_launch_with_a_malformed_id_starts_nothing(fake_runner, tmp_path):
+    runner = fake_runner()
+    with pytest.raises(ValueError):
+        OrcaLauncher(runner).launch(
+            ORCA, tmp_path, PROMPT, 120.0, operation_id="bad id"
+        )
+    assert runner.calls == []
+
+
+def test_launch_maps_a_mismatched_reply_id_and_a_local_refusal_through_the_runner(
+    fake_runner, tmp_path
+):
+    argv = tuple(retry_argv(ORCA, tmp_path, PROMPT, SENT))
+    runner = fake_runner({argv: result(stdout=_id_reply(OTHER))})
+    got = OrcaLauncher(runner).launch(ORCA, tmp_path, PROMPT, 120.0, operation_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "operation_id_mismatch")
+    runner = fake_runner({argv: result(stderr=REFUSAL, returncode=1)})
+    got = OrcaLauncher(runner).launch(ORCA, tmp_path, PROMPT, 120.0, operation_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")
+
+
+def test_outcome_of_with_the_id_that_was_sent_is_launched():
+    got = outcome_of(result(stdout=_id_reply(SENT)), sent_id=SENT)
+    assert got == LaunchOutcome("launched", SENT, "ok")
+
+
+def test_outcome_of_a_missing_reply_id_with_an_id_sent_is_unknown():
+    got = outcome_of(result(stdout=_no_id_reply()), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "no_operation_id")
+
+
+def test_outcome_of_a_malformed_reply_id_with_an_id_sent_is_unknown():
+    got = outcome_of(result(stdout=_id_reply("bad id")), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "operation_id_invalid")
+
+
+@pytest.mark.parametrize("other", [OTHER, OP_ID], ids=["orca-shaped", "loose-shaped"])
+def test_outcome_of_a_different_reply_id_is_a_mismatch_with_no_id(other):
+    got = outcome_of(result(stdout=_id_reply(other)), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "operation_id_mismatch")
+
+
+def test_outcome_of_without_an_id_sent_never_reports_a_mismatch():
+    got = outcome_of(result(stdout=_id_reply(OTHER)))
+    assert got == LaunchOutcome("launched", OTHER, "ok")
+    assert outcome_of(result(stdout=_id_reply(OTHER)), sent_id=None) == got
+
+
+def test_outcome_of_the_local_refusal_sentence_is_its_own_unknown_detail():
+    got = outcome_of(result(stderr=REFUSAL, returncode=1), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")
+    got = outcome_of(result(stdout=REFUSAL, returncode=2), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")
+
+
+def test_outcome_of_the_local_refusal_keeps_no_id_even_when_the_text_holds_one():
+    stderr = json.dumps({"error": {"operation_id": SENT, "message": REFUSAL}})
+    got = outcome_of(result(stderr=stderr, returncode=1), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")
+
+
+def test_outcome_of_the_refusal_sentence_needs_an_id_sent():
+    got = outcome_of(result(stderr=REFUSAL, returncode=1))
+    assert got == LaunchOutcome("unknown", None, "op_unknown")
+
+
+def test_outcome_of_the_refusal_sentence_needs_a_non_zero_exit():
+    got = outcome_of(result(stderr=REFUSAL, returncode=0), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "op_unknown")
+
+
+def test_outcome_of_the_refusal_sentence_needs_the_operation_unknown_code():
+    got = outcome_of(
+        result(stderr="This host cannot replay a launch", returncode=1), sent_id=SENT
+    )
+    assert got == LaunchOutcome("unknown", None, "exit_nonzero")
+
+
+def test_outcome_of_a_different_refusal_wording_is_the_ordinary_op_unknown():
+    stderr = f"{OP_UNKNOWN}: this machine may not resend that launch"
+    got = outcome_of(result(stderr=stderr, returncode=1), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "op_unknown")
+
+
+def test_outcome_of_a_lost_reply_keeps_its_id_with_an_id_sent():
+    got = outcome_of(_unknown_result(), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", OP_ID, "op_unknown")
+
+
+def test_outcome_of_a_timeout_or_spawn_error_with_an_id_sent():
+    assert outcome_of(result(timed_out=True), sent_id=SENT) == LaunchOutcome(
+        "unknown", None, "timeout"
+    )
+    got = outcome_of(result(spawn_error="FileNotFoundError"), sent_id=SENT)
+    assert got == LaunchOutcome("spawn_error", None, "spawn_error")
+
+
+def test_outcome_of_a_timeout_that_printed_the_refusal_stays_a_timeout():
+    got = outcome_of(result(stderr=REFUSAL, timed_out=True), sent_id=SENT)
+    assert got == LaunchOutcome("unknown", None, "timeout")

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, word-boundary search of src/ and tests/ for each changed symbol; files in the touched set are left out):
- symbol outcome_of:
    tests/issue_watch/test_cycle.py:4159:        lambda: cycle.launch.outcome_of(command_result(timed_out=True)),
    tests/issue_watch/test_cycle.py:4164:        lambda: cycle.launch.outcome_of(command_result(stdout="not json")),
    tests/issue_watch/test_cycle.py:4169:        lambda: cycle.launch.outcome_of(command_result(returncode=1)),
    tests/issue_watch/test_cycle.py:4176:        lambda: cycle.launch.outcome_of(
    tests/issue_watch/test_cycle.py:4187:        lambda: cycle.launch.outcome_of(
    tests/issue_watch/conftest.py:469:    return launch.outcome_of(result(stdout=json.dumps(reply)))
    tests/issue_watch/conftest.py:475:    return launch.outcome_of(
    tests/issue_watch/conftest.py:482:    return launch.outcome_of(result(spawn_error="fake: no such file"))
- symbol LaunchOutcome:
    tests/issue_watch/test_no_text.py:35:from superclaude.cli.issue_watch.launch import LaunchOutcome, OrcaLauncher
    tests/issue_watch/test_no_text.py:290:def _launched_every_time(n: int) -> LaunchOutcome:
    tests/issue_watch/test_no_text.py:291:    return LaunchOutcome("launched", f"op-test-{n:04d}", "ok")
    tests/issue_watch/test_cycle.py:25:from superclaude.cli.issue_watch.launch import LaunchOutcome, RetryOutcome
    tests/issue_watch/test_cycle.py:4708:        lambda i: cycle.launch.LaunchOutcome("launched", f"op-s1-{i:04d}", "ok")
    tests/issue_watch/test_cycle.py:5178:def _numbered_launches(call_number: int) -> cycle.launch.LaunchOutcome:
    tests/issue_watch/test_cycle.py:5179:    return cycle.launch.LaunchOutcome("launched", f"op-d-{call_number:04d}", "ok")
    tests/issue_watch/test_cycle.py:5182:def _mixed_launches(call_number: int) -> cycle.launch.LaunchOutcome:
    tests/issue_watch/test_cycle.py:7419:def _lost(n: int = 9) -> LaunchOutcome:
    tests/issue_watch/test_cycle.py:7421:    return LaunchOutcome("unknown", _op(n), "timeout")
    tests/issue_watch/conftest.py:19:    LaunchOutcome,
    tests/issue_watch/conftest.py:259:    ``outcomes`` is a list of ``LaunchOutcome`` consumed in call order, or a
    tests/issue_watch/conftest.py:260:    callable ``(call_number) -> LaunchOutcome`` with ``call_number`` starting at
    tests/issue_watch/conftest.py:273:        outcomes: list[LaunchOutcome] | Callable[[int], LaunchOutcome] | None = None,
    tests/issue_watch/conftest.py:296:    ) -> LaunchOutcome:
    tests/issue_watch/conftest.py:466:def launched_outcome() -> LaunchOutcome:
    tests/issue_watch/conftest.py:472:def unknown_outcome() -> LaunchOutcome:
    tests/issue_watch/conftest.py:480:def spawn_error_outcome() -> LaunchOutcome:
    tests/issue_watch/conftest.py:485:def _launched_every_time(call_number: int) -> LaunchOutcome:
    tests/issue_watch/conftest.py:486:    return LaunchOutcome("launched", f"op-test-{call_number:04d}", "ok")
- symbol LAUNCH_DETAILS:
- symbol OrcaLauncher:
    src/superclaude/cli/issue_watch/cli.py:31:from .launch import MAX_ISSUE_NUMBER, OrcaLauncher, find_orca
    src/superclaude/cli/issue_watch/cli.py:72:        launcher=OrcaLauncher(runner),
    tests/issue_watch/test_no_text.py:35:from superclaude.cli.issue_watch.launch import LaunchOutcome, OrcaLauncher
    tests/issue_watch/test_no_text.py:286:    real_launcher: bool = False  # True: launch through OrcaLauncher over the spy
    tests/issue_watch/test_no_text.py:310:            deps = dataclasses.replace(deps, launcher=OrcaLauncher(self.spy))
    tests/issue_watch/test_no_text.py:850:        return dataclasses.replace(deps, runner=spy, launcher=OrcaLauncher(spy))
    tests/issue_watch/test_cli.py:995:    assert isinstance(deps.launcher, launch.OrcaLauncher)
    tests/issue_watch/test_cli.py:2159:    monkeypatch.setattr(cli.OrcaLauncher, "launch", never)
    tests/issue_watch/test_security_invariants.py:41:    OrcaLauncher,
    tests/issue_watch/test_security_invariants.py:241:# The cycle harness: a GhWorld over a real store and a real OrcaLauncher, so the
    tests/issue_watch/test_security_invariants.py:425:    deps = world.deps(root, store, launcher=OrcaLauncher(world.runner))
    tests/issue_watch/test_security_invariants.py:535:    real_launcher = OrcaLauncher(runner)
    tests/issue_watch/test_security_invariants.py:1211:# is ``FakeLauncher`` or a real ``OrcaLauncher`` over a scripted ``FakeRunner``.
    tests/issue_watch/test_security_invariants.py:1305:    deps = world.deps(tmp_path, tmp_state, launcher=OrcaLauncher(orca))
    tests/issue_watch/test_cycle.py:7398:# the launcher is ``FakeLauncher`` (or ``OrcaLauncher`` over a scripted ``FakeRunner``).
    tests/issue_watch/test_cycle.py:7678:    res, _ = _run(tmp_path, tmp_state, world, launcher=cycle.launch.OrcaLauncher(orca))
    tests/issue_watch/test_cycle.py:8333:    launcher = cycle.launch.OrcaLauncher(FakeRunner({argv: reply}))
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
