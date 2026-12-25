597be371d1dbaa34b5d9f4d628a1460d5c5fe73d
Review one task for spec compliance.

Task brief: 
## Task 3: Make the path-safety pattern in `src/superclaude/cli/eval/artifact_layout.py` reject `.` and `..`

Depends on: Task 2

Audit finding C-0511. `_EVAL_ID_PATH_SAFETY_PATTERN` is `^[A-Za-z0-9_.-]{1,64}$`, so `compose_per_eval_dir(run_dir, "..")` returns `<run_dir>/per-eval/..`, which is the run folder itself, and `"."` returns `<run_dir>/per-eval/.`, which is the folder shared by all evaluations.

First add `test_compose_per_eval_dir_rejects_dot_names` to `tests/cli/eval/test_artifact_layout.py`: `compose_per_eval_dir(run_dir, ".")` and `compose_per_eval_dir(run_dir, "..")` each raise `ValueError`. The same test asserts that `compose_per_eval_dir` accepts `.hidden` and `a..b` (F4). Run the file and save the failing output. Then change the pattern so that exactly those two names are refused and every other name it accepts today stays accepted (for example a negative lookahead `(?!\.{1,2}$)` at the start). Update the pattern's docstring in one line.

Acceptance criteria:
- `./artifacts/t3-red.log` holds the output of `uv run pytest tests/cli/eval/test_artifact_layout.py -q` taken before the change, showing `test_compose_per_eval_dir_rejects_dot_names` failing.
- `./artifacts/t3-green.log` holds the output of `uv run pytest tests/cli/eval/test_artifact_layout.py tests/cli/eval/test_eval_id_regex.py tests/cli/eval/test_artifact_reproducibility.py -q` after the change, with every test passing.
- `my_eval-1.0`, `E1`, `.hidden` and `a..b` are still accepted by the pattern; `.`, `..`, the empty name, `../escape` and a name with a slash are refused. `tests/cli/eval/test_eval_id_regex.py` is not edited.
- `allocate_per_eval_paths` in the same file, which calls `compose_per_eval_dir`, is not edited and its tests pass.
(AC ids: T3.AC1..T3.ACk, the bullets under 'Acceptance criteria:' in order.)

Global constraints: 
## Constraints

- Only these files change: `src/superclaude/cli/eval/config.py`, `src/superclaude/cli/eval/artifact_layout.py`, `tests/cli/eval/test_hard_guard_real_home.py`, `tests/cli/eval/test_scratch_root_allowlist.py`, `tests/cli/eval/test_symlink_attacks.py`, `tests/cli/eval/test_artifact_layout.py`, `docs/eval/scratch-roots.md`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/isolation.py`, `src/superclaude/cli/eval/commands.py` and `src/superclaude/cli/eval/coverage.py` are not edited. The two checks in `isolation.py` change only through the shared helper.
- The tasks run in the order given (audit findings C-1047, then C-0423, then C-0511), so that no test points at the real home folder while the guard is being changed.
- No real evaluation run and no model call. No test in `tests/cli/eval/test_hard_guard_real_home.py` may read or write the real `~/.claude` (F2).
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q` and `make lint` run once, before the commit.
- Not part of this plan: a link deeper inside a folder given with `--output-dir` is still followed; a folder replaced by a link after the check; the path-safety pattern still uses `match` with `$`.
- Use `uv` for every Python command.

Start sha: 597be371d1dbaa34b5d9f4d628a1460d5c5fe73d
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/eval/artifact_layout.py b/src/superclaude/cli/eval/artifact_layout.py
index 500f5cbbb..c3080ffd9 100644
--- a/src/superclaude/cli/eval/artifact_layout.py
+++ b/src/superclaude/cli/eval/artifact_layout.py
@@ -98,8 +98,9 @@ _DATE_SEGMENT_FMT: str = "%Y-%m-%d"
 # The two patterns are deliberately separate defense-in-depth layers: this one
 # rejects path-traversal candidates at the layout boundary; EVAL_ID_PATTERN
 # enforces the strict schema form at the manifest loader boundary.
-_EVAL_ID_PATH_SAFETY_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")
+_EVAL_ID_PATH_SAFETY_PATTERN = re.compile(r"^(?!\.{1,2}$)[A-Za-z0-9_.-]{1,64}$")
 """Path-safety regex — permissive 64-char alphanumeric+underscore+dash+dot guard.
+The names ``.`` and ``..`` are refused (they name the shared or the parent folder).
 NOT the FR-SCH2 schema (see EVAL_ID_PATTERN below for that). The two patterns
 are deliberately separate defense-in-depth layers: this one rejects
 path-traversal candidates, the other enforces schema strict-form."""
diff --git a/tests/cli/eval/test_artifact_layout.py b/tests/cli/eval/test_artifact_layout.py
index 42092e727..1031e3a25 100644
--- a/tests/cli/eval/test_artifact_layout.py
+++ b/tests/cli/eval/test_artifact_layout.py
@@ -176,6 +176,18 @@ def test_compose_per_eval_dir_rejects_path_traversal(tmp_path: Path) -> None:
         compose_per_eval_dir(run_dir, "has slash/in-it")
 
 
+def test_compose_per_eval_dir_rejects_dot_names(tmp_path: Path) -> None:
+    """``.`` and ``..`` are refused; other names with dots stay accepted."""
+
+    run_dir = tmp_path / "run"
+    with pytest.raises(ValueError):
+        compose_per_eval_dir(run_dir, ".")
+    with pytest.raises(ValueError):
+        compose_per_eval_dir(run_dir, "..")
+    assert compose_per_eval_dir(run_dir, ".hidden").name == ".hidden"
+    assert compose_per_eval_dir(run_dir, "a..b").name == "a..b"
+
+
 def test_allocate_per_eval_paths_creates_subtree(tmp_path: Path) -> None:
     """FR-G4 AC: ``logs.jsonl``, ``tty.transcript``, ``artifacts/`` exist.
 

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-070922/artifacts/t3-red.log ---
.............F......                                                     [100%]
=================================== FAILURES ===================================
_________________ test_compose_per_eval_dir_rejects_dot_names __________________
tests/cli/eval/test_artifact_layout.py:183: in test_compose_per_eval_dir_rejects_dot_names
    with pytest.raises(ValueError):
E   Failed: DID NOT RAISE ValueError
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/cli/eval/test_artifact_layout.py::test_compose_per_eval_dir_rejects_dot_names
1 failed, 19 passed, 1 warning in 1.70s

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-070922/artifacts/t3-green.log ---
........................................................................ [ 75%]
.......................                                                  [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
95 passed, 1 warning in 2.11s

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
