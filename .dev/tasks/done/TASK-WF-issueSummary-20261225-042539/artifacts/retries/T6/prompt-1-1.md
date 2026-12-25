87312ce418eae81d1b4cbe2acc3743178ec3b9af
Review one task for spec compliance.

Task brief: T6 (AC ids T6.AC1.. in the order of the bullets under 'Acceptance criteria:')

## Task 6: Label an unparseable reply of undeclared length as `network` (fault 4)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `post` (line 440): a reply with no `Content-Length` header and not sent in chunks is read until the connection closes, and Python's `http.client` raises nothing when it is cut off on the way, so the partial text fails to parse in `check_reply` (line 474) and the filing reads `bad_reply`. Inside `exchange`, after the body is read: when the reply declares no length and is not chunked, and the body is not valid JSON (catch `ValueError`, so a cut inside a multi-byte character counts too, review finding F2), raise `http.client.IncompleteRead(b"")`, which `_reason` (line 495) already turns into `network`. The exception carries no reply text. State the limit in a one-line comment there: for such a reply a cut-off and a complete but malformed body cannot be told apart, so both read as `network`; a reply that declares its length or is chunked keeps `bad_reply` for a malformed body.

Add a test in `tests/skills/test_issue_jev_trial.py` next to `test_a_reply_cut_off_partway_is_a_network_error` (line 567), built the same way with the stand-in server's raw-reply hook: send a status line and headers without `Content-Length` and without chunking, half of a JSON body, then close the connection. Add a second new test through the same hook (review finding F2): the same kind of reply, but with the whole valid body that `_good(request)` builds.

Acceptance criteria:
- A reply of undeclared length that is cut off partway is recorded as `not_run` with reason `network`, and its text reaches no file.
- A complete, valid reply of undeclared length is still read as `ok` (checked by the second new test, review finding F2), and a malformed reply with a declared length still reads `bad_reply`: the parametrized `test_the_first_failure_ends_the_filing` (line 523) and `test_a_good_reply_stores_scores_list_and_figures` (line 412) pass unchanged.
- The cut-off test fails before the change (reason `bad_reply`) and passes after, and the complete-reply test passes both before and after (review finding F2); runs saved as `./artifacts/t6-red.log` and `./artifacts/t6-green.log`. This is the first reproduction of a fault confirmed by reading only.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:1110
Global constraints: - Trial state: the Jev trial of issue 1728 is NOT switched on (it waits for the owner; coordinator direction of 2026-12-25, and the accuracy check found no trial folder). This fix therefore lands before the trial starts and changes no behaviour partway through its 20 filings.
- Never run the `arm`, `start`, `send` or `report` command of the script against the real trial folder (`.dev/issues/1728/jev-trial/` of the main checkout), and make no call to the Jev service. Tests use pytest temporary folders and the local stand-in server that the test file already has (`Fake`, fixture `fake`).
- Only two files change: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` and `tests/skills/test_issue_jev_trial.py`. The script stays standard library only. `TARGET = 20` is not changed (`tests/skills/test_decide_pipeline_suite.py` pins it).
- Every fault gets a failing-first test: write the test, see it fail on the unchanged script, then fix. Two faults (the cut-off reply of Task 6 and the repeated position number of Task 3) were confirmed by reading only, so their failing run is the first proof that they exist; save each failing run and each passing run under `./artifacts/`.
- No fault is recorded as accepted: all eight are fixed. The one stated limit is in Task 6.
- Never write a real secret or key value into a test, a comment or a report; tests use the placeholder key the test file already uses.
- The machine is busy: while building, run only `uv run pytest tests/skills/test_issue_jev_trial.py`. Use `uv` for every Python command.
- Fix the root cause once in the shared function; keep the existing error handling and the existing status words that other tests pin.
Start sha: 87312ce418eae81d1b4cbe2acc3743178ec3b9af
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
index a567e71e5..51706dc02 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
@@ -457,7 +457,16 @@ def post(url: str, key: str, body: bytes, timeout: float) -> bytes:
     def exchange() -> None:
         try:
             with opener.open(request, timeout=timeout) as reply:
-                done.append((reply.read(), None))  # a cut-off body raises
+                raw = reply.read()  # a cut-off body of declared length raises
+                coding = reply.headers.get("Transfer-Encoding", "").lower()
+                if reply.headers.get("Content-Length") is None and coding != "chunked":
+                    # Limit: with no declared length a cut-off body and a complete
+                    # but malformed one look the same, so both read as "network".
+                    try:
+                        json.loads(raw)
+                    except ValueError:  # also a cut inside a multi-byte character
+                        raise http.client.IncompleteRead(b"") from None
+                done.append((raw, None))
         except Exception as error:
             done.append((None, error))
 
diff --git a/tests/skills/test_issue_jev_trial.py b/tests/skills/test_issue_jev_trial.py
index afb37aeca..ccd9e2f42 100644
--- a/tests/skills/test_issue_jev_trial.py
+++ b/tests/skills/test_issue_jev_trial.py
@@ -586,6 +586,31 @@ def test_a_reply_cut_off_partway_is_a_network_error(tmp_path, fake):
     assert (case.read()["reason"], case.read()["requests_sent"]) == ("network", 1)
 
 
+UNDECLARED = b"HTTP/1.1 200 OK\r\nConnection: close\r\n\r\n"  # no length, not chunked
+
+
+def test_a_cut_off_reply_of_undeclared_length_is_a_network_error(tmp_path, fake):
+    def cut(out):  # ends inside a two-byte character when the connection closes
+        out.write(UNDECLARED + b'{"model": "Reply-mark \xc3')
+
+    fake.answer = lambda _n, _request: cut
+    case = _job(tmp_path, issues=3)
+    jev.run_job(case.job)
+    assert (case.read()["reason"], case.read()["requests_sent"]) == ("network", 1)
+    stored = b"".join(p.read_bytes() for p in case.store.rglob("*") if p.is_file())
+    assert b"Reply-mark" not in stored
+
+
+def test_a_complete_reply_of_undeclared_length_is_still_read(tmp_path, fake):
+    def whole(request):
+        return lambda out: out.write(UNDECLARED + _good(request)[1])
+
+    fake.answer = lambda _n, request: whole(request)
+    case = _job(tmp_path, issues=3)
+    jev.run_job(case.job)
+    assert (case.read()["status"], case.read()["requests_sent"]) == ("ok", 1)
+
+
 def test_a_network_error_is_not_run(tmp_path, fake, monkeypatch):
     with socket.socket() as free:
         free.bind(("127.0.0.1", 0))

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t6-green.log (package path ./artifacts/t6-green.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 126 items / 94 deselected / 32 selected

tests/skills/test_issue_jev_trial.py::test_a_good_reply_stores_scores_list_and_figures PASSED [  3%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_402-1000] PASSED [  6%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_429-1000] PASSED [  9%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_529-1000] PASSED [ 12%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-http_302-1000] PASSED [ 15%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_0] PASSED [ 18%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_1] PASSED [ 21%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_2] PASSED [ 25%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_3] PASSED [ 28%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_4] PASSED [ 31%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_5] PASSED [ 34%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-1000_6] PASSED [ 37%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[<lambda>-bad_reply-2000] PASSED [ 40%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[reply-bad_reply-2000_0] PASSED [ 43%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[reply-bad_reply-2000_1] PASSED [ 46%]
tests/skills/test_issue_jev_trial.py::test_the_first_failure_ends_the_filing[reply-bad_reply-2000_2] PASSED [ 50%]
tests/skills/test_issue_jev_trial.py::test_a_slow_reply_is_a_timeout PASSED [ 53%]
tests/skills/test_issue_jev_trial.py::test_headers_that_trickle_in_are_cut_off PASSED [ 56%]
tests/skills/test_issue_jev_trial.py::test_a_reply_cut_off_partway_is_a_network_error PASSED [ 59%]
tests/skills/test_issue_jev_trial.py::test_a_cut_off_reply_of_undeclared_length_is_a_network_error PASSED [ 62%]
tests/skills/test_issue_jev_trial.py::test_a_complete_reply_of_undeclared_length_is_still_read PASSED [ 65%]
tests/skills/test_issue_jev_trial.py::test_a_network_error_is_not_run PASSED [ 68%]
tests/skills/test_issue_jev_trial.py::test_plain_http_ignores_any_proxy PASSED [ 71%]
tests/skills/test_issue_jev_trial.py::test_an_echoed_key_and_issue_text_reach_no_file_or_output PASSED [ 75%]
tests/skills/test_issue_jev_trial.py::test_the_sender_that_finishes_the_twentieth_record_reports PASSED [ 78%]
tests/skills/test_issue_jev_trial.py::test_start_returns_while_the_service_holds_its_reply PASSED [ 81%]
tests/skills/test_issue_jev_trial.py::test_the_sender_has_its_own_session_and_no_output PASSED [ 84%]
tests/skills/test_issue_jev_trial.py::test_the_first_arm_returns_while_the_service_holds_its_reply PASSED [ 87%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-wrong_ranking] PASSED [ 90%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-bad_reply0] PASSED [ 93%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-bad_reply1] PASSED [ 96%]
tests/skills/test_issue_jev_trial.py::test_a_failed_check_writes_no_settings_and_is_not_rerun[reply-bad_reply2] PASSED [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 32 passed, 94 deselected, 1 warning in 3.73s =================
rc=0

New untracked file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-042539/artifacts/t6-red.log (package path ./artifacts/t6-red.log), full contents:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1742/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1742
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 126 items / 124 deselected / 2 selected

tests/skills/test_issue_jev_trial.py::test_a_cut_off_reply_of_undeclared_length_is_a_network_error FAILED [ 50%]
tests/skills/test_issue_jev_trial.py::test_a_complete_reply_of_undeclared_length_is_still_read PASSED [100%]

=================================== FAILURES ===================================
_________ test_a_cut_off_reply_of_undeclared_length_is_a_network_error _________
/home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/skills/test_issue_jev_trial.py:599: in test_a_cut_off_reply_of_undeclared_length_is_a_network_error
    assert (case.read()["reason"], case.read()["requests_sent"]) == ("network", 1)
E   AssertionError: assert ('bad_reply', 1) == ('network', 1)
E     
E     At index 0 diff: 'bad_reply' != 'network'
E     
E     Full diff: (-: missing in left side, +: extra in left side)
E       (
E     -     'network',
E     +     'bad_reply',
E           1,
E       )
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1742/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1742
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/skills/test_issue_jev_trial.py::test_a_cut_off_reply_of_undeclared_length_is_a_network_error
============ 1 failed, 1 passed, 124 deselected, 1 warning in 0.55s ============
rc=1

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
