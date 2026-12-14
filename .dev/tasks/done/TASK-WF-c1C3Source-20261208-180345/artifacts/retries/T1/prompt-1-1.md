34c1af34d5f2f541fc830aada7c9f4b814468344
Review one task for spec compliance.

Task brief: (task id T1; AC ids T1.AC1.. in the order of the Acceptance criteria bullets)
## Task 1: Read transcripts up to 4 MiB whole, with the fixture that reproduces the evidence

Source requirements R1 and R2. In `src/superclaude/cli/sweep/probes.py` change `TRANSCRIPT_TAIL = 256 * 1024` to `4 * 1024 * 1024` (same name, same rule over the window: a larger file is cut at the window, the first partial line is dropped and `tail_complete` is False); update the comment of that constant and the docstring of `read_transcript_tail` ("The last 256 KiB ...") so they state the new value, and the comment on `TranscriptTail.first_record_ts` in `src/superclaude/cli/sweep/models.py` ("for a file over 256 KiB") so it says "over the window". Nothing else in the sweep changes.

Write the new test first, run it against the old value, and save that failing output to `./artifacts/t1-before.log`: in `tests/sweep/test_asks.py` add a test (name it for the shape, for example `test_a_short_session_behind_a_huge_fixed_record_is_known`) that builds a transcript whose first record is one human `user` record, then an `attachment` record of type `instructions` padded to 300 KiB (over the old window, under the new one), then two `assistant` text records (no human record after the padded record), and asserts `tail_complete is True` and `ask_coverage_unknown is False`; a second case of the same test pads that `instructions` record to `TRANSCRIPT_TAIL + 1` bytes and asserts `tail_complete is False` and `ask_coverage_unknown is True`, so the rule over the window is shown unchanged.

Tests that state or build around the old value change as named (re-grep for `256` and `TRANSCRIPT_TAIL` first): in `tests/sweep/test_probes_allowlist.py`, `test_byte_limits_are_pinned` (asserts `probes.TRANSCRIPT_TAIL == 4 * MIB`), `test_transcript_tail_boundary` (builds `256 * KIB + delta`: build it from `probes.TRANSCRIPT_TAIL + delta`), and `test_read_transcript_tail_first_record_ts_over_256k` (its records must exceed the window: build them from `probes.TRANSCRIPT_TAIL` and drop "256k" from its name); in `tests/sweep/test_asks.py`, `test_a_cut_tail_is_known_only_when_a_person_replied_in_it` (its 120 records of 4000 bytes are no longer over the window: size them from `TRANSCRIPT_TAIL`) and `test_ask_cut_off_by_the_first_line_drop_yields_no_ask_and_keeps_tail_incomplete` (it already scales with `TRANSCRIPT_TAIL`: keep it passing). Dependents that must keep working: `_read_transcripts` and `_transcript` in `probes.py`; `_join_path_b` in `src/superclaude/cli/sweep/classify.py`, which reads `tail_complete` and `first_record_ts` (a transcript between 256 KiB and the window now joins on its true first record time); the copies of `ask_coverage_unknown` in `classify.py` and the unknown-row lists in `src/superclaude/cli/sweep/report.py`; and the tests that call `read_transcript_tail`, namely the truncated and unreadable ones in `tests/sweep/test_classify.py` and `tests/sweep/test_terminal_ask.py`.

Acceptance criteria:
- `./artifacts/t1-before.log` shows case 1 of the new test failing on the old 256 KiB value, with both `tail_complete is False` and `ask_coverage_unknown is True` observed (the old window cuts the human record off, so coverage reads unknown).
- `TRANSCRIPT_TAIL` in `src/superclaude/cli/sweep/probes.py` is `4 * 1024 * 1024`, `test_byte_limits_are_pinned` asserts it, and the new test passes for both of its cases.
- The tests named above are changed to follow the constant, none is deleted, and `uv run pytest tests/sweep -q` passes.
- No other behaviour of `read_transcript_tail` changed: the file under the window is read whole, the file over it is cut with the first partial line dropped (`test_transcript_tail_boundary` shows both sides of the new boundary).
Global constraints: - Scope: `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/models.py` (a comment), `src/superclaude/cli/asks/relay.py` (one additive summary key), `tests/sweep/`, `tests/asks/`, `tests/paid/`, `docs/user-guide/commands.md` and this package. `src/superclaude/core/WORKER-CONTRACT.md` stays as it is (its S14 rule, "a cut tail is known only when a person's reply is in it", is unchanged). No `.claude/` path is edited or staged; the one permitted `.claude/` write is `make sync-dev`, which rewrites only gitignored `.claude/` copies and stages nothing, and only when `make test` fails on the stale-copy check (Task 5).
- Tasks 1 to 5 are free: no model call, no spend. Task 6 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the repo default caps of `tests/paid/budget.py` apply (25 USD, 22 USD admission, 600 calls, 540 admission, at most 2 failed cases) and no `IRONCLAUDE_PAID_*` cap variable is set.
- Task 6 runs C0 to C6 once and is never repeated: no second run to chase a green result, and a failed case is a finding.
- The work goes on branch `ironbelly/issue-1142-c1c3` (from `origin/integration`). The executor commits nothing and opens no pull request. After Task 6, outside the executor, the pull request is opened with `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude; its commit also holds the untracked evidence folders `.dev/issues/1142/` and `.dev/reflect/pre-briefFixSource-20261208152948/` and this plan's own review output; `.dev/tasks` is staged; no merge, no issue close, no tag.
- This changes a documented product limit (the 256 KiB window is a value "proposed (DESIGN 17 open item 19)"), so the owner may prefer another design; the plan is implemented only on the coordinator's go.
- UNVERIFIED until settled: that a 4 MiB window keeps one sweep inside its 90 s budget (Task 3); that C1's own relay pass was `coverage-unknown` for the same reason (its summary was never saved; Task 5 saves it); that with a complete scan C1 reaches `reply_observed` and C3 passes (Task 6); and whether the wider-than-asks coverage scope, recorded in the source and not fixed here, hits a real coordinator.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
Start sha: 34c1af34d5f2f541fc830aada7c9f4b814468344
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index b60cef6d0..cc1685318 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -231,7 +231,7 @@ class TranscriptTail:
     readable: bool
     last_record_ts: datetime | None
     # Earliest timestamp among the complete records in the tail; for a file over
-    # 256 KiB this is not the session start.
+    # the window this is not the session start.
     first_record_ts: datetime | None
     # True when the read began at byte 0, so the first complete record is the file's first.
     tail_complete: bool
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 5bfa62841..5ff3d42b4 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -111,7 +111,9 @@ ORCA_VERSION_FILE = Path("/opt/Orca/resources/app.asar.unpacked/out/package.json
 OUTPUT_LIMIT = 8 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
 CONTRACT_LIMIT = LEDGER_LIMIT = 1024 * 1024  # proposed (DESIGN 17 open item 19)
 LEDGER_SPLIT = 512 * 1024  # proposed (DESIGN 17 open item 19)
-TRANSCRIPT_TAIL = 256 * 1024  # proposed (DESIGN 17 open item 19)
+# 4 MiB of a transcript tail (was 256 KiB, issue 1142): a current session starts with about 1 MB
+# of fixed records, so a smaller window cut every short session and hid its human reply.
+TRANSCRIPT_TAIL = 4 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
 # Bounds on the Orca worker reads, all in one place (issue 590). The worker list is read in
 # pages of ``WORKER_LIST_PAGE`` (100) workers, at most ``WORKER_LIST_MAX_PAGES`` (50) pages per
 # Run; ``SHOW_THREADS`` (5) threads read the ``worker-show`` replies; ``Budget.__init__`` allows
@@ -995,7 +997,7 @@ def _transcript(
 
 
 def read_transcript_tail(path: Path, root: Path | None = None) -> TranscriptTail:
-    """The last 256 KiB of a transcript, first partial line dropped (DESIGN 7.1)."""
+    """The last 4 MiB of a transcript, first partial line dropped (DESIGN 7.1)."""
     return _transcript(path, root)[0]
 
 
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index e9f0a1732..da3a4c5ad 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -443,7 +443,7 @@ def test_a_cut_tail_is_known_only_when_a_person_replied_in_it(tmp_path):
     assert cut.ask_coverage_unknown is False  # whole file read: nothing is hidden
     # a tail that starts mid-file (cut) with only assistant records: unknown
     big = "x" * 4000
-    many = [_text("assistant", big) for _ in range(120)]
+    many = [_text("assistant", big) for _ in range(TRANSCRIPT_TAIL // 4000 + 20)]
     path.write_text("\n".join(json.dumps(r) for r in many) + "\n", encoding="utf-8")
     tail = read_transcript_tail(path, tmp_path)
     assert tail.tail_complete is False and tail.ask_coverage_unknown is True
@@ -455,6 +455,41 @@ def test_a_cut_tail_is_known_only_when_a_person_replied_in_it(tmp_path):
     assert tail.tail_complete is False and tail.ask_coverage_unknown is False
 
 
+def test_a_short_session_behind_a_huge_fixed_record_is_known(tmp_path):
+    """Issue 1142: a short session behind one huge fixed record is read whole, so it is known.
+
+    The shape of a real session: one human record, then one `instructions` attachment of
+    hundreds of KB, then a few assistant records and no later human record. A window that cuts
+    inside the attachment drops the human record, so the tail holds no reply and coverage is
+    unknown; a window that holds the file reads it whole.
+    """
+    path = tmp_path / f"{SID}.jsonl"
+
+    def build(pad: int) -> None:
+        records = [
+            _text("user", "Use format A."),
+            {
+                "type": "attachment",
+                "sessionId": SID,
+                "timestamp": "2026-12-02T10:00:30.000Z",
+                "attachment": {"type": "instructions", "content": "i" * pad},
+            },
+            _text("assistant", "working", ts="2026-12-02T10:01:00.000Z"),
+            _text("assistant", "still working", ts="2026-12-02T10:02:00.000Z"),
+        ]
+        path.write_text(
+            "\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8"
+        )
+
+    build(300 * 1024)  # over the old 256 KiB window, under the new one
+    tail = read_transcript_tail(path, tmp_path)
+    assert (tail.tail_complete, tail.ask_coverage_unknown) == (True, False)
+    # over the window: cut inside the record, no reply in the tail
+    build(TRANSCRIPT_TAIL + 1)
+    tail = read_transcript_tail(path, tmp_path)
+    assert (tail.tail_complete, tail.ask_coverage_unknown) == (False, True)
+
+
 def test_a_marker_copy_of_an_answered_bash_ask_does_not_come_back(tmp_path):
     """Codex P2 on PR 1111: answering the Bash ask settles its marker copy too."""
     said = _text(
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 09cf7a56d..a346c8826 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -1980,7 +1980,7 @@ def test_byte_limits_are_pinned():
     assert probes.CONTRACT_LIMIT == MIB
     assert probes.LEDGER_LIMIT == MIB
     assert probes.LEDGER_SPLIT == 512 * KIB
-    assert probes.TRANSCRIPT_TAIL == 256 * KIB
+    assert probes.TRANSCRIPT_TAIL == 4 * MIB
     assert probes.OUTPUT_LIMIT == 8 * MIB
     assert probes.WORKER_LIST_PAGE == 100
 
@@ -2096,7 +2096,7 @@ def _transcript_bytes(size: int) -> bytes:
 
 @pytest.mark.parametrize(("delta", "complete"), BOUNDARY)
 def test_transcript_tail_boundary(sweep_root, delta, complete):
-    path = sweep_root.transcript(raw=_transcript_bytes(256 * KIB + delta))
+    path = sweep_root.transcript(raw=_transcript_bytes(probes.TRANSCRIPT_TAIL + delta))
 
     tail = probes.read_transcript_tail(path)
 
@@ -3387,15 +3387,15 @@ def test_read_transcript_tail_first_record_ts_is_minimum(sweep_root):
     assert tail.first_record_ts == datetime(2026, 11, 8, 7, 0, 1, tzinfo=UTC)
 
 
-def test_read_transcript_tail_first_record_ts_over_256k(sweep_root):
+def test_read_transcript_tail_first_record_ts_over_the_window(sweep_root):
     # Record A (07:00:00Z) is 100 KiB and holds the byte where the tail starts, so it is
     # dropped. The first complete tail record is B at 08:00:00Z.
     raw = (
         _record("2026-11-08T07:00:00Z", pad=100 * KIB)
         + _record("2026-11-08T08:00:00Z")
-        + _record("2026-11-08T08:00:30Z", pad=200 * KIB)
+        + _record("2026-11-08T08:00:30Z", pad=probes.TRANSCRIPT_TAIL - 100 * KIB)
     )
-    assert len(raw) > 256 * KIB
+    assert len(raw) > probes.TRANSCRIPT_TAIL
     path = sweep_root.transcript(raw=raw)
 
     tail = probes.read_transcript_tail(path)

Codegraph context
index_state: fresh
checked_at: 2026-12-08T18:14:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (context only):
- `TRANSCRIPT_TAIL` and `_transcript` (src/superclaude/cli/sweep/probes.py) are used by `read_transcript_tail` and `_read_transcripts`, both in probes.py; their code is unchanged.
- `_join_path_b` in src/superclaude/cli/sweep/classify.py:767-768 reads `tail.tail_complete` and `tail.first_record_ts`; its code is unchanged (a transcript between 256 KiB and 4 MiB now reports `tail_complete` True; Task 3 of the plan measures the effect on the sweep).
- Callers of `read_transcript_tail` in tests: tests/sweep/test_classify.py, tests/sweep/test_terminal_ask.py, tests/sweep/test_asks.py, tests/sweep/test_probes_allowlist.py; `uv run pytest tests/sweep -q` passes (1083 passed).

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
