bdff7125692d7f34104574d1a92a56dd6145f927
Review one task for spec compliance.

Task brief: ## Task 2: Make `build` find, check and return the run folder of the question

Depends on: Task 1

Change `build_command` in `src/superclaude/cli/asks/decide_commands.py` (lines 282-335). Keep today's checks and their order up to and including `_worktree_path(row)` (line 305): `depth_not_ready`, then `dd.build_refusal(...)`, which still refuses `already_decided` after a recorded result, then the worktree check. After the out-root is chosen (line 308):

- Out-root and lock file first. When the out-root or `<out-root>/build.lock` is a symbolic link (tested with `os.path.islink`, so a dangling link counts), when the out-root exists and is not a folder, or when `build.lock` exists and is not a regular file, refuse with exit 2, `run_dir_exists` and a `detail` that names that path (review finding M3 of the second plan review). No lock is taken, no run folder and no request is written. The `detail` of each refusal in this bullet ends with the exact words `Remove or rename that path, then run build again.` (review finding M4 of the second plan review).
- Lock. Take an exclusive lock with the existing `locked` helper of `src/superclaude/cli/engine/state.py` (lines 32-62), called as `locked(Path(root) / "build.lock", "build.lock")`. The helper opens `Path(path).parent / lock_name`, so this call opens exactly `<out-root>/build.lock`, the file the link check looked at; it also creates the out-root. Hold the lock for the search, the folder creation and the request write, so two builds cannot both find no folder and make one each. `_finish` (lines 224-247) already reports `LockTimeout` as `lock_timeout`. The build takes no other lock while it holds this one.
- Search. A candidate is an entry directly under the out-root whose whole name is a UTC stamp as `dd.make_run_id` writes it (`src/superclaude/cli/asks/decision_decide.py:211-213`: eight digits, `T`, six digits, `Z`), then `-`, this row's ledger code, `-`, the wanted depth. Other names are ignored, so folders of other questions and other depths are never opened. When the row has no ledger code, the search is skipped and a new folder is made as today under the fallback name `ask`: such folders are not told apart by question, so none is reused. The ledger fold gives every row its code (`src/superclaude/cli/asks/decision_fold.py:456`), so this is a guard, and no test is added for it.
- No candidate: make the new folder and write `request.json` exactly as today (lines 309-333), inside the lock. The output of a fresh build keeps today's keys and values.
- Exactly one candidate, checked in this order. It is a real folder, not a symbolic link. Its `request.json`, read with `_read_json` (lines 165-181, which refuses links and non-regular files), equals the request `dd.build_request` gives now for this ask with the folder's name as `run_id` and the folder's resolved path as `output_dir`. Then one of two states is intact. Untouched: the folder holds `request.json` and no other entry; return it with `result_present` false. Finished: something is at `result.json`, tested with `os.path.lexists` so a link is seen without being followed, and `_read_json` returns a JSON object for it; return it with `result_present` true. The returned output has the keys of a fresh build (`status: built`, `run_dir`, `worktree`, `request`) plus `reused: true` and `result_present`. No run folder and no request is written.
- Every other case is refused with exit 2 and `run_dir_exists`: the entry is a link or not a folder; `request.json` is missing, is not readable JSON or differs from the request this ask gives now; something is at `result.json` that is a link or is not a JSON object; the folder holds another entry and no readable result (a Decide run started there and recorded no result, or something else wrote into it); or more than one candidate exists. No new folder is made and no existing file is changed.
- The `detail` of each refusal of a run folder (review finding M4 of the second plan review) names the folder path, or every candidate path when there are several, gives the reason in plain words, and ends with what the person does: check whether a Decide run is still working in the folder; when none is and nothing in it is needed, move the folder out of the out-root and run build again. The `detail` holds `run build again` exactly so, with no code marks around `build`, because Task 3 asserts that string (review finding M5 of the second plan review). A question whose folder is refused goes to the person, as `refs/watch.md` line 25 already says for every refusal.

Update the docstring of `build_command` (the CLI help text) to say when an existing run folder is returned, the two added output keys, and the cases of `run_dir_exists`.

Run `uv run pytest tests/asks/test_decision_decide_commands.py -q` and save the output to `./artifacts/t2-green.log`.

Covers: REQ-1646001, REQ-1646003

Acceptance criteria:
- The test of Task 1 passes: a second build before `route`, in a later second and in the same second, returns the first run folder with exit 0, `reused` true, `result_present` false and unchanged `request.json` bytes.
- Every existing test of `tests/asks/test_decision_decide_commands.py` passes in `./artifacts/t2-green.log`, including `test_build_never_follows_an_existing_run_folder` (a planted link under a run-folder name is still refused `run_dir_exists` and its target stays empty), `test_one_second_holds_two_run_folders_of_two_depths`, `test_a_second_build_of_another_pipeline_is_accepted_and_of_the_same_is_not` and the `test_as_shipped_*` tests.
- The lock call is `locked(Path(root) / "build.lock", "build.lock")` and the link check before it tests the same path, `<out-root>/build.lock`.
- The trial's folder scan `_built` (lines 1085-1095) still works with `build.lock` in the out-root: it skips an entry that has no readable `request.json`.
- `git diff --stat` for this task names only `src/superclaude/cli/asks/decide_commands.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decide_commands.py:282
Global constraints: - Product code changes only in `src/superclaude/cli/asks/decide_commands.py`: the body and docstring of `build_command` (lines 282-335), one import of `locked`, and at most two small private helpers beside `_read_json` (lines 165-181). No change to `src/superclaude/cli/asks/decision_decide.py`: `BUILD_REFUSALS` keeps its tokens and no refusal token is added. A folder that cannot be reused is refused with the existing token `run_dir_exists` and a `detail` text.
- In `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, one bullet is added and the end of one other bullet changes (Task 4; review finding M2 of the second plan review). The scope decision behind it is recorded in `./source.md`, section "Review findings the new plan must answer": the coordinator did not answer the scope question, the orchestration run told the worker to decide, and the worker chose this. It is the worker's choice, not the owner's, and the pull request says so. No other skill, agent or command file changes.
- Tests change only in `tests/asks/test_decision_decide_commands.py` and `tests/skills/test_coordinator_decide_step.py`. The one documentation change is the `build` row of `docs/reference/decision-ledger.md` (line 155).
- The source's scope limits hold: no redesign of the decision pipeline, no run-count policy, no enabling of a switched-off run depth, and the request-construction and eligibility rules of `decision_decide.py` (tested in `tests/asks/test_decision_decide_build.py`) stay as they are. A limit on the number of Decide runs in one coordinator wake is separate work and is named as such in the pull request.
- No task starts a Decide run or calls a model. Tests use invented text, the pinned clock of the test module and saved files under `tmp_path`.
- Recovery never writes into, renames or deletes an existing run folder. No path it opens is reached through a symbolic link: a linked out-root, a linked lock file, a linked run folder and a linked `request.json` or `result.json` are each refused. The link checks for the out-root and the lock file are a check followed by an open, the same pattern as `src/superclaude/cli/asks/decision_store.py:390`; they are not atomic.
- Known limit, to be written in the pull request: a helper that has started and has not yet run its intake step leaves a folder that still holds only `request.json`. A build in that short gap returns the folder. The change narrows the two-helper case; it does not close it.
- Wording rule for code comments, docstrings, the reference row and test names: say "no run folder and no request is written" for a reuse or a refusal, never "nothing is written", because the lock file `build.lock` is created in the out-root.
- While building, run only the affected test files. Before the commit, outside this plan: `tests/sweep` and `tests/asks` are run on the branch (it already holds `origin/integration` at `62c0bbaaf`), then the full test run once.
Start sha: bdff7125692d7f34104574d1a92a56dd6145f927
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decide_commands.py b/src/superclaude/cli/asks/decide_commands.py
index 7bbe8af74..3cd51f548 100644
--- a/src/superclaude/cli/asks/decide_commands.py
+++ b/src/superclaude/cli/asks/decide_commands.py
@@ -28,7 +28,7 @@ import click
 
 from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
 from superclaude.cli.engine.orca import orca_runner
-from superclaude.cli.engine.state import LockTimeout, write_atomic
+from superclaude.cli.engine.state import LockTimeout, locked, write_atomic
 
 from . import decide_worker, decision_record, decision_shadow, decision_store
 from . import decision_decide as dd
@@ -181,6 +181,57 @@ def _read_json(path: Path) -> Any:
             os.close(fd)
 
 
+_PATH_STEP = "Remove or rename that path, then run build again."
+_FOLDER_STEP = (
+    "Check whether a Decide run is still working in the folder; when none is and nothing "
+    "in it is needed, move the folder out of the out-root and run build again."
+)
+
+
+def _unusable_out_root(root: Path) -> str | None:
+    """Why ``build`` may not open the out-root or its lock file ``build.lock``, else None.
+
+    A check followed by an open (``locked``), not atomic. A link is never followed, dangling or not.
+    """
+    lock = root / "build.lock"
+    if os.path.islink(root):
+        return f"{root} is a symbolic link."
+    if os.path.lexists(root) and not root.is_dir():
+        return f"{root} is not a folder."
+    if os.path.islink(lock):
+        return f"{lock} is a symbolic link."
+    if os.path.lexists(lock) and not lock.is_file():
+        return f"{lock} is not a regular file."
+    return None
+
+
+def _result_present(run_dir: Path, request: dict | None) -> bool:
+    """Whether the intact run folder ``run_dir`` holds a result; exit 2 for one that is not intact.
+
+    Intact: a real folder whose ``request.json`` equals ``request`` (None when ``run_dir`` is a
+    link) and that holds nothing else, or a readable ``result.json``. Nothing in it is changed.
+    """
+    result = run_dir / "result.json"
+    if request is None or not run_dir.is_dir():
+        why = "it is a symbolic link or not a folder"
+    elif (stored := _read_json(run_dir / "request.json")) is None:
+        why = "its request.json is missing, a link or not readable JSON"
+    elif stored != request:
+        why = "its request.json is not the request this question gives now"
+    elif os.path.lexists(result):  # lexists: a link is seen, never followed
+        if isinstance(_read_json(result), dict):
+            return True
+        why = "its result.json is a link or not a JSON object"
+    elif os.listdir(run_dir) == ["request.json"]:
+        return False
+    else:
+        why = (
+            "a Decide run started there and recorded no result, or something else wrote "
+            "into it"
+        )
+    raise _Stop(2, "run_dir_exists", f"{run_dir}: {why}. {_FOLDER_STEP}")
+
+
 def _models_totals(path: Path) -> tuple[int | None, float | None]:
     """``(tokens, seconds)`` summed over the rows of ``models.jsonl``; None for a value no row has."""
     try:
@@ -280,13 +331,24 @@ def decide_group() -> None:
     help="Switched off for now (depth_not_ready): every run is built as v0.",
 )
 def build_command(ask_id: str, out_root: Path | None, depth: str | None) -> None:
-    """Write ``request.json`` for ASK_ID in a new run folder, or refuse with a token and no draft.
+    """Write ``request.json`` for ASK_ID in a new run folder, or return the one it already has.
+
+    When the out-root already holds one run folder of this question and depth and no result is
+    recorded, that folder is returned with ``reused`` true and no run folder and no request is
+    written: ``result_present`` is false when it holds only its request and true when it holds a
+    readable result (go to ``route``, start no run). A build takes the lock file ``build.lock`` in
+    the out-root.
 
-    Refusals (exit 2, nothing written): unmatched, not_open, already_decided, no_category,
+    Refusals (exit 2, no run folder and no request is written): unmatched, not_open,
+    already_decided, no_category,
     bad_quality, multi_question, fewer_than_two_options, no_worktree (the ledger row names no
     worker checkout), worktree_gone (that checkout is not listed by git or not on disk), run_dir_exists,
     depth_not_ready (``--depth`` was given: the deeper paths are switched off and every request is
     built as ``v0``, whatever the ask's category).
+    ``run_dir_exists`` covers a run folder that cannot be reused (a link, a missing or unreadable
+    request, a request of another question, a run that started and recorded no result, a damaged
+    result, more than one folder) and an out-root or lock file that is a link or of the wrong kind;
+    ``detail`` names the path and what to do next.
     The request names the worker's checkout (``origin.worktree``, also printed as ``worktree``): Decide
     reads the files of the question there, and its absolute ``output_dir`` is in this checkout.
     """
@@ -306,31 +368,62 @@ def build_command(ask_id: str, out_root: Path | None, depth: str | None) -> None
             row
         )  # before any folder is made: a refusal writes nothing
         root = out_root if out_root is not None else state.root / DEFAULT_OUT_ROOT
-        run_id = dd.make_run_id(utc_now(), row.get("code") or "ask", wanted)
-        run_dir = Path(root) / run_id
-        try:
-            run_dir.parent.mkdir(parents=True, exist_ok=True)
-            run_dir.mkdir()  # new directory only: an existing folder or a planted link is refused
-        except FileExistsError as exc:
-            raise _Stop(2, "run_dir_exists") from exc
-        request = dd.build_request(
-            row,
-            state.classified[ask_id],
-            run_id=run_id,
-            output_dir=str(run_dir.resolve()),
-            worktree=str(worktree),
-            depth=wanted,
-        )
-        fd = os.open(run_dir / "request.json", _FILE_FLAGS, 0o644)
-        with os.fdopen(fd, "w", encoding="utf-8") as handle:
-            json.dump(request, handle, indent=2)
-            handle.write("\n")
-        return {
-            "status": "built",
-            "run_dir": str(run_dir.resolve()),
-            "worktree": str(worktree),
-            "request": request,
-        }
+        unusable = _unusable_out_root(Path(root))
+        if unusable:
+            raise _Stop(2, "run_dir_exists", f"{unusable} {_PATH_STEP}")
+
+        def request_for(run_dir: Path) -> dict:
+            return dd.build_request(
+                row,
+                state.classified[ask_id],
+                run_id=run_dir.name,
+                output_dir=str(run_dir.resolve()),
+                worktree=str(worktree),
+                depth=wanted,
+            )
+
+        def built(run_dir: Path, request: dict, **more) -> dict:
+            return {
+                "status": "built",
+                "run_dir": str(run_dir.resolve()),
+                "worktree": str(worktree),
+                "request": request,
+                **more,
+            }
+
+        # One lock for the search, the new folder and its request: two builds never make one each.
+        with locked(Path(root) / "build.lock", "build.lock"):
+            code = row.get("code")
+            # Without a ledger code the folders are named ``ask`` for every question: none is reused.
+            named = re.compile(
+                rf"\d{{8}}T\d{{6}}Z-{re.escape(code or '')}-{re.escape(wanted)}"
+            )
+            found = sorted(
+                p for p in Path(root).iterdir() if code and named.fullmatch(p.name)
+            )
+            if len(found) > 1:
+                paths = ", ".join(str(p) for p in found)
+                raise _Stop(
+                    2,
+                    "run_dir_exists",
+                    f"{paths}: more than one run folder of this question and depth. {_FOLDER_STEP}",
+                )
+            if found:
+                run_dir = found[0]
+                request = None if run_dir.is_symlink() else request_for(run_dir)
+                present = _result_present(run_dir, request)
+                return built(run_dir, request, reused=True, result_present=present)
+            run_dir = Path(root) / dd.make_run_id(utc_now(), code or "ask", wanted)
+            try:
+                run_dir.mkdir()  # new directory only: an existing folder or a planted link is refused
+            except FileExistsError as exc:
+                raise _Stop(2, "run_dir_exists") from exc
+            request = request_for(run_dir)
+            fd = os.open(run_dir / "request.json", _FILE_FLAGS, 0o644)
+            with os.fdopen(fd, "w", encoding="utf-8") as handle:
+                json.dump(request, handle, indent=2)
+                handle.write("\n")
+            return built(run_dir, request)
 
     _finish(run)
 
diff --git a/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t2-green.log b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t2-green.log
new file mode 100644
index 000000000..a5bee3685
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t2-green.log
@@ -0,0 +1,9 @@
+........................................................................ [ 72%]
+............................                                             [100%]
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1646
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+100 passed, 1 warning in 4.32s
Codegraph context
index_state: fresh
checked_at: 2026-12-25T06:18:15Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1646
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1646
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: build_command is a click command with no Python caller; _built (decide_commands.py) scans the same out-root.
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
