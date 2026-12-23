33189aa9f3756336cc23cda32764b5221e8dd403
Review one task for spec compliance.

Task brief: 
## Task 4: Implement stage index and document assembly

Depends on: Task 3

In `src/superclaude/contracts/progress.py` add `stage_for(...)`, the frozen dataclass `WorktreeFacts` (`PackageFacts`, which `measure_package` returns, is introduced in Task 3; R2:F11), the helper `unknown_worktree(worktree_key, label, reason)` (a `WorktreeFacts` with the given key and label, so the row has a sort position (R2:F8), `active` null, no packages and the given reason, one of the first five words of the Task 1 `reason` enum (R1:F3); D-007) and `build_document(...)` as in sections 4.4 and 4.5 of `./source.md`. A worktree whose `progress` is None reaches `build_document` as `unknown_worktree(worktree_key, label, "unread")`, which Task 9 builds from the worktree path (R2:F8), so no worktree drops out of the discovered and unknown counts. Stage `of` is 3. Index 1 needs positive specification evidence (stage word `research` or `spec`, or a bound brainstorm run); index 2 when a bound valid plan has a task not done; index 3 when all tasks of a nonempty plan are done; a worktree whose stage word is `plan`, `implement` or `debug` with no bound package gets index null with reason `package-unbound`, carried in the worktree-level `reason` of Task 1 (R1:F3); the raw stage word is a free string for display only. `project.stageCounts` counts worktrees by the stage word, not by the index (R2:F13). `build_document` groups packages by project and package key, counts equal copies once, excludes copies with differing facts (reason `conflict`, coverage `partial`), sums distinct packages per worktree, sums project task counts over eligible known packages of active worktrees keeping `complete + open = total` and `blocked <= open`, sets `coverage` to `complete` only when nothing is unknown, conflicting or omitted, computes `revision` as the first 16 hex characters of the SHA-256 of the canonical JSON of the document without `generatedAt`, `observedAt` and `revision`, and orders worktrees blocked first, then stage index, then `worktreeKey`.

Covers: REQ-1099002, REQ-1099004

Acceptance criteria:
- T4.AC1: Two worktrees that share one package with equal facts count its tasks once; the same package with differing facts is excluded from the sums and sets coverage `partial`.
- T4.AC2: Two bound packages in one worktree add their task counts and the worktree label shows `+2 pkgs`.
- T4.AC3: A worktree with stage word `implement` and no bound package gets stage index null and reason `package-unbound`; a worktree whose only evidence is a stage file counts in `finishedOrIdleWorktrees`, not in `activeWorktrees`; an ambiguous worktree counts in `unknownWorktrees`.
- T4.AC4: A worktree handed in as `unknown_worktree(worktree_key, label, "unread")` for a `progress` None appears as an unknown row with its key and label, placed by `worktreeKey` in the display order (R2:F8), with reason `unread`, counts in `unknownWorktrees` and in the discovered count, and sets coverage `partial`; it never vanishes from the counts.
- T4.AC5: Two active worktrees with stage word `implement`, bound to packages at index 2 and index 3, give `stageCounts` `{"implement": 2}`, so the counts are keyed by the word, not the index (R2:F13).
- T4.AC6: Running `build_document` twice over identical facts with different `generatedAt` and `observedAt` gives an identical `revision` and identical counts.
- T4.AC7: No percentage is present anywhere in the returned document, and the returned document validates against `src/superclaude/contracts/progress.schema.json` when Task 1 is present, and this check also covers a document that holds an unknown row (reason `unread`) (D-007).
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 33189aa9f3756336cc23cda32764b5221e8dd403
Diff against the start snapshot: 
diff --git a/src/superclaude/contracts/progress.py b/src/superclaude/contracts/progress.py
index 640da59ea..2ad9bc428 100644
--- a/src/superclaude/contracts/progress.py
+++ b/src/superclaude/contracts/progress.py
@@ -14,6 +14,7 @@ below are re-implemented from it and a test pins each one to that file.
 from __future__ import annotations
 
 import hashlib
+import json
 import re
 from dataclasses import dataclass
 
@@ -445,3 +446,265 @@ def measure_package(
         tasks=counts,
         **revisions,
     )
+
+
+# --------------------------------------------------------------------------- stage and document
+
+# The closed worktree-level ``reason`` words (see the schema). The first five mark an unknown
+# row; the last two ride on a row whose stage index is null.
+UNKNOWN_REASONS = (
+    "unread",
+    "no-evidence",
+    "unscanned-budget",
+    "worktree-not-readable",
+    "git-filter-blocked",
+)
+STAGE_OF = 3
+_SPEC_WORDS = ("research", "spec")
+_PLAN_WORDS = ("plan", "implement", "debug")
+
+
+@dataclass(frozen=True)
+class WorktreeFacts:
+    worktree_key: str
+    label: str
+    active: bool | None
+    stage_word: str | None
+    stage_index: int | None
+    basis: str
+    retries: int
+    last_change_at: str | None
+    steps: tuple[tuple[str, str], ...]
+    packages: tuple[PackageFacts, ...]
+    main_checkout: bool = False
+    reason: str | None = (
+        None  # worktree-level reason, see UNKNOWN_REASONS and the stage reasons
+    )
+
+
+def unknown_worktree(worktree_key: str, label: str, reason: str) -> WorktreeFacts:
+    """An unknown row: ``active`` null, no packages, one of the first five reason words.
+
+    It carries the key and the label so the row has a place in the display order.
+    """
+    return WorktreeFacts(
+        worktree_key=worktree_key,
+        label=label,
+        active=None,
+        stage_word=None,
+        stage_index=None,
+        basis="unknown",
+        retries=0,
+        last_change_at=None,
+        steps=(),
+        packages=(),
+        reason=reason if reason in UNKNOWN_REASONS else "unread",
+    )
+
+
+def stage_for(
+    word: str | None,
+    packages: tuple[PackageFacts, ...] | list[PackageFacts],
+    spec: tuple[int, int] | None,
+) -> tuple[int | None, str | None]:
+    """``(index, reason)`` of a worktree stage out of ``STAGE_OF`` (3).
+
+    Index 2 when a bound valid plan has a task not done; index 3 when every task of the bound
+    valid plans is done; index 1 needs positive specification evidence (stage word ``research``
+    or ``spec``, or a bound brainstorm run). A worktree whose stage word is ``plan``,
+    ``implement`` or ``debug`` and that has no bound package gets index null with reason
+    ``package-unbound``. A bound valid plan decides before the label does.
+    """
+    valid = [p for p in packages if p.state == "ok" and p.tasks is not None]
+    if valid:
+        return (2, None) if any(p.tasks.open > 0 for p in valid) else (3, None)
+    if word in _SPEC_WORDS or spec is not None:
+        return 1, None
+    if word in _PLAN_WORDS and not packages:
+        return None, "package-unbound"
+    return None, None
+
+
+def _tasks_dict(tasks: TaskCounts | None) -> dict | None:
+    if tasks is None:
+        return None
+    return {
+        "total": tasks.total,
+        "complete": tasks.complete,
+        "open": tasks.open,
+        "blocked": tasks.blocked,
+        "ruled": tasks.ruled,
+        "retrying": tasks.retrying,
+        "unstarted": tasks.unstarted,
+    }
+
+
+def _facts_key(p: PackageFacts) -> tuple:
+    return (
+        p.plan_revision,
+        p.source_revision,
+        p.input_revision,
+        p.phase,
+        p.state,
+        p.reason,
+        p.tasks,
+        p.spec,
+    )
+
+
+def _package_dict(p: PackageFacts, *, conflict: bool) -> dict:
+    if (
+        conflict
+    ):  # differing facts across worktrees: no counts, no stage, never chosen by time
+        return {
+            "packageKey": p.package_key,
+            "planRevision": p.plan_revision,
+            "sourceRevision": p.source_revision,
+            "inputRevision": p.input_revision,
+            "stage": {"index": None, "of": STAGE_OF},
+            "phase": "not-started",
+            "state": "conflict",
+            "reason": None,
+            "tasks": None,
+            "spec": None,
+        }
+    return {
+        "packageKey": p.package_key,
+        "planRevision": p.plan_revision,
+        "sourceRevision": p.source_revision,
+        "inputRevision": p.input_revision,
+        "stage": {"index": p.stage_index, "of": STAGE_OF},
+        "phase": p.phase,
+        "state": p.state,
+        "reason": p.reason,
+        "tasks": _tasks_dict(p.tasks),
+        "spec": None
+        if p.spec is None
+        else {"completed": p.spec[0], "total": p.spec[1]},
+    }
+
+
+def document_revision(doc: dict) -> str:
+    """First 16 hex characters of the SHA-256 of the canonical JSON of the document without
+    ``generatedAt``, ``observedAt`` and ``revision``."""
+    body = {
+        k: v
+        for k, v in doc.items()
+        if k not in ("generatedAt", "observedAt", "revision")
+    }
+    canonical = json.dumps(
+        body, sort_keys=True, separators=(",", ":"), ensure_ascii=False
+    )
+    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]
+
+
+def _row_blocked(row: dict) -> bool:
+    return any(
+        p["phase"] == "blocked"
+        or (p["tasks"] is not None and p["tasks"]["blocked"] > 0)
+        for p in row["packages"]
+    )
+
+
+def build_document(
+    worktrees: list[WorktreeFacts] | tuple[WorktreeFacts, ...],
+    *,
+    producer: dict,
+    project_key: str,
+    observed_at: str,
+    generated_at: str,
+    discovered: int,
+    unreadable: int,
+) -> dict:
+    """Assemble the progress document (sections 4.4 and 4.5 of the design); pure.
+
+    ``worktrees`` holds one row per worktree that has facts (an unreadable one is an
+    ``unknown_worktree`` row); ``discovered`` is the number of worktrees the scan found and
+    ``unreadable`` the number it found but could not turn into a row. Equal package facts
+    across worktrees count once; differing facts exclude the package from every sum and set
+    coverage ``partial``. Sums run over eligible known packages of active worktrees only.
+    """
+    seen: dict[str, tuple] = {}
+    conflicting: set[str] = set()
+    for wt in worktrees:
+        for p in wt.packages:
+            key = _facts_key(p)
+            if seen.setdefault(p.package_key, key) != key:
+                conflicting.add(p.package_key)
+
+    rows: list[dict] = []
+    totals = {"total": 0, "complete": 0, "open": 0, "blocked": 0, "ruled": 0}
+    counted: set[str] = set()
+    stage_counts: dict[str, int] = {}
+    active = idle = unknown = 0
+    partial = (
+        unreadable > 0 or discovered > len(worktrees) + unreadable or bool(conflicting)
+    )
+    for wt in worktrees:
+        packages = [
+            _package_dict(p, conflict=p.package_key in conflicting) for p in wt.packages
+        ]
+        label = wt.label if len(packages) < 2 else f"{wt.label} +{len(packages)} pkgs"
+        row: dict = {
+            "worktreeKey": wt.worktree_key,
+            "label": label,
+            "active": wt.active,
+            "stage": {"word": wt.stage_word, "index": wt.stage_index, "of": STAGE_OF},
+            "basis": wt.basis,
+            "signals": {"retries": wt.retries, "lastChangeAt": wt.last_change_at},
+            "steps": [{"name": n, "state": s} for n, s in wt.steps],
+            "packages": packages,
+        }
+        if wt.reason is not None:
+            row["reason"] = wt.reason
+        rows.append(row)
+        if wt.active is None:
+            unknown += 1
+            partial = True
+        elif wt.active:
+            active += 1
+            if wt.stage_word is not None:
+                stage_counts[wt.stage_word] = stage_counts.get(wt.stage_word, 0) + 1
+        else:
+            idle += 1
+        for p in wt.packages:
+            if p.state != "ok":
+                partial = True
+            if (
+                wt.active
+                and p.state == "ok"
+                and p.tasks is not None
+                and p.package_key not in conflicting
+                and p.package_key not in counted
+            ):
+                counted.add(p.package_key)
+                for name in totals:
+                    totals[name] += getattr(p.tasks, name)
+    rows.sort(
+        key=lambda r: (
+            not _row_blocked(r),
+            r["stage"]["index"] is None,
+            r["stage"]["index"] or 0,
+            r["worktreeKey"],
+        )
+    )
+    doc: dict = {
+        "schemaVersion": PROGRESS_SCHEMA_VERSION,
+        "producer": dict(producer),
+        "projectKey": project_key,
+        "revision": "",
+        "generatedAt": generated_at,
+        "observedAt": observed_at,
+        "coverage": "partial" if partial else "complete",
+        "project": {
+            "activeWorktrees": active,
+            "unknownWorktrees": unknown + unreadable,
+            "omittedWorktrees": 0,
+            "finishedOrIdleWorktrees": idle,
+            "tasks": totals,
+            "stageCounts": dict(sorted(stage_counts.items())),
+        },
+        "worktrees": rows,
+    }
+    doc["revision"] = document_revision(doc)
+    return doc
diff --git a/tests/test_progress.py b/tests/test_progress.py
index 2a079f161..072da87ff 100644
--- a/tests/test_progress.py
+++ b/tests/test_progress.py
@@ -598,6 +598,238 @@ def test_parity_with_the_archive_and_report_helpers(tmp_path: Path) -> None:  #
             assert set(facts.done_ids) == helper_done == report_done, name
 
 
+# --------------------------------------------------------------------------- Task 4: stage and document
+
+PRODUCER = {"name": "superclaude sweep", "version": "test"}
+
+
+def _counts(total=4, complete=2, blocked=1, ruled=0, retrying=0, unstarted=0):
+    return progress.TaskCounts(
+        total, complete, total - complete, blocked, ruled, retrying, unstarted
+    )
+
+
+def _package(
+    key="pkg-a", *, stage_index=2, state="ok", reason=None, tasks="default", **kw
+):
+    if tasks == "default":
+        tasks = _counts()
+    values = dict(
+        package_key=key,
+        plan_revision="plan-a",
+        source_revision="source-a",
+        input_revision="inputs-a",
+        stage_index=stage_index,
+        phase="running",
+        state=state,
+        reason=reason,
+        tasks=tasks,
+        spec=None,
+    )
+    values.update(kw)
+    return progress.PackageFacts(**values)
+
+
+def _worktree(key, packages=(), *, active=True, word="implement", label=None, **kw):
+    index, reason = progress.stage_for(word, packages, None)
+    values = dict(
+        worktree_key=key,
+        label=label or key,
+        active=active,
+        stage_word=word,
+        stage_index=index,
+        basis="ledger+plan",
+        retries=0,
+        last_change_at=None,
+        steps=(),
+        packages=tuple(packages),
+        reason=reason,
+    )
+    values.update(kw)
+    return progress.WorktreeFacts(**values)
+
+
+def _build(
+    rows,
+    *,
+    discovered=None,
+    unreadable=0,
+    generated="2026-12-23T00:00:01Z",
+    observed="2026-12-23T00:00:00Z",
+):
+    return progress.build_document(
+        rows,
+        producer=PRODUCER,
+        project_key="proj",
+        observed_at=observed,
+        generated_at=generated,
+        discovered=len(rows) + unreadable if discovered is None else discovered,
+        unreadable=unreadable,
+    )
+
+
+def test_stage_for_follows_the_stage_rules() -> None:
+    open_pkg, done_pkg = _package(), _package(tasks=_counts(4, 4, 0))
+    assert progress.stage_for("implement", [open_pkg], None) == (2, None)
+    assert progress.stage_for("implement", [done_pkg], None) == (3, None)
+    assert progress.stage_for("implement", [open_pkg, done_pkg], None) == (2, None)
+    assert progress.stage_for("spec", [], None) == (1, None)
+    assert progress.stage_for("research", [], None) == (1, None)
+    assert progress.stage_for(None, [], (2, 4)) == (1, None)
+    assert progress.stage_for("implement", [], None) == (None, "package-unbound")
+    assert progress.stage_for("plan", [], None) == (None, "package-unbound")
+    assert progress.stage_for("debug", [], None) == (None, "package-unbound")
+    assert progress.stage_for("submit", [], None) == (None, None)
+    unknown_pkg = _package(state="unknown", tasks=None, reason="ledger-truncated")
+    assert progress.stage_for("implement", [unknown_pkg], None) == (None, None)
+
+
+def test_a_shared_package_counts_once_and_differing_facts_are_excluded() -> None:
+    same = _build([_worktree("a", [_package()]), _worktree("b", [_package()])])
+    assert same["project"]["tasks"] == {
+        "total": 4,
+        "complete": 2,
+        "open": 2,
+        "blocked": 1,
+        "ruled": 0,
+    }
+    assert same["coverage"] == "complete"
+    other = _package(input_revision="inputs-b", tasks=_counts(4, 3, 0))
+    differ = _build([_worktree("a", [_package()]), _worktree("b", [other])])
+    assert differ["project"]["tasks"]["total"] == 0 and differ["coverage"] == "partial"
+    states = {p["state"] for r in differ["worktrees"] for p in r["packages"]}
+    assert states == {"conflict"}
+    assert all(p["tasks"] is None for r in differ["worktrees"] for p in r["packages"])
+
+
+def test_two_packages_in_one_worktree_add_and_the_label_says_so() -> None:
+    doc = _build(
+        [
+            _worktree(
+                "a",
+                [_package("p1"), _package("p2", tasks=_counts(2, 1, 0))],
+                label="feature",
+            )
+        ]
+    )
+    assert (
+        doc["project"]["tasks"]["total"] == 6
+        and doc["project"]["tasks"]["complete"] == 3
+    )
+    assert doc["worktrees"][0]["label"] == "feature +2 pkgs"
+    single = _build([_worktree("a", [_package("p1")], label="feature")])
+    assert single["worktrees"][0]["label"] == "feature"
+
+
+def test_activity_buckets_and_the_discovered_count() -> None:
+    rows = [
+        _worktree("a", [_package()]),
+        _worktree("b", [], active=False, word="submit"),
+        _worktree("c", [], active=None, word=None),
+        progress.unknown_worktree("d", "d", "unread"),
+    ]
+    doc = _build(rows, discovered=5, unreadable=1)
+    project = doc["project"]
+    assert (project["activeWorktrees"], project["finishedOrIdleWorktrees"]) == (1, 1)
+    assert project["unknownWorktrees"] == 3  # two unknown rows plus one unreadable
+    assert (
+        sum(
+            project[k]
+            for k in (
+                "activeWorktrees",
+                "unknownWorktrees",
+                "omittedWorktrees",
+                "finishedOrIdleWorktrees",
+            )
+        )
+        == 5
+    )
+    assert doc["coverage"] == "partial"
+    bare = _worktree("e", [], word="implement")
+    assert (bare.stage_index, bare.reason) == (None, "package-unbound")
+    assert _build([bare])["worktrees"][0]["reason"] == "package-unbound"
+
+
+def test_unknown_worktree_keeps_its_key_label_and_reason() -> None:
+    unknown = progress.unknown_worktree("zz", "label zz", "git-filter-blocked")
+    assert (unknown.worktree_key, unknown.label, unknown.active, unknown.packages) == (
+        "zz",
+        "label zz",
+        None,
+        (),
+    )
+    assert progress.unknown_worktree("zz", "l", "free text").reason == "unread"
+    doc = _build(
+        [
+            progress.unknown_worktree("b", "b", "unread"),
+            progress.unknown_worktree("a", "a", "no-evidence"),
+        ]
+    )
+    assert [r["worktreeKey"] for r in doc["worktrees"]] == ["a", "b"]
+    assert [r["reason"] for r in doc["worktrees"]] == ["no-evidence", "unread"]
+    assert doc["project"]["unknownWorktrees"] == 2 and doc["coverage"] == "partial"
+
+
+def test_stage_counts_use_the_word_not_the_index() -> None:
+    two = _worktree("a", [_package("p1")])
+    three = _worktree("b", [_package("p2", tasks=_counts(4, 4, 0), stage_index=3)])
+    assert (two.stage_index, three.stage_index) == (2, 3)
+    doc = _build([two, three])
+    assert doc["project"]["stageCounts"] == {"implement": 2}
+
+
+def test_revision_ignores_the_publication_times_and_follows_the_facts() -> None:
+    rows = [_worktree("a", [_package()])]
+    first = _build(
+        rows, generated="2026-12-23T01:00:00Z", observed="2026-12-23T00:59:00Z"
+    )
+    second = _build(
+        rows, generated="2026-12-23T02:00:00Z", observed="2026-12-23T01:59:00Z"
+    )
+    assert first["revision"] == second["revision"] and len(first["revision"]) == 16
+    assert first["project"] == second["project"]
+    changed = _build([_worktree("a", [_package(tasks=_counts(4, 3, 0))])])
+    assert changed["revision"] != first["revision"]
+    assert progress.document_revision(first) == first["revision"]
+
+
+def test_display_order_is_blocked_then_stage_index_then_key() -> None:
+    blocked = _worktree("z-blocked", [_package("p1")])
+    late = _worktree("a-late", [_package("p2", tasks=_counts(4, 4, 0), stage_index=3)])
+    early = _worktree("m-early", [_package("p3", tasks=_counts(4, 1, 0))])
+    early2 = _worktree("b-early", [_package("p4", tasks=_counts(4, 1, 0))])
+    nostage = _worktree("c-none", [], word="implement")
+    doc = _build([late, nostage, early, blocked, early2])
+    assert [r["worktreeKey"] for r in doc["worktrees"]] == [
+        "z-blocked",
+        "b-early",
+        "m-early",
+        "a-late",
+        "c-none",
+    ]
+
+
+def test_no_percent_and_the_document_validates_against_the_schema() -> None:
+    rows = [
+        _worktree("a", [_package()]),
+        _worktree(
+            "b",
+            [_package("p2", state="unknown", tasks=None, reason="ledger-truncated")],
+        ),
+        progress.unknown_worktree("c", "c", "unread"),
+        _worktree("d", [], word="implement"),
+    ]
+    doc = _build(rows)
+    assert "percent" not in json.dumps(doc).lower()
+    assert _errors(doc) == []
+    tasks = doc["project"]["tasks"]
+    assert (
+        tasks["complete"] + tasks["open"] == tasks["total"]
+        and tasks["blocked"] <= tasks["open"]
+    )
+    assert progress.PROGRESS_SCHEMA_VERSION == doc["schemaVersion"]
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
Q2b: the changed symbols (stage_for, WorktreeFacts, unknown_worktree, document_revision, build_document and the helpers) are new in src/superclaude/contracts/progress.py. A Grep for contracts.progress and these names finds no importer outside tests/test_progress.py; tests/worktree_cleanup/test_rules.py and test_facts.py mention an unrelated WorktreeFacts of the worktree_cleanup package, which does not import this module. No dependent is missing from the diff.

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
