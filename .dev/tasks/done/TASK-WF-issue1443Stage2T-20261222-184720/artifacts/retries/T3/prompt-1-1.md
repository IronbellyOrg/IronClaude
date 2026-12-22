213b41f5fc4e8dd68851fa0d277187d8f6ff1704
Review one task for spec compliance.

Task brief: ## Task 3: Test the batching, the larger bound and every refusal with the Git fake

Depends on: Task 2

Covers: REQ-1443003, REQ-1443004

In `tests/sweep/test_probes_allowlist.py`, in the filter-test region that starts at line 3160, add tests that use the `patch_git` fixture and `probes.read_worktree(root, probes.Budget())`. Use a helper that builds N tracked paths of a given byte length, a `LFS_CONFIG` driver config (the constant already in the region) and a `check-attr` response callable that answers `path, filter, <value>` for every NUL-separated path of the stdin it receives (the value is `unspecified`, or `lfs` for one named path). The cases, each its own test with its inputs written out:
- Many paths: 90,000 paths of 100 bytes with no selecting path give a `read` row; every `check-attr` call recorded in `patch_git.precheck_calls` has stdin of at most `ATTR_BATCH_BYTES` bytes and at most `ATTR_BATCH_PATHS` paths, the stdin of all batches joined equals the `ls-files` reply byte for byte, the `ls-files` call record has `limit == GIT_LARGE_LIMIT`, the config call record has the default limit, and the one status call record has `limit == GIT_LARGE_LIMIT`.
- Batch edges: exactly `ATTR_BATCH_PATHS` short paths make one `check-attr` call and one more path makes two; paths whose bytes end exactly at `ATTR_BATCH_BYTES` stay in one batch and one more byte starts a second; one path longer than `ATTR_BATCH_BYTES` forms its own batch; non-UTF-8 path bytes (`\xff`) that fall across a batch edge arrive unchanged.
- Late selection: the selecting path is the last path of the last batch (answer `FILTER_REASON`, `patch_git.calls == []`, `state.status_read` False); the selecting path is in the first batch of several (same answer and exactly one `check-attr` call, so the walk stops early).
- Refusals: a `GitCallFailed` on the second batch, a reply with one triple too few, a reply with one triple too many, and an `ls-files` reply that holds an empty entry (`b"a\0\0b\0"`) each give `unscanned` with the text `worktree not readable` and no status call.
- Time: with `probes.time.monotonic` patched so the window of the attribute walk is used up before the second batch, the row is `unscanned`; its text is `worktree not readable` with the default `Budget()` and the budget reason (`Budget.budget_reason()`) with `Budget(total_s=5.0)`, whose call timeout is cut below the per-call limit.
- Large status: a status reply of 90,000 porcelain entries (` M path`, about 9 MB, more than `OUTPUT_LIMIT`) gives a `read` row whose `state.changed_paths` has 90,000 entries.

Acceptance criteria (ids):
T3.AC1: Every new test name starts with `test_large_worktree_` so one selection runs them: `uv run pytest tests/sweep/test_probes_allowlist.py -q -k test_large_worktree_` passes, and its output is saved to `./artifacts/t3-pytest.log`.
T3.AC2: The tests that hold a 9 MB reply build it once per test from a helper and finish in well under a second each, so the file's run time grows by seconds at most; the whole file passes with `uv run pytest tests/sweep/test_probes_allowlist.py -q`.
T3.AC3: The existing tests in the filter-test region (from `SELECTED` to `test_tracked_paths_reach_check_attr_byte_for_byte`) are unchanged and pass.
Global constraints: - Edit only these files: `src/superclaude/cli/sweep/probes.py`, `tests/sweep/conftest.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_git_config_hole.py` and `tests/coord_watch/test_observation.py`. Do not edit `src/superclaude/cli/sweep/commands.py`, `pr_source.py`, `classify.py`, `report.py`, `contract.py`, `models.py` or anything under `src/superclaude/cli/coord_watch/`: the watcher needs no change, because an unscanned `git status` source already does not stop seeding (PR 1445 and PR 1596 stay as they are).
- Keep `ALLOWED_GIT` exactly as it is (the test `test_allowed_git_is_unchanged_by_issue_706` pins it) and keep every Git call going through `check_git_args` and the `_git` argv prefix (`git --no-optional-locks -C <path> -c core.fsmonitor=false`). Add no Git verb and no flag.
- Do not raise `OUTPUT_LIMIT`. It still bounds the Orca, `gh pr list` and inbox reads and every other `_git` call, and `_trim_history` in `src/superclaude/cli/sweep/commands.py` keeps its 8 MiB protection through the default.
- A read that fails, times out, is malformed or comes back with the wrong number of fields leaves the row unscanned as `worktree not readable` (or the existing time-budget reason when the budget was cut). Never treat an unread reply as read, and never skip the filter check to save size.
- The chosen reading method is a larger separate bound plus attribute reads in batches, not a streaming reader. The cheaper alternative of one Popen with a chunked read and a kill at the limit is left for the day a call is seen to exceed the new bound; `_git` records that trigger in its shortcut comment. `subprocess.run` still buffers all child output and the bound is checked only after the child exits, so the 64 MiB bound caps the replies accepted, not the bytes held while reading (R2:F4).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. Stage nothing under `.claude/`.
Start sha: 213b41f5fc4e8dd68851fa0d277187d8f6ff1704
Diff against the start snapshot: 
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 8d7ed25b2..c12ea2a93 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -3298,6 +3298,222 @@ def test_tracked_paths_reach_check_attr_byte_for_byte(sweep_root, patch_git):
     assert check_attr["stdin"] == paths
 
 
+# ===========================================================================================
+# Issue 1443: a worktree whose git output is over 8 MiB is read in bounded pieces
+# ===========================================================================================
+
+
+def _large_paths(count: int, length: int = 100) -> list[bytes]:
+    """``count`` distinct tracked paths of exactly ``length`` bytes, in sorted order."""
+    out = []
+    for n in range(count):
+        head = b"d%07d/" % n
+        out.append(head + b"x" * (length - len(head) - 4) + b".txt")
+    return out
+
+
+def _listing(paths: list[bytes]) -> bytes:
+    """What ``git ls-files -z`` prints: every path followed by a NUL."""
+    return b"".join(p + b"\0" for p in paths)
+
+
+def _attr_reply(selected: bytes | None = None):
+    """A ``check-attr`` answer built from the stdin of each call: one triple per path."""
+
+    def reply(stdin: bytes) -> bytes:
+        parts: list[bytes] = []
+        for item in stdin.split(b"\0")[:-1]:
+            parts += [item, b"filter", b"lfs" if item == selected else b"unspecified"]
+        return b"\0".join(parts) + b"\0"
+
+    return reply
+
+
+def _read_large(sweep_root, patch_git, paths, attr=None, budget=None):
+    root = sweep_root.root
+    patch_git.respond_inspect(root, "config", LFS_CONFIG)
+    patch_git.respond_inspect(root, "ls-files", _listing(paths))
+    patch_git.respond_inspect(root, "check-attr", attr or _attr_reply())
+    patch_git.respond(root, "## main\0")
+    return probes.read_worktree(root, budget or probes.Budget())
+
+
+def _attr_calls(patch_git) -> list[dict]:
+    return [c for c in patch_git.precheck_calls if c["args"][0] == "check-attr"]
+
+
+def test_large_worktree_with_many_paths_is_read_in_bounded_batches(
+    sweep_root, patch_git
+):
+    paths = _large_paths(90_000)
+    assert len(_listing(paths)) > probes.OUTPUT_LIMIT
+
+    state, row = _read_large(sweep_root, patch_git, paths)
+
+    assert (row.coverage, state.status_read) == ("read", True)
+    attr = _attr_calls(patch_git)
+    assert len(attr) > 1
+    assert all(len(c["stdin"]) <= probes.ATTR_BATCH_BYTES for c in attr)
+    assert all(c["stdin"].count(b"\0") <= probes.ATTR_BATCH_PATHS for c in attr)
+    assert b"".join(c["stdin"] for c in attr) == _listing(paths)
+    limits = {c["args"][0]: c["limit"] for c in patch_git.precheck_calls}
+    assert limits["config"] == probes.OUTPUT_LIMIT
+    assert limits["ls-files"] == probes.GIT_LARGE_LIMIT
+    assert limits["check-attr"] == probes.OUTPUT_LIMIT
+    (status,) = patch_git.calls
+    assert status["limit"] == probes.GIT_LARGE_LIMIT
+
+
+def _batch_sizes(sweep_root, patch_git, paths) -> list[int]:
+    """Paths per ``check-attr`` call; the batches joined must equal the ``ls-files`` reply."""
+    _state, row = _read_large(sweep_root, patch_git, paths)
+    assert row.coverage == "read"
+    attr = _attr_calls(patch_git)
+    assert b"".join(c["stdin"] for c in attr) == _listing(paths)
+    return [c["stdin"].count(b"\0") for c in attr]
+
+
+@pytest.mark.parametrize(
+    ("count", "sizes"), [(20_000, [20_000]), (20_001, [20_000, 1])]
+)
+def test_large_worktree_batch_edge_at_the_path_count(
+    sweep_root, patch_git, count, sizes
+):
+    paths = [b"p%06d" % n for n in range(count)]
+
+    assert _batch_sizes(sweep_root, patch_git, paths) == sizes
+
+
+@pytest.mark.parametrize(
+    ("last_len", "sizes"), [(1023, [1024]), (1024, [1023, 1])], ids=["at-limit", "over"]
+)
+def test_large_worktree_batch_edge_at_the_byte_limit(
+    sweep_root, patch_git, last_len, sizes
+):
+    # 1023 paths of 1023 bytes (each sent with its NUL: 1024 bytes) leave room for exactly one more
+    # path of 1023 bytes; a path of 1024 bytes starts the next batch. Every path holds a non-UTF-8 byte.
+    first = [b"\xff%04d" % n + b"y" * 1018 for n in range(1023)]
+    last = b"\xffzzzz" + b"y" * (last_len - 5)
+
+    assert _batch_sizes(sweep_root, patch_git, [*first, last]) == sizes
+
+
+def test_large_worktree_one_path_longer_than_the_byte_limit_is_its_own_batch(
+    sweep_root, patch_git
+):
+    paths = [b"a.txt", b"L" * (probes.ATTR_BATCH_BYTES + 10), b"z.txt"]
+
+    assert _batch_sizes(sweep_root, patch_git, paths) == [1, 1, 1]
+
+
+def test_large_worktree_selection_in_the_last_batch_is_refused_before_status(
+    sweep_root, patch_git
+):
+    paths = _large_paths(90_000)
+
+    state, row = _read_large(
+        sweep_root, patch_git, paths, attr=_attr_reply(selected=paths[-1])
+    )
+
+    assert (row.coverage, row.unscanned) == ("unscanned", probes.FILTER_REASON)
+    assert (patch_git.calls, state.status_read) == ([], False)
+    assert len(_attr_calls(patch_git)) > 1  # every batch was read
+
+
+def test_large_worktree_selection_in_the_first_batch_stops_the_walk(
+    sweep_root, patch_git
+):
+    paths = _large_paths(90_000)
+
+    state, row = _read_large(
+        sweep_root, patch_git, paths, attr=_attr_reply(selected=paths[0])
+    )
+
+    assert (row.coverage, row.unscanned) == ("unscanned", probes.FILTER_REASON)
+    assert (patch_git.calls, state.status_read) == ([], False)
+    assert len(_attr_calls(patch_git)) == 1  # the later batches were never read
+
+
+def _second_batch_fails(stdin: bytes):
+    if stdin.startswith(b"p020000"):
+        return probes.GitCallFailed("git exited 128")
+    return _attr_reply()(stdin)
+
+
+def _one_triple_too_few(stdin: bytes) -> bytes:
+    return b"\0".join(_attr_reply()(stdin).split(b"\0")[:-4]) + b"\0"
+
+
+def _one_triple_too_many(stdin: bytes) -> bytes:
+    return _attr_reply()(stdin) + b"x\0filter\0unspecified\0"
+
+
+@pytest.mark.parametrize(
+    "attr",
+    [_second_batch_fails, _one_triple_too_few, _one_triple_too_many],
+    ids=["second-batch-fails", "one-triple-too-few", "one-triple-too-many"],
+)
+def test_large_worktree_failed_or_malformed_batch_is_not_readable(
+    sweep_root, patch_git, attr
+):
+    paths = [b"p%06d" % n for n in range(30_000)]  # two batches
+
+    state, row = _read_large(sweep_root, patch_git, paths, attr=attr)
+
+    assert (row.coverage, row.unscanned) == ("unscanned", "worktree not readable")
+    assert (patch_git.calls, state.status_read) == ([], False)
+
+
+def test_large_worktree_empty_tracked_path_is_not_readable(sweep_root, patch_git):
+    root = sweep_root.root
+    patch_git.respond_inspect(root, "config", LFS_CONFIG)
+    patch_git.respond_inspect(root, "ls-files", b"a\0\0b\0")
+    patch_git.respond_inspect(root, "check-attr", _attr_reply())
+
+    state, row = probes.read_worktree(root, probes.Budget())
+
+    assert (row.coverage, row.unscanned) == ("unscanned", "worktree not readable")
+    assert (patch_git.calls, state.status_read) == ([], False)
+    assert _attr_calls(patch_git) == []  # nothing was sent to check-attr
+
+
+@pytest.mark.parametrize("total_s", [None, 5.0], ids=["default-budget", "cut-budget"])
+def test_large_worktree_used_up_attribute_window_is_unscanned(
+    sweep_root, patch_git, monkeypatch, total_s
+):
+    paths = [b"p%06d" % n for n in range(30_000)]  # two batches
+    # deadline, first batch (time left), second batch (window used up)
+    ticks = iter([0.0, 0.0, 1000.0])
+    monkeypatch.setattr(probes, "time", SimpleNamespace(monotonic=lambda: next(ticks)))
+    budget = probes.Budget() if total_s is None else probes.Budget(total_s=total_s)
+
+    state, row = _read_large(sweep_root, patch_git, paths, budget=budget)
+
+    expected = (
+        "worktree not readable"
+        if total_s is None
+        else probes._unscanned(budget.budget_reason())
+    )
+    assert (row.coverage, row.unscanned) == ("unscanned", expected)
+    assert (patch_git.calls, state.status_read) == ([], False)
+    assert len(_attr_calls(patch_git)) == 1  # the second batch was never sent
+
+
+def test_large_worktree_status_over_the_old_limit_is_read(sweep_root, patch_git):
+    root = sweep_root.root
+    paths = _large_paths(90_000)
+    status = b"## main\0" + b"".join(b" M " + p + b"\0" for p in paths)
+    assert len(status) > probes.OUTPUT_LIMIT
+    patch_git.respond(root, status)
+
+    state, row = probes.read_worktree(root, probes.Budget())
+
+    assert (row.coverage, state.status_read) == ("read", True)
+    assert len(state.changed_paths) == 90_000
+    (call,) = patch_git.calls
+    assert call["limit"] == probes.GIT_LARGE_LIMIT
+
+
 # ===========================================================================================
 # Issue 706 (T7): the branch name and the origin repository in each worktree record
 # ===========================================================================================

Codegraph context
index_state=fresh checked_at=2026-12-22T18:54:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1443 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b): this task adds tests only and changes no production symbol, so there are no dependents to list. Context only. The coordinator ran the new tests (15 passed) and the whole file (506 passed).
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
