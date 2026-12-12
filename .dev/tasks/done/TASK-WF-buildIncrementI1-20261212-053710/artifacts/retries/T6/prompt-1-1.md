af83a537a7abbf8ee990bc3f1a200088020c1a3c
Review one task for spec compliance.

Task brief: ## Task 6: Build the rulings module

Depends on: Task 1, Task 3, Task 4

Create `<skill>/scripts/lib/rulings.py` (append-only `rulings.tsv`) and `test_rulings.py`. Implement [REQ 7.9] and design sections 7.1 and 7.2: every kind in `data/vocabulary.json`, approver-only kinds recorded only with the approver's quoted words and `--by` checked against the config (`E-ITER-RULING-INVALID`, exit 4 for a missing approver quote), the four kinds `pipeline` (Worktree, Full or Full Submit, never `None`), `release-status` (backlog, research, spec, plan, debug, ready), `launch` (watcher or manual) and `assignee-remove` (a login assigned to the issue its key names), the two kinds `feature` (a configured feature id or `other`, reason `approver-choice`) and `task-merge` (a host task id the brief proposed, reason `small-task`), the `move` kind as a valid approver-only ruling that is only recorded (its Iteration row and addendum are I-3), the retired `assignee-keep` refused, `goal` keyed by person id, and `config-change` rulings. A ruling changes the plan hash and marks its dependent waves stale (a `feature` or `task-merge` ruling resumes at wave 7).

Acceptance criteria:
- `test_rulings.py` shows each kind refusing a value outside its list (a `pipeline` ruling of `None`, an `assignee-remove` naming a login not assigned to that issue, a `feature` ruling naming no configured feature, a `task-merge` ruling naming a host the brief did not propose), a missing approver quote refused, and `assignee-keep` refused; each beside a passing case; a `move` ruling is accepted and recorded.
- Appending a ruling changes the plan hash computed by `state.py`; rulings are never rewritten in place.

AC ids (source order):
T6.AC1: `test_rulings.py` shows each kind refusing a value outside its list (a `pipeline` ruling of `None`, an `assignee-remove` naming a login not assigned to that issue, a `feature` ruling naming no configured feature, a `task-merge` ruling naming a host the brief did not propose), a missing approver quote refused, and `assignee-keep` refused; each beside a passing case; a `move` ruling is accepted and recorded.
T6.AC2: Appending a ruling changes the plan hash computed by `state.py`; rulings are never rewritten in place.
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: af83a537a7abbf8ee990bc3f1a200088020c1a3c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
index 6ecb9f615..dad9015af 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
@@ -354,5 +354,41 @@
   "stub_fill_markers": [
     "{{RF_PLACEHOLDER:name}}",
     "<!-- fill -->"
-  ]
+  ],
+  "ruling_kinds_by_wave": {
+    "5": [
+      "include",
+      "exclude",
+      "move",
+      "umbrella-real-work",
+      "gate",
+      "dependency",
+      "card",
+      "answer"
+    ],
+    "6": [
+      "person",
+      "theme-owner"
+    ],
+    "7": [
+      "feature",
+      "task-merge",
+      "goal",
+      "route",
+      "scope",
+      "note",
+      "start",
+      "assignee-remove",
+      "pipeline",
+      "release-status",
+      "launch",
+      "branch-role"
+    ]
+  },
+  "pipeline_levels_rulable": [
+    "Worktree",
+    "Full",
+    "Full Submit"
+  ],
+  "approver_quote_note": "an approver-only ruling carries the approver's own words in double quotes as its source"
 }
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py
new file mode 100644
index 000000000..305e69971
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py
@@ -0,0 +1,182 @@
+"""Rulings: the append-only rulings.tsv (REQ 7.9, design sections 7.1 and 7.2).
+
+A ruling is one row: id, time, kind, key, before, value, reason, source, by, supersedes. Rows are only appended; a
+correction is a new row that names the one it supersedes. An approver-only kind carries the approver's own quoted words
+as its source and the approver's id as `by`. Every ruling changes the plan hash (rulings.tsv is a plan input) and marks
+the waves that read its kind stale (state.WAVE_INPUTS).
+"""
+from __future__ import annotations
+
+import json
+import re
+from datetime import datetime, timezone
+from pathlib import Path
+
+from . import keys as keymod
+from . import tables
+
+with open(Path(__file__).resolve().parents[2] / "data" / "vocabulary.json", encoding="utf-8") as _fh:
+    VOCAB = json.load(_fh)
+
+KINDS = VOCAB["ruling_kinds"]
+RETIRED = VOCAB["retired_ruling_kinds"]
+APPROVER_ONLY = set(VOCAB["ruling_kinds_approver_only"])
+APPROVER_OR_CITED = set(VOCAB["ruling_kinds_approver_or_cited"])
+STATUS_WORDS = ["backlog", "research", "spec", "plan", "debug", "ready"]
+RE_QUOTE = re.compile(r'["“][^"”]{3,}["”]')
+FILE = "rulings.tsv"
+
+PIPELINE_RULABLE = VOCAB["pipeline_levels_rulable"]
+STORY_KEY_KINDS = {"include", "exclude", "move", "umbrella-real-work", "dependency", "gate", "route", "scope", "note", "start",
+                   "answer", "pipeline", "release-status", "launch", "assignee-remove", "person"}
+
+
+class RulingError(Exception):
+    def __init__(self, message: str, exit_code: int = 2):
+        self.code = "E-ITER-RULING-INVALID"
+        self.message = message
+        self.exit_code = exit_code
+        super().__init__(f"{self.code}: {message}")
+
+
+def _bad(msg: str, exit_code: int = 2):
+    raise RulingError(msg, exit_code)
+
+
+def _person(cfg: dict, pid: str) -> dict | None:
+    return next((p for p in cfg["people"] if p["id"] == pid), None)
+
+
+def _approver(cfg: dict) -> dict:
+    return next(p for p in cfg["people"] if p["role"] == "approver")
+
+
+def path_of(run) -> str:
+    return str(run.p(FILE))
+
+
+def read_all(run) -> list[dict]:
+    p = run.p(FILE)
+    return tables.read(p) if p.exists() else []
+
+
+def list_rulings(run, kind: str | None = None) -> list[dict]:
+    return [r for r in read_all(run) if kind is None or r["kind"] == kind]
+
+
+def latest(run, kind: str, key: str) -> dict | None:
+    hit = None
+    for r in read_all(run):
+        if r["kind"] == kind and r["key"] == key:
+            hit = r
+    return hit
+
+
+def _check_value(cfg: dict, kind: str, key: str, value: str, reason: str, ctx: dict) -> None:
+    people = {p["id"]: p for p in cfg["people"]}
+    if kind in STORY_KEY_KINDS:
+        try:
+            keymod.parse_key(key)
+        except keymod.KeysError as exc:
+            _bad(f"{kind}: key {key!r} is not a story key ({exc.message})")
+    if kind == "pipeline":
+        if value == "None":
+            _bad("pipeline: the level None is refused: a Ready item with no level never starts")
+        if value not in PIPELINE_RULABLE:
+            _bad(f"pipeline: {value!r} is not one of {PIPELINE_RULABLE}")
+    elif kind == "release-status":
+        if value not in STATUS_WORDS:
+            _bad(f"release-status: {value!r} is not one of {STATUS_WORDS}")
+    elif kind == "launch":
+        if value not in VOCAB["launch_routes"]:
+            _bad("launch: the value must be watcher or manual")
+    elif kind == "assignee-remove":
+        assigned = [a.lower() for a in ctx.get("assignees", {}).get(key, [])]
+        if value.lower() not in assigned:
+            _bad(f"assignee-remove: {value!r} is not a login assigned to the issue {key} names")
+    elif kind == "feature":
+        ids = [f["id"] for f in cfg["features"]] + [VOCAB["feature_other_id"]]
+        if not key.strip():
+            _bad("feature: the key must name a theme")
+        if value not in ids:
+            _bad(f"feature: {value!r} is not a configured feature id or other")
+        if reason != "approver-choice":
+            _bad("feature: the closed reason of this ruling is approver-choice")
+    elif kind == "task-merge":
+        hosts = ctx.get("proposed_merges", {})
+        if hosts.get(key) != value:
+            _bad(f"task-merge: {value!r} is not the host the brief proposed for task {key}")
+        if reason != "small-task":
+            _bad("task-merge: the one closed reason of this ruling is small-task")
+    elif kind == "person":
+        p = people.get(value)
+        if p is None or p["status"] != "active":
+            _bad(f"person: {value!r} is not an active person")
+        cands = ctx.get("candidates", {}).get(key)
+        if cands is not None and value not in cands:
+            _bad(f"person: {value!r} is not a candidate for {key}")
+    elif kind == "theme-owner":
+        if not key.strip():
+            _bad("theme-owner: the key must name a theme")
+        if value not in people or people[value]["status"] != "active":
+            _bad(f"theme-owner: {value!r} is not an active person")
+    elif kind == "goal":
+        if key not in people:
+            _bad("goal: the key is a person id")
+        if not value.strip():
+            _bad("goal: the value is the goal text")
+    elif kind == "branch-role":
+        repo_key, _, role = key.partition(":")
+        if repo_key not in {r["key"] for r in cfg["repositories"]} or role not in VOCAB["branch_roles"]:
+            _bad("branch-role: the key is <repository key>:<daily|staging|release>")
+        if not value.strip():
+            _bad("branch-role: the value is the branch name")
+    elif kind == "gate":
+        head = value.split(":", 1)[0].strip()
+        if head not in VOCAB["card_gate_kinds"]:
+            _bad(f"gate: the value starts with one of {VOCAB['card_gate_kinds']}")
+    elif kind == "card":
+        field = key.partition(":")[2]
+        if field not in VOCAB["card_fields"]:
+            _bad("card: the key is <story key>:<card field>")
+    elif kind == "move":
+        if not value.strip():
+            _bad("move: the value names the iteration or person the story moves to")
+    elif kind in ("dependency", "route", "scope", "note", "start", "answer", "config-change", "include", "exclude"):
+        if kind in ("dependency", "route", "scope", "note", "start", "answer", "config-change") and not value.strip():
+            _bad(f"{kind}: a value is required")
+
+
+def add(run, cfg: dict, kind: str, key: str, value: str, reason: str, source: str, by: str | None = None, ctx: dict | None = None,
+        supersedes: str = "", now: datetime | None = None) -> dict:
+    """Append one ruling; returns the row. Refuses with E-ITER-RULING-INVALID (exit 2; exit 4 for a missing approver quote)."""
+    ctx = ctx or {}
+    if kind in RETIRED:
+        _bad(f"{kind} is retired: nothing is removed without an assignee-remove ruling")
+    if kind not in KINDS:
+        _bad(f"{kind!r} is not a ruling kind")
+    for name, val in (("key", key), ("reason", reason), ("source", source)):
+        if not (val or "").strip():
+            _bad(f"a ruling needs a {name}")
+    approver = _approver(cfg)["id"]
+    who = by or (approver if kind in APPROVER_ONLY else "session")
+    if who != "session" and _person(cfg, who) is None:
+        _bad(f"--by {who!r} is not a person in the config")
+    if kind in APPROVER_ONLY:
+        if who != approver:
+            _bad(f"{kind} is an approver-only ruling and --by is not the approver")
+        if not RE_QUOTE.search(source):
+            _bad(f"{kind} needs the approver's quoted words as its source", exit_code=4)
+    elif kind in APPROVER_OR_CITED and who == approver and not RE_QUOTE.search(source):
+        _bad(f"{kind} recorded as the approver's needs the approver's quoted words as its source", exit_code=4)
+    _check_value(cfg, kind, key, value or "", reason, ctx)
+    rows = read_all(run)
+    if supersedes and supersedes not in {r["id"] for r in rows}:
+        _bad(f"supersedes {supersedes!r} names no earlier ruling")
+    row = {
+        "id": f"R{len(rows) + 1}", "time": (now or datetime.now(timezone.utc)).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
+        "kind": kind, "key": key, "before": ctx.get("before", ""), "value": value or "", "reason": reason, "source": source,
+        "by": who, "supersedes": supersedes,
+    }
+    tables.append(run.p(FILE), row)
+    return row
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
index de7a8b85d..1787f22d6 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
@@ -236,10 +236,10 @@ WAVE_INPUTS: dict[int, list[str]] = {
     3: CONFIG + _CARDS,
     4: _CARDS + ["plan/buckets.md", "plan/theme-additions/*"],
     5: CONFIG + _CARDS + ["plan/buckets.md", "plan/link-dependencies.tsv", "plan/overlaps.tsv", "plan/same-owner.tsv",
-                          "plan/questions.tsv", "plan/connected.tsv", "carryover.tsv", "ongoing.tsv", "live/plan-facts.tsv", "rulings.tsv"],
-    6: CONFIG + _CARDS + ["plan/selection.tsv", "plan/same-owner.tsv", "ongoing.tsv", "rulings.tsv"],
+                          "plan/questions.tsv", "plan/connected.tsv", "carryover.tsv", "ongoing.tsv", "live/plan-facts.tsv", "@rulings:5"],
+    6: CONFIG + _CARDS + ["plan/selection.tsv", "plan/same-owner.tsv", "ongoing.tsv", "@rulings:6"],
     7: CONFIG + ["plan/selection.tsv", "plan/assignment.tsv", "plan/themes.tsv", "plan/link-dependencies.tsv", "plan/overlaps.tsv",
-                 "plan/questions.tsv", "plan/connected.tsv", "issues.tsv", "rulings.tsv"],
+                 "plan/questions.tsv", "plan/connected.tsv", "issues.tsv", "@rulings:7"],
     8: [],
     # waves 9 and 10 read the plan hash inputs, apply-plan.tsv among them, so a later change to that file marks both stale
     9: ["@plan"],
@@ -256,6 +256,16 @@ def wave_input_hash(run: Run, wave: int) -> str:
         if pat == "@plan":
             pairs.extend(plan_inputs(run))
             continue
+        if pat.startswith("@rulings:"):
+            # only the rulings of the kinds that wave reads (vocabulary.json ruling_kinds_by_wave), so a `feature` ruling
+            # marks wave 7 stale and leaves waves 5 and 6 current
+            kinds = VOCAB["ruling_kinds_by_wave"][pat.split(":", 1)[1]]
+            p = run.p("rulings.tsv")
+            if p.is_file():
+                for row in tables.read(p):
+                    if row["kind"] in kinds:
+                        pairs.append((f"rulings:{row['id']}", json.dumps(row, sort_keys=True).encode()))
+            continue
         for f in sorted(run.path.glob(pat)):
             if f.is_file():
                 pairs.append((f.relative_to(run.path).as_posix(), f.read_bytes()))
diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
new file mode 100644
index 000000000..ee26c97f0
--- /dev/null
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -0,0 +1,164 @@
+"""rulings.py: the append-only rulings.tsv and the rule of every ruling kind (REQ 7.9, design sections 7.1 and 7.2)."""
+import sys
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import rulings, state, tables  # noqa: E402
+
+NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
+QUOTE = 'Kim wrote: "yes, put it in"'
+
+
+@pytest.fixture
+def run(tmp_path):
+    return state.create_run(tmp_path / "runs", "Iteration 4", NOW, "s1")
+
+
+@pytest.fixture
+def cfg(team_config):
+    return team_config
+
+
+def add(run, cfg, kind, key="WEB-12", value="", reason="because", source=QUOTE, by=None, **kw):
+    return rulings.add(run, cfg, kind, key, value, reason, source, by=by, now=NOW, **kw)
+
+
+def refused(run, cfg, kind, exit_code=2, **kw):
+    with pytest.raises(rulings.RulingError) as ei:
+        add(run, cfg, kind, **kw)
+    assert ei.value.code == "E-ITER-RULING-INVALID" and ei.value.exit_code == exit_code, ei.value.message
+    return ei.value
+
+
+# ---------------------------------------------------------------- the kinds named in the task, each beside a passing case
+def test_pipeline_ruling_refuses_none_and_accepts_the_three_levels(run, cfg):
+    err = refused(run, cfg, "pipeline", value="None")
+    assert "None" in err.message
+    refused(run, cfg, "pipeline", value="Sideways")
+    refused(run, cfg, "pipeline", key="12", value="Full")  # a bare number is no story key
+    for level in ("Worktree", "Full", "Full Submit"):
+        assert add(run, cfg, "pipeline", value=level)["value"] == level
+
+
+def test_release_status_and_launch_rulings(run, cfg):
+    for bad in ("implement", "in-progress", "done", "Ready"):
+        refused(run, cfg, "release-status", value=bad)
+    for good in ("backlog", "research", "spec", "plan", "debug", "ready"):
+        add(run, cfg, "release-status", value=good)
+    refused(run, cfg, "launch", value="auto")
+    for good in ("watcher", "manual"):
+        add(run, cfg, "launch", value=good)
+
+
+def test_assignee_remove_names_a_login_assigned_to_that_issue(run, cfg):
+    ctx = {"assignees": {"WEB-12": ["old-login", "kim-sample"]}}
+    refused(run, cfg, "assignee-remove", value="someone-else", ctx=ctx)
+    refused(run, cfg, "assignee-remove", key="WEB-13", value="old-login", ctx=ctx)
+    assert add(run, cfg, "assignee-remove", value="OLD-LOGIN", ctx=ctx)["value"] == "OLD-LOGIN"
+
+
+def test_feature_ruling_names_a_configured_feature_or_other_with_the_closed_reason(run, cfg):
+    refused(run, cfg, "feature", key="Invoice fixes", value="nonsense", reason="approver-choice")
+    refused(run, cfg, "feature", key="Invoice fixes", value="payments", reason="because")
+    assert add(run, cfg, "feature", key="Invoice fixes", value="payments", reason="approver-choice")["kind"] == "feature"
+    assert add(run, cfg, "feature", key="Odd theme", value="other", reason="approver-choice")["value"] == "other"
+
+
+def test_task_merge_names_the_host_the_brief_proposed(run, cfg):
+    ctx = {"proposed_merges": {"payments-lou": "payments-kim"}}
+    refused(run, cfg, "task-merge", key="payments-lou", value="payments-other", reason="small-task", ctx=ctx)
+    refused(run, cfg, "task-merge", key="payments-zed", value="payments-kim", reason="small-task", ctx=ctx)
+    refused(run, cfg, "task-merge", key="payments-lou", value="payments-kim", reason="because", ctx=ctx)
+    assert add(run, cfg, "task-merge", key="payments-lou", value="payments-kim", reason="small-task", ctx=ctx)["kind"] == "task-merge"
+
+
+def test_a_missing_approver_quote_is_refused_with_exit_4_beside_a_quoted_one(run, cfg):
+    err = refused(run, cfg, "pipeline", exit_code=4, value="Full", source="the approver agreed")
+    assert "quoted words" in err.message
+    # an empty source is exit 2 (a ruling needs a source); a non-empty one without the approver's quotes is exit 4
+    refused(run, cfg, "include", exit_code=2, source="")
+    assert add(run, cfg, "pipeline", value="Full", source='Kim said "Full is fine for this"')["by"] == "kim"
+
+
+def test_the_approver_must_be_by_for_an_approver_only_kind(run, cfg):
+    refused(run, cfg, "pipeline", value="Full", by="lou")
+    refused(run, cfg, "pipeline", value="Full", by="nobody")
+    assert add(run, cfg, "pipeline", value="Full", by="kim")["by"] == "kim"
+
+
+def test_assignee_keep_is_retired_and_unknown_kinds_are_refused(run, cfg):
+    err = refused(run, cfg, "assignee-keep", value="x")
+    assert "retired" in err.message
+    refused(run, cfg, "nonsense", value="x")
+
+
+def test_move_is_a_valid_approver_only_ruling_that_is_only_recorded(run, cfg):
+    row = add(run, cfg, "move", value="Iteration 5")
+    assert row["kind"] == "move" and row["by"] == "kim"
+    assert tables.read(run.path / "rulings.tsv")[0]["kind"] == "move"
+    refused(run, cfg, "move", value="")
+    refused(run, cfg, "move", value="Iteration 5", by="lou")
+
+
+def test_session_kinds_need_no_approver_quote_but_a_source(run, cfg):
+    row = add(run, cfg, "route", value="continue the open pull request", source="finding F3")
+    assert row["by"] == "session"
+    refused(run, cfg, "route", value="x", source="")
+    refused(run, cfg, "route", value="")
+    assert add(run, cfg, "goal", key="kim", value="Ship the planning skill", source="session")["key"] == "kim"
+    refused(run, cfg, "goal", key="nobody", value="x")
+
+
+def test_person_theme_owner_gate_card_branch_role_rules(run, cfg):
+    refused(run, cfg, "person", value="nobody", source="finding F1")
+    assert add(run, cfg, "person", value="lou", source="finding F1")["value"] == "lou"
+    refused(run, cfg, "person", value="kim", source="finding F1", ctx={"candidates": {"WEB-12": ["lou"]}})
+    refused(run, cfg, "theme-owner", key="A theme", value="nobody")
+    add(run, cfg, "theme-owner", key="A theme", value="kim")
+    refused(run, cfg, "gate", value="stuck")
+    add(run, cfg, "gate", value="hold: waits for the owner", source="finding F2")
+    refused(run, cfg, "card", key="WEB-12:nonsense", value="x", source="finding F2")
+    add(run, cfg, "card", key="WEB-12:size", value="M", source="finding F2")
+    refused(run, cfg, "branch-role", key="WEB:main", value="x")
+    refused(run, cfg, "branch-role", key="NOPE:daily", value="x")
+    assert add(run, cfg, "branch-role", key="WEB:staging", value="stage-line")["by"] == "kim"
+
+
+# ---------------------------------------------------------------- the file: append only, ids, before, supersedes, plan hash
+def test_rows_get_sequential_ids_before_and_supersedes(run, cfg):
+    r1 = add(run, cfg, "launch", value="manual", ctx={"before": "watcher"})
+    r2 = add(run, cfg, "launch", value="watcher", supersedes=r1["id"])
+    assert (r1["id"], r2["id"]) == ("R1", "R2") and r1["before"] == "watcher" and r2["supersedes"] == "R1"
+    with pytest.raises(rulings.RulingError, match="supersedes"):
+        add(run, cfg, "launch", value="manual", supersedes="R99")
+    assert [r["id"] for r in rulings.list_rulings(run)] == ["R1", "R2"]
+    assert rulings.latest(run, "launch", "WEB-12")["id"] == "R2"
+    assert [r["id"] for r in rulings.list_rulings(run, "launch")] == ["R1", "R2"]
+
+
+def test_appending_a_ruling_changes_the_plan_hash_and_never_rewrites_a_row(run, cfg):
+    h0 = state.plan_hash(run)
+    add(run, cfg, "launch", value="manual")
+    h1 = state.plan_hash(run)
+    assert h1 != h0
+    first_bytes = (run.path / "rulings.tsv").read_bytes()
+    add(run, cfg, "launch", value="watcher")
+    after = (run.path / "rulings.tsv").read_bytes()
+    assert after.startswith(first_bytes) and state.plan_hash(run) != h1
+    assert after.count(b"\n") == first_bytes.count(b"\n") + 1  # one new line, nothing rewritten
+
+
+def test_a_feature_or_task_merge_ruling_resumes_at_wave_7(run, cfg, monkeypatch):
+    for rel in ("config.lock.json", "plan/selection.tsv", "plan/assignment.tsv"):
+        (run.path / rel).parent.mkdir(parents=True, exist_ok=True)
+        (run.path / rel).write_text(rel)
+    for w, v in {5: "select", 6: "assign", 7: "check map"}.items():
+        state.write_receipt(run, v, w, "ok")
+    monkeypatch.setattr(state, "ENDS", {w: (lambda r: True) for w in range(14)})
+    assert state.next_wave(run)[0] is None
+    add(run, cfg, "feature", key="Invoice fixes", value="payments", reason="approver-choice")
+    assert state.next_wave(run)[0] == 7
diff --git a/tests/skills/iteration_plan/test_state.py b/tests/skills/iteration_plan/test_state.py
index bb794fe6c..d37a45224 100644
--- a/tests/skills/iteration_plan/test_state.py
+++ b/tests/skills/iteration_plan/test_state.py
@@ -139,9 +139,10 @@ def test_plan_hash_reads_only_the_fenced_body_of_handoff_files(tmp_path):
 def run_with_every_wave_recorded(tmp_path):
     run = make_run(tmp_path)
     for rel in ("config.lock.json", "keys.tsv", "carryover.tsv", "ongoing.tsv", "plan/buckets.md", "plan/selection.tsv",
-                "plan/assignment.tsv", "plan/themes.tsv", "plan/map.json", "issues.tsv", "rulings.tsv", "cards/batch-01.md",
+                "plan/assignment.tsv", "plan/themes.tsv", "plan/map.json", "issues.tsv", "cards/batch-01.md",
                 "apply-plan.tsv", "live/plan-facts.tsv"):
         put(run, rel, rel)
+    tables.write(run.path / "rulings.tsv", [])  # a valid, empty rulings file
     verbs = {0: "intake", 1: "pull", 2: "check cards", 3: "check buckets", 4: "check links", 5: "select", 6: "assign",
              7: "check map", 9: "check qa", 10: "brief"}
     for w, v in verbs.items():
@@ -165,8 +166,25 @@ def test_a_changed_input_marks_that_wave_and_every_later_wave_stale(tmp_path):
     run = run_with_every_wave_recorded(tmp_path)
     put(run, "cards/batch-01.md", "a card changed")
     assert state.stale_waves(run) == [3, 4, 5, 6, 7, 9, 10]
-    put(run, "rulings.tsv", "a ruling changed")
-    assert state.stale_waves(run)[0] == 3
+
+
+def ruling(rid, kind):
+    return {"id": rid, "time": "t", "kind": kind, "key": "k", "before": "", "value": "v", "reason": "r", "source": "s", "by": "kim", "supersedes": ""}
+
+
+def test_a_ruling_marks_only_the_waves_that_read_its_kind_stale(tmp_path, monkeypatch):
+    for kind, first in (("include", 5), ("person", 6), ("feature", 7), ("task-merge", 7)):
+        run = run_with_every_wave_recorded(tmp_path / kind)
+        tables.append(run.path / "rulings.tsv", ruling("R1", kind))
+        stale = state.stale_waves(run)
+        assert stale[0] == first and all(w not in stale for w in range(0, first)), (kind, stale)
+        assert 9 in stale and 10 in stale  # the plan hash covers rulings.tsv whole
+    monkeypatch.setattr(state, "ENDS", {w: (lambda r: True) for w in range(14)})
+    run = run_with_every_wave_recorded(tmp_path / "resume")
+    tables.append(run.path / "rulings.tsv", ruling("R1", "feature"))
+    assert state.next_wave(run)[0] == 7  # a feature or task-merge ruling resumes at wave 7
+    tables.append(run.path / "rulings.tsv", ruling("R2", "note"))  # a kind no wave 5 or 6 reads: still wave 7
+    assert state.next_wave(run)[0] == 7
 
 
 def test_resume_continues_at_the_first_unfinished_or_stale_wave(tmp_path, monkeypatch):


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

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
