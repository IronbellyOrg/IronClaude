c0fefa030f6b7e48ba81818080d927bcd36d9a8f
Review one task for spec compliance.

Task brief: 
## Task 4: Add the early check that a guarded template holds a close marker after the placeholder

Depends on: Task 3

In `src/superclaude/cli/swarm/preflight.py`, add one rule-name constant beside the existing `RULE_*` constants (lines 117 to 138; suggested `RULE_TEMPLATE_CLOSE_MARKER`, value `injection_guard.template_close_marker`) and one check in `run_preflight` (line 1706), in the part that collects `PreflightFailure` records beside the `enforce_injection_guard` call. Source: part B section D1, design decision item 8.

The check: on a fresh run, when `job.target.injection_guard.enabled` is true and `job.prompt.user_template` holds `{target_content}`, the text after the last `{target_content}` must contain the default close marker or the job's `target.delimiters.close`. Otherwise add a `PreflightFailure` with the new rule name, the path `prompt.user_template` and a message that says the template has no close marker after the placeholder. The check is not made when the guard is off, and not made when the template has no placeholder. It runs on the template after the custom prompt folder was applied, so a custom `user.txt` is checked too.

Write the tests first, in `tests/swarm/test_preflight.py`: a job with the guard on and the template `Review:\n<<<TARGET>>>\n{target_content}\n` is refused with a failure under the new rule name; the same job with the guard off raises nothing for this rule; a job whose template ends its block with a declared custom close marker is accepted; every bundled lens built from `_build_spec_from_lens` is accepted.

Acceptance criteria:
- `./artifacts/t4-fail.log` holds the run of the new tests before the change: the refusal test fails because no such check exists (the acceptance tests already pass and the log says so).
- `./artifacts/t4-pass.log` holds the run of `uv run pytest tests/swarm/test_preflight.py tests/swarm/test_injection_guard_all_paths.py tests/swarm/test_prompt_injection_neutralization.py` after the change, with every test passing.
- A new job with the guard on and a template without a close marker after `{target_content}` is refused before any model is called, under its own rule name; the same job with the guard off is not checked.
- No existing fixture job in `tests/swarm` that ran before is refused by the new rule; if one is, the task names it in `./artifacts/t4-pass.log` with the reason and fixes the fixture template, not the rule.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1706

AC ids (in source order):
T4.AC1: `./artifacts/t4-fail.log` holds the run of the new tests before the change: the refusal test fails because no such check exists (the acceptance tests already pass and the log says so).
T4.AC2: `./artifacts/t4-pass.log` holds the run of `uv run pytest tests/swarm/test_preflight.py tests/swarm/test_injection_guard_all_paths.py tests/swarm/test_prompt_injection_neutralization.py` after the change, with every test passing.
T4.AC3: A new job with the guard on and a template without a close marker after `{target_content}` is refused before any model is called, under its own rule name; the same job with the guard off is not checked.
T4.AC4: No existing fixture job in `tests/swarm` that ran before is refused by the new rule; if one is, the task names it in `./artifacts/t4-pass.log` with the reason and fixes the fixture template, not the rule.
T4.AC5: Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1706

Global constraints: 
## Constraints

- Scope is deliverable D1 of the source only. No change for any other deliverable, no new command option, no change under `docs/` (the source lists no document line).
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it already passes. The failing output and the passing output are saved under `./artifacts/`.
- While building, run only the test files a task names. The full `uv run pytest tests/swarm` and `make lint` are the executor's gate before the single commit (rule R3 of the source).
- `_neutralize_bypass` keeps its name and its two arguments, because `tests/swarm/test_prompt_injection_neutralization.py` line 494 replaces it by name.
- `wrap_target_with_delimiters` is not called from the run path: every lens template already holds the marker pair.
- Old job records (rule R5 of the source): a `manifest.json` without the new field still resumes, `contract_version` stays `"1.0"`, and resume never rewrites the manifest.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source). No existing test is loosened except the pinned field list named in Task 5.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.


Start sha: c0fefa030f6b7e48ba81818080d927bcd36d9a8f
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index f9dc1df14..c29e3b42c 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -131,6 +131,9 @@ RULE_EMPTY_POOL: str = "inv007.env_missing"
 RULE_INJECTION_GUARD: str = "injection_guard.required_substring"
 """§11.5 -- required substring missing on a prompt-input path."""
 
+RULE_TEMPLATE_CLOSE_MARKER: str = "injection_guard.template_close_marker"
+"""Guard on, but the template has no close marker after ``{target_content}``."""
+
 RULE_UNKNOWN_LENS: str = "lens.unknown"
 """Lens name not registered in LENSES."""
 
@@ -1777,6 +1780,25 @@ def run_preflight(
         )
     )
 
+    # A guarded template must end its target block: without a close marker
+    # after the placeholder the model cannot tell where the data stops.
+    template = job.prompt.user_template
+    if job.target.injection_guard.enabled and "{target_content}" in template:
+        tail = template.rpartition("{target_content}")[2]
+        if DEFAULT_CLOSE_DELIM not in tail and job.target.delimiters.close not in tail:
+            failures.append(
+                PreflightFailure(
+                    rule=RULE_TEMPLATE_CLOSE_MARKER,
+                    path="prompt.user_template",
+                    message=(
+                        "prompt.user_template has no close marker after "
+                        "{target_content}; end the target block with "
+                        f"{DEFAULT_CLOSE_DELIM!r} or target.delimiters.close."
+                    ),
+                    reason="injection-guard",
+                )
+            )
+
     # IMM-4 -- load the target bytes; surface unreadable targets as a
     # structured failure rather than letting the FileNotFoundError
     # bubble up (callers want one shape for diagnostics).
@@ -2110,6 +2132,7 @@ __all__ = [
     "RULE_CUSTOM_PROMPT_DIR_MISSING",
     "RULE_EMPTY_POOL",
     "RULE_INJECTION_GUARD",
+    "RULE_TEMPLATE_CLOSE_MARKER",
     "RULE_TARGET_TOO_SMALL",
     "RULE_TARGET_UNREADABLE",
     "RULE_UNKNOWN_LENS",
diff --git a/tests/swarm/test_preflight.py b/tests/swarm/test_preflight.py
index 9947d852b..a16b74112 100644
--- a/tests/swarm/test_preflight.py
+++ b/tests/swarm/test_preflight.py
@@ -221,6 +221,7 @@ def test_public_surface() -> None:
         "RULE_INJECTION_GUARD",
         "RULE_TARGET_TOO_SMALL",
         "RULE_TARGET_UNREADABLE",
+        "RULE_TEMPLATE_CLOSE_MARKER",
         "RULE_UNKNOWN_LENS",
         "RULE_WORKERS_EXCEED_POOL",
         "auto_inject_guard",
@@ -353,6 +354,67 @@ def test_one_char_close_marker_is_refused(lens_resolver_stub, target_loader) ->
     ), [(f.rule, f.reason, f.path) for f in excinfo.value.failures]
 
 
+# Issue 1810 -- a guarded template must close its target block.
+
+_TEMPLATE_CLOSE_MARKER_RULE = "injection_guard.template_close_marker"
+
+
+def _spec_with_template(
+    template: str, *, guard: bool = True, close: str | None = None
+) -> dict[str, Any]:
+    spec = _minimal_valid_spec()
+    spec["prompt"]["user_template"] = template
+    spec["target"]["injection_guard"]["enabled"] = guard
+    if close is not None:
+        spec["target"]["delimiters"]["close"] = close
+    return spec
+
+
+def test_guarded_template_without_close_marker_is_refused(
+    lens_resolver_stub, target_loader
+) -> None:
+    spec = _spec_with_template("Review:\n<<<TARGET>>>\n{target_content}\n")
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(spec, target_loader=target_loader)
+    assert preflight.RULE_TEMPLATE_CLOSE_MARKER == _TEMPLATE_CLOSE_MARKER_RULE
+    assert [
+        f.path for f in excinfo.value.failures if f.rule == _TEMPLATE_CLOSE_MARKER_RULE
+    ] == ["prompt.user_template"]
+
+
+def test_template_close_marker_not_checked_when_guard_is_off(
+    lens_resolver_stub, target_loader
+) -> None:
+    spec = _spec_with_template("Review:\n<<<TARGET>>>\n{target_content}\n", guard=False)
+    result = run_preflight(spec, target_loader=target_loader)
+    assert result.state.state == "preflight_ok"
+
+
+def test_template_with_declared_custom_close_marker_is_accepted(
+    lens_resolver_stub, target_loader
+) -> None:
+    spec = _spec_with_template(
+        "Review:\n[[T]]\n{target_content}\n[[END T]]\n", close="[[END T]]"
+    )
+    result = run_preflight(spec, target_loader=target_loader)
+    assert result.state.state == "preflight_ok"
+
+
+def test_every_bundled_lens_passes_the_template_close_marker_check(
+    target_loader,
+) -> None:
+    from superclaude.cli.swarm.commands import _build_spec_from_lens
+    from superclaude.cli.swarm.lenses import LENSES
+
+    names = sorted(n for n in LENSES if n != "custom")
+    assert names
+    for name in names:
+        spec = _build_spec_from_lens(name)
+        assert "{target_content}" in spec["prompt"]["user_template"], name
+        result = run_preflight(spec, target_loader=target_loader)
+        assert result.state.state == "preflight_ok", name
+
+
 def test_unknown_lens_raises_lens_unknown(target_loader) -> None:
     spec = _minimal_valid_spec()
     spec["lens"] = "no-such-lens"

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t4-fail.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1765/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 28 items / 23 deselected / 5 selected

tests/swarm/test_preflight.py::test_one_char_close_marker_is_refused PASSED [ 20%]
tests/swarm/test_preflight.py::test_guarded_template_without_close_marker_is_refused FAILED [ 40%]
tests/swarm/test_preflight.py::test_template_close_marker_not_checked_when_guard_is_off PASSED [ 60%]
tests/swarm/test_preflight.py::test_template_with_declared_custom_close_marker_is_accepted PASSED [ 80%]
tests/swarm/test_preflight.py::test_every_bundled_lens_passes_the_template_close_marker_check PASSED [100%]

=================================== FAILURES ===================================
____________ test_guarded_template_without_close_marker_is_refused _____________
tests/swarm/test_preflight.py:376: in test_guarded_template_without_close_marker_is_refused
    with pytest.raises(PreflightError) as excinfo:
E   Failed: DID NOT RAISE PreflightError
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/test_preflight.py::test_guarded_template_without_close_marker_is_refused
============ 1 failed, 4 passed, 23 deselected, 1 warning in 0.62s =============
NOTE (before the code change): the refusal test fails because no such check exists (no error is raised). The guard-off, custom-close-marker and every-bundled-lens acceptance tests already pass. test_one_char_close_marker_is_refused is the Task 3 test, selected by the same keyword, and passes.

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-subIssue1810OfIs-20261225-065906/artifacts/t4-pass.log ---
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 81 items

tests/swarm/test_preflight.py ............................               [ 34%]
tests/swarm/test_injection_guard_all_paths.py .........................  [ 65%]
tests/swarm/test_prompt_injection_neutralization.py .................... [ 90%]
........                                                                 [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 81 passed, 1 warning in 1.00s =========================
NOTE: no existing fixture job was refused by the new rule. The only other test files under tests/swarm whose job templates hold the placeholder are test_battle_resume_20261120.py and test_manifest.py; they were run together with test_preflight.py after the change: 101 passed.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:05:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor for files this run changed. run_preflight keeps its signature; its callers are not edited. The pinned public-names test tests/swarm/test_preflight.py::test_public_surface depends on preflight.__all__ and is in the diff (one name added). Other tests whose job templates hold the placeholder: tests/swarm/test_battle_resume_20261120.py and tests/swarm/test_manifest.py (not edited).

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
