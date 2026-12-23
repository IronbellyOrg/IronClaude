84d813ba3665380c9377991875941fa02330e801
Review one task for spec compliance.

Task brief: ## Task 2: Read tracked paths and attributes in batches and give status the larger bound

Depends on: Task 1

Covers: REQ-1443003, REQ-1443004, REQ-1443005

In `src/superclaude/cli/sweep/probes.py`, change `_filter_blocks_status` (line 1373) and the status call of `_read_worktree` (line 1423). The config read stays as it is (default limit). Read the tracked paths with `_git(path, *LS_FILES, timeout=timeout, binary=True, limit=GIT_LARGE_LIMIT)`. Split the reply on NUL, drop the single empty entry after the last NUL, and fail closed with `GitCallFailed("unreadable tracked paths")` when any other entry is empty. Then walk the paths in batches: a batch ends before the path that would take it past `ATTR_BATCH_PATHS` paths or `ATTR_BATCH_BYTES` bytes (each path counts its own bytes plus the NUL; a single path longer than the byte limit forms a batch of its own). Send each batch to `_git(path, *CHECK_ATTR, timeout=<time left>, stdin=<the batch paths each followed by one NUL>, binary=True)` and split the reply as today. A reply whose field count is not exactly three times the number of paths in the batch raises `GitCallFailed("unreadable git attributes")` (today only a count that is not a multiple of three is refused; a short reply is missing evidence). Return `(True, origin)` as soon as a batch reply holds an attribute value that is a driver of the config, without reading the later batches. `timeout` becomes one window for the whole attribute walk: take `deadline = time.monotonic() + timeout` before the first batch, pass `deadline - time.monotonic()` as the call timeout, and when no time is left raise `GitCallFailed(f"timeout after {timeout:g} s")` so that `_read_worktree` still tells a cut budget (`budget.cut()`) from a failed read. An empty tracked list and a config with no driver keep returning `(False, origin)` with the same calls as today (no `ls-files` call without a driver). Pass `limit=GIT_LARGE_LIMIT` to the status call `_git(path, *ALLOWED_GIT[0], timeout=timeout, limit=GIT_LARGE_LIMIT)`. Update the docstrings of `_filter_blocks_status` (the three calls become the config read, one list read and a batched attribute read) and keep `FILTER_REASON`, the `worktree not readable` text and the `_unscanned` handling untouched. `ALLOWED_GIT`, `check_git_args` and `parse_status` are not edited.

Acceptance criteria (ids):
T2.AC1: A worktree with a configured clean or process filter, 90,000 tracked paths of 100 bytes (about 9 MB of path bytes, more than `OUTPUT_LIMIT`) and no path that selects the filter is read: `read_worktree` returns a `read` row, `state.status_read` is True and the status call ran once with `limit=GIT_LARGE_LIMIT` (new tests in Task 3 and Task 4 prove this).
T2.AC2: A path that selects an executable filter is refused with `FILTER_REASON` and no status call, wherever it sits in the list, including the last batch; and the walk stops after the batch that held it.
T2.AC3: A failed `ls-files`, a failed or short or odd `check-attr` reply in any batch, an empty tracked path, a status failure and a timeout all give `worktree not readable` (or the budget reason when the budget was cut) and make no status call where the filter check did not finish.
T2.AC4: Ask detection and relay are unchanged: `uv run pytest tests/sweep/test_asks.py tests/sweep/test_relay_contract.py tests/sweep/test_classify.py tests/sweep/test_report.py tests/sweep/test_cli_contract.py tests/sweep/test_watch_contract.py tests/asks -q` passes with no edit to those files.
T2.AC5: The existing safety and path tests pass unchanged: `uv run pytest tests/sweep/test_git_config_hole.py tests/sweep/test_readonly.py tests/sweep/test_trim_tracked.py tests/sweep/test_trim_tracked_real_git.py -q`, and in `tests/sweep/test_probes_allowlist.py` the tests `test_tracked_paths_reach_check_attr_byte_for_byte`, `test_a_failed_or_unclear_inspection_is_refused_as_not_readable` and `test_allowed_git_is_unchanged_by_issue_706`.
T2.AC6: `uv run ruff check src/superclaude/cli/sweep/probes.py` prints no finding.
Global constraints: - Edit only these files: `src/superclaude/cli/sweep/probes.py`, `tests/sweep/conftest.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_git_config_hole.py` and `tests/coord_watch/test_observation.py`. Do not edit `src/superclaude/cli/sweep/commands.py`, `pr_source.py`, `classify.py`, `report.py`, `contract.py`, `models.py` or anything under `src/superclaude/cli/coord_watch/`: the watcher needs no change, because an unscanned `git status` source already does not stop seeding (PR 1445 and PR 1596 stay as they are).
- Keep `ALLOWED_GIT` exactly as it is (the test `test_allowed_git_is_unchanged_by_issue_706` pins it) and keep every Git call going through `check_git_args` and the `_git` argv prefix (`git --no-optional-locks -C <path> -c core.fsmonitor=false`). Add no Git verb and no flag.
- Do not raise `OUTPUT_LIMIT`. It still bounds the Orca, `gh pr list` and inbox reads and every other `_git` call, and `_trim_history` in `src/superclaude/cli/sweep/commands.py` keeps its 8 MiB protection through the default.
- A read that fails, times out, is malformed or comes back with the wrong number of fields leaves the row unscanned as `worktree not readable` (or the existing time-budget reason when the budget was cut). Never treat an unread reply as read, and never skip the filter check to save size.
- The chosen reading method is a larger separate bound plus attribute reads in batches, not a streaming reader. The cheaper alternative of one Popen with a chunked read and a kill at the limit is left for the day a call is seen to exceed the new bound; `_git` records that trigger in its shortcut comment. `subprocess.run` still buffers all child output and the bound is checked only after the child exits, so the 64 MiB bound caps the replies accepted, not the bytes held while reading (R2:F4).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. Stage nothing under `.claude/`.
Start sha: 84d813ba3665380c9377991875941fa02330e801
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 62df48f87..a7f779b02 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -18,7 +18,7 @@ import re
 import subprocess
 import threading
 import time
-from collections.abc import Callable
+from collections.abc import Callable, Iterator
 from concurrent.futures import ThreadPoolExecutor
 from dataclasses import dataclass, field, replace
 from datetime import datetime, timedelta, timezone
@@ -1386,10 +1386,16 @@ def _filter_blocks_status(path: Path, timeout: float) -> tuple[bool, str | None]
     """(blocked, origin_repo): blocked is True when a git filter with a command is selected
     by a tracked path of ``path``; origin_repo comes from the same config bytes.
 
-    ``git status`` runs that command for a file it has to re-read. The three calls only
-    read; each runs with fsmonitor off (``_git``). A driver defined only in a submodule's
-    own config is not seen here; ``--ignore-submodules=all`` on the status call closes it.
-    Raises ``GitCallFailed`` when any call fails or its output cannot be parsed.
+    ``git status`` runs that command for a file it has to re-read. The calls only read:
+    the config read, one list read of the tracked paths (bound ``GIT_LARGE_LIMIT``) and a
+    batched attribute read (at most ``ATTR_BATCH_PATHS`` paths and ``ATTR_BATCH_BYTES``
+    bytes of paths per call, so each reply stays far below ``OUTPUT_LIMIT``); each runs
+    with fsmonitor off (``_git``). The walk stops at the first batch that holds a selected
+    driver, and the whole attribute walk shares one ``timeout`` window. A driver defined
+    only in a submodule's own config is not seen here; ``--ignore-submodules=all`` on the
+    status call closes it. Raises ``GitCallFailed`` when any call fails, times out or its
+    output cannot be parsed (an empty tracked path, or a reply without exactly one
+    path, attribute and value per path of its batch).
     """
     # shortcut: a filter named only in a submodule's own config is not seen here; the status
     # call's --ignore-submodules=all closes it. Upgrade if submodule state is ever reported.
@@ -1398,17 +1404,47 @@ def _filter_blocks_status(path: Path, timeout: float) -> tuple[bool, str | None]
     origin = _origin_repo(config)
     if not drivers:
         return False, origin
-    tracked = _git(path, *LS_FILES, timeout=timeout, binary=True)
+    tracked = _git(path, *LS_FILES, timeout=timeout, binary=True, limit=GIT_LARGE_LIMIT)
     if not tracked:
         return False, origin
-    attrs = _git(path, *CHECK_ATTR, timeout=timeout, stdin=tracked, binary=True).split(
-        b"\0"
-    )
-    if attrs and attrs[-1] == b"":
-        attrs.pop()
-    if len(attrs) % 3:  # path, attribute, value per tracked path
-        raise GitCallFailed("unreadable git attributes")
-    return any(value in drivers for value in attrs[2::3]), origin
+    paths = tracked.split(b"\0")
+    if paths[-1] == b"":  # ls-files -z ends every entry with a NUL
+        paths.pop()
+    if b"" in paths:
+        raise GitCallFailed("unreadable tracked paths")
+    deadline = time.monotonic() + timeout
+    for batch in _attr_batches(paths):
+        left = deadline - time.monotonic()
+        if left <= 0:
+            raise GitCallFailed(f"timeout after {timeout:g} s")
+        stdin = b"\0".join(batch) + b"\0"
+        attrs = _git(path, *CHECK_ATTR, timeout=left, stdin=stdin, binary=True).split(
+            b"\0"
+        )
+        if attrs and attrs[-1] == b"":
+            attrs.pop()
+        if len(attrs) != 3 * len(batch):  # path, attribute, value per path of the batch
+            raise GitCallFailed("unreadable git attributes")
+        if any(value in drivers for value in attrs[2::3]):
+            return True, origin
+    return False, origin
+
+
+def _attr_batches(paths: list[bytes]) -> Iterator[list[bytes]]:
+    """Consecutive batches of ``paths``, each at most ``ATTR_BATCH_PATHS`` paths and
+    ``ATTR_BATCH_BYTES`` bytes (every path counts its own bytes plus the NUL it is sent
+    with). A path longer than the byte limit forms a batch of its own."""
+    batch: list[bytes] = []
+    size = 0
+    for item in paths:
+        cost = len(item) + 1
+        if batch and (len(batch) >= ATTR_BATCH_PATHS or size + cost > ATTR_BATCH_BYTES):
+            yield batch
+            batch, size = [], 0
+        batch.append(item)
+        size += cost
+    if batch:
+        yield batch
 
 
 def _read_worktree(
@@ -1432,7 +1468,7 @@ def _read_worktree(
         if blocked:
             state, row = _failed_worktree(path, packages, name, FILTER_REASON)
             return state, (row, *package_rows)
-        raw = _git(path, *ALLOWED_GIT[0], timeout=timeout)
+        raw = _git(path, *ALLOWED_GIT[0], timeout=timeout, limit=GIT_LARGE_LIMIT)
     except GitCallFailed as exc:
         cut = str(exc).startswith("timeout") and budget.cut()
         reason = _unscanned(budget.budget_reason()) if cut else "worktree not readable"
diff --git a/tests/sweep/conftest.py b/tests/sweep/conftest.py
index 2efc03256..56bae6d1e 100644
--- a/tests/sweep/conftest.py
+++ b/tests/sweep/conftest.py
@@ -106,7 +106,9 @@ class GitFake:
             out = self.responses.get((str(cwd), args[0]), b"")
         if isinstance(out, BaseException):
             raise out
-        if callable(out):  # a canned response may compute its reply from the stdin it receives
+        if callable(
+            out
+        ):  # a canned response may compute its reply from the stdin it receives
             out = out(stdin)
         if isinstance(out, BaseException):
             raise out

Codegraph context
index_state=fresh checked_at=2026-12-22T18:54:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1443 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents of the symbols the diff changed (`_filter_blocks_status`, the new `_attr_batches`, the status call of `_read_worktree`) whose file is not in the diff: none outside tests. `_read_worktree` is called by `read_worktree` and `collect`, both in src/superclaude/cli/sweep/probes.py (a file in the diff); `read_worktree` is called by 13 tests (tests/sweep/test_probes_allowlist.py, tests/sweep/test_git_config_hole.py, tests/sweep/test_classify.py). `WorktreeState.status_read` is read by src/superclaude/cli/sweep/classify.py:629 and report.py:1122, whose behaviour does not change. Context only. The coordinator ran tests/sweep, tests/asks and tests/coord_watch: 2976 passed.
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
