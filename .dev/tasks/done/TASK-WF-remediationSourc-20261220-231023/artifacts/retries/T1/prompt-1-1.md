22cfdb7e1ee8a4c5fb2262e634e2af766d8c21d0
Review one task for spec compliance.

Task brief: T1 = "Task 1: Rewrite the body of own_project_keys in relay.py". Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/TASK-WF-remediationSourc-20261220-231023.md lines 27-50 (read that task section; the other tasks 2 to 6 own the test edits and are not part of this review). Task text: In `src/superclaude/cli/asks/relay.py`, replace the body of `own_project_keys` (the `own = {_project_key(root)}` line, the `folders = [Path(root).parent]` list, the worktree-folder append and the loop over `folder.iterdir()`) so the keys come from the sweep's project scope. Keep the early `return frozenset()` for a payload with no root. The new body is: `scope = project_scope(Path(root))`; `own = {_project_key(root)} | {_project_key(str(f)) for f in scope.folders}`; `if scope.worktree_folder is not None:` then in a `try:` `own |= {_project_key(str(p)) for p in scope.worktree_folder.iterdir() if p.is_dir()}` with `except OSError: pass`; `return frozenset(own)`. The raw `_project_key(root)` stays so a symlinked root keeps its current key (`project_scope` resolves the root). Keep the comment that the folder encoding is lossy and that keys are compared against real folders, never by prefix. Update the two docstrings that still say "every folder beside it under the checkout's parent": the one of `own_project_keys` and the one of `own_project_asks`; they now say that the keys are those of the checkout root, its main checkout, the sweep's worktree folder and the real folders in that worktree folder. The docstring also states a known limit: the keys cover only worktree folders that still exist, so an ask from a worker whose worktree folder is already removed is not in the set (unchanged by this change), and for rows already stored the outcome reads as 'for newly scanned asks'. Do not touch `scope.py`, `_in_project`, `own_project_asks`, `expired_asks` or `_scan`.
Acceptance criteria:
T1.AC1: `own_project_keys` no longer reads `Path(root).parent`; it returns the keys of the root, the main checkout, the worktree folder and each real child directory of the worktree folder, and for a payload whose root has no usable `.git` it returns only the root's key.
T1.AC2: The keys cover only worktree folders that still exist; an ask from a worker whose worktree folder is already removed is not in the set (known limit, unchanged by this change).
T1.AC3: The dependents `own_project_asks` (`relay.py`), `expired_asks` and `_scan` (the `scanned_keys` argument of `store.observe`), plus `record_scan` in `src/superclaude/cli/asks/decision_ingest.py` (through `own_project_asks`), keep working unchanged and now read the one corrected set.
T1.AC4: `git diff --stat` shows only `src/superclaude/cli/asks/relay.py` changed for this task; `scope.py` and the import list of `relay.py` are untouched, so `tests/engine/test_import_boundaries.py` still passes.
T1.AC5: `uv run pytest tests/engine/test_import_boundaries.py tests/sweep/test_relay_contract.py -q` passes (saved log: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/artifacts/t1-test.log, last lines show 64 passed).
T1.AC6: Start state: none, launch path unchanged: src/superclaude/cli/asks/relay.py:306
Global constraints: (from the plan's `## Constraints`) 1. Change only `src/superclaude/cli/asks/relay.py` and `tests/asks/test_asks.py`; `src/superclaude/cli/sweep/scope.py` stays unchanged and `relay.py` gets no new import (`project_scope` is already imported at line 32 and `tests/engine/test_import_boundaries.py` already lists `superclaude.cli.sweep.scope`). 2. `_in_project`, the expiry handling and the no-usable-root rule stay as they are. 3. `own_project_keys` stays the one shared set read by `own_project_asks`, `expired_asks` and, as `scanned_keys`, by `store.observe`; no second helper, no key filter in `_scan`, `send` or `pending_relays`, and no migration of rows already stored under a foreign key. 4. Never compare project keys by string prefix: the key encoding is lossy (`/` and `-` both become `-`), so `IronClaude-tools` must not match `IronClaude`. 5. Tests build their folder layouts under `tmp_path` and never touch the real worktree or home folders of the machine.
Start sha: 22cfdb7e1ee8a4c5fb2262e634e2af766d8c21d0
Diff against the start snapshot: git diff 22cfdb7e1ee8a4c5fb2262e634e2af766d8c21d0 -- src tests (the only changed file is src/superclaude/cli/asks/relay.py; read it live at /home/coder/workspaces/worktrees/IronClaude/issue-1238/src/superclaude/cli/asks/relay.py lines 170-245 and compare with the start tree with `git show` unavailable to you, so the hunks are given here):
@@ -172,9 +172,16 @@ def _project_key(path: str) -> str:
 def own_project_keys(payload: dict) -> frozenset[str]:
-    """The Claude project folder keys this scan could have seen: the checkout's own, that of every
-    folder beside it under the checkout's parent folder, and that of every folder in the sweep's
-    worktree folder (`<main.parent>/worktrees/<main.name>`). Empty when the payload has no root.
+    """The Claude project folder keys this scan could have seen, taken from the sweep's own project
+    scope (``project_scope``): the checkout root's, the project's main checkout, the sweep's
+    worktree folder (`<main.parent>/worktrees/<main.name>`) and every folder in that worktree
+    folder. A root with no usable ``.git`` gives only its own key. Empty when the payload has no
+    root. The set is the same from the main checkout and from a worker worktree inside the
+    worktree folder; an unrelated project folder beside the main checkout is not in it.
+
+    Known limit: only worktree folders that still exist are listed, so an ask of a worker whose
+    worktree folder is already removed is not in the set (read this as "for newly scanned asks":
+    rows already stored are not touched).
@@ -183,17 +190,18 @@ def own_project_keys(payload: dict) -> frozenset[str]:
-    # `IronClaude-tools/issue-5` pass: compare against the real sibling folders instead.
-    own = {_project_key(root)}
-    # With a main-checkout root (the engine tick's `--root`) the workers' worktrees are not beside the
-    # root: they sit in the sweep's own worktree folder, `<main.parent>/worktrees/<main.name>`.
-    folders = [Path(root).parent]
-    worktree_folder = project_scope(Path(root)).worktree_folder
-    if worktree_folder is not None:
-        folders.append(worktree_folder)
-    for folder in folders:
+    # `IronClaude-tools/issue-5` pass: compare against the real folders of the project's scope,
+    # never by prefix.
+    scope = project_scope(Path(root))
+    # The raw root key stays so a symlinked root keeps its current key (`project_scope` resolves it).
+    own = {_project_key(root)} | {_project_key(str(f)) for f in scope.folders}
+    if scope.worktree_folder is not None:
         try:
-            own |= {_project_key(str(p)) for p in folder.iterdir() if p.is_dir()}
+            own |= {
+                _project_key(str(p))
+                for p in scope.worktree_folder.iterdir()
+                if p.is_dir()
+            }
         except OSError:
             pass
     return frozenset(own)
@@ -202,10 +210,11 @@ def own_project_keys(payload: dict) -> frozenset[str]:
 def own_project_asks(payload: dict) -> list[dict]:
-    A transcript ask is kept when its Claude project folder is the checkout's own or that of a
-    folder beside it under the checkout's parent worktree folder; an ask of a Run-scoped worker (row id ``orca:...``)
-    is kept too. With no known root nothing from a transcript is kept. A dropped ask stays in the
-    sweep report; it is only never recorded or relayed here.
+    A transcript ask is kept when its Claude project folder is one of ``own_project_keys``: the
+    checkout's own, the project's main checkout, the sweep's worktree folder or a folder in it;
+    an ask of a Run-scoped worker (row id ``orca:...``) is kept too. With no known root nothing
+    from a transcript is kept. A dropped ask stays in the sweep report; it is only never recorded
+    or relayed here.
(The diff above drops unchanged context lines and the "-/+ " prefixes mean removed/added; docstring and comment edits are in the same `own_project_keys` and `own_project_asks` functions. No other file differs from the start tree.)
Codegraph context: index_state: fresh; checked_at: 2026-12-20T23:15:52Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1238; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1238. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents of the changed `own_project_keys` that are not in the diff (confirmed by Grep): `record_scan` at src/superclaude/cli/asks/decision_ingest.py:335 (calls `relay.own_project_asks`); tests tests/asks/test_asks.py:104 `test_a_main_checkout_root_keeps_the_asks_of_its_worktrees` and the test at tests/asks/test_asks.py:71-101 `test_only_the_destination_projects_asks_are_kept` (that test builds a root with no `.git`, so after this change its sibling worktree ask is dropped; Task 2 of the plan rewrites it, so it is expected to fail until Task 2). In the same file: `own_project_asks` (relay.py:219), `expired_asks` (:238), `_scan` (:473, :478).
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
