5834add1e75082e7d24c5d1d4e6be79524a639dd
Review one task for spec compliance.

Task brief: 
Depends on: Task 14, Task 20, Task 21

Add `finish --run <dir>` to `SB/scripts/iterclick.py`, create the class B template `SB/templates/build/receipt.json`, and write `TD/test_finish.py` and `tests/skills/test_iteration_clickup_return_contract.py` with golden result files `awaiting_approval.md`, `complete.md`, `partial.md`, `stopped.md` and `skipped.md` under `TD/fixtures/result/`, from DESIGN sections 6 (S9 row, exit codes), 7 ("How `receipt.json` is rebuilt"), 12.3 and 11.2 (the duplicate row). `finish` takes one fresh complete listing of the search scope (a page cap during the scan marks the scan incomplete in `result.md` and is a note, never a stop), reports an item of this iteration found twice, and two live tasks carrying one recovery line (leaving out tasks already in an item's `duplicates`), as `E-CLK-DUPLICATE-FOUND` (a finding, outcome `partial`) that deletes nothing and says to close one with a comment, never to delete it; rebuilds `receipt.json` whole (temporary file, then rename) from the iteration's `mapping.json` and the events carrying this run's id (the shape of the Iteration 4 receipt plus `run`, `item_key`, `assignee_ids`, `closed[]`, `changed[]`, `duplicates[]`); writes `result.md`; sets `record.md` first line to `Status: complete` only when the outcome is `complete`; calls `worker_step("cleanup", ...)`; releases `run.lock`; on a `--plan-run` start writes the contract; prints the result block last; exits 0 for `complete`, 5 for `awaiting-approval`, 1 for `partial`, and the stop code's own exit for `stopped` and `skipped`. The outcome rules are the table of DESIGN 12.3; because approvals are not built here, an `awaiting-approval` result carries in `escalations` the sentence "approvals are not built in this version, so this preview is a report only" (record the addition in `./artifacts/deviations.md`).

Acceptance criteria:
T22.AC1: `TD/test_finish.py` passes: S9 lists an item found twice and two tasks carrying one recovery line as `E-CLK-DUPLICATE-FOUND`, deletes nothing (no `DELETE`, no write at all) and says to close one with a comment; a task already in an item's `duplicates` is not reported again; the cleanup form of the fake planning driver is called once with this run's folder and nothing else of the driver; the receipt of a run that was resumed equals the receipt of an uninterrupted run; an imported Iteration 4 shaped receipt gives `created[]` of 17 entries.
T22.AC2: `tests/skills/test_iteration_clickup_return_contract.py` passes: the WC-4 worker fields and the `iteration_clickup_return` keys are exactly those of DESIGN 12.3; the outcome to `worker_status` table; a `--plan-run` start writes `<planning run dir>/clickup/return-contract.yaml` on every outcome (a stop after S0 included); a `--resume` never writes it; a `--plan-run` start records no `POST`, `PUT` or `DELETE` in the fake even when an earlier run of the iteration holds a valid approval file; the five golden result files match the rendered block.
T22.AC3: Under E0 `uv run pytest TD/test_finish.py tests/skills/test_iteration_clickup_return_contract.py -q` and pinned ruff pass.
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
Start sha: 5834add1e75082e7d24c5d1d4e6be79524a639dd
Diff against the start snapshot: # diff against the start snapshot 5834add1e75082e7d24c5d1d4e6be79524a639dd (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index d552ac357..6718265ae 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -716,6 +716,10 @@ class Context:
         # None: the step ends when the verb ends ``ok``. A verb that ends ``ok`` before its step is done (``texts
         # --prepare``, a first ``texts --check`` that gives blocks back) sets False.
         self.step_ended = None
+        # one-line remarks the verb makes: ``notes`` go after the block in ``result.md`` (``finish`` only), ``note`` is the
+        # word group the verb's record line carries when it ends well
+        self.notes = []
+        self.note = None
 
     def utcnow(self):
         return datetime.fromtimestamp(self.now(), timezone.utc)
@@ -815,7 +819,8 @@ def _prepare(ctx):
         ctx.attach(run_dir)
         ctx.lock = held
         ctx.form = held.get("form") or ctx.form
-    refuse_if_blocked(ctx)
+    if ctx.verb != "finish":  # finish refuses a blocked run itself, after its cleanup
+        refuse_if_blocked(ctx)
 
 
 def refuse_if_blocked(ctx):
@@ -979,7 +984,9 @@ def _conclude(ctx, status, stop, fields):
             else None
         )
         note = (
-            None if stop is None else (f"code={code}" if code else "reason=unexpected")
+            ctx.note
+            if stop is None
+            else (f"code={code}" if code else "reason=unexpected")
         )
         state.record(
             ctx.run_dir,
@@ -996,10 +1003,10 @@ def _conclude(ctx, status, stop, fields):
     if status != "ok" or ctx.verb in BLOCK_ON_OK:
         values = _values(ctx, status, stop)
         block = state.result_block(values)
-        if clickup_api.holds_token(line + block):
+        if clickup_api.holds_token(line + block + "\n".join(ctx.notes)):
             raise ValueError("the output holds the token")
         if ctx.run_dir is not None and ctx.verb not in READ_ONLY:
-            state.write_result(ctx.run_dir, values)
+            state.write_result(ctx.run_dir, values, ctx.notes)
         if ctx.form == "plan-run" and (status != "ok" or ctx.verb == "finish"):
             _write_contract(ctx, values)
     _release(ctx, status)
@@ -3229,6 +3236,490 @@ def _status(ctx):
     }
 
 
+# --- the finish verb (S9, design 6, 7 and 12.3) ------------------------------------------
+#
+# ``finish --run <dir>`` ends a run. It takes one fresh listing of the search scope (GET requests only: it sends no
+# write and deletes nothing), reports a duplicate (``E-CLK-DUPLICATE-FOUND``, a finding: outcome ``partial``), rebuilds
+# ``receipt.json`` whole from the iteration's ``mapping.json`` and the journal events that carry this run's id, writes
+# ``result.md`` (the block, then remarks as comment lines), sets the first line of ``record.md``, runs the planning
+# ``worker`` verb's cleanup form once and ends the invocation: the framework releases ``run.lock``, writes the contract on
+# a ``--plan-run`` start and prints the block last. A run that ``texts --check`` blocked still gets its cleanup before
+# the block is reported as the stop. Exit: 0 ``complete``, 5 ``awaiting-approval``, 1 ``partial``, the stop's own code
+# for a stop.
+
+_DUPLICATE = "E-CLK-DUPLICATE-FOUND"
+_RECEIPT = "receipt.json"
+_STORY_KINDS = ("feature", "legacy-parent")
+_WAIT_OF_CODE = {
+    "push": "push approval",
+    "rollover": "rollover approval",
+    "handmade": "hand-made approval",
+}
+
+
+def _key_words(item_key):
+    return previews.one_line(" ".join(str(part) for part in item_key))
+
+
+def _link(task):
+    """A task's link as one line (a link comes from ClickUp, so it is cleaned like any name), or its id."""
+    return previews.one_line(task["url"]) or f"task {task['clickup_id']}"
+
+
+def _cleanup(ctx, config):
+    """The planning ``worker`` verb's cleanup form, once, for this run's folder. None when it answered ok, else the cause."""
+    try:
+        done = texts.worker_step(
+            "cleanup",
+            "S3",
+            ctx.run_dir,
+            "",
+            {},
+            config,
+            runner=_worker_runner(ctx),
+            home=ctx.home,
+            project_root=ctx.project_root,
+        )
+    except Exception:
+        return "driver-failed"
+    return None if done["ok"] else done["cause"]
+
+
+def _cleanup_note(cause):
+    return (
+        f"cleanup: the worker verb's cleanup form did not finish (cause {cause}); "
+        "a guard pointer of this run may be left"
+    )
+
+
+def _journals(state_root, own_key, notes):
+    """``{iteration key: {"folder", "events", "mapping"}}`` for every iteration folder that can be read.
+
+    The run's own iteration must be readable (``E-CLK-STATE-INVALID`` otherwise); another iteration that cannot be read is
+    left out and named in a note, because its closed and changed rows are then not in the receipt."""
+    loaded = {}
+    for folder in journal._iteration_folders(state_root):
+        try:
+            loaded[folder.name] = {
+                "folder": folder,
+                "events": journal.events(folder),
+                "mapping": journal._read_mapping(folder) or {},
+            }
+        except state.StateError:
+            if folder.name == own_key:
+                raise
+            notes.append(
+                f"records of iteration {folder.name} cannot be read, so its closed and changed items are not in the receipt"
+            )
+    return loaded
+
+
+def _duplicate_ids(loaded):
+    """Every task id that an item's ``duplicates`` already names, closed or not, in any iteration."""
+    ids = set()
+    for found in loaded.values():
+        for item in found["mapping"].get("items") or []:
+            for dup in (item.get("duplicates") or []) if isinstance(item, dict) else []:
+                if isinstance(dup, dict) and dup.get("clickup_id"):
+                    ids.add(str(dup["clickup_id"]))
+    return ids
+
+
+def _duplicate_scan(ctx, config, state_root, key, loaded, items):
+    """One fresh listing of the search scope and the duplicates in it.
+
+    Returns ``(duplicates, scan)``. A duplicate group is one item (an iteration key and an item key) that two or more open
+    tasks stand for: tasks carrying this team's recovery line of the item, and, for an item of this iteration, tasks with
+    its exact name and parent that no mapping holds. A task that an item's ``duplicates`` already names, a task a person
+    closed and any task of another team is left out. A listing stopped by the page cap is not a stop: ``scan`` says it was
+    incomplete and the tasks that were listed are still scanned."""
+    scope = _search_scope(config, state_root)
+    tasks, complete = ctx.client().list_tasks(
+        config["workspace_id"], scope, config["max_pages"]
+    )
+    rows, raw = {}, {}
+    for task in tasks:
+        if isinstance(task, dict) and task.get("id") is not None:
+            task_id = str(task["id"])
+            if task_id not in rows:
+                rows[task_id], raw[task_id] = _task_row(task, task_id, "listed"), task
+    skip = _duplicate_ids(loaded)
+    mapped = journal._mapped_ids(state_root, {})
+    live = {t: r for t, r in rows.items() if t not in skip and not r["closed"]}
+    parsed = {
+        t: journal.parse_recovery_line(r["recovery_line"] or "")
+        for t, r in live.items()
+    }
+    groups = {}
+
+    def group(iteration, item_key):
+        return groups.setdefault(
+            (iteration, json.dumps(item_key)),
+            {"iteration_key": iteration, "item_key": item_key, "ids": set()},
+        )
+
+    for task_id, line in parsed.items():
+        if line and line[0] == config["team_slug"]:
+            group(line[1], journal._item_key_of_line(line))["ids"].add(task_id)
+    for item in items:
+        own_id = str(item["clickup_id"]) if item.get("clickup_id") else None
+        if own_id is None or item.get("state") == "deleted-probe":
+            continue
+        parent = (
+            str(item["parent_clickup_id"]) if item.get("parent_clickup_id") else None
+        )
+        for task_id, row in live.items():
+            line = parsed[task_id]
+            same_name = row["name"] == item.get("name") and row["parent"] == parent
+            other = line and (
+                line[1] != key or journal._item_key_of_line(line) != item["item_key"]
+            )
+            if task_id != own_id and task_id not in mapped and same_name and not other:
+                group(key, item["item_key"])["ids"].add(task_id)
+        found = groups.get((key, json.dumps(item["item_key"])))
+        if found and own_id in live:
+            found["ids"].add(own_id)
+    duplicates = []
+    for _, found in sorted(groups.items()):
+        if len(found["ids"]) < 2:
+            continue
+        ordered = sorted(
+            found["ids"], key=lambda t: (journal._created_ms(raw[t]) or 0, t)
+        )
+        duplicates.append(
+            {
+                "item_key": found["item_key"],
+                "iteration_key": found["iteration_key"],
+                "tasks": [
+                    {
+                        "clickup_id": t,
+                        "url": rows[t]["url"],
+                        "created_at": journal._created(raw[t]),
+                    }
+                    for t in ordered
+                ],
+            }
+        )
+    return duplicates, {"complete": bool(complete), "listed": len(rows), "lists": scope}
+
+
+def _item_order(items):
+    """Features first, each followed by its tasks (the order the push makes them), then anything left in mapping order."""
+    by_key = {json.dumps(i["item_key"]): i for i in items}
+    by_id = {str(i["clickup_id"]): i for i in items}
+    children, roots = {}, []
+    for item in items:
+        # the parent is named by its item key, or only by its ClickUp id (an item made before its key was recorded)
+        parent = by_key.get(json.dumps(item.get("parent_key"))) or by_id.get(
+            str(item.get("parent_clickup_id"))
+        )
+        if parent is not None and parent is not item:
+            children.setdefault(json.dumps(parent["item_key"]), []).append(item)
+        else:
+            roots.append(item)
+    roots.sort(key=lambda i: i.get("kind") not in _STORY_KINDS)  # stable
+    ordered = []
+    for root in roots:
+        ordered.append(root)
+        ordered += children.get(json.dumps(root["item_key"]), [])
+    ordered += [i for i in items if not any(i is o for o in ordered)]
+    return ordered
+
+
+def _imported_names(events):
+    """``{item key as JSON: assignee names}`` of the last ``imported`` event of each item (a receipt keeps the names)."""
+    names = {}
+    for e in events:
+        entry = e.get("entry") if e["ev"] == "imported" else None
+        if isinstance(entry, dict) and not e.get("duplicate_id"):
+            names[json.dumps(e["item_key"])] = [
+                n for n in entry.get("assignees") or [] if isinstance(n, str)
+            ]
+    return names
+
+
+def _created_entries(items, people, imported):
+    by_key = {json.dumps(i["item_key"]): i for i in items}
+    out = []
+    for item in _item_order(items):
+        parent = item.get("parent_clickup_id")
+        if not parent and item.get("parent_key") is not None:
+            parent = (by_key.get(json.dumps(item["parent_key"])) or {}).get(
+                "clickup_id"
+            )
+        if item.get("person_id") in people:
+            names = [people[item["person_id"]]]
+        else:
+            names = list(imported.get(json.dumps(item["item_key"])) or [])
+        out.append(
+            {
+                "clickup_id": str(item["clickup_id"]),
+                "url": item.get("url"),
+                "name": item.get("name"),
+                "parent": str(parent) if parent else None,
+                "assignees": names,
+                # as in the Iteration 4 receipt: a story (feature) item lists no issues, so each issue is counted once
+                "issues": []
+                if item.get("kind") in _STORY_KINDS
+                else list(item.get("issues") or []),
+                "type": "story" if item.get("kind") in _STORY_KINDS else "subtask",
+                "item_key": item["item_key"],
+                "assignee_ids": list(item.get("assignee_ids") or []),
+            }
+        )
+    return out
+
+
+def _run_changes(loaded, run_id):
+    """``(closed, changed)``: each close and each other change that a ``verified`` event of this run settled.
+
+    An item's ``verified`` after an ``intent`` with ``op: close`` is a close (also of a duplicate: its events carry a
+    ``duplicate_id``); after ``reassign`` or ``update-text`` it is a change. The comment's SHA-256 is that of the last
+    ``comment`` intent of the same item in this run."""
+    closed, changed = [], []
+    for name, found in sorted(loaded.items()):
+        items = {
+            json.dumps(i["item_key"]): i for i in found["mapping"].get("items") or []
+        }
+        pending, comment = {}, {}
+        for e in found["events"]:
+            if e["run"] != run_id:
+                continue
+            slot = (json.dumps(e["item_key"]), e.get("duplicate_id"))
+            if e["ev"] == "intent":
+                pending[slot] = e
+                if e.get("op") == "comment":
+                    comment[slot] = e.get("sent_sha256")
+            elif e["ev"] == "verified":
+                intent = pending.pop(slot, None) or {}
+                item = items.get(slot[0]) or {}
+                task_id = e.get("duplicate_id") or item.get("clickup_id")
+                source = intent if e.get("duplicate_id") else item
+                if intent.get("op") == "close":
+                    closed.append(
+                        {
+                            "clickup_id": str(task_id) if task_id else None,
+                            "url": source.get("url"),
+                            "name": source.get("name"),
+                            "iteration_key": name,
+                            "at": e["at"],
+                            "comment_sha256": comment.get(slot),
+                        }
+                    )
+                elif intent.get("op") in ("reassign", "update-text"):
+                    changed.append(
+                        {
+                            "clickup_id": str(task_id) if task_id else None,
+                            "url": source.get("url"),
+                            "kind": intent["op"],
+                            "at": e["at"],
+                        }
+                    )
+    return closed, changed
+
+
+def _json_block(value):
+    """A value as JSON for a template marker: nested lines are indented to sit under the key."""
+    text = json.dumps(value, indent=2, ensure_ascii=False)
+    return text.replace("\n", "\n  ")
+
+
+def _receipt_text(values):
+    template = (state.SKILL_BASE / "templates" / "build" / _RECEIPT).read_text(
+        encoding="utf-8"
+    )
+    text = previews.fill(
+        template, {name: _json_block(value) for name, value in values.items()}
+    )
+    json.loads(text)  # a receipt that is not JSON is never written
+    return text
+
+
+def _set_first_line(run_dir, complete):
+    """``Status: complete`` when the outcome is complete, else ``Status: incomplete``: a later finish can undo an earlier one."""
+    path = run_dir / "record.md"
+    word = "Status: complete" if complete else "Status: incomplete"
+    try:
+        first, newline, rest = path.read_text(encoding="utf-8").partition("\n")
+    except FileNotFoundError:
+        first, newline, rest = None, "\n", ""
+    if first != word:
+        state._atomic_write(path, word + newline + rest)
+
+
+def _sentences(duplicates, unknown, rulings, unfinished, resume):
+    """One sentence per thing that waits on a person (the ``escalations`` of the block)."""
+    out = []
+    for found in duplicates:
+        links = " and ".join(_link(t) for t in found["tasks"])
+        out.append(
+            f"{_DUPLICATE}: {_key_words(found['item_key'])} exists {len(found['tasks'])} times ({links}). "
+            "Close one of them with a comment; do not delete it, because it may hold logged time."
+        )
+    for item in unknown:
+        out.append(
+            f"{_key_words(item['item_key'])} was sent to ClickUp but no answer came back and no task carries its "
+            "recovery line; look for it in ClickUp by hand before anything is pushed."
+        )
+    for finding in rulings:
+        what = _key_words(finding["item_key"]) if finding.get("item_key") else "an item"
+        out.append(
+            f"{finding['code']}: {what} needs a ruling before anything can be pushed; the finding is in part 4 of the preview."
+        )
+    if unfinished:
+        out.append(
+            f"Steps {', '.join(unfinished)} have not finished; continue with {resume}."
+        )
+    return out
+
+
+@register("finish")
+def _finish(ctx):
+    """``finish --run <dir>``: S9. See the block above. The cleanup form runs once on every path that can find the driver."""
+    done = {"cleanup": False}
+    config = None
+    try:
+        refuse_if_blocked(ctx)
+        config = team_config.load(ctx.run_dir / "config.lock.json", home=ctx.home)
+        return _finish_run(ctx, config, done)
+    except Exception:
+        if not done["cleanup"]:
+            done["cleanup"] = True
+            try:
+                config = config or team_config.load(
+                    ctx.run_dir / "config.lock.json", home=ctx.home
+                )
+            except Exception:
+                config = None
+            cause = _cleanup(ctx, config) if config is not None else None
+            if cause:
+                ctx.notes.append(_cleanup_note(cause))
+        raise
+
+
+def _finish_run(ctx, config, done):
+    run_dir = ctx.run_dir
+    facts = _run_file(run_dir, "facts.json")
+    plan = _run_file(run_dir, "inputs/plan-projection.json")
+    current = state.read_state(run_dir)
+    key = current["iteration_key"]
+    state_root = state.check_state_root(config["state_root"])
+    ctx.inputs += ["config.lock.json", "facts.json", "inputs/plan-projection.json"]
+    loaded = _journals(state_root, key, ctx.notes)
+    own = loaded.get(key) or {"events": [], "mapping": {}}
+    items = [i for i in own["mapping"].get("items") or [] if isinstance(i, dict)]
+    duplicates, scan = _duplicate_scan(ctx, config, state_root, key, loaded, items)
+    people = {
+        p["id"]: p["name"] for p in plan.get("people") or [] if isinstance(p, dict)
+    }
+    held = [
+        i for i in items if i.get("clickup_id") and i.get("state") != "deleted-probe"
+    ]
+    closed, changed = _run_changes(loaded, ctx.run_id)
+    iteration = facts.get("iteration") or {}
+    flags = facts.get("flags") or {}
+    receipt = {
+        "LIST_ID": (own["mapping"].get("list") or {}).get("id") or config["list_id"],
+        "SOURCE": {
+            "plan_run": flags.get("plan_run"),
+            "plan_hash": current.get("plan_hash"),
+        },
+        "RUN": ctx.run_id,
+        "DUE": iteration.get("end"),
+        "STATUS": config["status_open"],
+        "CREATED": _created_entries(held, people, _imported_names(own["events"])),
+        "CLOSED": closed,
+        "CHANGED": changed,
+        "DUPLICATES": duplicates,
+    }
+    _put(run_dir / _RECEIPT, _receipt_text(receipt))
+    ctx.outputs.append(_RECEIPT)
+
+    desired = _optional_json(run_dir / "desired.json") or {}
+    rulings = [
+        f
+        for f in desired.get("findings") or []
+        if isinstance(f, dict) and f.get("code") in (_AMBIGUOUS, _UNMAPPED)
+    ]
+    codes = current.get("codes") or {}
+    pending = [
+        k
+        for k in state.CODE_KEYS
+        if isinstance(codes.get(k), dict) and codes[k].get("code")
+    ]
+    unknown = [i for i in items if i.get("state") == "unknown"]
+    unfinished = [s for s in state.stale(run_dir, every=True) if s != "S9"]
+    if ctx.form == "plan-run":
+        waits = ["preview approval"] if pending or rulings else []
+    else:
+        waits = [_WAIT_OF_CODE[k] for k in pending] or (
+            ["preview approval"] if rulings else []
+        )
+    if duplicates or unknown or unfinished:
+        outcome, status, exit_code = "partial", "ok", 1
+    elif waits:
+        outcome, status, exit_code = "awaiting-approval", "wait", 5
+    else:
+        outcome, status, exit_code = "complete", "ok", 0
+    resume = _resume_command(ctx)
+    escalations = [_NO_APPROVALS.capitalize()] if waits else []
+    escalations += _sentences(duplicates, unknown, rulings, unfinished, resume)
+    counts = _status_counts(run_dir)
+    counts["unknown"] = len(unknown)
+    preview = run_dir / "preview.md"
+    follow = None
+    if outcome != "complete":
+        follow = resume + (f" (read {preview} first)" if preview.is_file() else "")
+    ctx.values.update(
+        outcome=outcome,
+        counts=counts,
+        waits=waits,
+        escalations=escalations,
+        next=follow,
+    )
+    ctx.line_status, ctx.exit_code = status, exit_code
+    _set_first_line(run_dir, outcome == "complete")
+
+    if scan["complete"]:
+        ctx.notes.append(
+            f"scan complete: {previews.plural(scan['listed'], 'task')} listed in {previews.plural(len(scan['lists']), 'list')}"
+        )
+    else:
+        ctx.notes.append(
+            f"scan incomplete: the listing stopped at the page cap (max_pages={config['max_pages']}), "
+            f"so a duplicate on a page that was not read could not be seen ({previews.plural(scan['listed'], 'task')} were scanned)"
+        )
+    for found in duplicates:
+        ctx.notes.append(
+            f"duplicate: {_key_words(found['item_key'])} of iteration {found['iteration_key']} is held by "
+            + ", ".join(
+                f"task {t['clickup_id']} ({previews.one_line(t['url']) or 'no link'}, created {t['created_at'] or 'at an unknown time'})"
+                for t in found["tasks"]
+            )
+        )
+    for item in unknown:
+        ctx.notes.append(
+            f"unknown: {_key_words(item['item_key'])} has no ClickUp id and is not in the receipt"
+        )
+    ctx.notes.append(
+        f"receipt to copy beside the published handoff: {run_dir / _RECEIPT}"
+    )
+    done["cleanup"] = True
+    cause = _cleanup(ctx, config)
+    if cause:
+        ctx.notes.append(_cleanup_note(cause))
+    ctx.note = f"receipt={json.dumps(str(run_dir / _RECEIPT))} outcome={outcome}"
+    return {
+        "outcome": outcome,
+        "created": len(held),
+        "closed": len(closed),
+        "changed": len(changed),
+        "duplicates": len(duplicates),
+        "unknown": len(unknown),
+        "scan": "complete" if scan["complete"] else "incomplete",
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
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
975,976c975,980
< def write_result(run_dir, values):
<     """Write ``<run folder>/result.md`` whole (the result block) and return its path."""
---
> def write_result(run_dir, values, notes=()):
>     """Write ``<run folder>/result.md`` whole (the result block) and return its path.
> 
>     ``notes`` are one-line remarks of the verb (``finish`` says there whether its scan was complete). Each is written
>     after the block as a YAML comment (``# ...``), so the file still reads as the block and the block printed to the
>     session stays the block alone."""
978c982,985
<     _atomic_write(path, result_block(values))
---
>     text = result_block(values)
>     for note in notes:
>         text += "# " + _check_text(note, "a note", none_ok=False) + "\n"
>     _atomic_write(path, text)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/parent-close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/preview.md
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/receipt.json
```
{
  "list_id": {{LIST_ID}},
  "source": {{SOURCE}},
  "run": {{RUN}},
  "due": {{DUE}},
  "status": {{STATUS}},
  "created": {{CREATED}},
  "closed": {{CLOSED}},
  "changed": {{CHANGED}},
  "duplicates": {{DUPLICATES}}
}
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/rollover.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/status.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/prompts/prompt-clickup-text.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/record.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/texts.md
## FILE tests/skills/iteration_clickup/finish_kit.py
```
"""A run that went through S0 to S4, ready for ``finish``. Not a test module.

``build`` runs the real ``import``, ``read``, ``derive`` and ``preview`` verbs on the fake ClickUp for the small plan of
``preview_kit.SPEC`` (two feature items and three task items), plays the text worker, and leaves the run folder the way a
``--plan-run`` start leaves it before ``finish`` (no ``run.lock``). The planning skill's ``worker`` verb is a fake driver
script installed under the runner's temporary home: it records its argv and answers ``ok``. One runner serves both the
GitHub reads (made-up issues) and the driver. Every id, name and url is made up.
"""

import contextlib
import io
import json
import os
import runpy
import subprocess
import sys

from .fake_clickup import Response
from .loader import load_lib
from .preview_kit import (
    ALPHA,
    BETA,
    CERI,
    LISTING,
    RHEA,
    WREN,
    Gh,
    ctask,
    made,
    make,
)

state = load_lib("state")
api = load_lib("clickup_api")

DRIVER_PATH = "fake-plan/scripts/driver.py"
# The planning skill's worker verb, as a fake: it records what it was called with and answers ok.
DRIVER = f"""
import json, os, sys
argv = sys.argv[1:]
mode = "cleanup" if "--cleanup" in argv else "end" if "--end-check" in argv else "prepare"
with open(os.environ["FAKE_DRIVER_LOG"], "a", encoding="utf-8") as fh:
    fh.write(json.dumps({{
        "mode": mode,
        "argv": argv,
        "token_in_env": {api.TOKEN_VARIABLE!r} in os.environ,
    }}) + "\\n")
print(os.environ.get("FAKE_DRIVER_" + mode.upper(), "ok"))
"""
ALL_KEYS = (ALPHA, BETA, CERI, RHEA, WREN)
PEOPLE = {tuple(CERI): "ceri", tuple(RHEA): "rhea", tuple(WREN): "wren"}


class Runner:
    """Stands in for ``subprocess.run``: a ``uv run`` command runs the fake driver in this process, anything else is a
    GitHub read answered by ``preview_kit.Gh``."""

    def __init__(self):
        self.gh = Gh()
        self.calls = []

    def __call__(self, argv, **kwargs):
        if argv[:1] != ["uv"]:
            return self.gh(argv, **kwargs)
        self.calls.append((list(argv), kwargs))
        assert argv[:4] == ["uv", "run", "--no-project", "python"], argv
        saved_env, saved_argv = os.environ, sys.argv
        out, code = io.StringIO(), 0
        try:
            os.environ = dict(kwargs["env"])
            sys.argv = [argv[4], *argv[5:]]
            with contextlib.redirect_stdout(out):
                try:
                    runpy.run_path(argv[4], run_name="__main__")
                except SystemExit as stop:
                    code = stop.code or 0
        finally:
            os.environ, sys.argv = saved_env, saved_argv
        return subprocess.CompletedProcess(argv, code, out.getvalue(), "")


class World:
    """One run at the end of S4: the kit, the tasks the fake lists and the driver's log."""

    def __init__(self, kit, listed, log, runner):
        self.kit, self.listed, self.log, self.driver = kit, listed, log, runner
        self.runner, self.run_dir = kit.runner, kit.run_dir
        self.fake, self.run = kit.runner.fake, kit.run
        self.plan_run, self.state_root = kit.run.plan_run, kit.run.state_root
        self.contract = self.plan_run / "clickup" / "return-contract.yaml"

    def verb(self, *argv):
        return self.runner.run(*argv, "--run", str(self.run_dir))

    def finish(self):
        return self.verb("finish")

    def driver_calls(self):
        if not self.log.exists():
            return []
        return [json.loads(x) for x in self.log.read_text("utf-8").splitlines()]

    def map_every_item(self):
        """Put every wanted item in the journal as made and read back, and list its task: nothing is left to create."""
        events = []
        for number, key in enumerate(ALL_KEYS, 1):
            item = self.kit.item(key)
            task_id = f"task05{number:02d}"
            parent = None
            if key[0] == "task":
                parent = next(
                    e["clickup_id"]
                    for e in events
                    if e["item_key"] == ["feature", key[1]] and e.get("clickup_id")
                )
            events += made(
                key,
                task_id,
                item["name"],
                item["issues"],
                PEOPLE.get(tuple(key)),
                parent,
            )
            self.listed.append(ctask(task_id, name=item["name"], parent=parent))
        self.kit.own_journal(events)

    def settle(self):
        """``read``, ``derive``, the text worker's text and ``preview`` again; the invocation's lock is gone at the end."""
        kit = self.kit
        assert self.verb("read").code == 0
        assert kit.derive().code == 0
        kit.fill()
        state.record(
            kit.run_dir, "texts", ["desired.json"], ["texts.md"], "ok", ended=True
        )
        done = kit.preview()
        assert done.code == 0, done.out
        lock = self.run_dir / "run.lock"
        if lock.exists():
            lock.unlink()
        self.contract.parent.mkdir(exist_ok=True)


def build(tmp_path, capsys, monkeypatch, map_all=False, team=None):
    """The run folder after ``import``, ``read``, ``derive``, the text worker and ``preview`` (``map_all``: every item is
    already made and listed, so nothing is left to create)."""
    log = tmp_path / "driver.log"
    monkeypatch.setenv("FAKE_DRIVER_LOG", str(log))
    listed = []
    routes = {
        LISTING: lambda request: {"tasks": list(listed), "last_page": True},
        ("GET", "/task/{task_id}"): Response({"err": "Task not found"}, 404),
    }
    runner = Runner()
    kit = make(tmp_path, capsys, routes=routes, gh=runner, snapshot=False)
    kit.team(planning_scripts=DRIVER_PATH, **(team or {}))
    driver = kit.runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
    driver.mkdir(parents=True)
    (driver / "driver.py").write_text(DRIVER, encoding="utf-8")
    world = World(kit, listed, log, runner)
    assert world.verb("import").code == 0
    if map_all:
        assert world.verb("read").code == 0
        assert kit.derive().code == 0
        world.map_every_item()
    world.settle()
    return world
```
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
## FILE tests/skills/iteration_clickup/fixtures/result/awaiting_approval.md
```
iteration_clickup_return:
  run: icu-demo-iteration-run-a
  step: S9
  outcome: awaiting-approval
  preview: "/state/demo-iteration/runs/icu-demo-iteration-run-a/preview.md"
  codes: {"push": "a1b2c3d4e5f6", "rollover": null, "handmade": null}
  counts: {"create": 5, "unchanged": 2, "update": 0, "close": 0, "comment": 0, "reassign": 0, "leave": 0, "handmade": 0, "unknown": 0}
  waits: ["preview approval"]
  escalations: ["Approvals are not built in this version, so this preview is a report only"]
  stop: null
  next: "/sc:iteration-clickup --resume icu-demo-iteration-run-a (read /state/demo-iteration/runs/icu-demo-iteration-run-a/preview.md first)"
```
## FILE tests/skills/iteration_clickup/fixtures/result/complete.md
```
iteration_clickup_return:
  run: icu-demo-iteration-run-a
  step: S9
  outcome: complete
  preview: "/state/demo-iteration/runs/icu-demo-iteration-run-a/preview.md"
  codes: {"push": null, "rollover": null, "handmade": null}
  counts: {"create": 0, "unchanged": 7, "update": 0, "close": 0, "comment": 0, "reassign": 0, "leave": 0, "handmade": 0, "unknown": 0}
  waits: []
  escalations: []
  stop: null
  next: null
```
## FILE tests/skills/iteration_clickup/fixtures/result/partial.md
```
iteration_clickup_return:
  run: icu-demo-iteration-run-a
  step: S9
  outcome: partial
  preview: "/state/demo-iteration/runs/icu-demo-iteration-run-a/preview.md"
  codes: {"push": null, "rollover": "9d484e60b603", "handmade": null}
  counts: {"create": 0, "unchanged": 5, "update": 0, "close": 2, "comment": 1, "reassign": 0, "leave": 0, "handmade": 0, "unknown": 1}
  waits: ["preview approval"]
  escalations: ["Approvals are not built in this version, so this preview is a report only", "E-CLK-DUPLICATE-FOUND: task alpha ceri exists 2 times (https://app.example.test/t/task0001 and https://app.example.test/t/task0002). Close one of them with a comment; do not delete it, because it may hold logged time."]
  stop: null
  next: "/sc:iteration-clickup --resume icu-demo-iteration-run-a (read /state/demo-iteration/runs/icu-demo-iteration-run-a/preview.md first)"
```
## FILE tests/skills/iteration_clickup/fixtures/result/skipped.md
```
iteration_clickup_return:
  run: null
  step: null
  outcome: skipped
  preview: null
  codes: {"push": null, "rollover": null, "handmade": null}
  counts: {"create": 0, "unchanged": 0, "update": 0, "close": 0, "comment": 0, "reassign": 0, "leave": 0, "handmade": 0, "unknown": 0}
  waits: []
  escalations: []
  stop: E-CLK-NO-TOKEN
  next: "/sc:iteration-clickup --plan-run /plans/demo-run --iteration it-demo-1"
```
## FILE tests/skills/iteration_clickup/fixtures/result/stopped.md
```
iteration_clickup_return:
  run: icu-demo-iteration-run-a
  step: S0
  outcome: stopped
  preview: null
  codes: {"push": null, "rollover": null, "handmade": null}
  counts: {"create": 0, "unchanged": 0, "update": 0, "close": 0, "comment": 0, "reassign": 0, "leave": 0, "handmade": 0, "unknown": 0}
  waits: []
  escalations: []
  stop: E-CLK-AUTH
  next: "/sc:iteration-clickup --plan-run /plans/demo-run --iteration it-demo-1"
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun_replay.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/preview_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/runs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_derive.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_drift.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_driver.py
## FILE tests/skills/iteration_clickup/test_finish.py
```
"""The ``finish`` verb of ``scripts/iterclick.py`` (design 6 S9, 7 "How receipt.json is rebuilt", 11.2 and 12.3).

Every case runs the verbs through ``main`` (``verbs.VerbRunner``) on a run folder that the ``import``, ``read``, ``derive``
and ``preview`` verbs really made (``finish_kit.build``): a small made-up plan, a temporary state root, the fake ClickUp
transport and a fake planning ``worker`` verb that records its argv. ``finish`` makes GET requests only: the runner asserts
after every call that the fake saw no ``POST``, ``PUT`` or ``DELETE``, and the duplicate cases also look at the methods
the fake recorded. Every id, name and url is made up.
"""

import hashlib
import json
import re

import pytest

from . import planrun
from .fake_clickup import FakeClickUp, Response
from .finish_kit import DRIVER, DRIVER_PATH, Runner, build
from .journal_kit import ev as journal_ev
from .journal_kit import install_clock, intent
from .loader import SKILL, load_iterclick, load_lib
from .preview_kit import CERI, DESC, LISTING, TOKEN, ctask, imported
from .runs import (
    EARLIER_KEY,
    FOUR,
    OWN_KEY,
    RUN_ID,
    WEB,
    entry_four,
    make_import_run,
    task_route,
)
from .verbs import VerbRunner, listing

api = load_lib("clickup_api")
inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")
iterclick = load_iterclick()

DUPLICATE = "E-CLK-DUPLICATE-FOUND"
LATER = "1798000000000"  # a made-up creation time (milliseconds)
CERI_TASK, ALPHA_TASK = (
    "task0503",
    "task0501",
)  # the ids finish_kit gives the mapped items


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


@pytest.fixture
def world(tmp_path, capsys, monkeypatch):
    return build(tmp_path, capsys, monkeypatch)


@pytest.fixture
def done_world(tmp_path, capsys, monkeypatch):
    """Every wanted item is made and listed: there is nothing to create or to approve."""
    return build(tmp_path, capsys, monkeypatch, map_all=True)


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def receipt_of(world):
    return json.loads((world.run_dir / "receipt.json").read_text("utf-8"))


def first_line(world):
    return (world.run_dir / "record.md").read_text("utf-8").split("\n", 1)[0]


def methods(world):
    return {r["method"] for r in world.fake.requests}


# ---------------------------------------------------------------- the outcomes
def test_a_preview_with_something_to_approve_ends_awaiting_approval_and_says_it_is_a_report_only(
    world,
):
    done = world.finish()
    assert done.code == 5, done.out
    assert done.line.startswith("ITERCLICK finish wait outcome=awaiting-approval ")
    block = done.block
    assert block["outcome"] == "awaiting-approval" and block["step"] == "S9"
    assert block["waits"] == ["preview approval"] and block["stop"] is None
    assert (
        "Approvals are not built in this version, so this preview is a report only"
        in block["escalations"]
    )
    assert block["codes"]["push"] and block["counts"]["create"] == 5
    assert block["next"] == (
        f"/sc:iteration-clickup --resume {RUN_ID} (read {world.run_dir / 'preview.md'} first)"
    )
    assert first_line(world) == "Status: incomplete"
    assert methods(world) == {"GET"}


def test_a_run_with_nothing_to_create_or_approve_is_complete(done_world):
    done = done_world.finish()
    assert done.code == 0, done.out
    assert done.line.startswith("ITERCLICK finish ok outcome=complete created=5 ")
    block = done.block
    assert block["outcome"] == "complete" and block["waits"] == []
    assert block["escalations"] == [] and block["next"] is None
    assert block["counts"]["unchanged"] == 5 and block["counts"]["create"] == 0
    assert first_line(done_world) == "Status: complete"
    # the first line is the only change a finish makes to the record: the rest was appended by the verbs
    record = (done_world.run_dir / "record.md").read_text("utf-8")
    assert record.splitlines()[-1].split()[1:3] == ["finish", "ok"]
    assert f'receipt="{done_world.run_dir / "receipt.json"}"' in record


def test_a_run_that_did_not_reach_every_step_is_partial_and_says_which_steps_are_open(
    world,
):
    state.record(world.run_dir, "preview", [], [], "stop", ended=False)
    done = world.finish()
    assert done.code == 1, done.out
    assert done.line.startswith("ITERCLICK finish ok outcome=partial ")
    assert done.block["outcome"] == "partial"
    assert any("Steps S4 have not finished" in e for e in done.block["escalations"])
    assert first_line(world) == "Status: incomplete"


def test_status_line_goes_back_to_incomplete_when_a_later_finish_is_not_complete(
    done_world,
):
    assert done_world.finish().code == 0
    assert first_line(done_world) == "Status: complete"
    state.record(done_world.run_dir, "preview", [], [], "stop", ended=False)
    assert done_world.finish().code == 1
    assert first_line(done_world) == "Status: incomplete"


def own_events(world):
    """The own journal as plain events (without the keys ``write_journal`` fills in), for a test that rewrites it."""
    return [
        {k: v for k, v in e.items() if k not in ("v", "at")}
        for e in journal.events(world.run.iteration_dir)
    ]


def test_an_item_that_is_unknown_is_named_in_the_result_and_the_escalations_and_not_in_the_receipt(
    done_world,
):
    key = ["task", "alpha", "rhea"]
    events = [e for e in own_events(done_world) if e["item_key"] != key]
    events += [
        intent(key, "2:p-09", OWN_KEY),
        journal_ev("unknown", key, "2:p-09", reason="intent-without-result"),
    ]
    done_world.kit.own_journal(events)
    done = done_world.finish()
    assert done.code == 1, done.out
    block = done.block
    assert block["counts"]["unknown"] == 1
    assert any(
        "task alpha rhea" in e and "no answer" in e for e in block["escalations"]
    )
    assert len(receipt_of(done_world)["created"]) == 4
    result = (done_world.run_dir / "result.md").read_text("utf-8")
    assert "# unknown: task alpha rhea has no ClickUp id" in result


# ---------------------------------------------------------------- the duplicate scan (design 11.2, S9)
def mine(event):
    """An event of this run (the builders of ``journal_kit`` give every event another run id)."""
    return {**event, "run": RUN_ID}


def line_of(world, key):
    team = world.run.team["team_slug"]
    person = key[2] if len(key) > 2 else None
    return journal.recovery_line(team, OWN_KEY, key[0], key[1], person)


def add_twin(world, task_id="task0599", **extra):
    """A task a person made by hand with the exact name and parent of the mapped item of Ceri's task."""
    item = world.kit.item(CERI)
    world.listed.append(
        ctask(
            task_id, name=item["name"], parent=ALPHA_TASK, date_created=LATER, **extra
        )
    )


def test_an_item_found_twice_and_two_tasks_carrying_one_recovery_line_are_duplicates_and_nothing_is_deleted(
    done_world,
):
    add_twin(done_world)
    line = line_of(done_world, ["task", "gamma", "ceri"])
    for task_id in ("task0601", "task0602"):
        done_world.listed.append(
            ctask(task_id, name="Made twice", text=line, date_created=LATER)
        )
    before = len(done_world.fake.requests)
    done = done_world.finish()
    assert done.code == 1, done.out
    assert done.line.startswith(
        "ITERCLICK finish ok outcome=partial created=5 closed=0 changed=0 duplicates=2 "
    )
    block = done.block
    assert block["outcome"] == "partial" and block["stop"] is None
    found = [e for e in block["escalations"] if e.startswith(DUPLICATE)]
    assert len(found) == 2
    assert "task alpha ceri exists 2 times" in found[0]
    assert "task gamma ceri exists 2 times" in found[1]
    for sentence in found:
        assert "Close one of them with a comment" in sentence
        assert "do not delete it" in sentence
        assert "https://app.clickup.com/t/" in sentence
    # nothing was deleted or written: one listing and GET reads only
    calls = done_world.fake.requests[before:]
    assert {r["method"] for r in calls} == {"GET"}
    assert len([r for r in calls if r["path"].endswith("/task")]) == 1
    assert done_world.fake.writes() == []
    duplicates = receipt_of(done_world)["duplicates"]
    assert [d["item_key"] for d in duplicates] == [
        ["task", "alpha", "ceri"],
        ["task", "gamma", "ceri"],
    ]
    assert {d["iteration_key"] for d in duplicates} == {OWN_KEY}
    assert [t["clickup_id"] for t in duplicates[0]["tasks"]] == [CERI_TASK, "task0599"]
    assert [t["clickup_id"] for t in duplicates[1]["tasks"]] == ["task0601", "task0602"]
    assert duplicates[1]["tasks"][0] == {
        "clickup_id": "task0601",
        "url": "https://app.clickup.com/t/task0601",
        "created_at": "2026-12-23T04:26:40Z",
    }
    result = (done_world.run_dir / "result.md").read_text("utf-8")
    assert "# duplicate: task gamma ceri of iteration " in result
    assert first_line(done_world) == "Status: incomplete"
    assert len(done_world.driver_calls()) == 1  # the cleanup, and nothing else


def test_a_task_that_an_items_duplicates_already_names_is_not_reported_again(
    done_world,
):
    add_twin(done_world)
    events = own_events(done_world) + [
        journal_ev(
            "duplicate", CERI, "ruling:1", duplicate_id="task0599", quoted="keep one"
        )
    ]
    done_world.kit.own_journal(events)
    done = done_world.finish()
    assert done.code == 0, done.out
    assert done.block["outcome"] == "complete"
    assert receipt_of(done_world)["duplicates"] == []


@pytest.mark.parametrize("journaled", [False, True])
def test_two_tasks_with_one_recovery_line_are_reported_unless_the_second_is_in_the_items_duplicates(
    done_world, journaled
):
    line = line_of(done_world, CERI)
    for (
        row
    ) in done_world.listed:  # the mapped task carries the line, as the push wrote it
        if row["id"] == CERI_TASK:
            row["markdown_description"] += "\n" + line
    done_world.listed.append(ctask("task0599", name="Made twice", text=line))
    if journaled:
        done_world.kit.own_journal(
            own_events(done_world)
            + [journal_ev("duplicate", CERI, "ruling:1", duplicate_id="task0599")]
        )
    done = done_world.finish()
    assert done.code == (0 if journaled else 1), done.out
    assert len(receipt_of(done_world)["duplicates"]) == (0 if journaled else 1)


def test_a_duplicate_a_person_closed_is_not_reported_again(done_world):
    add_twin(done_world, status={"status": "Closed", "type": "closed"})
    done = done_world.finish()
    assert done.code == 0, done.out
    assert receipt_of(done_world)["duplicates"] == []


def test_a_task_of_another_iterations_item_with_the_same_name_is_not_a_twin(done_world):
    add_twin(done_world, "task0599")
    old = ["legacy", "task0599"]
    done_world.kit.earlier_journal([imported(old, "task0599")], key=EARLIER_KEY)
    done = done_world.finish()
    assert done.code == 0, done.out
    assert receipt_of(done_world)["duplicates"] == []


# ---------------------------------------------------------------- the cleanup form of the planning worker verb
def test_the_cleanup_form_runs_once_with_this_runs_folder_and_nothing_else_of_the_driver(
    done_world,
):
    assert done_world.driver_calls() == []
    assert done_world.finish().code == 0
    calls = done_world.driver_calls()
    assert len(calls) == 1
    assert calls[0]["mode"] == "cleanup" and calls[0]["token_in_env"] is False
    assert calls[0]["argv"] == [
        "worker",
        "--cleanup",
        "--caller-run",
        str(done_world.run_dir),
    ]
    assert len(done_world.driver.calls) == 1


def test_a_cleanup_that_fails_is_a_note_and_never_a_stop(done_world, monkeypatch):
    monkeypatch.setenv("FAKE_DRIVER_CLEANUP", "refused")
    done = done_world.finish()
    assert done.code == 0 and done.block["outcome"] == "complete", done.out
    result = (done_world.run_dir / "result.md").read_text("utf-8")
    assert (
        "# cleanup: the worker verb's cleanup form did not finish (cause refused)"
        in result
    )


def test_a_blocked_run_is_cleaned_up_and_then_refused_with_the_block_as_the_stop(
    done_world,
):
    current = state.read_state(done_world.run_dir)
    current["blocked"] = {"code": "E-CLK-WORKER-STALLED", "cause": "install-changed"}
    state._write_state(done_world.run_dir, current)
    done = done_world.finish()
    assert (
        done.line
        == "ITERCLICK finish stop code=E-CLK-WORKER-STALLED cause=install-changed"
    )
    assert done.code == exit_of("E-CLK-WORKER-STALLED")
    assert done.block["outcome"] == "stopped"
    assert done.block["next"].startswith("/sc:iteration-clickup --plan-run ")
    assert [c["mode"] for c in done_world.driver_calls()] == ["cleanup"]
    assert not (done_world.run_dir / "receipt.json").exists()
    assert not (done_world.run_dir / "run.lock").exists()


def test_a_stop_while_listing_still_runs_the_cleanup_once(done_world):
    done_world.fake.routes[LISTING] = Response({"err": "Token invalid"}, 401)
    done = done_world.finish()
    assert done.code == exit_of("E-CLK-AUTH")
    assert done.line == "ITERCLICK finish stop code=E-CLK-AUTH step=finish"
    assert done.block["outcome"] == "stopped" and done.block["stop"] == "E-CLK-AUTH"
    assert [c["mode"] for c in done_world.driver_calls()] == ["cleanup"]
    assert not (done_world.run_dir / "receipt.json").exists()
    assert state.read_state(done_world.run_dir)["steps"]["S9"]["ended"] is False


# ---------------------------------------------------------------- the listing
def test_finish_takes_one_listing_of_the_whole_scope_and_reads_nothing_else(done_world):
    before = len(done_world.fake.requests)
    assert done_world.finish().code == 0
    calls = done_world.fake.requests[before:]
    assert [(r["method"], r["path"].rsplit("/", 1)[-1]) for r in calls] == [
        ("GET", "task")
    ]
    assert calls[0]["params"]["include_closed"] == ["true"]
    assert calls[0]["params"]["subtasks"] == ["true"]
    assert calls[0]["params"]["page"] == ["0"]


def test_a_listing_stopped_by_the_page_cap_is_a_note_in_the_result_and_never_a_stop(
    done_world,
):
    # every page holds tasks and none has the last_page flag: the listing cannot end within max_pages
    done_world.fake.routes[LISTING] = lambda request: {"tasks": list(done_world.listed)}
    done = done_world.finish()
    assert done.code == 0, done.out
    assert done.line.endswith("scan=incomplete") and done.block["stop"] is None
    result = (done_world.run_dir / "result.md").read_text("utf-8")
    assert (
        "# scan incomplete: the listing stopped at the page cap (max_pages=20)"
        in result
    )
    assert "E-CLK-PAGE-CAP" not in done.out + result
    assert len(receipt_of(done_world)["created"]) == 5  # the receipt is still built


# ---------------------------------------------------------------- the receipt
def test_the_receipt_holds_ids_links_names_and_issue_keys_and_no_text_and_no_token(
    done_world,
):
    assert done_world.finish().code == 0
    path = done_world.run_dir / "receipt.json"
    receipt = json.loads(path.read_text("utf-8"))
    assert list(receipt) == [
        "list_id",
        "source",
        "run",
        "due",
        "status",
        "created",
        "closed",
        "changed",
        "duplicates",
    ]
    facts = json.loads((done_world.run_dir / "facts.json").read_text("utf-8"))
    assert receipt["run"] == RUN_ID and receipt["status"] == "to do"
    assert receipt["due"] == facts["iteration"]["end"]
    assert receipt["source"] == {
        "plan_run": str(done_world.plan_run),
        "plan_hash": state.read_state(done_world.run_dir)["plan_hash"],
    }
    assert receipt["closed"] == [] and receipt["changed"] == []
    created = receipt["created"]
    assert [
        c["item_key"] for c in created
    ] == [  # features first, each followed by its tasks
        ["feature", "alpha"],
        ["task", "alpha", "ceri"],
        ["task", "alpha", "rhea"],
        ["feature", "beta"],
        ["task", "beta", "wren"],
    ]
    assert all(
        set(c)
        == {
            "clickup_id",
            "url",
            "name",
            "parent",
            "assignees",
            "issues",
            "type",
            "item_key",
            "assignee_ids",
        }
        for c in created
    )
    assert [c["type"] for c in created] == [
        "story",
        "subtask",
        "subtask",
        "story",
        "subtask",
    ]
    ceri = created[1]
    assert ceri["parent"] == ALPHA_TASK and ceri["assignees"] == ["Ceri"]
    assert ceri["issues"] == done_world.kit.item(CERI)["issues"]
    assert ceri["url"] == f"https://app.clickup.com/t/{CERI_TASK}"
    assert created[0]["parent"] is None and created[0]["assignees"] == []
    assert [c["issues"] for c in created if c["type"] == "story"] == [[], []]
    # no description text and no token anywhere in what this verb wrote, and no temporary file is left
    for file in done_world.run_dir.rglob("*"):
        if file.is_file():
            data = file.read_bytes()
            assert DESC.encode() not in data and TOKEN.encode() not in data, file
    assert list(done_world.run_dir.glob("*.tmp")) == []
    # a receipt this skill wrote imports as one: the reader of receipt_imports takes it
    read = inputs.read_receipt(path, WEB)
    assert [e["clickup_id"] for e in read["entries"]] == [
        c["clickup_id"] for c in created
    ]
    assert sum(len(e["issues"]) for e in read["entries"]) == sum(
        len(c["issues"]) for c in created
    )


def test_closed_and_changed_hold_what_this_run_verified_in_either_iteration(
    done_world,
):
    old, other = ["legacy", "task0901"], ["legacy", "task0902"]
    comment_sha, close_sha = "cd" * 32, "ef" * 32
    pair = {"list": "list0001", "name": "An old item", "attempt": 1}
    earlier = [
        mine(imported(old, "task0901", name="An old item")),
        mine(
            journal_ev(
                "intent", old, "1:r-01", op="comment", sent_sha256=comment_sha, **pair
            )
        ),
        mine(journal_ev("verified", old, "1:r-01")),
        mine(
            journal_ev(
                "intent", old, "1:r-05", op="close", sent_sha256=close_sha, **pair
            )
        ),
        mine(journal_ev("verified", old, "1:r-05")),
        # a close of another run does not belong to this receipt
        imported(other, "task0902", name="Another old item"),
        journal_ev(
            "intent", other, "1:r-02", op="close", sent_sha256=close_sha, **pair
        ),
        journal_ev("verified", other, "1:r-02"),
    ]
    done_world.kit.earlier_journal(earlier, key=EARLIER_KEY)
    done_world.kit.own_journal(
        own_events(done_world)
        + [
            mine(
                journal_ev(
                    "intent",
                    CERI,
                    "1:r-03",
                    op="update-text",
                    sent_sha256=close_sha,
                    **pair,
                )
            ),
            mine(journal_ev("verified", CERI, "1:r-03")),
            journal_ev("duplicate", CERI, "ruling:1", duplicate_id="task0599"),
            mine(
                journal_ev(
                    "intent",
                    CERI,
                    "1:r-04",
                    op="close",
                    duplicate_id="task0599",
                    sent_sha256=close_sha,
                    url="https://app.clickup.com/t/task0599",
                    **{**pair, "name": "Made twice"},
                )
            ),
            mine(journal_ev("verified", CERI, "1:r-04", duplicate_id="task0599")),
        ]
    )
    done = done_world.finish()
    assert done.code == 0, done.out
    assert " closed=2 changed=1 " in done.line
    receipt = receipt_of(done_world)
    at = "2027-01-04T09:30:12Z"
    assert receipt["closed"] == [
        {
            "clickup_id": "task0901",
            "url": "https://app.clickup.com/t/task0901",
            "name": "An old item",
            "iteration_key": EARLIER_KEY,
            "at": at,
            "comment_sha256": comment_sha,
        },
        {
            "clickup_id": "task0599",
            "url": "https://app.clickup.com/t/task0599",
            "name": "Made twice",
            "iteration_key": OWN_KEY,
            "at": at,
            "comment_sha256": None,
        },
    ]
    assert receipt["changed"] == [
        {
            "clickup_id": CERI_TASK,
            "url": f"https://app.clickup.com/t/{CERI_TASK}",
            "kind": "update-text",
            "at": at,
        }
    ]
    assert (
        len(receipt["created"]) == 5
    )  # the old items belong to the earlier iteration's receipt


def test_the_receipt_of_a_run_that_was_resumed_equals_the_receipt_of_an_uninterrupted_run(
    done_world, tmp_path, monkeypatch
):
    assert done_world.finish().code == 0
    path = done_world.run_dir / "receipt.json"
    reference = path.read_bytes()
    path.unlink()
    real = state._atomic_write

    def crash(target, text):
        if (
            target.name == "receipt.json"
        ):  # the host goes away with a half-written temporary file
            target.with_name("receipt.json.tmp").write_text(text[:30], encoding="utf-8")
            raise OSError("the host went away")
        return real(target, text)

    monkeypatch.setattr(state, "_atomic_write", crash)
    crashed = done_world.finish()
    assert (
        crashed.code == 1 and crashed.line == "ITERCLICK finish stop reason=unexpected"
    )
    monkeypatch.setattr(state, "_atomic_write", real)
    assert not path.exists() and path.with_name("receipt.json.tmp").exists()
    team = tmp_path / "team.json"
    team.write_bytes((done_world.run_dir / "config.lock.json").read_bytes())
    resumed = done_world.runner.run("resume", "--run-id", RUN_ID, "--config", str(team))
    assert resumed.code == 0 and " next=finish " in resumed.line, resumed.out
    assert done_world.finish().code == 0
    assert path.read_bytes() == reference
    assert list(done_world.run_dir.glob("*.tmp")) == []


def test_an_imported_iteration_4_shaped_receipt_gives_a_receipt_of_17_created_entries(
    tmp_path, capsys, monkeypatch
):
    monkeypatch.setenv("FAKE_DRIVER_LOG", str(tmp_path / "driver.log"))
    plan_run = planrun.build_iteration4_shaped(tmp_path / "plan-run")
    plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
    run = make_import_run(tmp_path, plan, plan_run, [entry_four()])
    run.team["planning_scripts"] = DRIVER_PATH
    (run.run_dir / "config.lock.json").write_text(json.dumps(run.team), "utf-8")
    fake = FakeClickUp(
        routes={
            **task_route([inputs.read_receipt(FOUR, WEB)]),
            LISTING: {"tasks": [], "last_page": True},
        }
    )
    runner = VerbRunner(tmp_path, capsys, fake=fake, gh=Runner())
    folder = runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
    folder.mkdir(parents=True)
    (folder / "driver.py").write_text(DRIVER, encoding="utf-8")
    directory = str(run.run_dir)
    assert runner.run("import", "--run", directory).code == 0
    done = runner.run("finish", "--run", directory)
    assert done.code == 1, done.out  # the other steps of the run were not made here
    receipt = json.loads((run.run_dir / "receipt.json").read_text("utf-8"))
    created = receipt["created"]
    assert len(created) == 17
    assert [c["type"] for c in created].count("story") == 5
    assert sum(len(c["issues"]) for c in created) == 129
    assert (
        created[0]["type"] == "story"
    )  # a feature, then its tasks, in the order the push makes them
    latest = None
    for entry in created:
        latest = entry["clickup_id"] if entry["type"] == "story" else latest
        assert entry["type"] == "story" or entry["parent"] == latest
    # the planning config's names, not the longer names the hand-made receipt holds
    assert {c["assignees"][0] for c in created if c["type"] == "subtask"} == {
        "Ceri",
        "Rhea",
        "Wren",
    }
    assert [
        e["clickup_id"]
        for e in inputs.read_receipt(run.run_dir / "receipt.json", WEB)["entries"]
    ] == [c["clickup_id"] for c in created]


def test_the_receipt_template_has_exactly_the_nine_markers_of_the_receipt():
    text = (SKILL / "templates" / "build" / "receipt.json").read_text("utf-8")
    assert sorted(re.findall(r"\{\{([A-Z_]+)\}\}", text)) == sorted(
        [
            "LIST_ID",
            "SOURCE",
            "RUN",
            "DUE",
            "STATUS",
            "CREATED",
            "CLOSED",
            "CHANGED",
            "DUPLICATES",
        ]
    )
    assert chr(0x2014) not in text and chr(0x2013) not in text


# ---------------------------------------------------------------- the locks and what finish writes
def test_finish_takes_the_run_lock_when_no_verb_of_the_invocation_holds_it_and_releases_it(
    done_world,
):
    assert not (done_world.run_dir / "run.lock").exists()
    assert done_world.finish().code == 0
    assert not (done_world.run_dir / "run.lock").exists()


def test_finish_releases_the_lock_an_earlier_verb_of_the_invocation_took(
    done_world, tmp_path
):
    team = tmp_path / "team.json"
    team.write_bytes((done_world.run_dir / "config.lock.json").read_bytes())
    resumed = done_world.runner.run("resume", "--run-id", RUN_ID, "--config", str(team))
    assert resumed.code == 0
    assert state.held_lock(done_world.run_dir / "run.lock")["form"] == "resume"
    assert done_world.finish().code == 0
    assert not (done_world.run_dir / "run.lock").exists()


def test_finish_never_removes_a_lock_it_did_not_take(done_world, monkeypatch):
    foreign = {
        "run": RUN_ID,
        "verb": "finish",
        "form": "resume",
        "host": "another-host",
        "started": "2027-01-01T00:00:00Z",
    }
    real = iterclick._duplicate_scan

    def scan(
        *args, **kwargs
    ):  # another invocation takes the lock over while this one runs
        found = real(*args, **kwargs)
        (done_world.run_dir / "run.lock").write_text(json.dumps(foreign), "utf-8")
        return found

    monkeypatch.setattr(iterclick, "_duplicate_scan", scan)
    assert done_world.finish().code == 0
    held = state.held_lock(done_world.run_dir / "run.lock")
    assert held is not None and held["host"] == "another-host"


def test_finish_changes_nothing_in_clickup_and_removes_nothing_in_the_run_folder(
    world,
):
    before = dict(listing(world.run_dir))
    assert world.finish().code == 5
    after = dict(listing(world.run_dir))
    assert set(before) <= set(after)
    assert set(after) - set(before) == {"receipt.json", "result.md"} - set(before)
    assert methods(world) == {"GET"} and world.fake.writes() == []


def test_the_step_end_records_the_receipt_as_an_output(done_world):
    assert done_world.finish().code == 0
    step = state.read_state(done_world.run_dir)["steps"]["S9"]
    path = done_world.run_dir / "receipt.json"
    assert step["ended"] is True
    assert step["outputs"] == {
        "receipt.json": hashlib.sha256(path.read_bytes()).hexdigest()
    }
    assert set(step["inputs"]) == {
        "config.lock.json",
        "facts.json",
        "inputs/plan-projection.json",
    }
    assert state.stale(done_world.run_dir) is None  # every step of the run is current
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_verb.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_intake.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_resume_status.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts_verbs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/verbs.py
## FILE tests/skills/test_iteration_clickup_return_contract.py
```
"""The return contract of ``/sc:iteration-clickup`` and the result block (design 12.3), pinned.

The planning skill's wave 13 reads ``<planning run dir>/clickup/return-contract.yaml``; a person reads the result block the
command prints last. This file pins both: the WC-4 worker fields and the keys of ``iteration_clickup_return`` are exactly
those of design 12.3; the outcome table gives each outcome its ``worker_status`` and reason; a ``--plan-run`` start writes
the contract on every outcome (a stop after S0 included) and a ``--resume`` never does; a ``--plan-run`` start sends no
write to ClickUp even when an earlier run of the iteration holds an approval file; and five golden result files match the
block the code renders.

The fakes, the made-up run folders and the isolated loader come from the ``iteration_clickup`` test package (this skill's
``lib`` package has the same name as the planning skill's, so it is only ever loaded through ``loader.py``). Every case runs
on a fake ClickUp transport and made-up ids, under the same guard as that folder: no real token and no network.
"""

import json
import os
import re
from pathlib import Path

import pytest
import yaml

from tests.skills.iteration_clickup import planrun
from tests.skills.iteration_clickup.fake_clickup import Response
from tests.skills.iteration_clickup.finish_kit import Runner, build
from tests.skills.iteration_clickup.guard import apply_guard, block_network
from tests.skills.iteration_clickup.idrules import string_problems
from tests.skills.iteration_clickup.journal_kit import install_clock
from tests.skills.iteration_clickup.loader import FIXTURES, SKILL, load_lib
from tests.skills.iteration_clickup.preview_kit import LISTING, TOKEN, ctask, make
from tests.skills.iteration_clickup.runs import OWN_KEY, RUN_ID, team_file
from tests.skills.iteration_clickup.verbs import VerbRunner

api = load_lib("clickup_api")
state = load_lib("state")

MODULE = Path(__file__).name
GOLDEN = FIXTURES / "result"
WORKER_KEYS = [
    "worker_contract_version",
    "worker_status",
    "command",
    "report_path",
    "artifacts",
    "blocked_question",
    "reason",
    "iteration_clickup_return",
]
BLOCK_KEYS = [
    "run",
    "step",
    "outcome",
    "preview",
    "codes",
    "counts",
    "waits",
    "escalations",
    "stop",
    "next",
]
CODE_KEYS = ["push", "rollover", "handmade"]
COUNT_KEYS = [
    "create",
    "unchanged",
    "update",
    "close",
    "comment",
    "reassign",
    "leave",
    "handmade",
    "unknown",
]
WAITS = [
    "preview approval",
    "push approval",
    "rollover approval",
    "hand-made approval",
    "iteration-key ruling",
]
OUTCOMES = ["awaiting-approval", "complete", "partial", "skipped", "stopped"]
CONTRACT = "return-contract.yaml"


@pytest.fixture(autouse=True)
def guard(monkeypatch):
    apply_guard(monkeypatch, os.environ, MODULE)
    block_network(monkeypatch, MODULE)
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


def contract_of(plan_run):
    folder = Path(plan_run) / "clickup"
    return yaml.safe_load((folder / CONTRACT).read_text("utf-8"))


def start_command(world):
    return f"/sc:iteration-clickup --plan-run {world.plan_run} --iteration {planrun.ITERATION['id']}"


# ---------------------------------------------------------------- the fields of design 12.3
def canonical(outcome="awaiting-approval", **change):
    values = {
        "run": RUN_ID,
        "step": "S9",
        "outcome": outcome,
        "preview": f"/state/{OWN_KEY}/runs/{RUN_ID}/preview.md",
        "codes": {"push": "a1b2c3d4e5f6"},
        "counts": {"create": 5},
        "waits": ["preview approval"],
        "escalations": ["one sentence"],
        "stop": None,
        "next": "/sc:iteration-clickup --resume x",
        "command": "/sc:iteration-clickup --plan-run /plans/p --iteration i",
        "report_path": "/state/preview.md",
    }
    values.update(change)
    return values


@pytest.mark.parametrize(
    "values",
    [
        canonical(),
        canonical("complete", waits=[], escalations=[], codes={}, next=None),
        canonical("partial"),
        canonical("stopped", stop="E-CLK-AUTH", waits=[], escalations=[]),
        canonical("skipped", stop="E-CLK-NO-TOKEN", run=None, step=None, preview=None),
    ],
    ids=OUTCOMES[::-1],
)
def test_the_worker_fields_and_the_return_keys_are_exactly_those_of_design_12_3(values):
    data = yaml.safe_load(state.contract_text(values))
    assert list(data) == WORKER_KEYS
    assert data["worker_contract_version"] == "1"
    assert data["artifacts"] == [] and data["blocked_question"] is None
    block = data["iteration_clickup_return"]
    assert list(block) == BLOCK_KEYS
    assert list(block["codes"]) == CODE_KEYS and list(block["counts"]) == COUNT_KEYS
    assert block["outcome"] in OUTCOMES and set(block["waits"]) <= set(WAITS)
    # the printed block is the same keys without the worker fields
    printed = yaml.safe_load(state.result_block(values))
    assert list(printed) == ["iteration_clickup_return"]
    assert printed["iteration_clickup_return"] == block


def test_the_result_template_names_the_ten_keys_of_the_block_in_order():
    text = (SKILL / "templates" / "build" / "result.md").read_text("utf-8")
    assert re.findall(r"(?m)^  ([a-z_]+): \{\{[A-Z]+\}\}$", text) == BLOCK_KEYS
    assert text.startswith("iteration_clickup_return:\n")


def test_the_contract_is_the_seven_worker_lines_and_then_the_block():
    values = canonical()
    text = state.contract_text(values)
    head, block = text.split("iteration_clickup_return:\n", 1)
    assert head == (
        'worker_contract_version: "1"\n'
        "worker_status: partial\n"
        'command: "/sc:iteration-clickup --plan-run /plans/p --iteration i"\n'
        'report_path: "/state/preview.md"\n'
        "artifacts: []\n"
        "blocked_question: null\n"
        "reason: null\n"
    )
    assert "iteration_clickup_return:\n" + block == state.result_block(values)


@pytest.mark.parametrize(
    "outcome, stop, status, reason",
    [
        ("complete", None, "succeeded", None),
        ("awaiting-approval", None, "partial", None),
        ("partial", None, "partial", None),
        ("skipped", "E-CLK-NO-TOKEN", "failed", "no_token"),
        ("skipped", "E-CLK-CONFIG-MISSING", "failed", "config_missing"),
        ("stopped", "E-CLK-ITERATION-KEY", "partial", None),
        ("stopped", "E-CLK-AUTH", "failed", "E-CLK-AUTH"),
        ("stopped", "E-CLK-PAGE-CAP", "failed", "E-CLK-PAGE-CAP"),
        ("stopped", None, "failed", "unexpected"),
    ],
)
def test_each_outcome_gives_its_worker_status_and_reason(outcome, stop, status, reason):
    values = canonical(outcome, stop=stop)
    assert state.worker_fields(values) == (status, reason)
    data = yaml.safe_load(state.contract_text(values))
    assert (data["worker_status"], data["reason"]) == (status, reason)


def test_blocked_is_never_written_and_a_skipped_run_needs_one_of_its_two_stops():
    with pytest.raises(ValueError):
        state.contract_text(canonical(worker_status="blocked"))
    with pytest.raises(ValueError):
        state.worker_fields(canonical("skipped", stop="E-CLK-AUTH"))


# ---------------------------------------------------------------- the five golden result files
LINK = "https://app.example.test/t/task000"
APPROVALS = "Approvals are not built in this version, so this preview is a report only"
DEMO_RUN = "icu-demo-iteration-run-a"
DEMO_PREVIEW = f"/state/demo-iteration/runs/{DEMO_RUN}/preview.md"
DEMO_RESUME = f"/sc:iteration-clickup --resume {DEMO_RUN} (read {DEMO_PREVIEW} first)"
DEMO_START = "/sc:iteration-clickup --plan-run /plans/demo-run --iteration it-demo-1"


def zeros(**some):
    return {key: some.get(key, 0) for key in COUNT_KEYS}


GOLDEN_BLOCKS = {
    "awaiting_approval.md": {
        "run": DEMO_RUN,
        "step": "S9",
        "outcome": "awaiting-approval",
        "preview": DEMO_PREVIEW,
        "codes": {"push": "a1b2c3d4e5f6", "rollover": None, "handmade": None},
        "counts": zeros(create=5, unchanged=2),
        "waits": ["preview approval"],
        "escalations": [APPROVALS],
        "stop": None,
        "next": DEMO_RESUME,
    },
    "complete.md": {
        "run": DEMO_RUN,
        "step": "S9",
        "outcome": "complete",
        "preview": DEMO_PREVIEW,
        "codes": dict.fromkeys(CODE_KEYS),
        "counts": zeros(unchanged=7),
        "waits": [],
        "escalations": [],
        "stop": None,
        "next": None,
    },
    "partial.md": {
        "run": DEMO_RUN,
        "step": "S9",
        "outcome": "partial",
        "preview": DEMO_PREVIEW,
        "codes": {"push": None, "rollover": "9d484e60b603", "handmade": None},
        "counts": zeros(unchanged=5, close=2, comment=1, unknown=1),
        "waits": ["preview approval"],
        "escalations": [
            APPROVALS,
            f"E-CLK-DUPLICATE-FOUND: task alpha ceri exists 2 times ({LINK}1 and {LINK}2). "
            "Close one of them with a comment; do not delete it, because it may hold logged time.",
        ],
        "stop": None,
        "next": DEMO_RESUME,
    },
    "stopped.md": {
        "run": DEMO_RUN,
        "step": "S0",
        "outcome": "stopped",
        "preview": None,
        "codes": dict.fromkeys(CODE_KEYS),
        "counts": zeros(),
        "waits": [],
        "escalations": [],
        "stop": "E-CLK-AUTH",
        "next": DEMO_START,
    },
    "skipped.md": {
        "run": None,
        "step": None,
        "outcome": "skipped",
        "preview": None,
        "codes": dict.fromkeys(CODE_KEYS),
        "counts": zeros(),
        "waits": [],
        "escalations": [],
        "stop": "E-CLK-NO-TOKEN",
        "next": DEMO_START,
    },
}


def test_there_is_one_golden_file_for_each_of_the_five_outcomes():
    assert sorted(p.name for p in GOLDEN.iterdir()) == sorted(GOLDEN_BLOCKS)
    assert sorted(b["outcome"] for b in GOLDEN_BLOCKS.values()) == OUTCOMES


@pytest.mark.parametrize("name", sorted(GOLDEN_BLOCKS))
def test_a_golden_result_file_matches_the_rendered_block_and_its_meaning(name):
    expected = GOLDEN_BLOCKS[name]
    text = (GOLDEN / name).read_text("utf-8")
    # byte for byte what the code renders for these values ...
    assert text == state.result_block(expected)
    # ... and, read as YAML, what the design says the values mean (so the golden is not just the code's own echo)
    assert yaml.safe_load(text) == {"iteration_clickup_return": expected}
    assert list(yaml.safe_load(text)["iteration_clickup_return"]) == BLOCK_KEYS
    # made-up ids only (the strict rule of the folder), no dash characters and no token
    assert string_problems(text, strict=True) == []
    assert chr(0x2014) not in text and chr(0x2013) not in text and TOKEN not in text


# ---------------------------------------------------------------- a --plan-run start writes the contract on every outcome
def run_finish(tmp_path, capsys, monkeypatch, case):
    """A run at the end of S4 whose ``finish`` ends as ``case`` says; returns ``(world, done)``."""
    world = build(tmp_path, capsys, monkeypatch, map_all=case != "awaiting-approval")
    if case == "partial":  # a task made twice
        item = world.kit.item(["task", "alpha", "ceri"])
        world.listed.append(ctask("task0599", name=item["name"], parent="task0501"))
    return world, world.finish()


@pytest.mark.parametrize(
    "case, status, code",
    [
        ("complete", "succeeded", 0),
        ("awaiting-approval", "partial", 5),
        ("partial", "partial", 1),
    ],
)
def test_finish_of_a_plan_run_start_writes_the_contract_of_its_outcome(
    tmp_path, capsys, monkeypatch, case, status, code
):
    world, done = run_finish(tmp_path, capsys, monkeypatch, case)
    assert done.code == code, done.out
    data = contract_of(world.plan_run)
    assert list(data) == WORKER_KEYS
    assert (data["worker_status"], data["reason"]) == (status, None)
    assert data["command"] == start_command(world)
    assert data["report_path"] == str(world.run_dir / "preview.md")
    # the contract holds the printed block, value for value
    assert data["iteration_clickup_return"] == done.block
    assert done.block["outcome"] == case
    assert TOKEN not in (world.plan_run / "clickup" / CONTRACT).read_text("utf-8")
    assert [p.name for p in (world.plan_run / "clickup").iterdir()] == [CONTRACT]


def test_a_stop_after_s0_writes_the_contract_with_the_stop_code_as_its_reason(
    tmp_path, capsys
):
    routes = {LISTING: Response({"err": "Token invalid"}, 401)}
    kit = make(tmp_path, capsys, routes=routes, gh=Runner(), snapshot=False)
    directory = str(kit.run_dir)
    assert kit.runner.run("import", "--run", directory).code == 0
    done = kit.runner.run("read", "--run", directory)
    assert " ".join(done.line.split()[:4]) == "ITERCLICK read stop code=E-CLK-AUTH"
    data = contract_of(kit.run.plan_run)
    assert (data["worker_status"], data["reason"]) == ("failed", "E-CLK-AUTH")
    block = data["iteration_clickup_return"]
    assert (block["outcome"], block["step"], block["stop"]) == (
        "stopped",
        "S0",
        "E-CLK-AUTH",
    )
    assert block == done.block
    # no preview yet: the report is the result file of the run
    assert data["report_path"] == str(kit.run_dir / "result.md")
    assert (kit.run_dir / "result.md").is_file()


def intake(tmp_path, capsys, *extra, config=True):
    plan_run = tmp_path / "plan-run"
    plan_run.mkdir()
    root = tmp_path / "state"
    root.mkdir()
    team = tmp_path / "team.json"
    if config:
        team.write_text(json.dumps(team_file(root)), encoding="utf-8")
    runner = VerbRunner(tmp_path, capsys)
    done = runner.run(
        "intake",
        "--plan-run",
        str(plan_run),
        "--iteration",
        planrun.ITERATION["id"],
        "--config",
        str(team),
        *extra,
    )
    return plan_run, done


def test_a_start_with_no_token_writes_a_skipped_contract(tmp_path, capsys, monkeypatch):
    monkeypatch.delenv(api.TOKEN_VARIABLE)
    plan_run, done = intake(tmp_path, capsys)
    assert (
        " ".join(done.line.split()[:4]) == "ITERCLICK intake stop code=E-CLK-NO-TOKEN"
    )
    data = contract_of(plan_run)
    assert (data["worker_status"], data["reason"]) == ("failed", "no_token")
    assert data["iteration_clickup_return"]["outcome"] == "skipped"
    assert (
        data["report_path"] is None and data["iteration_clickup_return"]["run"] is None
    )


def test_a_start_with_no_team_file_writes_a_skipped_contract(tmp_path, capsys):
    plan_run, done = intake(tmp_path, capsys, config=False)
    assert (
        " ".join(done.line.split()[:4])
        == "ITERCLICK intake stop code=E-CLK-CONFIG-MISSING"
    )
    data = contract_of(plan_run)
    assert (data["worker_status"], data["reason"]) == ("failed", "config_missing")
    assert data["iteration_clickup_return"]["outcome"] == "skipped"


# ---------------------------------------------------------------- a --resume never writes it
SENTINEL = "worker_status: partial  # a contract an earlier start wrote\n"


def test_a_resume_and_the_finish_after_it_never_write_the_contract(
    tmp_path, capsys, monkeypatch
):
    world = build(tmp_path, capsys, monkeypatch)
    world.contract.write_text(SENTINEL, encoding="utf-8")
    team = tmp_path / "team.json"
    team.write_bytes((world.run_dir / "config.lock.json").read_bytes())
    resumed = world.runner.run("resume", "--run-id", RUN_ID, "--config", str(team))
    assert resumed.code == 0, resumed.out
    done = (
        world.finish()
    )  # the verb of the resumed invocation: its lock has the form resume
    assert done.code == 5 and done.block["outcome"] == "awaiting-approval"
    assert world.contract.read_text("utf-8") == SENTINEL
    # a status never writes it either, and prints the same keys in its block
    status = world.runner.run("status", "--run-id", RUN_ID, "--config", str(team))
    assert list(status.block) == BLOCK_KEYS
    assert world.contract.read_text("utf-8") == SENTINEL


# ---------------------------------------------------------------- a --plan-run start sends no write
def write_approval(path, run_id, code):
    path.parent.mkdir(parents=True, exist_ok=True)
    line = f"approved ap-{run_id}-push-{code}"
    path.write_text(
        "at\tkind\tline\tdigest\tchannel\trelayed_by\tquoted\tby\tconfirmed_with\n"
        f"2027-01-04T10:20:03Z\tpush\t{line}\t{'ab' * 32}\tchat\t\t{line}\tceri\t\n",
        encoding="utf-8",
    )
    return path.read_bytes()


def test_a_plan_run_start_sends_no_write_even_when_an_earlier_run_holds_a_valid_approval(
    tmp_path, capsys, monkeypatch
):
    world = build(tmp_path, capsys, monkeypatch)
    code = state.read_state(world.run_dir)["codes"]["push"]["code"]
    earlier = f"icu-{OWN_KEY}-20261213-0900"
    files = [
        world.state_root / OWN_KEY / "runs" / earlier / "approvals.tsv",
        world.run_dir / "approvals.tsv",
    ]
    held = {p: write_approval(p, p.parent.name, code) for p in files}
    # every verb of a plan-run start after S0, once more, with the approvals in place
    world.settle()
    done = world.finish()
    assert done.code == 5 and done.block["outcome"] == "awaiting-approval"
    assert world.fake.writes() == []
    assert {r["method"] for r in world.fake.requests} == {"GET"}
    assert not [
        r for r in world.fake.requests if r["method"] in ("POST", "PUT", "DELETE")
    ]
    assert {
        p: p.read_bytes() for p in files
    } == held  # an approval file is never read for a write nor changed
    assert contract_of(world.plan_run)["worker_status"] == "partial"
```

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
