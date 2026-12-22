b4320ce05f197cc92967266155b9013fc010f1cc
Review one task for spec compliance.

Task brief: ## Task 5: Pin that a large read worktree and the removed-worker rows seed together

Depends on: Task 2

Covers: REQ-1443001, REQ-1443002, REQ-1443004

In `tests/coord_watch/test_observation.py`, add a test that connects the real producer to the watcher. Monkeypatch `probes._git` with a small stand-in that answers the config call with a clean-filter driver (`file:/x\0filter.lfs.clean\ncat\0`), the `ls-files` call with 90,000 paths of 100 bytes, each `check-attr` call with `unspecified` triples for the paths of its stdin, and the status call with the line `## main\0`. Call `probes.read_worktree(tmp_path, probes.Budget())` and build the payload sources from its `SourceCoverage` row the way the sweep reports it (an unscanned row becomes `source(row.name, row.unscanned)`, a read row adds no source). Use the file's existing helpers `settled`, `gone`, `source` and `payload` to add two settled finished rows of removed workers (each with `NOTE_CONTRACT_UNREADABLE` and its `gone(...)` source, as the stage 1 tests do). Assert that the row is read, that the sources hold no `git status` entry, and that `observe(...)` gives `obs.complete is True` with no unread row. Add two more cases built the same way: the stand-in raises `GitCallFailed` from `check-attr`, so the sources hold `git status <path>` with `worktree not readable` (a Git read that failed is shown as unscanned, never as read) and the scan stays complete because that source alone never counts; and a settled row whose own `contract d3` source reads `worktree not readable` (a truly unreadable contract, not the removed text) stays unread and makes `obs.complete` False.

Acceptance criteria (ids):
T5.AC1: All three cases pass with `uv run pytest tests/coord_watch/test_observation.py -q`. The first case shows that the large worktree reads and seeds; it does not pin batching, because its stand-in has no size bound (Tasks 3 and 4 pin batching) (R2:F3).
T5.AC2: No file under `src/superclaude/cli/coord_watch/` changed: `git diff --stat -- src/superclaude/cli/coord_watch` prints nothing.
T5.AC3: `uv run pytest tests/coord_watch tests/sweep -q` passes in full, which includes the stage 1 removed-worker tests (`test_only_the_removed_worktree_exemption_marks_a_row_cleaned` and its neighbours) and `tests/coord_watch/test_module.py`, unchanged.
Global constraints: - Edit only these files: `src/superclaude/cli/sweep/probes.py`, `tests/sweep/conftest.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_git_config_hole.py` and `tests/coord_watch/test_observation.py`. Do not edit `src/superclaude/cli/sweep/commands.py`, `pr_source.py`, `classify.py`, `report.py`, `contract.py`, `models.py` or anything under `src/superclaude/cli/coord_watch/`: the watcher needs no change, because an unscanned `git status` source already does not stop seeding (PR 1445 and PR 1596 stay as they are).
- Keep `ALLOWED_GIT` exactly as it is (the test `test_allowed_git_is_unchanged_by_issue_706` pins it) and keep every Git call going through `check_git_args` and the `_git` argv prefix (`git --no-optional-locks -C <path> -c core.fsmonitor=false`). Add no Git verb and no flag.
- Do not raise `OUTPUT_LIMIT`. It still bounds the Orca, `gh pr list` and inbox reads and every other `_git` call, and `_trim_history` in `src/superclaude/cli/sweep/commands.py` keeps its 8 MiB protection through the default.
- A read that fails, times out, is malformed or comes back with the wrong number of fields leaves the row unscanned as `worktree not readable` (or the existing time-budget reason when the budget was cut). Never treat an unread reply as read, and never skip the filter check to save size.
- The chosen reading method is a larger separate bound plus attribute reads in batches, not a streaming reader. The cheaper alternative of one Popen with a chunked read and a kill at the limit is left for the day a call is seen to exceed the new bound; `_git` records that trigger in its shortcut comment. `subprocess.run` still buffers all child output and the bound is checked only after the child exits, so the 64 MiB bound caps the replies accepted, not the bytes held while reading (R2:F4).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. Stage nothing under `.claude/`.
Start sha: b4320ce05f197cc92967266155b9013fc010f1cc
Diff against the start snapshot: 
diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
index 27362f594..748ba926a 100644
--- a/tests/coord_watch/test_observation.py
+++ b/tests/coord_watch/test_observation.py
@@ -1024,3 +1024,103 @@ def test_an_incomplete_workers_scan_leaves_workers_out_of_the_scanned_sources(
 
     assert obs.complete is False
     assert obs.scanned_sources == {"pr"}
+
+
+# --- a large worktree that the sweep reads, beside removed-worker rows (issue 1443, stage 2) --------------
+#
+# The real producer (``probes.read_worktree``) runs against a stand-in for ``probes._git`` whose tracked-path
+# list is longer than 8 MiB. The sweep reports a worktree it read as no source at all and one it could not
+# read as an unscanned ``git status`` source; the watcher must seed over the first and, as before, over the
+# second, while a contract that is truly unreadable keeps its row unread. The stand-in has no size bound, so
+# these cases do not pin batching (``tests/sweep/test_probes_allowlist.py`` and
+# ``tests/sweep/test_git_config_hole.py`` do).
+
+
+def _large_git_stand_in(*, fail_attr=False):
+    paths = [b"d%07d/" % n + b"x" * 87 + b".txt" for n in range(90_000)]
+    listing = b"".join(p + b"\0" for p in paths)
+    assert len(listing) > probes.OUTPUT_LIMIT
+
+    def stand_in(cwd, *args, timeout, stdin=None, binary=False, limit=None):
+        probes.check_git_args(args)
+        if args[0] == "status":
+            return "## main\0"
+        if args[0] == "config":
+            return b"file:/x\0filter.lfs.clean\ncat\0"
+        if args[0] == "ls-files":
+            return listing
+        if fail_attr:
+            raise probes.GitCallFailed("git exited 128")
+        parts: list[bytes] = []
+        for item in stdin.split(b"\0")[:-1]:
+            parts += [item, b"filter", b"unspecified"]
+        return b"\0".join(parts) + b"\0"
+
+    return stand_in
+
+
+def _worktree_sources(path):
+    """The sources the sweep reports for the worktree ``path``: none when it was read."""
+    state, git_row = probes.read_worktree(path, probes.Budget())
+    sources = (
+        [] if git_row.unscanned is None else [source(git_row.name, git_row.unscanned)]
+    )
+    return state, git_row, sources
+
+
+def _removed_worker_rows():
+    return [
+        settled("orca:d1", cls="finished", notes=[NOTE_CONTRACT_UNREADABLE]),
+        settled("orca:d2", cls="finished", notes=[NOTE_CONTRACT_UNREADABLE]),
+    ]
+
+
+def test_a_large_worktree_that_was_read_leaves_the_scan_complete(tmp_path, monkeypatch):
+    monkeypatch.setattr(probes, "_git", _large_git_stand_in())
+    state, git_row, sources = _worktree_sources(tmp_path)
+    sources += [gone("d1"), gone("d2")]
+
+    obs = observe(
+        payload(tmp_path, rows=_removed_worker_rows(), sources=sources), tmp_path
+    )
+
+    assert (git_row.coverage, state.status_read) == ("read", True)
+    assert not any(s["name"].startswith("git status") for s in sources)
+    assert unread_ids(obs) == []
+    assert obs.complete is True
+
+
+def test_a_large_worktree_that_failed_is_an_unscanned_source_and_still_never_blocks(
+    tmp_path, monkeypatch
+):
+    monkeypatch.setattr(probes, "_git", _large_git_stand_in(fail_attr=True))
+    state, git_row, sources = _worktree_sources(tmp_path)
+    sources += [gone("d1"), gone("d2")]
+
+    obs = observe(
+        payload(tmp_path, rows=_removed_worker_rows(), sources=sources), tmp_path
+    )
+
+    assert (git_row.coverage, state.status_read) == ("unscanned", False)
+    assert [(s["name"], s["unscanned"]) for s in sources[:1]] == [
+        (f"git status {tmp_path}", "worktree not readable")
+    ]  # a failed Git read is shown as unscanned, never as read
+    assert unread_ids(obs) == []
+    assert obs.complete is True  # a git status source alone never blocks seeding
+
+
+def test_a_truly_unreadable_contract_beside_a_large_worktree_keeps_its_row_unread(
+    tmp_path, monkeypatch
+):
+    monkeypatch.setattr(probes, "_git", _large_git_stand_in())
+    _state, _git_row, sources = _worktree_sources(tmp_path)
+    rows = [
+        *_removed_worker_rows(),
+        settled("orca:d3", cls="finished", notes=[NOTE_CONTRACT_UNREADABLE]),
+    ]
+    sources += [gone("d1"), gone("d2"), source("contract d3", "worktree not readable")]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)
+
+    assert unread_ids(obs) == ["orca:d3"]
+    assert obs.complete is False

Codegraph context
index_state=fresh checked_at=2026-12-22T18:54:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1443 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b): this task adds tests only and changes no production symbol, so there are no dependents to list. Context only. The coordinator ran tests/coord_watch and tests/sweep: 1971 passed, and no file under src/superclaude/cli/coord_watch changed (./artifacts/t5-test.log).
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
