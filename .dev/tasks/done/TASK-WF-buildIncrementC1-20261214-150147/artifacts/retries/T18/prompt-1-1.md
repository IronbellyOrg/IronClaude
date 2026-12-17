ef2c1cbcbbe94e3ec721ee5ada6d6abfebafe082
Review one task for spec compliance.

Task brief: 
Depends on: Task 6, Task 9, Task 10, Task 17

Add `derive --run <dir>` to `SB/scripts/iterclick.py` and write `TD/test_derive.py`, from DESIGN section 6 (S2 row), section 7 ("The reconcile", "Before any create"), section 8, section 9 and section 5.2 (`desired.json`, `rollover.json`, `handmade.json`). It builds `desired.json` (one feature item per feature that holds a story and one task item per feature and person from the plan projection, each with its item key, fields, fixed text lines and issue list, and, for each key, the mapping entry it already has: its state (`verified`, `missing`, `inaccessible`, `unknown` and so on), its `origin` (`skill` or `imported`) and its clickup id, so that task 20 decides create against unchanged without reading the journal again; a write kind switched off in the team file's `writes` is never planned), checks that feature items equal the features with a story, task items equal the plan's tasks, the issues listed equal the plan's stories and every issue is on exactly one desired task (else `E-CLK-PLAN-SHAPE`), runs the read side of the reconcile under `writer.lock` with `Client.get_task` as the read-back (events appended only through `lib/journal.py`), reports each unmapped match and each ambiguous recovery line as a finding for part 4 (and sets a flag so `preview` prints no push line), runs `lib/rollover.py` `review` with the rulings from `rulings.tsv` (read only) and the GitHub snapshot (an unreadable story is `unknown`) into `rollover.json`, and runs `handmade` into `handmade.json` (never the task text). It does not decide create against unchanged: that needs the rendered text and belongs to `preview`. `E-CLK-AMBIGUOUS` is a finding in a `--plan-run` start and a wait under `--resume`.

Acceptance criteria:
T18.AC1: `TD/test_derive.py` passes on the Iteration-4-shaped planning run: 5 feature items and 12 task items, 129 issues, every issue on one task; a story on two tasks gives `E-CLK-PLAN-SHAPE`; a switched-off write kind plans no item of that kind; an unmapped match with the team's recovery line, and the same match made by exact name with no recovery line, each give a finding and the no-push flag with zero `POST` recorded; two tasks carrying one recovery line give `E-CLK-AMBIGUOUS` (finding in a plan-run start, wait under resume) and append no event; one task carrying it is adopted through the read-back.
T18.AC2: `desired.json` records, per key, the mapping state and origin; a key whose mapped task reads `missing` or `inaccessible` in the snapshot carries that state.
T18.AC3: `rollover.json` has one row per story of the union and one per old item, each with the rule that fired; `handmade.json` holds no description text.
T18.AC4: Reconcile events are the only journal writes and happen under `writer.lock`, released after a failure.
T18.AC5: Under E0 `uv run pytest TD/test_derive.py -q` and pinned ruff pass.
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: ef2c1cbcbbe94e3ec721ee5ada6d6abfebafe082
Diff against the start snapshot: # diff against the start snapshot ef2c1cbcbbe94e3ec721ee5ada6d6abfebafe082 (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index fcd049aa2..eee5b89e6 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -47,6 +47,7 @@ import stat
 import subprocess
 import sys
 import time
+from collections import Counter
 from datetime import date, datetime, timezone
 from pathlib import Path
 from zoneinfo import ZoneInfo
@@ -1649,6 +1650,576 @@ def _read(ctx):
     }
 
 
+# --- the derive verb (S2, design 6 to 9) -------------------------------------------------
+#
+# desired.json   {v, run, iteration, live_generation, list_id, due_ms, writes, total_issues, items, reconcile, findings,
+#                 no_push}; an item is {key, kind, name, feature, feature_id, person_id, person, parent_key, parent,
+#                 person_counts (feature), stories [{ref, title, url}], issues [ref], fields, fixed, mapping, write,
+#                 planned}: the shape lib/texts.py render, make_stub and check read, plus what preview needs.
+# rollover.json  {run} + the whole of rollover.review (one row per story of the union, one per old item).
+# handmade.json  {v, run, handmade, others, unmapped_matches} (rollover.handmade; a row holds desc_sha256, never text).
+# A finding is {code, ...}: E-CLK-AMBIGUOUS (item_key, iteration, tasks, ruling), E-CLK-UNMAPPED-MATCH (item_key, task,
+# found_by) or, with code None, kind ruling-task-not-found (item_key, iteration, clickup_id).
+
+_AMBIGUOUS = "E-CLK-AMBIGUOUS"
+_UNMAPPED = "E-CLK-UNMAPPED-MATCH"
+_ITEM_TEMPLATES = {"feature": "item-parent.md", "task": "item-subtask.md"}
+# a worker's block is not known at S2; the name of an item does not depend on it
+_NO_BLOCK = {"what_why": "-", "acceptance": ["-"]}
+
+
+def _live_generation(run_dir):
+    """``(n, github, clickup)`` of the highest read generation that has BOTH files (``read`` writes the ClickUp file last)."""
+    live = run_dir / "live"
+    found = {}
+    for name in os.listdir(live) if live.is_dir() else ():
+        match = _LIVE_FILE.fullmatch(name)
+        if match:
+            found.setdefault(int(match.group(1)), set()).add(name.split("-", 1)[0])
+    whole = [n for n, kinds in found.items() if kinds == {"clickup", "github"}]
+    if not whole:
+        raise state.StateError(
+            state.STATE_INVALID,
+            "the run has no complete read generation in live/ (run read first)",
+        )
+    number = max(whole)
+    github = _run_file(run_dir, f"live/github-{number}.json")
+    clickup = _run_file(run_dir, f"live/clickup-{number}.json")
+    tasks = clickup.get("tasks")
+    if not (
+        isinstance(github.get("stories"), dict)
+        and isinstance(clickup.get("scope"), list)
+        and isinstance(tasks, list)
+        and all(
+            isinstance(t, dict)
+            and isinstance(t.get("id"), str)
+            and t.get("read") in ("listed", "direct", "missing", "inaccessible")
+            for t in tasks
+        )
+    ):
+        raise state.StateError(
+            state.STATE_INVALID,
+            f"live generation {number} has a shape this skill does not know",
+        )
+    return number, github, clickup
+
+
+def _issue_url(ref):
+    owner_repo, _, number = ref.rpartition("#")
+    return f"https://github.com/{owner_repo}/issues/{number}"
+
+
+def _live_task(row):
+    """A snapshot row as a live task, the shape the reconcile and the rollover read.
+
+    The snapshot never held a description, so the description here is only the GitHub links the row records (the hand-made
+    link rule reads links); the real digest stays in ``description_sha256``. Nothing built here is written to a file."""
+    return {
+        "id": row["id"],
+        "name": row.get("name"),
+        "parent": row.get("parent"),
+        "url": row.get("url"),
+        "list": {"id": row.get("list")},
+        "status": {"status": row.get("status"), "type": row.get("status_type")},
+        "date_closed": row.get("date_closed"),
+        "assignees": [{"id": n} for n in row.get("assignee_ids") or []],
+        "creator": {"id": row.get("creator_id")},
+        "recovery_line": row.get("recovery_line"),
+        "markdown_description": "\n".join(
+            _issue_url(ref) for ref in row.get("issue_links") or []
+        ),
+    }
+
+
+def _listing(rows):
+    """The tasks the snapshot read (listed or by id), as live tasks; a missing or refused one has no fields to search."""
+    return [_live_task(r) for r in rows.values() if r["read"] in ("listed", "direct")]
+
+
+def _plan_shape(message):
+    return inputs.InputError(state.PLAN_SHAPE, message)
+
+
+def _check_plan(plan, config):
+    """The shape checks of S2 on the plan projection; ``E-CLK-PLAN-SHAPE`` for each, before anything is locked or written.
+
+    Feature items equal the features that hold a story, task items equal the plan's tasks (one per feature and person),
+    the issues the tasks list equal the plan's stories, and every issue is on exactly one task."""
+    features = [f["id"] for f in plan["features"]]
+    people = {p["id"] for p in plan["people"]}
+    tasks = plan["tasks"]
+    if len(set(features)) != len(features):
+        raise _plan_shape("a feature is listed twice")
+    keys = [(t["feature"], t["person"]) for t in tasks]
+    if len(set(keys)) != len(keys):
+        raise _plan_shape("one person has two tasks in one feature")
+    for task in tasks:
+        if task["feature"] not in features or task["person"] not in people:
+            raise _plan_shape(
+                f"task {task['id']} names a feature or person the plan lacks"
+            )
+        if task["person"] not in config["people"]:
+            shown = (
+                task["person"]
+                if team_config.RE_PERSON.fullmatch(task["person"])
+                else "?"
+            )
+            raise _Stop("E-CLK-CONFIG-INVALID", key=f"people.{shown}")
+    if {t["feature"] for t in tasks if t["stories"]} != set(features):
+        raise _plan_shape("the feature items are not the features that hold a story")
+    planned = Counter(s["ref"] for s in plan["stories"])
+    wanted = Counter(r for t in tasks for r in t["stories"])
+    twice = sorted(r for r, n in wanted.items() if n > 1)
+    if twice:
+        raise _plan_shape(f"story {twice[0]} is on more than one wanted task")
+    if any(n > 1 for n in planned.values()) or set(wanted) != set(planned):
+        raise _plan_shape("the issues of the wanted tasks are not the plan's stories")
+
+
+def _build_items(config, plan, iteration, iteration_key):
+    """The desired items: each feature that holds a story (then its tasks, in the plan's order), without a mapping yet."""
+    base = state.SKILL_BASE / "templates" / "build"
+    templates = {
+        k: (base / n).read_text(encoding="utf-8") for k, n in _ITEM_TEMPLATES.items()
+    }
+    shown = {
+        "team_slug": config["team_slug"],
+        "iteration_key": iteration_key,
+        "iteration_title": plan["title"],
+        "item_prefix": config["item_prefix"],
+        "status_open": config["status_open"],
+        "priority": config["priority"],
+        "tags": config["tags"],
+        "department": config["department"]["name"],
+        "end": iteration["end"],
+        "due_local_time": config["due_local_time"],
+        "time_zone": plan["time_zone"],
+    }
+    names = {p["id"]: p["name"] for p in plan["people"]}
+    order = [p["id"] for p in plan["people"]]
+    story_of = {
+        s["ref"]: {k: s[k] for k in ("ref", "title", "url")} for s in plan["stories"]
+    }
+    items = []
+
+    def finish(item, extra):
+        slug, kind = config["team_slug"], item["kind"]
+        item["name"] = texts.render(item, _NO_BLOCK, shown, templates[kind])["name"]
+        item["issues"] = [s["ref"] for s in item["stories"]]
+        person = item["person_id"]
+        item["fields"] = {
+            "status": config["status_open"],
+            "priority": config["priority"],
+            "tags": [*config["tags"]["common"], config["tags"][kind]],
+            "department": config["department"],
+            "due_ms": iteration.get("due_ms"),
+            "assignees": [config["people"][person]["clickup_user_id"]]
+            if person
+            else [],
+        }
+        item["fixed"] = {
+            "recovery_line": journal.recovery_line(
+                slug, iteration_key, kind, item["feature_id"], person
+            ),
+            "issue_count": len(item["issues"]),
+            **extra,
+        }
+        items.append(item)
+        return item
+
+    for feature in plan["features"]:
+        fid = feature["id"]
+        mine = [t for t in plan["tasks"] if t["feature"] == fid]
+        by_person = sorted(mine, key=lambda t: order.index(t["person"]))
+        counts = [[names[t["person"]], len(t["stories"])] for t in by_person]
+        parent = finish(
+            {
+                "key": ["feature", fid],
+                "kind": "feature",
+                "feature": feature["name"],
+                "feature_id": fid,
+                "person_id": None,
+                "person": None,
+                "parent_key": None,
+                "parent": None,
+                "person_counts": counts,
+                "stories": [story_of[r] for t in mine for r in t["stories"]],
+            },
+            {"person_counts": ", ".join(f"{n} {k}" for n, k in counts)},
+        )
+        for task in mine:
+            stories = [story_of[r] for r in task["stories"]]
+            finish(
+                {
+                    "key": ["task", fid, task["person"]],
+                    "kind": "task",
+                    "feature": feature["name"],
+                    "feature_id": fid,
+                    "person_id": task["person"],
+                    "person": names[task["person"]],
+                    "parent_key": ["feature", fid],
+                    "parent": parent["name"],
+                    "stories": stories,
+                },
+                {
+                    "issue_lines": [
+                        texts._issue_line(s)
+                        for s in sorted(stories, key=texts._story_order)
+                    ]
+                },
+            )
+    return items
+
+
+def _receipt_ids(config):
+    """The ClickUp ids the imported receipts name (an id in a receipt is mapped even before its import is read)."""
+    found = set()
+    for entry in config["receipt_imports"]:
+        receipt = inputs.read_receipt(entry["path"], entry.get("default_repo"))
+        found |= {e["clickup_id"] for e in receipt["entries"]}
+    return found
+
+
+def _repair_mappings(state_root):
+    """After a failed reconcile: rebuild each mapping from its journal, so an event appended before the failure shows."""
+    try:
+        folders = journal._iteration_folders(state_root)
+    except state.StateError:
+        return
+    for folder in folders:
+        try:
+            journal.rebuild(folder)
+        except (state.StateError, OSError, ValueError):
+            pass
+
+
+def _reconcile(ctx, state_root, own, rows, clickup, rulings):
+    """The read side of the reconcile (design 7). The caller holds ``writer.lock``. Reads only ``GET /task/{id}``."""
+    client = ctx.client()
+
+    def read_back(task_id):
+        try:
+            return client.get_task(task_id)
+        except clickup_api.ClickUpError as error:
+            if error.reason in ("not_found", "inaccessible"):
+                return None
+            raise
+
+    try:
+        return journal.reconcile(
+            own,
+            _listing(rows),
+            rulings,
+            {"run": ctx.run_id, "scope": clickup["scope"]},
+            read_back,
+        )
+    except Exception:
+        _repair_mappings(state_root)
+        raise
+
+
+def _mapping_entries(own, rows):
+    """``{item key as JSON text: entry}`` for the run's iteration: state (a snapshot read of ``missing`` or ``inaccessible``
+    wins), the state the mapping holds, origin (``imported`` when the item's journal holds an ``imported`` event), the
+    ClickUp id and what the snapshot read of it."""
+    mapping = journal._read_mapping(own)
+    if mapping is None:
+        return {}
+    imported = {
+        journal._key_text(e["item_key"])
+        for e in journal.events(own)
+        if e["ev"] == "imported" and not e.get("duplicate_id")
+    }
+    found = {}
+    for item in mapping["items"]:
+        text = journal._key_text(item["item_key"])
+        row = rows.get(str(item["clickup_id"])) if item.get("clickup_id") else None
+        read = row["read"] if row else None
+        found[text] = {
+            "state": read if read in ("missing", "inaccessible") else item["state"],
+            "mapped_state": item["state"],
+            "origin": "imported" if text in imported else "skill",
+            "clickup_id": item.get("clickup_id"),
+            "url": item.get("url"),
+            "name": item.get("name"),
+            "issues": item.get("issues") or [],
+            "live_name_sha256": item.get("live_name_sha256"),
+            "live_desc_sha256": item.get("live_desc_sha256"),
+            "read": read,
+            "closed": row.get("closed") if read in ("listed", "direct") else None,
+        }
+    return found
+
+
+def _attach_mapping(items, entries, writes):
+    """Put each item's mapping entry on it, and say which write kind it could need and whether the team file allows it.
+
+    ``write`` is ``create`` for an item with no mapping entry and ``update`` for one that has an entry (whether it is
+    unchanged, and whether a missing or unknown item is written at all, is for ``preview``). A kind switched off in
+    ``writes`` is never planned: ``planned`` is False."""
+    for item in items:
+        item["mapping"] = entries.get(journal._key_text(item["key"]))
+        item["write"] = "create" if item["mapping"] is None else "update"
+        item["planned"] = bool(writes[item["write"]])
+
+
+def _create_rows(items):
+    """The create rows the pre-create search looks for: each planned item with no mapping entry, under its planned parent
+    (no parent condition when the parent feature is itself a create row)."""
+    by_key = {journal._key_text(i["key"]): i for i in items}
+    rows = []
+    for item in items:
+        if item["write"] != "create" or not item["planned"]:
+            continue
+        parent = (
+            by_key.get(journal._key_text(item["parent_key"]))
+            if item["parent_key"]
+            else None
+        )
+        held = (parent or {}).get("mapping") or {}
+        rows.append(
+            {
+                "name": item["name"],
+                "parent_clickup_id": held.get("clickup_id") if parent else None,
+                "item_key": item["key"],
+            }
+        )
+    return rows
+
+
+def _previous_items(state_root, facts):
+    """The ``items`` of the previous iteration's mapping (none when the previous iteration is none or not named)."""
+    key = (facts.get("previous") or {}).get("key")
+    if not key:
+        return []
+    mapping = journal._read_mapping(state_root / key)
+    if mapping is None:
+        raise state.StateError(
+            state.PREVIOUS_MISSING,
+            "the previous iteration has no mapping.json",
+            iteration=key,
+        )
+    return [i for i in mapping["items"] if isinstance(i, dict)]
+
+
+def _findings(reconciled, matches):
+    found = []
+    for result in reconciled:
+        if result["outcome"] == "ambiguous":
+            found.append(
+                {
+                    "code": _AMBIGUOUS,
+                    "item_key": result["item_key"],
+                    "iteration": result["iteration"],
+                    "tasks": result["tasks"],
+                    "ruling": result["ruling"],
+                }
+            )
+        elif result["outcome"] == "ruling-task-not-found":
+            found.append(
+                {
+                    "code": None,
+                    "kind": "ruling-task-not-found",
+                    "item_key": result["item_key"],
+                    "iteration": result["iteration"],
+                    "clickup_id": result["clickup_id"],
+                }
+            )
+    # a task an ambiguous finding already names is reported there, not a second time as an unmapped match
+    named = {
+        t["clickup_id"] for f in found if f["code"] == _AMBIGUOUS for t in f["tasks"]
+    }
+    for match in matches:
+        if match["clickup_id"] in named:
+            continue
+        found.append(
+            {
+                "code": _UNMAPPED,
+                "item_key": match["item_key"],
+                "found_by": match["found_by"],
+                "task": {k: match[k] for k in ("clickup_id", "url", "name", "created")},
+            }
+        )
+    return found
+
+
+def _review(config, plan, previous, previous_items, rows, github, rulings, key):
+    """``rollover.review`` over the snapshot: the old items' live tasks (and their subtasks) come from the listing."""
+    names = {p["id"]: p["name"] for p in plan["people"]}
+    people = {
+        pid: {
+            "clickup_user_id": entry["clickup_user_id"],
+            "names": [names[pid]] if pid in names else [],
+            "aliases": entry["aliases"],
+        }
+        for pid, entry in config["people"].items()
+    }
+    tasks, subtasks = {}, {}
+    for item in previous_items:
+        row = rows.get(str(item.get("clickup_id")))
+        if row is None:
+            continue
+        cid = item["clickup_id"]
+        tasks[cid] = (
+            _live_task(row)
+            if row["read"] in ("listed", "direct")
+            else ("not_found" if row["read"] == "missing" else "inaccessible")
+        )
+        if item.get("kind") in rollover.PARENT_KINDS:
+            subtasks[cid] = [
+                _live_task(r)
+                for r in rows.values()
+                if r.get("parent") == str(cid) and r["read"] in ("listed", "direct")
+            ]
+    vocabulary = json.loads(
+        (state.SKILL_BASE / "data" / "vocabulary.json").read_text(encoding="utf-8")
+    )
+    return rollover.review(
+        {**previous, "items": previous_items},
+        plan,
+        github,
+        {
+            "tasks": tasks,
+            "subtasks": subtasks,
+            "comments": {},
+            "people": people,
+            "iteration_key": key,
+        },
+        rulings,
+        vocabulary,
+        reassign_allowed=False,
+    )
+
+
+def _handmade(config, plan, previous, previous_items, rows, mapped, imports, scope):
+    """``rollover.handmade`` over the snapshot; each row's ``desc_sha256`` is the snapshot's own digest of the description."""
+    listed = {r["id"]: r for r in rows.values() if r["read"] in ("listed", "direct")}
+    old_ids = {str(i["clickup_id"]) for i in previous_items if i.get("clickup_id")}
+    before = sorted(
+        {n for i in old_ids for n in (listed.get(i) or {}).get("assignee_ids") or []}
+    )
+    stories = [
+        {"ref": s["ref"], "url": s.get("url")}
+        for s in (plan.get("stories") or []) + (previous.get("stories") or [])
+        if isinstance(s, dict) and s.get("ref")
+    ]
+    result = rollover.handmade(
+        _listing(rows),
+        mapped,
+        imports,
+        scope,
+        {
+            p: {"clickup_user_id": e["clickup_user_id"]}
+            for p, e in config["people"].items()
+        },
+        before,
+        stories=stories,
+        team_slug=config["team_slug"],
+    )
+    for row in result["handmade"]:
+        row["desc_sha256"] = listed[row["task_id"]]["description_sha256"]
+    return result
+
+
+def _wait_for_ruling(ctx, ambiguous):
+    """A wait under ``--resume``: nothing more is written, and the escalations say which task to keep."""
+    ctx.values["escalations"] = [
+        f"Tasks {', '.join(t['clickup_id'] for t in f['tasks'])} all carry the recovery line of "
+        f"{json.dumps(f['item_key'])}. To keep one, say: adopt {json.dumps(f['item_key'])} <task id>."
+        for f in ambiguous
+    ]
+    raise _Stop(_AMBIGUOUS, items=len(ambiguous))
+
+
+@register("derive")
+def _derive(ctx):
+    """``derive --run <dir>``: S2. Builds ``desired.json``, runs the read side of the reconcile and the search for
+    unmapped matches (under ``writer.lock``, with ``GET /task/{id}`` as the only request), the rollover review into
+    ``rollover.json`` and the hand-made listing into ``handmade.json``. It does not decide create against unchanged:
+    that needs the rendered text and belongs to ``preview``. The journal gets reconcile events and nothing else."""
+    run_dir = ctx.run_dir
+    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
+    facts = _run_file(run_dir, "facts.json")
+    plan = _run_file(run_dir, "inputs/plan-projection.json")
+    previous = _run_file(run_dir, "inputs/previous-projection.json")
+    iteration = facts.get("iteration")
+    if not (isinstance(iteration, dict) and iteration.get("end")):
+        raise state.StateError(
+            state.STATE_INVALID, "facts.json has no iteration with an end date"
+        )
+    key = state.read_state(run_dir)["iteration_key"]
+    number, github, clickup = _live_generation(run_dir)
+    state_root = state.check_state_root(config["state_root"])
+    own = state_root / key
+    _check_plan(plan, config)
+    items = _build_items(config, plan, iteration, key)
+    imports = _receipt_ids(config)
+    rows = {r["id"]: r for r in clickup["tasks"]}
+    rulings = state.read_rulings(own)
+    ctx.inputs += [
+        "config.lock.json",
+        "inputs/plan-projection.json",
+        "inputs/previous-projection.json",
+        f"live/github-{number}.json",
+        f"live/clickup-{number}.json",
+        str(own / "rulings.tsv"),
+    ]
+    with state.writer_lock(state_root, ctx.run_id, "derive"):
+        reconciled = _reconcile(ctx, state_root, own, rows, clickup, rulings)
+        _attach_mapping(items, _mapping_entries(own, rows), config["writes"])
+        matches = journal.unmapped_matches(
+            _listing(rows),
+            state_root,
+            imports,
+            _create_rows(items),
+            config["team_slug"],
+        )
+        previous_items = _previous_items(state_root, facts)
+        mapped = journal._mapped_ids(state_root, {})
+    findings = _findings(reconciled, matches)
+    ambiguous = [f for f in findings if f["code"] == _AMBIGUOUS]
+    if ambiguous and ctx.form != "plan-run":
+        _wait_for_ruling(ctx, ambiguous)
+    review = _review(
+        config, plan, previous, previous_items, rows, github["stories"], rulings, key
+    )
+    handmade = _handmade(
+        config, plan, previous, previous_items, rows, mapped, imports, clickup["scope"]
+    )
+    no_push = bool(findings)
+    desired = {
+        "v": 1,
+        "run": ctx.run_id,
+        "iteration": {
+            k: iteration.get(k)
+            for k in ("id", "key", "title", "start", "end", "time_zone")
+        },
+        "live_generation": number,
+        "list_id": config["list_id"],
+        "due_ms": iteration.get("due_ms"),
+        "writes": config["writes"],
+        "total_issues": len(plan["stories"]),
+        "items": items,
+        "reconcile": reconciled,
+        "findings": findings,
+        "no_push": no_push,
+    }
+    _put_json(run_dir / "desired.json", desired)
+    _put_json(run_dir / "rollover.json", {**review, "run": ctx.run_id})
+    _put_json(run_dir / "handmade.json", {**handmade, "run": ctx.run_id})
+    ctx.outputs += ["desired.json", "rollover.json", "handmade.json"]
+    return {
+        "features": sum(i["kind"] == "feature" for i in items),
+        "tasks": sum(i["kind"] == "task" for i in items),
+        "issues": desired["total_issues"],
+        "findings": len(findings),
+        "no_push": no_push,
+        "stories": len(review["stories"]),
+        "old_items": len(review["items"]),
+        "handmade": len(handmade["handmade"]),
+    }
+
+
 def _check_usage(parser, args):
     """The usage stops that argparse cannot say (design 3): each one prints usage and writes nothing."""
     fail = parser.verb_parsers[args.verb].error

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/prompts/prompt-clickup-text.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/record.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/texts.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-feature.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/301.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/302.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/303.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/304.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/305.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/306.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/307.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/308.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/309.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/310.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/311.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/321.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/322.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/611.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/701.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/702.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-3.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-5.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/1.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/129.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/17.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/35.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration3-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun_replay.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/runs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## FILE tests/skills/iteration_clickup/test_derive.py
```
"""The ``derive`` verb of ``scripts/iterclick.py`` (design 6 step S2, design 7 "The reconcile" and "Before any create",
design 8 and design 9).

Every case runs the verb through ``main`` (``verbs.VerbRunner``) on a made-up run folder (``runs.py``) that holds a
read snapshot (``live/*-<n>.json``, written by the helper here in the layout the ``read`` verb writes, or by the ``read``
verb itself in the chained case), a temporary state root and the fake ClickUp transport. The runner asserts after each
call that the fake saw no ``POST``, ``PUT`` or ``DELETE``; the cases here also show that the only request ``derive``
ever makes is ``GET /task/{id}`` (the read-back of a task the reconcile adopts). Every id, name and url is made up.
"""

import hashlib
import json
from collections import Counter
from types import SimpleNamespace

import pytest

from . import planrun
from .fake_clickup import FakeClickUp, Response
from .journal_kit import ev, install_clock, intent, write_journal
from .loader import load_lib
from .runs import EARLIER_KEY, OWN_KEY, TEAM, THREE, WEB, entry_three, make_import_run
from .verbs import VerbRunner, iterclick

inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")
texts = load_lib("texts")

TOKEN = "sentinel-made-up-token"
DESC = "SENTINEL-DESCRIPTION-TEXT of a made-up task"
WORKSPACE = "9000101"  # the workspace and target list of fixtures/config/team-full.json
TARGET = "9000103"
DUE = 1_797_760_800_000
LISTING = ("GET", "/team/{workspace_id}/task")
FEATURE = ["feature", "coordinators"]
TASK = ["task", "coordinators", "rhea"]
FEATURE_NAME = "Sample iteration 4: Coordinators and watchers"
TASK_NAME = "Rhea: iteration 4, Coordinators and watchers (16 issues)"
LINE = journal.recovery_line(TEAM, OWN_KEY, "task", "coordinators", "rhea")
LIVE_REF = f"{WEB}#1"


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


@pytest.fixture(scope="module")
def plan_run(tmp_path_factory):
    return planrun.build_iteration4_shaped(tmp_path_factory.mktemp("plan") / "run")


@pytest.fixture(scope="module")
def plan(plan_run):
    return inputs.plan_projection(plan_run, planrun.ITERATION["id"])


# ---------------------------------------------------------------- builders
def ctask(task_id, name=None, parent=None, line=None, text=None, **extra):
    """One task as ClickUp lists it; the description holds DESC, any ``text`` and the recovery ``line``."""
    body = "\n".join(p for p in (DESC, text, line) if p)
    out = {
        "id": task_id,
        "name": name or f"Name of {task_id}",
        "parent": parent,
        "url": f"https://app.clickup.com/t/{task_id}",
        "list": {"id": TARGET},
        "status": {"status": "to do", "type": "open"},
        "date_closed": None,
        "assignees": [{"id": 9000201}],
        "creator": {"id": 9000203},
        "tags": [],
        "markdown_description": body,
    }
    out.update(extra)
    return out


def snapshot_row(task, how="listed"):
    """The row the ``read`` verb writes for a task (the verb's own function)."""
    return iterclick._task_row(task, str(task["id"]), how)


def github_ok(repo=WEB, state_word="open", reason=None):
    return {
        "read": "ok",
        "state": state_word,
        "state_reason": reason,
        "repository": repo,
        "assignees": [],
    }


def write_live(run, plan, tasks=(), extra=(), github=None, number=1, scope=None):
    """``live/github-<n>.json`` then ``live/clickup-<n>.json`` of the layout of the ``read`` verb."""
    live = run.run_dir / "live"
    live.mkdir(exist_ok=True)
    head = {"v": 1, "generation": number, "read_at": "at-a-time"}
    stories = {s["ref"]: github_ok() for s in plan["stories"]}
    stories.update(github or {})
    (live / f"github-{number}.json").write_text(
        json.dumps({**head, "stories": stories}), encoding="utf-8"
    )
    rows = [snapshot_row(t) for t in tasks] + list(extra)
    (live / f"clickup-{number}.json").write_text(
        json.dumps(
            {
                **head,
                "workspace_id": WORKSPACE,
                "scope": scope or [TARGET],
                "max_pages": 20,
                "listed": len(rows),
                "tasks": rows,
            }
        ),
        encoding="utf-8",
    )


def edit(path, change):
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data), encoding="utf-8")


def setup(
    tmp_path,
    capsys,
    plan_run,
    plan,
    tasks=(),
    extra=(),
    routes=None,
    form="plan-run",
    writes=None,
    github=None,
    previous_key=None,
    previous=None,
    snapshot=True,
):
    """The run folder after ``intake`` and ``read``, and a runner whose fake ClickUp serves ``routes``."""
    run = make_import_run(tmp_path, plan, plan_run)
    if writes:
        run.team["writes"] = {**run.team["writes"], **writes}
        (run.run_dir / "config.lock.json").write_text(
            json.dumps(run.team), encoding="utf-8"
        )

    def facts(data):
        data["iteration"]["due_ms"] = DUE
        if previous_key:
            data["previous"] = {
                "from": "flag",
                "iteration_id": "iter-three",
                "key": previous_key,
            }

    edit(run.run_dir / "facts.json", facts)
    empty = {"v": 1, "handoff": None, "stories": [], "bare_files": [], "warnings": []}
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(previous or empty), encoding="utf-8"
    )
    if form != "plan-run":
        edit(run.run_dir / "state.json", lambda data: data.update(form=form))
    if snapshot:
        write_live(run, plan, tasks, extra, github)
    runner = VerbRunner(tmp_path, capsys, fake=FakeClickUp(routes=routes))
    return run, runner


def go(runner, run):
    return runner.run("derive", "--run", str(run.run_dir))


def load(run, name):
    return json.loads((run.run_dir / name).read_text(encoding="utf-8"))


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def own_journal(run, events):
    """The run's own iteration holds this journal and the mapping rebuilt from it."""
    write_journal(run.iteration_dir, events)
    journal.rebuild(run.iteration_dir)


def journal_text(run):
    path = run.iteration_dir / "journal.jsonl"
    return path.read_bytes() if path.exists() else b""


def open_create(key=TASK, line=LINE, name=TASK_NAME):
    """A create intent whose result was lost: the item is open for the reconcile."""
    return intent(key, "1:p-03", OWN_KEY, recovery_line=line, name=name, list=TARGET)


def imported(key, task_id, **extra):
    fields = {"name": "An imported name", "kind": key[0]}
    fields.update(extra)
    return ev(
        "imported",
        key,
        "import:aaaaaaaaaaaa",
        clickup_id=task_id,
        url=f"https://app.clickup.com/t/{task_id}",
        **fields,
    )


def by_key(items):
    """``{"task/coordinators/rhea": item}``."""
    return {"/".join(i["key"]): i for i in items}


# ---------------------------------------------------------------- the Iteration 4 shape
def test_the_iteration4_shaped_plan_gives_five_feature_items_and_twelve_task_items(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    done = go(runner, run)
    assert done.code == 0
    assert done.line == (
        "ITERCLICK derive ok features=5 tasks=12 issues=129 findings=0 no_push=false "
        "stories=129 old_items=0 handmade=0"
    )
    desired = load(run, "desired.json")
    items = desired["items"]
    assert [i["kind"] for i in items].count("feature") == 5
    tasks = [i for i in items if i["kind"] == "task"]
    assert len(tasks) == 12 and desired["total_issues"] == 129
    # 129 issues, every issue on exactly one task, and they are the plan's stories
    held = Counter(r for t in tasks for r in t["issues"])
    assert sorted(held) == sorted(s["ref"] for s in plan["stories"])
    assert set(held.values()) == {1}
    # a feature item is followed by its task items, in the plan's order
    assert [i["key"] for i in items[:4]] == [
        FEATURE,
        TASK,
        ["task", "coordinators", "ceri"],
        ["task", "coordinators", "wren"],
    ]
    # a feature item holds the issues of its tasks
    for feature in (i for i in items if i["kind"] == "feature"):
        mine = [t for t in tasks if t["feature_id"] == feature["feature_id"]]
        assert feature["issues"] == [r for t in mine for r in t["issues"]]
        assert sum(n for _, n in feature["person_counts"]) == len(feature["issues"])
    assert runner.fake.requests == []  # nothing open: nothing was read


def test_an_item_holds_its_fields_its_fixed_lines_and_no_mapping_yet(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    feature, task = desired["items"][0], desired["items"][1]
    assert feature["name"] == FEATURE_NAME and task["name"] == TASK_NAME
    assert (task["person_id"], task["person"], task["parent"]) == (
        "rhea",
        "Rhea",
        FEATURE_NAME,
    )
    assert task["parent_key"] == FEATURE and feature["parent_key"] is None
    assert task["fields"] == {
        "status": "to do",
        "priority": 2,
        "tags": ["internal", "subtask"],
        "department": run.team["department"],
        "due_ms": DUE,
        "assignees": [9000202],
    }
    assert feature["fields"]["assignees"] == []
    assert feature["fields"]["tags"] == ["internal", "story"]
    assert task["fixed"]["recovery_line"] == LINE
    assert task["fixed"]["issue_count"] == 16
    assert task["fixed"]["issue_lines"][0] == (
        "- web #1: coordinator skill build story 0 - https://github.com/sample-org/web/issues/1"
    )
    assert feature["fixed"]["recovery_line"] == journal.recovery_line(
        TEAM, OWN_KEY, "feature", "coordinators", None
    )
    assert (
        feature["fixed"]["person_counts"] == "Ceri 18, Rhea 16, Wren 6"
    )  # the plan's people order
    assert (task["mapping"], task["write"], task["planned"]) == (None, "create", True)
    assert desired["iteration"]["key"] == OWN_KEY and desired["live_generation"] == 1
    assert desired["list_id"] == TARGET and desired["due_ms"] == DUE


def test_desired_json_is_what_the_text_step_reads(tmp_path, capsys, plan_run, plan):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    stub = texts.make_stub(desired)
    assert stub.count("\n## ") == 17
    people = {p["id"]: {"name": p["name"], "aliases": []} for p in plan["people"]}
    assert texts._desired_problems(desired, people) == []


def test_a_second_run_writes_the_same_three_files_and_appends_nothing(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [imported(TASK, "task0202")])
    write_live(run, plan, [ctask("task0202", parent="task0201")])
    assert go(runner, run).code == 0
    names = ("desired.json", "rollover.json", "handmade.json")
    first = {n: (run.run_dir / n).read_bytes() for n in names}
    after_first = journal_text(run)
    assert go(runner, run).code == 0
    assert {n: (run.run_dir / n).read_bytes() for n in names} == first
    assert journal_text(run) == after_first


def test_the_step_records_its_inputs_and_outputs_and_ends(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    assert go(runner, run).code == 0
    step = state.read_state(run.run_dir)["steps"]["S2"]
    assert step["ended"] is True
    assert set(step["outputs"]) == {"desired.json", "rollover.json", "handmade.json"}
    assert (
        "live/github-1.json" in step["inputs"]
        and "live/clickup-1.json" in step["inputs"]
    )
    assert str(run.iteration_dir / "rulings.tsv") in step["inputs"]
    assert not (run.run_dir / "writer.lock").exists()
    assert not (run.state_root / "writer.lock").exists()


# ---------------------------------------------------------------- the shape checks
def story_on_two(data):
    data["tasks"][1]["stories"].append(data["tasks"][0]["stories"][0])


def story_on_none(data):
    data["tasks"][0]["stories"].pop()


def story_not_in_the_plan(data):
    data["tasks"][0]["stories"].append("sample-org/web#9999")


def one_person_twice_in_a_feature(data):
    data["tasks"].append(dict(data["tasks"][0], id="again", stories=[]))


def feature_with_no_story(data):
    data["features"].append({"id": "empty", "name": "Empty work"})


SHAPE_CASES = {
    "a story on two tasks": story_on_two,
    "a story on no task": story_on_none,
    "a task story the plan lacks": story_not_in_the_plan,
    "one person with two tasks in a feature": one_person_twice_in_a_feature,
    "a feature that holds no story": feature_with_no_story,
}


@pytest.mark.parametrize("why", sorted(SHAPE_CASES))
def test_a_plan_whose_shape_is_wrong_stops_with_plan_shape_and_writes_nothing(
    tmp_path, capsys, plan_run, plan, why
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, tasks=[ctask("task0301")])
    edit(run.run_dir / "inputs" / "plan-projection.json", SHAPE_CASES[why])
    before = sorted(p.name for p in run.run_dir.iterdir())
    done = go(runner, run)
    assert done.line.startswith("ITERCLICK derive stop code=E-CLK-PLAN-SHAPE")
    assert done.code == exit_of("E-CLK-PLAN-SHAPE")
    assert not (run.run_dir / "desired.json").exists()
    assert (
        sorted(p.name for p in run.run_dir.iterdir() if p.name != "result.md") == before
    )
    assert not (run.state_root / "writer.lock").exists()
    assert not (run.iteration_dir / "journal.jsonl").exists()


def test_a_person_with_a_task_and_no_team_entry_is_refused_by_name_of_the_key(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    del run.team["people"]["wren"]
    (run.run_dir / "config.lock.json").write_text(
        json.dumps(run.team), encoding="utf-8"
    )
    done = go(runner, run)
    assert (
        done.line == "ITERCLICK derive stop code=E-CLK-CONFIG-INVALID key=people.wren"
    )


# ---------------------------------------------------------------- the write kinds
def test_a_write_kind_switched_off_plans_no_item_of_that_kind(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, writes={"create": False})
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    assert desired["writes"]["create"] is False
    assert {(i["write"], i["planned"]) for i in desired["items"]} == {("create", False)}
    assert len(desired["items"]) == 17  # what should exist is still all there


def test_update_switched_off_plans_no_mapped_item_but_still_plans_the_creates(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, writes={"update": False})
    own_journal(
        run,
        [imported(FEATURE, "task0201"), imported(TASK, "task0202")],
    )
    write_live(run, plan, [ctask("task0201"), ctask("task0202", parent="task0201")])
    assert go(runner, run).code == 0
    items = by_key(load(run, "desired.json")["items"])
    got = {
        k: (items[k]["write"], items[k]["planned"])
        for k in (
            "feature/coordinators",
            "task/coordinators/rhea",
            "task/coordinators/ceri",
        )
    }
    assert got == {
        "feature/coordinators": ("update", False),
        "task/coordinators/rhea": ("update", False),
        "task/coordinators/ceri": ("create", True),
    }


# ---------------------------------------------------------------- the mapping each key already has
def test_each_key_records_the_mapping_state_origin_and_clickup_id(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [imported(FEATURE, "task0201"), imported(TASK, "task0202")])
    write_live(run, plan, [ctask("task0201"), ctask("task0202", parent="task0201")])
    assert go(runner, run).code == 0
    items = by_key(load(run, "desired.json")["items"])
    mapped = items["task/coordinators/rhea"]["mapping"]
    assert (mapped["state"], mapped["origin"], mapped["clickup_id"]) == (
        "verified",
        "imported",
        "task0202",
    )
    assert (mapped["read"], mapped["closed"], mapped["mapped_state"]) == (
        "listed",
        False,
        "verified",
    )
    assert items["task/coordinators/ceri"]["mapping"] is None


@pytest.mark.parametrize("answer", ["missing", "inaccessible"])
def test_a_mapped_task_that_reads_missing_or_inaccessible_carries_that_state(
    tmp_path, capsys, plan_run, plan, answer
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [imported(TASK, "task0202")])
    write_live(run, plan, [], extra=[{"id": "task0202", "read": answer}])
    assert go(runner, run).code == 0
    entry = by_key(load(run, "desired.json")["items"])["task/coordinators/rhea"][
        "mapping"
    ]
    assert (entry["state"], entry["mapped_state"], entry["read"]) == (
        answer,
        "verified",
        answer,
    )
    assert entry["clickup_id"] == "task0202" and entry["closed"] is None


def test_an_item_the_skill_created_has_origin_skill(tmp_path, capsys, plan_run, plan):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(
        run,
        [
            open_create(),
            ev(
                "created",
                TASK,
                "1:p-03",
                clickup_id="task0202",
                url="https://app.clickup.com/t/task0202",
                found_by="response",
            ),
            ev(
                "verified",
                TASK,
                "1:p-03",
                live_name_sha256="ab" * 32,
                live_desc_sha256="cd" * 32,
            ),
        ],
    )
    write_live(run, plan, [ctask("task0202", TASK_NAME, line=LINE)])
    assert go(runner, run).code == 0
    entry = by_key(load(run, "desired.json")["items"])["task/coordinators/rhea"][
        "mapping"
    ]
    assert (entry["state"], entry["origin"]) == ("verified", "skill")


# ---------------------------------------------------------------- unmapped matches
@pytest.mark.parametrize("how", ["recovery-line", "name"])
def test_an_unmapped_match_is_a_finding_and_no_push_with_no_post(
    tmp_path, capsys, plan_run, plan, how
):
    if how == "recovery-line":
        task = ctask("task0301", "Some other name", line=LINE)
        key = TASK
    else:  # the exact planned name of a feature item, with no recovery line at all
        task = ctask("task0301", FEATURE_NAME)
        key = FEATURE
    run, runner = setup(tmp_path, capsys, plan_run, plan, tasks=[task])
    done = go(runner, run)
    assert done.code == 0
    assert " findings=1 no_push=true " in done.line
    desired = load(run, "desired.json")
    assert desired["no_push"] is True
    (finding,) = desired["findings"]
    assert (finding["code"], finding["found_by"], finding["item_key"]) == (
        "E-CLK-UNMAPPED-MATCH",
        how,
        key,
    )
    assert finding["task"]["clickup_id"] == "task0301"
    assert finding["task"]["url"] == "https://app.clickup.com/t/task0301"
    assert runner.fake.calls("POST") == [] and runner.fake.requests == []
    assert not (run.iteration_dir / "journal.jsonl").exists()


def test_a_task_a_record_names_is_not_an_unmapped_match(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [imported(TASK, "task0301")])
    write_live(run, plan, [ctask("task0301", TASK_NAME, line=LINE)])
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    assert desired["findings"] == [] and desired["no_push"] is False


def test_a_task_in_an_imported_receipt_only_is_not_an_unmapped_match(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    # a receipt the team file lists names the id: it counts as mapped before its import is even read
    run.write_team([entry_three()])
    named = inputs.read_receipt(THREE, WEB)["entries"][0]["clickup_id"]
    write_live(run, plan, [ctask(named, "Some other name", line=LINE)])
    assert go(runner, run).code == 0
    assert load(run, "desired.json")["findings"] == []
    # the same task is a match once the receipt is no longer listed
    run.write_team([])
    assert go(runner, run).code == 0
    assert [f["task"]["clickup_id"] for f in load(run, "desired.json")["findings"]] == [
        named
    ]


# ---------------------------------------------------------------- the reconcile
def two_with_the_line():
    return [
        ctask("task0301", TASK_NAME, line=LINE, date_created="1798000000000"),
        ctask("task0302", TASK_NAME, line=LINE, date_created="1798000100000"),
    ]


def test_two_tasks_with_one_recovery_line_are_a_finding_in_a_plan_run_start(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, tasks=two_with_the_line())
    own_journal(run, [open_create()])
    before = journal_text(run)
    done = go(runner, run)
    assert done.code == 0
    desired = load(run, "desired.json")
    (finding,) = desired[
        "findings"
    ]  # the two tasks are named here, not again as unmapped matches
    assert finding["code"] == "E-CLK-AMBIGUOUS" and finding["item_key"] == TASK
    assert [t["clickup_id"] for t in finding["tasks"]] == ["task0301", "task0302"]
    assert finding["ruling"] == f"adopt {json.dumps(TASK)} <task id>"
    assert desired["no_push"] is True
    assert desired["reconcile"][0]["outcome"] == "ambiguous"
    assert journal_text(run) == before  # no event
    assert runner.fake.requests == []


def test_two_tasks_with_one_recovery_line_are_a_wait_under_resume(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(
        tmp_path, capsys, plan_run, plan, tasks=two_with_the_line(), form="resume"
    )
    own_journal(run, [open_create()])
    before = journal_text(run)
    done = go(runner, run)
    assert done.line == "ITERCLICK derive wait code=E-CLK-AMBIGUOUS items=1"
    assert done.code == exit_of("E-CLK-AMBIGUOUS") == 5
    assert journal_text(run) == before
    assert not (run.run_dir / "desired.json").exists()
    block = done.block
    assert block["stop"] == "E-CLK-AMBIGUOUS"
    (said,) = block["escalations"]
    assert "task0301" in said and "task0302" in said and "adopt" in said
    assert block["next"].startswith("/sc:iteration-clickup --resume ")
    assert not (run.state_root / "writer.lock").exists()


def test_one_task_with_the_line_is_adopted_through_the_read_back(
    tmp_path, capsys, plan_run, plan
):
    task = ctask("task0301", TASK_NAME, line=LINE)
    run, runner = setup(
        tmp_path,
        capsys,
        plan_run,
        plan,
        tasks=[task],
        routes={("GET", "/task/{task_id}"): task},
    )
    own_journal(run, [open_create()])
    done = go(runner, run)
    assert done.code == 0
    events = journal.events(run.iteration_dir)[-2:]
    assert [e["ev"] for e in events] == ["created", "verified"]
    assert (
        events[0]["found_by"] == "recovery-line"
        and events[0]["clickup_id"] == "task0301"
    )
    assert runner.fake.paths() == ["/task/task0301"]
    assert {r["method"] for r in runner.fake.requests} == {"GET"}
    desired = load(run, "desired.json")
    entry = by_key(desired["items"])["task/coordinators/rhea"]
    assert (
        entry["mapping"]["state"] == "verified"
        and entry["mapping"]["origin"] == "skill"
    )
    assert entry["mapping"]["clickup_id"] == "task0301" and entry["write"] == "update"
    assert (
        desired["findings"] == [] and desired["no_push"] is False
    )  # now mapped: not an unmapped match
    assert desired["reconcile"][0]["outcome"] == "adopted"
    # the mapping was rebuilt under the lock, and a second run adds nothing
    assert journal._read_mapping(run.iteration_dir)["items"][0]["state"] == "verified"
    after = journal_text(run)
    assert go(runner, run).code == 0 and journal_text(run) == after
    assert runner.fake.paths() == ["/task/task0301"]


def test_a_lost_create_with_no_task_is_unknown_once_and_never_resent(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [open_create()])
    assert go(runner, run).code == 0
    last = journal.events(run.iteration_dir)[-1]
    assert (last["ev"], last["reason"]) == ("unknown", "intent-without-result")
    desired = load(run, "desired.json")
    assert desired["reconcile"][0]["outcome"] == "unknown"
    assert (
        by_key(desired["items"])["task/coordinators/rhea"]["mapping"]["state"]
        == "unknown"
    )
    assert desired["no_push"] is False
    after = journal_text(run)
    assert go(runner, run).code == 0 and journal_text(run) == after
    assert runner.fake.requests == []


def test_the_writer_lock_is_released_after_a_failed_read_back_and_the_mapping_shows_the_event(
    tmp_path, capsys, plan_run, plan
):
    task = ctask("task0301", TASK_NAME, line=LINE)
    run, runner = setup(
        tmp_path,
        capsys,
        plan_run,
        plan,
        tasks=[task],
        routes={("GET", "/task/{task_id}"): Response({}, 500)},
    )
    own_journal(run, [open_create()])
    done = go(runner, run)
    assert done.line.startswith("ITERCLICK derive stop code=E-CLK-READ")
    assert not (run.state_root / "writer.lock").exists()
    assert [e["ev"] for e in journal.events(run.iteration_dir)][-1] == "created"
    assert journal._read_mapping(run.iteration_dir)["items"][0]["state"] == "created"
    assert not (run.run_dir / "desired.json").exists()


def test_a_held_writer_lock_gives_run_locked_and_is_left_as_found(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    path = run.state_root / "writer.lock"
    state.lock(path, {"run": "icu-someone-else-20261214-0000", "verb": "intake"})
    held = path.read_bytes()
    done = go(runner, run)
    assert done.line.startswith("ITERCLICK derive stop code=E-CLK-RUN-LOCKED")
    assert done.code == exit_of("E-CLK-RUN-LOCKED")
    assert path.read_bytes() == held
    assert not (run.run_dir / "desired.json").exists()


# ---------------------------------------------------------------- the rollover review
PARENT_OLD = ["legacy", "task0200"]
LEFT_OLD = ["legacy", "task0201"]
DONE_OLD = ["legacy", "task0202"]


def previous_story(number, owner="Ceri"):
    ref = f"{WEB}#{number}"
    return {
        "ref": ref,
        "number": number,
        "repo": WEB,
        "owner": owner,
        "title": f"Old story {number}",
    }


def previous_world(run, plan):
    """An earlier iteration whose mapping holds one parent and two person tasks, and its projection."""
    folder = run.state_root / EARLIER_KEY
    old = [
        imported(PARENT_OLD, "task0200", kind="legacy-parent", issues=[]),
        imported(
            LEFT_OLD,
            "task0201",
            kind="legacy-task",
            person_id="ceri",
            parent_clickup_id="task0200",
            issues=[f"{WEB}#1", f"{WEB}#900", f"{WEB}#901"],
        ),
        imported(
            DONE_OLD,
            "task0202",
            kind="legacy-task",
            person_id="ceri",
            parent_clickup_id="task0200",
            issues=[f"{WEB}#902"],
        ),
    ]
    write_journal(folder, old)
    journal.rebuild(folder)
    bare = {
        "ref": None,
        "number": 12,
        "repo": None,
        "owner": "Ceri",
        "title": "A bare one",
        "file": "12.md",
    }
    projection = {
        "v": 1,
        "handoff": None,
        "stories": [previous_story(n) for n in (1, 900, 901, 902)] + [bare],
        "bare_files": ["12.md"],
        "warnings": [],
    }
    github = {
        f"{WEB}#900": github_ok(state_word="closed", reason="completed"),
        f"{WEB}#901": {"read": "failed"},
        f"{WEB}#902": github_ok(state_word="closed", reason="completed"),
    }
    tasks = [
        ctask("task0200", "Old parent"),
        ctask("task0201", "Old person one", parent="task0200"),
        ctask("task0202", "Old person two", parent="task0200"),
    ]
    return projection, github, tasks


def test_rollover_json_has_one_row_per_story_of_the_union_and_one_per_old_item(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, previous_key=EARLIER_KEY)
    projection, github, tasks = previous_world(run, plan)
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(projection), encoding="utf-8"
    )
    write_live(run, plan, tasks, github=github)
    # the approver ruled "cancelled" on a story that GitHub shows closed as completed: it no longer applies
    header = "\t".join(state.RULINGS_HEADER)
    row = "\t".join(
        [
            "at",
            "run",
            "decided",
            f"{WEB}#900",
            "cancelled",
            "quoted",
            "chat",
            "",
            "ceri",
        ]
    )
    (run.iteration_dir / "rulings.tsv").write_text(
        header + "\n" + row + "\n", encoding="utf-8"
    )
    done = go(runner, run)
    assert done.code == 0
    assert "stories=133 old_items=3" in done.line
    rollover = load(run, "rollover.json")
    assert rollover["run"] == state.read_state(run.run_dir)["run"]
    rows = {r["key"]: r for r in rollover["stories"]}
    union = (
        {s["ref"] for s in plan["stories"]}
        | {f"{WEB}#{n}" for n in (900, 901, 902)}
        | {"bare:12.md"}
    )
    assert set(rows) == union and len(rollover["stories"]) == 133
    assert all(isinstance(r["rule"], int) and r["word"] for r in rows.values())
    one = rows[f"{WEB}#1"]
    assert (one["word"], one["rule"], one["old_item"]) == (
        "rolled-over-reassigned",
        10,
        "task0201",
    )
    assert (
        one["previous_person"]["person_id"] == "ceri" and one["plan_person"] == "rhea"
    )
    gone = rows[f"{WEB}#900"]
    assert (gone["word"], gone["rule"], gone["note"]) == (
        "done",
        6,
        "ruling no longer applies",
    )
    assert (rows[f"{WEB}#901"]["word"], rows[f"{WEB}#901"]["rule"]) == ("unknown", 3)
    assert (
        rows["bare:12.md"]["word"],
        rows["bare:12.md"]["rule"],
        rows["bare:12.md"]["ref"],
    ) == ("unknown", 3, None)
    assert (
        rows[f"{WEB}#2"]["word"] == "newly-planned" and rows[f"{WEB}#2"]["rule"] == 11
    )
    actions = {i["clickup_id"]: i["action"] for i in rollover["items"]}
    assert actions == {"task0201": "leave", "task0202": "close", "task0200": "leave"}
    assert [i["clickup_id"] for i in rollover["items"]][
        -1
    ] == "task0200"  # a parent is decided last
    assert all(i["reason"] for i in rollover["items"])
    assert runner.fake.requests == []


def test_a_story_with_no_github_entry_reads_as_a_failed_read(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, previous_key=EARLIER_KEY)
    projection, github, tasks = previous_world(run, plan)
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(projection), encoding="utf-8"
    )
    write_live(run, plan, tasks, github=github)
    edit(
        run.run_dir / "live" / "github-1.json", lambda d: d["stories"].pop(f"{WEB}#902")
    )
    assert go(runner, run).code == 0
    rows = {r["key"]: r for r in load(run, "rollover.json")["stories"]}
    assert (rows[f"{WEB}#902"]["word"], rows[f"{WEB}#902"]["rule"]) == ("unknown", 3)


# ---------------------------------------------------------------- the snapshot generations
def test_the_highest_generation_that_has_both_files_is_the_one_read(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(
        tmp_path, capsys, plan_run, plan, tasks=[ctask("task0301", FEATURE_NAME)]
    )
    write_live(run, plan, [], number=2)
    (run.run_dir / "live" / "clickup-3.json").write_text(
        json.dumps({"v": 1, "generation": 3, "scope": [TARGET], "tasks": []}),
        encoding="utf-8",
    )  # a third generation whose GitHub file was never written is skipped
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    assert desired["live_generation"] == 2 and desired["findings"] == []


def test_a_run_with_no_complete_read_is_state_invalid(tmp_path, capsys, plan_run, plan):
    run, runner = setup(tmp_path, capsys, plan_run, plan, snapshot=False)
    done = go(runner, run)
    assert done.line.startswith("ITERCLICK derive stop code=E-CLK-STATE-INVALID")
    assert not (run.run_dir / "desired.json").exists()


# ---------------------------------------------------------------- hand-made tasks, read to derive
def pages(*bodies):
    def answer(request):
        page = int(request["params"]["page"][0])
        return bodies[page] if page < len(bodies) else {"tasks": []}

    return {LISTING: answer}


class Gh:
    """The fake runner of the GitHub reader: every issue is open and in the plan's repository."""

    def __init__(self):
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append(list(argv))
        body = {
            "state": "open",
            "state_reason": None,
            "repository_url": f"https://api.github.com/repos/{WEB}",
            "assignees": [],
        }
        return SimpleNamespace(returncode=0, stdout=json.dumps(body))


def test_read_then_derive_lists_hand_made_tasks_by_digest_and_writes_no_text_or_token(
    tmp_path, capsys, plan_run, plan
):
    related = ctask(
        "task0401",
        "A hand-made task",
        text=f"See https://github.com/{WEB}/issues/5 for it.",
        assignees=[],
    )
    other = ctask("task0402", "Left alone", assignees=[])
    routes = pages({"tasks": [related, other], "last_page": True})
    run, runner = setup(tmp_path, capsys, plan_run, plan, routes=routes, snapshot=False)
    runner.gh = Gh()
    assert runner.run("read", "--run", str(run.run_dir)).code == 0
    done = go(runner, run)
    assert done.code == 0 and "handmade=2" in done.line
    handmade = load(run, "handmade.json")
    assert handmade["run"] == state.read_state(run.run_dir)["run"]
    rows = {r["task_id"]: r for r in handmade["handmade"]}
    assert set(rows) == {"task0401", "task0402"}
    assert (rows["task0401"]["related"], rows["task0401"]["issues"]) == (
        "link",
        [f"{WEB}#5"],
    )
    assert [o["id"] for o in rows["task0401"]["offers"]] == ["h-01", "h-02"]
    assert [o["action"] for o in rows["task0401"]["offers"]] == ["close", "comment"]
    assert rows["task0402"]["related"] is None and "offers" not in rows["task0402"]
    assert [o["task_id"] for o in handmade["others"]] == ["task0402"]
    wanted = hashlib.sha256(related["markdown_description"].encode("utf-8")).hexdigest()
    assert (
        rows["task0401"]["desc_sha256"] == wanted
    )  # the digest of the real text, not of what derive built
    # only GET requests, and no file of the run or the state root holds a description or the token
    assert {r["method"] for r in runner.fake.requests} == {"GET"}
    for folder in (run.state_root, run.run_dir):
        for path in folder.rglob("*"):
            if path.is_file():
                data = path.read_text(encoding="utf-8", errors="replace")
                assert DESC not in data and TOKEN not in data, path
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_driver.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_verb.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_intake.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/verbs.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
