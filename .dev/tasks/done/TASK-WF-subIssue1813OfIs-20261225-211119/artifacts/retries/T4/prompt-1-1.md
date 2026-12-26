360e238efc89811333b469795821e6870369dfea
Review one task for spec compliance.

Task brief: 
## Task 4: Check the recipe and the next-command template in the first checks

Depends on: Task 3

In `run_preflight`, Phase 3, next to the existing guards (after the close-marker rule, lines 1842 to 1859), add two more failures to the same `failures` list. Source: section D4, design decision item 3, first two bullets; sub-issue item 3.

- Recipe, rule name `RULE_RECIPE` (value `normalization.recipe`): an empty `job.normalization.recipe` is refused; the name `custom` is refused (it is registered but always raises, `src/superclaude/cli/swarm/recipes/custom.py` line 301); any other name is passed to `_resolve_recipe` (`src/superclaude/cli/swarm/normalize.py` line 236), the same call `normalize_wave2` makes (line 537), and a `KeyError` or `TypeError` is a refusal. The message names the field and the registered recipe names. A name of the `custom-py` form gets no special path: it goes through the same lookup and is refused (finding N2).
- Next-command template, rule name `RULE_NEXT_COMMAND_TEMPLATE` (value `recommended_next_command_template`): render `job.recommended_next_command_template` with `_render_recommended_next_command` (`src/superclaude/cli/swarm/reduce.py` line 448) and the job's substitutions, twice: once with the "no files" values `run_cmd` uses (`<no-bare-files>` for `suspect_files`) and once with long sample values for `suspect_files` and `compare_files`. Any exception is a refusal. An empty template passes.

Put each check in its own small function in `preflight.py` (each takes the job and returns a list of failures), because Task 5 calls them separately on resume.

Write the tests first, in `tests/swarm/test_preflight.py`: an unknown recipe, the recipe `custom`, an empty recipe, a `custom-py` style name and a next-command template with an unbalanced brace are each refused under their own rule name; one job with three faults (a bad recipe, a bad next-command template and a bad file-name template) raises one `PreflightError` that holds all three. Add the two rule names to the expected set of `test_public_surface`.

Existing pins that change (rule R4), each named in `./artifacts/pr-notes.md`:
- `tests/swarm/test_custom_prompt_dir.py` lines 76 and 371 send the unregistered recipe `custom-v1` through `run_preflight`: give those fixtures a registered recipe.
- The `no-recipe` case of `test_completion_not_fabricated_without_terminal_reduction` (`tests/swarm/test_commands_run.py` line 1039) expects exit 0 and now gets exit 1 with the recipe rule; still no `done.json`.
- Any other test that starts a new job with an empty or unregistered recipe: found by running `tests/swarm` after the change; each gets a registered recipe unless the test is about the recipe itself.

Acceptance criteria:
- [T4.AC1] `./artifacts/t4-fail.log` and `./artifacts/t4-pass.log` hold the new tests before and after the change.
- [T4.AC2] For each bad recipe or template: exit 1 through `run_cmd`, the message names the field, `dispatch_wave1` is not called, no `manifest.json` is written.
- [T4.AC3] The background parent's check (`_launch_detached_run`, line 1370) refuses the same jobs before anything is staged (one test in `tests/swarm/test_tmux_detached.py`), because it calls `run_preflight`.
- [T4.AC4] Every bundled lens still starts: `tests/swarm/test_bundled_lenses.py`, `tests/swarm/test_validate_all_lenses.py` and `tests/swarm/test_per_lens_templates.py` pass unchanged.
- [T4.AC5] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1662

Global constraints: 
## Constraints

- Scope is deliverable D4 of the source only (findings C-0388, C-0462, C-0464). No change for any other deliverable, no new command option, and no change of an exit code other than the ones the source names (exit codes in general belong to deliverable D5).
- This plan replaces a first plan that failed its review. Reference 3 of the source lists that review's findings; each one is built into the task it belongs to and is named there by its id (B1 to B4, M1 to M10, N1, N2).
- Order: deliverables 01, 02 and 03 are merged, so nothing waits. This work may run beside deliverable 06 only.
- Line numbers in this plan were read at commit `34bcf5b39`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only.
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, a patched `dispatch_wave1`, or the real transport builder with the proxy variables unset or set to dummy values and the send step replaced (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. A case that passes today is its own test. The failing output and the passing output are saved under `./artifacts/`.
- "Pass" for a test file or a test command means no failure and only the skips the test files themselves declare (`tests/swarm/test_tmux_detached.py` and `tests/swarm/test_resume_crash_recovery.py` skip some cases on every machine).
- Moves first (rule R8): Task 1 and the first half of Task 3 are pure moves. After each, one run of `uv run pytest tests/swarm` is saved before behaviour changes.
- Apart from those runs, only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` (the transport call path changes) and `make lint` are the executor's gate before the single commit (rule R3).
- Lesson 1 of the last pull request: the code that builds the model pool has a first-run form (`run_cmd`) and a resume form (`_run_resume_branch`). Task 6 tests both with the real builder `_resolve_run_transport_factory`, not only with a replaced one.
- Lesson 2 of the last pull request: a generated record of more than 1000 lines is not committed. Task 10 lists each such file with its sha256 in `./artifacts/raw-records.md` and the list is checked before the commit.
- Old job records (rule R5): this work adds no field to the job record. `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. A record written before deliverable 03, whose rebuilt recipe is empty, still resumes (Task 5).
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4).
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6), one rule: under `docs/swarm` only the passages the sub-issue lists are corrected, each at its current line number and only when the code change makes it wrong (Task 9). A passage outside that list is never edited, also when the change makes it wrong; Task 10 names each such passage in `./artifacts/pr-notes.md` as a follow-up for the coordinator.
- Left alone on purpose and said so in `./artifacts/pr-notes.md`: after a crash or Ctrl-C the state stays `dispatching` (resume works from it); a resume refused before it starts keeps the earlier files; a failure while writing the result file still produces no completion file.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

Start sha: 360e238efc89811333b469795821e6870369dfea
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
deleted file mode 100644
index 6f8175f0e..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
+++ /dev/null
@@ -1,13 +0,0 @@
-# Notes for the pull request text: issue 1765, part 04
-
-## Existing tests whose expectation changed
-
-### Task 2: a run with no output folder is refused (exit 2)
-
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-output]`: the job file named a folder and only `--output` was left out. The case now also empties `output.dir` and expects exit 2 (it was exit 0); it still expects no `done.json`.
-- No other test ran `swarm run` without any folder and expected a dispatch: after the change the whole `tests/swarm` folder passes with only the case above edited (`./artifacts/t2-swarm.log`, 3448 passed, 23 skipped). No test was deleted.
-- Tests that pass a job file with `output.dir` and no `--output` (for example `tests/swarm/test_swarm_run_inputs.py::test_spec_file_mode_dispatches_end_to_end`) are unchanged; such a run now writes its job record and state into that folder.
-
-### Task 3: the file-name template check
-
-- `tests/swarm/test_preflight.py::test_public_surface`: the expected set of public names grows by `RULE_FILENAME_TEMPLATE` (the new rule name). Nothing was taken out of the set and no other existing test was edited for this task.
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index 3c1511337..8f4f11c70 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -137,6 +137,12 @@ RULE_INJECTION_GUARD: str = "injection_guard.required_substring"
 RULE_FILENAME_TEMPLATE: str = "output.filename_template"
 """Issue 1765, part 04 -- the file-name template failed check_filename_template."""
 
+RULE_RECIPE: str = "normalization.recipe"
+"""Issue 1765, part 04 -- the recipe name failed check_recipe."""
+
+RULE_NEXT_COMMAND_TEMPLATE: str = "recommended_next_command_template"
+"""Issue 1765, part 04 -- the template failed check_next_command_template."""
+
 RULE_TEMPLATE_CLOSE_MARKER: str = "injection_guard.template_close_marker"
 """Guard on, but the template has no close marker after ``{target_content}``."""
 
@@ -1811,6 +1817,85 @@ def check_filename_template(job: JobSpec) -> list[PreflightFailure]:
     return []
 
 
+def check_recipe(job: JobSpec) -> list[PreflightFailure]:
+    """Refuse a recipe name the result step cannot use.
+
+    Refused: an empty name; the name ``custom`` (registered, but its recipe
+    raises when it is used); and any name for which the lookup the result
+    step makes (``normalize._resolve_recipe``) raises ``KeyError`` or
+    ``TypeError``. A name of the ``custom-py:`` form takes that same lookup.
+    """
+    # Local imports: only this check needs the recipe modules.
+    from superclaude.cli.swarm.normalize import _resolve_recipe
+    from superclaude.cli.swarm.recipes import REGISTRY
+
+    name = job.normalization.recipe
+    if not name:
+        why = "is empty"
+    elif name == "custom":
+        why = "is 'custom', which is registered but cannot be used as a recipe"
+    else:
+        try:
+            _resolve_recipe(name)
+        except (KeyError, TypeError):
+            why = f"{name!r} is not a registered recipe that can be used"
+        else:
+            return []
+    return [
+        PreflightFailure(
+            rule=RULE_RECIPE,
+            path="normalization.recipe",
+            message=(
+                f"normalization.recipe {why}. Registered recipe names: "
+                f"{', '.join(sorted(REGISTRY))}."
+            ),
+            reason="recipe",
+        )
+    ]
+
+
+def check_next_command_template(job: JobSpec) -> list[PreflightFailure]:
+    """Refuse a next-command template that cannot be rendered.
+
+    The template is rendered twice with the job's own substitutions, the way
+    the run renders it: once with the values of a run in which no worker
+    succeeded, once with long sample values for ``suspect_files`` and
+    ``compare_files``. Any exception is a refusal. An empty template passes.
+    """
+    # Local import: only this check needs the result module.
+    from superclaude.cli.swarm.reduce import _render_recommended_next_command
+
+    template = job.recommended_next_command_template
+    if not template:
+        return []
+    files = ",".join(
+        f"/swarm-output/sample-{index:02d}-sample-model.final.md" for index in range(20)
+    )
+    samples = (
+        {"suspect_files": "<no-bare-files>", "compare_files": "<existing-review>"},
+        {"suspect_files": files, "compare_files": f"<existing-review>,{files}"},
+    )
+    for sample in samples:
+        # The job's own substitutions win over the sample, as in the run.
+        values = {**sample, **dict(job.recommended_next_command_substitutions or {})}
+        try:
+            _render_recommended_next_command(template, values)
+        except Exception as exc:  # noqa: BLE001 -- any failure to render is the refusal
+            return [
+                PreflightFailure(
+                    rule=RULE_NEXT_COMMAND_TEMPLATE,
+                    path="recommended_next_command_template",
+                    message=(
+                        "recommended_next_command_template cannot be rendered "
+                        f"({type(exc).__name__}: {exc}). Write placeholders as "
+                        "{name} and a literal brace as {{ or }}."
+                    ),
+                    reason="next-command-template",
+                )
+            ]
+    return []
+
+
 def run_preflight(
     job_spec: dict[str, Any] | JobSpec,
     *,
@@ -2010,6 +2095,11 @@ def run_preflight(
                 )
             )
 
+    # Issue 1765, part 04 -- a recipe or a next-command template that would
+    # fail after the models answered is refused here.
+    failures.extend(check_recipe(job))
+    failures.extend(check_next_command_template(job))
+
     # IMM-4 -- load the target bytes; surface unreadable targets as a
     # structured failure rather than letting the FileNotFoundError
     # bubble up (callers want one shape for diagnostics).
@@ -2409,6 +2499,8 @@ __all__ = [
     "RULE_FILENAME_TEMPLATE",
     "RULE_ENV_NAME_INVALID",
     "RULE_INJECTION_GUARD",
+    "RULE_NEXT_COMMAND_TEMPLATE",
+    "RULE_RECIPE",
     "RULE_TEMPLATE_CLOSE_MARKER",
     "ResumeDelimitersError",
     "RULE_TARGET_TOO_SMALL",
diff --git a/tests/swarm/test_commands_run.py b/tests/swarm/test_commands_run.py
index 44f4cbc7f..410ef8db4 100644
--- a/tests/swarm/test_commands_run.py
+++ b/tests/swarm/test_commands_run.py
@@ -1049,6 +1049,7 @@ def test_completion_not_fabricated_without_terminal_reduction(
         # Issue 1765, part 04: a run with no folder at all is refused.
         spec["output"]["dir"] = ""
     elif branch == "no-recipe":
+        # Issue 1765, part 04: an empty recipe is refused in the first checks.
         spec["normalization"]["recipe"] = ""
     elif branch == "preflight":
         Path(spec["target"]["path"]).write_text("tiny")
@@ -1063,10 +1064,8 @@ def test_completion_not_fabricated_without_terminal_reduction(
         swarm_group, ["run", str(_write_spec(tmp_path, spec)), *args]
     )
     assert result.exit_code == (
-        EXIT_INVALID
-        if branch in {"preflight", "transport"}
-        else EXIT_USAGE
-        if branch == "no-output"
-        else EXIT_OK
+        EXIT_USAGE if branch == "no-output" else EXIT_INVALID
     ), result.output
+    if branch == "no-recipe":
+        assert "normalization.recipe" in result.output
     assert not (out / "done.json").exists()
diff --git a/tests/swarm/test_custom_prompt_dir.py b/tests/swarm/test_custom_prompt_dir.py
index 0f4cdb3ec..4525e3926 100644
--- a/tests/swarm/test_custom_prompt_dir.py
+++ b/tests/swarm/test_custom_prompt_dir.py
@@ -73,7 +73,7 @@ def _custom_lens_entry() -> LensEntry:
         ),
         user_template="Custom: {{target}}",
         output_template_path="/abs/path/to/template.j2",
-        recipe_name="custom-v1",
+        recipe_name="passthrough",
         default_workers=3,
         default_target_line_cap=4000,
         suspect=False,
@@ -368,7 +368,7 @@ def _custom_spec(
             },
         },
         "normalization": {
-            "recipe": "custom-v1",
+            "recipe": "passthrough",
             "template_path": "/abs/path/to/template.j2",
             "schema_version": "1.0",
             "recipe_args": {},
diff --git a/tests/swarm/test_preflight.py b/tests/swarm/test_preflight.py
index fc7591f31..eb8dfd808 100644
--- a/tests/swarm/test_preflight.py
+++ b/tests/swarm/test_preflight.py
@@ -221,6 +221,8 @@ def test_public_surface() -> None:
         "RULE_ENV_NAME_INVALID",
         "RULE_FILENAME_TEMPLATE",
         "RULE_INJECTION_GUARD",
+        "RULE_NEXT_COMMAND_TEMPLATE",
+        "RULE_RECIPE",
         "RULE_TARGET_TOO_SMALL",
         "RULE_TARGET_UNREADABLE",
         "RULE_TEMPLATE_CLOSE_MARKER",
@@ -572,6 +574,81 @@ def test_filename_template_clash_is_found_behind_extra_path_parts(
     assert _FILENAME_RULE in {f.rule for f in excinfo.value.failures}
 
 
+# Issue 1765, part 04 -- the recipe and the next-command template are checked
+# in the first checks, before any model is called.
+_RECIPE_RULE = "normalization.recipe"
+_NEXT_COMMAND_RULE = "recommended_next_command_template"
+
+
+@pytest.fixture
+def lens_without_defaults():
+    """A lens that fills in neither a recipe nor a next-command template."""
+    lens = _bare_review_lens()
+    lens.recipe_name = ""
+    lens.recommended_next_command_template = ""
+    previous = set_lens_resolver(lambda _name: lens)
+    try:
+        yield lens
+    finally:
+        set_lens_resolver(previous)
+
+
+@pytest.mark.parametrize(
+    "recipe",
+    [
+        "no-such-recipe",  # not registered
+        "custom",  # registered, but it always raises when used
+        "custom-py:pkg.mod:fn",  # the custom-py form has no path of its own
+        "",  # empty, and the lens fills nothing in
+    ],
+)
+def test_bad_recipe_is_refused(lens_without_defaults, target_loader, recipe) -> None:
+    spec = _minimal_valid_spec()
+    spec["normalization"]["recipe"] = recipe
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(spec, target_loader=target_loader)
+    assert preflight.RULE_RECIPE == _RECIPE_RULE
+    failures = [f for f in excinfo.value.failures if f.rule == _RECIPE_RULE]
+    assert [f.path for f in failures] == ["normalization.recipe"]
+    assert "normalization.recipe" in failures[0].message
+    assert "bare-review-v1" in failures[0].message
+
+
+def test_next_command_template_with_an_unbalanced_brace_is_refused(
+    lens_resolver_stub, target_loader
+) -> None:
+    spec = _minimal_valid_spec()
+    spec["recommended_next_command_template"] = "sc:reflect on {job_id"
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(spec, target_loader=target_loader)
+    assert preflight.RULE_NEXT_COMMAND_TEMPLATE == _NEXT_COMMAND_RULE
+    failures = [f for f in excinfo.value.failures if f.rule == _NEXT_COMMAND_RULE]
+    assert [f.path for f in failures] == ["recommended_next_command_template"]
+    assert "recommended_next_command_template" in failures[0].message
+
+
+def test_empty_next_command_template_is_accepted(
+    lens_without_defaults, target_loader
+) -> None:
+    # Accepted before the check existed too.
+    spec = _minimal_valid_spec()
+    spec["recommended_next_command_template"] = ""
+    result = run_preflight(spec, target_loader=target_loader)
+    assert result.state.state == "preflight_ok"
+
+
+def test_three_faults_are_reported_in_one_error(
+    lens_resolver_stub, target_loader
+) -> None:
+    spec = _spec_with_filename("{lens}-{model_slug}.md")
+    spec["normalization"]["recipe"] = "no-such-recipe"
+    spec["recommended_next_command_template"] = "sc:reflect on {job_id"
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(spec, target_loader=target_loader)
+    rules = {f.rule for f in excinfo.value.failures}
+    assert {_RECIPE_RULE, _NEXT_COMMAND_RULE, _FILENAME_RULE} <= rules
+
+
 def test_injection_guard_helper_rejects_missing_substring() -> None:
     failures = enforce_injection_guard(
         system="reviewer prompt without the marker",
diff --git a/tests/swarm/test_swarm_run_inputs.py b/tests/swarm/test_swarm_run_inputs.py
index 74ec5cb75..493d225cf 100644
--- a/tests/swarm/test_swarm_run_inputs.py
+++ b/tests/swarm/test_swarm_run_inputs.py
@@ -714,6 +714,41 @@ def test_template_leaving_the_folder_with_an_empty_lens_name_is_refused(
     assert not (Path(spec["output"]["dir"]) / "manifest.json").exists()
 
 
+@pytest.mark.parametrize(
+    ("section", "key", "value", "field"),
+    [
+        ("normalization", "recipe", "no-such-recipe", "normalization.recipe"),
+        ("normalization", "recipe", "custom", "normalization.recipe"),
+        (
+            None,
+            "recommended_next_command_template",
+            "sc:reflect on {job_id",
+            "recommended_next_command_template",
+        ),
+    ],
+)
+def test_bad_recipe_or_next_command_template_is_refused_before_any_model_call(
+    tmp_path: Path,
+    monkeypatch: pytest.MonkeyPatch,
+    section: str | None,
+    key: str,
+    value: str,
+    field: str,
+) -> None:
+    from superclaude.cli.swarm.commands import EXIT_INVALID
+
+    spec = _minimal_runnable_spec(tmp_path)
+    (spec if section is None else spec[section])[key] = value
+    spec_path = tmp_path / "spec.json"
+    spec_path.write_text(json.dumps(spec), encoding="utf-8")
+    calls = _count_dispatches(monkeypatch)
+    result = CliRunner().invoke(run_cmd, [str(spec_path)])
+    assert result.exit_code == EXIT_INVALID, result.output
+    assert field in result.output
+    assert calls == []
+    assert not (Path(spec["output"]["dir"]) / "manifest.json").exists()
+
+
 def test_output_dir_naming_a_file_is_refused_without_a_trace(
     tmp_path: Path, monkeypatch: pytest.MonkeyPatch
 ) -> None:
diff --git a/tests/swarm/test_tmux_detached.py b/tests/swarm/test_tmux_detached.py
index 8c6139646..c7dd3fbd8 100644
--- a/tests/swarm/test_tmux_detached.py
+++ b/tests/swarm/test_tmux_detached.py
@@ -700,6 +700,28 @@ def test_detached_parent_refuses_a_job_the_schema_refuses(tmp_path, monkeypatch)
     _refused_before_launch(tmp_path, monkeypatch, change)
 
 
+@pytest.mark.parametrize(
+    ("key", "value", "rule"),
+    [
+        ("recipe", "no-such-recipe", "normalization.recipe"),
+        (
+            "recommended_next_command_template",
+            "sc:reflect on {job_id",
+            "recommended_next_command_template",
+        ),
+    ],
+)
+def test_detached_parent_refuses_a_bad_recipe_or_next_command_template(
+    tmp_path, monkeypatch, key, value, rule
+):
+    # Issue 1765, part 04: refused by the parent, before anything is staged.
+    def change(spec):
+        (spec["normalization"] if key == "recipe" else spec)[key] = value
+
+    parent = _refused_before_launch(tmp_path, monkeypatch, change)
+    assert rule in parent.output
+
+
 def test_detached_parent_refuses_an_empty_model_list(tmp_path, monkeypatch):
     def change(spec):
         spec["transport"]["kind"] = "openai_compat"

Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:20:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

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
