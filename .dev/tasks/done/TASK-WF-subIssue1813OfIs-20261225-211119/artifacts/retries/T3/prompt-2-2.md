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
index 3030ac0ce..927e2e537 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -134,6 +134,9 @@ RULE_EMPTY_POOL: str = "inv007.env_missing"
 RULE_INJECTION_GUARD: str = "injection_guard.required_substring"
 """§11.5 -- required substring missing on a prompt-input path."""
 
+RULE_FILENAME_TEMPLATE: str = "output.filename_template"
+"""Issue 1765, part 04 -- a file-name template resume could not read back."""
+
 RULE_TEMPLATE_CLOSE_MARKER: str = "injection_guard.template_close_marker"
 """Guard on, but the template has no close marker after ``{target_content}``."""
 
@@ -1659,6 +1662,147 @@ def _apply_custom_prompt_dir(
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
+    """Refuse a file-name template whose worker files resume could not tell apart.
+
+    Uses :func:`worker_file_patterns` for the job's worker count and the lens
+    name exactly as the job holds it (an empty one included: that is the value
+    the run names its files with), then adds two tests: no two workers share
+    a file, and no worker's name fits the pattern of another worker. Both
+    tests use the names as resume sees them (resolved inside the folder).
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
+                    f"output.filename_template {template!r} {why}. Use the "
+                    "fields lens, index and model_slug, with index before "
+                    f"model_slug, as in {CANONICAL_FILENAME_TEMPLATE!r}."
+                ),
+                reason="filename-template",
+            )
+        ]
+
+    resolved_root = root.resolve(strict=False)
+
+    def record_name(index: int, model_slug: str) -> str:
+        """The worker's record file as resume sees it: the path inside the
+        folder, after ``./`` and ``/../`` parts of the template are resolved."""
+        rendered = template.format(lens=lens_name, index=index, model_slug=model_slug)
+        base = rendered[:-3] if rendered.endswith(".md") else rendered
+        resolved = confine_path(root / f"{base}.meta.json", root)
+        return resolved.relative_to(resolved_root).as_posix()
+
+    try:
+        patterns: dict[int, list[re.Pattern[str]]] = {}
+        for index, pattern in worker_file_patterns(root, count, lens_name, template):
+            patterns.setdefault(index, []).append(pattern)
+        plain = [record_name(index, "slot") for index in range(count)]
+        # A ``/../`` part can drop the worker number from two names that
+        # differ as text, so the resolved names are the ones compared.
+        if len(set(plain)) != count:
+            return refuse("gives two workers the same file name")
+        for index in range(count):
+            for other in range(count):
+                if other == index:
+                    continue
+                # A model name that starts with another worker's number is how
+                # one worker's file gets read as that other worker's on resume.
+                # shortcut: the sample is the other worker's two-digit number
+                # and a hyphen, so a model name that starts with one digit and
+                # a hyphen is not sampled; resume still refuses that clash.
+                for name in (plain[index], record_name(index, f"{other:02d}-x")):
+                    if any(pattern.fullmatch(name) for pattern in patterns[other]):
+                        return refuse(
+                            f"lets the file of worker {index} be read as the "
+                            f"file of worker {other}"
+                        )
+    except (ValueError, IndexError, KeyError) as exc:
+        return refuse(f"cannot name the worker files ({exc})")
+    return []
+
+
 def run_preflight(
     job_spec: dict[str, Any] | JobSpec,
     *,
@@ -1942,6 +2086,10 @@ def run_preflight(
         else:
             failures.extend(check_pool_size(job.workers.count, pool_seq, policy="stop"))
 
+    # After the count was lowered to the usable models: the names are checked
+    # for the workers that will really run.
+    failures.extend(check_filename_template(job))
+
     if failures:
         # INV-007 / OQ-008 -- when the empty-pool guard fired, attempt
         # to write a ``failed``/``env-missing`` ``return-contract.yaml``
@@ -2251,6 +2399,7 @@ __all__ = [
     "RULE_CUSTOM_PROMPT_DIR_MISSING",
     "RULE_EMPTY_POOL",
     "RULE_ENV_NAME_INVALID",
+    "RULE_FILENAME_TEMPLATE",
     "RULE_INJECTION_GUARD",
     "RULE_TEMPLATE_CLOSE_MARKER",
     "ResumeDelimitersError",
diff --git a/tests/swarm/test_preflight.py b/tests/swarm/test_preflight.py
index dbc69cf4c..48a91f6da 100644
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
@@ -487,6 +488,71 @@ def test_empty_pool_triggers_inv007(lens_resolver_stub, target_loader) -> None:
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
+    "template", [_DEFAULT_FILENAME, "runs/{lens}-{index:02d}-{model_slug}.md"]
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

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-move-swarm.log (58 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-move-swarm.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm
.....................................................s.................. [  2%]
........................................................................ [  4%]
..................................................s..................... [  6%]
........................................................................ [  8%]
........................................................................ [ 10%]
..................................................................ssssss [ 12%]
ssssssss................................................................ [ 14%]
........................................................................ [ 16%]
........................................................................ [ 18%]
........................................................................ [ 20%]
........................................................................ [ 22%]
........................................................................ [ 24%]
........................................................................ [ 26%]
........................................................................ [ 29%]
........................................................................ [ 31%]
........................................................................ [ 33%]
........................................................................ [ 35%]
........................................................................ [ 37%]
........................................................................ [ 39%]
...........................................................s............ [ 41%]
........................................................................ [ 43%]
........................................................................ [ 45%]
........................................................................ [ 47%]
........................................................................ [ 49%]
........................................................................ [ 51%]
........................................................................ [ 53%]
........................................................................ [ 56%]
........................................................................ [ 58%]
........................................................................ [ 60%]
........................................................................ [ 62%]
........................................................................ [ 64%]
........................................................................ [ 66%]
........................................................................ [ 68%]
........................................................................ [ 70%]
........................................................................ [ 72%]
........................................................................ [ 74%]
........................................................................ [ 76%]
........................................................................ [ 78%]
........................................................................ [ 80%]
................ss..ss.................................................. [ 82%]
........................................................................ [ 85%]
........................................................................ [ 87%]
........................................................................ [ 89%]
........................................................................ [ 91%]
........................................................................ [ 93%]
......ss................................................................ [ 95%]
........................................................................ [ 97%]
........................................................................ [ 99%]
...............                                                          [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
3448 passed, 23 skipped, 1 warning in 152.64s (0:02:32)
rc=0

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-fail.log (111 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-fail.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_preflight.py tests/swarm/test_swarm_run_inputs.py -k filename_template or public_surface or template_leaving -rA
FFFFFF....FF                                                             [100%]
=================================== FAILURES ===================================
_____________________________ test_public_surface ______________________________
tests/swarm/test_preflight.py:251: in test_public_surface
... (middle left out; read the file for all of it) ...
1 failed, 2 passed, 36 deselected, 1 warning in 2.07s
rc=1

Added after review r2-1 (finding F3.4): the failing run of the one test case added for that finding, made before the repair.
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_preflight.py -k bad_filename_template and model_slug and 02d and not job_id and not index_02d_model -rA
...F                                                                     [100%]
=================================== FAILURES ===================================
_ test_bad_filename_template_is_refused[./{lens}-{model_slug}-{index:02d}.md] __
tests/swarm/test_preflight.py:520: in test_bad_filename_template_is_refused
    with pytest.raises(PreflightError) as excinfo:
E   Failed: DID NOT RAISE PreflightError
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[../{lens}-{index:02d}-{model_slug}.md]
PASSED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[{lens}-{index:02d}/../{model_slug}.md]
PASSED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[{lens}-{model_slug}-{index:02d}.md]
FAILED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[./{lens}-{model_slug}-{index:02d}.md]
1 failed, 3 passed, 36 deselected, 1 warning in 2.62s
rc=1

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-pass.log (15 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-pass.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_preflight.py tests/swarm/test_swarm_run_inputs.py tests/swarm/test_crash_recovery_e2e.py tests/swarm/test_resume_crash_recovery.py tests/swarm/test_raw_retention.py tests/swarm/test_bundled_lenses.py tests/swarm/test_validate_all_lenses.py tests/swarm/test_per_lens_templates.py
........................................................................ [ 18%]
........................................................................ [ 36%]
...............................ss..ss................................... [ 54%]
........................................................................ [ 73%]
........................................................................ [ 91%]
..................................                                       [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
390 passed, 4 skipped, 1 warning in 163.14s (0:02:43)
rc=0

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-swarm.log (58 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-swarm.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm
.....................................................s.................. [  2%]
........................................................................ [  4%]
..................................................s..................... [  6%]
........................................................................ [  8%]
........................................................................ [ 10%]
..................................................................ssssss [ 12%]
ssssssss................................................................ [ 14%]
........................................................................ [ 16%]
........................................................................ [ 18%]
........................................................................ [ 20%]
........................................................................ [ 22%]
........................................................................ [ 24%]
........................................................................ [ 26%]
........................................................................ [ 28%]
........................................................................ [ 30%]
........................................................................ [ 33%]
........................................................................ [ 35%]
........................................................................ [ 37%]
........................................................................ [ 39%]
...........................................................s............ [ 41%]
........................................................................ [ 43%]
........................................................................ [ 45%]
........................................................................ [ 47%]
........................................................................ [ 49%]
........................................................................ [ 51%]
........................................................................ [ 53%]
........................................................................ [ 55%]
........................................................................ [ 57%]
........................................................................ [ 59%]
........................................................................ [ 61%]
........................................................................ [ 64%]
........................................................................ [ 66%]
........................................................................ [ 68%]
........................................................................ [ 70%]
........................................................................ [ 72%]
........................................................................ [ 74%]
........................................................................ [ 76%]
........................................................................ [ 78%]
........................................................................ [ 80%]
............................ss..ss...................................... [ 82%]
........................................................................ [ 84%]
........................................................................ [ 86%]
........................................................................ [ 88%]
........................................................................ [ 90%]
........................................................................ [ 92%]
...................ss................................................... [ 95%]
........................................................................ [ 97%]
........................................................................ [ 99%]
............................                                             [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
3461 passed, 23 skipped, 1 warning in 100.32s (0:01:40)
rc=0

Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:20:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-fail.log b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-fail.log
deleted file mode 100644
index 0b13c9a09..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-fail.log
+++ /dev/null
@@ -1,88 +0,0 @@
-command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_preflight.py tests/swarm/test_swarm_run_inputs.py -k filename_template or public_surface or template_leaving -rA
-FFFFFF....FF                                                             [100%]
-=================================== FAILURES ===================================
-_____________________________ test_public_surface ______________________________
-tests/swarm/test_preflight.py:251: in test_public_surface
-    assert set(preflight.__all__) == expected
-E   AssertionError: assert {'CANONICAL_F..._REASON', ...} == {'CANONICAL_F..._REASON', ...}
-E     
-E     Extra items in the right set:
-E     'RULE_FILENAME_TEMPLATE'
-E     Use -v to get more diff
-________ test_bad_filename_template_is_refused[{lens}-{model_slug}.md] _________
-tests/swarm/test_preflight.py:518: in test_bad_filename_template_is_refused
-    with pytest.raises(PreflightError) as excinfo:
-E   Failed: DID NOT RAISE PreflightError
-____ test_bad_filename_template_is_refused[{lens}-{index:02d}-{job_id}.md] _____
-tests/swarm/test_preflight.py:518: in test_bad_filename_template_is_refused
-    with pytest.raises(PreflightError) as excinfo:
-E   Failed: DID NOT RAISE PreflightError
-_ test_bad_filename_template_is_refused[../{lens}-{index:02d}-{model_slug}.md] _
-tests/swarm/test_preflight.py:518: in test_bad_filename_template_is_refused
-    with pytest.raises(PreflightError) as excinfo:
-E   Failed: DID NOT RAISE PreflightError
-__ test_bad_filename_template_is_refused[{lens}-{index!s:.0}-{model_slug}.md] __
-tests/swarm/test_preflight.py:518: in test_bad_filename_template_is_refused
-    with pytest.raises(PreflightError) as excinfo:
-E   Failed: DID NOT RAISE PreflightError
-__ test_bad_filename_template_is_refused[{lens}-{model_slug}-{index:02d}.md] ___
-tests/swarm/test_preflight.py:518: in test_bad_filename_template_is_refused
-    with pytest.raises(PreflightError) as excinfo:
-E   Failed: DID NOT RAISE PreflightError
-________ test_filename_template_is_checked_for_the_lowered_worker_count ________
-tests/swarm/test_preflight.py:549: in test_filename_template_is_checked_for_the_lowered_worker_count
-    with pytest.raises(PreflightError) as excinfo:
-E   Failed: DID NOT RAISE PreflightError
------------------------------- Captured log call -------------------------------
-WARNING  superclaude.cli.swarm.preflight:preflight.py:2005 INV-005 / OQ-007 V1 warn-with-defaults: workers.count=11 exceeds configured pool size=3; clamping workers.count to 3 for job_id=job-preflight-001.
-_____ test_template_leaving_the_folder_with_an_empty_lens_name_is_refused ______
-tests/swarm/test_swarm_run_inputs.py:711: in test_template_leaving_the_folder_with_an_empty_lens_name_is_refused
-    assert result.exit_code == EXIT_INVALID, result.output
-E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=0)
-E     
-E   assert 0 == 1
-E    +  where 0 = <Result okay>.exit_code
-=============================== warnings summary ===============================
-tests/ci_support/lanes.py:134
-  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
-    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-==================================== PASSES ====================================
-=========================== short test summary info ============================
-PASSED tests/swarm/test_preflight.py::test_good_filename_template_is_accepted[{lens}-{index:02d}-{model_slug}.md-bare-review]
-PASSED tests/swarm/test_preflight.py::test_good_filename_template_is_accepted[{lens}-{index:02d}-{model_slug}.md-]
-PASSED tests/swarm/test_preflight.py::test_good_filename_template_is_accepted[runs/{lens}-{index:02d}-{model_slug}.md-bare-review]
-PASSED tests/swarm/test_preflight.py::test_good_filename_template_is_accepted[runs/{lens}-{index:02d}-{model_slug}.md-]
-FAILED tests/swarm/test_preflight.py::test_public_surface - AssertionError: a...
-FAILED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[{lens}-{model_slug}.md]
-FAILED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[{lens}-{index:02d}-{job_id}.md]
-FAILED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[../{lens}-{index:02d}-{model_slug}.md]
-FAILED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[{lens}-{index!s:.0}-{model_slug}.md]
-FAILED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[{lens}-{model_slug}-{index:02d}.md]
-FAILED tests/swarm/test_preflight.py::test_filename_template_is_checked_for_the_lowered_worker_count
-FAILED tests/swarm/test_swarm_run_inputs.py::test_template_leaving_the_folder_with_an_empty_lens_name_is_refused
-8 failed, 4 passed, 60 deselected, 1 warning in 2.37s
-rc=1
-
-Added after review r1-1 (finding F3.3): the failing run of the one test case added for that finding, made before the fix, with the check as review r1-1 saw it.
-command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_preflight.py -k bad_filename_template and index and 02d and model_slug and not job_id -rA
-.F.                                                                      [100%]
-=================================== FAILURES ===================================
-_ test_bad_filename_template_is_refused[{lens}-{index:02d}/../{model_slug}.md] _
-tests/swarm/test_preflight.py:519: in test_bad_filename_template_is_refused
-    with pytest.raises(PreflightError) as excinfo:
-E   Failed: DID NOT RAISE PreflightError
-=============================== warnings summary ===============================
-tests/ci_support/lanes.py:134
-  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
-    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-==================================== PASSES ====================================
-=========================== short test summary info ============================
-PASSED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[../{lens}-{index:02d}-{model_slug}.md]
-PASSED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[{lens}-{model_slug}-{index:02d}.md]
-FAILED tests/swarm/test_preflight.py::test_bad_filename_template_is_refused[{lens}-{index:02d}/../{model_slug}.md]
-1 failed, 2 passed, 36 deselected, 1 warning in 2.07s
-rc=1
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-pass.log b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-pass.log
deleted file mode 100644
index ce909d55e..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-pass.log
+++ /dev/null
@@ -1,15 +0,0 @@
-command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_preflight.py tests/swarm/test_swarm_run_inputs.py tests/swarm/test_crash_recovery_e2e.py tests/swarm/test_resume_crash_recovery.py tests/swarm/test_raw_retention.py tests/swarm/test_bundled_lenses.py tests/swarm/test_validate_all_lenses.py tests/swarm/test_per_lens_templates.py
-........................................................................ [ 18%]
-........................................................................ [ 36%]
-..............................ss..ss.................................... [ 54%]
-........................................................................ [ 73%]
-........................................................................ [ 91%]
-.................................                                        [100%]
-=============================== warnings summary ===============================
-tests/ci_support/lanes.py:134
-  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
-    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-389 passed, 4 skipped, 1 warning in 11.07s
-rc=0
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index cb132f5af..927e2e537 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -1740,8 +1740,8 @@ def check_filename_template(job: JobSpec) -> list[PreflightFailure]:
     Uses :func:`worker_file_patterns` for the job's worker count and the lens
     name exactly as the job holds it (an empty one included: that is the value
     the run names its files with), then adds two tests: no two workers share
-    a file (names are compared after they are resolved inside the folder),
-    and no worker's name fits the pattern of another worker.
+    a file, and no worker's name fits the pattern of another worker. Both
+    tests use the names as resume sees them (resolved inside the folder).
     """
     template = job.output.filename_template or CANONICAL_FILENAME_TEMPLATE
     lens_name = job.output.lens_name
@@ -1764,37 +1764,42 @@ def check_filename_template(job: JobSpec) -> list[PreflightFailure]:
             )
         ]
 
+    resolved_root = root.resolve(strict=False)
+
     def record_name(index: int, model_slug: str) -> str:
+        """The worker's record file as resume sees it: the path inside the
+        folder, after ``./`` and ``/../`` parts of the template are resolved."""
         rendered = template.format(lens=lens_name, index=index, model_slug=model_slug)
         base = rendered[:-3] if rendered.endswith(".md") else rendered
-        return f"{base}.meta.json"
+        resolved = confine_path(root / f"{base}.meta.json", root)
+        return resolved.relative_to(resolved_root).as_posix()
 
     try:
         patterns: dict[int, list[re.Pattern[str]]] = {}
         for index, pattern in worker_file_patterns(root, count, lens_name, template):
             patterns.setdefault(index, []).append(pattern)
         plain = [record_name(index, "slot") for index in range(count)]
+        # A ``/../`` part can drop the worker number from two names that
+        # differ as text, so the resolved names are the ones compared.
+        if len(set(plain)) != count:
+            return refuse("gives two workers the same file name")
+        for index in range(count):
+            for other in range(count):
+                if other == index:
+                    continue
+                # A model name that starts with another worker's number is how
+                # one worker's file gets read as that other worker's on resume.
+                # shortcut: the sample is the other worker's two-digit number
+                # and a hyphen, so a model name that starts with one digit and
+                # a hyphen is not sampled; resume still refuses that clash.
+                for name in (plain[index], record_name(index, f"{other:02d}-x")):
+                    if any(pattern.fullmatch(name) for pattern in patterns[other]):
+                        return refuse(
+                            f"lets the file of worker {index} be read as the "
+                            f"file of worker {other}"
+                        )
     except (ValueError, IndexError, KeyError) as exc:
         return refuse(f"cannot name the worker files ({exc})")
-    # Compared as the files the run writes: a ``/../`` part can drop the
-    # worker number from two names that differ as text.
-    if len({confine_path(root / name, root) for name in plain}) != count:
-        return refuse("gives two workers the same file name")
-    for index in range(count):
-        for other in range(count):
-            if other == index:
-                continue
-            # A model name that starts with another worker's number is how one
-            # worker's file gets read as that other worker's on resume.
-            # shortcut: the sample is the other worker's two-digit number and
-            # a hyphen, so a model name that starts with one digit and a
-            # hyphen is not sampled; resume still refuses that clash.
-            for name in (plain[index], record_name(index, f"{other:02d}-x")):
-                if any(pattern.fullmatch(name) for pattern in patterns[other]):
-                    return refuse(
-                        f"lets the file of worker {index} be read as the file "
-                        f"of worker {other}"
-                    )
     return []
 
 
diff --git a/tests/swarm/test_preflight.py b/tests/swarm/test_preflight.py
index 69f34061e..48a91f6da 100644
--- a/tests/swarm/test_preflight.py
+++ b/tests/swarm/test_preflight.py
@@ -511,6 +511,7 @@ def _spec_with_filename(template: str, lens_name: str = "bare-review") -> dict:
         "{lens}-{index:02d}/../{model_slug}.md",  # the names differ, the file is one
         # with a model named "01-x", worker 0 fits the standard pattern of worker 1
         "{lens}-{model_slug}-{index:02d}.md",
+        "./{lens}-{model_slug}-{index:02d}.md",  # the same files, written with ./
     ],
 )
 def test_bad_filename_template_is_refused(

Earlier blocking findings of this start (empty on the first review): 
F3.4 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1793 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/commands.py:2511 anchor="a worker's name fits another worker's pattern, or fits the pattern of the standard template `{lens}-{index:02d}-{model_slug}.md` under another worker number" chk=n,y,n,y family=unnormalized-pattern-match fix=in the pattern test, match the names as resume sees them (`confine_path(root / name, root).relative_to(root.resolve()).as_posix()`), and add `./{lens}-{model_slug}-{index:02d}.md` to the refused-template tests covers="fits the pattern of the standard template under another worker number" first=A1 origin=late: The check matches the raw rendered text, but resume matches the cleaned-up path inside the folder. So `./{lens}-{model_slug}-{index:02d}.md` and `x/../{lens}-{model_slug}-{index:02d}.md` are accepted, while the same template without the prefix is refused and writes the same files. With the `./` form, worker 0 using a model named `01-x` writes `bare-review-01-x-00.*`, and resume reads that file as worker 1's result only, with no "ambiguous" error. I confirmed both by calling the real functions read-only. The check's docstring at line 1738 ("Refuse a file-name template whose worker files resume could not tell apart") is therefore false.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the repair (locations to re-check, not evidence that a criterion is met):
family misplaced-docstring: src/superclaude/cli/swarm/preflight.py lines 135 and 137
family false-shortcut-comment: src/superclaude/cli/swarm/preflight.py, no hit for the old words
family same-file-after-dotdot: tests/swarm/test_preflight.py line 511; the text test len(set(plain)) is back in src/superclaude/cli/swarm/preflight.py near line 1787, now over names that are already resolved
family unnormalized-pattern-match: src/superclaude/cli/swarm/preflight.py lines 1769 to 1775 (record_name) and the pattern test near line 1800; tests/swarm/test_preflight.py line 514; the failing run of the added case is at the end of the failing-run log t3-fail.log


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
