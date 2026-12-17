326d0e146ba2fda49b4c46b38a2d05cf6c7ff0f1
Review one task for spec compliance.

Task brief: 
Depends on: Task 11, Task 13, Task 18, Task 19

Add `preview --run <dir>` to `SB/scripts/iterclick.py`, create the class B templates `SB/templates/build/preview.md`, `rollover.md`, `handmade.md`, `close-comment.md` and `parent-close-comment.md`, and write `TD/test_preview.py` and `TD/test_drift.py` (its C-1 part, the read-side cases of DESIGN section 16), from DESIGN sections 10.5, 5.4 (`preview.json`, `changes.json`, `handmade.json`), 7 ("A re-run for the same iteration", "Unknown creates, missing items and `recreate`"), 8 ("What each outcome writes", the comment wording), 9 ("The comment a hand-made action posts") and 6 (S4 row). It renders every item through `lib/texts.py` `render` with the filled `texts.md` and decides per item key, from the mapping state `desired.json` carries: a key not in the mapping is a create row `p-<nn>` of `preview.json` (the exact `body`: `name`, `markdown_description`, `status`, `priority`, `tags`, `due_date`, `assignees`, `custom_fields`, with `requires` naming a parent row); a mapped key whose item the skill made and which is `verified` with the same body is `unchanged`; an item imported as the run's own iteration (origin `imported`, with `sent_sha256` and `recovery_line` null) is `unchanged` unless its issue set or its person differs from the desired one, in which case it is an `update-text` row of `changes.json` (DESIGN 7: its hand-written name and text are not rewritten for their own sake, DV-B5); a mapped key in both whose issue set or person differs is an `update-text` row (a hand-edited description, by the live hash against `live_desc_sha256`, is a finding and never a row, DV-C5); a mapped key whose snapshot state is `missing` or `inaccessible` produces no create row and no change row, keeps its mapping entry and is listed in part 4 with its state (a replacement needs a `recreate` ruling that C-2 builds). It writes the old items' actions and each `close-duplicate` row into `changes.json` (rows `r-<nn>` with `seen`, `new`, `comment` text and SHA-256 and marker, using the new-task token `<link of ["task", ...]>`), the hand-made offers with their full comment into `handmade.json`, and the owner files `preview.md` (parts 0 to 4: premises, creates with the whole rendering, rollover, hand-made, findings including each pending UNVERIFIED read of task 24's table, each unmapped match or ambiguity, and, above a task's rendering, the line about an issue already closed on GitHub), `rollover.md` and `handmade.md`. Each owner file ends with one approval-lines block; because approvals are not built in this version, the block says that nothing can be approved and nothing is written to ClickUp, and lists each present part's 12-hex code with the words "not usable yet", and nothing that changes per generation (generation number, build time) is printed outside it or kept inside a bound machine file, so a rebuild with nothing new is byte-identical. It computes the three digests with `lib/approvals.py` over the bindings of DESIGN 10.1 (push: `preview.json` and `preview.md`; rollover: `changes.json`, `preview.md` and `rollover.md`; hand-made: `handmade.json`, `preview.md` and `handmade.md`; a part with no row has code null) and stores them in `state.json` `codes`. Part 1 states that `reassign` is not offered in this version.

Acceptance criteria:
T20.AC1: `TD/test_preview.py` passes: `preview.json` `body.name` and `body.markdown_description` equal the item's rendering, and `preview.md` part 1 prints the same bytes; a task item whose live twin is mapped and `verified` with the same body is `unchanged` and absent from the rows; an imported item with null hashes and the same issue set and person is `unchanged` (no row, no finding), and with another issue set or person is an `update-text` row; an issue-set change on a skill-made item is an `update-text` row; a hand-edited description gives a finding and no row; closing comments list one line per story with the outcome wording of DESIGN 8, then "Time logged on this task stays here.", then the marker; the parent comment follows its two wordings; a rebuild with unchanged inputs is byte-identical.
T20.AC2: Digest cases follow the bindings: a change to `preview.md` outside its block changes every non-empty digest; a ruling that changes only `rollover.json` and `rollover.md` and the rollover section of `preview.md` changes the rollover digest and the push and hand-made digests only through `preview.md`; a change to `handmade.md` alone changes only the hand-made digest.
T20.AC3: `TD/test_drift.py` (read-side cases): a mapped item read as not found is `missing`, a refused read is `inaccessible`, each keeps its mapping entry and produces neither a create row nor a change row and appears in part 4. The write-time cases (drift at apply) are named in `./artifacts/deviations.md` as C-2 and C-3.
T20.AC4: The codes appear only inside the approval-lines block (the `lib/approvals.py` check), and a part with no row has code null with no line.
T20.AC5: No file written holds the sentinel token or a hand-made task's description.
T20.AC6: Under E0 `uv run pytest TD/test_preview.py TD/test_drift.py TD/test_approvals.py TD/test_item_templates.py -q` and pinned ruff pass.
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
Start sha: 326d0e146ba2fda49b4c46b38a2d05cf6c7ff0f1
Diff against the start snapshot: # diff against the start snapshot 326d0e146ba2fda49b4c46b38a2d05cf6c7ff0f1 (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index 1639c9a34..40160c8a5 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -58,6 +58,7 @@ _HERE = str(Path(__file__).resolve().parent)
 if sys.path[:1] != [_HERE]:
     sys.path.insert(0, _HERE)
 from lib import (  # noqa: E402
+    approvals,
     clickup_api,
     gh_read,
     inputs,
@@ -67,6 +68,7 @@ from lib import (  # noqa: E402
     texts,
 )
 from lib import config as team_config  # noqa: E402
+from lib import preview as previews  # noqa: E402
 
 CONFIG_LIMIT_BYTES = 64 * 1024
 GH_TIMEOUT_SECONDS = 30
@@ -1792,13 +1794,16 @@ def _check_plan(plan, config):
         raise _plan_shape("the issues of the wanted tasks are not the plan's stories")
 
 
-def _build_items(config, plan, iteration, iteration_key):
-    """The desired items: each feature that holds a story (then its tasks, in the plan's order), without a mapping yet."""
+def _item_templates():
     base = state.SKILL_BASE / "templates" / "build"
-    templates = {
+    return {
         k: (base / n).read_text(encoding="utf-8") for k, n in _ITEM_TEMPLATES.items()
     }
-    shown = {
+
+
+def _render_facts(config, plan, iteration, iteration_key):
+    """The ``facts`` argument of ``texts.render``: derive and preview fill the item templates from the same values."""
+    return {
         "team_slug": config["team_slug"],
         "iteration_key": iteration_key,
         "iteration_title": plan["title"],
@@ -1811,6 +1816,12 @@ def _build_items(config, plan, iteration, iteration_key):
         "due_local_time": config["due_local_time"],
         "time_zone": plan["time_zone"],
     }
+
+
+def _build_items(config, plan, iteration, iteration_key):
+    """The desired items: each feature that holds a story (then its tasks, in the plan's order), without a mapping yet."""
+    templates = _item_templates()
+    shown = _render_facts(config, plan, iteration, iteration_key)
     names = {p["id"]: p["name"] for p in plan["people"]}
     order = [p["id"] for p in plan["people"]]
     story_of = {
@@ -2666,6 +2677,211 @@ def _texts(ctx):
     return _texts_prepare(ctx) if ctx.args.prepare else _texts_check(ctx)
 
 
+# --- the preview verb (S4, design 10.5) --------------------------------------------------
+#
+# preview makes no ClickUp request. It reads desired.json, rollover.json, handmade.json, the filled texts.md, the read
+# snapshot the desired items name and the iteration's mapping.json, and writes (each by temporary file and rename):
+#   preview.json  {v, run, list_id, due_ms, unchanged [item key], rows [{action p-nn, item_key, kind, parent_key,
+#                  requires [p-nn], issues, recovery_line, body {name, markdown_description, status, priority, tags,
+#                  due_date, assignees, custom_fields}}]}
+#   changes.json  {v, run, rows [{action r-nn, task_id, item_key, iteration_key, kind (close, comment, close-duplicate or
+#                  update-text), list, seen {status, assignee_ids, name, parent_clickup_id, desc_sha256}, new, comment
+#                  {text, sha256, marker} or null, requires [action ids]}]}
+#   handmade.json derive's file with a ``comment`` {text, sha256, marker} added to each offer {id, action}
+#   preview.md, rollover.md, handmade.md  each ending with its one approval-lines block
+# and puts the three digests in state.json ``codes`` ({kind: {code, digest} or null}). The block says that approvals are
+# not built in this version.
+
+_PREVIEW_TEMPLATES = (
+    "preview.md",
+    "rollover.md",
+    "handmade.md",
+    "close-comment.md",
+    "parent-close-comment.md",
+)
+_OWNER_KINDS = (
+    ("preview.md", ("push", "rollover", "handmade")),
+    ("rollover.md", ("rollover",)),
+    ("handmade.md", ("handmade",)),
+)
+# The ClickUp read rows each verb of increment C-1 uses (design 14). A row still UNVERIFIED in data/api-surface.json is a
+# finding of part 4 of the preview; the list shrinks as C-0's live read records a row.
+C1_READS = (
+    ("intake", "get_user"),
+    ("intake", "get_members"),
+    ("intake", "get_list"),
+    ("import", "get_task"),
+    ("read", "list_tasks"),
+    ("read", "get_task"),
+    ("derive", "get_task"),
+    ("status", "list_tasks"),
+    ("status", "get_task"),
+    ("finish", "list_tasks"),
+)
+
+
+def pending_reads(rows=None):
+    """``[{verb, method, path, row, note}]``: each read of ``C1_READS`` whose row of ``data/api-surface.json`` is UNVERIFIED."""
+    if rows is None:
+        rows = json.loads(
+            (state.SKILL_BASE / "data" / "api-surface.json").read_text(encoding="utf-8")
+        )["rows"]
+    by_id = {r["id"]: r for r in rows}
+    return [
+        {
+            "verb": verb,
+            "method": by_id[row]["method"],
+            "path": by_id[row]["path"],
+            "row": row,
+            "note": by_id[row].get("note", ""),
+        }
+        for verb, row in C1_READS
+        if row in by_id and by_id[row]["status"] == "UNVERIFIED"
+    ]
+
+
+def _previous_info(state_root, facts):
+    """What the preview says of the previous iteration: its key, title and list id (read from its mapping)."""
+    prev = facts.get("previous") or {}
+    info = {
+        "key": prev.get("key"),
+        "from": prev.get("from"),
+        "escalation": prev.get("escalation"),
+        "title": None,
+        "list_id": None,
+    }
+    mapping = (
+        journal._read_mapping(state_root / prev["key"]) if prev.get("key") else None
+    )
+    if mapping:
+        info["title"] = (mapping.get("iteration") or {}).get("title")
+        info["list_id"] = (mapping.get("list") or {}).get("id")
+    return info
+
+
+@register("preview")
+def _preview(ctx):
+    """``preview --run <dir>``: S4. See the block above for what it writes; it never reads or writes ClickUp."""
+    run_dir = ctx.run_dir
+    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
+    facts = _run_file(run_dir, "facts.json")
+    plan = _run_file(run_dir, "inputs/plan-projection.json")
+    desired = _texts_desired(run_dir)
+    rollover_ = _run_file(run_dir, "rollover.json")
+    handmade = _run_file(run_dir, "handmade.json")
+    live = f"live/clickup-{desired['live_generation']}.json"
+    clickup = _run_file(run_dir, live)
+    filled = _read_text(run_dir / _STUB)
+    if filled is None:
+        raise state.StateError(state.STATE_INVALID, "texts.md cannot be read")
+    ctx.inputs += [
+        "config.lock.json",
+        "facts.json",
+        "inputs/plan-projection.json",
+        "desired.json",
+        "rollover.json",
+        "handmade.json",
+        _STUB,
+        live,
+    ]
+    key = desired["iteration"]["key"]
+    blocks = previews.read_blocks(filled, desired)
+    rendered = previews.render_items(
+        desired,
+        blocks,
+        _render_facts(config, plan, desired["iteration"], key),
+        _item_templates(),
+    )
+    base = state.SKILL_BASE / "templates" / "build"
+    state_root = Path(facts.get("state_root") or config["state_root"])
+    own = journal._read_mapping(state_root / key) or {}
+    pending = pending_reads()
+    result = previews.build(
+        {
+            "run": ctx.run_id,
+            "config": config,
+            "plan": plan,
+            "facts": facts,
+            "desired": desired,
+            "rollover": rollover_,
+            "handmade": handmade,
+            "rows": {r["id"]: r for r in clickup["tasks"]},
+            "scope": clickup["scope"],
+            "rendered": rendered,
+            "templates": {
+                n: (base / n).read_text(encoding="utf-8") for n in _PREVIEW_TEMPLATES
+            },
+            "mapped_people": {
+                journal._key_text(i["item_key"]): i.get("person_id")
+                for i in own.get("items", [])
+            },
+            "duplicates": [
+                {"item_key": i["item_key"], "clickup_id": str(d["clickup_id"])}
+                for i in own.get("items", [])
+                for d in i.get("duplicates", [])
+                if d.get("closed_at") is None
+            ],
+            "previous": _previous_info(state_root, facts),
+            "pending": pending,
+        }
+    )
+    machine = {
+        "preview.json": result["preview"],
+        "changes.json": result["changes"],
+        "handmade.json": result["handmade"],
+    }
+    for name, value in machine.items():
+        approvals.check_machine(value)
+        _put_json(run_dir / name, value)
+    for (
+        name,
+        _,
+    ) in _OWNER_KINDS:  # a block with no codes yet: the digests ignore the block
+        _put(run_dir / name, previews.with_codes(result["docs"][name], ""))
+    full = {}
+    for kind, (machine_name, owners) in approvals.BINDS.items():
+        full[kind] = (
+            approvals.digest(
+                kind,
+                ctx.run_id,
+                run_dir / machine_name,
+                {name: run_dir / name for name in owners},
+            )
+            if result["parts"][kind]
+            else None
+        )
+    codes = {kind: (d[:12] if d else None) for kind, d in full.items()}
+    no_push = bool(desired["no_push"])
+    for name, kinds in _OWNER_KINDS:
+        text = previews.with_codes(
+            result["docs"][name], previews.code_lines(kinds, codes, no_push)
+        )
+        approvals.check_codes_only_in_block(text, [c for c in codes.values() if c])
+        _put(run_dir / name, text)
+    current = state.read_state(run_dir)
+    current["codes"] = {
+        kind: ({"code": codes[kind], "digest": full[kind]} if full[kind] else None)
+        for kind in state.CODE_KEYS
+    }
+    state._write_state(run_dir, current)
+    ctx.outputs += [*machine, *(name for name, _ in _OWNER_KINDS)]
+    ctx.inputs.append(
+        "handmade.json"
+    )  # hashed again after this verb rewrote it, so a repeat finds it unchanged
+    counts = result["counts"]
+    return {
+        "items": counts["items"],
+        "creates": counts["creates"],
+        "unchanged": counts["unchanged"],
+        "updates": counts["updates"],
+        "changes": counts["changes"],
+        "handmade": counts["handmade"],
+        "findings": counts["findings"],
+        "no_push": no_push,
+        "pending_reads": len(pending),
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
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py
```
"""The preview of step S4 (design sections 8, 9, 5.4 and 10.5): the create rows, the change rows, the hand-made offers
and the text of the three owner files. Pure: no file, no network, no clock. ``iterclick.py`` reads the run folder and
passes everything in; this module returns values. Standard library and sibling ``lib`` modules only.

``build(p)`` takes one dict ``p`` (every key is read, none is written):

* ``run``: the run id. ``config``: the team file. ``plan``: the plan projection. ``facts``: ``facts.json``.
* ``desired``, ``rollover``, ``handmade``: the three files ``derive`` wrote. ``rows``: ``{ClickUp id: snapshot row}`` of the
  read generation ``desired`` names. ``rendered``: ``{item key as JSON: texts.render answer}``.
* ``templates``: ``{file name: text}`` of the five class B templates of this module. ``mapped_people``: ``{item key as JSON:
  person id}`` of the run's iteration mapping. ``duplicates``: ``[{"item_key", "clickup_id"}]``, the tasks of the run's
  mapping that carry an item's recovery line, were not adopted and are not closed yet.
* ``previous``: ``{"key", "title", "list_id", "from", "escalation"}`` of the previous iteration (``key`` None when there is
  none). ``pending``: ``[{"verb", "method", "path", "row", "note"}]``, each read still UNVERIFIED in ``data/api-surface.json``.
  ``scope``: the list ids the snapshot searched.

It returns ``preview`` (``preview.json``), ``changes`` (``changes.json``), ``handmade`` (``handmade.json`` with the full
comment of each offer), ``docs`` (``preview.md``, ``rollover.md`` and ``handmade.md``, each still holding the marker of its
approval-lines block: ``with_codes`` puts the code lines in), ``parts`` (how many rows each of the three approval kinds
has) and ``counts``. Nothing that changes per generation is in any of them, so a rebuild with nothing new is byte-identical.

Decisions made here and not in the design (each is also a line of ``deviations.md``): a skill-made item is ``unchanged``
unless its issue set, its person or its name differs (design 7 names those three); a feature item of an imported
iteration never compares issues (the receipt holds none for it); the mapped person comes from the iteration's
``mapping.json``; a person change is an ``update-text`` row only, because ``reassign`` is not offered in this version.
"""

import hashlib
import json
import re

from lib import rollover, state, texts

CODE_MARKER = "{{CODE_LINES}}"
_MARKER = re.compile(r"\{\{([A-Z_]+)\}\}")
_TOKEN = re.compile(r"<link of (\[[^\]]*\])>")
TIME_LINE = "Time logged on this task stays here."
RULE_WORDS = {
    1: "you gave a handled ruling",
    2: "you decided it",
    3: "GitHub could not be read, or the repository is not known",
    4: "GitHub shows it moved to another repository",
    5: "closed on GitHub as a duplicate",
    6: "closed on GitHub as completed",
    7: "closed on GitHub as not planned",
    8: "closed on GitHub with no usable reason, so it needs a decided ruling",
    9: "open, in both plans, with the same person",
    10: "open, in both plans, with another person",
    11: "open, only in the new plan",
    12: "open, only in the previous plan",
}
HOW_PHRASES = {
    "duplicate": ("a duplicate of {}", "closed on GitHub as a duplicate"),
    "replaced": ("replaced by {}", "replaced by another issue"),
    "merged-into": ("merged into {}", "merged into another issue"),
    "split-into": ("split into {}", "split into other issues"),
    "moved": ("moved to {}", "moved to another repository"),
}


RELATED = {
    "parent": "it sits under an item of the previous iteration",
    "link": "it links a story of one of the two plans",
    "assignee": "it is open and assigned to a person of the team",
}


def plural(count, one, many=None):
    return f"{count} {one if count == 1 else (many or one + 's')}"


def _sentence(text):
    """A reason as the first words of a sentence."""
    return text[:1].upper() + text[1:]


def _bad(message):
    return state.StateError(state.STATE_INVALID, message)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def one_line(text):
    """A name written by another person, on one line: runs of white space become one space."""
    return " ".join(str(text if text is not None else "").split())


def fill(template, values, later=()):
    """Fill every ``{{NAME}}`` of ``template`` in one pass. The markers must be exactly ``values`` and ``later``.

    A marker named in ``later`` is left as it is (the approval-lines block is filled once the codes are known)."""
    found = set(_MARKER.findall(template))
    if found != set(values) | set(later):
        raise texts.TextError(
            texts.UNEXPECTED,
            f"template markers {sorted(found)} differ from {sorted(set(values) | set(later))}",
        )
    return _MARKER.sub(lambda m: values.get(m.group(1), m.group(0)), template)


def with_codes(text, lines):
    """Put the code lines in the one block of an owner file (the last marker: nothing follows the block)."""
    head, marker, tail = text.rpartition(CODE_MARKER)
    if not marker:
        raise texts.TextError(texts.UNEXPECTED, "an owner file has no code marker")
    return head + lines + tail


# ---------------------------------------------------------------- the texts of the items
def read_blocks(filled, desired):
    """``{item key as JSON: {"what_why", "acceptance"}}`` of a filled ``texts.md`` (its first line ``Status: complete``).

    ``acceptance`` is the lines without their leading ``- `` (empty for a feature item). The filled file must be the stub of
    ``desired`` with each marker replaced: anything else says S3 is not done for these items."""
    done = "Status: complete"
    if not filled.startswith(done):
        raise _bad("texts.md is not complete: run texts --check first")
    items = desired["items"]
    parts = texts._fragments(
        "Status: incomplete" + filled[len(done) :], texts.make_stub(desired)
    )
    if parts is None or len(parts) != 2 * len(items):
        raise _bad("texts.md is not the filled stub of desired.json: run texts again")
    found = {}
    for item, (what, acceptance) in zip(items, zip(parts[::2], parts[1::2])):
        lines = (
            [ln[2:] for ln in acceptance.split("\n")] if item["kind"] == "task" else []
        )
        found[json.dumps(item["key"])] = {"what_why": what, "acceptance": lines}
    return found


def render_items(desired, blocks, shown, templates):
    """``{item key as JSON: render answer}``; the rendered name must be the name ``derive`` recorded."""
    out = {}
    for item in desired["items"]:
        key = json.dumps(item["key"])
        out[key] = texts.render(item, blocks[key], shown, templates[item["kind"]])
        if out[key]["name"] != item["name"]:
            raise _bad(f"the text of {key} renders another name than desired.json")
    return out


def create_body(item, rendered):
    """The exact ClickUp create body of an item, without ``parent`` (the push adds it from the mapping)."""
    fields = item["fields"]
    department = fields["department"]
    return {
        "name": rendered["name"],
        "markdown_description": rendered["markdown_description"],
        "status": fields["status"],
        "priority": fields["priority"],
        "tags": fields["tags"],
        "due_date": fields["due_ms"],
        "assignees": fields["assignees"],
        "custom_fields": [
            {"id": department["field_id"], "value": department["option_id"]}
        ],
    }


# ---------------------------------------------------------------- comments (design 8 and 9)
def _ref_text(ref):
    owner_repo, _, number = ref.rpartition("#")
    return f"{owner_repo} #{number}"


def _how_text(row):
    with_dest, without = HOW_PHRASES[row["how"]]
    return with_dest.format(row["destination"]) if row["destination"] else without


def story_line(row, iteration, names, approver):
    """The line of one story in an old item's comment (design 8, "What each outcome writes"), or None for a story with
    no line (``newly-planned``, ``unclear``, ``unknown``)."""
    word, ref = row["word"], row.get("ref")
    if not ref:
        return None
    head = _ref_text(ref)
    if word == "done":
        return f"{head}: done (closed on GitHub)."
    if word == "cancelled":
        by = (
            f"decided by {approver}"
            if row["rule"] == 2
            else "closed on GitHub as not planned"
        )
        return f"{head}: cancelled ({by})."
    if word == "rolled-over-unchanged":
        return f"{head}: continues in {iteration} on {row['link']}."
    if word == "rolled-over-reassigned":
        who = names.get(row["plan_person"]) or row["plan_person"]
        return f"{head}: continues in {iteration} with {who} on {row['link']}."
    if word == "dropped":
        return f"{head}: still open on GitHub and not planned for {iteration}."
    if word == "handled-elsewhere":
        return f"{head}: {_how_text(row)}."
    return None


def _join(parts):
    parts = list(parts)
    if len(parts) < 2:
        return "".join(parts)
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def comment(templates, lines, kind, task_id, iteration_key):
    """``{"text", "sha256", "marker"}`` of a comment built from ``templates["close-comment.md"]``."""
    marker = f"Sync record: {iteration_key} {kind} {task_id}"
    text = fill(
        templates["close-comment.md"],
        {"STORY_LINES": "\n".join(lines), "MARKER": marker},
    ).removesuffix("\n")
    return {"text": text, "sha256": sha(text), "marker": marker}


def parent_comment(templates, iteration, count, new_iteration, links, task_id, key):
    marker = f"Sync record: {key} close {task_id}"
    closed = f"{count} task is closed" if count == 1 else f"{count} tasks are closed"
    continues = (
        f"open work continues in {new_iteration} on {_join(links)}."
        if links
        else f"none of its work continues in {new_iteration}."
    )
    text = fill(
        templates["parent-close-comment.md"],
        {
            "ITERATION": iteration,
            "TASKS_CLOSED": closed,
            "CONTINUES": continues,
            "MARKER": marker,
        },
    ).removesuffix("\n")
    return {"text": text, "sha256": sha(text), "marker": marker}


# ---------------------------------------------------------------- the build
class _World:
    """What the writers below share: the lookups of one preview."""

    def __init__(self, p):
        self.p = p
        self.plan, self.config, self.desired = p["plan"], p["config"], p["desired"]
        self.names = {x["id"]: x["name"] for x in self.plan["people"]}
        self.by_user = {
            e["clickup_user_id"]: self.names.get(pid, pid)
            for pid, e in self.config["people"].items()
        }
        self.items = self.desired["items"]
        self.by_key = {json.dumps(i["key"]): i for i in self.items}
        self.stories = {r["key"]: r for r in p["rollover"]["stories"]}
        self.old = {r["clickup_id"]: r for r in p["rollover"]["items"]}
        self.task_key = {
            t["id"]: ["task", t["feature"], t["person"]] for t in self.plan["tasks"]
        }
        self.rows = p["rows"]
        self.approver = self.names.get(self.config["approver"], self.config["approver"])
        self.writer = self.names.get(self.config["writer"], self.config["writer"])
        self.iteration = self.plan["title"]
        self.prev_title = (p["previous"].get("title")) or self.iteration
        self.creates = {}  # item key as JSON -> action id of its create row

    def person(self, uid):
        return self.by_user.get(uid, f"ClickUp user {uid}")

    def link(self, name, url):
        return f"{one_line(name)} ({url})" if url else one_line(name)

    def show(self, text):
        """The text of a comment as the owner reads it: a link token becomes the task's url, or says it comes later."""

        def put(match):
            key = match.group(1)
            item = self.by_key.get(key)
            mapped = (item or {}).get("mapping") or {}
            if mapped.get("url") and mapped.get("state") == "verified":
                return mapped["url"]
            if item is None:
                return "the new task (link added when the task exists)"
            if item["kind"] == "task":
                return f"{item['person']}'s new task for {item['feature']} (link added when the task exists)"
            return (
                f"the new item for {item['feature']} (link added when the task exists)"
            )

        return _TOKEN.sub(put, text)

    def requires(self, text):
        """The create rows a comment's link tokens name."""
        found = []
        for key in _TOKEN.findall(text):
            row = self.creates.get(key)
            if row and row not in found:
                found.append(row)
        return found


def _seen(row):
    return {
        "status": row["status"],
        "assignee_ids": row["assignee_ids"],
        "name": row["name"],
        "parent_clickup_id": row["parent"],
        "desc_sha256": row["description_sha256"],
    }


def _decide(world, item):
    """``(kind, detail)`` of one desired item: ``create``, ``unchanged``, ``update``, ``edited``, ``gone``, ``unsettled``,
    or ``off`` (a create or an update that the team file switches off)."""
    kind, detail = _classify(world, item)
    if kind in ("create", "update") and not item["planned"]:
        return "off", kind
    return kind, detail


def _classify(world, item):
    mapping = item["mapping"]
    if mapping is None:
        return "create", None
    if mapping["state"] in ("missing", "inaccessible"):
        return "gone", mapping["state"]
    row = world.rows.get(str(mapping["clickup_id"])) if mapping["clickup_id"] else None
    if (
        mapping["state"] != "verified"
        or row is None
        or row["read"] not in ("listed", "direct")
    ):
        return "unsettled", mapping["state"] if mapping[
            "state"
        ] != "verified" else "not read"
    person = world.p["mapped_people"].get(json.dumps(item["key"]))
    skill = mapping["origin"] == "skill"
    why = []
    if item["kind"] == "task" or skill:
        added = sorted(set(item["issues"]) - set(mapping["issues"]))
        removed = sorted(set(mapping["issues"]) - set(item["issues"]))
        if added or removed:
            why.append(
                "its issues changed"
                + (f" (added {', '.join(added)})" if added else "")
                + (f" (removed {', '.join(removed)})" if removed else "")
            )
    if person != item["person_id"]:
        was = world.names.get(person, person or "nobody")
        why.append(f"its person changed from {was} to {item['person'] or 'nobody'}")
    if skill and mapping["name"] != item["name"]:
        why.append("its name changed")
    if not why:
        return "unchanged", None
    live, held = row["description_sha256"], mapping["live_desc_sha256"]
    if held is not None and live != held:
        return "edited", "; ".join(why)
    return "update", "; ".join(why)


def build(p):
    world = _World(p)
    config, desired, rollover_ = world.config, world.desired, p["rollover"]
    templates, rendered, run = p["templates"], p["rendered"], p["run"]
    own_key = desired["iteration"]["key"]
    prev = p["previous"]
    no_push = bool(desired["no_push"])

    # ---- the decision per item, and the create rows
    kinds = {}
    for item in world.items:
        kinds[json.dumps(item["key"])] = _decide(world, item)
    create_rows, unchanged = [], []
    for item in world.items:
        key = json.dumps(item["key"])
        kind, _ = kinds[key]
        if kind == "create":
            world.creates[key] = f"p-{len(create_rows) + 1:02d}"
            create_rows.append(item)
        elif kind == "unchanged":
            unchanged.append(item["key"])
    preview_rows = []
    for item in create_rows:
        key = json.dumps(item["key"])
        parent = json.dumps(item["parent_key"]) if item["parent_key"] else None
        preview_rows.append(
            {
                "action": world.creates[key],
                "item_key": item["key"],
                "kind": item["kind"],
                "parent_key": item["parent_key"],
                "requires": [world.creates[parent]] if parent in world.creates else [],
                "issues": item["issues"],
                "recovery_line": item["fixed"]["recovery_line"],
                "body": create_body(item, rendered[key]),
            }
        )
    preview = {
        "v": 1,
        "run": run,
        "list_id": config["list_id"],
        "due_ms": desired["due_ms"],
        "unchanged": unchanged,
        "rows": preview_rows,
    }

    # ---- the change rows, in the order the rollover step works: updates, old tasks, tasks made twice, parents
    draft = []
    for item in world.items:
        key = json.dumps(item["key"])
        kind, why = kinds[key]
        if kind != "update":
            continue
        live = world.rows[str(item["mapping"]["clickup_id"])]
        draft.append(
            {
                "task_id": str(item["mapping"]["clickup_id"]),
                "item_key": item["key"],
                "iteration_key": own_key,
                "kind": "update-text",
                "list": live["list"],
                "seen": _seen(live),
                "new": {
                    "name": rendered[key]["name"],
                    "markdown_description": rendered[key]["markdown_description"],
                },
                "comment": None,
                "_text": "",
                "_why": why,
                "_added": set(item["issues"]) - set(item["mapping"]["issues"]),
                "_removed": set(item["mapping"]["issues"]) - set(item["issues"]),
            }
        )
    old_plain = [
        r for r in rollover_["items"] if r["kind"] not in rollover.PARENT_KINDS
    ]
    old_parents = [r for r in rollover_["items"] if r["kind"] in rollover.PARENT_KINDS]
    iteration = world.iteration

    def old_row(row, text_lines, kind):
        live = world.rows[str(row["clickup_id"])]
        built = comment(templates, text_lines, kind, row["clickup_id"], own_key)
        return live, built

    for row in old_plain:
        if row["action"] not in ("close", "comment"):
            continue
        lines = [
            ln
            for k in row["lines"]
            if (
                ln := story_line(
                    world.stories[k], iteration, world.names, world.approver
                )
            )
        ]
        live, built = old_row(row, lines, row["action"])
        draft.append(
            {
                "task_id": str(row["clickup_id"]),
                "item_key": row["item_key"],
                "iteration_key": prev["key"],
                "kind": row["action"],
                "list": live["list"],
                "seen": _seen(live),
                "new": {"status": config["status_closed"]}
                if row["action"] == "close"
                else {},
                "comment": built,
                "_text": built["text"],
                "_old": str(row["clickup_id"]),
            }
        )
    for dup in p["duplicates"]:
        live = world.rows.get(str(dup["clickup_id"]))
        if live is None or live["read"] not in ("listed", "direct"):
            continue
        token = f"<link of {json.dumps(dup['item_key'])}>"
        built = comment(
            templates,
            [f"This task was made twice; the work is tracked on {token}."],
            "close",
            dup["clickup_id"],
            own_key,
        )
        draft.append(
            {
                "task_id": str(dup["clickup_id"]),
                "item_key": dup["item_key"],
                "iteration_key": own_key,
                "kind": "close-duplicate",
                "list": live["list"],
                "seen": _seen(live),
                "new": {"status": config["status_closed"]},
                "comment": built,
                "_text": built["text"],
            }
        )
    for row in old_parents:
        if row["action"] not in ("close", "comment"):
            continue
        cid = str(row["clickup_id"])
        children = [
            r
            for r in world.rows.values()
            if r.get("parent") == cid and r["read"] in ("listed", "direct")
        ]
        child_ids = {c["id"] for c in children}
        links = []
        for story in rollover_["stories"]:
            if (
                str(story["old_item"]) in child_ids
                and story["link"]
                and story["link"] not in links
            ):
                links.append(story["link"])
        live = world.rows[cid]
        built = parent_comment(
            templates, world.prev_title, len(children), iteration, links, cid, own_key
        )
        draft.append(
            {
                "task_id": cid,
                "item_key": row["item_key"],
                "iteration_key": prev["key"],
                "kind": row["action"],
                "list": live["list"],
                "seen": _seen(live),
                "new": {"status": config["status_closed"]}
                if row["action"] == "close"
                else {},
                "comment": built,
                "_text": built["text"],
                "_old": cid,
                "_children": child_ids,
            }
        )
    for number, row in enumerate(draft, 1):
        row["action"] = f"r-{number:02d}"
    by_old = {r["_old"]: r["action"] for r in draft if "_old" in r}
    for row in draft:
        need = world.requires(row["_text"])
        if row["kind"] == "update-text":
            for other in draft:
                if (
                    other is not row
                    and other["kind"] == "update-text"
                    and row["_added"] & other["_removed"]
                ):
                    need.append(other["action"])
        need += sorted(by_old[c] for c in row.get("_children", ()) if c in by_old)
        row["requires"] = need
    changes_rows = [
        {k: v for k, v in row.items() if not k.startswith("_")} for row in draft
    ]
    changes = {"v": 1, "run": run, "rows": changes_rows}

    # ---- the hand-made offers, each with its full comment
    handmade, offers = _handmade(world, templates, own_key)

    parts = {
        "push": 0 if no_push else len(preview_rows),
        "rollover": len(changes_rows),
        "handmade": offers,
    }
    context = {
        "world": world,
        "kinds": kinds,
        "create_rows": create_rows,
        "preview_rows": preview_rows,
        "draft": draft,
        "handmade": handmade,
        "no_push": no_push,
    }
    docs = {
        "preview.md": _preview_md(p, context, templates),
        "rollover.md": _rollover_md(p, context, templates),
        "handmade.md": _handmade_md(p, context, templates),
    }
    counts = {
        "items": len(world.items),
        "creates": len(preview_rows),
        "unchanged": len(unchanged),
        "updates": sum(1 for r in draft if r["kind"] == "update-text"),
        "changes": len(changes_rows),
        "handmade": offers,
        "findings": context["findings"],
    }
    return {
        "preview": preview,
        "changes": changes,
        "handmade": handmade,
        "docs": docs,
        "parts": parts,
        "counts": counts,
    }


# ---------------------------------------------------------------- hand-made tasks (design 9)
def _handmade(world, templates, own_key):
    """``handmade.json`` with a comment on every offer; the count of offers. The description never appears."""
    given = world.p["handmade"]
    iteration, name = world.iteration, world.approver
    prev_title = world.prev_title
    rows, offers = [], 0
    for row in given["handmade"]:
        new = dict(row)
        if row.get("offers"):
            made = []
            for offer in row["offers"]:
                lines = [
                    ln
                    for ref in row["issues"]
                    if (story := world.stories.get(ref))
                    and (ln := story_line(story, iteration, world.names, name))
                ]
                if not lines:
                    lines = [
                        f"This task is closed as part of the review of {prev_title}, approved by {name}."
                        if offer["action"] == "close"
                        else f"This task was reviewed with {prev_title}; nothing was changed on it."
                    ]
                made.append(
                    {
                        "id": offer["id"],
                        "action": offer["action"],
                        "comment": comment(
                            templates, lines, offer["action"], row["task_id"], own_key
                        ),
                    }
                )
            new["offers"] = made
            offers += len(made)
        rows.append(new)
    return {**given, "handmade": rows}, offers


# ---------------------------------------------------------------- the owner files
def _premises(world, p):
    desired, facts, config = world.desired, p["facts"], world.config
    listing = facts.get("list") or {}
    shown = {
        "end": desired["iteration"]["end"],
        "due_local_time": config["due_local_time"],
        "time_zone": world.plan["time_zone"],
    }
    prev = p["previous"]
    if prev.get("list_id") is None:
        same = "The previous iteration's list is not known, so the two lists are not compared."
    elif prev["list_id"] == config["list_id"]:
        same = "This list is the same list as the previous iteration's."
    else:
        same = f"This list is not the previous iteration's list (that was list {prev['list_id']})."
    lists = ", ".join(desired_scope(p))
    return "\n".join(
        [
            f"- Target list: {one_line(listing.get('name') or 'name not returned')} (list id {config['list_id']}, folder id {config['folder_id']}).",
            f"- {same}",
            f"- Iteration: {one_line(world.iteration)}, {desired['iteration']['start']} to {desired['iteration']['end']}. Every item is due {texts._due_words(shown)}.",
            f"- The skill keeps its records in the state folder {facts.get('state_root') or config['state_root']}.",
            f"- This run sees only the tasks that the ClickUp user {one_line(world.writer)} can see, in the lists {lists}; a private task, or one in another list, is in no check. It assumes that no automation on these lists changes tasks when this run closes or changes one.",
            '- Every item ends with one line that starts "Sync reference". The skill uses it to find an item again if a create is cut short. Do not edit or delete it.',
        ]
    )


def desired_scope(p):
    return [str(i) for i in p["scope"]]


def _closed_note(world, item, closed):
    """The line above a task's rendering when one of its issues is already closed on GitHub (design 8)."""
    done = [c["story"] for c in closed if world.task_key.get(c["task"]) == item["key"]]
    if not done:
        return None
    return (
        f"Already closed on GitHub: {', '.join(done)}. The plan lists an issue that is already closed on GitHub; "
        "refresh the planning run before you approve the push."
    )


def _item_line(item):
    return f"{one_line(item['name'])}"


def _creates_part(p, c):
    world, closed = c["world"], c["world"].p["rollover"]["closed_planned"]
    rows = c["preview_rows"]
    features = sum(1 for r in rows if r["kind"] == "feature")
    kept_count = sum(1 for k, _ in c["kinds"].values() if k == "unchanged")
    out = [
        f"{plural(len(rows), 'item')} to create ({plural(features, 'feature item')} and {plural(len(rows) - features, 'task item')}); "
        f"{kept_count} already in ClickUp and left as {'it is' if kept_count == 1 else 'they are'}.",
        "Reassign is not offered in this version: an existing task keeps its assignees.",
    ]
    if closed:
        many = len(closed) != 1
        out.append(
            f"{plural(len(closed), 'planned issue')} {'are' if many else 'is'} already closed on GitHub. "
            f"The plan is stale for {'them' if many else 'it'}: refresh the planning run "
            "(/sc:iteration-plan --resume <plan run id> --refresh) before you approve the push. Until the rollover is applied, "
            "a carried story may be linked from both its old open item and its new task."
        )
    if c["no_push"]:
        out.append(
            "No push line is offered while a finding in part 4 is open, so nothing below can be sent yet."
        )
    for row in rows:
        item = world.by_key[json.dumps(row["item_key"])]
        text = world.p["rendered"][json.dumps(row["item_key"])]["text"]
        under = f", under row {row['requires'][0]}" if row["requires"] else ""
        out.append(f"\nRow {row['action']}: create a {item['kind']} item{under}.")
        note = _closed_note(world, item, closed)
        if note:
            out.append(note)
        out.append("\n" + text.rstrip("\n"))
    kept = [
        i for i in world.items if c["kinds"][json.dumps(i["key"])][0] == "unchanged"
    ]
    if kept:
        out.append("\nAlready in ClickUp and unchanged:")
        out += [
            f"- {world.link(i['name'], (i['mapping'] or {}).get('url'))}" for i in kept
        ]
    return "\n".join(out)


def _rollover_part(p, c):
    world, draft = c["world"], c["draft"]
    rollover_ = p["rollover"]
    counts = rollover_["counts"]
    said = ", ".join(f"{k} {counts[k]}" for k in sorted(counts)) or "none"
    previous = p["previous"]["key"]
    tally = {}
    for r in draft:
        tally[r["kind"]] = tally.get(r["kind"], 0) + 1
    left = [
        r for r in rollover_["items"] if r["action"] in ("leave", "already-correct")
    ]
    out = [
        f"Previous iteration: {previous or 'none'}. Stories reviewed: {len(rollover_['stories'])} ({said}).",
        f"Old items: {len(rollover_['items'])}; changes planned: "
        + (", ".join(f"{n} {k}" for k, n in sorted(tally.items())) or "none")
        + f"; left as they are: {len(left)}.",
        "Each old item's action and full comment is in rollover.md.",
    ]
    for r in draft:
        out.append(
            f"- {r['action']} {r['kind']}: {world.link(_name_of(world, r), _url_of(world, r))}"
        )
    return "\n".join(out)


def _name_of(world, row):
    live = world.rows.get(row["task_id"]) or {}
    return live.get("name") or row["task_id"]


def _url_of(world, row):
    return (world.rows.get(row["task_id"]) or {}).get("url")


def _handmade_part(p, c):
    world = c["world"]
    related = [r for r in c["handmade"]["handmade"] if r["related"]]
    others = c["handmade"]["others"]
    out = [
        f"{plural(len(related), 'hand-made task')} {'relates' if len(related) == 1 else 'relate'} to this iteration; "
        f"{len(others)} other{'' if len(others) == 1 else 's'} {'is' if len(others) == 1 else 'are'} left alone. "
        "The full list is in handmade.md."
    ]
    for r in related:
        ids = ", ".join(f"{o['id']} {o['action']}" for o in r["offers"])
        out.append(
            f"- {world.link(r['name'], r['url'])}: {RELATED[r['related']]}. Offered: {ids}."
        )
    return "\n".join(out)


def _findings(p, c):
    """The lines of part 4 and their count. ``Pending`` reads are listed after the count."""
    world, desired = c["world"], p["desired"]
    lines = []
    prev = p["previous"]
    if prev.get("from") == "not-named":
        lines.append(f"- {prev.get('escalation')}")
    for f in desired["findings"]:
        key = json.dumps(f["item_key"])
        name = _item_line(world.by_key[key]) if key in world.by_key else key
        if f.get("code") == "E-CLK-AMBIGUOUS":
            tasks = "; ".join(world.link(t["name"], t["url"]) for t in f["tasks"])
            lines.append(
                f"- Two or more tasks carry the recovery line of {name}: {tasks}. A ruling `adopt {key} <task id>` would keep one; rulings are not built in this version."
            )
        elif f.get("code") == "E-CLK-UNMAPPED-MATCH":
            t = f["task"]
            lines.append(
                f"- A task looks like {name} and no record names it: {world.link(t['name'], t['url'])} (found by {f['found_by']}). "
                f"Add the receipt that made it to receipt_imports in the team file, or give the ruling `adopt {key} {t['clickup_id']}`."
            )
        else:
            lines.append(
                f"- The ruling for {name} names task {f['clickup_id']}, which is not in the listing."
            )
    lost = {
        json.dumps(r["item_key"])
        for r in desired["reconcile"]
        if r["outcome"] == "unknown"
    }
    named = {json.dumps(f["item_key"]) for f in desired["findings"]}
    for item in world.items:
        key = json.dumps(item["key"])
        kind, detail = c["kinds"][key]
        mapped = item["mapping"] or {}
        where = world.link(item["name"], mapped.get("url"))
        if key in lost or key in named:  # said once, with its own finding
            continue
        if kind == "gone":
            how = "not found" if detail == "missing" else "refused"
            lines.append(
                f"- {where} (ClickUp id {mapped.get('clickup_id')}): its read answered {how}. The skill keeps its record and creates nothing in its place; "
                "a replacement needs a recreate ruling, which is not built in this version."
            )
        elif kind == "unsettled":
            lines.append(
                f"- {where}: its record says {detail}, so it is neither created nor changed here."
            )
        elif kind == "edited":
            lines.append(
                f"- {where}: {detail}, but its text was edited by hand; the text is left as it is and no change is planned."
            )
        elif kind == "off":
            lines.append(
                f"- {one_line(item['name'])}: not planned, because its kind of write is switched off in the team file."
            )
    for r in desired["reconcile"]:
        if r["outcome"] == "unknown":
            s = r["search"]
            key = json.dumps(r["item_key"])
            name = _item_line(world.by_key[key]) if key in world.by_key else key
            lines.append(
                f"- {name}: a create was sent and no answer was seen. The search of lists {', '.join(str(i) for i in s['scope'])} found "
                f"{s['matches']} tasks with its recovery line and {s['candidates']} with the same name and parent. It is not created again; "
                "a recreate ruling would be needed, and rulings are not built in this version."
            )
    unresolved = p["rollover"]["unresolved"]
    if unresolved:
        lines.append(
            f"- {len(unresolved)} stories cannot be settled yet (unclear or unknown); their old items are left open. They are listed in rollover.md."
        )
    for w in p["rollover"].get("warnings") or []:
        lines.append(f"- {one_line(w)}")
    for d in p["duplicates"]:
        live = world.rows.get(str(d["clickup_id"]))
        if live is None or live["read"] not in ("listed", "direct"):
            lines.append(
                f"- Task {d['clickup_id']}, made twice, is not in the listing, so no close is planned for it."
            )
    return lines


def _pending(p):
    return [
        f"- Not yet checked against live ClickUp: the {x['verb']} step reads {x['method']} {x['path']} ({x['row']}). {x['note']}"
        for x in p["pending"]
    ]


def _findings_part(p, c):
    lines = c["finding_lines"]
    out = lines or ["No findings."]
    pending = _pending(p)
    if pending:
        out += [
            "",
            "Facts still unverified (the live read probe has not been run):",
        ] + pending
    return "\n".join(out)


def _preview_md(p, c, templates):
    world = c["world"]
    c["finding_lines"] = _findings(p, c)
    c["findings"] = len(c["finding_lines"])
    return fill(
        templates["preview.md"],
        {
            "ITERATION": one_line(world.iteration),
            "RUN": p["run"],
            "PREMISES": _premises(world, p),
            "CREATES": _creates_part(p, c),
            "ROLLOVER": _rollover_part(p, c),
            "HANDMADE": _handmade_part(p, c),
            "FINDINGS": _findings_part(p, c),
        },
        later=("CODE_LINES",),
    )


def _story_lines(world, p):
    out = []
    for row in p["rollover"]["stories"]:
        ref = row["ref"]
        head = (
            _ref_text(ref)
            if ref
            else f"Issue number {row['number']} (no repository known)"
        )
        old = world.old.get(row["old_item"])
        old_text = world.link(old["name"], old["url"]) if old else "no old item"
        task = world.task_key.get(row["new_task"])
        new_item = world.by_key.get(json.dumps(task)) if task else None
        new_text = (
            f"{new_item['person']}'s task in {new_item['feature']}"
            if new_item
            else "none"
        )
        line = f"- {head}: {row['word']} (rule {row['rule']}: {RULE_WORDS[row['rule']]}). Old item: {old_text}. New task: {new_text}."
        if row["note"]:
            line += f" Note: {row['note']}."
        if row["unresolved"]:
            line += " Its old item is left open until this is settled."
        out.append(line)
    return "\n".join(out) or "No stories."


def _indent(text):
    return "\n".join(f"    {ln}" if ln else "" for ln in text.split("\n"))


def _old_items(world, c, p):
    out = []
    changed = {r.get("_old"): r for r in c["draft"] if r.get("_old")}
    for row in p["rollover"]["items"]:
        head = world.link(row["name"], row["url"])
        made = changed.get(str(row["clickup_id"]))
        if made:
            out.append(
                f"- {made['action']} {made['kind']}: {head}. {_sentence(row['reason'])}."
            )
            out.append("  The comment it would get:")
            out.append(_indent(world.show(made["comment"]["text"])))
            if made["new"]:
                out.append(f"  Then its status becomes {made['new']['status']}.")
        elif row["action"] == "already-correct":
            out.append(f"- {head}: nothing to do. {_sentence(row['reason'])}.")
        else:
            out.append(f"- {head}: left as it is. {_sentence(row['reason'])}.")
    return "\n".join(out) or "No old items."


def _changes(world, c):
    out = []
    for r in c["draft"]:
        if r["kind"] != "update-text":
            continue
        item = world.by_key[json.dumps(r["item_key"])]
        out.append(
            f"- {r['action']} update-text: {world.link(item['name'], (item['mapping'] or {}).get('url'))}. Why: {r['_why']}. "
            "The assignee is not changed in this version."
        )
        out.append(f"  New name: {r['new']['name']}")
        out.append("  New text:")
        out.append(_indent(r["new"]["markdown_description"]))
    return "\n".join(out) or "No change to an item of this iteration."


def _twice(world, c):
    out = []
    for r in c["draft"]:
        if r["kind"] != "close-duplicate":
            continue
        out.append(
            f"- {r['action']} close-duplicate: {world.link(_name_of(world, r), _url_of(world, r))}. The comment it would get:"
        )
        out.append(_indent(world.show(r["comment"]["text"])))
        out.append(
            f"  Then its status becomes {r['new']['status']}. It is never deleted."
        )
    return "\n".join(out) or "No task was made twice."


def _rollover_md(p, c, templates):
    world = c["world"]
    return fill(
        templates["rollover.md"],
        {
            "ITERATION": one_line(world.iteration),
            "RUN": p["run"],
            "STORIES": _story_lines(world, p),
            "OLD_ITEMS": _old_items(world, c, p),
            "CHANGES": _changes(world, c),
            "DUPLICATES": _twice(world, c),
        },
        later=("CODE_LINES",),
    )


def _handmade_md(p, c, templates):
    world = c["world"]
    given = c["handmade"]
    listing = {i: r for i, r in p["rows"].items() if r["read"] in ("listed", "direct")}
    related = []
    for row in given["handmade"]:
        if not row["related"]:
            continue
        parent = listing.get(row["parent_clickup_id"] or "")
        under = (
            world.link(parent["name"], parent["url"])
            if parent
            else "no parent in the listing"
        )
        who = ", ".join(world.person(n) for n in row["assignee_ids"]) or "nobody"
        made = (
            world.person(row["creator_id"])
            if row["creator_id"] is not None
            else "not known"
        )
        related.append(f"- {world.link(row['name'], row['url'])}")
        related.append(
            f"  Under: {under}. Status: {row['status']}. Assigned to: {who}. Made by: {made}. Related because {RELATED[row['related']]}."
        )
        if row["issues"]:
            said = "; ".join(
                f"{_ref_text(r)}: {world.stories[r]['word']}"
                if r in world.stories
                else _ref_text(r)
                for r in row["issues"]
            )
            related.append(f"  Stories it links: {said}.")
        related.append(f"  {_suggest(row)}")
        for offer in row["offers"]:
            related.append(
                f"  {offer['id']} {offer['action']}: the comment it would post:"
            )
            related.append(_indent(world.show(offer["comment"]["text"])))
    others = [f"- {world.link(o['name'], o['url'])}" for o in given["others"]]
    lists = ", ".join(desired_scope(p))
    return fill(
        templates["handmade.md"],
        {
            "WRITER": one_line(world.writer),
            "RUN": p["run"],
            "LISTS": lists,
            "RELATED": "\n".join(related)
            or "No hand-made task relates to this iteration.",
            "OTHERS": "\n".join(others) or "None.",
        },
        later=("CODE_LINES",),
    )


def _suggest(row):
    if row["related"] == "parent":
        return "It sits under an item of the previous iteration; leaving it open keeps that item open."
    if row["related"] == "link":
        return "It links a story that is now settled or planned elsewhere; closing it would avoid two places for one piece of work."
    return "It is open and assigned to a person of the team; whether to close it is your call."


# ---------------------------------------------------------------- the approval-lines block (this version)
LABELS = (("push", "push"), ("rollover", "rollover"), ("handmade", "hand-made"))


def code_lines(kinds, codes, no_push):
    """The lines of the block: each present part's code with the words "not usable yet", the others with none."""
    out = []
    for kind, label in LABELS:
        if kind not in kinds:
            continue
        if codes.get(kind):
            out.append(f"{label}: {codes[kind]} (not usable yet)")
        elif kind == "push" and no_push:
            out.append(f"{label}: no code, because a finding in part 4 is open")
        else:
            out.append(f"{label}: nothing to approve")
    return "\n".join(out)
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/close-comment.md
```
{{STORY_LINES}}
Time logged on this task stays here.
{{MARKER}}
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/handmade.md
```
# Hand-made tasks visible to {{WRITER}}

Run {{RUN}}. These are tasks in the lists {{LISTS}} that this skill did not make. A hand-made task is only ever commented on or closed, and only when you name the action. Its description is never copied into any file. Nothing in this version writes to ClickUp.

## Tasks related to this iteration

{{RELATED}}

## Other tasks in these lists, left alone

{{OTHERS}}

<!-- approval-lines -->
Approvals are not built in this version, so nothing here can be approved and nothing is written to ClickUp.
This is the code a later version would ask you to send back for this file. It is not usable yet.
{{CODE_LINES}}
<!-- /approval-lines -->
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/parent-close-comment.md
```
{{ITERATION}} ended; its {{TASKS_CLOSED}}; {{CONTINUES}}
{{MARKER}}
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/preview.md
```
# Preview for {{ITERATION}}

Run {{RUN}}. Read this file, then decide. Nothing in this version writes to ClickUp: this preview is a report only.

## Part 0: What this run assumes

{{PREMISES}}

## Part 1: Items to create

{{CREATES}}

## Part 2: The rollover and changes to existing items

{{ROLLOVER}}

## Part 3: Hand-made tasks

{{HANDMADE}}

## Part 4: Findings

{{FINDINGS}}

<!-- approval-lines -->
Approvals are not built in this version, so nothing here can be approved and nothing is written to ClickUp.
These are the codes a later version would ask you to send back. They are not usable yet.
{{CODE_LINES}}
<!-- /approval-lines -->
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/rollover.md
```
# Rollover review for {{ITERATION}}

Run {{RUN}}. One line for each story of the previous and the new plan, one for each old item, then each change to an item that already exists. Nothing in this version writes to ClickUp.

## Stories

{{STORIES}}

## Old items

{{OLD_ITEMS}}

## Changes to items of this iteration

{{CHANGES}}

## Tasks made twice

{{DUPLICATES}}

<!-- approval-lines -->
Approvals are not built in this version, so nothing here can be approved and nothing is written to ClickUp.
This is the code a later version would ask you to send back for this file. It is not usable yet.
{{CODE_LINES}}
<!-- /approval-lines -->
```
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
## FILE tests/skills/iteration_clickup/preview_kit.py
```
"""A run folder at the end of step S3, for the tests of ``preview`` and of the verbs after it. Not a test module.

``make`` builds a made-up planning run (the small plan of ``SPEC``: two feature items and three task items), the run
folder ``intake`` would leave, a read snapshot (``live/*-1.json``, in the layout the ``read`` verb writes) and a runner on a
fake ClickUp. ``Kit.derive`` runs the ``derive`` verb, ``Kit.fill`` writes a filled ``texts.md`` the way a text worker
would (its first line ``Status: complete``), ``Kit.preview`` runs ``preview``. ``mapped`` puts a mapped item in the run's
iteration journal (a skill-made item made by a push, or an imported one). Every id, name and url is made up.
"""

import json
from types import SimpleNamespace

from . import planrun
from .fake_clickup import FakeClickUp
from .journal_kit import RUN, ev, intent, write_journal
from .loader import load_lib
from .runs import EARLIER_KEY, OWN_KEY, TEAM, WEB, make_import_run
from .verbs import VerbRunner, iterclick

inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")
texts = load_lib("texts")

TOKEN = "sentinel-made-up-token"
DESC = "SENTINEL-DESCRIPTION-TEXT of a made-up task"
WORKSPACE, TARGET = "9000101", "9000103"
DUE = 1_797_760_800_000
LISTING = ("GET", "/team/{workspace_id}/task")
SPEC = {
    "people": [
        {"id": "ceri", "name": "Ceri", "role": "approver"},
        {"id": "rhea", "name": "Rhea", "role": "member"},
        {"id": "wren", "name": "Wren", "role": "member"},
    ],
    "features": [
        {"id": "alpha", "name": "Alpha work"},
        {"id": "beta", "name": "Beta work"},
    ],
    "tasks": [
        {
            "id": "alpha-ceri",
            "feature": "alpha",
            "person": "ceri",
            "stories": ["[BUG]: first story", "second story"],
        },
        {
            "id": "alpha-rhea",
            "feature": "alpha",
            "person": "rhea",
            "stories": ["third story"],
        },
        {
            "id": "beta-wren",
            "feature": "beta",
            "person": "wren",
            "stories": ["[Feature] fourth story"],
        },
    ],
}
ALPHA, BETA = ["feature", "alpha"], ["feature", "beta"]
CERI = ["task", "alpha", "ceri"]
RHEA = ["task", "alpha", "rhea"]
WREN = ["task", "beta", "wren"]
FEATURE_TEXT = (
    "This feature groups one part of the planned work. "
    "It matters because the team needs one place to see it."
)
TASK_TEXT = "This work covers the stories listed below. It keeps the plan for the iteration moving."
TASK_ACCEPT = "- Every listed story is finished or has a note saying what is left"


def github_ok(repo=WEB, state_word="open", reason=None):
    return {
        "read": "ok",
        "state": state_word,
        "state_reason": reason,
        "repository": repo,
        "assignees": [],
    }


def ctask(task_id, name=None, parent=None, text=None, **extra):
    """One task as ClickUp lists it; its description holds DESC and ``text``."""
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
        "markdown_description": "\n".join(p for p in (DESC, text) if p),
    }
    out.update(extra)
    return out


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


def edit(path, change):
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data), encoding="utf-8")


def plain(word, key, action, **extra):
    """An event like ``journal_kit.ev`` builds, without the id scan: a real SHA-256 of a made-up text is no real id."""
    return {"ev": word, "run": RUN, "action": action, "item_key": key, **extra}


def imported(key, task_id, **extra):
    fields = {"name": "An imported name", "kind": key[0]}
    fields.update(extra)
    return plain(
        "imported",
        key,
        "import:aaaaaaaaaaaa",
        clickup_id=task_id,
        url=f"https://app.clickup.com/t/{task_id}",
        **fields,
    )


def made(key, task_id, name, issues=(), person=None, parent=None, desc=DESC):
    """The events of a push that made an item and read it back: ``intent``, ``created`` and ``verified``."""
    action = f"1:p-{task_id[-2:]}"
    return [
        intent(
            key,
            action,
            OWN_KEY,
            name=name,
            list=TARGET,
            kind=key[0],
            person_id=person,
            issues=list(issues),
            parent_clickup_id=parent,
        ),
        ev(
            "created",
            key,
            action,
            clickup_id=task_id,
            url=f"https://app.clickup.com/t/{task_id}",
            found_by="response",
        ),
        plain(
            "verified",
            key,
            action,
            live_name_sha256=journal._digest(name),
            live_desc_sha256=journal._digest(desc),
            status="to do",
            assignee_ids=[],
        ),
    ]


class Kit:
    """One made-up run at the end of S2 or S3, its runner and the helpers the cases share."""

    def __init__(self, run, runner, plan, tmp_path):
        self.run = run
        self.run_dir = run.run_dir
        self.runner = runner
        self.plan = plan
        self.tmp_path = tmp_path

    # ---- files
    def path(self, name):
        return self.run_dir / name

    def read(self, name):
        return self.path(name).read_text(encoding="utf-8")

    def load(self, name):
        return json.loads(self.read(name))

    def codes(self):
        return state.read_state(self.run_dir)["codes"]

    # ---- the world
    def live(self, tasks=(), extra=(), github=None, number=1):
        """Write ``live/github-<n>.json`` then ``live/clickup-<n>.json`` (the layout of the ``read`` verb)."""
        live = self.path("live")
        live.mkdir(exist_ok=True)
        head = {"v": 1, "generation": number, "read_at": "at-a-time"}
        stories = {s["ref"]: github_ok() for s in self.plan["stories"]}
        stories.update(github or {})
        (live / f"github-{number}.json").write_text(
            json.dumps({**head, "stories": stories}), encoding="utf-8"
        )
        rows = [self.row(t) for t in tasks] + list(extra)
        (live / f"clickup-{number}.json").write_text(
            json.dumps(
                {
                    **head,
                    "workspace_id": WORKSPACE,
                    "scope": [TARGET],
                    "max_pages": 20,
                    "listed": len(rows),
                    "tasks": rows,
                }
            ),
            encoding="utf-8",
        )

    def row(self, task, how="listed"):
        return iterclick._task_row(task, str(task["id"]), how)

    def own_journal(self, events):
        write_journal(self.run.iteration_dir, events)
        journal.rebuild(self.run.iteration_dir)

    def earlier_journal(self, events, key=EARLIER_KEY):
        folder = self.run.state_root / key
        write_journal(folder, events)
        journal.rebuild(folder)

    def team(self, **change):
        self.run.team.update(change)
        self.path("config.lock.json").write_text(
            json.dumps(self.run.team), encoding="utf-8"
        )

    # ---- the verbs
    def derive(self):
        return self.runner.run("derive", "--run", str(self.run_dir))

    def preview(self):
        return self.runner.run("preview", "--run", str(self.run_dir))

    def desired(self):
        return self.load("desired.json")

    def fill(self, overrides=None, first="Status: complete"):
        """Play the text worker: fill every marker of the stub of ``desired.json`` and set the first line."""
        desired = self.desired()
        stub = texts.make_stub(desired)
        head, *parts = stub.split("\n## ")
        filled = []
        for part in parts:
            header = part.split("\n", 1)[0]
            item = next(i for i in desired["items"] if json.dumps(i["key"]) == header)
            pair = (overrides or {}).get(header) or (
                (FEATURE_TEXT, "none")
                if item["kind"] == "feature"
                else (TASK_TEXT, TASK_ACCEPT)
            )
            part = part.replace(texts.MARK_WHAT_WHY, pair[0], 1)
            filled.append(part.replace(texts.MARK_ACCEPTANCE, pair[1], 1))
        text = "\n## ".join([head, *filled])
        (self.run_dir / "texts.md").write_text(
            first + text[len("Status: incomplete") :], encoding="utf-8"
        )

    def to_preview(self):
        """``derive``, ``fill`` and ``preview``; every one must end well. Returns what ``preview`` printed."""
        assert self.derive().code == 0
        self.fill()
        done = self.preview()
        assert done.code == 0, done.out
        return done

    def item(self, key):
        return next(i for i in self.desired()["items"] if i["key"] == key)


def make(
    tmp_path,
    capsys,
    *,
    spec=None,
    plan_run=None,
    tasks=(),
    github=None,
    previous_key=None,
    previous=None,
    writes=None,
    routes=None,
    gh=None,
    snapshot=True,
):
    """The run folder after ``intake`` and ``read`` for the plan of ``spec`` (or the plan run given), and its runner."""
    plan_run = plan_run or planrun.build_planning_run(
        tmp_path / "plan-run", spec or SPEC
    )
    plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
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
    runner = VerbRunner(tmp_path, capsys, fake=FakeClickUp(routes=routes), gh=gh)
    kit = Kit(run, runner, plan, tmp_path)
    if snapshot:
        kit.live(tasks, github=github)
    return kit


__all__ = [
    "ALPHA",
    "BETA",
    "CERI",
    "DESC",
    "DUE",
    "FEATURE_TEXT",
    "Gh",
    "Kit",
    "LISTING",
    "OWN_KEY",
    "RHEA",
    "SPEC",
    "TARGET",
    "TASK_ACCEPT",
    "TASK_TEXT",
    "TEAM",
    "TOKEN",
    "WEB",
    "WORKSPACE",
    "WREN",
    "ctask",
    "edit",
    "github_ok",
    "imported",
    "made",
    "make",
    "plain",
]
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/runs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_derive.py
## FILE tests/skills/iteration_clickup/test_drift.py
```
"""Drift, the read side (design 7 "Unknown creates, missing items and ``recreate``", 11.2 rows "A text of this skill's
item edited by hand" and "A mapped item not found, or not readable"; test list of design 16, ``test_drift.py``).

Built here, in increment C-1: what a mapped item that cannot be read, or whose text a person edited, does to the preview.
The ``read`` verb reads each mapped id the listing lacks directly; a not found answer is ``missing`` and a refused one is
``inaccessible``. Each keeps its mapping entry, is no create row and no change row, and is listed in part 4 with its state.
A text edited by hand (the live hash is not the one the mapping holds) is a finding and never a row.

NOT BUILT here (increments C-2 and C-3, which write to ClickUp): the write-time cases of design 16, that is drift at
apply (the read before each ``PUT`` or comment shows a status, assignee, name, parent or description that is neither the
value seen at preview nor the wanted one: ``drift`` event with both values, nothing sent, a dependent row not attempted),
``already-correct`` on the read before a write, the ``recreate`` ruling that replaces a ``missing`` item, and the
``E-CLK-DRIFT`` finding of ``finish``. Every id, name and url is made up.
"""

import json

import pytest

from .fake_clickup import Response
from .journal_kit import install_clock
from .loader import load_lib
from .preview_kit import (
    ALPHA,
    CERI,
    DESC,
    LISTING,
    RHEA,
    TOKEN,
    WEB,
    Gh,
    ctask,
    github_ok,
    imported,
    made,
    make,
)

api = load_lib("clickup_api")
journal = load_lib("journal")
state = load_lib("state")


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


def answers(mapping):
    """The ``GET /task/{id}`` route: a task id to a task dict or a ``Response``."""

    def answer(request):
        return mapping[request["path"].rsplit("/", 1)[1]]

    return {
        ("GET", "/task/{task_id}"): answer,
        LISTING: {"tasks": [], "last_page": True},
    }


def world(tmp_path, capsys, found):
    """Items already made for Ceri (by the skill) and Rhea (imported); the listing shows nobody and a direct read of each
    id answers as ``found`` says. The read verb makes the snapshot, then ``derive``, ``fill`` and ``preview`` follow."""
    kit = make(tmp_path, capsys, routes=answers(found), gh=Gh())
    assert kit.derive().code == 0
    ceri, rhea = kit.item(CERI), kit.item(RHEA)
    kit.own_journal(
        made(CERI, "task0302", ceri["name"], ceri["issues"], "ceri", None)
        + [
            imported(
                RHEA,
                "task0303",
                name="A hand-written name",
                person_id="rhea",
                issues=rhea["issues"],
            )
        ]
    )
    return kit


def test_a_mapped_item_read_as_not_found_is_missing_and_one_refused_is_inaccessible(
    tmp_path, capsys
):
    kit = world(
        tmp_path,
        capsys,
        {
            "task0302": Response({"err": "Task not found"}, 404),
            "task0303": Response({"err": "no access"}, 403),
        },
    )
    done = kit.runner.run("read", "--run", str(kit.run_dir))
    assert done.code == 0 and "missing=1 inaccessible=1" in done.line
    rows = {r["id"]: r for r in kit.load("live/clickup-2.json")["tasks"]}
    assert (rows["task0302"]["read"], rows["task0303"]["read"]) == (
        "missing",
        "inaccessible",
    )
    mapping_before = kit.run.iteration_dir / "mapping.json"
    held = {
        "mapping": mapping_before.read_bytes(),
        "journal": (kit.run.iteration_dir / "journal.jsonl").read_bytes(),
    }
    done = kit.to_preview()
    assert " creates=3 " in done.line and " findings=2 " in done.line
    desired = kit.desired()
    states = {
        i["key"][-1]: i["mapping"]["state"] for i in desired["items"] if i["mapping"]
    }
    assert states == {"ceri": "missing", "rhea": "inaccessible"}
    assert {
        i["key"][-1]: i["mapping"]["origin"] for i in desired["items"] if i["mapping"]
    } == {
        "ceri": "skill",
        "rhea": "imported",
    }
    # neither is a create row, and neither is a change row; the others are creates as before
    data = kit.load("preview.json")
    assert [r["item_key"] for r in data["rows"]] == [
        ALPHA,
        ["feature", "beta"],
        ["task", "beta", "wren"],
    ]
    assert CERI not in data["unchanged"] and RHEA not in data["unchanged"]
    assert kit.load("changes.json")["rows"] == []
    assert kit.codes()["rollover"] is None
    # each keeps its mapping entry: the journal and the mapping were not touched
    assert mapping_before.read_bytes() == held["mapping"]
    assert (kit.run.iteration_dir / "journal.jsonl").read_bytes() == held["journal"]
    kept = {
        tuple(i["item_key"]): i["clickup_id"]
        for i in json.loads(held["mapping"])["items"]
    }
    assert kept[tuple(CERI)] == "task0302" and kept[tuple(RHEA)] == "task0303"
    # both are in part 4 with what the read returned, and nothing offers a replacement
    part_4 = kit.read("preview.md").split("## Part 4")[1]
    assert (
        "(ClickUp id task0302): its read answered not found. The skill keeps its record and creates nothing in its place"
        in part_4
    )
    assert "(ClickUp id task0303): its read answered refused." in part_4
    assert (
        "a replacement needs a recreate ruling, which is not built in this version"
        in part_4
    )
    assert part_4.count("ClickUp id task03") == 2
    # a missing or refused read is no proof of deletion and plans no create under the item's name
    assert "Row p-0" in kit.read("preview.md")
    assert not any("task0302" in r["body"]["name"] for r in data["rows"])
    assert kit.runner.fake.writes() == []


def test_a_missing_item_is_never_planned_again_even_when_the_listing_would_show_a_twin(
    tmp_path, capsys
):
    # a task with the same name sits in the listing, but the mapped id answers not found: still no create row
    kit = world(
        tmp_path,
        capsys,
        {
            "task0302": Response({"err": "Task not found"}, 404),
            "task0303": ctask("task0303", "A hand-written name", parent=None),
        },
    )
    assert kit.runner.run("read", "--run", str(kit.run_dir)).code == 0
    kit.to_preview()
    keys = [r["item_key"] for r in kit.load("preview.json")["rows"]]
    assert CERI not in keys and RHEA not in keys
    part_4 = kit.read("preview.md").split("## Part 4")[1]
    assert (
        "task0302" in part_4 and "task0303" not in part_4
    )  # the readable one is no finding


def test_an_item_that_reads_again_is_no_longer_missing(tmp_path, capsys):
    kit = world(
        tmp_path,
        capsys,
        {
            "task0302": Response({"err": "Task not found"}, 404),
            "task0303": Response({}, 403),
        },
    )
    assert kit.runner.run("read", "--run", str(kit.run_dir)).code == 0
    kit.to_preview()
    assert "task0302" in kit.read("preview.md").split("## Part 4")[1]
    # the record is kept, so the next read finds the task again and the finding is gone
    again = {
        "task0302": ctask("task0302", kit.item(CERI)["name"]),
        "task0303": ctask("task0303", "A hand-written name"),
    }
    kit.runner.fake.routes[("GET", "/task/{task_id}")] = lambda r: again[
        r["path"].rsplit("/", 1)[1]
    ]
    assert kit.runner.run("read", "--run", str(kit.run_dir)).code == 0
    done = kit.to_preview()
    assert " findings=0 " in done.line and " unchanged=2 " in done.line


def test_a_text_edited_by_hand_is_a_finding_and_the_plan_keeps_it_as_it_is(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    item = kit.item(RHEA)
    stale = [
        f"{WEB}#3",
        f"{WEB}#60",
    ]  # the mapping holds one more story than the plan wants
    kit.own_journal(
        made(RHEA, "task0303", item["name"], stale, "rhea", None, desc="as sent")
    )
    kit.live([ctask("task0303", item["name"])], github={f"{WEB}#60": github_ok()})
    done = kit.to_preview()
    assert " updates=0 changes=0 " in done.line and " findings=1 " in done.line
    assert kit.load("changes.json")["rows"] == []
    page = kit.read("preview.md").split("## Part 4")[1]
    assert (
        "its text was edited by hand; the text is left as it is and no change is planned"
        in page
    )
    # with the text as the skill left it, the same difference is an update row
    kit.own_journal(made(RHEA, "task0303", item["name"], stale, "rhea", None))
    kit.to_preview()
    assert [r["kind"] for r in kit.load("changes.json")["rows"]] == ["update-text"]


def test_the_mapping_of_a_run_is_never_rewritten_by_the_preview(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    ceri = kit.item(CERI)
    kit.own_journal(made(CERI, "task0302", ceri["name"], ceri["issues"], "ceri", None))
    kit.live([ctask("task0302", ceri["name"])])
    before = {
        n: (kit.run.iteration_dir / n).read_bytes()
        for n in ("mapping.json", "journal.jsonl")
    }
    kit.to_preview()
    after = {
        n: (kit.run.iteration_dir / n).read_bytes()
        for n in ("mapping.json", "journal.jsonl")
    }
    assert before == after
    assert DESC not in kit.read("changes.json")
    assert state.read_state(kit.run_dir)["steps"]["S4"]["ended"] is True
    assert (
        journal._read_mapping(kit.run.iteration_dir)["items"][0]["state"] == "verified"
    )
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
## FILE tests/skills/iteration_clickup/test_preview.py
```
"""The ``preview`` verb of ``scripts/iterclick.py`` (design 6 step S4, 10.1, 10.2 and 10.5, 7 "A re-run for the same
iteration", 8 and 9).

Every case runs the verbs through ``main`` (``verbs.VerbRunner``) on a run folder that the ``derive`` verb really made
(``preview_kit.py``: a small made-up plan, a temporary state root, the fake ClickUp transport) with a ``texts.md`` the test
fills the way the text worker would. The runner asserts after each call that the fake saw no ``POST``, ``PUT`` or
``DELETE``; the cases here also show that ``preview`` makes no ClickUp request at all. Every id, name and url is made up.
"""

import json

import pytest

from .journal_kit import ev, install_clock, intent
from .loader import load_iterclick, load_lib
from .preview_kit import (
    ALPHA,
    BETA,
    CERI,
    DESC,
    FEATURE_TEXT,
    RHEA,
    TASK_ACCEPT,
    TASK_TEXT,
    TOKEN,
    WEB,
    WREN,
    ctask,
    github_ok,
    imported,
    made,
    make,
)
from .runs import EARLIER_KEY, OWN_KEY

api = load_lib("clickup_api")
approvals = load_lib("approvals")
journal = load_lib("journal")
preview = load_lib("preview")
state = load_lib("state")
texts = load_lib("texts")

RUN_FILES = (
    "preview.md",
    "preview.json",
    "changes.json",
    "rollover.md",
    "handmade.md",
    "handmade.json",
)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


def rows_by_key(data):
    return {json.dumps(r["item_key"]): r for r in data["rows"]}


def written(kit):
    return {n: kit.path(n).read_bytes() for n in RUN_FILES}


# ---------------------------------------------------------------- the create rows
def test_every_item_of_a_new_iteration_is_a_create_row_with_the_exact_body(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    done = kit.to_preview()
    assert done.line == (
        "ITERCLICK preview ok items=5 creates=5 unchanged=0 updates=0 changes=0 handmade=0 findings=0 "
        "no_push=false pending_reads=5"
    )
    data = kit.load("preview.json")
    assert (data["v"], data["run"], data["list_id"]) == (
        1,
        state.read_state(kit.run_dir)["run"],
        "9000103",
    )
    assert data["unchanged"] == []
    assert [r["action"] for r in data["rows"]] == [f"p-{n:02d}" for n in range(1, 6)]
    rows = rows_by_key(data)
    feature, task = rows[json.dumps(ALPHA)], rows[json.dumps(CERI)]
    assert (feature["kind"], feature["parent_key"], feature["requires"]) == (
        "feature",
        None,
        [],
    )
    assert (task["kind"], task["parent_key"], task["requires"]) == (
        "task",
        ALPHA,
        [feature["action"]],
    )
    assert task["issues"] == [f"{WEB}#1", f"{WEB}#2"]
    assert task["recovery_line"] == journal.recovery_line(
        "sample", OWN_KEY, "task", "alpha", "ceri"
    )
    assert set(task["body"]) == {
        "name",
        "markdown_description",
        "status",
        "priority",
        "tags",
        "due_date",
        "assignees",
        "custom_fields",
    }
    body = task["body"]
    assert (body["status"], body["priority"], body["tags"]) == (
        "to do",
        2,
        ["internal", "subtask"],
    )
    assert (body["due_date"], body["assignees"]) == (1_797_760_800_000, [9000201])
    department = kit.run.team["department"]
    assert body["custom_fields"] == [
        {"id": department["field_id"], "value": department["option_id"]}
    ]
    assert rows[json.dumps(ALPHA)]["body"]["assignees"] == []
    assert rows[json.dumps(ALPHA)]["body"]["tags"] == ["internal", "story"]


def test_body_name_and_description_equal_the_rendering_and_part_1_prints_the_same_bytes(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    kit.to_preview()
    desired, filled = kit.desired(), kit.read("texts.md")
    blocks = preview.read_blocks(filled, desired)
    base = state.SKILL_BASE / "templates" / "build"
    templates = {
        "feature": (base / "item-parent.md").read_text("utf-8"),
        "task": (base / "item-subtask.md").read_text("utf-8"),
    }
    shown = {
        "team_slug": "sample",
        "iteration_key": OWN_KEY,
        "iteration_title": "Iteration 4",
        "item_prefix": kit.run.team["item_prefix"],
        "status_open": "to do",
        "priority": 2,
        "tags": kit.run.team["tags"],
        "department": kit.run.team["department"]["name"],
        "end": "2027-01-15",
        "due_local_time": kit.run.team["due_local_time"],
        "time_zone": "UTC",
    }
    rows = rows_by_key(kit.load("preview.json"))
    page = kit.read("preview.md")
    part_1 = page.split("## Part 1")[1].split("## Part 2")[0]
    for item in desired["items"]:
        key = json.dumps(item["key"])
        want = texts.render(item, blocks[key], shown, templates[item["kind"]])
        assert rows[key]["body"]["name"] == want["name"] == item["name"]
        assert rows[key]["body"]["markdown_description"] == want["markdown_description"]
        assert want["text"].rstrip("\n") in part_1
        assert want["markdown_description"] in part_1
    # the worker's own sentences reached both the description and the page
    assert TASK_TEXT in rows[json.dumps(RHEA)]["body"]["markdown_description"]
    assert FEATURE_TEXT in rows[json.dumps(BETA)]["body"]["markdown_description"]
    assert TASK_ACCEPT in rows[json.dumps(WREN)]["body"]["markdown_description"]
    assert "Reassign is not offered in this version" in part_1


def test_preview_makes_no_clickup_request_and_the_step_records_its_files(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    kit.to_preview()
    assert kit.runner.fake.requests == []
    step = state.read_state(kit.run_dir)["steps"]["S4"]
    assert step["ended"] is True
    assert set(step["outputs"]) == set(RUN_FILES)
    assert {"desired.json", "texts.md", "rollover.json", "handmade.json"} <= set(
        step["inputs"]
    )
    # every input the step recorded is, byte for byte, the file as it is now (so a repeat finds the step current)
    for name, digest in step["inputs"].items():
        assert state.sha256(kit.path(name)) == digest, name
    assert kit.preview().code == 0
    after = state.read_state(kit.run_dir)["steps"]["S4"]
    assert (after["inputs"], after["outputs"]) == (step["inputs"], step["outputs"])


def test_a_texts_file_that_is_not_complete_stops_the_verb_and_writes_nothing(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    derived = kit.path("handmade.json").read_bytes()
    kit.fill(first="Status: incomplete")
    done = kit.preview()
    assert done.line.startswith("ITERCLICK preview stop code=E-CLK-STATE-INVALID")
    assert [n for n in RUN_FILES[:-1] if kit.path(n).exists()] == []
    assert kit.path("handmade.json").read_bytes() == derived  # derive's file, as it was
    assert state.read_state(kit.run_dir)["steps"]["S4"]["ended"] is False
    # a stub that was changed after S3 ended is no filled stub of this desired.json either
    kit.fill()
    kit.path("texts.md").write_text(
        kit.read("texts.md").replace("## ", "### ", 1), encoding="utf-8"
    )
    assert kit.preview().line.startswith(
        "ITERCLICK preview stop code=E-CLK-STATE-INVALID"
    )


# ---------------------------------------------------------------- a world with items already in ClickUp
def own_items(kit, specs, extra=(), github=None):
    """Journal items of the run's own iteration as a push (``skill``) or a receipt import (``imported``) left them, and
    write the read snapshot that shows them live. ``specs`` are dicts: ``key``, ``id`` and ``how``, and optionally
    ``issues``, ``person``, ``name`` (what the mapping holds), ``parent`` (a ClickUp id) and ``held`` (the text whose
    digest the mapping holds as the live description; the live text is always DESC)."""
    assert kit.derive().code == 0
    events, tasks = [], []
    for spec in specs:
        item = kit.item(spec["key"])
        name = spec.get("name") or item["name"]
        issues = item["issues"] if spec.get("issues") is None else spec["issues"]
        person = spec["person"] if "person" in spec else item["person_id"]
        held = spec.get("held", DESC)
        if spec["how"] == "skill":
            events += made(
                spec["key"],
                spec["id"],
                name,
                issues,
                person,
                spec.get("parent"),
                held,
            )
        else:
            events.append(
                imported(
                    spec["key"],
                    spec["id"],
                    name=name,
                    person_id=person,
                    parent_clickup_id=spec.get("parent"),
                    issues=issues,
                    live_name_sha256=journal._digest(name),
                    live_desc_sha256=journal._digest(held),
                )
            )
        tasks.append(ctask(spec["id"], name, parent=spec.get("parent")))
    kit.own_journal(events)
    kit.live(tasks + list(extra), github=github)
    return tasks


def all_five(how="skill", **change):
    """Every item of the small plan as an item made earlier (``change`` maps an item key as JSON to spec changes)."""
    keys = [(ALPHA, "task0301"), (CERI, "task0302"), (RHEA, "task0303")]
    keys += [(BETA, "task0304"), (WREN, "task0305")]
    parents = {"task": {"alpha": "task0301", "beta": "task0304"}}
    out = []
    for key, task_id in keys:
        spec = {"key": key, "id": task_id, "how": how}
        if key[0] == "task":
            spec["parent"] = parents["task"][key[1]]
        spec.update(change.get(json.dumps(key), {}))
        out.append(spec)
    return out


def ran(kit):
    """``derive``, ``fill`` and ``preview`` once more over the world as it is now."""
    return kit.to_preview()


# ---------------------------------------------------------------- unchanged, update and hand-edited items
def test_an_item_made_by_the_skill_and_verified_with_the_same_body_is_unchanged(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    own_items(kit, all_five())
    done = ran(kit)
    assert " creates=0 unchanged=5 updates=0 changes=0 " in done.line
    data = kit.load("preview.json")
    assert data["rows"] == []
    assert data["unchanged"] == [ALPHA, CERI, RHEA, BETA, WREN]
    assert kit.load("changes.json")["rows"] == []
    assert kit.codes() == {"push": None, "rollover": None, "handmade": None}
    page = kit.read("preview.md")
    assert "Already in ClickUp and unchanged" in page
    assert "Row p-" not in page
    # no item of the plan is a finding
    assert "No findings." in page


def test_an_imported_item_with_the_same_issue_set_and_person_is_unchanged_and_no_finding(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    # the imported name and text were written by a person: they are not compared
    own_items(
        kit,
        all_five("imported", **{json.dumps(CERI): {"name": "A hand-written name"}}),
    )
    done = ran(kit)
    assert (
        " creates=0 unchanged=5 updates=0 changes=0 handmade=0 findings=0 " in done.line
    )
    assert kit.load("changes.json")["rows"] == []
    assert "No findings." in kit.read("preview.md")


@pytest.mark.parametrize(
    "change, why",
    [
        ({"issues": [f"{WEB}#1"]}, "its issues changed (added sample-org/web#2)"),
        (
            {"issues": [f"{WEB}#1", f"{WEB}#2", f"{WEB}#77"]},
            "(removed sample-org/web#77)",
        ),
        ({"person": "wren"}, "its person changed from Wren to Ceri"),
    ],
)
def test_an_imported_item_with_another_issue_set_or_person_is_an_update_text_row(
    tmp_path, capsys, change, why
):
    kit = make(tmp_path, capsys)
    own_items(kit, all_five("imported", **{json.dumps(CERI): change}))
    done = ran(kit)
    assert " creates=0 unchanged=4 updates=1 changes=1 " in done.line
    (row,) = kit.load("changes.json")["rows"]
    item = kit.item(CERI)
    assert row["action"] == "r-01" and row["kind"] == "update-text"
    assert (row["task_id"], row["item_key"], row["iteration_key"]) == (
        "task0302",
        CERI,
        OWN_KEY,
    )
    assert row["comment"] is None and row["requires"] == []
    assert set(row["seen"]) == {
        "status",
        "assignee_ids",
        "name",
        "parent_clickup_id",
        "desc_sha256",
    }
    assert row["seen"]["parent_clickup_id"] == "task0301"
    assert row["seen"]["desc_sha256"] == journal._digest(DESC)
    body = rows_by_key(kit.load("preview.json"))
    assert body == {}  # nothing to create
    assert row["new"]["name"] == item["name"]
    assert TASK_TEXT in row["new"]["markdown_description"]
    assert why in kit.read("rollover.md")
    assert codes_of(kit)["rollover"] and codes_of(kit)["push"] is None


def codes_of(kit):
    return {k: (v or {}).get("code") for k, v in kit.codes().items()}


def test_an_issue_set_change_on_an_item_made_by_the_skill_is_an_update_text_row(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    own_items(
        kit, all_five(**{json.dumps(RHEA): {"issues": [f"{WEB}#3", f"{WEB}#50"]}})
    )
    ran(kit)
    (row,) = kit.load("changes.json")["rows"]
    assert (row["kind"], row["task_id"], row["item_key"]) == (
        "update-text",
        "task0303",
        RHEA,
    )
    assert "removed sample-org/web#50" in kit.read("rollover.md")


def test_a_name_that_differs_from_what_the_skill_made_is_an_update_for_a_skill_item_only(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    own_items(kit, all_five(**{json.dumps(WREN): {"name": "An older name"}}))
    ran(kit)
    (row,) = kit.load("changes.json")["rows"]
    assert row["item_key"] == WREN and "its name changed" in kit.read("rollover.md")


def test_a_description_edited_by_hand_is_a_finding_and_never_a_row(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    own_items(
        kit,
        all_five(
            **{json.dumps(CERI): {"issues": [f"{WEB}#1"], "held": "the text as sent"}}
        ),
    )
    done = ran(kit)
    assert " updates=0 changes=0 " in done.line and " findings=1 " in done.line
    assert kit.load("changes.json")["rows"] == []
    assert codes_of(kit)["rollover"] is None
    page = kit.read("preview.md")
    part_4 = page.split("## Part 4")[1]
    assert "its text was edited by hand; the text is left as it is" in part_4
    assert "its issues changed" in part_4
    assert "task0302" not in kit.read("changes.json")
    # the same item with an untouched text is an update row: the live hash is what decides
    kit = make(tmp_path / "again", capsys)
    own_items(kit, all_five(**{json.dumps(CERI): {"issues": [f"{WEB}#1"]}}))
    ran(kit)
    assert len(kit.load("changes.json")["rows"]) == 1


def test_a_kind_of_write_that_is_switched_off_plans_no_row_of_that_kind(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys, writes={"create": False})
    done = kit.to_preview()
    assert " creates=0 " in done.line and " findings=5 " in done.line
    assert kit.load("preview.json")["rows"] == []
    assert codes_of(kit)["push"] is None
    assert "not planned, because its kind of write is switched off" in kit.read(
        "preview.md"
    )


# ---------------------------------------------------------------- the rollover: comments of the old items
PARENT_OLD = ["legacy", "task0200"]
OLD_A = ["legacy", "task0201"]
OLD_B = ["legacy", "task0202"]
HAND = "task0299"
LINK_CERI = '<link of ["task", "alpha", "ceri"]>'
LINK_RHEA = '<link of ["task", "alpha", "rhea"]>'
MARKER = "Sync record: sample-iteration-4"
CLOSED = {"status": "Closed", "type": "closed"}


def web(n):
    return f"{WEB}#{n}"


def previous_world(kit, a=(1, 900, 901, 902, 3), hand_made=None):
    """An earlier iteration of one parent and two person items, and the live state of their stories.

    900 is closed as completed, 901 as not planned, 903 as a duplicate, 902 is open and in no plan; 1 and 3 are open and
    on the new plan (Ceri's and Rhea's tasks). ``hand_made`` is a list of live tasks added to the listing."""
    state.iteration_key(
        kit.run.state_root,
        {
            "id": "iter-three",
            "title": "Iteration 3",
            "start": "2026-12-21",
            "end": "2027-01-01",
            "handoff": None,
            "run": None,
        },
        "sample",
    )
    kit.earlier_journal(
        [
            imported(
                PARENT_OLD,
                "task0200",
                name="Old parent",
                kind="legacy-parent",
                issues=[],
            ),
            imported(
                OLD_A,
                "task0201",
                name="Old person one",
                kind="legacy-task",
                person_id="ceri",
                parent_clickup_id="task0200",
                issues=[web(n) for n in a],
            ),
            imported(
                OLD_B,
                "task0202",
                name="Old person two",
                kind="legacy-task",
                person_id="ceri",
                parent_clickup_id="task0200",
                issues=[web(903)],
            ),
        ]
    )
    tasks = [
        ctask("task0200", "Old parent"),
        ctask("task0201", "Old person one", parent="task0200"),
        ctask("task0202", "Old person two", parent="task0200"),
    ] + list(hand_made or [])
    github = {
        web(900): github_ok(state_word="closed", reason="completed"),
        web(901): github_ok(state_word="closed", reason="not_planned"),
        web(902): github_ok(),
        web(903): github_ok(state_word="closed", reason="duplicate"),
    }
    stories = [
        {
            "ref": web(n),
            "number": n,
            "repo": WEB,
            "owner": "Ceri",
            "title": f"Old story {n}",
        }
        for n in (*a, 903)
    ]
    kit.path("inputs/previous-projection.json").write_text(
        json.dumps(
            {
                "v": 1,
                "handoff": None,
                "stories": stories,
                "bare_files": [],
                "warnings": [],
            }
        ),
        encoding="utf-8",
    )
    return tasks, github


def old_world(tmp_path, capsys, hand_made=None, **make_args):
    kit = make(tmp_path, capsys, previous_key=EARLIER_KEY, **make_args)
    tasks, github = previous_world(kit, hand_made=hand_made)
    kit.live(tasks, github=github)
    kit.to_preview()
    return kit


def by_task(kit):
    return {r["task_id"]: r for r in kit.load("changes.json")["rows"]}


def test_a_closing_comment_has_one_line_per_story_then_the_time_line_then_the_marker(
    tmp_path, capsys
):
    kit = old_world(tmp_path, capsys)
    rows = by_task(kit)
    assert list(rows) == [
        "task0201",
        "task0202",
        "task0200",
    ]  # items first, the parent last
    a = rows["task0201"]
    assert a["action"] == "r-01" and a["kind"] == "close"
    assert (a["item_key"], a["iteration_key"]) == (OLD_A, "sample-iteration-3")
    assert a["new"] == {"status": "Closed"}
    assert a["list"] == "9000103"
    assert (
        a["seen"]["name"] == "Old person one"
        and a["seen"]["parent_clickup_id"] == "task0200"
    )
    text = "\n".join(
        [
            f"sample-org/web #1: continues in Iteration 4 on {LINK_CERI}.",
            "sample-org/web #900: done (closed on GitHub).",
            "sample-org/web #901: cancelled (closed on GitHub as not planned).",
            "sample-org/web #902: still open on GitHub and not planned for Iteration 4.",
            f"sample-org/web #3: continues in Iteration 4 with Rhea on {LINK_RHEA}.",
            "Time logged on this task stays here.",
            f"{MARKER} close task0201",
        ]
    )
    assert a["comment"] == {
        "text": text,
        "sha256": preview.sha(text),
        "marker": f"{MARKER} close task0201",
    }
    # the new tasks are create rows of the push, so the comment waits for them
    data = rows_by_key(kit.load("preview.json"))
    assert a["requires"] == [
        data[json.dumps(CERI)]["action"],
        data[json.dumps(RHEA)]["action"],
    ]
    b = rows["task0202"]
    assert b["comment"]["text"] == "\n".join(
        [
            "sample-org/web #903: closed on GitHub as a duplicate.",
            "Time logged on this task stays here.",
            f"{MARKER} close task0202",
        ]
    )
    assert b["requires"] == []


def test_the_parent_comment_follows_its_two_wordings(tmp_path, capsys):
    kit = old_world(tmp_path, capsys)
    parent = by_task(kit)["task0200"]
    assert parent["kind"] == "close" and parent["item_key"] == PARENT_OLD
    assert parent["comment"]["text"] == "\n".join(
        [
            "Iteration 3 ended; its 2 tasks are closed; open work continues in Iteration 4 on "
            f"{LINK_CERI} and {LINK_RHEA}.",
            f"{MARKER} close task0200",
        ]
    )
    # it waits for the two new tasks its comment links, and for its subtasks to be closed first
    assert parent["requires"] == ["p-02", "p-03", "r-01", "r-02"]
    # when none of its work continues
    kit = make(tmp_path / "none", capsys, previous_key=EARLIER_KEY)
    tasks, github = previous_world(kit, a=(900, 901))
    kit.live(tasks, github=github)
    kit.to_preview()
    parent = by_task(kit)["task0200"]
    assert parent["comment"]["text"] == "\n".join(
        [
            "Iteration 3 ended; its 2 tasks are closed; none of its work continues in Iteration 4.",
            f"{MARKER} close task0200",
        ]
    )
    # the other two rows make no link at all, so they wait for no create
    assert by_task(kit)["task0201"]["requires"] == []


def test_a_comment_as_the_owner_reads_it_shows_the_task_each_link_names(
    tmp_path, capsys
):
    kit = old_world(tmp_path, capsys)
    text = kit.read("rollover.md")
    old = text.split("## Old items")[1].split("## Changes")[0]
    assert "LINK" not in old and "<link of" not in old
    assert "Ceri's new task for Alpha work (link added when the task exists)" in old
    assert "Then its status becomes Closed." in old
    # the machine file keeps the token, so its digest does not depend on a link that does not exist yet
    assert LINK_CERI in kit.read("changes.json").replace('\\"', '"')


def test_one_line_per_story_and_per_old_item_with_the_rule_that_fired(tmp_path, capsys):
    kit = old_world(tmp_path, capsys)
    page = kit.read("rollover.md")
    stories = page.split("## Stories")[1].split("## Old items")[0]
    assert (
        "- sample-org/web #900: done (rule 6: closed on GitHub as completed). Old item: Old person one (https://app.clickup.com/t/task0201). New task: none."
        in stories
    )
    assert (
        "- sample-org/web #1: rolled-over-unchanged (rule 9: open, in both plans, with the same person)."
        in stories
    )
    assert "New task: Ceri's task in Alpha work." in stories
    assert "- sample-org/web #2: newly-planned (rule 11" in stories
    assert "Old item: no old item" in stories
    assert stories.count("\n- ") == len(kit.load("rollover.json")["stories"])
    items = page.split("## Old items")[1].split("## Changes")[0]
    assert items.count("The comment it would get:") == 3
    assert "r-03 close: Old parent" in items


# ---------------------------------------------------------------- the three digests
def machine_and_owner(kind):
    machine, owners = approvals.BINDS[kind]
    return machine, owners


def digest_of(kit, kind, override=None):
    machine, owners = machine_and_owner(kind)
    paths = {n: kit.path(n) for n in owners}
    paths.update(override or {})
    return approvals.digest(
        kind, state.read_state(kit.run_dir)["run"], kit.path(machine), paths
    )


def rich_world(tmp_path, capsys, **make_args):
    """A run with all three parts: creates, a rollover and a hand-made task that links a settled story."""
    hand = ctask(
        HAND,
        "A hand-made task",
        parent="task0200",
        text=f"See https://github.com/{WEB}/issues/900 for it.",
        status=CLOSED,
    )
    return old_world(tmp_path, capsys, hand_made=[hand], **make_args)


def test_each_digest_is_stored_and_equals_the_digest_over_the_files_as_they_are(
    tmp_path, capsys
):
    kit = rich_world(tmp_path, capsys)
    stored = kit.codes()
    assert set(stored) == {"push", "rollover", "handmade"}
    for kind, entry in stored.items():
        assert entry["code"] == entry["digest"][:12]
        assert entry["digest"] == digest_of(kit, kind)
    assert len({e["digest"] for e in stored.values()}) == 3


def test_a_change_to_preview_md_outside_its_block_changes_every_non_empty_digest(
    tmp_path, capsys
):
    kit = rich_world(tmp_path, capsys)
    before = {k: digest_of(kit, k) for k in ("push", "rollover", "handmade")}
    page = kit.read("preview.md")
    changed = page.replace("## Part 3", "One more sentence.\n\n## Part 3", 1)
    other = kit.tmp_path / "preview-changed.md"
    other.write_text(changed, encoding="utf-8")
    for kind in before:
        assert digest_of(kit, kind, {"preview.md": other}) != before[kind], kind
    # a change inside its block changes none
    block = page.replace("not usable yet", "not usable yet, still", 1)
    other.write_text(block, encoding="utf-8")
    for kind in before:
        assert digest_of(kit, kind, {"preview.md": other}) == before[kind], kind


def test_a_change_to_handmade_md_alone_changes_only_the_hand_made_digest(
    tmp_path, capsys
):
    kit = rich_world(tmp_path, capsys)
    before = {k: digest_of(kit, k) for k in ("push", "rollover", "handmade")}
    other = kit.tmp_path / "handmade-changed.md"
    other.write_text(
        kit.read("handmade.md").replace("## Other tasks", "More.\n\n## Other tasks", 1),
        encoding="utf-8",
    )
    after = {
        k: digest_of(kit, k, {"handmade.md": other} if k == "handmade" else None)
        for k in before
    }
    assert after["push"] == before["push"] and after["rollover"] == before["rollover"]
    assert after["handmade"] != before["handmade"]


def test_a_ruling_that_changes_only_the_rollover_files_changes_the_rollover_digest_and_the_others_through_preview_md(
    tmp_path, capsys
):
    # 905 is closed on GitHub with no reason: its old item is left open until the approver decides it
    kit = make(tmp_path, capsys, previous_key=EARLIER_KEY)
    tasks, github = previous_world(kit, a=(900, 905))
    github[web(905)] = github_ok(state_word="closed", reason=None)
    kit.live(tasks, github=github)
    kit.to_preview()
    assert "task0201" not in by_task(kit)  # left
    before = {k: digest_of(kit, k) for k in ("push", "rollover", "handmade")}
    held = {n: kit.path(n).read_bytes() for n in RUN_FILES}
    old_page = kit.tmp_path / "preview-before.md"
    old_page.write_bytes(held["preview.md"])
    row = "\t".join(
        ["at", "run", "decided", web(905), "cancelled", "quoted", "chat", "", "ceri"]
    )
    (kit.run.iteration_dir / "rulings.tsv").write_text(
        "\t".join(state.RULINGS_HEADER) + "\n" + row + "\n", encoding="utf-8"
    )
    kit.to_preview()
    now = {n: kit.path(n).read_bytes() for n in RUN_FILES}
    # the ruling changed the rollover files and part 2 of preview.md, and nothing else
    assert now["changes.json"] != held["changes.json"]
    assert (
        now["rollover.md"] != held["rollover.md"]
        and now["preview.md"] != held["preview.md"]
    )
    assert now["preview.json"] == held["preview.json"]
    assert (
        now["handmade.json"] == held["handmade.json"]
        and now["handmade.md"] == held["handmade.md"]
    )
    assert "sample-org/web #905: cancelled (decided by Ceri)." in kit.read(
        "changes.json"
    )
    after = {k: digest_of(kit, k) for k in before}
    assert after["rollover"] != before["rollover"]
    # the push digest moved only because preview.md did: with the old page it is what it was
    assert after["push"] != before["push"]
    assert digest_of(kit, "push", {"preview.md": old_page}) == before["push"]
    assert digest_of(kit, "handmade", {"preview.md": old_page}) == before["handmade"]


# ---------------------------------------------------------------- the codes: only in the block, none for an empty part
def test_the_codes_appear_only_inside_the_approval_lines_block(tmp_path, capsys):
    kit = rich_world(tmp_path, capsys)
    codes = [e["code"] for e in kit.codes().values()]
    assert len(codes) == 3
    for name, wanted in (
        ("preview.md", codes),
        ("rollover.md", [kit.codes()["rollover"]["code"]]),
        ("handmade.md", [kit.codes()["handmade"]["code"]]),
    ):
        text = kit.read(name)
        approvals.check_codes_only_in_block(text, codes)
        block = text[text.index(approvals.BLOCK_BEGIN) :]
        assert block.rstrip().endswith(approvals.BLOCK_END)
        assert all(f"{c} (not usable yet)" in block for c in wanted)
        assert not any(c in approvals.strip_block(text) for c in codes)
        assert "nothing here can be approved and nothing is written to ClickUp" in block
    # the machine files hold no code field and no approval line
    for name in ("preview.json", "changes.json", "handmade.json"):
        approvals.check_machine(kit.load(name))
    # nothing that changes per generation is in a file: neither a generation word nor a build time
    for name in RUN_FILES:
        assert "generation" not in kit.read(name).lower()


def test_a_part_with_no_row_has_code_null_and_no_line(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    kit.to_preview()  # only creates: no old item, no hand-made task
    assert codes_of(kit)["push"] and codes_of(kit)["rollover"] is None
    assert codes_of(kit)["handmade"] is None
    assert kit.codes()["rollover"] is None and kit.codes()["handmade"] is None
    page = kit.read("preview.md")
    block = page[page.index(approvals.BLOCK_BEGIN) :]
    assert f"push: {codes_of(kit)['push']} (not usable yet)" in block
    assert (
        "rollover: nothing to approve" in block
        and "hand-made: nothing to approve" in block
    )
    assert "rollover: nothing to approve" in kit.read("rollover.md")
    assert "hand-made: nothing to approve" in kit.read("handmade.md")
    # no part at all: every code is null
    kit = make(tmp_path / "none", capsys)
    own_items(kit, all_five())
    ran(kit)
    assert kit.codes() == {"push": None, "rollover": None, "handmade": None}


def test_a_rebuild_with_nothing_new_is_byte_identical(tmp_path, capsys):
    kit = rich_world(tmp_path, capsys)
    first = written(kit)
    codes = kit.codes()
    assert kit.preview().code == 0
    assert written(kit) == first
    assert kit.codes() == codes
    # also after the verbs before it ran again on the same inputs
    kit.to_preview()
    assert written(kit) == first and kit.codes() == codes


# ---------------------------------------------------------------- findings and the push line
def test_an_unmapped_match_is_a_finding_and_no_push_line_is_offered(tmp_path, capsys):
    line = journal.recovery_line("sample", OWN_KEY, "task", "alpha", "ceri")
    kit = make(tmp_path, capsys, tasks=[ctask("task0401", "A copy by hand", text=line)])
    done = kit.to_preview()
    assert " creates=5 " in done.line and " findings=1 " in done.line
    assert "no_push=true" in done.line
    assert kit.codes()["push"] is None
    assert (
        len(kit.load("preview.json")["rows"]) == 5
    )  # the owner can still read what would be sent
    page = kit.read("preview.md")
    assert "No push line is offered while a finding in part 4 is open" in page
    part_4 = page.split("## Part 4")[1]
    assert "A task looks like" in part_4 and "task0401" in part_4
    assert "receipt_imports" in part_4 and "adopt" in part_4
    assert "push: no code, because a finding in part 4 is open" in page


def test_a_lost_create_is_listed_once_with_its_search_and_creates_nothing(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    item = kit.item(CERI)
    kit.own_journal(
        [
            intent(
                CERI,
                "1:p-02",
                OWN_KEY,
                recovery_line=item["fixed"]["recovery_line"],
                name=item["name"],
                list="9000103",
            )
        ]
    )
    done = kit.to_preview()
    assert " creates=4 " in done.line and "no_push=false" in done.line
    assert " findings=1 " in done.line
    assert CERI not in [r["item_key"] for r in kit.load("preview.json")["rows"]]
    part_4 = kit.read("preview.md").split("## Part 4")[1]
    assert "a create was sent and no answer was seen" in part_4
    assert "found 0 tasks with its recovery line" in part_4
    assert "at 20" not in part_4  # the time of the search is not printed
    assert kit.runner.fake.requests == []


def test_a_planned_issue_already_closed_on_github_is_noted_above_that_task_only(
    tmp_path, capsys
):
    kit = make(
        tmp_path,
        capsys,
        github={web(2): github_ok(state_word="closed", reason="completed")},
    )
    kit.to_preview()
    page = kit.read("preview.md")
    part_1 = page.split("## Part 1")[1].split("## Part 2")[0]
    assert "1 planned issue is already closed on GitHub" in part_1
    note = "Already closed on GitHub: sample-org/web#2."
    assert part_1.count(note) == 1
    before = part_1.index(note)
    assert part_1[before:].index("### Ceri:") < 400  # right above the task's rendering
    assert part_1.index("### Ceri:") > before
    # the rendering and the body are those of an item with no such issue: the finding is not in the text
    body = rows_by_key(kit.load("preview.json"))[json.dumps(CERI)]["body"]
    assert "Already closed" not in body["markdown_description"]
    assert "Already closed" not in kit.read("changes.json")
    assert "refresh the planning run" in part_1


def test_part_1_says_reassign_is_not_offered_in_this_version(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    kit.to_preview()
    assert "Reassign is not offered in this version" in kit.read("preview.md")


# ---------------------------------------------------------------- a task made twice
def test_a_task_made_twice_is_a_close_duplicate_row_with_its_own_comment(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    events = [
        e
        for key, task_id in ((ALPHA, "task0301"),)
        for e in made(key, task_id, kit.item(key)["name"], kit.item(key)["issues"])
    ]
    events.append(
        ev("duplicate", ALPHA, "ruling:1", duplicate_id="task0402", quoted="adopt it")
    )
    kit.own_journal(events)
    kit.live(
        [
            ctask("task0301", kit.item(ALPHA)["name"]),
            ctask("task0402", "Alpha twin"),
        ]
    )
    done = kit.to_preview()
    assert " creates=4 unchanged=1 updates=0 changes=1 " in done.line
    (row,) = kit.load("changes.json")["rows"]
    assert (row["action"], row["kind"], row["task_id"]) == (
        "r-01",
        "close-duplicate",
        "task0402",
    )
    assert (row["item_key"], row["iteration_key"], row["new"]) == (
        ALPHA,
        OWN_KEY,
        {"status": "Closed"},
    )
    assert row["comment"]["text"] == "\n".join(
        [
            'This task was made twice; the work is tracked on <link of ["feature", "alpha"]>.',
            "Time logged on this task stays here.",
            f"{MARKER} close task0402",
        ]
    )
    page = kit.read("rollover.md")
    twice = page.split("## Tasks made twice")[1]
    assert "the work is tracked on https://app.clickup.com/t/task0301." in twice
    assert "It is never deleted." in twice
    assert codes_of(kit)["rollover"]


def test_an_old_item_closed_by_hand_gets_the_comment_only_and_no_status_line(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys, previous_key=EARLIER_KEY)
    tasks, github = previous_world(kit)
    tasks[2] = ctask("task0202", "Old person two", parent="task0200", status=CLOSED)
    kit.live(tasks, github=github)
    kit.to_preview()
    rows = by_task(kit)
    b = rows["task0202"]
    assert (b["kind"], b["new"]) == ("comment", {})
    assert b["comment"]["marker"] == f"{MARKER} comment task0202"
    assert (
        "Then its status becomes"
        not in kit.read("rollover.md").split("r-02")[1].split("- r-03")[0]
    )
    # a parent whose subtasks all read closed (one by hand, one by this run) still closes last
    assert rows["task0200"]["kind"] == "close"


def test_two_tasks_with_one_recovery_line_are_a_finding_with_the_ruling_to_give(
    tmp_path, capsys
):
    line = journal.recovery_line("sample", OWN_KEY, "task", "alpha", "ceri")
    kit = make(
        tmp_path,
        capsys,
        tasks=[
            ctask("task0301", "Twin one", text=line, date_created="1798000000000"),
            ctask("task0302", "Twin two", text=line, date_created="1798000100000"),
        ],
    )
    assert kit.derive().code == 0
    item = kit.item(CERI)
    kit.own_journal(
        [
            intent(
                CERI,
                "1:p-02",
                OWN_KEY,
                recovery_line=item["fixed"]["recovery_line"],
                name=item["name"],
                list="9000103",
            )
        ]
    )
    done = kit.to_preview()
    assert "no_push=true" in done.line and " findings=1 " in done.line
    assert kit.codes()["push"] is None
    part_4 = kit.read("preview.md").split("## Part 4")[1]
    assert (
        "Two or more tasks carry the recovery line of Ceri: iteration 4, Alpha work (2 issues)"
        in part_4
    )
    assert "Twin one" in part_4 and "Twin two" in part_4
    assert f"`adopt {json.dumps(CERI)} <task id>`" in part_4


# ---------------------------------------------------------------- hand-made tasks
def test_hand_made_offers_carry_their_full_comment_and_the_text_is_never_copied(
    tmp_path, capsys
):
    linked = ctask(
        HAND,
        "A hand-made task",
        text=f"See https://github.com/{WEB}/issues/900 for it.",
        assignees=[],
    )
    plain_task = ctask("task0298", "Left alone", assignees=[])
    kit = old_world(tmp_path, capsys, hand_made=[linked, plain_task])
    data = kit.load("handmade.json")
    (row,) = [r for r in data["handmade"] if r["task_id"] == HAND]
    assert row["related"] == "link" and row["issues"] == [web(900)]
    assert [(o["id"], o["action"]) for o in row["offers"]] == [
        ("h-01", "close"),
        ("h-02", "comment"),
    ]
    close = row["offers"][0]["comment"]
    assert close["text"] == "\n".join(
        [
            "sample-org/web #900: done (closed on GitHub).",
            "Time logged on this task stays here.",
            f"{MARKER} close {HAND}",
        ]
    )
    assert close["sha256"] == preview.sha(close["text"])
    assert close["marker"] == f"{MARKER} close {HAND}"
    assert row["offers"][1]["comment"]["marker"] == f"{MARKER} comment {HAND}"
    assert [o["task_id"] for o in data["others"]] == ["task0298"]
    page = kit.read("handmade.md")
    assert "h-01 close: the comment it would post:" in page
    assert (
        "sample-org/web #900: done" in page
        and "Stories it links: sample-org/web #900: done." in page
    )
    others = page.split("## Other tasks in these lists, left alone")[1]
    assert "- Left alone (https://app.clickup.com/t/task0298)" in others
    assert page.startswith("# Hand-made tasks visible to Ceri")
    # a task with no linked story gets the one sentence of design 9, for each of the two actions
    kit = rich_world(tmp_path / "rich", capsys)
    (row,) = [r for r in kit.load("handmade.json")["handmade"] if r["task_id"] == HAND]
    assert row["offers"][0]["comment"]["text"].startswith(
        "sample-org/web #900: done (closed on GitHub)."
    )


def test_a_hand_made_task_with_no_story_gets_the_two_sentences_of_design_9(
    tmp_path, capsys
):
    placeholder = ctask(HAND, "A placeholder", parent="task0200", status=CLOSED)
    kit = old_world(tmp_path, capsys, hand_made=[placeholder])
    (row,) = kit.load("handmade.json")["handmade"]
    texts_ = [o["comment"]["text"].split("\n")[0] for o in row["offers"]]
    assert texts_ == [
        "This task is closed as part of the review of Iteration 3, approved by Ceri.",
        "This task was reviewed with Iteration 3; nothing was changed on it.",
    ]


def test_changes_json_holds_no_hand_made_task_id_and_no_description(tmp_path, capsys):
    # carried note N3 of task 10: the rows of the real review never name a hand-made task
    kit = rich_world(tmp_path, capsys)
    changes = kit.read("changes.json")
    assert HAND not in changes and DESC not in changes
    assert HAND in kit.read(
        "handmade.json"
    )  # it is in the hand-made file, by id and name only
    assert "A hand-made task" not in changes
    assert [r["task_id"] for r in kit.load("changes.json")["rows"]] == [
        "task0201",
        "task0202",
        "task0200",
    ]


def test_no_file_holds_the_token_or_a_description(tmp_path, capsys):
    kit = rich_world(tmp_path, capsys)
    seen = 0
    for folder in (kit.run_dir, kit.run.state_root):
        for path in folder.rglob("*"):
            if path.is_file():
                text = path.read_text(encoding="utf-8", errors="replace")
                assert TOKEN not in text and DESC not in text, path
                seen += 1
    assert seen > 10
    assert kit.runner.fake.requests == []  # and no request at all was made
    assert not any(r["method"] != "GET" for r in kit.runner.fake.requests)


def test_a_texts_file_with_the_token_in_a_worker_sentence_is_refused_before_it_is_written(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    kit.fill(
        {
            json.dumps(RHEA): (
                f"This work carries {TOKEN} by mistake. It should never be written.",
                "- Every listed story is finished",
            )
        }
    )
    done = kit.preview()
    assert done.code != 0 and TOKEN not in done.out
    assert not kit.path("preview.json").exists()
    for path in kit.run_dir.rglob("*"):
        if path.is_file() and path.name != "texts.md":
            assert TOKEN not in path.read_text(encoding="utf-8", errors="replace")


# ---------------------------------------------------------------- the pieces
def test_a_preview_before_derive_is_a_state_invalid_stop(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    done = kit.preview()
    assert done.line.startswith("ITERCLICK preview stop code=E-CLK-STATE-INVALID")
    assert done.code == 4 and done.block["stop"] == "E-CLK-STATE-INVALID"
    assert not kit.path("preview.md").exists() and not kit.path("run.lock").exists()


def test_the_story_lines_follow_the_wording_of_design_8():
    names = {"ceri": "Ceri", "rhea": "Rhea"}

    def row(word, rule=0, **extra):
        base = {
            "ref": "own/repo#7",
            "word": word,
            "rule": rule,
            "link": '<link of ["task", "a", "b"]>',
            "plan_person": "rhea",
            "how": None,
            "destination": None,
        }
        return {**base, **extra}

    def line(r):
        return preview.story_line(r, "Iteration 9", names, "Ceri")

    assert line(row("done", 6)) == "own/repo #7: done (closed on GitHub)."
    assert line(row("cancelled", 7)) == (
        "own/repo #7: cancelled (closed on GitHub as not planned)."
    )
    assert line(row("cancelled", 2)) == "own/repo #7: cancelled (decided by Ceri)."
    assert line(row("rolled-over-unchanged", 9)) == (
        'own/repo #7: continues in Iteration 9 on <link of ["task", "a", "b"]>.'
    )
    assert line(row("rolled-over-reassigned", 10)) == (
        'own/repo #7: continues in Iteration 9 with Rhea on <link of ["task", "a", "b"]>.'
    )
    assert line(row("dropped", 12)) == (
        "own/repo #7: still open on GitHub and not planned for Iteration 9."
    )
    moved = row("handled-elsewhere", 4, how="moved", destination="other/repo#7")
    assert line(moved) == "own/repo #7: moved to other/repo#7."
    assert line(row("handled-elsewhere", 5, how="duplicate")) == (
        "own/repo #7: closed on GitHub as a duplicate."
    )
    for word in ("newly-planned", "unclear", "unknown"):
        assert line(row(word)) is None


def test_fill_refuses_a_template_whose_markers_are_not_the_ones_it_is_given():
    assert preview.fill("a {{ONE}} b", {"ONE": "{{TWO}}"}) == "a {{TWO}} b"
    with pytest.raises(texts.TextError):
        preview.fill("a {{ONE}} {{TWO}}", {"ONE": "x"})
    with pytest.raises(texts.TextError):
        preview.fill("a {{ONE}}", {"ONE": "x", "TWO": "y"})
    assert preview.fill("{{A}} {{CODE_LINES}}", {"A": "x"}, later=("CODE_LINES",)) == (
        "x {{CODE_LINES}}"
    )
    assert (
        preview.with_codes("x {{CODE_LINES}} {{CODE_LINES}}", "ok")
        == "x {{CODE_LINES}} ok"
    )


def test_the_five_templates_hold_exactly_the_markers_the_module_fills():
    base = state.SKILL_BASE / "templates" / "build"
    found = {
        n: set(preview._MARKER.findall((base / n).read_text("utf-8")))
        for n in (
            "preview.md",
            "rollover.md",
            "handmade.md",
            "close-comment.md",
            "parent-close-comment.md",
        )
    }
    assert found["preview.md"] == {
        "ITERATION",
        "RUN",
        "PREMISES",
        "CREATES",
        "ROLLOVER",
        "HANDMADE",
        "FINDINGS",
        "CODE_LINES",
    }
    assert found["rollover.md"] == {
        "ITERATION",
        "RUN",
        "STORIES",
        "OLD_ITEMS",
        "CHANGES",
        "DUPLICATES",
        "CODE_LINES",
    }
    assert found["handmade.md"] == {
        "WRITER",
        "RUN",
        "LISTS",
        "RELATED",
        "OTHERS",
        "CODE_LINES",
    }
    assert found["close-comment.md"] == {"STORY_LINES", "MARKER"}
    assert found["parent-close-comment.md"] == {
        "ITERATION",
        "TASKS_CLOSED",
        "CONTINUES",
        "MARKER",
    }
    for name in (
        found
    ):  # a class B file has no Status line, and each owner file has its one block
        text = (base / name).read_text("utf-8")
        assert not text.startswith("Status:")
        assert text.count(approvals.BLOCK_BEGIN) == text.count(approvals.BLOCK_END)
        assert text.count(approvals.BLOCK_BEGIN) == (
            1 if "CODE_LINES" in found[name] else 0
        )


def test_the_pending_reads_are_the_unverified_rows_of_the_data_file_and_shrink():
    iterclick = load_iterclick()
    rows = json.loads(
        (state.SKILL_BASE / "data" / "api-surface.json").read_text("utf-8")
    )["rows"]
    pending = iterclick.pending_reads(rows)
    assert [(p["verb"], p["row"]) for p in pending] == [
        ("intake", "get_list"),
        ("import", "get_task"),
        ("read", "get_task"),
        ("derive", "get_task"),
        ("status", "get_task"),
    ]
    assert {p["method"] for p in pending} == {"GET"}
    # a row recorded live is no longer pending, and a write row is never listed
    changed = [dict(r, status="verified") if r["id"] == "get_task" else r for r in rows]
    assert [p["row"] for p in iterclick.pending_reads(changed)] == ["get_list"]
    assert all(not r["write"] for r in rows if r["id"] in {p["row"] for p in pending})
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts_verbs.py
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
