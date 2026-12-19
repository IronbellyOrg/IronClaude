564e4951a14b78a56bf1c9468fdd239c34f49dda
Review one task for spec compliance.

Task brief: ## Task 9: Plan the `move` ruling's Iteration row

The `move` ruling takes a story out of the plan (selection reason `moved`), so `<skill>/scripts/lib/writeplan.py` plans nothing for it and `live` does not read its key. In `<skill>/scripts/lib/live.py` `planned_keys` (line 39) also return each key of an effective `move` ruling (selection's latest-of-exclude-move-include rule, `lib/selection.py` lines 145 to 151) whose value is an iteration title; a `move` whose value is a person id (`lib/rulings.py` lines 194 to 196) is not an iteration move and gets no row. In `writeplan.build` add one `iteration` row per such key: `desired` is the ruling's iteration title, `observed before` is the live board value, order 2, reason `move-ruling`, `launch` `manual`; when the issue is not on the board the plan also gets that key's `board-add` row and the `iteration` row `requires` it (design 11.1: every action a `requires` names is a row of the plan). The board's iteration titles are not in `facts.json` (`lib/intake.py` lines 562 to 566 keep only the target and the ending iteration), so the plan does not check the title; `apply` resolves the iteration id live by name (Task 11) and journals the row `failed` with the reason "iteration not on the board" when none matches. It is the only row of any kind planned over a set value, it never gets an `approved` row and never blocks one of another story. Do not build the addendum, the iteration folder or any message (I-3).

Replace the I-1 test `test_a_recorded_move_ruling_yields_no_iteration_write_over_a_set_value` in `<tests>/test_never_overwrite.py` (line 500) with: a `move` ruling gives exactly one `iteration` row for the moved key with `observed before` the old iteration, `desired` the ruled one and `launch` `manual`, classified `write`; a moved key not on the board also gets a `board-add` row that the `iteration` row requires; a superseded `move`, one overruled by a later `include`, and one naming a person give no row; the other stories' rows are unchanged. Update the sentence "A recorded `move` ruling moves nothing on the board in this version." in `<skill>/scripts/lib/brief.py` (line 247), the assertion of the old sentence in `<tests>/test_brief.py` (lines 128 to 130) and the `move` sentence of `<skill>/refs/select.md` to say the ruling writes the Iteration of that one issue at `apply`.

Acceptance criteria:
- The new cases pass and the first fails on the base commit; `<nolive> uv run pytest <tests>/test_never_overwrite.py <tests>/test_ongoing_live.py <tests>/test_brief.py <tests>/test_select.py <tests>/test_intake.py -q` passes.
- `apply-plan.tsv` still has exactly the 14 columns, and a run with no `move` ruling produces a plan byte-equal to the base commit's (the existing test `test_the_verb_writes_exactly_the_fourteen_columns_and_a_second_run_leaves_the_file_byte_equal`).
- `<skill>/refs/select.md` stays within 60 lines.

AC ids (source order):
T9.AC1: The new cases pass and the first fails on the base commit; `<nolive> uv run pytest <tests>/test_never_overwrite.py <tests>/test_ongoing_live.py <tests>/test_brief.py <tests>/test_select.py <tests>/test_intake.py -q` passes.
T9.AC2: `apply-plan.tsv` still has exactly the 14 columns, and a run with no `move` ruling produces a plan byte-equal to the base commit's (the existing test `test_the_verb_writes_exactly_the_fourteen_columns_and_a_second_run_leaves_the_file_byte_equal`).
T9.AC3: `<skill>/refs/select.md` stays within 60 lines.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: 564e4951a14b78a56bf1c9468fdd239c34f49dda
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
index 0c4410fb3..4d411e2d3 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
@@ -16,6 +16,7 @@ Every file of the first build, grouped, with what uses it. A test compares this
 | `scripts/lib/selection.py` `scripts/lib/assignment.py` `scripts/lib/workmap.py` `scripts/lib/mapcheck.py` `scripts/lib/planrecord.py` | waves 5 to 7 |
 | `scripts/lib/qa.py` `scripts/lib/review.py` | the review rounds and the ledger gate of waves 4 and 9 |
 | `scripts/lib/live.py` `scripts/lib/writeplan.py` `scripts/lib/brief.py` `scripts/lib/closeout.py` | wave 10 and wave 13 |
+| `scripts/lib/journal.py` | wave 11: the action journal, the only writer of `apply-journal.tsv` |
 | `data/vocabulary.json` `data/thresholds.json` `data/tsv-schemas.json` `data/qa-reads.json` `data/release-pieces.json` | the closed lists, numbers, table columns, live reads per review target and release vocabularies the scripts read |
 | `data/error-codes.json` | the 37 error codes |
 | `templates/record.md` `templates/card-file.md` `templates/buckets.md` `templates/links-report.md` `templates/qa-report.md` | class A: stub-first run files that a worker or the session fills in place (wave 0, 2, 3, 4, 4 and 9) |
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
index 91e13d451..b1875ce2c 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
@@ -17,7 +17,7 @@ What the verb guarantees:
 
 ## Rulings that change it
 
-The approver can record `include`, `exclude`, `move`, `umbrella-real-work`, `gate`, `dependency`, `card` and `answer` rulings with `ruling add`, each with the person's own words. `select` reads them on the next run. A `move` ruling is recorded in this version and writes no Iteration value (that belongs to a later version).
+The approver can record `include`, `exclude`, `move`, `umbrella-real-work`, `gate`, `dependency`, `card` and `answer` rulings with `ruling add`, each with the person's own words. `select` reads them on the next run. A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand (the one write over a set value).
 
 ## Ends when
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
index 004a4b380..de89c6afc 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py
@@ -244,7 +244,7 @@ def what_yes_writes(r: Read) -> str:
         + (", ".join(restricted) or "none")
         + ".",
         "Launch route of each story:\n" + planrecord.bullets(launch),
-        "A recorded `move` ruling moves nothing on the board in this version.",
+        "A recorded `move` ruling to an iteration writes the Iteration of that one issue at `apply`, over the value now set; it starts nothing.",
     ]
     if watcher_keys(r):
         parts.append(watcher_paragraph(r))
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index ef19f0c73..d75189c22 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -13,7 +13,7 @@ import json
 
 from . import gh as ghmod
 from . import keys as keymod
-from . import rulings, snapshot, state, tables, workmap
+from . import rulings, selection, snapshot, state, tables, workmap
 
 SCHEMA = "iteration-plan-live/1"
 FACT_COLUMNS = [
@@ -37,8 +37,9 @@ COMPLEXITY_FIELD = "Complexity"  # the organization issue field the Pipeline rul
 
 # ---------------------------------------------------------------- the planned keys and the projection
 def planned_keys(run: state.Run, cfg: dict, issue_rows: list) -> list:
-    """Every key of the plan (the map, else the selection) and every open issue whose assignee set holds a `left` login."""
-    keys: set = set()
+    """Every key of the plan (the map, else the selection), every open issue whose assignee set holds a `left` login, and every key an
+    effective `move` ruling sends to another iteration (the plan writes that one Iteration, so the live read must see it)."""
+    keys: set = set(selection.iteration_moves(rulings.read_effective(run), cfg))
     mp = run.p("plan", "map.json")
     if mp.is_file():
         keys |= set(json.loads(mp.read_text(encoding="utf-8")).get("stories", {}))
@@ -239,6 +240,7 @@ def read(run: state.Run, cfg: dict, facts: dict, g: ghmod.Gh, stamp: str) -> dic
     board = {b["key"]: b for b in out["board"]}
     in_scope = {r["key"] for r in cfg["repositories"] if r["in_scope"]}
     keys = planned_keys(run, cfg, out["issues"])
+    moved = selection.iteration_moves(rulings.read_effective(run), cfg)
     rows = projection(keys, issues, board, out["blocked_by"], ongoing, carry)
     known_before = (
         {r["key"] for r in tables.read(run.p("keys.tsv"))}
@@ -282,6 +284,8 @@ def read(run: state.Run, cfg: dict, facts: dict, g: ghmod.Gh, stamp: str) -> dic
         issue = issues.get(k)
         watcher = (
             bool(issue)
+            and k
+            not in moved  # a moved story is out of the plan: only its Iteration is written, by hand
             and bool(label)
             and ready.get(keymod.parse_key(k)[0], False)
             and route_of(run, cfg, assignment, k) == "watcher"
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
index 936990391..a8b866c28 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
@@ -77,6 +77,18 @@ def latest(rows: list, kinds: tuple, key: str):
     return hit
 
 
+def iteration_moves(rows: list, cfg: dict) -> dict:
+    """key -> iteration title of every effective `move` ruling: the latest of exclude, move and include for the key is a `move` whose value is not a person id."""
+    people = {p["id"] for p in cfg["people"]}
+    out = {}
+    for key in {r["key"] for r in rows if r["kind"] in ("exclude", "move", "include")}:
+        own = latest(rows, ("exclude", "move", "include"), key)
+        value = (own["value"] or "").strip() if own else ""
+        if own and own["kind"] == "move" and value and value not in people:
+            out[key] = value
+    return out
+
+
 def cell(text) -> str:
     return re.sub(r"\s+", " ", "" if text is None else str(text)).strip()
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
index 38fb4861d..05cb53a4b 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
@@ -246,7 +246,7 @@ def story_rows(inp: Inputs, key: str, route: str, plan: Plan) -> list:
         ]
     if on(
         "iteration"
-    ):  # 2: a set Iteration is never overwritten in I-1, a `move` ruling included
+    ):  # 2: a set Iteration is never overwritten here; a `move` ruling's own row (move_rows) is the one exception
         bv = live["board_value"]
         observed = "" if bv in (NOT_ON_BOARD, NO_ITERATION, "") else bv
         iter_rows = [
@@ -480,6 +480,48 @@ def story_rows(inp: Inputs, key: str, route: str, plan: Plan) -> list:
     return rows
 
 
+def move_rows(inp: Inputs, key: str, title: str) -> list:
+    """The rows of a `move` ruling: the one Iteration write the plan makes over a set value, and the board add it needs when the issue is not on the board.
+
+    The story is out of the plan, so it gets no other row and never an `approved` row; its route is `manual`. The plan does not check the title:
+    `apply` finds the iteration by name on the board and journals the row `failed` when none matches."""
+    enabled = inp.cfg.get("writes", {})
+    if not enabled.get("iteration", True):
+        return []
+    bv = inp.live[key]["board_value"]
+    board_rows = (
+        [
+            make_row(
+                inp,
+                key,
+                "board-add",
+                "Project item",
+                "on the board",
+                "on the board" if bv != NOT_ON_BOARD else "",
+                [],
+                "board",
+                "manual",
+            )
+        ]
+        if enabled.get("board-add", True)
+        else []
+    )
+    observed = "" if bv in (NOT_ON_BOARD, NO_ITERATION, "") else bv
+    return board_rows + [
+        make_row(
+            inp,
+            key,
+            "iteration",
+            inp.cfg["iteration_field"],
+            title,
+            observed,
+            [r["action id"] for r in board_rows],
+            "move-ruling",
+            "manual",
+        )
+    ]
+
+
 def routes(inp: Inputs) -> tuple:
     """(key -> route, deferred keys): labels are planned only up to the cap per owner, in plan order; the stories beyond are `manual` for the run."""
     out, deferred, added = {}, [], {}
@@ -505,11 +547,15 @@ def routes(inp: Inputs) -> tuple:
 def build(inp: Inputs) -> Plan:
     plan = Plan()
     route_of, plan.deferred = routes(inp)
+    moves = selection.iteration_moves(inp.rulings, inp.cfg)
     for key in sorted(inp.stories, key=keymod.parse_key):
         if (
-            inp.live[key]["state"] == "open"
-        ):  # a closed issue gets no row: `apply` would skip it
+            inp.live[key]["state"] == "open" and key not in moves
+        ):  # a closed issue gets no row: `apply` would skip it; a moved story is out of the plan
             plan.rows += story_rows(inp, key, route_of[key], plan)
+    for key in sorted(moves, key=keymod.parse_key):
+        if key in inp.live and inp.live[key]["state"] == "open":
+            plan.rows += move_rows(inp, key, moves[key])
     plan.rows.sort(
         key=lambda r: (
             keymod.parse_key(r["story key"]),
diff --git a/tests/skills/iteration_plan/test_brief.py b/tests/skills/iteration_plan/test_brief.py
index 90eba285a..fd56d03cd 100644
--- a/tests/skills/iteration_plan/test_brief.py
+++ b/tests/skills/iteration_plan/test_brief.py
@@ -126,8 +126,10 @@ def test_a_brief_is_built_on_a_current_review_and_live_read_and_is_the_approval_
         in text
     )
     assert (
-        "A recorded `move` ruling moves nothing on the board in this version." in text
+        "A recorded `move` ruling to an iteration writes the Iteration of that one issue at `apply`, over the value now set; it starts nothing."
+        in text
     )
+    assert "moves nothing on the board" not in text
     for label in brief.WATCHER_LABELS:
         assert re.search(rf"(?m)^{re.escape(label)}", text), label
     assert (
diff --git a/tests/skills/iteration_plan/test_never_overwrite.py b/tests/skills/iteration_plan/test_never_overwrite.py
index 841329a36..62ec4380d 100644
--- a/tests/skills/iteration_plan/test_never_overwrite.py
+++ b/tests/skills/iteration_plan/test_never_overwrite.py
@@ -6,6 +6,7 @@ import json
 
 import iterplan  # noqa: E402
 import pytest
+from lib import rulings as rulings_mod  # noqa: E402
 from lib import state, tables, writeplan  # noqa: E402
 from lib.live import NO_ITERATION, NOT_ON_BOARD  # noqa: E402
 
@@ -73,9 +74,12 @@ def inputs(
     release=True,
     watched=True,
     ready=True,
+    moved=None,
     **cfg_changes,
 ):
-    """A write-plan input with one watcher story, WEB-1, owned by lou; `stories` maps a key to live-row changes."""
+    """A write-plan input with one watcher story, WEB-1, owned by lou; `stories` maps a key to live-row changes.
+
+    `moved` maps a key that is not in the plan (a `move` ruling took it out) to live-row changes: the live read holds it, the map does not."""
     stories = stories or {"WEB-1": {}}
     cfg = {
         "people": people(),
@@ -104,7 +108,7 @@ def inputs(
             "WEB": {"watched": watched, "watcher_ready": ready, "approver_rule": "yes"}
         },
     }
-    live = {k: live_row(k, **ch) for k, ch in stories.items()}
+    live = {k: live_row(k, **ch) for k, ch in {**stories, **(moved or {})}.items()}
     return writeplan.Inputs(
         cfg=cfg,
         facts=facts,
@@ -497,17 +501,102 @@ def test_with_the_assignee_write_switched_off_approved_needs_the_owner_already_a
 
 
 # ---------------------------------------------------------------- the Iteration: no overwrite, the move ruling included, and the escalations
-def test_a_recorded_move_ruling_yields_no_iteration_write_over_a_set_value():
+def test_a_move_ruling_gives_one_iteration_row_over_the_set_value_and_nothing_else_for_that_story():
     plan = plan_of(
         stories={"WEB-1": {"board_value": "Iteration 3"}},
-        rulings=[("move", "WEB-1", "Iteration 5")],
+        moved={"WEB-2": {"board_value": "Iteration 3"}},
+        rulings=[("move", "WEB-2", "Iteration 5")],
     )
-    rows = [r for r in plan.rows if r["kind"] == "iteration"]
+    row = piece_row(plan, "WEB-2", "iteration")
     assert (
-        len(rows) == 1
-        and writeplan.classify(rows[0]) == "left-alone"
-        and rows[0]["desired"] == "Iteration 4"
+        writeplan.classify(row) == "write"
+        and row["observed before"] == "Iteration 3"
+        and row["desired"] == "Iteration 5"
+        and row["launch"] == "manual"
+        and row["reason"] == "move-ruling"
+        and row["blocks approved"] == ""
+        and row["order"] == "2"
+    )
+    assert kinds_of(plan, "WEB-2") == ["board-add", "iteration"]  # no approved row
+    assert [
+        r for r in plan.rows if r["kind"] == "board-add" and r["story key"] == "WEB-2"
+    ][0]["observed before"] == "on the board"  # a re-read: it is on the board already
+    assert not [e for e in plan.escalations if e.startswith("WEB-2")]
+    assert kinds_of(plan) == kinds_of(
+        plan_of(stories={"WEB-1": {"board_value": "Iteration 3"}})
+    )  # the other story is unchanged
+
+
+def test_a_moved_story_that_is_not_on_the_board_also_gets_the_board_add_its_iteration_row_requires():
+    plan = plan_of(
+        stories={"WEB-1": {}},
+        moved={"WEB-2": {"board_value": NOT_ON_BOARD}},
+        rulings=[("move", "WEB-2", "Iteration 5")],
+    )
+    add, row = (
+        piece_row(plan, "WEB-2", "board-add"),
+        piece_row(plan, "WEB-2", "iteration"),
+    )
+    assert writeplan.classify(add) == "write" and add["observed before"] == ""
+    assert row["requires"] == add["action id"] and row["observed before"] == ""
+
+
+def test_a_moved_story_in_the_plan_inputs_keeps_no_row_of_its_own_beside_the_move_row():
+    plan = plan_of(
+        stories={"WEB-1": {"board_value": "Iteration 3"}},
+        rulings=[("move", "WEB-1", "Iteration 5")],
+    )
+    rows = [r for r in plan.rows if r["story key"] == "WEB-1"]
+    assert [(r["kind"], r["desired"]) for r in rows] == [
+        ("board-add", "on the board"),
+        ("iteration", "Iteration 5"),
+    ]
+
+
+@pytest.mark.parametrize(
+    "rulings",
+    [
+        [("move", "WEB-2", "Iteration 5"), ("include", "WEB-2", "")],
+        [("move", "WEB-2", "lou")],
+        [("move", "WEB-2", "Iteration 5"), ("exclude", "WEB-2", "")],
+    ],
+    ids=["overruled-by-include", "names-a-person", "overruled-by-exclude"],
+)
+def test_a_move_that_is_overruled_or_names_a_person_gives_no_row(rulings):
+    inp = inputs(
+        stories={"WEB-1": {}},
+        moved={"WEB-2": {"board_value": "Iteration 3"}},
+        rulings=rulings,
+    )
+    assert not [r for r in writeplan.build(inp).rows if r["story key"] == "WEB-2"]
+
+
+def test_a_superseded_move_gives_no_row():
+    inp = inputs(
+        stories={"WEB-1": {}},
+        moved={"WEB-2": {"board_value": "Iteration 3"}},
+        rulings=[("move", "WEB-2", "Iteration 5"), ("note", "WEB-2", "x")],
+    )
+    inp.rulings[1]["supersedes"] = "R0"
+    inp.rulings[0]["supersedes"] = ""
+    inp.rulings = rulings_mod.effective(inp.rulings)
+    assert all(r["id"] != "R0" for r in inp.rulings)
+    assert not [r for r in writeplan.build(inp).rows if r["story key"] == "WEB-2"]
+
+
+def test_a_closed_moved_story_and_a_switched_off_iteration_kind_give_no_move_row():
+    closed = plan_of(
+        stories={"WEB-1": {}},
+        moved={"WEB-2": {"state": "closed"}},
+        rulings=[("move", "WEB-2", "Iteration 5")],
+    )
+    off = plan_of(
+        stories={"WEB-1": {}},
+        moved={"WEB-2": {"board_value": "Iteration 3"}},
+        rulings=[("move", "WEB-2", "Iteration 5")],
+        writes={"iteration": False},
     )
+    assert not [r for r in closed.rows + off.rows if r["story key"] == "WEB-2"]
 
 
 @pytest.mark.parametrize("reason", ["carried-over", "owner-added"])
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
index 331e35d13..6f34be58e 100644
--- a/tests/skills/iteration_plan/test_ongoing_live.py
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -607,3 +607,44 @@ def test_the_card_alone_gives_the_prerequisite_and_live_refuses_a_run_without_th
     live_box.p("plan", "themes.tsv").unlink()
     code, line = run_live(live_box, capsys)
     assert code == 1 and "plan/themes.tsv is missing" in line
+
+
+def move_ruling(run, value, rid="R7", key="WEB-123"):
+    tables.append(
+        run.p("rulings.tsv"),
+        {
+            "id": rid,
+            "time": "t",
+            "kind": "move",
+            "key": key,
+            "before": "",
+            "value": value,
+            "reason": "r",
+            "source": "s",
+            "by": "kim",
+            "supersedes": "",
+        },
+    )
+
+
+def test_a_move_ruling_to_an_iteration_puts_its_key_in_the_live_read_and_one_to_a_person_does_not(
+    live_box, capsys
+):
+    run_live(live_box, capsys)
+    assert sorted(facts_rows(live_box)) == ["WEB-12", "WEB-13"]  # no ruling yet
+    owner = json.loads(live_box.p("config.lock.json").read_text())["people"][0]["id"]
+    move_ruling(live_box, owner)  # a person id: not an iteration move
+    run_live(live_box, capsys)
+    assert sorted(facts_rows(live_box)) == ["WEB-12", "WEB-13"]
+    move_ruling(live_box, "Iteration 5", "R8")
+    run_live(live_box, capsys)
+    rows = facts_rows(live_box)
+    assert sorted(rows) == ["WEB-12", "WEB-123", "WEB-13"]
+    assert rows["WEB-123"]["board_value"] == "Iteration 3"
+    stamp_file = [
+        f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"
+    ][-1]
+    full = {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}
+    assert (
+        full["WEB-123"]["watcher"] == "no"
+    )  # its route is by hand: no trigger events are read


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `live.planned_keys` has one caller (live.read); `writeplan.build` is called by iterplan.py plan-writes and the tests of test_never_overwrite.py; `selection.iteration_moves` is new and is read by live.py (planned_keys, read) and writeplan.py (build). `selection` is now imported at the top of live.py (selection imports live only inside a function, so there is no cycle; the whole folder ran). A moved key gets a live-read row with watcher `no` (live.py read). The folder run (992 passed) had two reds: test_replay_fixture (the known base failure) and tests/skills/test_iteration_plan_protocol.py::test_every_listed_file_exists_and_every_file_is_listed, which Task 8 caused (journal.py not listed in refs/files.md); this task added that row to refs/files.md and the test passes again. The acceptance run passed (196 tests), the byte-equal test `...fourteen_columns...` passed, and the three new plan tests fail on the base code (artifacts/t9-base.log).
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
