13c7c82c1f77bd0992b0cf77b2fe6d2cce736f81
Review one task for spec compliance.

Task brief: 
## Task 2: Change `_resolve_prefix` so the allowed folder's own name is not resolved

Depends on: Task 1

Audit finding C-0423. `_resolve_prefix` in `src/superclaude/cli/eval/config.py` returns `Path(prefix).expanduser().resolve(strict=False)`, which follows a link in the last name. The candidate path is fully resolved, so a path below an allowed folder that is a link is accepted in the link's target.

First add three tests, run the two test files and save the failing output:

- `test_symlinked_root_does_not_allow_its_target` in `tests/cli/eval/test_scratch_root_allowlist.py`: a folder inside `tmp_path`, a link to it inside `tmp_path`, an `EvalConfig` whose `allowed_scratch_roots` holds only the link; `resolve_scratch_root(link / "x", config=config)` raises `ScratchRootViolation`.
- `test_root_below_a_symlinked_parent_is_accepted` in the same file: a real folder `real/root` inside `tmp_path`, a link `parent-link` to `real`, an `EvalConfig` that allows `parent-link / "root"`; `resolve_scratch_root(parent-link / "root" / "x", config=config)` returns `real / "root" / "x"` resolved. This test passes before the change and guards against a fix that ignores links entirely.
- `test_allowlisted_symlink_root_is_refused_before_any_write` in `tests/cli/eval/test_symlink_attacks.py`: an empty target folder, a link to it, an `EvalConfig` that allows only the link; `HomeIsolation(eval_id="E1", home_root=link, session_id=...).setup(config=config)` raises `HomeContainmentViolation` with `check == "scratch_root_allowlist"`, and the target folder is still empty afterwards.

Then change `_resolve_prefix`: expand `~`, make the path absolute without following links (`Path.absolute()`), resolve the parent with `resolve(strict=False)`, and append the last name unresolved. Update its docstring to say so. A root whose last name is `..` then never matches a resolved candidate, which refuses instead of allowing.

In `tests/cli/eval/test_scratch_root_allowlist.py` also change the expected values that assumed the old behaviour, so they do not depend on the machine: in `test_resolve_prefix_helper_handles_relative_and_absolute` the expected values become `Path("/tmp").resolve() / "eval-runs"` and `Path(".dev").resolve() / "eval-runs"`, and in `test_rejects_non_allowlisted_paths` the last assertion expects `Path("/tmp").resolve() / "eval-runs"` in `err.allowed`.

Acceptance criteria:
- `./artifacts/t2-red.log` holds the output of `uv run pytest tests/cli/eval/test_scratch_root_allowlist.py tests/cli/eval/test_symlink_attacks.py -q` taken before the change to `_resolve_prefix`; it shows `test_symlinked_root_does_not_allow_its_target` and `test_allowlisted_symlink_root_is_refused_before_any_write` failing and `test_root_below_a_symlinked_parent_is_accepted` passing.
- `./artifacts/t2-green.log` holds the output of `uv run pytest tests/cli/eval/test_scratch_root_allowlist.py tests/cli/eval/test_symlink_attacks.py tests/cli/eval/test_hard_guard_real_home.py tests/cli/eval/test_path_containment.py tests/cli/eval/test_containment.py tests/cli/eval/test_defense_in_depth.py tests/cli/eval/test_scratch_root_policy.py tests/cli/eval/test_home_isolation_extend.py -q` after the change, with every test passing.
- The three callers of the helper keep working without an edit: `resolve_scratch_root` (`src/superclaude/cli/eval/config.py`), `containment_guard` and `HomeIsolation.setup` (`src/superclaude/cli/eval/isolation.py`). `git diff --stat` shows no change to `isolation.py` or `commands.py`.
- The refusal is a `ScratchRootViolation`, which `eval run` already turns into exit code 2 in `src/superclaude/cli/eval/commands.py` (the `except ScratchRootViolation` block after the output-folder check); `test_scratch_root_violation_exit_code_is_two` still passes. For a linked allowed folder, exit code 2 rests on reading that code, not on a command test (F3).
- `_resolve_prefix(Path("/tmp/eval-runs"))` equals `Path("/tmp").resolve() / "eval-runs"`, and a relative root is anchored at the current folder.
(AC ids: T2.AC1..T2.ACk, the bullets under 'Acceptance criteria:' in order.)

Global constraints: 
## Constraints

- Only these files change: `src/superclaude/cli/eval/config.py`, `src/superclaude/cli/eval/artifact_layout.py`, `tests/cli/eval/test_hard_guard_real_home.py`, `tests/cli/eval/test_scratch_root_allowlist.py`, `tests/cli/eval/test_symlink_attacks.py`, `tests/cli/eval/test_artifact_layout.py`, `docs/eval/scratch-roots.md`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/isolation.py`, `src/superclaude/cli/eval/commands.py` and `src/superclaude/cli/eval/coverage.py` are not edited. The two checks in `isolation.py` change only through the shared helper.
- The tasks run in the order given (audit findings C-1047, then C-0423, then C-0511), so that no test points at the real home folder while the guard is being changed.
- No real evaluation run and no model call. No test in `tests/cli/eval/test_hard_guard_real_home.py` may read or write the real `~/.claude` (F2).
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q` and `make lint` run once, before the commit.
- Not part of this plan: a link deeper inside a folder given with `--output-dir` is still followed; a folder replaced by a link after the check; the path-safety pattern still uses `match` with `$`.
- Use `uv` for every Python command.

Start sha: 13c7c82c1f77bd0992b0cf77b2fe6d2cce736f81
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/eval/config.py b/src/superclaude/cli/eval/config.py
index 2f9db4795..60c9adfed 100644
--- a/src/superclaude/cli/eval/config.py
+++ b/src/superclaude/cli/eval/config.py
@@ -151,15 +151,20 @@ class ScratchRootViolation(Exception):
 
 
 def _resolve_prefix(prefix: Path) -> Path:
-    """Resolve an allowlist entry to its absolute, symlink-free form.
+    """Make an allowlist entry absolute, resolving its parent but not its own name.
 
     ``EvalConfig`` ships relative defaults (``.dev/eval-runs``) so the
-    repo-local prefix anchors against the process CWD. ``strict=False``
-    keeps the helper usable in tests / fresh checkouts where the scratch
-    directory may not yet exist.
+    repo-local prefix anchors against the process CWD. Links in the
+    parent are resolved (``strict=False`` keeps the helper usable in
+    tests / fresh checkouts where the scratch directory may not yet
+    exist), but the entry's last name is kept as written: candidates
+    are fully resolved, so an entry that is itself a symlink (or whose
+    last name is ``..``) matches no candidate and is refused instead of
+    allowing the link's target.
     """
 
-    return Path(prefix).expanduser().resolve(strict=False)
+    absolute = Path(prefix).expanduser().absolute()
+    return absolute.parent.resolve(strict=False) / absolute.name
 
 
 def resolve_scratch_root(
diff --git a/tests/cli/eval/test_scratch_root_allowlist.py b/tests/cli/eval/test_scratch_root_allowlist.py
index 1773aeff4..f2fe0c625 100644
--- a/tests/cli/eval/test_scratch_root_allowlist.py
+++ b/tests/cli/eval/test_scratch_root_allowlist.py
@@ -133,7 +133,7 @@ def test_rejects_non_allowlisted_paths(candidate: str) -> None:
     # The resolved allowlist used for the check is recorded so doctor /
     # reporter callers can render it verbatim.
     assert err.allowed
-    assert Path("/tmp/eval-runs").resolve() in err.allowed
+    assert Path("/tmp").resolve() / "eval-runs" in err.allowed
 
 
 def test_violation_message_includes_offending_path() -> None:
@@ -212,9 +212,38 @@ def test_resolve_prefix_helper_handles_relative_and_absolute(tmp_path: Path) ->
 
     assert (
         config_module._resolve_prefix(Path("/tmp/eval-runs"))
-        == Path("/tmp/eval-runs").resolve()
+        == Path("/tmp").resolve() / "eval-runs"
     )
     assert (
         config_module._resolve_prefix(Path(".dev/eval-runs"))
-        == Path(".dev/eval-runs").resolve()
+        == Path(".dev").resolve() / "eval-runs"
     )
+
+
+# --- symlinks: a linked root does not allow its target (C-0423) -----------
+
+
+def test_symlinked_root_does_not_allow_its_target(tmp_path: Path) -> None:
+    """An allowed root that is itself a link must not allow the link's target."""
+
+    target = tmp_path / "target"
+    target.mkdir()
+    link = tmp_path / "link"
+    link.symlink_to(target)
+    config = EvalConfig(allowed_scratch_roots=(link,))
+
+    with pytest.raises(ScratchRootViolation):
+        resolve_scratch_root(link / "x", config=config)
+
+
+def test_root_below_a_symlinked_parent_is_accepted(tmp_path: Path) -> None:
+    """A link in a *parent* of the root is still resolved (e.g. macOS ``/tmp``)."""
+
+    real = tmp_path / "real"
+    (real / "root").mkdir(parents=True)
+    parent_link = tmp_path / "parent-link"
+    parent_link.symlink_to(real)
+    config = EvalConfig(allowed_scratch_roots=(parent_link / "root",))
+
+    resolved = resolve_scratch_root(parent_link / "root" / "x", config=config)
+    assert resolved == (real / "root" / "x").resolve()
diff --git a/tests/cli/eval/test_symlink_attacks.py b/tests/cli/eval/test_symlink_attacks.py
index ebae5d4dc..f358ccb11 100644
--- a/tests/cli/eval/test_symlink_attacks.py
+++ b/tests/cli/eval/test_symlink_attacks.py
@@ -294,6 +294,29 @@ class TestScratchSymlinkToHome:
         assert partials == []
         assert not iso.is_set_up
 
+    def test_allowlisted_symlink_root_is_refused_before_any_write(
+        self, tmp_path: Path
+    ) -> None:
+        """The allowlist itself names a symlink (audit finding C-0423).
+
+        An allowlist entry that is a link must not allow the link's
+        target: the entry's own name is not resolved, the candidate is,
+        so the two never match and setup refuses before ``mkdtemp``.
+        """
+
+        target = tmp_path / "LINK_TARGET"
+        target.mkdir()
+        link = tmp_path / "allowed-link"
+        link.symlink_to(target)
+        config = EvalConfig(allowed_scratch_roots=(link,))
+
+        iso = _build(link)
+        with pytest.raises(HomeContainmentViolation) as exc_info:
+            iso.setup(config=config)
+
+        assert exc_info.value.check == "scratch_root_allowlist"
+        assert list(target.iterdir()) == []
+
 
 # ---------------------------------------------------------------------------
 # Attack vector 2 — per-eval HOME mkdtemp returned a symlink escape

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-070922/artifacts/t2-red.log ---
....................F....F...........                                    [100%]
=================================== FAILURES ===================================
________________ test_symlinked_root_does_not_allow_its_target _________________
tests/cli/eval/test_scratch_root_allowlist.py:235: in test_symlinked_root_does_not_allow_its_target
    with pytest.raises(ScratchRootViolation):
E   Failed: DID NOT RAISE ScratchRootViolation
_ TestScratchSymlinkToHome.test_allowlisted_symlink_root_is_refused_before_any_write _
tests/cli/eval/test_symlink_attacks.py:314: in test_allowlisted_symlink_root_is_refused_before_any_write
    with pytest.raises(HomeContainmentViolation) as exc_info:
E   Failed: DID NOT RAISE HomeContainmentViolation
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_scratch_root_violation_exit_code_is_two
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_accepts_path_under_tmp_eval_runs
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_resolve_scratch_root_rejects_bare_prefix
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_accepts_immediate_subdir_of_allowlist_root
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_accepts_path_under_dev_eval_runs
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_accepts_path_under_output_dir
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_output_dir_is_call_scoped_not_persistent
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_rejects_non_allowlisted_paths[/home/user/foo]
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_rejects_non_allowlisted_paths[/var/lib/eval-runs]
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_rejects_non_allowlisted_paths[/etc/passwd]
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_rejects_non_allowlisted_paths[/root/.claude]
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_rejects_non_allowlisted_paths[/usr/local/share]
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_rejects_non_allowlisted_paths[/tmp/other-runs]
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_violation_message_includes_offending_path
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_allowlist_source_is_evalconfig
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_default_config_yields_canonical_allowlist
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_accepts_str_path_input
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_relative_path_segments_cannot_escape
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_uses_expanduser_for_home_anchors
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_resolve_prefix_helper_handles_relative_and_absolute
PASSED tests/cli/eval/test_scratch_root_allowlist.py::test_root_below_a_symlinked_parent_is_accepted
PASSED tests/cli/eval/test_symlink_attacks.py::TestScratchSymlinkToHome::test_scratch_root_symlink_to_non_allowlisted_target_is_refused
PASSED tests/cli/eval/test_symlink_attacks.py::TestScratchSymlinkToHome::test_scratch_root_symlink_chain_to_outside_is_refused
PASSED tests/cli/eval/test_symlink_attacks.py::TestScratchSymlinkToHome::test_scratch_symlink_refusal_runs_before_mkdtemp
PASSED tests/cli/eval/test_symlink_attacks.py::TestNestedSymlinkEscape::test_mkdtemp_returns_symlink_escape_refused
PASSED tests/cli/eval/test_symlink_attacks.py::TestNestedSymlinkEscape::test_nested_symlink_chain_refused
PASSED tests/cli/eval/test_symlink_attacks.py::TestNestedSymlinkEscape::test_symlink_escape_refusal_observes_post_mkdtemp_path
PASSED tests/cli/eval/test_symlink_attacks.py::TestPartialHomePreservedOnSymlinkAttack::test_no_partial_home_after_scratch_symlink_refusal
PASSED tests/cli/eval/test_symlink_attacks.py::TestPartialHomePreservedOnSymlinkAttack::test_partial_home_preserved_after_symlink_escape_refusal
PASSED tests/cli/eval/test_symlink_attacks.py::TestSetupFailedTagUnderSymlinkAttack::test_scratch_symlink_violation_does_not_write_tag
PASSED tests/cli/eval/test_symlink_attacks.py::TestSetupFailedTagUnderSymlinkAttack::test_symlink_escape_violation_does_not_write_tag
PASSED tests/cli/eval/test_symlink_attacks.py::TestSetupFailedTagUnderSymlinkAttack::test_non_containment_exception_in_symlink_context_writes_tag
PASSED tests/cli/eval/test_symlink_attacks.py::TestOrderingAfterMkdtempBeforeHookDeploy::test_hook_deploy_not_called_when_scratch_symlink_refused
PASSED tests/cli/eval/test_symlink_attacks.py::TestOrderingAfterMkdtempBeforeHookDeploy::test_hook_deploy_not_called_when_symlink_escape_refused
PASSED tests/cli/eval/test_symlink_attacks.py::TestOrderingAfterMkdtempBeforeHookDeploy::test_containment_guard_runs_after_mkdtemp
FAILED tests/cli/eval/test_scratch_root_allowlist.py::test_symlinked_root_does_not_allow_its_target
FAILED tests/cli/eval/test_symlink_attacks.py::TestScratchSymlinkToHome::test_allowlisted_symlink_root_is_refused_before_any_write
2 failed, 35 passed, 1 warning in 1.93s

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-070922/artifacts/t2-green.log ---
........................................................................ [ 36%]
........................................................................ [ 73%]
....................................................                     [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
196 passed, 1 warning in 2.41s

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:13:45Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor for the changed symbol `_resolve_prefix`. Dependents not in the diff:
- src/superclaude/cli/eval/config.py:238 and :241 (calls inside `resolve_scratch_root`, same file, lines not changed)
- src/superclaude/cli/eval/isolation.py:93 (import), :308 (`containment_guard`), :549 (`HomeIsolation.setup`)
- tests/cli/eval/test_containment.py:122 (a docstring that names the helper)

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
