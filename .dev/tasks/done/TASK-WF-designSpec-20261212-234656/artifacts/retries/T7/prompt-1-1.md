77553b28489f9ae29fb5a948341dab186e51b51a
Review one task for spec compliance.

Task brief: ## Task 7: Add the test that an Orca child starts in the worker's folder

Depends on: Task 1, Task 4

Covers: REQ-1330001

Add `test_an_orca_child_starts_in_the_worker_folder` to `tests/engine/test_worker.py` (design spec section 8.3, row for D-2). The test calls `trusted_root_or_skip()` of Task 2 first, writes an executable `#!/bin/sh` script under `tmp_path` that records `pwd` into a file under `tmp_path`, passes its absolute path as `ORCA_CLI_COMMAND`, and runs one tick with the `orca_where` behavior of Task 1 (`refs=["fake_modules:S_orca_where"]`). `engine/orca.py` `orca_runner` (line 30) passes no `cwd=`, so the child inherits the worker's folder.

Acceptance criteria:
- The recorded `pwd` is `/`, so every Orca child of the worker inherits the trusted folder.
- The test needs no live Orca and passes on a host that has none.
- `uv run pytest tests/engine/test_worker.py -k orca_child -q` passes.

AC ids (Ti.ACk):
T7.AC1: The recorded `pwd` is `/`, so every Orca child of the worker inherits the trusted folder.
T7.AC2: The test needs no live Orca and passes on a host that has none.
T7.AC3: `uv run pytest tests/engine/test_worker.py -k orca_child -q` passes.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 77553b28489f9ae29fb5a948341dab186e51b51a
Diff against the start snapshot: 
--- file tests/engine/test_worker.py ---
--- a/tests/engine/test_worker.py
+++ b/tests/engine/test_worker.py
@@ -1259,3 +1259,23 @@
     assert ran_ok(result)
     folder = state.module_state_path(where.key, "fake", inside).parent
     assert json.loads((folder / "where.json").read_text())["cwd"] == "/"
+
+
+def test_an_orca_child_starts_in_the_worker_folder(where, tmp_path):
+    # engine/orca.py passes no cwd=, so a child of the worker inherits the worker's folder
+    trusted_root_or_skip()
+    where_pwd = tmp_path / "orca-pwd"
+    orca = tmp_path / "fake-orca"
+    orca.write_text(f'#!/bin/sh\npwd > "{where_pwd}"\n')
+    orca.chmod(0o755)
+
+    result = worker.run_tick(
+        where.root,
+        specs=[spec_for("orca_where")],
+        refs=["fake_modules:S_orca_where"],
+        state_home=where.home,
+        env={**ENV, "ORCA_CLI_COMMAND": str(orca)},
+    )
+
+    assert ran_ok(result)
+    assert where_pwd.read_text().strip() == "/"

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: tests only; no production symbol changed. The behavior orca_where is from Task 1 (tests/engine/fake_modules.py); engine/orca.py orca_runner passes no cwd=. The saved run is ./artifacts/t7-run.log under /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/ (you may read it; cite it as ./artifacts/t7-run.log:<line>).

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
