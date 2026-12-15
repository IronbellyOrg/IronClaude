4f697dd1cf86eb0330652832b24216798f7d22b8
Review one task for spec compliance.

Task brief: ## Task 5: Add the edge tests: dispatch prompts, a growing file, a stretch of tool results

Depends on: Task 4

In `tests/sweep/test_asks.py` and `tests/sweep/test_probes_allowlist.py`, with the limits patched small, add the edge cases the source names. First, a worker transcript whose only person's record is a plain-text dispatch prompt at the start of the file and which is followed by records totalling more than `TRANSCRIPT_TAIL` and less than the cap: `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` counts the plain-text prompt as a reply, so the read goes back to byte 0 (`tail_complete` True, `ask_coverage_unknown` False). Second, the same shape whose first user record starts with `<command-message>` (a slash-command start): `_is_human_reply` returns False for it (it excludes text starting `<command-`), so the read does not stop there; under the cap the file reads to byte 0 and is known, and over the cap it stays unknown with the cap row of Task 4. Third, a file that grows while it is read: the "conflict: inconsistent observation" outcome stays and a file that changes on every read is read three times, and the `open` wrapper counts three reads and at most 3 x the cap in bytes (INV-001). Fourth, a person's reply earlier than a stretch of tool-result user records: a tool result is not a reply, so the read goes on past the stretch to the earlier reply. Name each test for its behavior.

Acceptance criteria:
- Four new tests exist and pass, each named for what it shows; the first two together state in a comment that a plain-text dispatch prompt counts as a person's reply and a `<command-message>` start does not.
- `uv run pytest tests/sweep tests/asks tests/paid -q` passes.

AC ids (in source order):
T5.AC1: Four new tests exist and pass, each named for what it shows; the first two together state in a comment that a plain-text dispatch prompt counts as a person's reply and a `<command-message>` start does not.
T5.AC2: `uv run pytest tests/sweep tests/asks tests/paid -q` passes.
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
Start sha: 4f697dd1cf86eb0330652832b24216798f7d22b8
Diff against the start snapshot: 
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 970606ca0..30b760104 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -550,6 +550,44 @@ def test_an_open_ask_right_after_a_far_reply_is_found(tmp_path, monkeypatch):
     assert tail.ask_coverage_unknown is False
 
 
+def test_a_plain_text_dispatch_prompt_counts_as_a_persons_reply(tmp_path, small_limits):
+    """A worker's only person's record is its dispatch prompt, at the start of a long file.
+
+    `_is_human_reply` counts a plain-text prompt as a reply (a slash-command start such as
+    `<command-message>` is not one: see `test_a_command_message_start_is_no_reply_so_the_read_goes_to_the_cap`
+    in `test_probes_allowlist.py`).
+    The read goes back to byte 0, so the file is complete and known.
+    """
+    from superclaude.cli.sweep.asks import has_human_reply
+
+    prompt = _rec(
+        "user", "Implement issue 12 as described.", "2026-12-02T09:00:00.000Z"
+    )
+    assert has_human_reply([prompt])
+    # about 90 KB after the prompt: over the patched 64 KiB window, under the 128 KiB cap
+    tail = _tail(tmp_path, [prompt], pad=80)
+    assert (tail.tail_complete, tail.ask_coverage_unknown) == (True, False)
+
+
+def test_a_stretch_of_tool_results_is_not_a_reply_so_the_read_goes_on_to_the_earlier_one(
+    tmp_path, small_limits, reads
+):
+    before = [_text("assistant", "w" * 1000) for _ in range(30)]
+    reply = _text("user", "Use format A.", ts="2026-12-02T10:00:00.000Z")
+    results = [  # 60 KB of tool results: a tool result is not a person's reply
+        _rec(
+            "user",
+            [{"type": "tool_result", "tool_use_id": f"t{i}", "content": "r" * 1000}],
+            "2026-12-02T10:01:00.000Z",
+        )
+        for i in range(60)
+    ]
+    tail = _tail(tmp_path, [*before, reply, *results])
+
+    assert len(reads) >= 3  # the stretch spans several chunks: the read went on past it
+    assert (tail.tail_complete, tail.ask_coverage_unknown) == (False, False)
+
+
 def test_a_marker_copy_of_an_answered_bash_ask_does_not_come_back(tmp_path):
     """Codex P2 on PR 1111: answering the Bash ask settles its marker copy too."""
     said = _text(
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 262533fd3..c3a17af1a 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -3650,6 +3650,66 @@ def test_a_file_that_changes_while_the_budget_is_spent_is_not_raised_out_and_rea
     assert sum(reads) <= 2 * 256 * KIB
 
 
+@pytest.mark.parametrize(
+    ("records", "known"),
+    [(100, True), (300, False)],
+    ids=["under-the-cap", "over-the-cap"],
+)
+def test_a_command_message_start_is_no_reply_so_the_read_goes_to_the_cap(
+    sweep_root, scan_limits, records, known
+):
+    """The only user record starts with `<command-message>`, which is no person's reply.
+
+    A plain-text dispatch prompt does count as a reply
+    (`test_a_plain_text_dispatch_prompt_counts_as_a_persons_reply` in `test_asks.py`), so the
+    read stops at it; this one does not stop the read, so under the cap the read reaches
+    byte 0 and is known, and over the cap it stays unknown with the cap row.
+    """
+    command = {
+        "type": "user",
+        "uuid": "u-cmd",
+        "sessionId": "s1",
+        "timestamp": "2026-11-08T07:00:00Z",
+        "message": {
+            "role": "user",
+            "content": [
+                {
+                    "type": "text",
+                    "text": "<command-message>sc:implement</command-message>",
+                }
+            ],
+        },
+    }
+    raw = (json.dumps(command) + "\n").encode("utf-8") + _no_reply_records(records)
+    sweep_root.transcript(raw=raw)
+    sources: list = []
+
+    (tail,) = probes._read_transcripts((sweep_root.root,), sources, None)
+
+    assert tail.tail_complete is known
+    assert tail.ask_coverage_unknown is (not known)
+    assert bool(_cap_rows(sources)) is (not known)
+
+
+def test_a_file_that_changes_on_every_read_is_a_conflict_read_three_times_at_most(
+    sweep_root, scan_limits, reads, monkeypatch
+):
+    """INV-001: two tries in `_stable` and one re-read give three reads, so 3 x the cap."""
+    path = sweep_root.transcript(raw=_no_reply_records(300))  # over the 256 KiB cap
+    keys: list = []
+
+    def always_changing(_path):
+        keys.append(1)
+        return (len(keys), len(keys))
+
+    monkeypatch.setattr(probes, "_stat_key", always_changing)
+
+    tail, reason = probes._transcript(path, None, None)
+
+    assert reason == "conflict: inconsistent observation"
+    assert sum(reads) == 3 * 256 * KIB  # three full-cap reads, no more
+
+
 def _cut_transcript() -> bytes:
     """A record with no timestamp, then A (07:00:00Z, 100 KiB); the tail starts at B (08:00:00Z)."""
     untimed = b'{"type":"custom-title","customTitle":"t","sessionId":"s1"}\n'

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
