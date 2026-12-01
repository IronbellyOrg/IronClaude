b28913cd47b3f410dbfe17ef5c0bf0cbea891786
Review one task for spec compliance.

Task brief: ## Task 6: Add crash-injection and concurrent-writer tests for the handoff module

Depends on: Task 5

Add `tests/issue_pipeline/test_handoff_crash.py` and `tests/issue_pipeline/test_handoff_concurrency.py` (both new), modelled on `tests/issue_pipeline/test_approval_crash.py` (`_killed_after` line 19, `test_a_killed_record_create_is_on_disk_as_recorded` line 34, `test_a_kill_between_worker_start_and_adopt_mark_blocks_a_second_start` line 45) and `tests/issue_pipeline/test_approval_concurrency.py` (`_adopt_worker` line 38, `test_concurrent_record_create_makes_one_row_and_one_winner` line 60). Cover: a process killed after the start-intent create and before the progress write; a process killed after the progress temp write and before `os.replace`; two processes calling `handoff-create` at once; two coordinators calling `handoff-mark --to start-reserved` at once (invariant INV-011, record level only: the real single start is an observation of Task 12); a reader looping on `read_all` during a concurrent create.

Acceptance criteria:
- After a kill between the intent create and the progress write the intent file exists, the record is still `handed-off`, and a repeated `start-reserved` mark returns `blocked` with reason `intent-exists` (AC-4; M-F3).
- After a kill between the progress temp write and the replace the old record is intact and valid.
- Two concurrent creates produce exactly one `written` and one `already` or `blocked`, and the folder holds one record file.
- Two concurrent marks to `start-reserved` produce exactly one success; the other result is `conflict` or `blocked`, exactly one `.start-intent` file exists, and the stored `execution.nonce` is the one the winning call passed.
- The reader never sees a partial or invalid record during 200 concurrent create and mark cycles.

AC ids: T6.AC1, T6.AC2, T6.AC3, T6.AC4, T6.AC5 (in the order of the Acceptance criteria bullets)
Global constraints: ## Constraints

- Owner decisions already applied (source Section 1): no initial agent exists; the claim terminal is closed only by a recorded identity after it is proven stopped, otherwise `cleanup-blocked` is recorded and escalated; `full --submit` moves to the coordinator but stays refused until amendment A5 is approved; the coordinator starts the work agent with `adopt-create`, `pending`, `brief.build` and `worker-start`.
- Out of scope: level `none` behaviour (its brief output stays byte-identical), the watcher under `src/superclaude/cli/issue_watch/` (its prompt and argv are already pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py`), the adoption-row contract of `src/superclaude/cli/issue_pipeline/approval_record.py`, and removal of the `launch` subcommand of `orca_worktree.py`.
- Edit only under `src/superclaude/`, `tests/` and `docs/designs/`, plus the two living documents that Task 14 names (`docs/user-guide/commands.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`) and (M-F2) the plugin guard mirror `plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Run `make sync-dev` before running tests that read the installed copies. Never add `.claude/` paths to a commit.
- Installed primitives (`refs/`, `SKILL.md`, `commands/`, `WORKER-CONTRACT.md`) never tell an agent to read a `src/superclaude/...` path; they use `~/.claude/...` installed paths or the `superclaude` CLI.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is a standalone script run with `uv run --no-project python`; package code under `src/superclaude/cli/` cannot import it. The handoff module therefore carries its own copy of the hard-link exclusive create pattern of `publish_no_replace` (`orca_worktree.py:1166-1201`). This corrects Section 3.2.5 of the source, which names `publish_no_replace` for reuse.
- Handoff folder locking reuses `approval_record.init_dir` (creates the folder 0700 and its `lock` file 0600) and `approval_record._Guard` (flock, `lock-held` refusal); new CLI verbs follow the existing style: a positional directory, one JSON result on stdout, `refused:<reason>` with exit 1 for a closed refusal, `lock-held, retry` with exit 75.
- A Run id, a Dispatch id or an approval event is never taken from a file the claim writes: the coordinator reads them from Orca (`worker-list`) and from the watcher store (read-only).
- Still unverified and not assumed by any task: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts (source Section 3.1 puts the claim in the Coordinator worktree, while step H4 counts agents in the issue worktree). Task 14 records all four as open in the claim documentation.
- Deliberate deviations from the source, each repeated in the task that carries it: Task 2 checks an identical `handoff_id` (`already`) before rule L (`blocked`); Task 3 allows the closed keys to be written without a state change, applies `sets` together with the transition, allows `handed-off` to `settled` for an `outcome` of `failed` or `blocked` (a person's decision; the source table has no such row), and refuses `start-reserved` for an `outcome` other than `ready`; Task 4 has `mark(start-reserved)` create the start intent itself, so the coordinator never creates it (source step H7 says it does, and no verb creates an intent alone); Task 1 lets the three worktree fields be null for a `failed` or `blocked` record.
- Coordinator-side checks: steps H2 to H10 are contract text. The plan verifies them by the text test of Task 18 and by the record-side tests of Tasks 2 to 6. The live scenarios of source Section 4 (AC-12, AC-1, AC-7, INV-001, INV-009, INV-010, INV-016, INV-018) need a running Orca and cannot be unit tested without a new decision API that the source does not specify, so Task 12 lists them as observations of the ship gate (OB-H1), where the source also puts them. No task invents such an API.
- Per-task checks: a task that edits an installed primitive, a script or a document ends with `make sync-dev` and `make verify-sync` passing, and a task that edits Python code also keeps `make lint` clean. The plan has no verification-only task; the whole-plan run of the source gates (`uv run pytest`, `make lint`, `make verify-sync`) is named in the acceptance criteria of the last task and is otherwise the executor's.
Start sha: b28913cd47b3f410dbfe17ef5c0bf0cbea891786
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_handoff_concurrency.py b/tests/issue_pipeline/test_handoff_concurrency.py
new file mode 100644
index 000000000..ce5b797e3
--- /dev/null
+++ b/tests/issue_pipeline/test_handoff_concurrency.py
@@ -0,0 +1,230 @@
+"""Task 6: concurrent handoff writers and a reader never break the record rules.
+
+Record level only: the real single start is an observation of the live plan.
+"""
+
+from __future__ import annotations
+
+import multiprocessing as mp
+import time
+from pathlib import Path
+from typing import Any
+
+from click.testing import CliRunner
+
+from superclaude.cli.issue_pipeline import handoff as ho
+from superclaude.cli.issue_pipeline.approval_record import ApprovalError
+from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
+
+T = "2026-12-01T10:00:00Z"
+H = "ab" * 32
+NWORKERS = 6
+
+
+def _fields(started: str = T, outcome: str = "ready") -> dict[str, Any]:
+    ready = outcome == "ready"
+    return {
+        "repo": "Owner/repo",
+        "issue": 9,
+        "stage": "implement",
+        "level": "full",
+        "worktree_path": "/tmp/wt/issue-9" if ready else None,
+        "worktree_key": "wt-key-9" if ready else None,
+        "branch": "me/issue-9" if ready else None,
+        "claim": {
+            "operation_id": None,
+            "session_id": "sess_1",
+            "terminal": "term_1",
+            "started_at": started,
+        },
+        "inputs": {
+            name: {"path": f".dev/issues/9/{name}", "sha256": H}
+            for name in ho.INPUT_NAMES
+        },
+        "worktree": {"status": "reused", "first_tab": "closed", "warnings": []},
+        "outcome": outcome,
+        "reason": None if ready else "wave-7-failed",
+    }
+
+
+def _retry(fn):
+    """Call ``fn`` until it is not lock-held, as the verbs tell a caller to."""
+    for _ in range(3000):
+        try:
+            return fn()
+        except ApprovalError as exc:  # HandoffError is a subclass
+            if exc.reason != "lock-held":
+                return {"status": "refused", "reason": exc.reason}
+            time.sleep(0.002)
+    raise AssertionError("lock never freed")
+
+
+def _create_worker(directory: str, started: str, start, out) -> None:
+    start.wait()
+    out.put(_retry(lambda: ho.create(directory, _fields(started))))
+
+
+def _mark_worker(directory: str, hid: str, n: int, start, out) -> None:
+    start.wait()
+    nonce = f"{n:032x}"
+    sets = {
+        "cleanup.claim": "retired",
+        "cleanup.by": "coord_1",
+        "cleanup.at": T,
+        "execution.nonce": nonce,
+        "execution.start_intent_id": f"intent_{n}",
+    }
+    res = _retry(lambda: ho.mark(directory, hid, 1, "start-reserved", sets))
+    out.put((n, nonce, res))
+
+
+def _run(target, args_for) -> list:
+    ctx = mp.get_context("fork")
+    start, out = ctx.Event(), ctx.Queue()
+    procs = [
+        ctx.Process(target=target, args=args_for(n, start, out))
+        for n in range(NWORKERS)
+    ]
+    for p in procs:
+        p.start()
+    start.set()
+    results = [out.get(timeout=60) for _ in procs]
+    for p in procs:
+        p.join(timeout=60)
+        assert p.exitcode == 0
+    return results
+
+
+def test_two_creates_at_once_make_one_record(tmp_path: Path) -> None:
+    results = _run(_create_worker, lambda n, s, o: (str(tmp_path), T, s, o))
+    assert sorted(r["status"] for r in results) == ["already"] * (NWORKERS - 1) + [
+        "written"
+    ]
+    assert len(list((tmp_path / "handoff").glob("*.json"))) == 1
+
+
+def test_creates_with_different_claims_make_one_record_and_the_rest_blocked(
+    tmp_path: Path,
+) -> None:
+    results = _run(
+        _create_worker,
+        lambda n, s, o: (str(tmp_path), f"2026-12-01T10:00:{n:02d}Z", s, o),
+    )
+    assert sorted(r["status"] for r in results) == ["blocked"] * (NWORKERS - 1) + [
+        "written"
+    ]
+    assert {r["reason"] for r in results if r["status"] == "blocked"} == {
+        "handoff-open"
+    }
+    assert len(list((tmp_path / "handoff").glob("*.json"))) == 1
+
+
+def test_two_creates_through_the_cli_at_once_make_one_record(tmp_path: Path) -> None:
+    folder = tmp_path / "9"
+    folder.mkdir()
+    files = []
+    for name in ho.INPUT_NAMES:
+        path = tmp_path / name
+        path.write_text(name)
+        files.append(path)
+
+    def worker(n: int, start, out) -> None:
+        start.wait()
+        args = [
+            "handoff-create", str(folder), "--issue", "9", "--repo", "Owner/repo",
+            "--stage", "implement", "--level", "full", "--outcome", "ready",
+            "--path", "/tmp/wt/issue-9", "--branch", "me/issue-9",
+            "--match-key", "k", "--claim-started-at", T,
+            "--launch-prompt", str(files[0]), "--next-steps", str(files[1]),
+            "--issue-summary", str(files[2]),
+        ]  # fmt: skip
+        for _ in range(3000):
+            res = CliRunner().invoke(issue_pipeline_group, args)
+            if res.exit_code != 75:
+                out.put((res.exit_code, res.output))
+                return
+            time.sleep(0.002)
+        out.put((75, "never freed"))
+
+    ctx = mp.get_context("fork")
+    start, out = ctx.Event(), ctx.Queue()
+    procs = [ctx.Process(target=worker, args=(n, start, out)) for n in range(2)]
+    for p in procs:
+        p.start()
+    start.set()
+    results = [out.get(timeout=60) for _ in procs]
+    for p in procs:
+        p.join(timeout=60)
+    assert all(code == 0 for code, _ in results), results
+    statuses = sorted(
+        '"written"' if '"written"' in text else '"already"' for _, text in results
+    )
+    assert statuses == ['"already"', '"written"']
+    assert len(list((folder / "handoff").glob("*.json"))) == 1
+
+
+def test_concurrent_start_reserved_marks_have_one_winner(tmp_path: Path) -> None:
+    hid = ho.create(tmp_path, _fields())["handoff_id"]
+    results = _run(_mark_worker, lambda n, s, o: (str(tmp_path), hid, n, s, o))
+    winners = [(n, nonce) for n, nonce, res in results if res["status"] == "written"]
+    others = [res for _, _, res in results if res["status"] != "written"]
+    assert len(winners) == 1
+    assert len(others) == NWORKERS - 1
+    assert all(r["status"] in ("conflict", "blocked") for r in others)
+    assert len(list((tmp_path / "handoff").glob("*.start-intent"))) == 1
+    (rec,) = ho.read_all(tmp_path)
+    assert rec["state"] == "start-reserved"
+    assert rec["revision"] == 2
+    assert rec["execution"]["nonce"] == winners[0][1]
+
+
+def _writer(directory: str, cycles: int, done) -> None:
+    try:
+        _write_cycles(directory, cycles)
+    finally:
+        done.set()  # a failing writer must not leave the reader spinning
+
+
+def _write_cycles(directory: str, cycles: int) -> None:
+    for i in range(cycles):
+        started = f"2026-12-01T{i // 3600 % 24:02d}:{i // 60 % 60:02d}:{i % 60:02d}Z"
+        res = _retry(lambda s=started: ho.create(directory, _fields(s, "failed")))
+        assert res["status"] == "written", res
+        hid = res["handoff_id"]
+        res = _retry(
+            lambda h=hid: ho.mark(directory, h, 1, None, {"coordinator_id": "c1"})
+        )
+        assert res["status"] == "written", res
+        res = _retry(lambda h=hid: ho.mark(directory, h, 2, "settled", {}))
+        assert res["status"] == "written", res
+
+
+def _reader(directory: str, done, out) -> None:
+    reads = bad = 0
+    while not done.is_set():
+        try:
+            ho.read_all(directory)
+        except ApprovalError:
+            bad += 1
+        reads += 1
+    out.put((reads, bad))
+
+
+def test_a_reader_never_sees_a_partial_record_during_200_cycles(
+    tmp_path: Path,
+) -> None:
+    ctx = mp.get_context("fork")
+    done, out = ctx.Event(), ctx.Queue()
+    reader = ctx.Process(target=_reader, args=(str(tmp_path), done, out))
+    writer = ctx.Process(target=_writer, args=(str(tmp_path), 200, done))
+    reader.start()
+    writer.start()
+    writer.join(timeout=300)
+    assert writer.exitcode == 0
+    reads, bad = out.get(timeout=60)
+    reader.join(timeout=60)
+    assert reads > 0
+    assert bad == 0
+    records = ho.read_all(tmp_path)
+    assert len(records) == 200
+    assert {r["state"] for r in records} == {"settled"}
diff --git a/tests/issue_pipeline/test_handoff_crash.py b/tests/issue_pipeline/test_handoff_crash.py
new file mode 100644
index 000000000..7ecf46642
--- /dev/null
+++ b/tests/issue_pipeline/test_handoff_crash.py
@@ -0,0 +1,159 @@
+"""Task 6: a kill at the worst moment leaves a handoff record that stays valid.
+
+Same style as test_approval_crash.py: a child process does the write and is
+killed (SIGKILL) before it can finish; the parent then reads the disk.
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+import sys
+from pathlib import Path
+from typing import Any
+
+import pytest
+
+from superclaude.cli.issue_pipeline import handoff as ho
+
+T = "2026-12-01T10:00:00Z"
+H = "ab" * 32
+NONCE = "0123456789abcdef" * 2
+RESERVE = {
+    "cleanup.claim": "retired",
+    "cleanup.by": "coord_1",
+    "cleanup.at": T,
+    "execution.nonce": NONCE,
+    "execution.start_intent_id": "intent_1",
+}
+
+
+def _fields() -> dict[str, Any]:
+    return {
+        "repo": "Owner/repo",
+        "issue": 9,
+        "stage": "implement",
+        "level": "full",
+        "worktree_path": "/tmp/wt/issue-9",
+        "worktree_key": "wt-key-9",
+        "branch": "me/issue-9",
+        "claim": {
+            "operation_id": None,
+            "session_id": "sess_1",
+            "terminal": "term_1",
+            "started_at": T,
+        },
+        "inputs": {
+            name: {"path": f".dev/issues/9/{name}", "sha256": H}
+            for name in ho.INPUT_NAMES
+        },
+        "worktree": {"status": "reused", "first_tab": "closed", "warnings": []},
+        "outcome": "ready",
+        "reason": None,
+    }
+
+
+def _killed_after(code: str, directory: Path) -> None:
+    """Run ``code`` (with ``ho`` and ``d`` bound) in a child; it SIGKILLs itself at the end."""
+    script = (
+        "import os, signal\n"
+        "from superclaude.cli.issue_pipeline import handoff as ho\n"
+        f"d = {str(directory)!r}\n"
+        f"{code}\n"
+        "os.kill(os.getpid(), signal.SIGKILL)\n"
+    )
+    proc = subprocess.run(
+        [sys.executable, "-c", script], capture_output=True, timeout=60
+    )
+    assert proc.returncode == -9, proc.stderr.decode()[-300:]
+
+
+def _made(tmp_path: Path) -> tuple[str, Path]:
+    res = ho.create(tmp_path, _fields())
+    assert res["status"] == "written"
+    return res["handoff_id"], tmp_path / "handoff" / f"{res['handoff_id']}.json"
+
+
+def test_a_kill_between_the_intent_and_the_progress_write_blocks_a_second_start(
+    tmp_path: Path,
+) -> None:
+    hid, path = _made(tmp_path)
+    before = path.read_bytes()
+    code = (
+        "def die(*a, **k):\n"
+        "    os.kill(os.getpid(), signal.SIGKILL)\n"
+        "ho._rewrite = die\n"
+        f"ho.mark(d, {hid!r}, 1, 'start-reserved', {RESERVE!r})\n"
+    )
+    _killed_after(code, tmp_path)
+    intent = tmp_path / "handoff" / f"{hid}.start-intent"
+    assert intent.is_file()
+    assert path.read_bytes() == before
+    (rec,) = ho.read_all(tmp_path)
+    assert (rec["state"], rec["revision"]) == ("handed-off", 1)
+    res = ho.mark(tmp_path, hid, 1, "start-reserved", RESERVE)
+    assert (res["status"], res["reason"]) == ("blocked", "intent-exists")
+    assert intent.is_file()
+    assert path.read_bytes() == before
+
+
+def test_a_kill_between_the_temp_write_and_the_replace_keeps_the_old_record(
+    tmp_path: Path,
+) -> None:
+    hid, path = _made(tmp_path)
+    before = path.read_bytes()
+    code = (
+        "def die(*a, **k):\n"
+        "    os.kill(os.getpid(), signal.SIGKILL)\n"
+        "os.replace = die\n"
+        f"ho.mark(d, {hid!r}, 1, None, {{'coordinator_id': 'c1'}})\n"
+    )
+    _killed_after(code, tmp_path)
+    assert path.read_bytes() == before
+    (rec,) = ho.read_all(tmp_path)  # the stray temp file is not a record
+    assert (rec["state"], rec["revision"], rec["coordinator_id"]) == (
+        "handed-off",
+        1,
+        None,
+    )
+    # the next writer is not blocked by the dead one
+    res = ho.mark(tmp_path, hid, 1, None, {"coordinator_id": "c1"})
+    assert (res["status"], res["revision"]) == ("written", 2)
+
+
+def test_a_kill_between_the_temp_write_and_the_link_of_a_create_leaves_nothing(
+    tmp_path: Path,
+) -> None:
+    code = (
+        "import json\n"
+        f"f = json.loads({json.dumps(json.dumps(_fields()))})\n"
+        "def die(*a, **k):\n"
+        "    os.kill(os.getpid(), signal.SIGKILL)\n"
+        "os.link = die\n"
+        "ho.create(d, f)\n"
+    )
+    _killed_after(code, tmp_path)
+    assert ho.read_all(tmp_path) == []
+    assert not list((tmp_path / "handoff").glob("*.json"))
+    assert ho.create(tmp_path, _fields())["status"] == "written"
+
+
+def test_a_kill_after_a_create_leaves_a_valid_record(tmp_path: Path) -> None:
+    code = (
+        "import json\n"
+        f"f = json.loads({json.dumps(json.dumps(_fields()))})\n"
+        "ho.create(d, f)\n"
+    )
+    _killed_after(code, tmp_path)
+    (rec,) = ho.read_all(tmp_path)
+    assert rec["state"] == "handed-off"
+
+
+@pytest.mark.parametrize("target", ["start-reserved"])
+def test_a_refused_mark_leaves_no_intent_even_after_a_crash_elsewhere(
+    tmp_path: Path, target: str
+) -> None:
+    hid, _ = _made(tmp_path)
+    with pytest.raises(ho.HandoffError):
+        ho.mark(tmp_path, hid, 1, target, {"execution.nonce": "bad"})
+    assert not list((tmp_path / "handoff").glob("*.start-intent"))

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
