6a18f54f114dc0106476bec5ece5ffc276547b93
Review one task for spec compliance.

Task brief: ## Task 8: Add the per-row detail object to the sweep JSON

Depends on: Task 7

Gate: same as Task 6, and the recorded owner ruling answers Q3 yes. If the record says Q3 is no, add everything below except `dimensions`, and say so in the task result.

In `src/superclaude/cli/sweep/report.py`, change `to_json` (line 809) so each row gains one object `detail` and each worktree entry gains `branch` and `origin_repo`. Row `detail` holds: `worktree_path` (from `row.orca.worktree_path`, `src/superclaude/cli/sweep/models.py` line 150), `branch`, `origin_repo`, `links` (`issue` with number, url and basis "branch name"; `pull_request` always null), `dimensions` (`lifecycle`, `health`, `result`, `freshness` as the strings on `SessionRow`), `summary` and a per-field `source` tag. The summary is the fixed template `"{class}: {evidence}"` over `classification.class_name` and `classification.evidence`, with no free text. The issue number comes from the branch name with an optional `<login>/` prefix, then `issue-<N>`, then an optional `-<words>`; the URL is built as `https://github.com/<origin_repo>/issues/<N>` only when `origin_repo` is in a one-entry constant `LINKABLE_REPOS = {"ironbellyorg/ironclaude"}`, never from Orca's stored project id. `schema_version` stays 1 (`JSON_SCHEMA_VERSION` at `src/superclaude/cli/sweep/models.py` line 20). A row with no worktree has null `worktree_path`, `branch`, `origin_repo` and issue link only; its dimensions, summary and source tags are still written. Migrate the existing guard `test_ten_dimensions_are_sessions_columns_and_not_json_keys` in `tests/sweep/test_report.py` (R1-01): it defines `DIMENSION_KEYS` and `ROW_KEYS` near lines 1590 to 1612, and near lines 1659 and 1660 asserts that `json_keys(payload)`, which walks every nesting level, is disjoint from `DIMENSION_KEYS` and that every row's keys equal `ROW_KEYS`; both assertions fail once `detail` exists. The migrated guard allows the additive row key `detail` (so a row's keys equal `ROW_KEYS` plus `detail`), allows the four keys `lifecycle`, `health`, `result` and `freshness` only under `detail.dimensions` and only when Q3 is answered yes, and still fails when any dimension key appears at the row top level or anywhere else in the payload (`phase`, `approval`, `admission`, `evidence_packet`, `tests_review` and `freshness_age_s` never appear). The Sessions table column assertions in the same test stay as they are. Also migrate the exact-key golden test in `tests/sweep/test_cli_contract.py` (N1), a second guard beside the one in `tests/sweep/test_report.py` named above: `_misfits` (near lines 1028 to 1035) fails on any key set that differs from the spec, so `test_golden_v1_keys_and_types_at_every_level` (near line 1079) fails once `detail` exists. Extend `_ROW` (near line 947) with `detail`, given its own key and type structure matching what this task writes (`worktree_path`, `branch`, `origin_repo` string or None; `links`; `dimensions`; `summary`; `source`), and extend `_WORKTREE` (near line 962) with `branch` and `origin_repo`, each string or None. The rest of the golden key set stays unchanged. List in the task result every reader of the sweep JSON found by a search of `src/` and `tests/` (the first is `src/superclaude/cli/asks/relay.py`, `run_sweep`, line 37); a name that only tests transcript parsing, such as `tests/sweep/test_asks.py`, is not an output reader.

Acceptance criteria:
- T8.AC1: A key-survival test in `tests/sweep/test_report.py` loads the JSON shape produced before this change and shows every existing key is still present with the same type, and `schema_version` is still 1.
- T8.AC2: A table-driven test covers branch to issue number for `ironbelly/issue-706`, a login-less `issue-706-words`, `ironbelly/issue-706-plan`, `main` and `feature/x`, and shows a URL only for `ironbellyorg/ironclaude`.
- T8.AC3: A row with no worktree gives null path, branch, origin and issue link, still gives its dimension strings, summary and source tags, and `phase`, `approval`, `admission`, `evidence_packet` and `tests_review` do not appear.
- T8.AC4: The migrated guard in `tests/sweep/test_report.py` (R1-01) passes on the changed `to_json`: a row's keys equal `ROW_KEYS` plus `detail`, the four dimension keys appear only under `detail.dimensions` (and only when Q3 is answered yes), and a test that injects a dimension key at a row's top level, or a key such as `phase` anywhere, makes the guard fail; the report-column assertions of that test still hold.
- T8.AC5: The golden test `test_golden_v1_keys_and_types_at_every_level` in `tests/sweep/test_cli_contract.py` passes on the changed `to_json` with `_ROW` extended by `detail` and `_WORKTREE` extended by `branch` and `origin_repo`, and the rest of `GOLDEN_V1` is unchanged (N1).
- T8.AC6: A test in `tests/asks/` runs `run_sweep` in `src/superclaude/cli/asks/relay.py` with a stand-in sweep process whose standard output is the JSON produced by the changed `to_json`, and shows the `asks` list is read and the call returns a payload.
- T8.AC7: The task result lists every reader found by search, and `uv run pytest tests/sweep tests/asks -q` passes.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.
Start sha: 6a18f54f114dc0106476bec5ece5ffc276547b93
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index a7587dc80..98f5f3d25 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -19,6 +19,11 @@ JSON v1 key ``safety_net`` (issue 980, additive): ``last_scan_at`` (when ``super
 relay`` last finished a complete scan, None when none is recorded), ``limit_seconds`` (the
 delivery limit) and ``lapsed`` (True when the last scan is older than the limit, None when it
 is unknown), so a lapsed monitor shows on the dashboard as well as in the report.
+
+JSON v1 key ``rows[].detail`` (issue 706, additive): ``worktree_path``, ``branch``, ``origin_repo``,
+``links`` (``issue`` read from the branch name, ``pull_request`` always null), ``dimensions``
+(``lifecycle``, ``health``, ``result``, ``freshness``), ``summary`` and ``source``; each
+``worktrees[]`` entry also gains ``branch`` and ``origin_repo``.
 """
 
 from __future__ import annotations
@@ -819,12 +824,71 @@ def render(result: SweepResult, ctx: SweepContext) -> str:
     return "\n\n".join(section(result, ctx) for section in SECTIONS) + "\n"
 
 
+# Issue 706: the only repositories whose issue links are written as URLs. The value is the
+# worktree's own ``origin_repo`` (lower-cased owner/name), never Orca's stored project id.
+LINKABLE_REPOS: frozenset[str] = frozenset({"ironbellyorg/ironclaude"})
+# An optional "<login>/", then "issue-<N>", then optionally "-<words>".
+_ISSUE_BRANCH = re.compile(r"^(?:[^/]+/)?issue-(\d+)(?:-.+)?$")
+_DETAIL_SOURCE = {
+    "worktree_path": "orca",
+    "branch": "git",
+    "origin_repo": "git",
+    "links": "derived",
+    "dimensions": "sweep",
+    "summary": "derived",
+}
+
+
+def _norm_path(path: str) -> str:
+    return path.rstrip("/") or "/"
+
+
+def issue_link(branch: str | None, origin_repo: str | None) -> dict[str, object] | None:
+    """``{"number", "url", "basis"}`` read from the branch name, or None without an issue number."""
+    m = None if branch is None else _ISSUE_BRANCH.match(branch)
+    if m is None:
+        return None
+    number = int(m.group(1))
+    url = (
+        f"https://github.com/{origin_repo}/issues/{number}"
+        if origin_repo in LINKABLE_REPOS
+        else None
+    )
+    return {"number": number, "url": url, "basis": "branch name"}
+
+
+def _row_detail(
+    r: ClassifiedRow, by_path: dict[str, WorktreeState]
+) -> dict[str, object]:
+    path = None if r.row.orca is None else r.row.orca.worktree_path
+    wt = None if path is None else by_path.get(_norm_path(path))
+    branch = None if wt is None or wt.branch is None else sanitize(wt.branch)
+    origin = None if wt is None or wt.origin_repo is None else sanitize(wt.origin_repo)
+    return {
+        "worktree_path": None if path is None else sanitize(path),
+        "branch": branch,
+        "origin_repo": origin,
+        "links": {"issue": issue_link(branch, origin), "pull_request": None},
+        "dimensions": {
+            "lifecycle": r.row.lifecycle,
+            "health": r.row.health,
+            "result": r.row.result,
+            "freshness": r.row.freshness,
+        },
+        "summary": sanitize(
+            f"{r.classification.class_name}: {r.classification.evidence}"
+        ),
+        "source": dict(_DETAIL_SOURCE),
+    }
+
+
 def to_json(
     result: SweepResult, ctx: SweepContext, report_path: str
 ) -> dict[str, object]:
     """The JSON v1 object (DESIGN 7.4): every key present, values sanitized but never cut."""
     summary = result.summary
     counts = summary["counts"]
+    by_path = {_norm_path(w.path): w for w in result.worktrees}
     return {
         "schema_version": JSON_SCHEMA_VERSION,
         "observed_at": _iso(ctx.now),
@@ -865,6 +929,7 @@ def to_json(
                     if r.safe.reason is None
                     else sanitize(r.safe.reason),
                 },
+                "detail": _row_detail(r, by_path),
             }
             for r in result.rows
         ],
@@ -885,6 +950,10 @@ def to_json(
                 "removable_reason": (
                     None if w.removable_reason is None else sanitize(w.removable_reason)
                 ),
+                "branch": None if w.branch is None else sanitize(w.branch),
+                "origin_repo": None
+                if w.origin_repo is None
+                else sanitize(w.origin_repo),
             }
             for w in result.worktrees
         ],
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index e8a05ed58..498ba684f 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -509,6 +509,78 @@ def test_run_sweep_passes_the_run_id_to_the_sweep(monkeypatch):
     assert "--run" not in seen["argv"]
 
 
+def test_run_sweep_reads_the_asks_of_the_real_sweep_json_with_row_detail(monkeypatch):
+    # Issue 706: stand-in sweep process whose stdout is the JSON the changed ``to_json`` writes.
+    from superclaude.cli.sweep import report
+    from superclaude.cli.sweep.models import (
+        CLASSES,
+        AskEvidence,
+        Classification,
+        ClassifiedRow,
+        OrcaObservation,
+        SafeToClose,
+        SessionRow,
+        SweepContext,
+        SweepResult,
+        WorktreeState,
+    )
+
+    ctx = SweepContext(
+        now=NOW, window=timedelta(hours=6), window_start=NOW - timedelta(hours=6),
+        root=Path(ROOT), runs=(RUN,),
+    )  # fmt: skip
+    ask = AskEvidence(
+        ask_id="ask1:S1:rec:u-1#0", kind="marker", question="Merge PR 12?"
+    )
+    row = ClassifiedRow(
+        row=SessionRow(
+            id="D1",
+            person_started=None,
+            orca=OrcaObservation(dispatch="D1", run=RUN, worktree_path=ROOT),
+            contract=None,
+            transcript_path=None,
+            transcript_readable=True,
+            last_activity=None,
+            gate_policy=None,
+            row_id="orca:D1",
+            asks=(ask,),
+        ),  # fmt: skip
+        classification=Classification(
+            "waiting on a person", "a", "terminal_ask", "an ask"
+        ),
+        policy=None,
+        safe=SafeToClose("could not determine", "could not determine", "not observed"),
+    )
+    counts = {name: 0 for name in CLASSES}
+    counts["waiting on a person"] = 1
+    worktree = WorktreeState(
+        path=ROOT, status_read=True, uncommitted=False, unpushed=False,
+        dev_tasks_unsaved=False, changed_paths=(), packages=(), shared_package_ids=(),
+        frozen=None, branch="ironbelly/issue-980", origin_repo="ironbellyorg/ironclaude",
+    )  # fmt: skip
+    result = SweepResult(
+        rows=(row,), worktrees=(worktree,), waiting_a=("orca:D1",), waiting_b=(),
+        summary={"counts": counts, "bound_reached": 0, "visible": 1, "historical": 0,
+                 "total": 1, "total_is_lower_bound": True},
+        context=ctx, sources=(), orca_available=True, orca_binary="orca", orca_version=None,
+        truncated=False, collected_start=NOW, collected_end=NOW,
+    )  # fmt: skip
+    stdout = json.dumps(report.to_json(result, ctx, "/r.md"))
+
+    def fake_run(argv, **kw):
+        return type("P", (), {"returncode": 0, "stdout": stdout, "stderr": ""})()
+
+    monkeypatch.setattr(relay.subprocess, "run", fake_run)
+    payload, reason = relay.run_sweep(RUN)
+    assert reason == ""
+    assert [a["ask_id"] for a in payload["asks"]] == ["ask1:S1:rec:u-1#0"]
+    detail = payload["rows"][0]["detail"]
+    assert detail["links"]["issue"]["number"] == 980
+    assert detail["links"]["issue"]["url"].endswith(
+        "/ironbellyorg/ironclaude/issues/980"
+    )
+
+
 def test_a_scan_of_one_run_never_closes_another_runs_ask(tmp_path):
     ledger_file = tmp_path / "asks.json"
     other = an_ask("ask1:O:tu:t", row_id="orca:term_9", project_key=None)
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index 84047a030..1c03c3181 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -958,6 +958,34 @@ _ROW = {
         "worktree": str,
         "reason": (str, type(None)),
     },
+    # Issue 706, additive: the per-row detail object (schema_version stays 1).
+    "detail": {
+        "worktree_path": (str, type(None)),
+        "branch": (str, type(None)),
+        "origin_repo": (str, type(None)),
+        "links": {
+            # ``links.issue`` is an object for some rows and null for others; _misfits has no
+            # union of shapes, so the leaf form (dict, NoneType) pins only its type here. The
+            # object's own keys are pinned in tests/sweep/test_report.py.
+            "issue": (dict, type(None)),
+            "pull_request": type(None),
+        },
+        "dimensions": {
+            "lifecycle": str,
+            "health": str,
+            "result": str,
+            "freshness": str,
+        },
+        "summary": (str, type(None)),
+        "source": {
+            "worktree_path": str,
+            "branch": str,
+            "origin_repo": str,
+            "links": str,
+            "dimensions": str,
+            "summary": str,
+        },
+    },
 }
 _WORKTREE = {
     "path": str,
@@ -970,6 +998,9 @@ _WORKTREE = {
     "shared_package_ids": [str],
     "removable": str,
     "removable_reason": (str, type(None)),
+    # Issue 706, additive: the worktree's branch and lower-cased owner/name of its origin.
+    "branch": (str, type(None)),
+    "origin_repo": (str, type(None)),
 }
 GOLDEN_V1 = {
     "schema_version": int,
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index cc503bee8..01fe8edc5 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -1656,8 +1656,269 @@ def test_ten_dimensions_are_sessions_columns_and_not_json_keys(ctx):
     assert (first["Admission"], first["Evidence packet"]) == ("unknown", "present")
     assert first["Tests/review"] == "unavailable"  # None prints unavailable
     payload = report.to_json(result, ctx, "/r.md")
-    assert json_keys(payload).isdisjoint(DIMENSION_KEYS)
-    assert all(set(r) == ROW_KEYS for r in payload["rows"])
+    assert dimension_guard_violations(payload) == []
+
+
+# Issue 706 (owner ruling Q3 = yes, recorded in the design task's owner-answers.md): a row gains
+# the additive key ``detail``, and four dimension keys may appear, only under
+# ``rows[].detail.dimensions``. Everything else in DIMENSION_KEYS stays out of the JSON.
+DETAIL_DIMENSION_KEYS = {"lifecycle", "health", "result", "freshness"}
+
+
+def dimension_guard_violations(payload: dict) -> list[str]:
+    """What breaks the R1-01 rule: row keys, the exact dimensions object, any stray key."""
+    out = []
+    for r in payload["rows"]:
+        if set(r) != ROW_KEYS | {"detail"}:
+            out.append(f"row keys {sorted(r)}")
+        dims = r.get("detail", {}).get("dimensions", {})
+        if set(dims) != DETAIL_DIMENSION_KEYS:
+            out.append(f"detail.dimensions keys {sorted(dims)}")
+    rest = {
+        **payload,
+        "rows": [
+            {**r, "detail": {k: v for k, v in r["detail"].items() if k != "dimensions"}}
+            for r in payload["rows"]
+        ],
+    }
+    stray = json_keys(rest) & DIMENSION_KEYS
+    if stray:
+        out.append(f"dimension keys outside detail.dimensions: {sorted(stray)}")
+    return out
+
+
+def _dimension_payload(ctx: SweepContext) -> dict:
+    return json.loads(
+        json.dumps(
+            report.to_json(dimension_result(ctx), ctx, "/r.md"), ensure_ascii=False
+        )
+    )
+
+
+def test_the_dimension_guard_fails_on_a_dimension_key_at_the_row_top_level(ctx):
+    payload = _dimension_payload(ctx)
+    payload["rows"][0]["lifecycle"] = "running"
+    assert dimension_guard_violations(payload) != []
+
+
+@pytest.mark.parametrize(
+    "where",
+    ["row", "detail", "dimensions", "links", "top"],
+)
+@pytest.mark.parametrize(
+    "key",
+    [
+        "phase",
+        "approval",
+        "admission",
+        "evidence_packet",
+        "tests_review",
+        "freshness_age_s",
+    ],
+)
+def test_the_dimension_guard_fails_on_a_never_exported_key_anywhere(ctx, where, key):
+    payload = _dimension_payload(ctx)
+    holder = {
+        "row": payload["rows"][0],
+        "detail": payload["rows"][0]["detail"],
+        "dimensions": payload["rows"][0]["detail"]["dimensions"],
+        "links": payload["rows"][0]["detail"]["links"],
+        "top": payload,
+    }[where]
+    holder[key] = "x"
+    assert dimension_guard_violations(payload) != []
+
+
+def test_the_dimension_guard_fails_on_a_dimension_key_outside_detail_dimensions(ctx):
+    payload = _dimension_payload(ctx)
+    payload["rows"][0]["detail"]["health"] = "x"
+    payload["summary"]["freshness"] = 1
+    assert len(dimension_guard_violations(payload)) == 1
+
+
+# --- Issue 706: rows[].detail and worktrees[].branch / origin_repo ---------------------------
+
+# The JSON shape written before issue 706 (types per key); every one must survive.
+PRE_706_TOP = {
+    "schema_version": int,
+    "observed_at": str,
+    "collected": dict,
+    "scope": dict,
+    "window": str,
+    "orca_available": bool,
+    "sources": list,
+    "rows": list,
+    "worktrees": list,
+    "waiting": dict,
+    "asks": list,
+    "safety_net": dict,
+    "summary": dict,
+    "report_path": str,
+}
+PRE_706_ROW = {
+    "row_id": str,
+    "class": str,
+    "waiting_kind": (str, type(None)),
+    "rule": str,
+    "evidence": str,
+    "notes": list,
+    "policy": (str, type(None)),
+    "person_started": (bool, type(None)),
+    "safe_to_close": dict,
+}
+PRE_706_WORKTREE = {
+    "path": str,
+    "status_read": bool,
+    "uncommitted": (bool, type(None)),
+    "unpushed": (bool, type(None)),
+    "dev_tasks_unsaved": (bool, type(None)),
+    "frozen": (bool, type(None)),
+    "packages": list,
+    "shared_package_ids": list,
+    "removable": str,
+    "removable_reason": (str, type(None)),
+}
+FORK = "ironbellyorg/ironclaude"
+
+
+def _survives(spec: dict, value: dict) -> list[str]:
+    out = []
+    for key, typ in spec.items():
+        allowed = typ if isinstance(typ, tuple) else (typ,)
+        if key not in value:
+            out.append(f"missing {key}")
+        elif type(value[key]) not in allowed:
+            out.append(f"{key}: {type(value[key]).__name__}")
+    return out
+
+
+def detail_result(ctx, branch=None, origin=None, *, with_worktree=True):
+    wts = [wtree("/wt/a", branch=branch, origin_repo=origin)] if with_worktree else []
+    row = crow(
+        "orca:D1",
+        WORKING,
+        "working",
+        evidence="liveness_verdict live",
+        orca=obs("D1", worktree_path="/wt/a/" if with_worktree else None),
+        lifecycle="running",
+        health="ok",
+        result="unknown",
+    )
+    return result_of(ctx, [row], worktrees=wts)
+
+
+def test_json_keeps_every_key_written_before_issue_706(ctx):
+    payload = report.to_json(detail_result(ctx, "x/issue-1", FORK), ctx, "/r.md")
+    assert _survives(PRE_706_TOP, payload) == []
+    assert payload["schema_version"] == 1
+    assert type(payload["schema_version"]) is int
+    assert all(_survives(PRE_706_ROW, r) == [] for r in payload["rows"])
+    assert all(_survives(PRE_706_WORKTREE, w) == [] for w in payload["worktrees"])
+    assert set(payload) == set(PRE_706_TOP)  # no new top-level key
+    assert payload["worktrees"][0]["branch"] == "x/issue-1"
+    assert payload["worktrees"][0]["origin_repo"] == FORK
+
+
+@pytest.mark.parametrize(
+    ("branch", "origin", "number", "url"),
+    [
+        (
+            "ironbelly/issue-706",
+            FORK,
+            706,
+            "https://github.com/ironbellyorg/ironclaude/issues/706",
+        ),
+        (
+            "issue-706-words",
+            FORK,
+            706,
+            "https://github.com/ironbellyorg/ironclaude/issues/706",
+        ),
+        (
+            "ironbelly/issue-706-plan",
+            FORK,
+            706,
+            "https://github.com/ironbellyorg/ironclaude/issues/706",
+        ),
+        ("main", FORK, None, None),
+        ("feature/x", FORK, None, None),
+        ("ironbelly/issue-706", "superclaude-org/superclaude_framework", 706, None),
+        ("ironbelly/issue-706", None, 706, None),
+        (None, FORK, None, None),
+    ],
+)
+def test_issue_number_comes_from_the_branch_and_a_url_only_for_the_fork(
+    ctx, branch, origin, number, url
+):
+    payload = report.to_json(detail_result(ctx, branch, origin), ctx, "/r.md")
+    detail = payload["rows"][0]["detail"]
+    assert (detail["branch"], detail["origin_repo"]) == (branch, origin)
+    issue = detail["links"]["issue"]
+    if number is None:
+        assert issue is None
+    else:
+        assert issue == {"number": number, "url": url, "basis": "branch name"}
+    assert detail["links"]["pull_request"] is None
+
+
+def test_detail_of_a_row_with_a_worktree_is_complete(ctx):
+    payload = report.to_json(detail_result(ctx, "a/issue-9", FORK), ctx, "/r.md")
+    assert payload["rows"][0]["detail"] == {
+        "worktree_path": "/wt/a/",
+        "branch": "a/issue-9",
+        "origin_repo": FORK,
+        "links": {
+            "issue": {
+                "number": 9,
+                "url": "https://github.com/ironbellyorg/ironclaude/issues/9",
+                "basis": "branch name",
+            },
+            "pull_request": None,
+        },
+        "dimensions": {
+            "lifecycle": "running",
+            "health": "ok",
+            "result": "unknown",
+            "freshness": "unknown",
+        },
+        "summary": "working: liveness_verdict live",
+        "source": {
+            "worktree_path": "orca",
+            "branch": "git",
+            "origin_repo": "git",
+            "links": "derived",
+            "dimensions": "sweep",
+            "summary": "derived",
+        },
+    }
+
+
+def test_a_row_without_a_worktree_has_null_path_branch_origin_and_issue(ctx):
+    payload = report.to_json(detail_result(ctx, with_worktree=False), ctx, "/r.md")
+    detail = payload["rows"][0]["detail"]
+    assert detail["worktree_path"] is None
+    assert detail["branch"] is None
+    assert detail["origin_repo"] is None
+    assert detail["links"] == {"issue": None, "pull_request": None}
+    assert detail["dimensions"] == {
+        "lifecycle": "running",
+        "health": "ok",
+        "result": "unknown",
+        "freshness": "unknown",
+    }
+    assert detail["summary"] == "working: liveness_verdict live"
+    assert set(detail["source"]) == {
+        "worktree_path",
+        "branch",
+        "origin_repo",
+        "links",
+        "dimensions",
+        "summary",
+    }
+    assert json_keys(payload).isdisjoint(
+        {"phase", "approval", "admission", "evidence_packet", "tests_review"}
+    )
+    assert dimension_guard_violations(payload) == []
 
 
 def dimension_cells(text: str) -> dict[str, tuple[str, str, str, str]]:

Reader list reported as the task result (read it in full, it is the evidence for T8.AC7): /home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-134138/artifacts/sweep-json-readers.md. Its contents:
# Readers of the sweep JSON (Task 8 task result)

Found by a search of `src/` and `tests/` for code that parses what `superclaude sweep run` prints (or the `.json` file next to the report): `run_sweep`, `_payload`, `json.loads(result.stdout` and the `report_path`, `schema_version` and `asks` keys.

## Readers in `src/`

- `src/superclaude/cli/asks/relay.py`, `run_sweep` (line 37): the one reader of the JSON on standard output. It reads `asks`, `report_path`, `sources` and `scope`. `src/superclaude/cli/asks/commands.py` (line 53) only passes `relay.run_sweep` through; it does not parse the JSON itself.
- Not readers: `src/superclaude/cli/issue_watch/` (its "sweep" is the issue-watch loop, a different thing, `dispatch.run_sweep`); `src/superclaude/cli/main.py` (only registers `sweep_group`); `src/superclaude/cli/sweep/ledger.py` and `src/superclaude/cli/sweep/commands.py` (the writer, which only dumps the JSON).

## Readers in `tests/`

- `tests/sweep/test_cli_contract.py`: `_run` and `_payload` (the helpers the other sweep test files import), the golden key test, and the JSON-pair tests.
- `tests/sweep/test_report.py`: key-survival, dimension guard, `detail` tests.
- `tests/sweep/test_readonly.py`: reads the published report and its JSON pair.
- `tests/sweep/test_terminal_ask.py`: calls `report.to_json(...)` directly and reads its `asks` list (lines 76, 88, 99 and 105); it does not run the command.
- `tests/sweep/test_ledger_input.py` (11 uses of `json.loads`, `_payload` or `payload[`): imports `_payload` and `_run` from `test_cli_contract.py` and reads the output.
- `tests/sweep/test_project_scope.py` (55 such uses): the same helpers.
- `tests/asks/test_asks.py`: a fake sweep process plus the new real-JSON test, both feeding `relay.run_sweep`.

`tests/sweep/test_asks.py` only tests transcript parsing and is not an output reader.

Delta diff from the previous reviewed tree (empty on the first review): (no product change since the first review; the fix pass added the reader list file below)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T8.AC7 at=tests/sweep/test_ledger_input.py:115 anchor=The task result lists every reader found by search chk=y,n,n,n family=reader-list fix=add test_ledger_input.py and test_project_scope.py and write the list as a file first=A1 origin=new: the implementer's reader list omitted two test files that parse the sweep JSON through the cli contract helpers.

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
