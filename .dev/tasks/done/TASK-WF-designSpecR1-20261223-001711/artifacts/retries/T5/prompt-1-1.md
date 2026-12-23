a36e6d76f365da2d629ce2ffcf591fd691692df6
Review one task for spec compliance.

Task brief: 
## Task 5: Implement the size fit, strict validation and tolerant consumer

Depends on: Task 4

In `src/superclaude/contracts/progress.py` add `fit_budget(doc, rest_bytes, limit)`, `validate_document(doc)` and `parse_consumer(raw)` with the frozen dataclass `ConsumedProgress`, as in sections 3.1 and 4.6 of `./source.md`. `fit_budget` is step 1 of the size fit: it drops worktree rows from the end of the display order until `rest_bytes` plus the serialized document is under `limit`, counts the dropped rows in `omittedWorktrees`, removes their tasks from the sums, sets coverage `partial`, recomputes `revision` over the fitted document by the rule of Task 4 (R2:F14), never truncates JSON text, and returns the fitted document together with `still_over_by` (the bytes by which `rest_bytes` plus the document still exceeds `limit` after every row that may be dropped is dropped; 0 when it fits), so that Task 9 can run step 2 on the sweep section. `validate_document` is strict (it applies the schema file from Task 1 with the `jsonschema` package, imported inside the function body); it is the one function of the module that reads a file, it is never called on the producer path (`build_document`, `to_json`), and it serves tests and consumers that want strict validation. `parse_consumer` is tolerant: it never raises, validates only the fields it knows, shows an unknown enum value as raw text, and `ConsumedProgress` keeps, besides the known fields, a sanitized copy of the whole document with its unknown fields, bounded in depth and size (D-003), and rejects an unknown major `schemaVersion` for progress only.

Covers: REQ-1099006

Acceptance criteria:
- T5.AC1: A synthetic progress document of 100 worktree rows, each row holding 4 package facts, fitted against a `rest_bytes` of 1.7 MB and the 1.75 MiB budget, loses rows from the end of the display order: `omittedWorktrees` equals the number of dropped rows, coverage is `partial`, the kept rows keep their order, and `still_over_by` is 0. A second fixture whose `rest_bytes` alone exceeds the budget drops every row and returns a positive `still_over_by`. The fitted document and the same document before the cut carry different `revision` values (R2:F14).
- T5.AC2: `parse_consumer` on a document with an unknown extra field and an unknown enum value returns the known fields, keeps the unknown enum value as text and keeps the unknown field in the sanitized copy of the document (D-003); on `schemaVersion` 2 it returns an unsupported-version result; on a non-object it returns an invalid result; none of the three raises.
- T5.AC3: `make lint-architecture` passes, and an AST test in `tests/test_progress.py` asserts that the four progress constants `PROGRESS_SCHEMA_VERSION`, `LEDGER_BOUND_BYTES`, `STAGE_FILE_BOUND_BYTES` and `SWEEP_FILE_BUDGET_BYTES` are assigned in `src/superclaude/contracts/progress.py` only and are imported, not redefined, by `cli/sweep` and `cli/observe` (other modules keep their own `SCHEMA_VERSION`, for example `src/superclaude/cli/observe/export.py`; D-006); the lint run alone cannot see a second definition, so the test carries that claim.
- T5.AC4: Callers and dependents: `src/superclaude/contracts/__init__.py` is unchanged and still the source of truth for its own constants.
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: a36e6d76f365da2d629ce2ffcf591fd691692df6
Diff against the start snapshot: 
diff --git a/src/superclaude/contracts/progress.py b/src/superclaude/contracts/progress.py
index 2ad9bc428..b97f2cebe 100644
--- a/src/superclaude/contracts/progress.py
+++ b/src/superclaude/contracts/progress.py
@@ -17,6 +17,7 @@ import hashlib
 import json
 import re
 from dataclasses import dataclass
+from pathlib import Path
 
 # The only place the integer is defined. Named so that it does not clash with the
 # ``SCHEMA_VERSION`` that other modules assign.
@@ -708,3 +709,339 @@ def build_document(
     }
     doc["revision"] = document_revision(doc)
     return doc
+
+
+# --------------------------------------------------------------------------- size fit, validate, consume
+
+
+def _serialized_len(value: object) -> int:
+    """Bytes of ``value`` as the sweep file writes it (``json.dumps`` with its defaults)."""
+    return len(json.dumps(value).encode("utf-8"))
+
+
+def _task_sums(rows: list[dict]) -> dict[str, int]:
+    """Project task sums over eligible known packages of active rows, each package once."""
+    totals = {"total": 0, "complete": 0, "open": 0, "blocked": 0, "ruled": 0}
+    seen: set[str] = set()
+    for row in rows:
+        if row.get("active") is not True:
+            continue
+        for p in row.get("packages", ()):
+            tasks = p.get("tasks")
+            if p.get("state") != "ok" or tasks is None or p["packageKey"] in seen:
+                continue
+            seen.add(p["packageKey"])
+            for name in totals:
+                totals[name] += tasks[name]
+    return totals
+
+
+def fit_budget(doc: dict, rest_bytes: int, limit: int) -> tuple[dict, int]:
+    """Step 1 of the size fit: drop worktree rows from the end of the display order until
+    ``rest_bytes`` plus the serialized document fits ``limit``; return ``(fitted, still_over_by)``.
+
+    ``rest_bytes`` is the byte length of the rest of the scan as the file writes it (it should
+    include the ``"progress": `` key). Dropped rows are counted in ``omittedWorktrees`` and
+    their tasks leave the project sums; the worktree counts are not decremented. Coverage
+    becomes ``partial`` and ``revision`` is recomputed over the fitted document. JSON text is
+    never truncated. ``still_over_by`` is the number of bytes by which ``rest_bytes`` plus the
+    result still exceeds ``limit`` after every row that may be dropped is dropped (0 when it
+    fits); the caller runs step 2 on the sweep section when it is above 0.
+    """
+    if rest_bytes + _serialized_len(doc) <= limit:
+        return doc, 0
+    rows = list(doc["worktrees"])
+
+    def build(keep: int) -> dict:
+        kept = rows[:keep]
+        fitted = {**doc, "worktrees": kept}
+        project = dict(doc["project"])
+        project["omittedWorktrees"] = doc["project"]["omittedWorktrees"] + (
+            len(rows) - keep
+        )
+        project["tasks"] = _task_sums(kept)
+        fitted["project"] = project
+        fitted["coverage"] = "partial"
+        fitted["revision"] = document_revision(fitted)
+        return fitted
+
+    sizes = [_serialized_len(r) + 2 for r in rows]  # the row and its ", " separator
+    budget = limit - rest_bytes - _serialized_len(build(0))
+    used = 0
+    keep = 0
+    for size in sizes:  # the longest prefix that fits, by arithmetic
+        if used + size > budget:
+            break
+        used += size
+        keep += 1
+    fitted = build(keep)
+    while (
+        keep > 0 and rest_bytes + _serialized_len(fitted) > limit
+    ):  # digits may have grown
+        keep -= 1
+        fitted = build(keep)
+    return fitted, max(0, rest_bytes + _serialized_len(fitted) - limit)
+
+
+def validate_document(doc: object) -> list[str]:
+    """Strict validation against ``progress.schema.json``; the messages found, empty when valid.
+
+    The one function of this module that reads a file and imports ``jsonschema``; it serves
+    tests and consumers that want strictness and is never called on the producer path.
+    """
+    try:
+        from jsonschema import Draft7Validator
+    except ImportError:
+        return ["jsonschema is not installed"]
+    schema_path = Path(__file__).resolve().with_name("progress.schema.json")
+    try:
+        schema = json.loads(schema_path.read_text(encoding="utf-8"))
+    except (OSError, ValueError) as exc:
+        return [f"schema file unreadable: {type(exc).__name__}"]
+    return sorted(e.message for e in Draft7Validator(schema).iter_errors(doc))
+
+
+@dataclass(frozen=True)
+class ConsumedPackage:
+    package_key: str | None
+    phase: str | None
+    state: str | None
+    reason: str | None
+    tasks: TaskCounts | None
+    stage_index: int | None
+    spec: tuple[int, int] | None
+
+
+@dataclass(frozen=True)
+class ConsumedWorktree:
+    worktree_key: str | None
+    label: str | None
+    active: bool | None
+    stage_word: str | None
+    stage_index: int | None
+    basis: str | None
+    retries: int | None
+    last_change_at: str | None
+    reason: str | None
+    steps: tuple[tuple[str, str], ...]
+    packages: tuple[ConsumedPackage, ...]
+
+
+@dataclass(frozen=True)
+class ConsumedProject:
+    active: int | None
+    unknown: int | None
+    omitted: int | None
+    finished_or_idle: int | None
+    tasks: TaskCounts | None
+    stage_counts: tuple[tuple[str, int], ...]
+
+
+@dataclass(frozen=True)
+class ConsumedProgress:
+    """What a consumer keeps of a progress document: the fields it knows, unknown enum values
+    as raw text, and a sanitized, depth- and size-bounded copy of the whole document
+    (``document``, unknown fields included; None when the bounds were exceeded)."""
+
+    state: str  # ok | absent | invalid | unsupported-version
+    schema_version: int | None = None
+    project_key: str | None = None
+    revision: str | None = None
+    generated_at: str | None = None
+    observed_at: str | None = None
+    coverage: str | None = None
+    project: ConsumedProject | None = None
+    worktrees: tuple[ConsumedWorktree, ...] = ()
+    document: dict | None = None
+
+
+_COPY_MAX_DEPTH = 8
+_COPY_MAX_NODES = 200_000
+
+
+def _bounded_copy(value: object, clean) -> object:
+    """Deep copy with every string passed through ``clean``; raises ``ValueError`` over the
+    depth or node bound."""
+    nodes = 0
+
+    def walk(v: object, depth: int) -> object:
+        nonlocal nodes
+        nodes += 1
+        if depth > _COPY_MAX_DEPTH or nodes > _COPY_MAX_NODES:
+            raise ValueError("copy bound exceeded")
+        if isinstance(v, str):
+            return clean(v)
+        if isinstance(v, dict):
+            return {clean(str(k)): walk(x, depth + 1) for k, x in v.items()}
+        if isinstance(v, list):
+            return [walk(x, depth + 1) for x in v]
+        if v is None or isinstance(v, (bool, int, float)):
+            return v
+        return clean(str(v))
+
+    return walk(value, 0)
+
+
+def _int(v: object) -> int | None:
+    return v if isinstance(v, int) and not isinstance(v, bool) else None
+
+
+def _text(v: object, clean) -> str | None:
+    return clean(v) if isinstance(v, str) else None
+
+
+def _task_counts(v: object) -> TaskCounts | None:
+    if not isinstance(v, dict):
+        return None
+    got = {
+        k: _int(v.get(k))
+        for k in (
+            "total",
+            "complete",
+            "open",
+            "blocked",
+            "ruled",
+            "retrying",
+            "unstarted",
+        )
+    }
+    if any(got[k] is None for k in ("total", "complete", "open", "blocked", "ruled")):
+        return None
+    return TaskCounts(
+        total=got["total"],
+        complete=got["complete"],
+        open=got["open"],
+        blocked=got["blocked"],
+        ruled=got["ruled"],
+        retrying=got["retrying"] or 0,
+        unstarted=got["unstarted"] or 0,
+    )
+
+
+def _consume_package(p: object, clean) -> ConsumedPackage | None:
+    if not isinstance(p, dict):
+        return None
+    stage = p.get("stage") if isinstance(p.get("stage"), dict) else {}
+    spec = p.get("spec")
+    spec_pair = None
+    if (
+        isinstance(spec, dict)
+        and _int(spec.get("completed")) is not None
+        and _int(spec.get("total")) is not None
+    ):
+        spec_pair = (spec["completed"], spec["total"])
+    return ConsumedPackage(
+        package_key=_text(p.get("packageKey"), clean),
+        phase=_text(p.get("phase"), clean),
+        state=_text(p.get("state"), clean),
+        reason=_text(p.get("reason"), clean),
+        tasks=_task_counts(p.get("tasks")),
+        stage_index=_int(stage.get("index")),
+        spec=spec_pair,
+    )
+
+
+def _consume_worktree(w: object, clean) -> ConsumedWorktree | None:
+    if not isinstance(w, dict):
+        return None
+    stage = w.get("stage") if isinstance(w.get("stage"), dict) else {}
+    signals = w.get("signals") if isinstance(w.get("signals"), dict) else {}
+    steps = []
+    for s in w.get("steps") if isinstance(w.get("steps"), list) else ():
+        if (
+            isinstance(s, dict)
+            and isinstance(s.get("name"), str)
+            and isinstance(s.get("state"), str)
+        ):
+            steps.append((clean(s["name"]), clean(s["state"])))
+    packages = [
+        c
+        for c in (
+            _consume_package(p, clean)
+            for p in (w.get("packages") if isinstance(w.get("packages"), list) else ())
+        )
+        if c is not None
+    ]
+    return ConsumedWorktree(
+        worktree_key=_text(w.get("worktreeKey"), clean),
+        label=_text(w.get("label"), clean),
+        active=w.get("active") if isinstance(w.get("active"), bool) else None,
+        stage_word=_text(stage.get("word"), clean),
+        stage_index=_int(stage.get("index")),
+        basis=_text(w.get("basis"), clean),
+        retries=_int(signals.get("retries")),
+        last_change_at=_text(signals.get("lastChangeAt"), clean),
+        reason=_text(w.get("reason"), clean),
+        steps=tuple(steps),
+        packages=tuple(packages),
+    )
+
+
+def parse_consumer(raw: object, sanitize=None) -> ConsumedProgress:
+    """Tolerant consumer parse: never raises, validates only the fields it knows, ignores
+    unknown fields (kept in the sanitized copy ``document``), shows an unknown enum value as
+    raw text and rejects an unknown major ``schemaVersion`` for progress only.
+
+    ``sanitize`` is the caller's string cleaner (the observer passes its own); every string
+    that this function keeps goes through it.
+    """
+    clean = sanitize if callable(sanitize) else str
+    try:
+        if raw is None:
+            return ConsumedProgress(state="absent")
+        if not isinstance(raw, dict):
+            return ConsumedProgress(state="invalid")
+        version = _int(raw.get("schemaVersion"))
+        if version is None:
+            return ConsumedProgress(state="invalid")
+        if version != PROGRESS_SCHEMA_VERSION:
+            return ConsumedProgress(state="unsupported-version", schema_version=version)
+        project_raw = (
+            raw.get("project") if isinstance(raw.get("project"), dict) else None
+        )
+        project = None
+        if project_raw is not None:
+            counts = project_raw.get("stageCounts")
+            stage_counts = tuple(
+                (clean(str(k)), v)
+                for k, v in (counts.items() if isinstance(counts, dict) else ())
+                if _int(v) is not None
+            )
+            project = ConsumedProject(
+                active=_int(project_raw.get("activeWorktrees")),
+                unknown=_int(project_raw.get("unknownWorktrees")),
+                omitted=_int(project_raw.get("omittedWorktrees")),
+                finished_or_idle=_int(project_raw.get("finishedOrIdleWorktrees")),
+                tasks=_task_counts(project_raw.get("tasks")),
+                stage_counts=stage_counts,
+            )
+        worktrees = [
+            c
+            for c in (
+                _consume_worktree(w, clean)
+                for w in (
+                    raw.get("worktrees")
+                    if isinstance(raw.get("worktrees"), list)
+                    else ()
+                )
+            )
+            if c is not None
+        ]
+        try:
+            document = _bounded_copy(raw, clean)
+        except (ValueError, RecursionError):
+            document = None
+        return ConsumedProgress(
+            state="ok",
+            schema_version=version,
+            project_key=_text(raw.get("projectKey"), clean),
+            revision=_text(raw.get("revision"), clean),
+            generated_at=_text(raw.get("generatedAt"), clean),
+            observed_at=_text(raw.get("observedAt"), clean),
+            coverage=_text(raw.get("coverage"), clean),
+            project=project,
+            worktrees=tuple(worktrees),
+            document=document if isinstance(document, dict) else None,
+        )
+    except Exception:  # noqa: BLE001 - a consumer parse must never raise
+        return ConsumedProgress(state="invalid")
diff --git a/tests/test_progress.py b/tests/test_progress.py
index 072da87ff..16da7009b 100644
--- a/tests/test_progress.py
+++ b/tests/test_progress.py
@@ -830,6 +830,162 @@ def test_no_percent_and_the_document_validates_against_the_schema() -> None:
     assert progress.PROGRESS_SCHEMA_VERSION == doc["schemaVersion"]
 
 
+# --------------------------------------------------------------------------- Task 5: fit, validate, consume
+
+
+def _big_document(rows: int = 100, packages: int = 4) -> dict:
+    worktrees = [
+        _worktree(
+            f"wt-{i:03d}",
+            [
+                _package(f"pkg-{i:03d}-{j}", tasks=_counts(10, 4, 1))
+                for j in range(packages)
+            ],
+            label=f"worktree number {i:03d}",
+        )
+        for i in range(rows)
+    ]
+    return _build(worktrees)
+
+
+def test_fit_budget_drops_rows_from_the_end_and_recomputes_the_revision() -> None:
+    doc = _big_document()
+    rest = 1_700_000
+    limit = progress.SWEEP_FILE_BUDGET_BYTES
+    assert rest + len(json.dumps(doc).encode()) > limit
+    fitted, over = progress.fit_budget(doc, rest, limit)
+    kept = fitted["worktrees"]
+    assert 0 < len(kept) < 100 and over == 0
+    assert fitted["project"]["omittedWorktrees"] == 100 - len(kept)
+    assert fitted["coverage"] == "partial"
+    assert [r["worktreeKey"] for r in kept] == [
+        r["worktreeKey"] for r in doc["worktrees"][: len(kept)]
+    ]
+    assert rest + len(json.dumps(fitted).encode()) <= limit
+    assert fitted["revision"] != doc["revision"] and fitted[
+        "revision"
+    ] == progress.document_revision(fitted)
+    # tasks of the dropped rows leave the sums; the worktree counts are not decremented
+    assert fitted["project"]["tasks"]["total"] == 10 * 4 * len(kept)
+    assert fitted["project"]["activeWorktrees"] == doc["project"]["activeWorktrees"]
+    assert (
+        doc["project"]["omittedWorktrees"] == 0 and len(doc["worktrees"]) == 100
+    )  # input untouched
+
+
+def test_fit_budget_leaves_a_document_that_fits_and_reports_the_overage_when_nothing_helps() -> (
+    None
+):
+    doc = _big_document(5)
+    same, over = progress.fit_budget(doc, 10, progress.SWEEP_FILE_BUDGET_BYTES)
+    assert same is doc and over == 0
+    limit = progress.SWEEP_FILE_BUDGET_BYTES
+    fitted, over = progress.fit_budget(_big_document(), limit + 5, limit)
+    assert fitted["worktrees"] == [] and fitted["project"]["omittedWorktrees"] == 100
+    assert over > 5 and over == limit + 5 + len(json.dumps(fitted).encode()) - limit
+
+
+def test_validate_document_is_strict() -> None:
+    assert progress.validate_document(_example()) == []
+    assert progress.validate_document(_big_document(3)) == []
+    bad = _example()
+    bad["surprise"] = 1
+    assert progress.validate_document(bad) != []
+    assert progress.validate_document([]) != []
+
+
+def test_parse_consumer_is_tolerant_and_keeps_unknown_fields_in_the_copy() -> None:
+    raw = _example()
+    raw["future"] = {"nested": ["a", "b"]}
+    raw["worktrees"][1]["packages"][0]["phase"] = "sleeping"
+    raw["worktrees"][1]["packages"][0]["extra"] = 7
+    got = progress.parse_consumer(raw)
+    assert got.state == "ok" and got.schema_version == 1 and got.coverage == "complete"
+    package = got.worktrees[1].packages[0]
+    assert (
+        package.phase == "sleeping"
+        and package.tasks is not None
+        and package.tasks.total == 4
+    )
+    assert (
+        got.project is not None
+        and got.project.tasks is not None
+        and got.project.tasks.complete == 2
+    )
+    assert sorted(got.project.stage_counts) == [("implement", 1), ("spec", 1)]
+    assert got.document is not None
+    assert got.document["future"] == {"nested": ["a", "b"]}
+    assert got.document["worktrees"][1]["packages"][0]["extra"] == 7
+    assert got.document is not raw and got.document["worktrees"] is not raw["worktrees"]
+
+
+def test_parse_consumer_rejects_other_versions_and_non_objects_without_raising() -> (
+    None
+):
+    v2 = _example()
+    v2["schemaVersion"] = 2
+    assert progress.parse_consumer(v2).state == "unsupported-version"
+    assert progress.parse_consumer(v2).worktrees == ()
+    for junk in ([], "text", 7, 1.5, True):
+        assert progress.parse_consumer(junk).state == "invalid"
+    assert progress.parse_consumer(None).state == "absent"
+    assert progress.parse_consumer({"schemaVersion": "1"}).state == "invalid"
+    assert progress.parse_consumer({"schemaVersion": 1}).state == "ok"
+    ugly = _example()
+    ugly["worktrees"] = [1, None, {"packages": "x", "steps": [1], "stage": 3}]
+    ugly["project"] = {"tasks": {"total": "x"}, "stageCounts": []}
+    assert progress.parse_consumer(ugly).state == "ok"
+
+
+def test_parse_consumer_cleans_every_string_and_bounds_the_copy() -> None:
+    raw = _example()
+    raw["worktrees"][0]["label"] = "evil\x1b[31mred"
+    raw["projectKey"] = "key\x1b[0m"
+    clean = lambda s: s.replace("\x1b", "?")  # noqa: E731
+    got = progress.parse_consumer(raw, clean)
+    assert got.worktrees[0].label == "evil?[31mred" and got.project_key == "key?[0m"
+    assert got.document is not None and "\x1b" not in json.dumps(got.document)
+    deep: dict = {"schemaVersion": 1}
+    node = deep
+    for _ in range(40):
+        node["n"] = {}
+        node = node["n"]
+    capped = progress.parse_consumer(deep)
+    assert capped.state == "ok" and capped.document is None
+
+
+def test_the_four_progress_constants_are_assigned_in_the_producer_only() -> None:
+    names = {
+        "PROGRESS_SCHEMA_VERSION",
+        "LEDGER_BOUND_BYTES",
+        "STAGE_FILE_BOUND_BYTES",
+        "SWEEP_FILE_BUDGET_BYTES",
+    }
+    owners: dict[str, set[str]] = {n: set() for n in names}
+    for path in (REPO / "src" / "superclaude").rglob("*.py"):
+        try:
+            text = path.read_text(encoding="utf-8")
+            if not any(name in text for name in names):  # cheap filter before the parse
+                continue
+            tree = ast.parse(text)
+        except (SyntaxError, UnicodeDecodeError):
+            continue
+        for node in ast.walk(tree):
+            targets = []
+            if isinstance(node, ast.Assign):
+                targets = node.targets
+            elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
+                targets = [node.target]
+            for target in targets:
+                if isinstance(target, ast.Name) and target.id in names:
+                    owners[target.id].add(str(path.relative_to(REPO)))
+    for name in names:
+        assert owners[name] == {"src/superclaude/contracts/progress.py"}, (
+            name,
+            owners[name],
+        )
+
+
 def test_producer_imports_nothing_from_cli_skills_or_the_observer() -> None:
     tree = ast.parse(PROGRESS_PY.read_text(encoding="utf-8"))
     imported: list[str] = []


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed symbols (fit_budget, validate_document, parse_consumer, the Consumed* dataclasses and helpers) are new in src/superclaude/contracts/progress.py. A Grep for contracts.progress finds no importer in src outside tests/test_progress.py, and src/superclaude/contracts/__init__.py is untouched. The make lint-architecture output is saved at ./artifacts/t5-lint-architecture.log in the package (.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711/artifacts/t5-lint-architecture.log).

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
