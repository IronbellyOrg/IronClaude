583457fedcae53c5f940b94baa1c285f9a9c3d89
Review one task for spec compliance.

Task brief: ## Task 4: Test a real Git worktree whose Git output is over 8 MiB

Depends on: Task 2

Covers: REQ-1443003, REQ-1443004

In `tests/sweep/test_git_config_hole.py`, add a helper `make_wide_repo(tmp_path, count)` that runs `git init -q -b main` in a new folder, writes one blob with `git hash-object -w --stdin`, and puts `count` index entries on that blob with one `git update-index --add --index-info` call fed `100644 <blob>\t<path>` lines (paths of the form `d<zero padded number>/<100 characters>.txt`, so no file exists on disk and status reports them as deleted), then add integration tests (decorated like the file's existing ones, using `sweep_read`, `hook`, `assert_plant_works` and the `_isolated_git` fixture):
- A filter driver is configured with a clean command that writes a marker file (`filter.lfs.clean` set to `hook(marker)`), no `.gitattributes` selects it, and the index holds 90,000 entries: `sweep_read` returns a `read` row and a state with `status_read` True and 90,000 changed paths, the marker file does not exist afterwards, and the helper's own assertion that the tracked-path list is longer than 8 MiB (`len(git(repo, "ls-files", "-z")) > probes.OUTPUT_LIMIT`) holds, so the test cannot pass by accident on a smaller repository.
- The same repository with a `.gitattributes` file in the worktree that selects the driver for one extra tracked path sorted last (`zz-last.dat` with `*.dat filter=lfs`): `sweep_read` returns `unscanned` with `git filter could run a program`, the marker file does not exist, and `assert_plant_works` shows the plant runs on a plain status. For that control (F2), write `zz-last.dat` to disk and `git add` it before the filter config and `.gitattributes` exist, then set the config and call the file's existing `make_stat_dirty` on it before `assert_plant_works` and again before `sweep_read`, because Git runs a clean filter only for a tracked file that exists on disk and is stat-dirty (an index-only entry is reported deleted and runs none).

Acceptance criteria (ids):
T4.AC1: Both tests pass with `uv run pytest tests/sweep/test_git_config_hole.py -q -m integration` and each finishes in under 60 s on this machine; the elapsed time is written to `./artifacts/t4-timing.md`.
T4.AC2: The first test cannot pass on a repository below the old bound: it asserts that the `ls-files -z` output is longer than `probes.OUTPUT_LIMIT` before it reads the worktree, and on the code before Task 2 the same repository gives `worktree not readable` (the reply of `check-attr` is over 8 MiB).
T4.AC3: The tests do not depend on the host's Git configuration: they use the existing `_isolated_git` fixture and leave no file outside `tmp_path`.
Global constraints: - Edit only these files: `src/superclaude/cli/sweep/probes.py`, `tests/sweep/conftest.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_git_config_hole.py` and `tests/coord_watch/test_observation.py`. Do not edit `src/superclaude/cli/sweep/commands.py`, `pr_source.py`, `classify.py`, `report.py`, `contract.py`, `models.py` or anything under `src/superclaude/cli/coord_watch/`: the watcher needs no change, because an unscanned `git status` source already does not stop seeding (PR 1445 and PR 1596 stay as they are).
- Keep `ALLOWED_GIT` exactly as it is (the test `test_allowed_git_is_unchanged_by_issue_706` pins it) and keep every Git call going through `check_git_args` and the `_git` argv prefix (`git --no-optional-locks -C <path> -c core.fsmonitor=false`). Add no Git verb and no flag.
- Do not raise `OUTPUT_LIMIT`. It still bounds the Orca, `gh pr list` and inbox reads and every other `_git` call, and `_trim_history` in `src/superclaude/cli/sweep/commands.py` keeps its 8 MiB protection through the default.
- A read that fails, times out, is malformed or comes back with the wrong number of fields leaves the row unscanned as `worktree not readable` (or the existing time-budget reason when the budget was cut). Never treat an unread reply as read, and never skip the filter check to save size.
- The chosen reading method is a larger separate bound plus attribute reads in batches, not a streaming reader. The cheaper alternative of one Popen with a chunked read and a kill at the limit is left for the day a call is seen to exceed the new bound; `_git` records that trigger in its shortcut comment. `subprocess.run` still buffers all child output and the bound is checked only after the child exits, so the 64 MiB bound caps the replies accepted, not the bytes held while reading (R2:F4).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. Stage nothing under `.claude/`.
Start sha: 583457fedcae53c5f940b94baa1c285f9a9c3d89
Diff against the start snapshot: 
diff --git a/tests/sweep/test_git_config_hole.py b/tests/sweep/test_git_config_hole.py
index 223464d60..07a8e1e31 100644
--- a/tests/sweep/test_git_config_hole.py
+++ b/tests/sweep/test_git_config_hole.py
@@ -274,3 +274,73 @@ def test_submodule_local_filter_does_not_run(tmp_path):
     sweep_read(wt)
 
     assert not marker.exists()
+
+
+# --- Issue 1443: a worktree whose git output is over 8 MiB is read, and a filter is still refused ----
+
+
+def git_input(cwd: Path, args: list[str], data: bytes) -> str:
+    """Run ``git -C cwd <args>`` with ``data`` on stdin and return its stdout."""
+    proc = subprocess.run(
+        ["git", "-C", str(cwd), *args],
+        input=data,
+        capture_output=True,
+        timeout=120,
+        check=True,
+    )
+    return proc.stdout.decode()
+
+
+def make_wide_repo(tmp_path: Path, count: int) -> Path:
+    """A repository whose index holds ``count`` tracked paths of 100 bytes on one blob.
+
+    The paths are index-only entries, so no file exists on disk and status reports them as deleted.
+    90,000 of them make an ``ls-files -z`` reply and a status reply that are each over 8 MiB.
+    """
+    repo = tmp_path / "wide"
+    repo.mkdir()
+    git(repo, "init", "-q", "-b", "main")
+    blob = git_input(repo, ["hash-object", "-w", "--stdin"], b"blob\n").strip()
+    lines = "".join(f"100644 {blob} 0\td{n:07d}/{'x' * 87}.txt\n" for n in range(count))
+    git_input(repo, ["update-index", "--add", "--index-info"], lines.encode())
+    return repo
+
+
+@integration
+def test_large_worktree_with_an_unselected_filter_is_read(tmp_path):
+    """A filter is defined but no path selects it; the list and status replies pass 8 MiB."""
+    repo = make_wide_repo(tmp_path, 90_000)
+    marker = tmp_path / "marker"
+    git(repo, "config", "filter.lfs.clean", f"sh -c 'touch {marker}; cat'")
+    # the list reply is over the old bound, so the case cannot pass on a smaller repository
+    assert len(git(repo, "ls-files", "-z")) > probes.OUTPUT_LIMIT
+
+    state, row = sweep_read(repo)
+
+    assert row.coverage == "read"
+    assert row.unscanned is None
+    assert state.status_read is True
+    assert len(state.changed_paths) == 90_000
+    assert not marker.exists()
+
+
+@integration
+def test_large_worktree_with_a_selected_filter_in_the_last_batch_is_refused(tmp_path):
+    """The one tracked path that selects the driver sorts last, in the last attribute batch."""
+    repo = make_wide_repo(tmp_path, 90_000)
+    marker = tmp_path / "marker"
+    # A clean filter runs only for a tracked file that exists on disk and is stat-dirty, so the
+    # planted file is written and added before the filter config and .gitattributes exist.
+    (repo / "zz-last.dat").write_text("last\n")
+    git(repo, "add", "zz-last.dat")
+    (repo / ".gitattributes").write_text("*.dat filter=lfs\n")
+    git(repo, "config", "filter.lfs.clean", f"sh -c 'touch {marker}; cat'")
+    make_stat_dirty(repo / "zz-last.dat")
+    assert_plant_works(repo, marker)
+    make_stat_dirty(repo / "zz-last.dat")
+
+    _state, row = sweep_read(repo)
+
+    assert not marker.exists()
+    assert row.coverage == "unscanned"
+    assert row.unscanned == FILTER_REASON

Codegraph context
index_state=fresh checked_at=2026-12-22T18:54:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1443 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b): this task adds tests only and changes no production symbol, so there are no dependents to list. Context only. The coordinator ran tests/sweep/test_git_config_hole.py with -m integration: 12 passed, the two new tests in 2.0 s and 1.9 s (./artifacts/t4-timing.md).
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
