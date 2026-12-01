5a99971d590569c8c0baaf705504f80f27bfa5dd
Review one task for spec compliance.

Task brief: ## Task 11: Write the shadow record `result.json` from `apply`

Depends on: Task 10

Extend `apply` in `scripts/estimate_lookup.py` with `--out <run folder>`, `--agent-run-id <id>`, `--modes <names>` and `--isolation guarded|instruction-only` (default `guarded`; the claim passes `instruction-only` when the guard did not run, design decision DD-3), so that each run writes `<run folder>/result.json` with the fields of design section 7: phase, headline, `Total`, entries, basis, predicted paths, the estimate agent run id, the session mode names injected into the estimate agent (FR-44), `working_time`, `overhead` (the three components apart), `step_ratio`, the allowance state, `projected_hours` and `isolation`. The file is written once per run folder and is never edited; a second `apply` for the same run rewrites the same bytes.

Acceptance criteria:
- T11.AC1: A test shows `result.json` carries the three overhead components separately, `projected_hours` and the allowance state, `isolation: instruction-only` when that flag is given, `isolation: guarded` otherwise, and the session mode names (FR-44).
- T11.AC2: A test shows two `apply` runs for the same inputs give byte-identical `result.json`, and a bad `--isolation` value exits non-zero as a bad invocation.
- T11.AC3: `tests/skills/test_issue_protocol.py` and `test_worker_contract.py` still pass, and `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: 5a99971d590569c8c0baaf705504f80f27bfa5dd
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index 39c607a08..9d704a11c 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -20,8 +20,11 @@ Usage:
     estimate_lookup.py apply --summary <path> --run <id> --validated <file>
             --classified <file> --table <path> --constants <path>
             --repo <owner/repo> --root <repo root> [--phase-override <n>]
+            [--out <run folder>] [--agent-run-id <id>] [--modes <names>]
+            [--isolation guarded|instruction-only]
         Look the class up in the reference table and write the estimate block of
-        the summary file; print one JSON line (see ``apply`` below).
+        the summary file; with ``--out`` also write the shadow record
+        ``<run folder>/result.json``; print one JSON line (see ``apply`` below).
 
 Input grammar (every other line, such as a heading or prose, is ignored):
     - <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>
@@ -96,9 +99,30 @@ Rules:
 ``apply`` (design sections 3.5 and 4; requirements FR-15, FR-16, FR-19 to FR-26,
 FR-33, FR-65 to FR-68). ``--validated`` and ``--classified`` are files that hold
 the JSON the two earlier subcommands printed. ``--run`` is the run id; it is
-accepted for the shadow record of a later task and ``apply`` does not use it.
-``--phase-override`` (1, 2 or 3) replaces the ``phase`` of the constants block
-and exists for tests. The summary file is the only file written.
+stored in the shadow record. ``--phase-override`` (1, 2 or 3) replaces the
+``phase`` of the constants block and exists for tests. The summary file is the
+only file written, and ``result.json`` when ``--out`` is given.
+
+    Shadow record (design section 7, FR-44, DD-3). With ``--out <run folder>``
+    (the folder is created if needed) ``apply`` writes ``<run folder>/result.json``
+    in every case, a failure or a refusal included: sorted keys, 2-space indent,
+    a trailing newline. Fields: ``run``, ``phase``, ``headline`` (``source`` as in
+    the result, plus the ``type``, ``complexity`` and ``effort_estimate`` lines as
+    the summary holds them after ``apply``, null for a line it lacks), ``total``
+    (the Total of the validated breakdown, null when it is unusable),
+    ``entries`` (of the classified result), ``basis``, ``predicted_paths`` (the
+    sorted union of the paths of the validated pieces), ``agent_run_id``
+    (``--agent-run-id``, default empty), ``modes`` (the session mode names
+    injected into the estimate agent, from the comma list of ``--modes``, default
+    an empty list), ``working_time``, ``overhead`` (the three components apart),
+    ``step_ratio``, ``allowance_state``, ``projected_hours``, ``thin``, ``level``,
+    ``class_key``, ``check``, ``isolation`` and ``status``. ``--isolation`` is
+    ``guarded`` (default) or ``instruction-only`` (the guard hook did not run, so
+    the run is excluded from the primary evaluation); any other value is a bad
+    invocation (exit 2). The record is written once per run folder and never
+    edited or appended to: the same inputs rewrite the same bytes. It holds the
+    summary text and paths of the claim only, no table figure beyond the result.
+    A record that cannot be written adds ``record_error`` to the printed result.
 
     Table. The bytes of ``--table`` are read once, through the module-level
     ``read_table_bytes``, and every check and figure comes from those bytes
@@ -652,6 +676,23 @@ _EFFORT_LINE = re.compile(r"^- Effort estimate:.*$", re.MULTILINE)
 _COMPLEXITY_LINE = re.compile(r"^- Complexity:.*$", re.MULTILINE)
 _TYPE_LINE = re.compile(r"^- Type:[ \t]*(?P<value>.*?)[ \t]*$", re.MULTILINE)
 _TYPE_VALUE = re.compile(r"^[A-Za-z][A-Za-z -]*$")
+_TYPE_FULL_LINE = re.compile(r"^- Type:.*$", re.MULTILINE)
+# The shadow record (design section 7): ``result.json`` of a run folder.
+RECORD_NAME = "result.json"
+ISOLATIONS = ("guarded", "instruction-only")
+RECORD_RESULT_KEYS = (
+    "basis",
+    "working_time",
+    "overhead",
+    "step_ratio",
+    "allowance_state",
+    "projected_hours",
+    "thin",
+    "level",
+    "class_key",
+    "check",
+    "status",
+)
 _SIX_PLACES = decimal.Decimal("0.000001")
 _TWO_PLACES = decimal.Decimal("0.01")
 
@@ -1413,10 +1454,10 @@ def _headline(
     return text, headline
 
 
-def apply_estimate(
+def _apply(
     summary: str,
-    validated: str,
-    classified: str,
+    validated_data: object,
+    classified_data: object,
     table_path: str,
     constants: str,
     repo: str,
@@ -1440,8 +1481,8 @@ def apply_estimate(
 
     outcome = _outcome(status="ok", phase=phase)
     outcome["headline"] = {"source": "unchanged", "hours": None, "complexity": None}
-    pieces, total, cause = _usable_breakdown(_read_json(validated)[0])
-    usable, word, hint = _usable_word(_read_json(classified)[0])
+    pieces, total, cause = _usable_breakdown(validated_data)
+    usable, word, hint = _usable_word(classified_data)
     if pieces is None or total is None or not usable:
         cause = cause or "the classified result is unusable"
         outcome["basis"] = f"estimate job: {cause}"
@@ -1483,6 +1524,128 @@ def _finish(path: str, text: str, block: str, outcome: dict) -> dict:
     return outcome
 
 
+def _headline_lines(summary: str) -> dict:
+    """The Type, Complexity and Effort estimate lines as the summary now holds them."""
+    try:
+        text = Path(summary).read_bytes().decode("utf-8")
+    except (OSError, UnicodeDecodeError):
+        text = ""
+    lines = {}
+    for key, pattern in (
+        ("type", _TYPE_FULL_LINE),
+        ("complexity", _COMPLEXITY_LINE),
+        ("effort_estimate", _EFFORT_LINE),
+    ):
+        found = pattern.search(text)
+        lines[key] = found.group(0).rstrip() if found else None
+    return lines
+
+
+def build_record(
+    result: dict,
+    phase: int,
+    validated_data: object,
+    classified_data: object,
+    summary: str,
+    run: str,
+    agent_run_id: str,
+    modes: list[str],
+    isolation: str,
+) -> dict:
+    """The shadow record of one run (design section 7): the fields of ``result.json``."""
+    pieces, total, _cause = _usable_breakdown(validated_data)
+    entries = (
+        classified_data.get("entries") if isinstance(classified_data, dict) else None
+    )
+    shown = result.get("headline")
+    source = shown.get("source") if isinstance(shown, dict) else "unchanged"
+    record = {key: result.get(key) for key in RECORD_RESULT_KEYS}
+    record.update(
+        run=run,
+        phase=phase,
+        headline={"source": source, **_headline_lines(summary)},
+        total=None if total is None else format_decimal(total),
+        entries=[e for e in entries if isinstance(e, str)]
+        if isinstance(entries, list)
+        else [],
+        predicted_paths=sorted({p for piece in pieces or [] for p in piece["paths"]}),
+        agent_run_id=agent_run_id,
+        modes=list(modes),
+        isolation=isolation,
+    )
+    return record
+
+
+def write_record(out: str, record: dict) -> str | None:
+    """Write ``<out>/result.json`` (sorted keys, 2-space indent, trailing newline).
+
+    The same inputs give the same bytes, so a second run rewrites the same file.
+    Returns None, or the cause when the file cannot be written.
+    """
+    data = json.dumps(record, sort_keys=True, indent=2) + "\n"
+    folder = Path(out)
+    scratch = folder / (RECORD_NAME + ".tmp")
+    try:
+        folder.mkdir(parents=True, exist_ok=True)
+        scratch.write_bytes(data.encode("utf-8"))
+        scratch.replace(folder / RECORD_NAME)
+    except OSError as exc:
+        return f"cannot write the record {folder / RECORD_NAME}: {exc}"
+    return None
+
+
+def apply_estimate(
+    summary: str,
+    validated: str,
+    classified: str,
+    table_path: str,
+    constants: str,
+    repo: str,
+    root: str,
+    phase_override: int | None = None,
+    out: str | None = None,
+    run: str = "",
+    agent_run_id: str = "",
+    modes: tuple[str, ...] | list[str] = (),
+    isolation: str = "guarded",
+) -> dict:
+    """Write the estimate block of ``summary``; with ``out`` also the shadow record.
+
+    Returns the result of ``_apply``. A record that cannot be written adds the key
+    ``record_error`` and changes nothing else.
+    """
+    validated_data = _read_json(validated)[0]
+    classified_data = _read_json(classified)[0]
+    result = _apply(
+        summary,
+        validated_data,
+        classified_data,
+        table_path,
+        constants,
+        repo,
+        root,
+        phase_override,
+    )
+    if out is None:
+        return result
+    phase = result.get("phase")
+    if phase is None:  # a refusal prints no phase
+        phase = _phase(load_constants(constants)[1], phase_override)
+    record = build_record(
+        result,
+        phase,
+        validated_data,
+        classified_data,
+        summary,
+        run,
+        agent_run_id,
+        list(modes),
+        isolation,
+    )
+    problem = write_record(out, record)
+    return result if problem is None else dict(result, record_error=problem)
+
+
 def cmd_apply(args: argparse.Namespace) -> int:
     result = apply_estimate(
         args.summary,
@@ -1493,6 +1656,11 @@ def cmd_apply(args: argparse.Namespace) -> int:
         args.repo,
         args.root,
         args.phase_override,
+        out=args.out,
+        run=args.run,
+        agent_run_id=args.agent_run_id,
+        modes=[m.strip() for m in args.modes.split(",") if m.strip()],
+        isolation=args.isolation,
     )
     print(json.dumps(result))
     return 0
@@ -1545,6 +1713,10 @@ def build_parser() -> argparse.ArgumentParser:
     apply.add_argument("--repo", required=True, metavar="OWNER/REPO")
     apply.add_argument("--root", required=True, metavar="REPO_ROOT")
     apply.add_argument("--phase-override", type=int, choices=(1, 2, 3), default=None)
+    apply.add_argument("--out", default=None, metavar="RUN_FOLDER")
+    apply.add_argument("--agent-run-id", default="", metavar="ID")
+    apply.add_argument("--modes", default="", metavar="NAMES")
+    apply.add_argument("--isolation", choices=ISOLATIONS, default="guarded")
     apply.set_defaults(func=cmd_apply)
     return parser
 
diff --git a/tests/skills/test_issue_estimate_record.py b/tests/skills/test_issue_estimate_record.py
new file mode 100644
index 000000000..9d5c636b5
--- /dev/null
+++ b/tests/skills/test_issue_estimate_record.py
@@ -0,0 +1,431 @@
+"""Behavior tests for the shadow record ``result.json`` written by ``apply``.
+
+Enforcement type: EXECUTABLE (script behavior). The fixtures (table, registry,
+constants file, summary) are the helpers of ``test_issue_estimate_apply.py``, built
+in ``tmp_path`` with correct hashes, so the tests do not depend on the untracked
+``.dev/estimation/`` folder; one test runs ``apply`` against the shipped table and
+skips when the real registry is absent.
+"""
+
+import json
+
+import pytest
+
+from tests.skills.test_issue_estimate_apply import (
+    _REAL_REGISTRY,
+    _REPO_ROOT,
+    _SHIPPED_CONSTANTS,
+    _SHIPPED_TABLE,
+    OWNERS,
+    REPO,
+    SHARES,
+    SUMMARY,
+    _cli_args,
+    _run,
+    _write_env,
+    el,
+)
+
+RECORD_KEYS = {
+    "run",
+    "phase",
+    "headline",
+    "total",
+    "entries",
+    "basis",
+    "predicted_paths",
+    "agent_run_id",
+    "modes",
+    "working_time",
+    "overhead",
+    "step_ratio",
+    "allowance_state",
+    "projected_hours",
+    "thin",
+    "level",
+    "class_key",
+    "check",
+    "isolation",
+    "status",
+}
+SET_OWNERS = OWNERS | {"allowance_form": "share_per_component", "allowance": SHARES}
+
+
+def _apply(env, out, phase=None, repo=REPO, **kw):
+    return el.apply_estimate(
+        str(env.summary),
+        str(env.validated),
+        str(env.classified),
+        str(env.table),
+        str(env.constants),
+        repo,
+        str(env.root),
+        phase,
+        out=str(out),
+        **kw,
+    )
+
+
+def _record(out):
+    return json.loads((out / "result.json").read_text(encoding="utf-8"))
+
+
+def _with_pieces(env, text):
+    env.validated.write_text(json.dumps(el.parse_breakdown(text)))
+
+
+# --- the fields -------------------------------------------------------------------
+
+
+def test_the_record_holds_exactly_the_fields_of_the_design(tmp_path):
+    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
+    out = tmp_path / "run"
+    _apply(env, out, run="run-7")
+    assert set(_record(out)) == RECORD_KEYS
+
+
+def test_the_record_keeps_the_three_overhead_components_apart(tmp_path):
+    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
+    out = tmp_path / "run"
+    result = _apply(env, out)
+    record = _record(out)
+    assert set(record["overhead"]) == {"human_wait", "interruption", "downtime"}
+    assert record["overhead"]["human_wait"]["hours"] == {"p50": 1, "n": 5}
+    assert record["overhead"]["interruption"]["hours"] == {"p50": 2, "n": 5}
+    assert record["overhead"]["downtime"]["hours"] == {"p50": 3, "n": 5}
+    assert record["overhead"] == result["overhead"]
+    assert record["overhead"]["downtime"]["share"] == {"p50": 0.3, "n": 5}
+
+
+def test_the_record_carries_the_projection_the_allowance_state_and_the_figures(
+    tmp_path,
+):
+    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
+    out = tmp_path / "run"
+    result = _apply(env, out)
+    record = _record(out)
+    assert record["projected_hours"] == pytest.approx(11.25)
+    assert record["allowance_state"]["state"] == "set"
+    assert record["allowance_state"]["form"] == "share_per_component"
+    assert record["allowance_state"]["added_hours"] == {
+        "human_wait": 3,
+        "interruption": 1.5,
+        "downtime": 0.75,
+    }
+    assert record["working_time"]["active_hours"] == {
+        "p50": 6,
+        "n": 5,
+        "idle_s": 900,
+    }
+    assert record["working_time"]["elapsed_hours"]["clock_end"] == "merge"
+    assert record["step_ratio"]["ratio"] == 3.0
+    assert record["thin"] is False and record["level"] == "exact"
+    assert record["class_key"] == {"issue_type": "Bug", "complexity": "complex"}
+    assert record["status"] == "ok" and record["basis"] == result["basis"]
+    assert record["check"] is None
+
+
+def test_allowance_not_set_is_recorded_as_the_active_p50(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    _apply(env, out)
+    record = _record(out)
+    assert record["projected_hours"] == 6
+    assert record["allowance_state"]["state"] == "not set"
+    assert record["allowance_state"]["added_hours"] is None
+    assert record["basis"].endswith("allowance not set")
+
+
+def test_isolation_is_guarded_by_default(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    _apply(env, out)
+    assert _record(out)["isolation"] == "guarded"
+
+
+def test_isolation_instruction_only_is_recorded_when_given(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    _apply(env, out, isolation="instruction-only")
+    assert _record(out)["isolation"] == "instruction-only"
+
+
+def test_run_agent_run_id_and_session_mode_names_are_recorded(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    _apply(env, out, run="run-7", agent_run_id="agent-9", modes=["pragmatic", "pony"])
+    record = _record(out)
+    assert record["run"] == "run-7"
+    assert record["agent_run_id"] == "agent-9"
+    assert record["modes"] == ["pragmatic", "pony"]
+
+
+def test_run_agent_run_id_and_modes_default_to_empty(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    _apply(env, out)
+    record = _record(out)
+    assert record["run"] == "" and record["agent_run_id"] == ""
+    assert record["modes"] == []
+
+
+def test_total_entries_and_the_sorted_union_of_the_predicted_paths(tmp_path):
+    env = _write_env(tmp_path / "env")
+    _with_pieces(
+        env,
+        "- a | code | 1.5 hours | src/z.py, src/a.py | one\n"
+        "- b | test | 2.5 hours | src/a.py, tests/t.py | two\n"
+        "- c | docs | 1 hours |  | three\n"
+        "- Total: 5 hours\n",
+    )
+    out = tmp_path / "run"
+    _apply(env, out)
+    record = _record(out)
+    assert record["total"] == "5"
+    assert record["predicted_paths"] == ["src/a.py", "src/z.py", "tests/t.py"]
+    assert record["entries"] == ["a", "b"]
+
+
+def test_headline_in_phase_1_is_unchanged_and_shows_the_lines_as_they_stand(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    _apply(env, out)
+    assert _record(out)["headline"] == {
+        "source": "unchanged",
+        "type": "- Type: bug",
+        "complexity": "- Complexity: medium (rubric: `refs/claim.md`)",
+        "effort_estimate": "- Effort estimate: 6 hours",
+    }
+    assert _record(out)["phase"] == 1
+
+
+def test_headline_in_phase_2_shows_the_lines_as_written(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    _apply(env, out, phase=2)
+    record = _record(out)
+    assert record["phase"] == 2
+    assert record["headline"] == {
+        "source": "total",
+        "type": "- Type: bug",
+        "complexity": "- Complexity: complex",
+        "effort_estimate": "- Effort estimate: 7 hours",
+    }
+
+
+def test_a_summary_without_headline_lines_records_null_lines(tmp_path):
+    env = _write_env(tmp_path / "env", summary="# Summary\n\nText.\n")
+    out = tmp_path / "run"
+    _apply(env, out)
+    assert _record(out)["headline"] == {
+        "source": "unchanged",
+        "type": None,
+        "complexity": None,
+        "effort_estimate": None,
+    }
+
+
+# --- a deterministic file written once --------------------------------------------
+
+
+def test_two_runs_for_the_same_inputs_write_byte_identical_records(tmp_path):
+    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
+    out = tmp_path / "run"
+    first_result = _apply(env, out, run="r", agent_run_id="a", modes=["x"])
+    first = (out / "result.json").read_bytes()
+    second_result = _apply(env, out, run="r", agent_run_id="a", modes=["x"])
+    assert (out / "result.json").read_bytes() == first
+    assert first_result == second_result
+    assert sorted(p.name for p in out.iterdir()) == ["result.json"]
+
+
+def test_the_record_is_sorted_two_space_json_with_a_trailing_newline(tmp_path):
+    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
+    out = tmp_path / "run"
+    _apply(env, out)
+    text = (out / "result.json").read_text(encoding="utf-8")
+    assert text.endswith("}\n") and not text.endswith("\n\n")
+    assert text == json.dumps(json.loads(text), sort_keys=True, indent=2) + "\n"
+    assert text.startswith('{\n  "agent_run_id"')
+
+
+def test_the_run_folder_is_created_when_it_is_missing(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "a" / "b" / "run"
+    _apply(env, out)
+    assert (out / "result.json").is_file()
+
+
+def test_no_record_is_written_without_out(tmp_path):
+    env = _write_env(tmp_path / "env")
+    before = {p for p in tmp_path.rglob("*")}
+    result = el.apply_estimate(
+        str(env.summary),
+        str(env.validated),
+        str(env.classified),
+        str(env.table),
+        str(env.constants),
+        REPO,
+        str(env.root),
+    )
+    assert "record_error" not in result
+    assert not list(tmp_path.rglob("result.json"))
+    assert {p for p in tmp_path.rglob("*")} == before
+
+
+def test_a_record_that_cannot_be_written_is_a_result_not_a_crash(tmp_path):
+    env = _write_env(tmp_path / "env")
+    blocker = tmp_path / "blocker"
+    blocker.write_text("a file, not a folder\n")
+    result = _apply(env, blocker / "run")
+    assert "cannot write the record" in result["record_error"]
+    assert result["status"] == "ok"
+    assert el.BEGIN_MARKER in env.summary.read_text()
+
+
+# --- failures still write the record ----------------------------------------------
+
+
+def test_a_missing_table_still_writes_the_record_with_the_failure_basis(tmp_path):
+    env = _write_env(tmp_path / "env")
+    env.table.unlink()
+    out = tmp_path / "run"
+    result = _apply(env, out, isolation="instruction-only")
+    record = _record(out)
+    assert record["basis"] == "no table: missing" == result["basis"]
+    assert record["status"] == "ok" and record["thin"] is None
+    assert record["working_time"] is None and record["projected_hours"] is None
+    assert record["total"] == "7" and record["isolation"] == "instruction-only"
+
+
+def test_an_unusable_validated_file_still_writes_the_record(tmp_path):
+    env = _write_env(tmp_path / "env")
+    env.validated.write_text("not json")
+    out = tmp_path / "run"
+    result = _apply(env, out)
+    record = _record(out)
+    assert (
+        record["basis"].startswith("estimate job: ")
+        and record["basis"] == (result["basis"])
+    )
+    assert record["total"] is None and record["predicted_paths"] == []
+    assert record["status"] == "ok"
+    assert set(record) == RECORD_KEYS
+
+
+def test_an_unusable_classified_file_still_writes_the_record(tmp_path):
+    env = _write_env(tmp_path / "env")
+    env.classified.write_text('{"word": "weird"}')
+    out = tmp_path / "run"
+    _apply(env, out)
+    record = _record(out)
+    assert record["basis"].startswith("estimate job: ")
+    assert record["entries"] == [] and record["total"] == "7"
+
+
+def test_a_refused_summary_still_writes_the_record_with_the_status(tmp_path):
+    env = _write_env(
+        tmp_path / "env", summary=SUMMARY + "\n- Effort estimate: 1 hours\n"
+    )
+    out = tmp_path / "run"
+    result = _apply(env, out)
+    record = _record(out)
+    assert result["status"] == record["status"] == "refused"
+    assert record["basis"] is None and record["phase"] == 1
+    assert record["headline"]["source"] == "unchanged"
+    assert set(record) == RECORD_KEYS
+
+
+def test_an_unreadable_summary_still_writes_the_record_with_the_status(tmp_path):
+    env = _write_env(tmp_path / "env")
+    env.summary.unlink()
+    out = tmp_path / "run"
+    _apply(env, out)
+    record = _record(out)
+    assert record["status"] == "failed"
+    assert record["basis"] == "no table: summary unreadable"
+    assert record["headline"]["type"] is None
+
+
+# --- the command line -------------------------------------------------------------
+
+
+def test_cli_writes_the_record_with_the_flags(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    done = _run(
+        tmp_path,
+        *_cli_args(
+            env,
+            "--out", str(out),
+            "--agent-run-id", "agent-3",
+            "--modes", "pragmatic, ponytail,",
+            "--isolation", "instruction-only",
+        ),
+    )  # fmt: skip
+    assert done.returncode == 0, done.stderr
+    assert len(done.stdout.strip().splitlines()) == 1
+    record = _record(out)
+    assert record["run"] == "run-1" and record["agent_run_id"] == "agent-3"
+    assert record["modes"] == ["pragmatic", "ponytail"]
+    assert record["isolation"] == "instruction-only"
+
+
+def test_cli_defaults_are_guarded_with_no_modes_and_no_agent_run_id(tmp_path):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    done = _run(tmp_path, *_cli_args(env, "--out", str(out)))
+    assert done.returncode == 0, done.stderr
+    record = _record(out)
+    assert record["isolation"] == "guarded"
+    assert record["modes"] == [] and record["agent_run_id"] == ""
+
+
+def test_cli_two_runs_give_byte_identical_records(tmp_path):
+    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
+    out = tmp_path / "run"
+    args = _cli_args(env, "--out", str(out), "--modes", "a,b")
+    assert _run(tmp_path, *args).returncode == 0
+    first = (out / "result.json").read_bytes()
+    assert _run(tmp_path, *args).returncode == 0
+    assert (out / "result.json").read_bytes() == first
+
+
+@pytest.mark.parametrize("bad", ["", "guard", "Guarded", "none", "instruction_only"])
+def test_cli_a_bad_isolation_value_exits_nonzero_and_writes_nothing(tmp_path, bad):
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    before = env.summary.read_text()
+    done = _run(tmp_path, *_cli_args(env, "--out", str(out), "--isolation", bad))
+    assert done.returncode == 2
+    assert not out.exists()
+    assert env.summary.read_text() == before
+
+
+def test_cli_without_out_prints_the_same_keys_and_writes_no_record(tmp_path):
+    env = _write_env(tmp_path / "env")
+    done = _run(tmp_path, *_cli_args(env, "--isolation", "instruction-only"))
+    assert done.returncode == 0
+    assert "record_error" not in json.loads(done.stdout)
+    assert not list(tmp_path.rglob("result.json"))
+
+
+def test_cli_record_against_the_shipped_files_when_the_real_registry_exists(tmp_path):
+    if not _REAL_REGISTRY.is_file():
+        pytest.skip("the real registry .dev/estimation is absent")
+    env = _write_env(tmp_path / "env")
+    out = tmp_path / "run"
+    args = _cli_args(env, "--out", str(out))
+    for flag, value in (
+        ("--table", str(_SHIPPED_TABLE)),
+        ("--constants", str(_SHIPPED_CONSTANTS)),
+        ("--repo", "IronbellyOrg/IronClaude"),
+        ("--root", str(_REPO_ROOT)),
+    ):
+        args[args.index(flag) + 1] = value
+    assert _run(tmp_path, *args).returncode == 0
+    record = _record(out)
+    assert record["thin"] is True and record["projected_hours"] is None
+    assert record["working_time"] is None and record["overhead"] is None
+    assert "owner values not set: floor, primary_idle_s, clock_end" in record["basis"]
+    assert record["isolation"] == "guarded" and record["phase"] == 1

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t11-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.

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
