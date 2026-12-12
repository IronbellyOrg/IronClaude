c35639747083b05fc32ee4b2614ec36faf8a1288
Review one task for spec compliance.

Task brief: ## Task 21: Build the write plan

Depends on: Task 6, Task 20

Extend `iterplan.py` with `plan-writes` and create `test_never_overwrite.py` (planning cases) and `test_release_order.py` (rule cases). Implement design sections 7.1 and 11.1 on the read side only: for each story the launch route (the owner's `people[].launch`, changed by a `launch` ruling, forced `manual` when its repository is not `watched` or not watcher-ready, or when the story is deferred by the trigger-label cap of 80 per owner from `thresholds.json`), the Status word (`release.status_word` or a `release-status` ruling, never a refused word, written only from empty or `Backlog`), and the Pipeline level by the seven rules in order (a `pipeline` ruling; `Full Submit` only by ruling; plan-approval need from card gate or architecture change gives `Worktree`; bug gives `Full`; a `Complex` or `L` or `XL` feature gives `Worktree`; any other feature gives `Full`; unreadable facts give `Worktree`, checked before the bug rule; never `None`), each with its closed reason. `apply-plan.tsv` carries one row per write intent of the ten kinds with the fourteen columns, planned only for a piece not set yet, plus one re-read row (`observed before` equal to `desired`) for each of the other pieces already at the planned value, plus one `left-alone` row for each piece set to another value with `blocks approved` `yes` or `no` (the assignee, the Pipeline including `None` and the Status block `Approved`; the Iteration does not), plus an `assignee-remove` row only from an approver's `assignee-remove` ruling with the assignee judged on the set that remains after the ruled removals (the owner's add planned after them when nobody remains). An issue already approved gets none of the four watcher pieces (no label, Pipeline, Status or `approved` row), not a re-read row for `Approved`. No Iteration write over a set value is planned in I-1, a recorded `move` ruling included (its row and addendum are I-3). A story gets no `approved` row, and is listed as "start left to a person", when any of these holds: a left-alone value that blocks `Approved`, its planned Status is `backlog` (the Status word is `backlog` by config or ruling; the story keeps its watcher route and the brief says so), an open blocker, an `after-dependency` story with an open prerequisite, a failed blocker read, a writer-owned story, or a repository whose approver rule is not `yes`. A selected story whose Iteration is left alone (carried over, or `owner-added` with another iteration on the board) is named in `escalations` with "move <key> to <iteration> on the board; otherwise the next plan selects it out as `other-iteration`". `plan-writes` writes only `apply-plan.tsv`, rewrites it only when an input changed (a repeat run with unchanged inputs leaves it byte-equal) and plans `blocked-by` kinds never in I-1.

Acceptance criteria:
- `test_never_overwrite.py` shows, for each of board add, Iteration, assignee, trigger label, Pipeline and Status: a piece not set yet is planned, a piece at the planned value gets a re-read row and nothing to write, a piece set to another value gets a `left-alone` row with the right `blocks approved` value, each beside a passing case; an issue already approved gets none of the four watcher pieces and no re-read row for `Approved`; a `pipeline` or `release-status` ruling naming the set value makes it a re-read row; a leaving person's story with no ruling keeps the old login, gets no `approved` row and is listed with "ruling `assignee-remove` would clear it", and with an `assignee-remove` ruling gets the ruled removal then the owner's add and an `approved` row; a recorded `move` ruling yields no Iteration write over a set value; the carried-over and `owner-added` escalation lines appear beside a story whose Iteration was empty.
- `test_release_order.py` holds one case per Pipeline rule and per closed reason, the Status-only-from-empty-or-`Backlog` rule, a story with planned Status `backlog` getting no `approved` row, `None` never planned, the launch-route forcing rules, the 81st trigger-labelled story of one owner deferred, and a repository whose approver rule is `no` or `unknown` and a writer-owned story each getting no `approved` row.
- `apply-plan.tsv` has exactly the fourteen columns of `data/tsv-schemas.json`, and a second `plan-writes` run on unchanged inputs leaves the file byte-equal.

AC ids (source order):
T21.AC1: `test_never_overwrite.py` shows, for each of board add, Iteration, assignee, trigger label, Pipeline and Status: a piece not set yet is planned, a piece at the planned value gets a re-read row and nothing to write, a piece set to another value gets a `left-alone` row with the right `blocks approved` value, each beside a passing case; an issue already approved gets none of the four watcher pieces and no re-read row for `Approved`; a `pipeline` or `release-status` ruling naming the set value makes it a re-read row; a leaving person's story with no ruling keeps the old login, gets no `approved` row and is listed with "ruling `assignee-remove` would clear it", and with an `assignee-remove` ruling gets the ruled removal then the owner's add and an `approved` row; a recorded `move` ruling yields no Iteration write over a set value; the carried-over and `owner-added` escalation lines appear beside a story whose Iteration was empty.
T21.AC2: `test_release_order.py` holds one case per Pipeline rule and per closed reason, the Status-only-from-empty-or-`Backlog` rule, a story with planned Status `backlog` getting no `approved` row, `None` never planned, the launch-route forcing rules, the 81st trigger-labelled story of one owner deferred, and a repository whose approver rule is `no` or `unknown` and a writer-owned story each getting no `approved` row.
T21.AC3: `apply-plan.tsv` has exactly the fourteen columns of `data/tsv-schemas.json`, and a second `plan-writes` run on unchanged inputs leaves the file byte-equal.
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
Start sha: c35639747083b05fc32ee4b2614ec36faf8a1288
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
index eebca5317..8f83affa4 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
@@ -531,6 +531,7 @@
         "status",
         "approved",
         "approver_rule",
+        "complexity",
         "trigger_labeled_at",
         "open_blockers",
         "blocker_read",
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index e4f35604a..35642c770 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -42,6 +42,7 @@ from lib import (  # noqa: E402
     themes,
     workers,
     workmap,
+    writeplan,
 )
 from lib import gh as ghmod  # noqa: E402
 from lib.branches import BranchError  # noqa: E402
@@ -932,7 +933,7 @@ register("check map", _check_map, 7)
 
 def _live_args(p: argparse.ArgumentParser) -> None:
     p.add_argument("--require-fresh", action="store_true", dest="require_fresh",
-                   help="read nothing: refuse (exit 4, E-ITER-LIVE-STALE) when the map, the rulings or apply-plan.tsv changed after the last live read")
+                   help="read nothing: refuse (exit 4, E-ITER-LIVE-STALE) when the map or the rulings changed after the last live read")
 
 
 def _live(ctx: Ctx) -> Result:
@@ -974,5 +975,32 @@ def _live(ctx: Ctx) -> Result:
 register("live", _live, 10, _live_args)
 
 
+def _plan_writes(ctx: Ctx) -> Result:
+    """Wave 10: `apply-plan.tsv`, planned from the newest live read (read side only; nothing is written to GitHub). Rewritten only when its bytes change."""
+    cfg, facts = ctx.config(), _facts(ctx)
+    if not ctx.run.p("plan", "map.json").is_file():
+        return Result("failed", 1, {"message": "there is no map: run build map first"}, errors=["no plan/map.json"])
+    reason = live.stale_reason(ctx.run)
+    if reason:
+        return Result("failed", 4, {"code": "E-ITER-LIVE-STALE", "message": reason}, errors=[f"E-ITER-LIVE-STALE: {reason}"])
+    newest = live.reads_in_order(ctx.run)[-1]
+    rows = {r["key"]: r for r in tables.read(newest.with_suffix(".tsv"), "live-read.tsv")}
+    counts = json.loads(newest.read_text(encoding="utf-8")).get("owner_trigger_counts", {})
+    inp = writeplan.load_inputs(ctx.run, cfg, facts, rows, counts)
+    absent = sorted(set(inp.stories) - set(rows))
+    if absent:
+        return Result("failed", 1, {"message": f"the live read does not cover {absent[0]}: run live again"}, errors=[f"{k} is not in the live read" for k in absent])
+    plan = writeplan.build(inp)
+    changed = tables.write(ctx.run.p("apply-plan.tsv"), plan.rows)
+    kinds = [writeplan.classify(r) for r in plan.rows]
+    return Result("ok", 0, {"rows": len(plan.rows), "writes": kinds.count("write"), "re_read": kinds.count("re-read"), "left_alone": kinds.count("left-alone"),
+                            "approved_rows": sum(r["kind"] == "approved" for r in plan.rows), "start_left": len(plan.start_left), "deferred": len(plan.deferred),
+                            "changed": "yes" if changed else "no"},
+                  outputs=["apply-plan.tsv"], extra={"escalations": plan.escalations, "start_left": plan.start_left, "deferred": plan.deferred})
+
+
+register("plan-writes", _plan_writes, 10)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index 8f190412b..910f20c69 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -19,6 +19,7 @@ FACT_COLUMNS = ["key", "state", "assignees", "board_value", "milestone", "open_b
 DRIFT_COLUMNS = [c for c in FACT_COLUMNS if c != "evidence"]
 NOT_ON_BOARD = "(not on the board)"          # board membership is part of the projection: no item, and an item with no Iteration, differ
 NO_ITERATION = "(no iteration)"
+COMPLEXITY_FIELD = "Complexity"               # the organization issue field the Pipeline rule reads, as `approved_value` reads Approved
 
 
 # ---------------------------------------------------------------- the planned keys and the projection
@@ -168,6 +169,7 @@ def read(run: state.Run, cfg: dict, facts: dict, g: ghmod.Gh, stamp: str) -> dic
             "status": (board.get(k) or {}).get("status", "") if watcher else "",
             "approved": approved_value(out["json"]["issues.json"][k], approved_f) if watcher and approved_f else "",
             "approver_rule": rules.get(keymod.parse_key(k)[0], ""),
+            "complexity": approved_value(out["json"]["issues.json"][k], COMPLEXITY_FIELD) if issue else "",
             "trigger_labeled_at": trigger_time(g, repo, number, label) if watcher and has_label else "",
             "open_blockers": r["open_blockers"], "blocker_read": r["blocker_read"],
             "hard_prereqs": ",".join(f"{b}:{'open' if b in issues else 'closed'}" for a, b in edges if a == k)})
@@ -179,7 +181,7 @@ def _digest(run: state.Run) -> dict:
     def sha(path):
         return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else ""
 
-    return {"map": sha(run.p("plan", "map.json")), "rulings": sha(run.p("rulings.tsv")), "apply_plan": sha(run.p("apply-plan.tsv"))}
+    return {"map": sha(run.p("plan", "map.json")), "rulings": sha(run.p("rulings.tsv"))}
 
 
 def write(run: state.Run, result: dict, stamp: str, now_iso: str, drift_lines: list) -> tuple:
@@ -213,7 +215,7 @@ def reads_in_order(run: state.Run) -> list:
 
 
 def stale_reason(run: state.Run) -> str | None:
-    """`E-ITER-LIVE-STALE`: the newest live read is missing, or the map, the rulings or `apply-plan.tsv` changed after it."""
+    """`E-ITER-LIVE-STALE`: the newest live read is missing, or the map or the rulings changed after it."""
     reads = reads_in_order(run)
     if not reads:
         return "there is no live read: run live first"
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
new file mode 100644
index 000000000..c21d95edf
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
@@ -0,0 +1,258 @@
+"""Wave 10, `plan-writes` (design 7.1 and 11.1, read side only): `apply-plan.tsv`, one row per write the release would make.
+
+A row is one of three things, told apart by its columns and never by a Status line:
+ - a write: `observed before` differs from `desired` and is a value the release may write over (empty; for the Status also `Backlog`);
+ - a re-read: `observed before` equals `desired`, so `apply` reads the piece again and writes nothing;
+ - a left-alone row: the piece is set to another value (`blocks approved` is `yes` or `no`); `apply` never writes it.
+The skill never overwrites a set value (D27). Nothing here reaches GitHub; the facts come from the live read and the run's files.
+"""
+from __future__ import annotations
+
+import hashlib
+import json
+from dataclasses import dataclass, field
+from pathlib import Path
+
+from . import keys as keymod
+from . import rulings as rulings_mod
+from . import selection, state, tables
+from .live import NO_ITERATION, NOT_ON_BOARD
+
+SKILL_BASE = Path(__file__).resolve().parents[2]
+with open(SKILL_BASE / "data" / "release-pieces.json", encoding="utf-8") as _fh:
+    RELEASE = json.load(_fh)
+with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
+    THRESHOLDS = json.load(_fh)
+
+ORDER = {"board-add": 1, "iteration": 2, "assignee-remove": 3, "assignee-add": 3, "trigger-label": 5, "pipeline": 6, "status": 7, "approved": 8}
+PROJECT_KINDS = ("board-add", "iteration", "pipeline", "status")
+LABEL_CAP = THRESHOLDS["watcher"]["trigger_label_warn_per_login"]
+
+
+@dataclass
+class Inputs:
+    cfg: dict
+    facts: dict
+    stories: dict                                      # key -> story of plan/map.json (owner, rank ...)
+    cards: dict
+    rulings: list
+    live: dict                                         # key -> row of the live read (live-read.tsv)
+    owner_counts: dict                                 # person id -> open trigger-labelled issues now
+    selection_rows: dict                               # key -> selection.tsv row
+    generation: int = 0
+    iteration: str = ""
+
+
+@dataclass
+class Plan:
+    rows: list = field(default_factory=list)
+    start_left: list = field(default_factory=list)     # "<key>: start left to a person: ..."
+    escalations: list = field(default_factory=list)    # what a person must do before the plan is complete
+    deferred: list = field(default_factory=list)       # stories made manual by the trigger-label cap
+
+
+def latest(rows: list, kind: str, key: str):
+    return selection.latest(rows, (kind,), key)
+
+
+def repo_of(inp: Inputs, key: str) -> dict:
+    prefix = keymod.parse_key(key)[0]
+    return next(r for r in inp.cfg["repositories"] if r["key"] == prefix)
+
+
+def person_of(inp: Inputs, key: str) -> dict:
+    return next(p for p in inp.cfg["people"] if p["id"] == inp.stories[key]["owner"])
+
+
+# ---------------------------------------------------------------- route, status, level
+def base_route(inp: Inputs, key: str) -> str:
+    """The route before the cap: the owner's setting, a `launch` ruling over it, and `manual` whatever either says for a repository that is
+    not watched or not watcher-ready."""
+    info = inp.facts["repositories"].get(keymod.parse_key(key)[0]) or {}
+    if not (info.get("watched") and info.get("watcher_ready")) or not inp.cfg.get("release"):
+        return "manual"
+    ruled = latest(inp.rulings, "launch", key)
+    return ruled["value"] if ruled else person_of(inp, key).get("launch", "watcher")
+
+
+def status_word(inp: Inputs, key: str) -> str:
+    ruled = latest(inp.rulings, "release-status", key)
+    return ruled["value"] if ruled else inp.cfg["release"]["status_word"]
+
+
+def pipeline_level(inp: Inputs, key: str) -> tuple:
+    """(level, closed reason): the seven rules of design 7.1, first match wins, `Full Submit` only by ruling, never `None`."""
+    ruled = latest(inp.rulings, "pipeline", key)
+    if ruled:
+        return ruled["value"], "pipeline-ruling"
+    card, live = inp.cards[key], inp.live[key]
+    levels = RELEASE["level_words"]
+    if selection.gate_kind(card) != "none" or card.get("architecture-change", "none") != "none":
+        return levels["worktree"], "needs-plan-approval"
+    if not card.get("kind") or not card.get("size") or live.get("complexity") == "unknown":
+        return levels["worktree"], "facts-unreadable"                                   # checked before the bug rule, as the claim checks unreadable facts first
+    if card["kind"] == "bug-fix":
+        return levels["full"], "bug"
+    if live.get("complexity") == "Complex" or card["size"] in ("L", "XL"):
+        return levels["worktree"], "complex-or-large-feature"
+    return levels["full"], "feature"
+
+
+# ---------------------------------------------------------------- rows
+def action_id(inp: Inputs, key: str, kind: str, desired: str) -> str:
+    return "a-" + hashlib.sha256(f"{inp.generation}|{key}|{kind}|{desired}".encode()).hexdigest()[:10]
+
+
+class _Access:
+    """The one fact `selection.effective_access` reads besides the config: the live access of each person."""
+
+    def __init__(self, inp: Inputs):
+        self.live_access = inp.facts.get("people_access") or {}
+
+
+def make_row(inp: Inputs, key: str, kind: str, field_name: str, desired: str, observed: str, requires: list, reason: str, route: str, blocks: str = "") -> dict:
+    repo = repo_of(inp, key)
+    if kind in PROJECT_KINDS:
+        restricted = {"no": "yes", "yes": "no"}.get(inp.facts.get("project_write", "unknown"), "")      # unknown stays blank
+    else:
+        writer = next(p for p in inp.cfg["people"] if p["id"] == inp.facts["writer"]["person"])
+        restricted = "no" if selection.effective_access(_Access(inp), writer, repo["key"]) == "write" else "yes"
+    return {"action id": action_id(inp, key, kind, desired), "story key": key, "repository": repo["repo"], "issue": str(keymod.parse_key(key)[1]), "kind": kind,
+            "field": field_name, "desired": desired, "observed before": observed, "requires": ",".join(requires), "order": str(ORDER[kind]), "reason": reason,
+            "launch": route, "restricted": restricted, "blocks approved": blocks}
+
+
+def classify(row: dict) -> str:
+    """`left-alone`, `re-read` or `write`."""
+    if row["blocks approved"]:
+        return "left-alone"
+    return "re-read" if row["observed before"] == row["desired"] else "write"
+
+
+def piece(inp: Inputs, key: str, kind: str, field_name: str, desired: str, observed: str, requires: list, reason: str, route: str,
+          writable: tuple = ("",), blocks_if_other: str = "yes") -> dict:
+    """One piece: a write when the current value is one the release may write over, a re-read when it is the planned value, else left alone."""
+    blocks = "" if observed == desired or observed in writable else blocks_if_other
+    return make_row(inp, key, kind, field_name, desired, observed, requires, reason, route, blocks)
+
+
+def story_rows(inp: Inputs, key: str, route: str, plan: Plan) -> list:
+    live, owner = inp.live[key], person_of(inp, key)
+    enabled = inp.cfg.get("writes", {})
+
+    def on(kind: str) -> bool:
+        return enabled.get(kind, True)
+
+    def ids(rows: list) -> list:
+        return [r["action id"] for r in rows]
+
+    rows: list = []
+    board_rows, iter_rows = [], []
+    if on("board-add"):                                                                  # 1
+        onboard = live["board_value"] != NOT_ON_BOARD
+        board_rows = [make_row(inp, key, "board-add", "Project item", "on the board", "on the board" if onboard else "", [], "board", route)]
+    if on("iteration"):                                                                  # 2: a set Iteration is never overwritten in I-1, a `move` ruling included
+        bv = live["board_value"]
+        observed = "" if bv in (NOT_ON_BOARD, NO_ITERATION, "") else bv
+        iter_rows = [piece(inp, key, "iteration", inp.cfg["iteration_field"], inp.iteration, observed, ids(board_rows), "iteration", route, blocks_if_other="no")]
+        if classify(iter_rows[0]) == "left-alone" and inp.selection_rows[key]["reason"] in ("carried-over", "owner-added"):
+            plan.escalations.append(f"{key}: move {key} to {inp.iteration} on the board; otherwise the next plan selects it out as `other-iteration`")
+    rows += board_rows + iter_rows
+
+    now = [a for a in live["assignees"].split(",") if a]                                 # 3: ruled removals first, then the owner's add only when nobody remains
+    ruled = {r["value"].lower() for r in inp.rulings if r["kind"] == "assignee-remove" and r["key"] == key}
+    removals = [make_row(inp, key, "assignee-remove", "assignee", f"without {a}", a, [], "assignee-remove-ruling", route) for a in now if a.lower() in ruled] \
+        if on("assignee-remove") else []                                                 # observed is the login, desired says it is gone: a write, never a re-read
+    remaining = [a for a in now if a.lower() not in ruled]
+    assigns = []
+    if on("assignee-add"):
+        if not remaining:
+            reason = "owner-add-after-ruled-removals" if len(remaining) != len(now) else "owner-add"
+            assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], "", ids(removals), reason, route)]
+        elif [a.lower() for a in remaining] == [owner["login"].lower()]:
+            assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], owner["login"], ids(removals), "owner", route)]   # the configured spelling: GitHub's letter case does not make it a write
+        else:
+            assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], ",".join(remaining), ids(removals), "other-assignee", route, "yes")]
+    rows += removals + assigns
+
+    if route != "watcher":
+        return rows
+    if live["approved"]:                                                                 # already approved, or an approval that cannot be read: none of the four pieces
+        plan.start_left.append(f"{key}: start left to a person: already approved ({'the approval cannot be read' if live['approved'] == 'unknown' else 'approved'}); "
+                               "it gets no label, Pipeline, Status or approved row")
+        return rows
+    label = inp.cfg["release"]["trigger_label"]
+    label_rows = [make_row(inp, key, "trigger-label", "label", label, label if label in live["labels"].split(",") else "", ids(removals + assigns), "trigger-label",
+                           route)] if on("trigger-label") else []
+    level, why = pipeline_level(inp, key)
+    pipe_rows = [piece(inp, key, "pipeline", inp.cfg["release"]["pipeline_field"], level, live["pipeline"], ids(board_rows), why, route)] if on("pipeline") else []
+    word = status_word(inp, key)
+    stat_rows = [piece(inp, key, "status", inp.cfg["release"]["status_field"], RELEASE["status_words"][word], live["status"], ids(pipe_rows), "status", route,
+                       writable=("", "Backlog"))] if on("status") else []
+    rows += label_rows + pipe_rows + stat_rows
+
+    blockers = []                                                                        # the approved row, only when every condition plan-writes can see holds
+    for r in rows:
+        if r["blocks approved"] == "yes":
+            if r["kind"] == "assignee-add":
+                leaving = {p["login"].lower() for p in inp.cfg["people"] if p["status"] in ("leaving", "left")}
+                who = "is still assigned and is not the owner" if any(a.lower() in leaving for a in r["observed before"].split(",")) else "is assigned beside or instead of the owner"
+                blockers.append(f"{r['observed before']} {who}; ruling `assignee-remove` would clear it")
+            else:
+                blockers.append(f"the {r['kind']} is already set to {r['observed before']}; the plan wanted {r['desired']}; left alone")
+    if word == "backlog":
+        blockers.append("its planned Status is backlog (it keeps its watcher route)")
+    if live["open_blockers"]:
+        blockers.append(f"waits for {live['open_blockers'].replace(',', ', ')}")
+    if live["blocker_read"] == "unknown":
+        blockers.append("waits for a blocker check that could not run")
+    opens = [p.split(":")[0] for p in live["hard_prereqs"].split(",") if p.endswith(":open")]
+    if opens:
+        blockers.append(f"waits for {', '.join(opens)}")
+    if inp.stories[key]["owner"] == inp.facts["writer"]["person"]:
+        blockers.append("its owner is the writer, who cannot approve their own story")
+    if live["approver_rule"] != "yes":
+        blockers.append(f"the repository's approver rule is {live['approver_rule'] or 'unknown'}")
+    if blockers:
+        plan.start_left += [f"{key}: start left to a person: {b}" for b in blockers]
+    elif on("approved"):
+        rows.append(make_row(inp, key, "approved", inp.cfg["release"]["approved_field"], inp.cfg["release"]["approved_option"], "", ids(rows), "approve", route))
+    return rows
+
+
+def routes(inp: Inputs) -> tuple:
+    """(key -> route, deferred keys): labels are planned only up to the cap per owner, in plan order; the stories beyond are `manual` for the run."""
+    out, deferred, added = {}, [], {}
+    label = (inp.cfg.get("release") or {}).get("trigger_label", "")
+    for key in sorted(inp.stories, key=lambda k: inp.stories[k]["rank"]):
+        route = base_route(inp, key)
+        if route == "watcher" and inp.live[key]["state"] == "open" and not inp.live[key]["approved"]:
+            owner = inp.stories[key]["owner"]
+            if label not in inp.live[key]["labels"].split(","):
+                if inp.owner_counts.get(owner, 0) + added.get(owner, 0) >= LABEL_CAP:
+                    route = "manual"
+                    deferred.append(key)
+                else:
+                    added[owner] = added.get(owner, 0) + 1
+        out[key] = route
+    return out, deferred
+
+
+def build(inp: Inputs) -> Plan:
+    plan = Plan()
+    route_of, plan.deferred = routes(inp)
+    for key in sorted(inp.stories, key=keymod.parse_key):
+        if inp.live[key]["state"] == "open":                                             # a closed issue gets no row: `apply` would skip it
+            plan.rows += story_rows(inp, key, route_of[key], plan)
+    plan.rows.sort(key=lambda r: (keymod.parse_key(r["story key"]), int(r["order"]), r["action id"]))
+    plan.start_left = sorted(set(plan.start_left))
+    plan.escalations = sorted(set(plan.escalations + plan.start_left))
+    return plan
+
+
+def load_inputs(run: state.Run, cfg: dict, facts: dict, live_rows: dict, owner_counts: dict) -> Inputs:
+    data = json.loads(run.p("plan", "map.json").read_text(encoding="utf-8"))
+    sel = selection.load_inputs(run, cfg, facts)
+    return Inputs(cfg=cfg, facts=facts, stories=data["stories"], cards=sel.cards, rulings=rulings_mod.read_all(run), live=live_rows, owner_counts=owner_counts,
+                  selection_rows={r["key"]: r for r in tables.read(run.p("plan", "selection.tsv"))}, generation=state.load_state(run)["generation"],
+                  iteration=facts["iteration"]["title"])
diff --git a/tests/skills/iteration_plan/test_never_overwrite.py b/tests/skills/iteration_plan/test_never_overwrite.py
new file mode 100644
index 000000000..b2ce4fd84
--- /dev/null
+++ b/tests/skills/iteration_plan/test_never_overwrite.py
@@ -0,0 +1,236 @@
+"""plan-writes, the planning cases of the never-overwrite rule (design 7.1, D27): a piece not set yet is planned, a piece at the planned value
+is read again, a piece set to another value is left alone, and the skill never plans a write over a set value."""
+import json
+
+import iterplan  # noqa: E402
+import pytest
+from lib import state, tables, writeplan  # noqa: E402
+from lib.live import NO_ITERATION, NOT_ON_BOARD  # noqa: E402
+
+from .test_ongoing_live import live_box, run_live, world, write_cards  # noqa: E402,F401
+
+LABEL = "issue-watch:trigger"
+
+
+def people():
+    base = {"status": "active", "access": {"WEB": "write"}, "capabilities": [], "load": "normal", "share": 1, "launch": "watcher", "role": "member"}
+    return [{**base, "id": "lou", "name": "Lou Sample", "login": "lou-sample"}, {**base, "id": "kim", "name": "Kim Sample", "login": "kim-sample", "role": "approver"},
+            {**base, "id": "old", "name": "Old Sample", "login": "old-sample", "status": "leaving", "launch": "manual"}]
+
+
+def live_row(key, **changes):
+    row = {"key": key, "state": "open", "assignees": "", "board_value": NOT_ON_BOARD, "labels": "", "watcher": "yes", "pipeline": "", "status": "", "approved": "",
+           "approver_rule": "yes", "complexity": "", "trigger_labeled_at": "", "open_blockers": "", "blocker_read": "ok", "hard_prereqs": ""}
+    return {**row, **changes}
+
+
+def inputs(stories=None, rulings=(), counts=None, cards=None, release=True, watched=True, ready=True, **cfg_changes):
+    """A write-plan input with one watcher story, WEB-1, owned by lou; `stories` maps a key to live-row changes."""
+    stories = stories or {"WEB-1": {}}
+    cfg = {"people": people(), "iteration_field": "Iteration", "writes": {}, "repositories": [{"key": "WEB", "repo": "sample-org/web", "in_scope": True}],
+           "release": ({"trigger_label": LABEL, "status_field": "Status", "status_word": "ready", "pipeline_field": "Pipeline", "approved_field": "Approved",
+                        "approved_option": "Yes"} if release else None), **cfg_changes}
+    facts = {"writer": {"person": "kim"}, "people_access": {}, "project_write": "unknown",
+             "repositories": {"WEB": {"watched": watched, "watcher_ready": ready, "approver_rule": "yes"}}}
+    live = {k: live_row(k, **ch) for k, ch in stories.items()}
+    return writeplan.Inputs(
+        cfg=cfg, facts=facts, stories={k: {"owner": "lou", "rank": i} for i, k in enumerate(stories)},
+        cards={k: {"kind": "bug-fix", "size": "S", "gate": "none", "architecture-change": "none", **(cards or {}).get(k, {})} for k in stories},
+        rulings=[{"id": f"R{i}", "kind": r[0], "key": r[1], "value": r[2], "reason": "r", "source": "s", "by": "kim"} for i, r in enumerate(rulings)], live=live,
+        owner_counts=counts or {}, selection_rows={k: {"reason": "ready"} for k in stories}, generation=1, iteration="Iteration 4")
+
+
+def plan_of(**kw):
+    return writeplan.build(inputs(**kw))
+
+
+def piece_row(plan, key, kind):
+    got = [r for r in plan.rows if r["story key"] == key and r["kind"] == kind]
+    assert len(got) == 1, (kind, got)
+    return got[0]
+
+
+def kinds_of(plan, key="WEB-1"):
+    return [r["kind"] for r in plan.rows if r["story key"] == key]
+
+
+# ---------------------------------------------------------------- the six pieces: write, re-read, left alone
+@pytest.mark.parametrize("live,expected,blocks", [
+    ({"board_value": NOT_ON_BOARD}, "write", ""), ({"board_value": "Iteration 4"}, "re-read", ""), ({"board_value": "Iteration 3"}, "re-read", "")])
+def test_board_add_is_never_left_alone(live, expected, blocks):
+    row = piece_row(plan_of(stories={"WEB-1": live}), "WEB-1", "board-add")
+    assert writeplan.classify(row) == expected and row["blocks approved"] == blocks and row["desired"] == "on the board"
+
+
+@pytest.mark.parametrize("board,expected,blocks", [(NOT_ON_BOARD, "write", ""), (NO_ITERATION, "write", ""), ("Iteration 4", "re-read", ""), ("Iteration 3", "left-alone", "no")])
+def test_iteration_is_planned_only_when_empty(board, expected, blocks):
+    plan = plan_of(stories={"WEB-1": {"board_value": board}})
+    row = piece_row(plan, "WEB-1", "iteration")
+    assert writeplan.classify(row) == expected and row["blocks approved"] == blocks and row["desired"] == "Iteration 4"
+    assert row["requires"] == piece_row(plan, "WEB-1", "board-add")["action id"]
+
+
+@pytest.mark.parametrize("assignees,expected,blocks", [("", "write", ""), ("lou-sample", "re-read", ""), ("other-sample", "left-alone", "yes"), ("lou-sample,other-sample", "left-alone", "yes")])
+def test_the_assignee_is_added_only_when_nobody_is_assigned(assignees, expected, blocks):
+    row = piece_row(plan_of(stories={"WEB-1": {"assignees": assignees}}), "WEB-1", "assignee-add")
+    assert writeplan.classify(row) == expected and row["blocks approved"] == blocks and row["desired"] == "lou-sample"
+
+
+@pytest.mark.parametrize("labels,expected", [("", "write"), ("bug", "write"), (f"bug,{LABEL}", "re-read")])
+def test_the_trigger_label_is_never_left_alone(labels, expected):
+    row = piece_row(plan_of(stories={"WEB-1": {"labels": labels}}), "WEB-1", "trigger-label")
+    assert writeplan.classify(row) == expected and row["blocks approved"] == "" and row["desired"] == LABEL
+
+
+@pytest.mark.parametrize("pipeline,expected,blocks", [("", "write", ""), ("Full", "re-read", ""), ("Worktree", "left-alone", "yes"), ("None", "left-alone", "yes")])
+def test_the_pipeline_is_written_only_when_empty(pipeline, expected, blocks):
+    plan = plan_of(stories={"WEB-1": {"pipeline": pipeline}})                          # a bug: the planned level is Full
+    row = piece_row(plan, "WEB-1", "pipeline")
+    assert writeplan.classify(row) == expected and row["blocks approved"] == blocks and row["desired"] == "Full"
+    assert ("approved" in kinds_of(plan)) == (blocks == "")                            # a left-alone Pipeline gives no approved row
+
+
+@pytest.mark.parametrize("status,expected,blocks", [("", "write", ""), ("Backlog", "write", ""), ("Ready", "re-read", ""), ("Spec", "left-alone", "yes"), ("Implement", "left-alone", "yes")])
+def test_the_status_is_written_only_from_empty_or_backlog(status, expected, blocks):
+    plan = plan_of(stories={"WEB-1": {"status": status}})
+    row = piece_row(plan, "WEB-1", "status")
+    assert writeplan.classify(row) == expected and row["blocks approved"] == blocks and row["desired"] == "Ready"
+    assert ("approved" in kinds_of(plan)) == (blocks == "")
+
+
+def test_the_pieces_are_ordered_and_each_requires_what_comes_before_it():
+    plan = plan_of()
+    by = {r["kind"]: r for r in plan.rows}
+    assert [by[k]["order"] for k in ("board-add", "iteration", "assignee-add", "trigger-label", "pipeline", "status", "approved")] == ["1", "2", "3", "5", "6", "7", "8"]
+    assert by["trigger-label"]["requires"] == by["assignee-add"]["action id"] and by["status"]["requires"] == by["pipeline"]["action id"]
+    assert set(by["approved"]["requires"].split(",")) == {r["action id"] for r in plan.rows if r["kind"] != "approved"}
+
+
+# ---------------------------------------------------------------- already approved, and the rulings that name a set value
+@pytest.mark.parametrize("approved", ["Yes", "unknown"])
+def test_an_approved_issue_gets_none_of_the_four_watcher_pieces_and_no_re_read_row_for_approved(approved):
+    plan = plan_of(stories={"WEB-1": {"approved": approved, "labels": LABEL, "pipeline": "Full", "status": "Ready"}})
+    assert kinds_of(plan) == ["board-add", "iteration", "assignee-add"]
+    assert any("already approved" in line for line in plan.start_left)
+
+
+def test_a_pipeline_ruling_that_names_the_set_value_makes_it_a_re_read_row():
+    live = {"pipeline": "Worktree"}
+    assert writeplan.classify(piece_row(plan_of(stories={"WEB-1": live}), "WEB-1", "pipeline")) == "left-alone"
+    plan = plan_of(stories={"WEB-1": live}, rulings=[("pipeline", "WEB-1", "Worktree")])
+    row = piece_row(plan, "WEB-1", "pipeline")
+    assert writeplan.classify(row) == "re-read" and row["reason"] == "pipeline-ruling" and "approved" in kinds_of(plan)
+
+
+def test_a_release_status_ruling_that_names_the_set_value_makes_it_a_re_read_row():
+    live = {"status": "Spec"}
+    assert writeplan.classify(piece_row(plan_of(stories={"WEB-1": live}), "WEB-1", "status")) == "left-alone"
+    plan = plan_of(stories={"WEB-1": live}, rulings=[("release-status", "WEB-1", "spec")])
+    row = piece_row(plan, "WEB-1", "status")
+    assert writeplan.classify(row) == "re-read" and row["desired"] == "Spec" and "approved" in kinds_of(plan)
+
+
+# ---------------------------------------------------------------- assignees: the leaving person and the ruled removal
+def test_a_leaving_persons_story_without_a_ruling_keeps_the_old_login_and_gets_no_approved_row():
+    plan = plan_of(stories={"WEB-1": {"assignees": "old-sample"}})
+    assert writeplan.classify(piece_row(plan, "WEB-1", "assignee-add")) == "left-alone" and "approved" not in kinds_of(plan)
+    assert "assignee-remove" not in kinds_of(plan)
+    assert any("ruling `assignee-remove` would clear it" in line and "old-sample" in line for line in plan.start_left)
+    assert any("ruling `assignee-remove` would clear it" in line for line in plan.escalations)
+
+
+def test_with_an_assignee_remove_ruling_the_story_gets_the_ruled_removal_then_the_owners_add_and_an_approved_row():
+    plan = plan_of(stories={"WEB-1": {"assignees": "old-sample"}}, rulings=[("assignee-remove", "WEB-1", "old-sample")])
+    remove, add = piece_row(plan, "WEB-1", "assignee-remove"), piece_row(plan, "WEB-1", "assignee-add")
+    assert remove["observed before"] == "old-sample" and remove["desired"] == "without old-sample" and remove["reason"] == "assignee-remove-ruling"
+    assert writeplan.classify(remove) == "write"                                         # a removal is a write, never a re-read
+    assert add["requires"] == remove["action id"] and add["observed before"] == "" and add["reason"] == "owner-add-after-ruled-removals"
+    assert "approved" in kinds_of(plan) and not plan.start_left
+
+
+def test_two_ruled_removals_are_two_writes_with_their_own_ids_and_the_summary_counts_them_as_writes():
+    plan = plan_of(stories={"WEB-1": {"assignees": "old-sample,third-sample"}}, rulings=[("assignee-remove", "WEB-1", "old-sample"), ("assignee-remove", "WEB-1", "third-sample")])
+    removes = [r for r in plan.rows if r["kind"] == "assignee-remove"]
+    assert len(removes) == 2 and len({r["action id"] for r in removes}) == 2 and {writeplan.classify(r) for r in removes} == {"write"}
+
+
+def test_an_owner_already_assigned_under_another_letter_case_is_a_re_read_row():
+    row = piece_row(plan_of(stories={"WEB-1": {"assignees": "LOU-Sample"}}), "WEB-1", "assignee-add")
+    assert writeplan.classify(row) == "re-read" and row["observed before"] == "lou-sample"
+    assert "approved" in kinds_of(plan_of(stories={"WEB-1": {"assignees": "LOU-Sample"}}))
+
+
+def test_a_ruled_removal_beside_the_owner_leaves_the_owner_as_a_re_read_row():
+    plan = plan_of(stories={"WEB-1": {"assignees": "lou-sample,old-sample"}}, rulings=[("assignee-remove", "WEB-1", "old-sample")])
+    assert writeplan.classify(piece_row(plan, "WEB-1", "assignee-add")) == "re-read" and "approved" in kinds_of(plan)
+
+
+def test_a_login_no_ruling_names_blocks_approved_even_when_another_is_ruled():
+    plan = plan_of(stories={"WEB-1": {"assignees": "old-sample,third-sample"}}, rulings=[("assignee-remove", "WEB-1", "old-sample")])
+    assert writeplan.classify(piece_row(plan, "WEB-1", "assignee-add")) == "left-alone" and "approved" not in kinds_of(plan)
+
+
+# ---------------------------------------------------------------- the Iteration: no overwrite, the move ruling included, and the escalations
+def test_a_recorded_move_ruling_yields_no_iteration_write_over_a_set_value():
+    plan = plan_of(stories={"WEB-1": {"board_value": "Iteration 3"}}, rulings=[("move", "WEB-1", "Iteration 5")])
+    rows = [r for r in plan.rows if r["kind"] == "iteration"]
+    assert len(rows) == 1 and writeplan.classify(rows[0]) == "left-alone" and rows[0]["desired"] == "Iteration 4"
+
+
+@pytest.mark.parametrize("reason", ["carried-over", "owner-added"])
+def test_a_carried_over_or_owner_added_story_with_another_iteration_is_named_in_the_escalations(reason):
+    inp = inputs(stories={"WEB-1": {"board_value": "Iteration 3"}})
+    inp.selection_rows["WEB-1"]["reason"] = reason
+    plan = writeplan.build(inp)
+    assert "WEB-1: move WEB-1 to Iteration 4 on the board; otherwise the next plan selects it out as `other-iteration`" in plan.escalations
+
+
+@pytest.mark.parametrize("reason,board", [("carried-over", NO_ITERATION), ("owner-added", NOT_ON_BOARD), ("ready", "Iteration 3"), ("carried-over", "Iteration 4")])
+def test_the_escalation_is_absent_beside_a_story_whose_iteration_was_empty_or_not_carried(reason, board):
+    inp = inputs(stories={"WEB-1": {"board_value": board}})
+    inp.selection_rows["WEB-1"]["reason"] = reason
+    assert not [e for e in writeplan.build(inp).escalations if "other-iteration" in e]
+
+
+def test_closed_issues_get_no_row_and_blocked_by_kinds_are_never_planned():
+    plan = plan_of(stories={"WEB-1": {}, "WEB-2": {"state": "closed"}})
+    assert {r["story key"] for r in plan.rows} == {"WEB-1"} and not {r["kind"] for r in plan.rows} & {"blocked-by", "blocked-by-remove"}
+
+
+def test_a_kind_the_config_switches_off_is_not_planned():
+    plan = plan_of(writes={"approved": False, "trigger-label": False})
+    assert "approved" not in kinds_of(plan) and "trigger-label" not in kinds_of(plan) and "pipeline" in kinds_of(plan)
+
+
+# ---------------------------------------------------------------- the verb: fourteen columns, byte-equal rerun, the live read it stands on
+def test_the_verb_writes_exactly_the_fourteen_columns_and_a_second_run_leaves_the_file_byte_equal(world, live_box, capsys):  # noqa: F811 (pytest fixtures imported from test_ongoing_live)
+    write_cards(live_box, "none")
+    live_box.p("plan", "map.json").write_text(json.dumps({"stories": {k: {"owner": json.loads(live_box.p("config.lock.json").read_text())["people"][0]["id"], "rank": i}
+                                                                      for i, k in enumerate(("WEB-12", "WEB-13"))}}), encoding="utf-8")
+    facts = json.loads(live_box.p("facts.json").read_text())                          # what intake records besides the fixture's own keys
+    facts["writer"] = {"person": json.loads(live_box.p("config.lock.json").read_text())["writer"]}
+    live_box.p("facts.json").write_text(json.dumps(facts))
+    assert run_live(live_box, capsys)[0] == 0
+    code = iterplan.main(["plan-writes", "--run", str(live_box.path), "--session", "s1"])
+    line = [ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")][0]
+    assert code == 0 and "changed=yes" in line, line
+    head = live_box.p("apply-plan.tsv").read_text(encoding="utf-8").split("\n")[0].split("\t")
+    assert head == ["action id", "story key", "repository", "issue", "kind", "field", "desired", "observed before", "requires", "order", "reason", "launch",
+                    "restricted", "blocks approved"]
+    first = live_box.p("apply-plan.tsv").read_bytes()
+    code = iterplan.main(["plan-writes", "--run", str(live_box.path), "--session", "s1"])
+    line = [ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")][0]
+    assert code == 0 and "changed=no" in line and live_box.p("apply-plan.tsv").read_bytes() == first
+    assert len(tables.read(live_box.p("apply-plan.tsv"))) > 0
+
+
+def test_the_verb_refuses_without_a_map_or_with_a_stale_live_read(world, live_box, capsys):  # noqa: F811 (pytest fixtures imported from test_ongoing_live)
+    def call():
+        code = iterplan.main(["plan-writes", "--run", str(live_box.path), "--session", "s1"])
+        return code, [ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")][0]
+
+    assert call()[0] == 1                                                              # no map
+    live_box.p("plan", "map.json").write_text(json.dumps({"stories": {}}), encoding="utf-8")
+    code, line = call()
+    assert code == 4 and "E-ITER-LIVE-STALE" in line                                   # a map but no live read of it
+    assert state.load_state(live_box)["generation"] >= 0
diff --git a/tests/skills/iteration_plan/test_release_order.py b/tests/skills/iteration_plan/test_release_order.py
new file mode 100644
index 000000000..3116cac82
--- /dev/null
+++ b/tests/skills/iteration_plan/test_release_order.py
@@ -0,0 +1,179 @@
+"""plan-writes, the rule cases of the release order (design 7.1): the Pipeline level rules and their closed reasons, the Status words, the launch
+route and the trigger-label cap, and the conditions under which a story gets no `approved` row."""
+import pytest
+from lib import writeplan  # noqa: E402
+
+from .test_never_overwrite import LABEL, inputs, kinds_of, piece_row, plan_of  # noqa: E402
+
+
+def level_of(cards=None, live=None, rulings=()):
+    plan = plan_of(stories={"WEB-1": live or {}}, cards={"WEB-1": cards or {}}, rulings=rulings)
+    row = piece_row(plan, "WEB-1", "pipeline")
+    return row["desired"], row["reason"]
+
+
+# ---------------------------------------------------------------- the Pipeline level: seven rules, first match wins
+def test_rule_1_a_pipeline_ruling_wins_over_every_other_rule():
+    assert level_of(cards={"gate": "hold: x", "architecture-change": "large"}, rulings=[("pipeline", "WEB-1", "Full")]) == ("Full", "pipeline-ruling")
+    assert level_of(rulings=[("pipeline", "WEB-1", "Worktree")]) == ("Worktree", "pipeline-ruling")
+
+
+def test_rule_2_full_submit_comes_only_from_a_ruling():
+    assert level_of(rulings=[("pipeline", "WEB-1", "Full Submit")]) == ("Full Submit", "pipeline-ruling")
+    seen = {level_of(cards=c, live=lv)[0] for c in ({}, {"kind": "enhancement"}, {"size": "XL"}, {"gate": "permission: x"}) for lv in ({}, {"complexity": "Complex"}, {"complexity": "unknown"})}
+    assert "Full Submit" not in seen and "None" not in seen
+
+
+@pytest.mark.parametrize("cards", [{"gate": "hold: x"}, {"gate": "permission: x"}, {"gate": "spend: x"}, {"gate": "removal: x"}, {"architecture-change": "moderate"},
+                                   {"architecture-change": "large"}])
+def test_rule_3_a_story_that_needs_plan_approval_gets_worktree(cards):
+    assert level_of(cards=cards) == ("Worktree", "needs-plan-approval")
+
+
+def test_rule_3_only_the_two_card_facts_decide_it():
+    assert level_of(cards={"gate": "none", "architecture-change": "none"}) == ("Full", "bug")
+
+
+@pytest.mark.parametrize("cards,live", [({"kind": ""}, {}), ({"size": ""}, {}), ({}, {"complexity": "unknown"}), ({"kind": "enhancement", "size": ""}, {})])
+def test_rule_7_unreadable_facts_give_worktree_before_the_bug_rule(cards, live):
+    assert level_of(cards=cards, live=live) == ("Worktree", "facts-unreadable")
+
+
+def test_rule_4_a_bug_gets_full():
+    assert level_of(cards={"kind": "bug-fix", "size": "XL"}, live={"complexity": "Complex"}) == ("Full", "bug")
+
+
+@pytest.mark.parametrize("cards,live", [({"kind": "enhancement"}, {"complexity": "Complex"}), ({"kind": "enhancement", "size": "L"}, {}),
+                                        ({"kind": "gap-closer", "size": "XL"}, {"complexity": "Simple"})])
+def test_rule_5_a_complex_or_large_feature_gets_worktree(cards, live):
+    assert level_of(cards=cards, live=live) == ("Worktree", "complex-or-large-feature")
+
+
+@pytest.mark.parametrize("cards,live", [({"kind": "enhancement"}, {}), ({"kind": "docs", "size": "M"}, {"complexity": "Medium"}), ({"kind": "chore"}, {"complexity": "Simple"})])
+def test_rule_6_any_other_feature_gets_full_and_an_unset_complexity_counts_as_medium(cards, live):
+    assert level_of(cards=cards, live=live) == ("Full", "feature")
+
+
+def test_every_closed_reason_is_reached_and_no_other_appears():
+    reasons = {level_of(rulings=[("pipeline", "WEB-1", "Full")])[1], level_of(cards={"gate": "hold: x"})[1], level_of(cards={"kind": ""})[1], level_of()[1],
+               level_of(cards={"kind": "enhancement", "size": "L"})[1], level_of(cards={"kind": "enhancement"})[1]}
+    assert reasons == set(writeplan.RELEASE["pipeline_reasons"])
+
+
+# ---------------------------------------------------------------- the Status
+def test_the_status_word_is_the_configs_or_a_rulings_and_only_a_writable_word():
+    assert piece_row(plan_of(), "WEB-1", "status")["desired"] == "Ready"
+    assert piece_row(plan_of(rulings=[("release-status", "WEB-1", "plan")]), "WEB-1", "status")["desired"] == "Plan"
+    assert set(writeplan.RELEASE["status_words"]).isdisjoint(writeplan.RELEASE["refused_status_words"])
+
+
+@pytest.mark.parametrize("current,blocked", [("", False), ("Backlog", False), ("Ready", False), ("Spec", True), ("Implement", True), ("Done", True)])
+def test_the_status_is_moved_only_from_empty_or_backlog_and_any_other_acting_value_blocks_approved(current, blocked):
+    plan = plan_of(stories={"WEB-1": {"status": current}})
+    assert ("approved" not in kinds_of(plan)) == blocked
+    assert (piece_row(plan, "WEB-1", "status")["blocks approved"] == "yes") == blocked
+
+
+def test_a_story_with_a_planned_status_of_backlog_gets_no_approved_row_and_keeps_its_watcher_route():
+    plan = plan_of(rulings=[("release-status", "WEB-1", "backlog")])
+    assert "approved" not in kinds_of(plan) and piece_row(plan, "WEB-1", "status")["desired"] == "Backlog"
+    assert {r["launch"] for r in plan.rows} == {"watcher"} and any("planned Status is backlog" in line for line in plan.start_left)
+
+
+# ---------------------------------------------------------------- the launch route
+def routes(**kw):
+    plan = plan_of(**kw)
+    return {r["launch"] for r in plan.rows}, set(kinds_of(plan))
+
+
+def test_a_watcher_story_gets_every_piece_and_a_manual_story_only_board_iteration_and_assignee():
+    launches, kinds = routes()
+    assert launches == {"watcher"} and kinds == {"board-add", "iteration", "assignee-add", "trigger-label", "pipeline", "status", "approved"}
+    launches, kinds = routes(rulings=[("launch", "WEB-1", "manual")])
+    assert launches == {"manual"} and kinds == {"board-add", "iteration", "assignee-add"}
+
+
+def test_the_owners_setting_gives_the_route_and_a_launch_ruling_changes_it_for_one_story():
+    inp = inputs(stories={"WEB-1": {}, "WEB-2": {}}, rulings=[("launch", "WEB-2", "manual")])
+    plan = writeplan.build(inp)
+    assert {r["launch"] for r in plan.rows if r["story key"] == "WEB-1"} == {"watcher"} and {r["launch"] for r in plan.rows if r["story key"] == "WEB-2"} == {"manual"}
+    inp = inputs()
+    inp.cfg["people"][0]["launch"] = "manual"
+    assert {r["launch"] for r in writeplan.build(inp).rows} == {"manual"}
+    inp.rulings.append({"id": "R9", "kind": "launch", "key": "WEB-1", "value": "watcher", "reason": "r", "source": "s", "by": "kim"})
+    assert {r["launch"] for r in writeplan.build(inp).rows} == {"watcher"}
+
+
+@pytest.mark.parametrize("kw", [{"watched": False}, {"ready": False}, {"release": False}])
+def test_a_repository_that_is_not_watched_or_not_watcher_ready_forces_manual_whatever_a_ruling_says(kw):
+    launches, kinds = routes(rulings=[("launch", "WEB-1", "watcher")], **kw)
+    assert launches == {"manual"} and not kinds & {"trigger-label", "pipeline", "status", "approved"}
+
+
+def test_the_81st_trigger_labelled_story_of_one_owner_is_deferred_and_becomes_manual():
+    stories = {f"WEB-{i}": {} for i in range(1, 4)}
+    plan = plan_of(stories=stories, counts={"lou": 78})                                 # 78 open now: two more fit, the third is the 81st
+    assert plan.deferred == ["WEB-3"]
+    assert {r["launch"] for r in plan.rows if r["story key"] == "WEB-3"} == {"manual"} and "trigger-label" not in kinds_of(plan, "WEB-3")
+    assert "trigger-label" in kinds_of(plan, "WEB-1") and "trigger-label" in kinds_of(plan, "WEB-2")
+    assert not plan_of(stories=stories, counts={"lou": 77}).deferred
+
+
+def test_a_story_that_already_carries_the_label_is_not_deferred_by_the_cap():
+    plan = plan_of(stories={"WEB-1": {"labels": LABEL}, "WEB-2": {}}, counts={"lou": 80})
+    assert plan.deferred == ["WEB-2"] and "trigger-label" in kinds_of(plan, "WEB-1")
+
+
+def test_the_cap_counts_each_owner_alone():
+    inp = inputs(stories={"WEB-1": {}, "WEB-2": {}})
+    inp.stories["WEB-2"]["owner"] = "kim"
+    inp.owner_counts = {"lou": 80}
+    assert writeplan.build(inp).deferred == ["WEB-1"]
+
+
+# ---------------------------------------------------------------- no approved row
+@pytest.mark.parametrize("live,why", [
+    ({"approver_rule": "no"}, "approver rule is no"), ({"approver_rule": "unknown"}, "approver rule is unknown"), ({"approver_rule": ""}, "approver rule is unknown"),
+    ({"open_blockers": "WEB-9"}, "waits for WEB-9"), ({"blocker_read": "unknown"}, "blocker check that could not run"),
+    ({"hard_prereqs": "WEB-9:open,WEB-8:closed"}, "waits for WEB-9")])
+def test_a_story_with_one_of_these_conditions_gets_no_approved_row_and_is_listed(live, why):
+    plan = plan_of(stories={"WEB-1": live})
+    assert "approved" not in kinds_of(plan) and any(why in line for line in plan.start_left)
+    assert {"trigger-label", "pipeline", "status"} <= set(kinds_of(plan))                # every other piece is still planned
+
+
+def test_a_writer_owned_story_gets_no_approved_row():
+    inp = inputs()
+    inp.stories["WEB-1"]["owner"] = "kim"
+    plan = writeplan.build(inp)
+    assert "approved" not in kinds_of(plan) and any("owner is the writer" in line for line in plan.start_left)
+
+
+def test_a_closed_prerequisite_does_not_hold_approved_back():
+    assert "approved" in kinds_of(plan_of(stories={"WEB-1": {"hard_prereqs": "WEB-8:closed"}}))
+
+
+def test_an_after_dependency_story_with_an_open_prerequisite_waits_and_one_with_a_closed_prerequisite_does_not():
+    inp = inputs(stories={"WEB-1": {"hard_prereqs": "WEB-9:open"}})
+    inp.selection_rows["WEB-1"]["reason"] = "after-dependency"
+    assert "approved" not in kinds_of(writeplan.build(inp))
+    inp = inputs(stories={"WEB-1": {"hard_prereqs": "WEB-9:closed"}})
+    inp.selection_rows["WEB-1"]["reason"] = "after-dependency"
+    assert "approved" in kinds_of(writeplan.build(inp))
+
+
+def test_every_story_with_no_left_over_condition_gets_one_approved_row_that_requires_all_its_other_rows():
+    plan = plan_of(stories={"WEB-1": {}, "WEB-2": {}})
+    for key in ("WEB-1", "WEB-2"):
+        row = piece_row(plan, key, "approved")
+        assert row["desired"] == "Yes" and row["order"] == "8" and row["observed before"] == ""
+        assert set(row["requires"].split(",")) == {r["action id"] for r in plan.rows if r["story key"] == key and r["kind"] != "approved"}
+    assert len({r["action id"] for r in plan.rows}) == len(plan.rows)                 # every action has its own id
+
+
+def test_the_plan_is_the_same_on_a_second_build_and_the_ids_follow_the_generation():
+    a, b = plan_of(), plan_of()
+    assert a.rows == b.rows and a.start_left == b.start_left
+    other = inputs()
+    other.generation = 2
+    assert {r["action id"] for r in writeplan.build(other).rows}.isdisjoint({r["action id"] for r in a.rows})


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
index 921a5934c..c21d95edf 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
@@ -161,8 +161,8 @@ def story_rows(inp: Inputs, key: str, route: str, plan: Plan) -> list:
 
     now = [a for a in live["assignees"].split(",") if a]                                 # 3: ruled removals first, then the owner's add only when nobody remains
     ruled = {r["value"].lower() for r in inp.rulings if r["kind"] == "assignee-remove" and r["key"] == key}
-    removals = [make_row(inp, key, "assignee-remove", "assignee", a, a, [], "assignee-remove-ruling", route) for a in now if a.lower() in ruled] \
-        if on("assignee-remove") else []
+    removals = [make_row(inp, key, "assignee-remove", "assignee", f"without {a}", a, [], "assignee-remove-ruling", route) for a in now if a.lower() in ruled] \
+        if on("assignee-remove") else []                                                 # observed is the login, desired says it is gone: a write, never a re-read
     remaining = [a for a in now if a.lower() not in ruled]
     assigns = []
     if on("assignee-add"):
@@ -170,7 +170,7 @@ def story_rows(inp: Inputs, key: str, route: str, plan: Plan) -> list:
             reason = "owner-add-after-ruled-removals" if len(remaining) != len(now) else "owner-add"
             assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], "", ids(removals), reason, route)]
         elif [a.lower() for a in remaining] == [owner["login"].lower()]:
-            assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], remaining[0], ids(removals), "owner", route)]
+            assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], owner["login"], ids(removals), "owner", route)]   # the configured spelling: GitHub's letter case does not make it a write
         else:
             assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], ",".join(remaining), ids(removals), "other-assignee", route, "yes")]
     rows += removals + assigns
diff --git a/tests/skills/iteration_plan/test_never_overwrite.py b/tests/skills/iteration_plan/test_never_overwrite.py
index b11d7c43f..b2ce4fd84 100644
--- a/tests/skills/iteration_plan/test_never_overwrite.py
+++ b/tests/skills/iteration_plan/test_never_overwrite.py
@@ -142,11 +142,24 @@ def test_a_leaving_persons_story_without_a_ruling_keeps_the_old_login_and_gets_n
 def test_with_an_assignee_remove_ruling_the_story_gets_the_ruled_removal_then_the_owners_add_and_an_approved_row():
     plan = plan_of(stories={"WEB-1": {"assignees": "old-sample"}}, rulings=[("assignee-remove", "WEB-1", "old-sample")])
     remove, add = piece_row(plan, "WEB-1", "assignee-remove"), piece_row(plan, "WEB-1", "assignee-add")
-    assert remove["desired"] == "old-sample" and remove["reason"] == "assignee-remove-ruling"
+    assert remove["observed before"] == "old-sample" and remove["desired"] == "without old-sample" and remove["reason"] == "assignee-remove-ruling"
+    assert writeplan.classify(remove) == "write"                                         # a removal is a write, never a re-read
     assert add["requires"] == remove["action id"] and add["observed before"] == "" and add["reason"] == "owner-add-after-ruled-removals"
     assert "approved" in kinds_of(plan) and not plan.start_left
 
 
+def test_two_ruled_removals_are_two_writes_with_their_own_ids_and_the_summary_counts_them_as_writes():
+    plan = plan_of(stories={"WEB-1": {"assignees": "old-sample,third-sample"}}, rulings=[("assignee-remove", "WEB-1", "old-sample"), ("assignee-remove", "WEB-1", "third-sample")])
+    removes = [r for r in plan.rows if r["kind"] == "assignee-remove"]
+    assert len(removes) == 2 and len({r["action id"] for r in removes}) == 2 and {writeplan.classify(r) for r in removes} == {"write"}
+
+
+def test_an_owner_already_assigned_under_another_letter_case_is_a_re_read_row():
+    row = piece_row(plan_of(stories={"WEB-1": {"assignees": "LOU-Sample"}}), "WEB-1", "assignee-add")
+    assert writeplan.classify(row) == "re-read" and row["observed before"] == "lou-sample"
+    assert "approved" in kinds_of(plan_of(stories={"WEB-1": {"assignees": "LOU-Sample"}}))
+
+
 def test_a_ruled_removal_beside_the_owner_leaves_the_owner_as_a_re_read_row():
     plan = plan_of(stories={"WEB-1": {"assignees": "lou-sample,old-sample"}}, rulings=[("assignee-remove", "WEB-1", "old-sample")])
     assert writeplan.classify(piece_row(plan, "WEB-1", "assignee-add")) == "re-read" and "approved" in kinds_of(plan)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T21.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py:164 anchor="src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py:125-129" chk=n,y,n,n family=removal-row-reads-as-re-read first=start origin=new: a ruled removal row has observed before equal to desired, so classify and the counts read it as a re-read
F1.2 sev=blocking trigger=B2 ac=T21.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py:172-173 anchor="src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py:172" chk=n,y,n,n family=assignee-case first=start origin=new: an owner already assigned under another letter case classifies as a write
Saved-probe re-check hit locations (may be empty): F1.1 and F1.2: recheck the removal row (observed the login, desired without <login>, classify write, own action ids), the owner re-read row (configured spelling) in writeplan.py, and the changed and new tests.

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
