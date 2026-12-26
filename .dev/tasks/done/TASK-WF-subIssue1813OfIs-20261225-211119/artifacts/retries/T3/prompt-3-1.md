54ee152cccf2a1e6f825dd0d07cee258a111d7c9
Review one task for spec compliance.

Task brief: 
## Task 3: One shared file-name helper, and the file-name template check

Depends on: Task 2

First a pure move. The template half of `discover_succeeded_slots` (`src/superclaude/cli/swarm/commands.py`, lines 2469 to 2522: it parses the template, allows only the fields `lens`, `index` and `model_slug`, renders one name per worker with the sample model name `slot`, confines it to the folder and builds one pattern per worker) moves into a helper in `src/superclaude/cli/swarm/preflight.py`. `discover_succeeded_slots` calls the helper and keeps its signature, its `ValueError` texts and its two-argument form. Its one production caller (`_run_resume_branch`, line 2811) and its test callers (`tests/swarm/test_crash_recovery_e2e.py`, `tests/swarm/test_resume_crash_recovery.py`, `tests/swarm/test_raw_retention.py`) are not edited. The helper does only what the moved code does today, so resume reads the same files as before. Save one run of `uv run pytest tests/swarm` after the move.

Then the check: a second function in `preflight.py` that calls the helper and adds two tests the moved code does not make. It returns a failure under a new rule name `RULE_FILENAME_TEMPLATE` (value `output.filename_template`, path `output.filename_template`) when one of these holds:

- the helper raises (no `index` field; a field other than the three; a name outside the folder);
- two workers get the same name;
- a worker's name fits another worker's pattern, or fits the pattern of the standard template `{lens}-{index:02d}-{model_slug}.md` under another worker number. For this test each worker's name is rendered with the sample model name `slot` and also with one sample model name per other worker that starts with that worker's two-digit number and a hyphen (for example `01-x`); a name rendered with the sample for worker N is tested only against worker N's two patterns (Review 2 finding F8). Resume is ambiguous for such model names (`commands.py` lines 2547 to 2548). Finding M10.

Two rules for the call, both from the review:

- Finding B3: the check renders with `job.output.lens_name` exactly as the job holds it, an empty string included, and never falls back to the lens. That is the value the run itself uses for worker file names (`commands.py` line 2244; a `--lens` job always sets it, line 979; nothing fills it in for a job file). With the template `{lens}/{index:02d}-{model_slug}.md` and an empty lens name the name starts with `/`, leaves the folder and is refused here, instead of failing at the folder guard (`commands.py` lines 1145 to 1149) after the models answered.
- Finding M7: `run_preflight` (`preflight.py`, line 1662) calls the check after the worker count has been lowered to the number of usable models (lines 1923 to 1932), directly before the `if failures:` test (line 1945), and renders for the lowered count.

The check works without an output folder too (the background parent checks a copy with an empty `output.dir`, `commands.py` line 1368): the names are then confined to a placeholder folder. The failure joins the `failures` list, so it is reported with the other rules, no job record is written and the exit code is 1. Source: section D4, design decision item 3, third bullet; sub-issue item 3; finding C-0462.

Write the tests first, in `tests/swarm/test_preflight.py`.

- File-name templates with no index, an unknown field, a `../` prefix, `{index!s:.0}` (every worker gets the same name) and `{lens}-{model_slug}-{index:02d}.md` (with a model name such as `01-x` the name of worker 0 fits the standard pattern of worker 1) are each refused under `output.filename_template`. These fail today: no such rule.
- The default template and one nested template (`runs/{lens}-{index:02d}-{model_slug}.md`) are accepted, with a lens name and with an empty lens name. These pass today, are their own test and are named as passing in the fail log.
- Finding M7: a job that asks for more workers than usable models, under the `warn` policy, with a template that is refused only for the higher count, is accepted (the test builds such a case from the same-name rule, or the implementer shows with one assertion that the check received the lowered count).
- Add `RULE_FILENAME_TEMPLATE` to the expected set of `test_public_surface` (an existing pin that grows, rule R4).

One test through `run_cmd` (file `tests/swarm/test_swarm_run_inputs.py`), finding B3: a job file with `"lens_name": ""` (the key is required by the job schema, `src/superclaude/cli/swarm/schema.py` lines 354 to 360) and the template `{lens}/{index:02d}-{model_slug}.md`, stub transport: exit 1, the error names `output.filename_template`, `dispatch_wave1` is not called and no `manifest.json` is written. Fails today (the run dispatches).

Acceptance criteria:
- [T3.AC1] `./artifacts/t3-move-swarm.log` holds the run after the move with no failure; `./artifacts/t3-fail.log` and `./artifacts/t3-pass.log` hold the new tests before and after the check.
- [T3.AC2] `discover_succeeded_slots` and the new check call the same helper (one definition of the allowed fields), and `discover_succeeded_slots` accepts every template it accepted before the move (`tests/swarm/test_crash_recovery_e2e.py`, `tests/swarm/test_resume_crash_recovery.py` and `tests/swarm/test_raw_retention.py` pass unchanged).
- [T3.AC3] Every bundled lens still starts: `tests/swarm/test_bundled_lenses.py`, `tests/swarm/test_validate_all_lenses.py` and `tests/swarm/test_per_lens_templates.py` pass unchanged.
- [T3.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1662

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

Start sha: 54ee152cccf2a1e6f825dd0d07cee258a111d7c9
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
deleted file mode 100644
index 9d42b7c7a..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
+++ /dev/null
@@ -1,9 +0,0 @@
-# Notes for the pull request text: issue 1765, part 04
-
-## Existing tests whose expectation changed
-
-### Task 2: a run with no output folder is refused (exit 2)
-
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-output]`: the job file named a folder and only `--output` was left out. The case now also empties `output.dir` and expects exit 2 (it was exit 0); it still expects no `done.json`.
-- No other test ran `swarm run` without any folder and expected a dispatch: after the change the whole `tests/swarm` folder passes with only the case above edited (`./artifacts/t2-swarm.log`, 3448 passed, 23 skipped). No test was deleted.
-- Tests that pass a job file with `output.dir` and no `--output` (for example `tests/swarm/test_swarm_run_inputs.py::test_spec_file_mode_dispatches_end_to_end`) are unchanged; such a run now writes its job record and state into that folder.
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 282750b8a..791e802a3 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -2492,65 +2492,15 @@ def discover_succeeded_slots(
         Mapping from slot index to :class:`WorkerResult`. Empty when no
         sidecar reports success.
     """
-    from string import Formatter
-
+    from superclaude.cli.swarm.preflight import worker_file_patterns
     from superclaude.cli.swarm.state import confine_path
 
     succeeded: dict[int, WorkerResult] = {}
     patterns: list[tuple[int, re.Pattern[str]]] = []
     if lens_name is not None:
-        templates = dict.fromkeys(
-            [
-                filename_template or "{lens}-{index:02d}-{model_slug}.md",
-                "{lens}-{index:02d}-{model_slug}.md",
-            ]
+        patterns = worker_file_patterns(
+            output_dir, workers_requested, lens_name, filename_template
         )
-        for template in templates:
-            fields = list(Formatter().parse(template))
-            if not any(field == "index" for _, field, _, _ in fields):
-                raise ValueError("output naming cannot uniquely identify worker slots")
-            if any(
-                field not in (None, "lens", "index", "model_slug")
-                for _, field, _, _ in fields
-            ):
-                raise ValueError("unsupported output naming field")
-            for index in range(workers_requested):
-                try:
-                    rendered = template.format(
-                        lens=lens_name, index=index, model_slug="slot"
-                    )
-                except KeyError as exc:
-                    raise ValueError("unsupported output naming field") from exc
-                confine_path(output_dir / rendered, output_dir)
-                parts = []
-                seen_slug = False
-                for literal, field, spec, conversion in fields:
-                    parts.append(re.escape(literal))
-                    if field is None:
-                        continue
-                    if field == "model_slug" and not spec and conversion is None:
-                        parts.append(
-                            r"(?P<slug>[^/\\]+)" if not seen_slug else r"(?P=slug)"
-                        )
-                        seen_slug = True
-                    elif field in ("lens", "index"):
-                        value = {"lens": lens_name, "index": index}[field]
-                        parts.append(
-                            re.escape(
-                                Formatter().format_field(
-                                    Formatter().convert_field(value, conversion)
-                                    if conversion
-                                    else value,
-                                    spec,
-                                )
-                            )
-                        )
-                    else:
-                        raise ValueError("unsupported output naming field")
-                expression = "".join(parts)
-                if expression.endswith(r"\.md"):
-                    expression = expression[:-4]
-                patterns.append((index, re.compile(expression + r"\.meta\.json")))
     if not output_dir.is_dir():
         return succeeded
     for candidate in sorted(output_dir.rglob("*")):
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index 3030ac0ce..3c1511337 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -134,6 +134,9 @@ RULE_EMPTY_POOL: str = "inv007.env_missing"
 RULE_INJECTION_GUARD: str = "injection_guard.required_substring"
 """§11.5 -- required substring missing on a prompt-input path."""
 
+RULE_FILENAME_TEMPLATE: str = "output.filename_template"
+"""Issue 1765, part 04 -- the file-name template failed check_filename_template."""
+
 RULE_TEMPLATE_CLOSE_MARKER: str = "injection_guard.template_close_marker"
 """Guard on, but the template has no close marker after ``{target_content}``."""
 
@@ -1659,6 +1662,155 @@ def _apply_custom_prompt_dir(
 # ---------------------------------------------------------------------------
 
 
+def worker_file_patterns(
+    output_dir: Path,
+    workers_requested: int,
+    lens_name: str,
+    filename_template: Optional[str],
+) -> list[tuple[int, re.Pattern[str]]]:
+    """One pattern per worker and template for the per-worker record files.
+
+    Shared by resume (``discover_succeeded_slots``) and the file-name check
+    of the first checks, so both allow the same fields. Covers the job's
+    template and the standard one. Raises ``ValueError`` for a template with
+    no ``index`` field, a field other than ``lens`` / ``index`` /
+    ``model_slug``, or a name that leaves ``output_dir``.
+    """
+    from string import Formatter
+
+    patterns: list[tuple[int, re.Pattern[str]]] = []
+    templates = dict.fromkeys(
+        [
+            filename_template or CANONICAL_FILENAME_TEMPLATE,
+            CANONICAL_FILENAME_TEMPLATE,
+        ]
+    )
+    for template in templates:
+        fields = list(Formatter().parse(template))
+        if not any(field == "index" for _, field, _, _ in fields):
+            raise ValueError("output naming cannot uniquely identify worker slots")
+        if any(
+            field not in (None, "lens", "index", "model_slug")
+            for _, field, _, _ in fields
+        ):
+            raise ValueError("unsupported output naming field")
+        for index in range(workers_requested):
+            try:
+                rendered = template.format(
+                    lens=lens_name, index=index, model_slug="slot"
+                )
+            except KeyError as exc:
+                raise ValueError("unsupported output naming field") from exc
+            confine_path(output_dir / rendered, output_dir)
+            parts = []
+            seen_slug = False
+            for literal, field, spec, conversion in fields:
+                parts.append(re.escape(literal))
+                if field is None:
+                    continue
+                if field == "model_slug" and not spec and conversion is None:
+                    parts.append(
+                        r"(?P<slug>[^/\\]+)" if not seen_slug else r"(?P=slug)"
+                    )
+                    seen_slug = True
+                elif field in ("lens", "index"):
+                    value = {"lens": lens_name, "index": index}[field]
+                    parts.append(
+                        re.escape(
+                            Formatter().format_field(
+                                Formatter().convert_field(value, conversion)
+                                if conversion
+                                else value,
+                                spec,
+                            )
+                        )
+                    )
+                else:
+                    raise ValueError("unsupported output naming field")
+            expression = "".join(parts)
+            if expression.endswith(r"\.md"):
+                expression = expression[:-4]
+            patterns.append((index, re.compile(expression + r"\.meta\.json")))
+    return patterns
+
+
+def check_filename_template(job: JobSpec) -> list[PreflightFailure]:
+    """Refuse a file-name template in three cases.
+
+    The cases: :func:`worker_file_patterns` raises for it; two workers get the
+    same resolved file name with the sample model name ``slot``; or a sampled
+    name of one worker fits a file-name pattern of another worker. The lens
+    name is used exactly as the job holds it (an empty one included: that is
+    the value the run names its files with), for the job's worker count.
+
+    Passing this check does not prove that resume can read every file back.
+    """
+    template = job.output.filename_template or CANONICAL_FILENAME_TEMPLATE
+    lens_name = job.output.lens_name
+    count = job.workers.count
+    # Without a folder (the background parent's check) names are confined to
+    # a placeholder folder.
+    root = Path(job.output.dir if (job.output.dir or "").strip() else "/swarm-output")
+
+    def refuse(why: str) -> list[PreflightFailure]:
+        return [
+            PreflightFailure(
+                rule=RULE_FILENAME_TEMPLATE,
+                path="output.filename_template",
+                message=(
+                    f"output.filename_template {template!r} {why}. The "
+                    f"standard template is {CANONICAL_FILENAME_TEMPLATE!r}."
+                ),
+                reason="filename-template",
+            )
+        ]
+
+    resolved_root = root.resolve(strict=False)
+
+    def record_name(index: int, model_slug: str) -> str:
+        """The worker's record file as a path inside the folder, after the
+        path is resolved."""
+        rendered = template.format(lens=lens_name, index=index, model_slug=model_slug)
+        base = rendered[:-3] if rendered.endswith(".md") else rendered
+        resolved = confine_path(root / f"{base}.meta.json", root)
+        return resolved.relative_to(resolved_root).as_posix()
+
+    try:
+        patterns: dict[int, list[re.Pattern[str]]] = {}
+        for index, pattern in worker_file_patterns(root, count, lens_name, template):
+            patterns.setdefault(index, []).append(pattern)
+        # The helper's patterns keep the template's text, "./" and "/../"
+        # included. Add each worker's pattern built from its resolved name, so
+        # names and patterns are compared in the same form.
+        mark = "swarmModelNameGoesHere"
+        for index in range(count):
+            own = re.escape(record_name(index, mark))
+            own = own.replace(mark, r"(?P<slug>[^/\\]+)", 1).replace(mark, r"(?P=slug)")
+            patterns[index].append(re.compile(own))
+        plain = [record_name(index, "slot") for index in range(count)]
+        # A "/../" part can drop the worker number from two names that differ
+        # as text, so the resolved names are the ones compared.
+        if len(set(plain)) != count:
+            return refuse("gives two workers the same file name")
+        for index in range(count):
+            for other in range(count):
+                if other == index:
+                    continue
+                # shortcut: only two model names are tried per pair, "slot" and
+                # the other worker's two-digit number with "-x"; a clash that
+                # needs another model name is not found here. Add samples if
+                # such a template is used.
+                for name in (plain[index], record_name(index, f"{other:02d}-x")):
+                    if any(pattern.fullmatch(name) for pattern in patterns[other]):
+                        return refuse(
+                            f"lets a file of worker {index} fit the file-name "
+                            f"pattern of worker {other}"
+                        )
+    except (ValueError, IndexError, KeyError) as exc:
+        return refuse(f"cannot name the worker files ({exc})")
+    return []
+
+
 def run_preflight(
     job_spec: dict[str, Any] | JobSpec,
     *,
@@ -1942,6 +2094,10 @@ def run_preflight(
         else:
             failures.extend(check_pool_size(job.workers.count, pool_seq, policy="stop"))
 
+    # After the count was lowered to the usable models: the names are checked
+    # for the workers that will really run.
+    failures.extend(check_filename_template(job))
+
     if failures:
         # INV-007 / OQ-008 -- when the empty-pool guard fired, attempt
         # to write a ``failed``/``env-missing`` ``return-contract.yaml``
@@ -2250,6 +2406,7 @@ __all__ = [
     "RULE_CUSTOM_PROMPT_DIR_META_INVALID",
     "RULE_CUSTOM_PROMPT_DIR_MISSING",
     "RULE_EMPTY_POOL",
+    "RULE_FILENAME_TEMPLATE",
     "RULE_ENV_NAME_INVALID",
     "RULE_INJECTION_GUARD",
     "RULE_TEMPLATE_CLOSE_MARKER",
diff --git a/tests/swarm/test_preflight.py b/tests/swarm/test_preflight.py
index dbc69cf4c..fc7591f31 100644
--- a/tests/swarm/test_preflight.py
+++ b/tests/swarm/test_preflight.py
@@ -219,6 +219,7 @@ def test_public_surface() -> None:
         "RULE_CUSTOM_PROMPT_DIR_MISSING",
         "RULE_EMPTY_POOL",
         "RULE_ENV_NAME_INVALID",
+        "RULE_FILENAME_TEMPLATE",
         "RULE_INJECTION_GUARD",
         "RULE_TARGET_TOO_SMALL",
         "RULE_TARGET_UNREADABLE",
@@ -487,6 +488,90 @@ def test_empty_pool_triggers_inv007(lens_resolver_stub, target_loader) -> None:
     assert RULE_WORKERS_EXCEED_POOL not in rules
 
 
+# Issue 1765, part 04 -- the file-name template is checked before any model
+# is called, with the same helper resume uses to find the worker files.
+_FILENAME_RULE = "output.filename_template"
+_DEFAULT_FILENAME = "{lens}-{index:02d}-{model_slug}.md"
+
+
+def _spec_with_filename(template: str, lens_name: str = "bare-review") -> dict:
+    spec = _minimal_valid_spec()
+    spec["output"]["filename_template"] = template
+    spec["output"]["lens_name"] = lens_name
+    return spec
+
+
+@pytest.mark.parametrize(
+    "template",
+    [
+        "{lens}-{model_slug}.md",  # no index field
+        "{lens}-{index:02d}-{job_id}.md",  # a field other than the three
+        "../{lens}-{index:02d}-{model_slug}.md",  # leaves the folder
+        "{lens}-{index!s:.0}-{model_slug}.md",  # every worker gets one name
+        "{lens}-{index:02d}/../{model_slug}.md",  # the names differ, the file is one
+        # with a model named "01-x", worker 0 fits the standard pattern of worker 1
+        "{lens}-{model_slug}-{index:02d}.md",
+        "./{lens}-{model_slug}-{index:02d}.md",  # the same files, written with ./
+    ],
+)
+def test_bad_filename_template_is_refused(
+    lens_resolver_stub, target_loader, template
+) -> None:
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(_spec_with_filename(template), target_loader=target_loader)
+    assert preflight.RULE_FILENAME_TEMPLATE == _FILENAME_RULE
+    assert [f.path for f in excinfo.value.failures if f.rule == _FILENAME_RULE] == [
+        "output.filename_template"
+    ]
+
+
+@pytest.mark.parametrize("lens_name", ["bare-review", ""])
+@pytest.mark.parametrize(
+    "template",
+    [
+        _DEFAULT_FILENAME,
+        "runs/{lens}-{index:02d}-{model_slug}.md",
+        # a "./" in front is not refused as such
+        "./{lens}-{index:02d}-{model_slug}.md",
+    ],
+)
+def test_good_filename_template_is_accepted(
+    lens_resolver_stub, target_loader, template, lens_name
+) -> None:
+    # Accepted before the check existed too.
+    result = run_preflight(
+        _spec_with_filename(template, lens_name), target_loader=target_loader
+    )
+    assert result.state.state == "preflight_ok"
+
+
+def test_filename_template_is_checked_for_the_lowered_worker_count(
+    lens_resolver_stub, target_loader
+) -> None:
+    # Workers 1 and 10 would share a name; the 3 usable models lower 11 to 3.
+    spec = _spec_with_filename("{lens}-{index!s:.1}-{model_slug}.md")
+    spec["workers"]["count"] = 11
+    result = run_preflight(spec, target_loader=target_loader)
+    assert result.manifest.preflight.workers_requested == 3
+    spec["workers"]["models"] = [f"model-{i}" for i in range(11)]
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(spec, target_loader=target_loader)
+    assert _FILENAME_RULE in {f.rule for f in excinfo.value.failures}
+
+
+@pytest.mark.parametrize("prefix", ["", "./", "x/../", "{index}/../"])
+def test_filename_template_clash_is_found_behind_extra_path_parts(
+    lens_resolver_stub, target_loader, prefix
+) -> None:
+    # Worker 1 with a model named "0-x" would write the file of worker 10.
+    spec = _spec_with_filename(prefix + "{lens}-{index}{model_slug}.md")
+    spec["workers"]["count"] = 11
+    spec["workers"]["models"] = [f"model-{i}" for i in range(11)]
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(spec, target_loader=target_loader)
+    assert _FILENAME_RULE in {f.rule for f in excinfo.value.failures}
+
+
 def test_injection_guard_helper_rejects_missing_substring() -> None:
     failures = enforce_injection_guard(
         system="reviewer prompt without the marker",
diff --git a/tests/swarm/test_swarm_run_inputs.py b/tests/swarm/test_swarm_run_inputs.py
index bfa0b055f..74ec5cb75 100644
--- a/tests/swarm/test_swarm_run_inputs.py
+++ b/tests/swarm/test_swarm_run_inputs.py
@@ -696,6 +696,24 @@ def test_folder_name_keeps_its_spaces(tmp_path: Path) -> None:
     assert not (tmp_path / "spaced").exists()
 
 
+def test_template_leaving_the_folder_with_an_empty_lens_name_is_refused(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    from superclaude.cli.swarm.commands import EXIT_INVALID
+
+    spec = _minimal_runnable_spec(tmp_path)
+    spec["output"]["lens_name"] = ""
+    spec["output"]["filename_template"] = "{lens}/{index:02d}-{model_slug}.md"
+    spec_path = tmp_path / "spec.json"
+    spec_path.write_text(json.dumps(spec), encoding="utf-8")
+    calls = _count_dispatches(monkeypatch)
+    result = CliRunner().invoke(run_cmd, [str(spec_path)])
+    assert result.exit_code == EXIT_INVALID, result.output
+    assert "output.filename_template" in result.output
+    assert calls == []
+    assert not (Path(spec["output"]["dir"]) / "manifest.json").exists()
+
+
 def test_output_dir_naming_a_file_is_refused_without_a_trace(
     tmp_path: Path, monkeypatch: pytest.MonkeyPatch
 ) -> None:

Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:20:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index 927e2e537..3c1511337 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -135,7 +135,7 @@ RULE_INJECTION_GUARD: str = "injection_guard.required_substring"
 """§11.5 -- required substring missing on a prompt-input path."""
 
 RULE_FILENAME_TEMPLATE: str = "output.filename_template"
-"""Issue 1765, part 04 -- a file-name template resume could not read back."""
+"""Issue 1765, part 04 -- the file-name template failed check_filename_template."""
 
 RULE_TEMPLATE_CLOSE_MARKER: str = "injection_guard.template_close_marker"
 """Guard on, but the template has no close marker after ``{target_content}``."""
@@ -1735,13 +1735,15 @@ def worker_file_patterns(
 
 
 def check_filename_template(job: JobSpec) -> list[PreflightFailure]:
-    """Refuse a file-name template whose worker files resume could not tell apart.
+    """Refuse a file-name template in three cases.
 
-    Uses :func:`worker_file_patterns` for the job's worker count and the lens
-    name exactly as the job holds it (an empty one included: that is the value
-    the run names its files with), then adds two tests: no two workers share
-    a file, and no worker's name fits the pattern of another worker. Both
-    tests use the names as resume sees them (resolved inside the folder).
+    The cases: :func:`worker_file_patterns` raises for it; two workers get the
+    same resolved file name with the sample model name ``slot``; or a sampled
+    name of one worker fits a file-name pattern of another worker. The lens
+    name is used exactly as the job holds it (an empty one included: that is
+    the value the run names its files with), for the job's worker count.
+
+    Passing this check does not prove that resume can read every file back.
     """
     template = job.output.filename_template or CANONICAL_FILENAME_TEMPLATE
     lens_name = job.output.lens_name
@@ -1756,9 +1758,8 @@ def check_filename_template(job: JobSpec) -> list[PreflightFailure]:
                 rule=RULE_FILENAME_TEMPLATE,
                 path="output.filename_template",
                 message=(
-                    f"output.filename_template {template!r} {why}. Use the "
-                    "fields lens, index and model_slug, with index before "
-                    f"model_slug, as in {CANONICAL_FILENAME_TEMPLATE!r}."
+                    f"output.filename_template {template!r} {why}. The "
+                    f"standard template is {CANONICAL_FILENAME_TEMPLATE!r}."
                 ),
                 reason="filename-template",
             )
@@ -1767,8 +1768,8 @@ def check_filename_template(job: JobSpec) -> list[PreflightFailure]:
     resolved_root = root.resolve(strict=False)
 
     def record_name(index: int, model_slug: str) -> str:
-        """The worker's record file as resume sees it: the path inside the
-        folder, after ``./`` and ``/../`` parts of the template are resolved."""
+        """The worker's record file as a path inside the folder, after the
+        path is resolved."""
         rendered = template.format(lens=lens_name, index=index, model_slug=model_slug)
         base = rendered[:-3] if rendered.endswith(".md") else rendered
         resolved = confine_path(root / f"{base}.meta.json", root)
@@ -1778,25 +1779,32 @@ def check_filename_template(job: JobSpec) -> list[PreflightFailure]:
         patterns: dict[int, list[re.Pattern[str]]] = {}
         for index, pattern in worker_file_patterns(root, count, lens_name, template):
             patterns.setdefault(index, []).append(pattern)
+        # The helper's patterns keep the template's text, "./" and "/../"
+        # included. Add each worker's pattern built from its resolved name, so
+        # names and patterns are compared in the same form.
+        mark = "swarmModelNameGoesHere"
+        for index in range(count):
+            own = re.escape(record_name(index, mark))
+            own = own.replace(mark, r"(?P<slug>[^/\\]+)", 1).replace(mark, r"(?P=slug)")
+            patterns[index].append(re.compile(own))
         plain = [record_name(index, "slot") for index in range(count)]
-        # A ``/../`` part can drop the worker number from two names that
-        # differ as text, so the resolved names are the ones compared.
+        # A "/../" part can drop the worker number from two names that differ
+        # as text, so the resolved names are the ones compared.
         if len(set(plain)) != count:
             return refuse("gives two workers the same file name")
         for index in range(count):
             for other in range(count):
                 if other == index:
                     continue
-                # A model name that starts with another worker's number is how
-                # one worker's file gets read as that other worker's on resume.
-                # shortcut: the sample is the other worker's two-digit number
-                # and a hyphen, so a model name that starts with one digit and
-                # a hyphen is not sampled; resume still refuses that clash.
+                # shortcut: only two model names are tried per pair, "slot" and
+                # the other worker's two-digit number with "-x"; a clash that
+                # needs another model name is not found here. Add samples if
+                # such a template is used.
                 for name in (plain[index], record_name(index, f"{other:02d}-x")):
                     if any(pattern.fullmatch(name) for pattern in patterns[other]):
                         return refuse(
-                            f"lets the file of worker {index} be read as the "
-                            f"file of worker {other}"
+                            f"lets a file of worker {index} fit the file-name "
+                            f"pattern of worker {other}"
                         )
     except (ValueError, IndexError, KeyError) as exc:
         return refuse(f"cannot name the worker files ({exc})")
@@ -2398,8 +2406,8 @@ __all__ = [
     "RULE_CUSTOM_PROMPT_DIR_META_INVALID",
     "RULE_CUSTOM_PROMPT_DIR_MISSING",
     "RULE_EMPTY_POOL",
-    "RULE_ENV_NAME_INVALID",
     "RULE_FILENAME_TEMPLATE",
+    "RULE_ENV_NAME_INVALID",
     "RULE_INJECTION_GUARD",
     "RULE_TEMPLATE_CLOSE_MARKER",
     "ResumeDelimitersError",
diff --git a/tests/swarm/test_preflight.py b/tests/swarm/test_preflight.py
index 48a91f6da..fc7591f31 100644
--- a/tests/swarm/test_preflight.py
+++ b/tests/swarm/test_preflight.py
@@ -527,7 +527,13 @@ def test_bad_filename_template_is_refused(
 
 @pytest.mark.parametrize("lens_name", ["bare-review", ""])
 @pytest.mark.parametrize(
-    "template", [_DEFAULT_FILENAME, "runs/{lens}-{index:02d}-{model_slug}.md"]
+    "template",
+    [
+        _DEFAULT_FILENAME,
+        "runs/{lens}-{index:02d}-{model_slug}.md",
+        # a "./" in front is not refused as such
+        "./{lens}-{index:02d}-{model_slug}.md",
+    ],
 )
 def test_good_filename_template_is_accepted(
     lens_resolver_stub, target_loader, template, lens_name
@@ -553,6 +559,19 @@ def test_filename_template_is_checked_for_the_lowered_worker_count(
     assert _FILENAME_RULE in {f.rule for f in excinfo.value.failures}
 
 
+@pytest.mark.parametrize("prefix", ["", "./", "x/../", "{index}/../"])
+def test_filename_template_clash_is_found_behind_extra_path_parts(
+    lens_resolver_stub, target_loader, prefix
+) -> None:
+    # Worker 1 with a model named "0-x" would write the file of worker 10.
+    spec = _spec_with_filename(prefix + "{lens}-{index}{model_slug}.md")
+    spec["workers"]["count"] = 11
+    spec["workers"]["models"] = [f"model-{i}" for i in range(11)]
+    with pytest.raises(PreflightError) as excinfo:
+        run_preflight(spec, target_loader=target_loader)
+    assert _FILENAME_RULE in {f.rule for f in excinfo.value.failures}
+
+
 def test_injection_guard_helper_rejects_missing_substring() -> None:
     failures = enforce_injection_guard(
         system="reviewer prompt without the marker",

Earlier blocking findings of this start (empty on the first review): 
F3.1 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:137 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:134 chk=n,y,n,n family=misplaced-docstring fix=move the new comment and `RULE_FILENAME_TEMPLATE` below the docstring now at line 138, and give the new constant its own docstring first=A1 origin=new: The new constant was inserted between `RULE_INJECTION_GUARD` and its docstring. `RULE_FILENAME_TEMPLATE` is now documented as "§11.5 -- required substring missing on a prompt-input path", which is false, and `RULE_INJECTION_GUARD` has no docstring.
F3.2 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1787 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1789 chk=n,y,n,n family=false-shortcut-comment fix=delete "or a job of more than 100 workers" from the comment first=A1 origin=new: The comment says a job of more than 100 workers is not sampled. The loop builds `f"{other:02d}-x"` for every worker, so worker 100 gets `100-x` and is tested like the others.
F3.3 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1778 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/commands.py:1171 chk=n,y,n,y family=same-file-after-dotdot fix=compare the resolved targets, `len({confine_path(root / n, root) for n in plain}) != count`, and add this template to the refused-template tests covers="two workers get the same name" first=A1 origin=new: The check compares unresolved name strings. With `{lens}-{index:02d}/../{model_slug}.md` the sample names differ, so the template is accepted.
F3.4 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1793 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/commands.py:2511 anchor="a worker's name fits another worker's pattern, or fits the pattern of the standard template `{lens}-{index:02d}-{model_slug}.md` under another worker number" chk=n,y,n,y family=unnormalized-pattern-match fix=in the pattern test, match the names as resume sees them (`confine_path(root / name, root).relative_to(root.resolve()).as_posix()`), and add `./{lens}-{model_slug}-{index:02d}.md` to the refused-template tests covers="fits the pattern of the standard template under another worker number" first=A1 origin=late: The check matches the raw rendered text, but resume matches the cleaned-up path inside the folder. So `./{lens}-{model_slug}-{index:02d}.md` and `x/../{lens}-{model_slug}-{index:02d}.md` are accepted, while the same template without the prefix is refused and writes the same files. With the `./` form, worker 0 using a model named `01-x` writes `bare-review-01-x-00.*`, and resume reads that file as worker 1's result only, with no "ambiguous" error. I confirmed both by calling the real functions read-only. The check's docstring at line 1738 ("Refuse a file-name template whose worker files resume could not tell apart") is therefore false.
F3.6 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1794 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/commands.py:2515 chk=n,y,n,n family=unnormalized-pattern-match fix=in the other-worker test, match both the resolved name and the unresolved rendered name (with `.meta.json`) against `patterns[other]`, and add `./{lens}-{index}{model_slug}.md` with 11 workers and 11 models to the refused-template tests first=A2 origin=fix-induced: The comment says "resume still refuses that clash" for a model name that starts with one digit and a hyphen. That is false when the template has `./` or `x/../` and no separator between the worker number and the model name. The check now cleans up the names, but the patterns keep the literal `./`. So `./{lens}-{index}{model_slug}.md` with 11 workers is accepted, while the same template without `./` is refused. Worker 1 with a model named `0-x` then writes `bare-review-10-x.meta.json`, and resume reads it as worker 10's result only, with no "ambiguous" error. The docstring at preflight.py:1738 is also false for this case. I confirmed this by calling `check_filename_template` and `worker_file_patterns` read-only. The template is contrived, so the practical risk is very low.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations in the rebuilt attempt (locations to re-check, not evidence that a criterion is met):
family misplaced-docstring: src/superclaude/cli/swarm/preflight.py lines 134 to 138 (the new constant and its own docstring follow the docstring of RULE_INJECTION_GUARD)
family false-shortcut-comment: src/superclaude/cli/swarm/preflight.py lines 1799 to 1802 (the comment on the two sample model names), and the docstring of check_filename_template at lines 1738 to 1747
family same-file-after-dotdot: tests/swarm/test_preflight.py line 511; the test len(set(plain)) is at src/superclaude/cli/swarm/preflight.py line 1793, over resolved names
family unnormalized-pattern-match: src/superclaude/cli/swarm/preflight.py lines 1770 to 1776 (record_name), lines 1781 to 1789 (one more pattern per worker, built from its resolved name) and the pattern test near line 1803; tests/swarm/test_preflight.py line 514 and the new test at line 563 (four prefixes, 11 workers); the failing run of every new test is in t3-fail.log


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
