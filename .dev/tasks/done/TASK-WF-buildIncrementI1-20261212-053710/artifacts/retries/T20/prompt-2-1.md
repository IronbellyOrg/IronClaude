dee51d8148d43f3a9f87f318489dad4dae6fa76b
Review one task for spec compliance.

Task brief: ## Task 20: Build the live check verb

Depends on: Task 8, Task 9, Task 18

Extend `iterplan.py` with `live` (wave 10, [REQ 7.5] and design section 8): re-read every planned key with each story's board membership, Iteration value and assignees (the current values `plan-writes` compares), and for each `watcher` story its labels, Pipeline, Status and `Approved` value, the trigger label's latest `labeled` event time, its open blockers (`repos/<owner>/<name>/issues/<number>/dependencies/blocked_by`; a read GitHub refuses is recorded as `unknown`, never as no blocker), the state of each of its `hard` prerequisites in the plan, and each owner's count of open trigger-labelled issues; it reads the watcher facts and the approver rule that `intake` recorded in `facts.json` (Task 8); include the carry-over and ongoing reads; rewrite the plan projection only on change; send the run back to selection on drift (`E-ITER-LIVE-DRIFT`) and make a stale read `E-ITER-LIVE-STALE`. `live` and `plan-writes` are run again before every round of the review of the `plan` target (Task 23). Add cases to `test_ongoing_live.py`.

Acceptance criteria:
- Tests with the fake `gh` show a blocked-by read that fails recorded as `unknown`, an open blocker recorded, a drifted Iteration producing `E-ITER-LIVE-DRIFT`, the per-owner trigger-label count, and an unchanged re-read rewriting nothing.
- `live` performs only read calls (a scan of the calls it makes against the fake transport records no write).

AC ids (source order):
T20.AC1: Tests with the fake `gh` show a blocked-by read that fails recorded as `unknown`, an open blocker recorded, a drifted Iteration producing `E-ITER-LIVE-DRIFT`, the per-owner trigger-label count, and an unchanged re-read rewriting nothing.
T20.AC2: `live` performs only read calls (a scan of the calls it makes against the fake transport records no write).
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
Start sha: dee51d8148d43f3a9f87f318489dad4dae6fa76b
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
index cf8e4704a..eebca5317 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
@@ -517,6 +517,39 @@
         "pairs"
       ],
       "closed": {}
+    },
+    "live-read.tsv": {
+      "path": "live/<stamp>.tsv",
+      "columns": [
+        "key",
+        "state",
+        "assignees",
+        "board_value",
+        "labels",
+        "watcher",
+        "pipeline",
+        "status",
+        "approved",
+        "approver_rule",
+        "trigger_labeled_at",
+        "open_blockers",
+        "blocker_read",
+        "hard_prereqs"
+      ],
+      "closed": {
+        "state": [
+          "open",
+          "closed"
+        ],
+        "watcher": [
+          "yes",
+          "no"
+        ],
+        "blocker_read": [
+          "ok",
+          "unknown"
+        ]
+      }
     }
   },
   "not_built": [
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 5528d45e3..9d30445bc 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -30,6 +30,7 @@ from lib import (  # noqa: E402
     config,
     intake,
     links,
+    live,
     mapcheck,
     planrecord,
     render,
@@ -929,5 +930,45 @@ def _check_map(ctx: Ctx) -> Result:
 register("check map", _check_map, 7)
 
 
+def _live_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--require-fresh", action="store_true", dest="require_fresh",
+                   help="read nothing: refuse (exit 4, E-ITER-LIVE-STALE) when the map, the rulings or apply-plan.tsv changed after the last live read")
+
+
+def _live(ctx: Ctx) -> Result:
+    """Wave 10: a fresh read-only look at GitHub, the plan projection `live/plan-facts.tsv` (rewritten only on change) and the full read.
+    Drift from what the plan stands on is E-ITER-LIVE-DRIFT (exit 1)."""
+    if ctx.args.require_fresh:
+        reason = live.stale_reason(ctx.run)
+        if reason:
+            return Result("failed", 4, {"code": "E-ITER-LIVE-STALE", "message": reason}, errors=[f"E-ITER-LIVE-STALE: {reason}"])
+        return Result("ok", 0, {"fresh": "yes"})
+    cfg, facts = ctx.config(), _facts(ctx)
+    if not ctx.run.p("keys.tsv").is_file():
+        return _no_snapshot()
+    stamp = ctx.now.strftime("%Y%m%dT%H%M%SZ")
+    n = 1
+    while ctx.run.p("live", f"{stamp}.json").exists():
+        n += 1
+        stamp = f"{ctx.now.strftime('%Y%m%dT%H%M%SZ')}-{n}"
+    try:
+        got = live.read(ctx.run, cfg, facts, ghmod.Gh(cfg), stamp)
+    except snapshot.SnapshotError as exc:
+        return Result("failed", 1, {"code": exc.code, "message": exc.message}, errors=[f"{exc.code}: {exc.message}"])
+    keys = [r["key"] for r in got["rows"]]
+    baseline = live.previous_projection(ctx.run)
+    lines = live.drift(baseline if baseline is not None else live.snapshot_projection(ctx.run, keys), got["rows"], got["new_issues"])
+    files, changed = live.write(ctx.run, got, stamp, state.iso(ctx.now), lines)
+    kv = {"keys": len(keys), "watchers": sum(d["watcher"] == "yes" for d in got["detail"]), "blockers_unknown": sum(r["blocker_read"] == "unknown" for r in got["rows"]),
+          "changed": "yes" if changed else "no"}
+    if lines:
+        return Result("failed", 1, {"code": "E-ITER-LIVE-DRIFT", "drift": len(lines), "first": lines[0], **kv},
+                      errors=[f"E-ITER-LIVE-DRIFT: {m}" for m in lines], outputs=files)
+    return Result("ok", 0, {"drift": 0, **kv}, outputs=files)
+
+
+register("live", _live, 10, _live_args)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
new file mode 100644
index 000000000..b829816b1
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -0,0 +1,220 @@
+"""Wave 10, `live` (REQ 7.5, design 8): the read-only live check.
+
+`live` makes one fresh read of GitHub in memory (the same read as `pull`, then `ongoing` and `carryover` on it), keeps the plan projection
+`live/plan-facts.tsv` (state, assignees, board value, milestone, open blockers, pull requests, carry, picked-up: no stamps), and writes the full
+read `live/<stamp>.tsv` and `.json` (never a wave input). It rewrites the projection only when its bytes change. A difference from what the
+plan was built on is drift (`E-ITER-LIVE-DRIFT`). Every call it makes is a read: the gh wrapper refuses a write, and the tests scan the calls.
+"""
+from __future__ import annotations
+
+import hashlib
+import json
+
+from . import cards, rulings, selection, snapshot, state, tables
+from . import gh as ghmod
+from . import keys as keymod
+
+SCHEMA = "iteration-plan-live/1"
+FACT_COLUMNS = ["key", "state", "assignees", "board_value", "milestone", "open_blockers", "blocker_read", "pull_requests", "carry", "picked_up", "evidence"]
+DRIFT_COLUMNS = [c for c in FACT_COLUMNS if c != "evidence"]
+NOT_ON_BOARD = "(not on the board)"          # board membership is part of the projection: no item, and an item with no Iteration, differ
+NO_ITERATION = "(no iteration)"
+
+
+# ---------------------------------------------------------------- the planned keys and the projection
+def planned_keys(run: state.Run, cfg: dict, issue_rows: list) -> list:
+    """Every key of the plan (the map, else the selection) and every open issue whose assignee set holds a `left` login."""
+    keys: set = set()
+    mp = run.p("plan", "map.json")
+    if mp.is_file():
+        keys |= set(json.loads(mp.read_text(encoding="utf-8")).get("stories", {}))
+    elif run.p("plan", "selection.tsv").is_file():
+        keys |= {r["key"] for r in tables.read(run.p("plan", "selection.tsv")) if r["in_out"] == "in"}
+    left = {p["login"].lower() for p in cfg["people"] if p["status"] == "left"}
+    keys |= {r["key"] for r in issue_rows if left & {a.lower() for a in r["assignees"].split(",") if a}}
+    return sorted(keys, key=keymod.parse_key)
+
+
+def projection(keys: list, issues: dict, board: dict, blocked: list, ongoing: dict, carry: set) -> list:
+    """One row per key: the values the plan stands on. The same function reads the snapshot and the fresh read, so they compare."""
+    open_by: dict = {}
+    unknown: set = set()
+    for b in blocked:
+        if b["blocker_state"] == "unknown":
+            unknown.add(b["key"])
+        elif b["blocker"] and b["blocker_state"] == "open":
+            open_by.setdefault(b["key"], []).append(b["blocker"])
+    rows = []
+    for k in keys:
+        issue, og = issues.get(k), ongoing.get(k, {})
+        item = board.get(k)
+        rows.append({"key": k, "state": "open" if issue else "closed", "assignees": (issue or {}).get("assignees", ""),
+                     "board_value": NOT_ON_BOARD if item is None else (item.get("iteration") or NO_ITERATION), "milestone": (issue or {}).get("milestone", ""),
+                     "open_blockers": ",".join(sorted(open_by.get(k, []), key=keymod.parse_key)) if issue else "",
+                     "blocker_read": "unknown" if k in unknown else "ok", "pull_requests": og.get("pull_requests", ""),
+                     "carry": "yes" if k in carry else "no", "picked_up": "yes" if og.get("picked_up") == "picked-up" else "no", "evidence": og.get("evidence", "")})
+    return rows
+
+
+def snapshot_projection(run: state.Run, keys: list) -> list:
+    """The projection of what the plan was built on: the wave 1 files."""
+    def by_key(name):
+        return {r["key"]: r for r in tables.read(run.p(name))} if run.p(name).is_file() else {}
+
+    blocked = tables.read(run.p("blocked-by.tsv")) if run.p("blocked-by.tsv").is_file() else []
+    return projection(keys, by_key("issues.tsv"), by_key("board.tsv"), blocked, by_key("ongoing.tsv"), set(by_key("carryover.tsv")))
+
+
+def drift(old: list, new: list, new_issues: list) -> list:
+    """The differences between two projections, one line each, as the session would read them."""
+    was = {r["key"]: r for r in old}
+    out = []
+    for r in new:
+        before = was.get(r["key"])
+        if before is None:
+            out.append(f"{r['key']}: not in the earlier read")
+            continue
+        for c in DRIFT_COLUMNS[1:]:
+            if before[c] != r[c]:
+                out.append(f"{r['key']}: {c} was {before[c] or 'empty'} and is {r[c] or 'empty'}")
+    out += [f"{k}: opened since the snapshot" for k in new_issues]
+    return out
+
+
+# ---------------------------------------------------------------- the extra reads of the watcher stories
+def hard_edges(run: state.Run) -> list:
+    """(story, prerequisite) for every `hard` edge of the plan: the same sources `select` reads (cards, `buckets.md`, link report rows,
+    open blocked-by links and `dependency` rulings)."""
+    card_map: dict = {}
+    for f in sorted(run.p("cards").glob("batch-*.md")) if run.p("cards").is_dir() else []:
+        card_map.update(cards.parse_cards(f.read_text(encoding="utf-8")))
+    return selection.collect_hard(run, card_map, rulings.read_all(run))
+
+
+def route_of(run: state.Run, cfg: dict, assignment: dict, key: str) -> str:
+    ruled = rulings.latest(run, "launch", key)
+    if ruled:
+        return ruled["value"]
+    person = next((p for p in cfg["people"] if p["id"] == (assignment.get(key) or {}).get("person")), None)
+    return (person or {}).get("launch", "watcher")
+
+
+def trigger_time(g: ghmod.Gh, repo: str, number: int, label: str) -> str:
+    """The time of the latest `labeled` event of the trigger label, `unknown` when the read is refused."""
+    try:
+        pages = g.api_json(f"repos/{repo}/issues/{int(number)}/events?per_page=100", paginate=True) or []
+    except ghmod.GhError:
+        return "unknown"
+    events = [e for page in pages for e in (page if isinstance(page, list) else [page])]
+    times = [str(e.get("created_at", "")) for e in events if e.get("event") == "labeled" and (e.get("label") or {}).get("name") == label]
+    return max(times) if times else ""
+
+
+def approved_value(issue: dict, field: str) -> str:
+    """The value of the organization issue field `Approved` on one issue, read the way the watcher reads it: the `issue_field_values` of the
+    issue payload, each with an `issue_field_name` and a `single_select_option`. `unknown` when the payload carries no such list."""
+    values = issue.get("issue_field_values")
+    if not isinstance(values, list):
+        return "unknown"
+    for e in values:
+        if e.get("issue_field_name") == field:
+            return str((e.get("single_select_option") or {}).get("name") or "")
+    return ""
+
+
+def owner_counts(cfg: dict, out: dict, label: str) -> dict:
+    """Each person's open issues that carry the trigger label (the watcher's readiness read)."""
+    labelled = [r for r in out["issues"] if label in [x for x in r["labels"].split(",") if x]]
+    return {p["id"]: sum(1 for r in labelled if p["login"].lower() in {a.lower() for a in r["assignees"].split(",") if a}) for p in cfg["people"]}
+
+
+# ---------------------------------------------------------------- the verb
+def read(run: state.Run, cfg: dict, facts: dict, g: ghmod.Gh, stamp: str) -> dict:
+    """Everything `live` reads and derives; nothing is written here."""
+    out = snapshot.pull(g, cfg, facts, stamp)
+    ongoing = {r["key"]: r for r in snapshot.ongoing_rows(g, cfg, facts, out["json"])}
+    carry = {r["key"] for r in snapshot.carryover_rows(g, cfg, facts, out["json"], out["board"])}
+    issues = {r["key"]: r for r in out["issues"]}
+    board = {b["key"]: b for b in out["board"]}
+    in_scope = {r["key"] for r in cfg["repositories"] if r["in_scope"]}
+    keys = planned_keys(run, cfg, out["issues"])
+    rows = projection(keys, issues, board, out["blocked_by"], ongoing, carry)
+    known_before = {r["key"] for r in tables.read(run.p("keys.tsv"))} if run.p("keys.tsv").is_file() else set()
+    new_issues = sorted((r["key"] for r in out["keys"] if keymod.parse_key(r["key"])[0] in in_scope and r["key"] not in known_before), key=keymod.parse_key)
+    release = (facts.get("release") or {})
+    label = release.get("trigger_label", "")
+    assignment = {r["key"]: r for r in tables.read(run.p("plan", "assignment.tsv"))} if run.p("plan", "assignment.tsv").is_file() else {}
+    edges = hard_edges(run)
+    fields = {(f["key"], f["field"]): f["value"] for f in out["fields"]}
+    pipeline_f = (cfg.get("release") or {}).get("pipeline_field", "")
+    approved_f = (cfg.get("release") or {}).get("approved_field", "")
+    ready = {k: bool((facts["repositories"].get(k) or {}).get("watched") and (facts["repositories"].get(k) or {}).get("watcher_ready")) for k in in_scope}
+    rules = {k: str((facts["repositories"].get(k) or {}).get("approver_rule", "")) for k in in_scope}
+    detail = []
+    for r in rows:
+        k = r["key"]
+        issue = issues.get(k)
+        watcher = bool(issue) and bool(label) and ready.get(keymod.parse_key(k)[0], False) and route_of(run, cfg, assignment, k) == "watcher"
+        repo = next((c["repo"] for c in cfg["repositories"] if c["key"] == keymod.parse_key(k)[0]), "")
+        number = keymod.parse_key(k)[1]
+        has_label = bool(issue) and label in [x for x in issue["labels"].split(",") if x]
+        detail.append({
+            "key": k, "state": r["state"], "assignees": r["assignees"], "board_value": r["board_value"], "labels": (issue or {}).get("labels", ""),
+            "watcher": "yes" if watcher else "no", "pipeline": fields.get((k, pipeline_f), "") if watcher else "",
+            "status": (board.get(k) or {}).get("status", "") if watcher else "",
+            "approved": approved_value(out["json"]["issues.json"][k], approved_f) if watcher and approved_f else "",
+            "approver_rule": rules.get(keymod.parse_key(k)[0], ""),
+            "trigger_labeled_at": trigger_time(g, repo, number, label) if watcher and has_label else "",
+            "open_blockers": r["open_blockers"], "blocker_read": r["blocker_read"],
+            "hard_prereqs": ",".join(f"{b}:{'open' if b in issues else 'closed'}" for a, b in edges if a == k)})
+    return {"rows": rows, "detail": detail, "new_issues": new_issues, "owner_counts": owner_counts(cfg, out, label) if label else {}}
+
+
+def _digest(run: state.Run) -> dict:
+    """What the plan stood on when the read was made: a later build or ruling makes the read stale."""
+    def sha(path):
+        return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else ""
+
+    return {"map": sha(run.p("plan", "map.json")), "rulings": sha(run.p("rulings.tsv")), "apply_plan": sha(run.p("apply-plan.tsv"))}
+
+
+def write(run: state.Run, result: dict, stamp: str, now_iso: str, drift_lines: list) -> tuple:
+    """Write the full read and, only when its bytes change, the plan projection. Returns (files written, projection changed)."""
+    folder = run.p("live")
+    folder.mkdir(exist_ok=True)
+    tables.write(folder / f"{stamp}.tsv", result["detail"], "live-read.tsv")
+    (folder / f"{stamp}.json").write_text(json.dumps({
+        "schema": SCHEMA, "stamp": stamp, "read_at": now_iso, "owner_trigger_counts": result["owner_counts"], "opened_since_snapshot": result["new_issues"],
+        "drift": drift_lines, "plan_digest": _digest(run)}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
+    files = [f"live/{stamp}.tsv", f"live/{stamp}.json"]
+    target = folder / "plan-facts.tsv"
+    changed = tables.write(target, result["rows"], "plan-facts.tsv")                # False and untouched when the bytes are the same
+    if changed:
+        files.append("live/plan-facts.tsv")
+    return files, changed
+
+
+def previous_projection(run: state.Run) -> list | None:
+    p = run.p("live", "plan-facts.tsv")
+    return tables.read(p) if p.is_file() else None
+
+
+def reads_in_order(run: state.Run) -> list:
+    """The full-read files, oldest first: by stamp, and by the number after it when two reads share a second."""
+    def order(f):
+        base, _, n = f.stem.partition("-")
+        return base, int(n or 1)
+
+    return sorted(run.p("live").glob("*.json"), key=order) if run.p("live").is_dir() else []
+
+
+def stale_reason(run: state.Run) -> str | None:
+    """`E-ITER-LIVE-STALE`: the newest live read is missing, or the map, the rulings or `apply-plan.tsv` changed after it."""
+    reads = reads_in_order(run)
+    if not reads:
+        return "there is no live read: run live first"
+    last = json.loads(reads[-1].read_text(encoding="utf-8"))
+    now = _digest(run)
+    changed = [k for k in now if last.get("plan_digest", {}).get(k) != now[k]]
+    return f"{', '.join(changed)} changed after the last live read: run live again" if changed else None
+
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index e4c4dfce8..62debea11 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -246,6 +246,20 @@ def pull_authors(run: state.Run, ongoing: dict) -> dict:
     return out
 
 
+def collect_hard(run: state.Run, card_map: dict, all_rulings: list) -> list:
+    """(story, prerequisite) for every `hard` edge of the plan: the cards, the Dependencies of `buckets.md`, the link report rows, the open
+    blocked-by links and the approver's `dependency` rulings. `select` and `live` both read the plan's hard edges through this one function."""
+    hard = [(k, d) for k, c in card_map.items() for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none")) if KEY.fullmatch(d)]
+    if run.p("plan", "buckets.md").is_file():
+        sections = themes.split_sections(run.p("plan", "buckets.md").read_text(encoding="utf-8"))
+        edges, _bad = themes.parse_dependencies(sections.get("Dependencies", ""))
+        hard += [(e["from"], e["to"]) for e in edges if e["kind"] == "hard" and e["to"]]
+    hard += [(r["from_key"], r["to_key"]) for r in _read(run, "plan", "link-dependencies.tsv") if r["kind"] == "hard"]
+    hard += [(r["key"], r["blocker"]) for r in _read(run, "blocked-by.tsv") if r["blocker"] and r["blocker_state"] == "open"]
+    hard += [(r["key"], r["value"].strip()) for r in all_rulings if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip())]
+    return sorted(set(hard))
+
+
 def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
     manifest = {m["key"] for m in tables.read(run.p("manifest.tsv"))}
     keys_rows = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
@@ -262,21 +276,16 @@ def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
     for p in _read(run, "parents.tsv"):
         if state_of.get(p["child"]) == "open":
             children.setdefault(p["parent"], []).append(p["child"])
-    hard = [(k, d) for k, c in card_map.items() for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none")) if KEY.fullmatch(d)]
+    hard = collect_hard(run, card_map, all_rulings)
     theme_of: dict = {}
     if run.p("plan", "buckets.md").is_file():
         sections = themes.split_sections(run.p("plan", "buckets.md").read_text(encoding="utf-8"))
         for t in themes.parse_themes(sections.get("Themes", "")):
             for k in t["rows"]:
                 theme_of[k] = t["name"]
-        edges, _bad = themes.parse_dependencies(sections.get("Dependencies", ""))
-        hard += [(e["from"], e["to"]) for e in edges if e["kind"] == "hard" and e["to"]]
-    hard += [(r["from_key"], r["to_key"]) for r in _read(run, "plan", "link-dependencies.tsv") if r["kind"] == "hard"]
-    hard += [(r["key"], r["blocker"]) for r in _read(run, "blocked-by.tsv") if r["blocker"] and r["blocker_state"] == "open"]
-    hard += [(r["key"], r["value"].strip()) for r in all_rulings if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip())]
     ongoing = {r["key"]: r for r in _read(run, "ongoing.tsv")}
     return Inputs(
         cfg=cfg, rows=rows, board=board, issues={r["key"]: r for r in _read(run, "issues.tsv")}, children=children, cards=card_map,
         ongoing=ongoing, authors=pull_authors(run, ongoing), rulings=all_rulings,
         ending=(facts.get("ending_iteration") or {}).get("title"), target=(facts.get("iteration") or {}).get("title"),
-        hard_edges=sorted(set(hard)), theme_of=theme_of, live_access=facts.get("people_access") or {}, state_of=state_of)
+        hard_edges=hard, theme_of=theme_of, live_access=facts.get("people_access") or {}, state_of=state_of)
diff --git a/tests/skills/iteration_plan/snapworld.py b/tests/skills/iteration_plan/snapworld.py
index 6956d1c92..5e98c2737 100644
--- a/tests/skills/iteration_plan/snapworld.py
+++ b/tests/skills/iteration_plan/snapworld.py
@@ -52,6 +52,7 @@ class World:
         self.comments = {}
         self.branches = {"sample-org/web": [], "sample-org/docs": []}
         self.blocked = {}       # (repo, number) -> list, or None for a refused read
+        self.events = {}        # (repo, number) -> issue events, or None for a refused read
         self.board = []
         self.board_total = None
         self.counts = {}        # name -> int or [int, ...]
@@ -94,6 +95,10 @@ class World:
         if m:
             got = self.blocked.get((m.group(1), int(m.group(2))), [])
             return gh.Result(0, json.dumps(got)) if got is not None else gh.Result(1, "", "gh: Forbidden (HTTP 403)")
+        m = re.match(r"repos/([^/]+/[^/?]+)/issues/(\d+)/events\?", path)
+        if m and paged:
+            got = self.events.get((m.group(1), int(m.group(2))), [])
+            return gh.Result(0, json.dumps([got])) if got is not None else gh.Result(1, "", "gh: Forbidden (HTTP 403)")
         return gh.Result(1, "", f"fake: no answer for {path}")
 
     def branch_calls(self):
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
index c9e99916f..e7fcbd069 100644
--- a/tests/skills/iteration_plan/test_ongoing_live.py
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -3,7 +3,7 @@
 Every branch string here is built from the fixture config's pattern (or the fixture identity file's), never typed."""
 import iterplan  # noqa: E402
 import pytest
-from lib import snapshot, state, tables  # noqa: E402
+from lib import live, snapshot, state, tables  # noqa: E402
 
 from .snapworld import World, issue, item, make_run, pr  # noqa: E402
 
@@ -86,3 +86,183 @@ def test_rows_equal_the_open_in_scope_issues_with_the_fixed_columns(world, tmp_p
     assert set(rows) == {"WEB-12", "WEB-123", "WEB-13"}                                   # DOCS is out of scope
     assert all(list(r) == tables.schema("ongoing.tsv")["columns"] for r in rows.values())
     assert state.latest(run, "ongoing", 1)["status"] == "ok"
+
+
+# ---------------------------------------------------------------- live (wave 10): a read-only look, the projection, drift
+import json  # noqa: E402
+
+TRIGGER = "issue-watch:trigger"                 # the label of the fixture config's release block
+
+
+@pytest.fixture
+def live_box(world, tmp_path, monkeypatch, capsys):
+    run = make_run(tmp_path, world, monkeypatch)
+    facts = json.loads(run.p("facts.json").read_text())
+    facts["release"] = {"trigger_label": TRIGGER}
+    facts["repositories"]["WEB"].update(watched=True, watcher_ready=True, approver_rule="yes")
+    facts["repositories"]["DOCS"].update(watched=False, watcher_ready=False, approver_rule="not-applicable")
+    run.p("facts.json").write_text(json.dumps(facts))
+    owner = json.loads(run.p("config.lock.json").read_text())["people"][0]["id"]
+    for verb in ("pull", "carryover", "ongoing"):                                  # the wave 1 files the plan was built on
+        assert iterplan.main([verb, "--run", str(run.path), "--session", "s1"]) == 0
+        capsys.readouterr()
+    run.p("plan").mkdir(exist_ok=True)
+    cols = {"in_out": "in", "reason": "ready", "detail": "", "fit": "ready", "size": "S", "priority": "Medium", "theme": "T", "title": "t"}
+    tables.write(run.p("plan", "selection.tsv"), [{"key": k, **cols} for k in ("WEB-12", "WEB-13")])
+    tables.write(run.p("plan", "assignment.tsv"), [{"key": k, "person": owner, "rule": "theme-owner", "theme": "T", "split_rule": "", "start_check": "no", "detail": ""}
+                                                    for k in ("WEB-12", "WEB-13")])
+    return run
+
+
+def run_live(run, capsys, *extra):
+    code = iterplan.main(["live", "--run", str(run.path), "--session", "s1", *extra])
+    lines = [ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")]
+    assert len(lines) == 1
+    return code, lines[0]
+
+
+def facts_rows(run):
+    return {r["key"]: r for r in tables.read(run.p("live", "plan-facts.tsv"))}
+
+
+def test_a_live_read_with_nothing_changed_exits_0_and_an_unchanged_re_read_rewrites_nothing(live_box, capsys):
+    code, line = run_live(live_box, capsys)
+    assert code == 0 and "drift=0" in line and "changed=yes" in line
+    assert sorted(facts_rows(live_box)) == ["WEB-12", "WEB-13"] and facts_rows(live_box)["WEB-12"]["assignees"] == "lou-sample"
+    before = live_box.p("live", "plan-facts.tsv").stat().st_mtime_ns
+    code, line = run_live(live_box, capsys)
+    assert code == 0 and "changed=no" in line and live_box.p("live", "plan-facts.tsv").stat().st_mtime_ns == before
+    assert len(list(live_box.p("live").glob("*.json"))) == 2                 # each read keeps its own full read; the projection stays put
+
+
+def test_a_blocked_by_read_that_fails_is_unknown_and_an_open_blocker_is_recorded(world, live_box, capsys):
+    world.blocked[("sample-org/web", 12)] = None
+    code, _line = run_live(live_box, capsys)
+    assert facts_rows(live_box)["WEB-12"]["blocker_read"] == "unknown" and facts_rows(live_box)["WEB-12"]["open_blockers"] == ""
+    assert code == 1                                                           # the snapshot read it as fine: a read that is now unknown is a change
+    world.blocked[("sample-org/web", 12)] = []
+    world.blocked[("sample-org/web", 13)] = [{"number": 12, "state": "open", "repository": {"full_name": "sample-org/web"}}]
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and "E-ITER-LIVE-DRIFT" in line
+    assert facts_rows(live_box)["WEB-13"]["open_blockers"] == "WEB-12" and facts_rows(live_box)["WEB-12"]["blocker_read"] == "ok"
+
+
+def test_a_drifted_iteration_a_closed_issue_and_a_new_issue_are_live_drift(world, live_box, capsys):
+    world.board[0] = item(12, "sample-org/web", "Iteration 5")
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and "E-ITER-LIVE-DRIFT" in line and "board_value was Iteration 3 and is Iteration 5" in line
+    assert facts_rows(live_box)["WEB-12"]["board_value"] == "Iteration 5"      # the projection moves, so wave 5 and wave 10 go stale
+    world.issues["sample-org/web"] = [i for i in world.issues["sample-org/web"] if i["number"] != 13] + [issue(14)]
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and facts_rows(live_box)["WEB-13"]["state"] == "closed"
+    assert "WEB-14: opened since the snapshot" in json.loads(live.reads_in_order(live_box)[-1].read_text())["drift"]
+
+
+def test_a_live_read_that_matches_the_last_one_after_a_drift_is_clean(world, live_box, capsys):
+    world.board[0] = item(12, "sample-org/web", "Iteration 5")
+    assert run_live(live_box, capsys)[0] == 1
+    code, line = run_live(live_box, capsys)                                     # nothing moved since the read that saw the drift
+    assert code == 0 and "changed=no" in line
+
+
+def test_the_watcher_fields_the_trigger_time_the_approved_value_and_each_owners_trigger_count(world, live_box, capsys):
+    labelled = world.issues["sample-org/web"]
+    for i in labelled:
+        if i["number"] in (12, 13):
+            i["labels"] = [{"name": TRIGGER}]
+    world.events[("sample-org/web", 12)] = [{"event": "labeled", "label": {"name": TRIGGER}, "created_at": "2026-12-10T10:00:00Z"},
+                                            {"event": "labeled", "label": {"name": "other"}, "created_at": "2026-12-11T10:00:00Z"},
+                                            {"event": "labeled", "label": {"name": TRIGGER}, "created_at": "2026-12-11T09:00:00Z"}]
+    world.events[("sample-org/web", 13)] = None
+    for i in labelled:                                                         # the watcher's shape: issue_field_values on the issue payload
+        if i["number"] == 12:
+            i["issue_field_values"] = [{"issue_field_name": "Approved", "single_select_option": {"name": "Yes"}}]
+        if i["number"] == 13:
+            i["issue_field_values"] = [{"issue_field_name": "Other", "single_select_option": {"name": "x"}}]
+    code, line = run_live(live_box, capsys)
+    assert code == 0 and "watchers=2" in line
+    stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
+    full = {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}
+    assert full["WEB-12"]["trigger_labeled_at"] == "2026-12-11T09:00:00Z" and full["WEB-12"]["approved"] == "Yes" and full["WEB-12"]["watcher"] == "yes"
+    assert full["WEB-13"]["trigger_labeled_at"] == "unknown" and full["WEB-13"]["approved"] == ""       # a list without the field: not approved
+    assert full["WEB-12"]["approver_rule"] == "yes"
+    counts = json.loads(stamp_file.with_suffix(".json").read_text())["owner_trigger_counts"]
+    assert counts["lou"] == 1 and sum(counts.values()) == 1                      # only issue 12 is assigned to a configured person
+
+
+def test_a_story_on_the_manual_route_or_in_an_unwatched_repository_is_not_a_watcher_story(world, live_box, capsys):
+    owner = json.loads(live_box.p("config.lock.json").read_text())["people"][0]["id"]
+    tables.append(live_box.p("rulings.tsv"), {"id": "R1", "time": "t", "kind": "launch", "key": "WEB-13", "before": "", "value": "manual", "reason": "r",
+                                               "source": "s", "by": owner, "supersedes": ""})
+    run_live(live_box, capsys)
+    stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
+    full = {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}
+    assert full["WEB-13"]["watcher"] == "no" and full["WEB-12"]["watcher"] == "yes"
+
+
+def test_the_hard_prerequisites_of_a_story_are_read_with_their_state(world, live_box, capsys):
+    tables.write(live_box.p("plan", "link-dependencies.tsv"), [{"from_key": "WEB-13", "to_key": "WEB-12", "kind": "hard", "scope": "", "condition": "", "evidence": "e"},
+                                                               {"from_key": "WEB-13", "to_key": "WEB-99", "kind": "hard", "scope": "", "condition": "", "evidence": "e"}])
+    run_live(live_box, capsys)
+    stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
+    assert {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-13"]["hard_prereqs"] == "WEB-12:open,WEB-99:closed"
+
+
+def test_live_only_reads(world, live_box, capsys):
+    world.calls.clear()
+    run_live(live_box, capsys)
+    assert world.calls
+    for args in world.calls:
+        text = " ".join(args)
+        assert not {"-X", "--method", "--input"} & set(args) and "mutation" not in text
+        if "graphql" not in args:
+            assert not {"-f", "-F", "--field", "--raw-field"} & set(args)
+
+
+def test_a_stale_read_is_e_iter_live_stale_and_exit_4(live_box, capsys):
+    code, line = run_live(live_box, capsys, "--require-fresh")
+    assert code == 4 and "E-ITER-LIVE-STALE" in line                            # no read yet
+    assert run_live(live_box, capsys)[0] == 0
+    assert run_live(live_box, capsys, "--require-fresh")[0] == 0
+    live_box.p("plan", "map.json").write_text("{}", encoding="utf-8")           # a later build
+    code, line = run_live(live_box, capsys, "--require-fresh")
+    assert code == 4 and "map changed" in line
+    assert run_live(live_box, capsys)[0] in (0, 1)
+    assert run_live(live_box, capsys, "--require-fresh")[0] == 0
+
+
+def test_an_issue_payload_without_field_values_reads_approved_as_unknown(world, live_box, capsys):
+    world.issues["sample-org/web"][0]["labels"] = [{"name": TRIGGER}]            # no issue_field_values key at all: the endpoint did not serve it
+    run_live(live_box, capsys)
+    stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
+    assert {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-12"]["approved"] == "unknown"
+
+
+def test_a_watched_repository_that_is_not_watcher_ready_has_no_watcher_stories(world, live_box, capsys):
+    facts = json.loads(live_box.p("facts.json").read_text())
+    facts["repositories"]["WEB"]["watcher_ready"] = False
+    live_box.p("facts.json").write_text(json.dumps(facts))
+    code, line = run_live(live_box, capsys)
+    assert code == 0 and "watchers=0" in line
+    stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
+    assert {r["watcher"] for r in tables.read(stamp_file, "live-read.tsv")} == {"no"}
+
+
+def test_board_membership_is_part_of_the_projection(world, live_box, capsys):
+    world.board[0] = item(12, "sample-org/web", "")                              # on the board with no Iteration value
+    world.board[0]["fieldValues"]["nodes"] = []
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and "board_value was Iteration 3 and is (no iteration)" in line and facts_rows(live_box)["WEB-12"]["board_value"] == "(no iteration)"
+    world.board = [b for b in world.board if b["content"]["number"] != 12]       # off the board altogether
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and facts_rows(live_box)["WEB-12"]["board_value"] == "(not on the board)"
+
+
+def test_hard_prerequisites_come_from_the_same_sources_as_the_plan(world, live_box, capsys):
+    live_box.p("plan", "buckets.md").write_text("## Features\n\n## Themes\n\n## Dependencies\n- WEB-13 -> WEB-12 | hard | - | - | the card says so\n", encoding="utf-8")
+    owner = json.loads(live_box.p("config.lock.json").read_text())["people"][0]["id"]
+    tables.append(live_box.p("rulings.tsv"), {"id": "R1", "time": "t", "kind": "dependency", "key": "WEB-13", "before": "", "value": "WEB-99", "reason": "r",
+                                               "source": "s", "by": owner, "supersedes": ""})
+    run_live(live_box, capsys)
+    stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
+    assert {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-13"]["hard_prereqs"] == "WEB-12:open,WEB-99:closed"


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
index 2ca062870..eebca5317 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
@@ -530,6 +530,7 @@
         "pipeline",
         "status",
         "approved",
+        "approver_rule",
         "trigger_labeled_at",
         "open_blockers",
         "blocker_read",
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index daf033c71..b829816b1 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -9,16 +9,16 @@ from __future__ import annotations
 
 import hashlib
 import json
-import re
 
-from . import cards, rulings, snapshot, state, tables
+from . import cards, rulings, selection, snapshot, state, tables
 from . import gh as ghmod
 from . import keys as keymod
 
 SCHEMA = "iteration-plan-live/1"
 FACT_COLUMNS = ["key", "state", "assignees", "board_value", "milestone", "open_blockers", "blocker_read", "pull_requests", "carry", "picked_up", "evidence"]
 DRIFT_COLUMNS = [c for c in FACT_COLUMNS if c != "evidence"]
-KEY = re.compile(r"[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*")
+NOT_ON_BOARD = "(not on the board)"          # board membership is part of the projection: no item, and an item with no Iteration, differ
+NO_ITERATION = "(no iteration)"
 
 
 # ---------------------------------------------------------------- the planned keys and the projection
@@ -47,8 +47,9 @@ def projection(keys: list, issues: dict, board: dict, blocked: list, ongoing: di
     rows = []
     for k in keys:
         issue, og = issues.get(k), ongoing.get(k, {})
+        item = board.get(k)
         rows.append({"key": k, "state": "open" if issue else "closed", "assignees": (issue or {}).get("assignees", ""),
-                     "board_value": (board.get(k) or {}).get("iteration", ""), "milestone": (issue or {}).get("milestone", ""),
+                     "board_value": NOT_ON_BOARD if item is None else (item.get("iteration") or NO_ITERATION), "milestone": (issue or {}).get("milestone", ""),
                      "open_blockers": ",".join(sorted(open_by.get(k, []), key=keymod.parse_key)) if issue else "",
                      "blocker_read": "unknown" if k in unknown else "ok", "pull_requests": og.get("pull_requests", ""),
                      "carry": "yes" if k in carry else "no", "picked_up": "yes" if og.get("picked_up") == "picked-up" else "no", "evidence": og.get("evidence", "")})
@@ -82,14 +83,12 @@ def drift(old: list, new: list, new_issues: list) -> list:
 
 # ---------------------------------------------------------------- the extra reads of the watcher stories
 def hard_edges(run: state.Run) -> list:
-    """(story, prerequisite) for every `hard` edge of the plan, read from the files that carry them."""
-    edges = []
+    """(story, prerequisite) for every `hard` edge of the plan: the same sources `select` reads (cards, `buckets.md`, link report rows,
+    open blocked-by links and `dependency` rulings)."""
+    card_map: dict = {}
     for f in sorted(run.p("cards").glob("batch-*.md")) if run.p("cards").is_dir() else []:
-        for k, c in cards.parse_cards(f.read_text(encoding="utf-8")).items():
-            edges += [(k, d) for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none")) if KEY.fullmatch(d)]
-    if run.p("plan", "link-dependencies.tsv").is_file():
-        edges += [(r["from_key"], r["to_key"]) for r in tables.read(run.p("plan", "link-dependencies.tsv")) if r["kind"] == "hard"]
-    return sorted(set(edges))
+        card_map.update(cards.parse_cards(f.read_text(encoding="utf-8")))
+    return selection.collect_hard(run, card_map, rulings.read_all(run))
 
 
 def route_of(run: state.Run, cfg: dict, assignment: dict, key: str) -> str:
@@ -111,20 +110,15 @@ def trigger_time(g: ghmod.Gh, repo: str, number: int, label: str) -> str:
     return max(times) if times else ""
 
 
-def approved_value(g: ghmod.Gh, repo: str, number: int, field: str) -> str:
-    """The value of the organization issue field `Approved` on one issue; `unknown` when the read is refused or not served.
-    UNVERIFIED: the endpoint of the issue field values is read as a GET and its shape is parsed tolerantly."""
-    try:
-        got = g.api_json_optional(f"repos/{repo}/issues/{int(number)}/issue-field-values")
-    except ghmod.GhError:
-        return "unknown"
-    if got is None:
+def approved_value(issue: dict, field: str) -> str:
+    """The value of the organization issue field `Approved` on one issue, read the way the watcher reads it: the `issue_field_values` of the
+    issue payload, each with an `issue_field_name` and a `single_select_option`. `unknown` when the payload carries no such list."""
+    values = issue.get("issue_field_values")
+    if not isinstance(values, list):
         return "unknown"
-    for e in got if isinstance(got, list) else []:
-        name = (e.get("field") or {}).get("name") or e.get("name")
-        if name == field:
-            value = e.get("value")
-            return str(value if value is not None else (e.get("single_select_option") or {}).get("name") or e.get("option_name") or "")
+    for e in values:
+        if e.get("issue_field_name") == field:
+            return str((e.get("single_select_option") or {}).get("name") or "")
     return ""
 
 
@@ -154,12 +148,13 @@ def read(run: state.Run, cfg: dict, facts: dict, g: ghmod.Gh, stamp: str) -> dic
     fields = {(f["key"], f["field"]): f["value"] for f in out["fields"]}
     pipeline_f = (cfg.get("release") or {}).get("pipeline_field", "")
     approved_f = (cfg.get("release") or {}).get("approved_field", "")
-    watched = {k: bool((facts["repositories"].get(k) or {}).get("watched")) for k in in_scope}
+    ready = {k: bool((facts["repositories"].get(k) or {}).get("watched") and (facts["repositories"].get(k) or {}).get("watcher_ready")) for k in in_scope}
+    rules = {k: str((facts["repositories"].get(k) or {}).get("approver_rule", "")) for k in in_scope}
     detail = []
     for r in rows:
         k = r["key"]
         issue = issues.get(k)
-        watcher = bool(issue) and bool(label) and watched.get(keymod.parse_key(k)[0], False) and route_of(run, cfg, assignment, k) == "watcher"
+        watcher = bool(issue) and bool(label) and ready.get(keymod.parse_key(k)[0], False) and route_of(run, cfg, assignment, k) == "watcher"
         repo = next((c["repo"] for c in cfg["repositories"] if c["key"] == keymod.parse_key(k)[0]), "")
         number = keymod.parse_key(k)[1]
         has_label = bool(issue) and label in [x for x in issue["labels"].split(",") if x]
@@ -167,7 +162,8 @@ def read(run: state.Run, cfg: dict, facts: dict, g: ghmod.Gh, stamp: str) -> dic
             "key": k, "state": r["state"], "assignees": r["assignees"], "board_value": r["board_value"], "labels": (issue or {}).get("labels", ""),
             "watcher": "yes" if watcher else "no", "pipeline": fields.get((k, pipeline_f), "") if watcher else "",
             "status": (board.get(k) or {}).get("status", "") if watcher else "",
-            "approved": approved_value(g, repo, number, approved_f) if watcher and approved_f else "",
+            "approved": approved_value(out["json"]["issues.json"][k], approved_f) if watcher and approved_f else "",
+            "approver_rule": rules.get(keymod.parse_key(k)[0], ""),
             "trigger_labeled_at": trigger_time(g, repo, number, label) if watcher and has_label else "",
             "open_blockers": r["open_blockers"], "blocker_read": r["blocker_read"],
             "hard_prereqs": ",".join(f"{b}:{'open' if b in issues else 'closed'}" for a, b in edges if a == k)})
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index e4c4dfce8..62debea11 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -246,6 +246,20 @@ def pull_authors(run: state.Run, ongoing: dict) -> dict:
     return out
 
 
+def collect_hard(run: state.Run, card_map: dict, all_rulings: list) -> list:
+    """(story, prerequisite) for every `hard` edge of the plan: the cards, the Dependencies of `buckets.md`, the link report rows, the open
+    blocked-by links and the approver's `dependency` rulings. `select` and `live` both read the plan's hard edges through this one function."""
+    hard = [(k, d) for k, c in card_map.items() for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none")) if KEY.fullmatch(d)]
+    if run.p("plan", "buckets.md").is_file():
+        sections = themes.split_sections(run.p("plan", "buckets.md").read_text(encoding="utf-8"))
+        edges, _bad = themes.parse_dependencies(sections.get("Dependencies", ""))
+        hard += [(e["from"], e["to"]) for e in edges if e["kind"] == "hard" and e["to"]]
+    hard += [(r["from_key"], r["to_key"]) for r in _read(run, "plan", "link-dependencies.tsv") if r["kind"] == "hard"]
+    hard += [(r["key"], r["blocker"]) for r in _read(run, "blocked-by.tsv") if r["blocker"] and r["blocker_state"] == "open"]
+    hard += [(r["key"], r["value"].strip()) for r in all_rulings if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip())]
+    return sorted(set(hard))
+
+
 def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
     manifest = {m["key"] for m in tables.read(run.p("manifest.tsv"))}
     keys_rows = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
@@ -262,21 +276,16 @@ def load_inputs(run: state.Run, cfg: dict, facts: dict) -> Inputs:
     for p in _read(run, "parents.tsv"):
         if state_of.get(p["child"]) == "open":
             children.setdefault(p["parent"], []).append(p["child"])
-    hard = [(k, d) for k, c in card_map.items() for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none")) if KEY.fullmatch(d)]
+    hard = collect_hard(run, card_map, all_rulings)
     theme_of: dict = {}
     if run.p("plan", "buckets.md").is_file():
         sections = themes.split_sections(run.p("plan", "buckets.md").read_text(encoding="utf-8"))
         for t in themes.parse_themes(sections.get("Themes", "")):
             for k in t["rows"]:
                 theme_of[k] = t["name"]
-        edges, _bad = themes.parse_dependencies(sections.get("Dependencies", ""))
-        hard += [(e["from"], e["to"]) for e in edges if e["kind"] == "hard" and e["to"]]
-    hard += [(r["from_key"], r["to_key"]) for r in _read(run, "plan", "link-dependencies.tsv") if r["kind"] == "hard"]
-    hard += [(r["key"], r["blocker"]) for r in _read(run, "blocked-by.tsv") if r["blocker"] and r["blocker_state"] == "open"]
-    hard += [(r["key"], r["value"].strip()) for r in all_rulings if r["kind"] == "dependency" and KEY.fullmatch(r["value"].strip())]
     ongoing = {r["key"]: r for r in _read(run, "ongoing.tsv")}
     return Inputs(
         cfg=cfg, rows=rows, board=board, issues={r["key"]: r for r in _read(run, "issues.tsv")}, children=children, cards=card_map,
         ongoing=ongoing, authors=pull_authors(run, ongoing), rulings=all_rulings,
         ending=(facts.get("ending_iteration") or {}).get("title"), target=(facts.get("iteration") or {}).get("title"),
-        hard_edges=sorted(set(hard)), theme_of=theme_of, live_access=facts.get("people_access") or {}, state_of=state_of)
+        hard_edges=hard, theme_of=theme_of, live_access=facts.get("people_access") or {}, state_of=state_of)
diff --git a/tests/skills/iteration_plan/snapworld.py b/tests/skills/iteration_plan/snapworld.py
index 17d205abf..5e98c2737 100644
--- a/tests/skills/iteration_plan/snapworld.py
+++ b/tests/skills/iteration_plan/snapworld.py
@@ -53,7 +53,6 @@ class World:
         self.branches = {"sample-org/web": [], "sample-org/docs": []}
         self.blocked = {}       # (repo, number) -> list, or None for a refused read
         self.events = {}        # (repo, number) -> issue events, or None for a refused read
-        self.field_values = {}  # (repo, number) -> organization issue field values, or None for a refused read
         self.board = []
         self.board_total = None
         self.counts = {}        # name -> int or [int, ...]
@@ -100,10 +99,6 @@ class World:
         if m and paged:
             got = self.events.get((m.group(1), int(m.group(2))), [])
             return gh.Result(0, json.dumps([got])) if got is not None else gh.Result(1, "", "gh: Forbidden (HTTP 403)")
-        m = re.match(r"repos/([^/]+/[^/?]+)/issues/(\d+)/issue-field-values$", path)
-        if m:
-            got = self.field_values.get((m.group(1), int(m.group(2))), [])
-            return gh.Result(0, json.dumps(got)) if got is not None else gh.Result(1, "", "gh: Forbidden (HTTP 403)")
         return gh.Result(1, "", f"fake: no answer for {path}")
 
     def branch_calls(self):
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
index 83e803d17..e7fcbd069 100644
--- a/tests/skills/iteration_plan/test_ongoing_live.py
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -99,8 +99,8 @@ def live_box(world, tmp_path, monkeypatch, capsys):
     run = make_run(tmp_path, world, monkeypatch)
     facts = json.loads(run.p("facts.json").read_text())
     facts["release"] = {"trigger_label": TRIGGER}
-    facts["repositories"]["WEB"]["watched"] = True
-    facts["repositories"]["DOCS"]["watched"] = False
+    facts["repositories"]["WEB"].update(watched=True, watcher_ready=True, approver_rule="yes")
+    facts["repositories"]["DOCS"].update(watched=False, watcher_ready=False, approver_rule="not-applicable")
     run.p("facts.json").write_text(json.dumps(facts))
     owner = json.loads(run.p("config.lock.json").read_text())["people"][0]["id"]
     for verb in ("pull", "carryover", "ongoing"):                                  # the wave 1 files the plan was built on
@@ -174,14 +174,18 @@ def test_the_watcher_fields_the_trigger_time_the_approved_value_and_each_owners_
                                             {"event": "labeled", "label": {"name": "other"}, "created_at": "2026-12-11T10:00:00Z"},
                                             {"event": "labeled", "label": {"name": TRIGGER}, "created_at": "2026-12-11T09:00:00Z"}]
     world.events[("sample-org/web", 13)] = None
-    world.field_values[("sample-org/web", 12)] = [{"field": {"name": "Approved"}, "value": "Yes"}]
-    world.field_values[("sample-org/web", 13)] = None
+    for i in labelled:                                                         # the watcher's shape: issue_field_values on the issue payload
+        if i["number"] == 12:
+            i["issue_field_values"] = [{"issue_field_name": "Approved", "single_select_option": {"name": "Yes"}}]
+        if i["number"] == 13:
+            i["issue_field_values"] = [{"issue_field_name": "Other", "single_select_option": {"name": "x"}}]
     code, line = run_live(live_box, capsys)
     assert code == 0 and "watchers=2" in line
     stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
     full = {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}
     assert full["WEB-12"]["trigger_labeled_at"] == "2026-12-11T09:00:00Z" and full["WEB-12"]["approved"] == "Yes" and full["WEB-12"]["watcher"] == "yes"
-    assert full["WEB-13"]["trigger_labeled_at"] == "unknown" and full["WEB-13"]["approved"] == "unknown"
+    assert full["WEB-13"]["trigger_labeled_at"] == "unknown" and full["WEB-13"]["approved"] == ""       # a list without the field: not approved
+    assert full["WEB-12"]["approver_rule"] == "yes"
     counts = json.loads(stamp_file.with_suffix(".json").read_text())["owner_trigger_counts"]
     assert counts["lou"] == 1 and sum(counts.values()) == 1                      # only issue 12 is assigned to a configured person
 
@@ -225,3 +229,40 @@ def test_a_stale_read_is_e_iter_live_stale_and_exit_4(live_box, capsys):
     assert code == 4 and "map changed" in line
     assert run_live(live_box, capsys)[0] in (0, 1)
     assert run_live(live_box, capsys, "--require-fresh")[0] == 0
+
+
+def test_an_issue_payload_without_field_values_reads_approved_as_unknown(world, live_box, capsys):
+    world.issues["sample-org/web"][0]["labels"] = [{"name": TRIGGER}]            # no issue_field_values key at all: the endpoint did not serve it
+    run_live(live_box, capsys)
+    stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
+    assert {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-12"]["approved"] == "unknown"
+
+
+def test_a_watched_repository_that_is_not_watcher_ready_has_no_watcher_stories(world, live_box, capsys):
+    facts = json.loads(live_box.p("facts.json").read_text())
+    facts["repositories"]["WEB"]["watcher_ready"] = False
+    live_box.p("facts.json").write_text(json.dumps(facts))
+    code, line = run_live(live_box, capsys)
+    assert code == 0 and "watchers=0" in line
+    stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
+    assert {r["watcher"] for r in tables.read(stamp_file, "live-read.tsv")} == {"no"}
+
+
+def test_board_membership_is_part_of_the_projection(world, live_box, capsys):
+    world.board[0] = item(12, "sample-org/web", "")                              # on the board with no Iteration value
+    world.board[0]["fieldValues"]["nodes"] = []
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and "board_value was Iteration 3 and is (no iteration)" in line and facts_rows(live_box)["WEB-12"]["board_value"] == "(no iteration)"
+    world.board = [b for b in world.board if b["content"]["number"] != 12]       # off the board altogether
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and facts_rows(live_box)["WEB-12"]["board_value"] == "(not on the board)"
+
+
+def test_hard_prerequisites_come_from_the_same_sources_as_the_plan(world, live_box, capsys):
+    live_box.p("plan", "buckets.md").write_text("## Features\n\n## Themes\n\n## Dependencies\n- WEB-13 -> WEB-12 | hard | - | - | the card says so\n", encoding="utf-8")
+    owner = json.loads(live_box.p("config.lock.json").read_text())["people"][0]["id"]
+    tables.append(live_box.p("rulings.tsv"), {"id": "R1", "time": "t", "kind": "dependency", "key": "WEB-13", "before": "", "value": "WEB-99", "reason": "r",
+                                               "source": "s", "by": owner, "supersedes": ""})
+    run_live(live_box, capsys)
+    stamp_file = [f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][0]
+    assert {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-13"]["hard_prereqs"] == "WEB-12:open,WEB-99:closed"
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:123-128 anchor="src/superclaude/cli/issue_watch/github.py:83-86" chk=n,y,n,n family=approved-read-shape first=start origin=new: the Approved value is read in a shape the watcher does not use
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:84-92 anchor="src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:405-421" chk=n,y,n,n family=hard-edge-sources first=start origin=new: live reads hard prerequisites from fewer sources than the plan
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:157,162 anchor="design-spec.md:323" chk=n,y,n,n family=watcher-route first=start origin=new: a watched repository that is not watcher-ready counts as a watcher story
F1.4 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:138-174 anchor="it reads the watcher facts and the approver rule that `intake` recorded in `facts.json` (Task 8)" chk=n,n,n,y family=approver-rule-unread first=start origin=new: live never reads the approver rule
F1.5 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:50-51 anchor="re-read every planned key with each story's board membership, Iteration value and assignees" chk=n,n,n,y family=board-membership first=start origin=new: not on the board and on the board with no Iteration read the same
Saved-probe re-check hit locations (may be empty): F1.1 to F1.5: recheck live.py (approved_value reads the issue payload shape; hard_edges uses selection.collect_hard; the watcher story needs watched and watcher_ready; the approver_rule column; board_value sentinels for no item and no Iteration), selection.collect_hard (select unchanged in behaviour), the live-read.tsv schema column, and the new and changed tests.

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
