d3ae58460478a766ea7ea330fcafc698d7cb42c1
Review one task for spec compliance.

Task brief: ## Task 2: Add the two fixtures that fail today: a person's reply far before the end, with and without an open ask

In `tests/sweep/test_asks.py`, next to `test_a_short_session_behind_a_huge_fixed_record_is_known`, add two tests that use the file's helpers (`_text`, `_tail`, whose `pad` argument appends that many 1 KB filler records after the listed records) and patch the limits small (`TRANSCRIPT_TAIL` 64 KiB; `TRANSCRIPT_CHUNK` and `TRANSCRIPT_SCAN_CAP` with `raising=False` because they do not exist yet). Layout of both: first a fixed record of about 40 KiB (so the person's record is not at byte 0 and at least two chunks of earlier content remain), then a person's record, then `pad=100` (each filler record is a little over 1000 bytes, so about 110,000 bytes, which is more than the patched TAIL of 65,536 and less than the patched cap of 262,144; N6), so the person's record lies beyond the patched tail window and within the patched cap. The first test asserts through `read_transcript_tail` that `ask_coverage_unknown` is False and `tail_complete` is False. The second test places a `DECISION NEEDED:` assistant record right after the person's record and before the filler, and asserts that exactly that ask is in `asks` and `ask_coverage_unknown` is False. Both must fail on the unchanged code (the person's record, and in the second test the ask, lie outside the patched 64 KiB window, so today `ask_coverage_unknown` is True and `asks` is empty); save the failing run to `./artifacts/t2-red.log`.

Acceptance criteria:
- Two new test functions exist in `tests/sweep/test_asks.py`, named for the behavior (a reply far before the end reads as known; an open ask right after such a reply is found).
- `./artifacts/t2-red.log` shows both tests failing on the unchanged `probes.py` with an assertion on `ask_coverage_unknown` or on `asks` (not an `AttributeError`), and the other tests of that file still pass in the same run.
- No fixture in the two tests is longer than a few hundred KiB.

AC ids (in source order):
T2.AC1: Two new test functions exist in `tests/sweep/test_asks.py`, named for the behavior (a reply far before the end reads as known; an open ask right after such a reply is found).
T2.AC2: `./artifacts/t2-red.log` shows both tests failing on the unchanged `probes.py` with an assertion on `ask_coverage_unknown` or on `asks` (not an `AttributeError`), and the other tests of that file still pass in the same run.
T2.AC3: No fixture in the two tests is longer than a few hundred KiB.
Global constraints: - Scope: `src/superclaude/cli/sweep/probes.py`, one comment in `src/superclaude/cli/sweep/models.py`, `tests/sweep/`, `docs/user-guide/commands.md`, and this package's `./artifacts/`. Not `.claude/`, not `src/superclaude/core/WORKER-CONTRACT.md`, not `src/superclaude/cli/asks/`.
- The ask rules do not change: `detect_asks`, `has_human_reply`, `_tail_from_bytes` and its `ask_coverage_unknown` formula stay as they are. Only how many bytes are read above 4 MiB, and what is said when a bound stops the read, changes.
- A file up to `TRANSCRIPT_TAIL` (4 MiB, value unchanged) is read whole as PR 1259 does (decision D1 of the source): its `tail_complete` and `first_record_ts` do not change.
- Proposed values, to be measured and not promised: chunk 1 MiB, per-file byte cap 32 MiB. The 90 s sweep time budget (`Budget`) does not change.
- Tasks 2 to 7 edit files under `src/`, `tests/` or `docs/` and wait for the owner's go through COORD-IronClaude; Task 1 is read-only.
- Large-file tests patch the limits small with `monkeypatch.setattr(probes, ..., raising=False)` (for example `TRANSCRIPT_TAIL` 64 KiB, `TRANSCRIPT_CHUNK` 16 KiB, `TRANSCRIPT_SCAN_CAP` 256 KiB) so no test writes a file over a few hundred KiB; the real limits are pinned by `test_byte_limits_are_pinned`.
- Optional per-file cache keyed by path, size and mtime: not built here; the owner decides after Task 6 (recommended only if the 90 s budget is missed).
- No paid run. Gates: `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/`, `make test`, and the read-only sweep of Task 6.
- Delivery is outside the tasks: a separate branch from `origin/integration` named under the worktree rules, a pull request only through `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude (never SuperClaude-Org), no merge by the agent, no issue close, `.dev/tasks` staged, nothing under `.claude/`.
- The goal is per file: the scan-wide `ask_coverage.complete` stays False while any file is unknown or unscanned, whatever the cause, and this plan does not promise it becomes True. Found, not changed: coverage also counts other projects' transcripts (a separate decision for the owner).
- UNVERIFIED until Task 6 measures it: how many of the 345 transcripts over 4 MiB on this host (of 1,847 measured on 2026-12-11) become known, and the wall time.
Start sha: d3ae58460478a766ea7ea330fcafc698d7cb42c1
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t2-red.log b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t2-red.log
new file mode 100644
index 000000000..cbd271865
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-133632/artifacts/t2-red.log
@@ -0,0 +1,31 @@
+# command: uv run pytest tests/sweep/test_asks.py -q -p no:cacheprovider (unchanged probes.py)
+# started: 2026-12-11T17:09:13Z
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1142
+configfile: pyproject.toml
+plugins: benchmark-5.3.1, anyio-4.16.0, cov-7.1.0, superclaude-6.1.0
+collected 39 items
+
+tests/sweep/test_asks.py ...................................FF..         [100%]
+
+=================================== FAILURES ===================================
+_____ test_a_reply_far_before_the_end_of_a_long_transcript_reads_as_known ______
+tests/sweep/test_asks.py:530: in test_a_reply_far_before_the_end_of_a_long_transcript_reads_as_known
+    assert tail.ask_coverage_unknown is False
+E   AssertionError: assert True is False
+E    +  where True = TranscriptTail(path=PosixPath('/tmp/pytest-of-coder/pytest-120/test_a_reply_far_before_the_en0/11111111-2222-3333-4444...nknown=True, ask_coverage_excluded=False, start_ts=datetime.datetime(2026, 12, 2, 9, 59, tzinfo=datetime.timezone.utc)).ask_coverage_unknown
+______________ test_an_open_ask_right_after_a_far_reply_is_found _______________
+tests/sweep/test_asks.py:537: in test_an_open_ask_right_after_a_far_reply_is_found
+    assert [a.question for a in tail.asks] == ["ship it today?"]
+E   AssertionError: assert [] == ['ship it today?']
+E     
+E     Right contains one more item: 'ship it today?'
+E     Use -v to get more diff
+=========================== short test summary info ============================
+FAILED tests/sweep/test_asks.py::test_a_reply_far_before_the_end_of_a_long_transcript_reads_as_known
+FAILED tests/sweep/test_asks.py::test_an_open_ask_right_after_a_far_reply_is_found
+========================= 2 failed, 37 passed in 0.91s =========================
+# exit-code-of-pytest: 1
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index da3a4c5ad..c1f2c3d67 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -490,6 +490,54 @@ def test_a_short_session_behind_a_huge_fixed_record_is_known(tmp_path):
     assert (tail.tail_complete, tail.ask_coverage_unknown) == (False, True)
 
 
+def _far_reply_tail(tmp_path, monkeypatch, *, ask: bool):
+    """A person's reply about 110 KB before the end, behind a 40 KiB fixed record.
+
+    The limits are patched small so the fixture stays a few hundred KiB: the tail window is
+    64 KiB, so the reply lies beyond it, and the scan cap is 256 KiB, so the reply lies within
+    it. `TRANSCRIPT_CHUNK` and `TRANSCRIPT_SCAN_CAP` are new names, hence `raising=False`.
+    """
+    from superclaude.cli.sweep import probes
+
+    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", 64 * 1024)
+    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", 16 * 1024, raising=False)
+    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", 256 * 1024, raising=False)
+    records = [
+        {
+            "type": "attachment",
+            "sessionId": SID,
+            "timestamp": "2026-12-02T09:59:00.000Z",
+            "attachment": {"type": "instructions", "content": "i" * (40 * 1024)},
+        },
+        _text("user", "Use format A.", ts="2026-12-02T10:00:00.000Z"),
+    ]
+    if ask:
+        records.append(
+            _text(
+                "assistant",
+                "DECISION NEEDED: ship it today?",
+                ts="2026-12-02T10:01:00.000Z",
+            )
+        )
+    return _tail(tmp_path, records, pad=100)
+
+
+def test_a_reply_far_before_the_end_of_a_long_transcript_reads_as_known(
+    tmp_path, monkeypatch
+):
+    """Issue 1142: the last human reply lies beyond the tail window, so look further back for it."""
+    tail = _far_reply_tail(tmp_path, monkeypatch, ask=False)
+    assert tail.ask_coverage_unknown is False
+    assert tail.tail_complete is False  # the head of the file was not read
+
+
+def test_an_open_ask_right_after_a_far_reply_is_found(tmp_path, monkeypatch):
+    """An ask that lies beyond the tail window, after the last reply, is an open ask."""
+    tail = _far_reply_tail(tmp_path, monkeypatch, ask=True)
+    assert [a.question for a in tail.asks] == ["ship it today?"]
+    assert tail.ask_coverage_unknown is False
+
+
 def test_a_marker_copy_of_an_answered_bash_ask_does_not_come_back(tmp_path):
     """Codex P2 on PR 1111: answering the Bash ask settles its marker copy too."""
     said = _text(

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
