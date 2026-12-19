bb4f1a558a992a1864ad52e012d0ee187c071399
Review one task for spec compliance.

Task brief: 
Depends on: Task 3, Task 4, Task 7, Task 15

Add `intake` to `SB/scripts/iterclick.py` and write `TD/test_intake.py`, from DESIGN section 6 ("S0 in order", the intake test), section 13 (13.3 the due date, 13.6 every refusal) and section 11.3 (the S0 codes). Flags: `--plan-run`, `--iteration`, `--previous <dir>|none`, `--config`, and the ruling form `--ruling "<iteration-key line>" --source "<quoted words>" --by <person id> --channel chat|relay [--relayed-by NAME] --at T`. The order, so that nothing is written by a run that should have stopped earlier: the team file loads and validates through `lib/config.py`; `CLICKUP_API_TOKEN` is set and not empty (`token_present()` only; its value is never read here); the agent file that `text_worker` names exists (`<project_root>/.claude/agents/` first, then `<home>/.claude/agents/`) and the planning driver `planning_scripts` names exists (`<home>/.claude/skills/` first, then `<project_root>/.claude/skills/`), else `E-CLK-NEEDS-PLAN-SKILL` (`home` and `project_root` come from `main`'s arguments; tests pass temporary folders and the code never reads the process working directory for this lookup); the planning run passes `intake_test`, then its end date exists (`E-CLK-NO-DUE-DATE`, checked after `intake_test`, which does not test the end date); the state root exists, is writable and is not inside a git checkout; under `writer.lock` an `iteration-key` ruling given with the start is recorded first, then the key is looked up or assigned (a wait makes no run folder); the run folder, `run.lock`, the `record.md` stub, `config.lock.json` (a byte copy of the team file, never of the pointer) and `facts.json` are made; `GET /user` must be the `writer` (before any import); `GET /list/{id}` (name, folder, statuses) must sit in `folder_id` and hold `status_open` and `status_closed`, and `GET /team` gives the roster that every person with a task must be on; the S0 refusals of DESIGN 13.6 that need the planning run are checked here as `E-CLK-CONFIG-INVALID` naming the key path: the team file's `approver` is not the planning config's approver, and a person who has a task has no `people` entry; the due date is computed from the iteration's end date at `due_local_time` in the planning config's time zone with `zoneinfo` (a time that does not exist or occurs twice on that date is `E-CLK-CONFIG-INVALID` naming `due_local_time`), in milliseconds; `inputs/plan-projection.json` is written; the `import` verb of task 15 runs for each entry not yet imported; the previous iteration is resolved (`--previous <dir>`, else the index entry with the latest end before this start; one that no index entry or import names, or whose mapping is missing, is `E-CLK-PREVIOUS-MISSING`; no flag and no earlier entry is recorded as "previous iteration not named" with the command to restart with `--previous <dir>` or `--previous none`); `inputs/previous-projection.json` is written. It records `env_differs` for `CLICKUP_WORKSPACE_ID`, `CLICKUP_LIST_IDS` and `CLICKUP_MAX_PAGES` that are set and differ from the team file (names only). The ClickUp reads of this verb are `get_user`, `get_list` and `get_members`; the import step it runs reads `get_task`; all are GETs.

Acceptance criteria:
T16.AC1: `TD/test_intake.py` has one case per S0 stop, each ending before any listing and with the exact code: no team file (`E-CLK-CONFIG-MISSING`, contract `skipped`, reason `config_missing`); no token (`E-CLK-NO-TOKEN`, contract `skipped`, reason `no_token`); no copy of the worker agent, and, as its own case, no planning driver (each `E-CLK-NEEDS-PLAN-SKILL`, using temporary `home` and `project_root`, so the result does not change after `make sync-dev` creates `.claude/` copies in the checkout); a person's user id not on the roster (`E-CLK-CONFIG-INVALID`); a wrong approver and a person with a task and no `people` entry (each `E-CLK-CONFIG-INVALID` naming its key); a 401 on the user read (`E-CLK-AUTH`); a list in another folder (`E-CLK-LIST`); a token user other than the `writer` (`E-CLK-WRITER`); a planning run with no end date (`E-CLK-NO-DUE-DATE`, reached because `intake_test` accepts it); a planning run failing the intake test (`E-CLK-PLAN-NOT-READY`); a bad shape (`E-CLK-PLAN-SHAPE`); a missing previous mapping (`E-CLK-PREVIOUS-MISSING`); a second key (`E-CLK-ITERATION-KEY`, no run folder). A passing case with the Iteration-4-shaped planning run and a fake ClickUp creates the run folder with every S0 file.
T16.AC2: A `status_closed` word the list lacks stops S0 with `E-CLK-CONFIG-INVALID` naming the key (so the `Closed` word is checked live).
T16.AC3: The due date of an end date of 2026-12-20 at `10:00` in `UTC` is `1797760800000`, and at `04:00` in `America/Chicago` the same (two passing cases), and a daylight-saving gap or overlap time is refused.
T16.AC4: The fake transport recorded only `GET` requests, and no output file or line holds the sentinel token set for the test.
T16.AC5: Under E0 `uv run pytest TD/test_intake.py -q` and pinned ruff pass.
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
Start sha: bb4f1a558a992a1864ad52e012d0ee187c071399
Diff against the start snapshot: # diff against the start snapshot bb4f1a558a992a1864ad52e012d0ee187c071399 (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index 21dc40a43..0a92976e2 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -47,15 +47,16 @@ import stat
 import subprocess
 import sys
 import time
-from datetime import datetime, timezone
+from datetime import date, datetime, timezone
 from pathlib import Path
+from zoneinfo import ZoneInfo
 
 # this file's folder goes first on sys.path so the script runs from any working directory
 # (and under ``python -I``); every ``lib`` import of this skill sits here, never in a function
 _HERE = str(Path(__file__).resolve().parent)
 if sys.path[:1] != [_HERE]:
     sys.path.insert(0, _HERE)
-from lib import clickup_api, inputs, journal, state  # noqa: E402
+from lib import clickup_api, inputs, journal, state, texts  # noqa: E402
 from lib import config as team_config  # noqa: E402
 
 CONFIG_LIMIT_BYTES = 64 * 1024
@@ -1171,6 +1172,294 @@ def _import(ctx):
         return import_receipts(ctx, config, plan, own, state_root)
 
 
+# --- the intake verb (S0, design 6 and 13) -----------------------------------------------
+
+
+def due_ms(end, due_local_time, time_zone):
+    """The due date in milliseconds since 1970 UTC: ``end`` (yyyy-mm-dd) at ``due_local_time`` (HH:MM) in ``time_zone``.
+
+    A time the zone does not have on that date (a clock change skips it) or has twice is ``E-CLK-CONFIG-INVALID``
+    naming ``due_local_time``: the two readings of such a time (``fold`` 0 and 1) have different UTC offsets."""
+    try:
+        day = date.fromisoformat(end)
+        zone = ZoneInfo(time_zone)
+    except ValueError:
+        raise inputs.InputError(
+            state.PLAN_SHAPE, "the end date or time zone is not one this skill reads"
+        ) from None
+    except (KeyError, OSError):
+        raise inputs.InputError(
+            state.PLAN_SHAPE,
+            "config.lock.json: time_zone is not a time zone known here",
+        ) from None
+    naive = datetime(
+        day.year, day.month, day.day, int(due_local_time[:2]), int(due_local_time[3:])
+    )
+    first = naive.replace(tzinfo=zone, fold=0)
+    if first.utcoffset() != naive.replace(tzinfo=zone, fold=1).utcoffset():
+        raise _Stop("E-CLK-CONFIG-INVALID", key="due_local_time")
+    return int(first.timestamp()) * 1000
+
+
+def _put(path, text):
+    """Write one run file whole (temporary file, then rename); a text that holds the token is never written."""
+    if clickup_api.holds_token(text):
+        raise ValueError("a run file would hold the token")
+    state._atomic_write(path, text)
+
+
+def _put_json(path, obj):
+    _put(path, state._dump(obj))
+
+
+def _team_copy(args, home, config):
+    """``(team file path, pointer path or None, bytes)`` of the file ``load`` accepted; the bytes validate to ``config``."""
+    source, pointer = team_config.resolve(args.config, home)
+    try:
+        raw = source.read_bytes()
+        same = team_config.validate(json.loads(raw.decode("utf-8"))) == config
+    except (OSError, ValueError):
+        same = False
+    if not same:  # the file changed between the two reads
+        raise _Stop("E-CLK-CONFIG-INVALID", key="config")
+    return source, pointer, raw
+
+
+def _needs_plan_skill(config, ctx):
+    """The agent file and the planning driver the team file names must be installed (design 6 S0 step 3)."""
+    agent = f"{config['text_worker']}.md"
+    if not any(
+        (root / ".claude" / "agents" / agent).is_file()
+        for root in (ctx.project_root, ctx.home)
+    ):
+        raise _Stop("E-CLK-NEEDS-PLAN-SKILL", missing="worker-agent")
+    if texts.find_driver(config, ctx.home, ctx.project_root) is None:
+        raise _Stop("E-CLK-NEEDS-PLAN-SKILL", missing="planning-driver")
+
+
+def _ruling(args, config):
+    """The ``iteration-key`` ruling given with the start, or None; only the approver may give it."""
+    if args.ruling is None:
+        return None
+    if args.by != config["approver"]:
+        raise _Stop("E-CLK-APPROVAL-REFUSED")
+    return {
+        "line": args.ruling,
+        "quoted": args.source,
+        "channel": args.channel,
+        "relayed_by": args.relayed_by,
+        "by": args.by,
+    }
+
+
+def _env_differs(env, config):
+    """Names (never values) of the claim script's variables that are set and differ from the team file."""
+    mine = {
+        "CLICKUP_WORKSPACE_ID": {config["workspace_id"]},
+        "CLICKUP_LIST_IDS": {config["list_id"]},
+        "CLICKUP_MAX_PAGES": {str(config["max_pages"])},
+    }
+    found = []
+    for name, want in mine.items():
+        got = {p.strip() for p in (env.get(name) or "").split(",") if p.strip()}
+        if got and got != want:
+            found.append(name)
+    return found
+
+
+def _check_list(client, config):
+    """``GET /list/{id}``: it must read, sit in ``folder_id`` and hold both status words. Returns what ``facts.json`` keeps."""
+    try:
+        listing = client.get_list(config["list_id"])
+    except clickup_api.ClickUpError as error:
+        if error.reason in ("not_found", "bad_response") or error.reason.startswith(
+            "http_4"
+        ):
+            raise _Stop("E-CLK-LIST") from None
+        raise
+    folder = listing.get("folder")
+    folder_id = str(folder.get("id")) if isinstance(folder, dict) else None
+    if folder_id != config["folder_id"]:
+        raise _Stop("E-CLK-LIST")
+    words = [
+        s["status"]
+        for s in listing.get("statuses") or []
+        if isinstance(s, dict) and isinstance(s.get("status"), str)
+    ]
+    for key in ("status_open", "status_closed"):
+        if config[key] not in words:
+            raise _Stop("E-CLK-CONFIG-INVALID", key=key)
+    return {
+        "id": config["list_id"],
+        "name": listing.get("name") if isinstance(listing.get("name"), str) else None,
+        "folder_id": folder_id,
+        "statuses": words,
+        "department_on_list": None,
+    }
+
+
+def _check_people(config, plan, roster):
+    """The refusals of design 13.6 that need the planning run: the approver, a person with a task and no ``people``
+    entry, and a user id that is not on the workspace roster. Each names its key path."""
+    approvers = [p["id"] for p in plan["people"] if p["role"] == "approver"]
+    if config["approver"] not in approvers:
+        raise _Stop("E-CLK-CONFIG-INVALID", key="approver")
+    for person in sorted({t["person"] for t in plan["tasks"]}):
+        shown = person if team_config.RE_PERSON.fullmatch(person) else "?"
+        if person not in config["people"]:
+            raise _Stop("E-CLK-CONFIG-INVALID", key=f"people.{shown}")
+        if config["people"][person]["clickup_user_id"] not in roster:
+            raise _Stop("E-CLK-CONFIG-INVALID", key=f"people.{shown}.clickup_user_id")
+
+
+def _index_entry(state_root, iteration_id):
+    """The last ``iterations.jsonl`` line of an iteration id (it gives the key and the handoff folder)."""
+    return next(
+        e
+        for e in reversed(state.read_index(state_root))
+        if e["iteration_id"] == iteration_id
+    )
+
+
+def _previous(ctx, state_root, plan):
+    """Resolve the previous iteration (S0 steps 11 and 12): ``(facts entry, previous projection)``.
+
+    ``--previous none`` and "not named" give an empty projection. An iteration the index names whose handoff folder is
+    not recorded cannot give one, so it is ``E-CLK-PREVIOUS-MISSING`` (never read as no previous iteration)."""
+    found = state.previous_iteration(state_root, plan["start"], ctx.args.previous)
+    empty = {"v": 1, "handoff": None, "stories": [], "bare_files": [], "warnings": []}
+    if found is None:
+        command = _command(ctx)
+        said = (
+            "The previous iteration is not named: no earlier iteration is recorded. To name it, start again with "
+            f"{command} --previous <handoff folder>, or with {command} --previous none."
+        )
+        ctx.values["escalations"] = [said]
+        entry = {
+            "from": "not-named",
+            "iteration_id": None,
+            "key": None,
+            "escalation": said,
+        }
+        return entry, empty
+    entry = {k: found[k] for k in ("from", "iteration_id", "key")}
+    if found["from"] == "none":
+        return entry, empty
+    handoff = _index_entry(state_root, found["iteration_id"]).get("handoff")
+    if not handoff:
+        raise state.StateError(
+            state.PREVIOUS_MISSING,
+            "the previous iteration has no handoff folder on record",
+            iteration=found["key"],
+        )
+    try:
+        mapping = json.loads(
+            (state_root / found["key"] / "mapping.json").read_text(encoding="utf-8")
+        )
+    except (OSError, ValueError):
+        raise state.StateError(
+            state.STATE_INVALID,
+            "cannot read the previous mapping.json",
+            iteration=found["key"],
+        ) from None
+    entry["handoff"] = handoff
+    return entry, inputs.previous_projection(handoff, mapping)
+
+
+@register("intake")
+def _intake(ctx):
+    """``intake``: S0 in the order of design 6, so that a run that should have stopped earlier writes nothing.
+
+    ``import_receipts`` runs inside the verb's own hold of ``<state_root>/writer.lock`` (the second of two: the first
+    covers the iteration key and the run folder, which need the lock before the run id exists). ``S0`` is recorded as
+    ended by the framework only when this handler returns, that is after every step has run."""
+    args = ctx.args
+    config = team_config.load(args.config, home=ctx.home)  # 1
+    source, pointer, raw = _team_copy(args, ctx.home, config)
+    if not clickup_api.token_present():  # 2: the value is never read here
+        raise _Stop("E-CLK-NO-TOKEN")
+    _needs_plan_skill(config, ctx)  # 3
+    plan = inputs.plan_projection(
+        args.plan_run, args.iteration
+    )  # 4: the intake test, shapes
+    if plan["end"] is None:
+        raise _Stop("E-CLK-NO-DUE-DATE")
+    state_root = state.check_state_root(config["state_root"])  # 5
+    iteration = {k: plan[k] for k in ("title", "start", "end")}
+    iteration.update(id=plan["iteration_id"], handoff=None, run=None)
+    ruling = _ruling(args, config)
+    with state.writer_lock(state_root, None, "intake"):
+        key = state.iteration_key(state_root, iteration, config["team_slug"], ruling)
+        run_dir = state.new_run(  # 6
+            state_root,
+            key,
+            state.make_run_id(state_root, key, ctx.utcnow()),
+            form="plan-run",
+            plan_hash=plan["plan_hash"],
+        )
+    ctx.take_lock(run_dir, "plan-run")
+    _put(run_dir / "config.lock.json", raw.decode("utf-8"))
+    facts = {
+        "v": 1,
+        "run": ctx.run_id,
+        "at": _iso(ctx.now()),
+        "flags": {
+            name: getattr(args, name)
+            for name in ("plan_run", "iteration", "previous", "config")
+        },
+        "team_file": {
+            "path": str(source),
+            "pointer": None if pointer is None else str(pointer),
+            "sha256": state.sha256(source),
+        },
+        "state_root": str(state_root),
+        "plan": {"run_dir": args.plan_run, "plan_hash": plan["plan_hash"]},
+        "env_differs": _env_differs(ctx.env, config),
+    }
+    _put_json(run_dir / "facts.json", facts)
+    ctx.outputs += ["config.lock.json", "facts.json"]
+
+    client = ctx.client()  # 7 and 8: reads only
+    token_user = (client.get_user().get("user") or {}).get("id")
+    if token_user is None:
+        raise _Stop("E-CLK-READ", step="intake", reason="bad_response")
+    if str(token_user) != str(config["people"][config["writer"]]["clickup_user_id"]):
+        raise _Stop("E-CLK-WRITER")
+    listed = _check_list(client, config)
+    roster = client.get_members(config["workspace_id"])
+    if not roster:
+        raise _Stop("E-CLK-CONFIG-INVALID", key="workspace_id")
+    _check_people(config, plan, roster)
+    due = due_ms(plan["end"], config["due_local_time"], plan["time_zone"])
+    facts.update(
+        token_user_id=token_user,
+        list=listed,
+        roster=sorted(roster),
+        iteration={
+            "id": plan["iteration_id"],
+            "key": key,
+            "title": plan["title"],
+            "start": plan["start"],
+            "end": plan["end"],
+            "time_zone": plan["time_zone"],
+            "due_ms": due,
+        },
+    )
+    _put_json(run_dir / "facts.json", facts)
+    _put_json(run_dir / "inputs" / "plan-projection.json", plan)  # 9
+    ctx.outputs.append("inputs/plan-projection.json")
+
+    own = {"id": plan["iteration_id"], "key": key}
+    with state.writer_lock(state_root, ctx.run_id, "intake"):
+        done = import_receipts(ctx, config, plan, own, state_root)  # 10
+        previous, projection = _previous(ctx, state_root, plan)  # 11
+    facts["previous"] = previous
+    _put_json(run_dir / "facts.json", facts)
+    _put_json(run_dir / "inputs" / "previous-projection.json", projection)  # 12
+    ctx.outputs.append("inputs/previous-projection.json")
+    return {"run": ctx.run_id, "key": key, **done, "previous": previous["from"]}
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
161a162,173
> def resolve(path=None, home=None):
>     """``(team file path, pointer path or None)`` of a file that ``load`` accepted.
> 
>     The team file path is the file whose bytes ``config.lock.json`` copies (never the pointer's). Call it after ``load``
>     has accepted the same ``path`` and ``home``; it follows the same one pointer level."""
>     first = Path(_expand(path or DEFAULT_PATH, home))
>     obj = _read(first, "config")
>     if obj.get("schema") != POINTER_SCHEMA:
>         return first, None
>     return Path(_expand(obj["config_path"], home)), first
> 
> 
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
191a192,207
> def test_resolve_names_the_file_load_read_and_the_pointer_in_front_of_it(tmp_path):
>     team = write(tmp_path, "team.json", raw())
>     assert config.resolve(team) == (team, None)
>     named = write(tmp_path, "p.json", pointer(team))
>     assert config.resolve(named) == (team, named)
>     write(tmp_path, "home-team.json", raw())
>     via_home = write(tmp_path, "h.json", pointer("~/home-team.json"))
>     assert config.resolve(via_home, home=tmp_path) == (
>         tmp_path / "home-team.json",
>         via_home,
>     )
>     (tmp_path / ".config/superclaude").mkdir(parents=True)
>     default = write(tmp_path / ".config/superclaude", "iteration-clickup.json", raw())
>     assert config.resolve(None, home=tmp_path) == (default, None)
> 
> 
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_driver.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_verb.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## FILE tests/skills/iteration_clickup/test_intake.py
```
"""The ``intake`` verb of ``scripts/iterclick.py`` (design 6 "S0 in order", 13.3 and 13.6, and 11.3).

Every case runs the verb through ``main`` (``verbs.VerbRunner``) on a made-up planning run, a temporary state root, a
temporary home and project folder, and the fake ClickUp transport, which serves only ``GET /user``, ``GET /list/{id}``,
``GET /team`` and, for an import, ``GET /task/{id}``. The runner asserts after every call that the fake saw no
``POST``, ``PUT`` or ``DELETE``; the cases here also pin the exact set of paths read. The token is a sentinel set inside
the test; no output file or line may hold it. Nothing reaches a real ClickUp, home folder, checkout or state folder.
"""

import json
import re
from contextlib import contextmanager
from pathlib import Path

import pytest
import yaml

from . import planrun
from .fake_clickup import FakeClickUp, Response
from .journal_kit import install_clock
from .loader import load_lib
from .runs import (
    EARLIER_KEY,
    FOUR,
    HANDOFF,
    OWN_KEY,
    THREE,
    WEB,
    entry_four,
    entry_three,
    task_route,
    team_file,
)
from .verbs import NOW, VerbRunner, iterclick, listing

inputs = load_lib("inputs")
state = load_lib("state")

TOKEN = "sentinel-made-up-token"
ITERATION_ID = planrun.ITERATION["id"]
# 2026-12-20 at 10:00 UTC, the due date of the published Iteration 4 (design 13.3)
DUE_MS = 1797760800000
OK_LINE = re.compile(
    r"ITERCLICK intake ok run=icu-sample-iteration-4-\d{8}-\d{4}(-\d+)? "
    r"key=sample-iteration-4 imported=(\d+) skipped=(\d+) unmatched=0 previous=(\S+)"
)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


# ---------------------------------------------------------------- the made-up world
def ana_team(team):
    """The team of ``planrun.SPEC`` (two people, Ana the approver) instead of the Iteration 4 team."""
    team["people"] = {
        "ana": {"clickup_user_id": 9000201, "aliases": ["Ana"]},
        "ben": {"clickup_user_id": 9000202, "aliases": ["Ben"]},
    }
    team["approver"] = team["writer"] = "ana"


def list_body(team, folder_id=None, statuses=None):
    words = (
        [team["status_open"], team["status_closed"]] if statuses is None else statuses
    )
    return {
        "id": team["list_id"],
        "name": "Example list",
        "folder": {"id": folder_id or team["folder_id"]},
        "statuses": [{"status": w, "type": "custom"} for w in words],
    }


def team_body(team, users=None):
    ids = users or [p["clickup_user_id"] for p in team["people"].values()]
    members = [{"user": {"id": uid}} for uid in ids]
    return {"teams": [{"id": team["workspace_id"], "members": members}]}


def good_routes(team):
    writer = team["people"][team["writer"]]["clickup_user_id"]
    return {
        ("GET", "/user"): {"user": {"id": writer}},
        ("GET", "/list/{list_id}"): list_body(team),
        ("GET", "/team"): team_body(team),
    }


class World:
    """A planning run, a team file, a state root and a runner whose fake ClickUp answers like a healthy workspace."""

    def __init__(
        self,
        tmp_path,
        capsys,
        *,
        plan_run=None,
        team=None,
        imports=(),
        receipts=(),
        routes=None,
        agent="project",
        driver="home",
        pointer=False,
    ):
        self.tmp_path = tmp_path
        self.state_root = tmp_path / "state"
        self.state_root.mkdir()
        self.plan_run = plan_run or planrun.build_iteration4_shaped(
            tmp_path / "plan-run"
        )
        self.team = team_file(self.state_root, imports)
        self.team["due_local_time"] = "10:00"
        if team:
            team(self.team)
        self.team_path = tmp_path / "team.json"
        self.team_path.write_text(json.dumps(self.team, indent=2), encoding="utf-8")
        self.config_arg = self.team_path
        if pointer:
            self.config_arg = tmp_path / "pointer.json"
            self.config_arg.write_text(
                json.dumps(
                    {
                        "schema": "iteration-clickup-pointer/1",
                        "config_path": str(self.team_path),
                    }
                ),
                encoding="utf-8",
            )
        found = [inputs.read_receipt(p, WEB) for p in receipts]
        fake = FakeClickUp(
            routes={**good_routes(self.team), **task_route(found), **(routes or {})}
        )
        self.runner = VerbRunner(tmp_path, capsys, fake=fake)
        self.fake = fake
        self.install("agents", f"{self.team['text_worker']}.md", agent)
        self.install("skills", self.team["planning_scripts"], driver)

    def install(self, folder, relative, where):
        """Put a made-up file under ``<where>/.claude/<folder>/``; ``where`` is ``project``, ``home`` or None."""
        if where is None:
            return
        root = {"project": self.runner.project_root, "home": self.runner.home}[where]
        path = root / ".claude" / folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("made up\n", encoding="utf-8")

    def go(self, *extra, config=True):
        argv = ["intake", "--plan-run", str(self.plan_run), "--iteration", ITERATION_ID]
        if config:
            argv += ["--config", str(self.config_arg)]
        return self.runner.run(*argv, *extra)

    @property
    def requests(self):
        return [(r["method"], r["path"]) for r in self.fake.requests]

    @property
    def index(self):
        return self.state_root / "iterations.jsonl"

    def run_dirs(self):
        return sorted(self.state_root.glob("*/runs/*"))

    def only_run(self):
        found = self.run_dirs()
        assert len(found) == 1, found
        return found[0]


def contract_of(plan_run):
    folder = Path(plan_run) / "clickup"
    assert [p.name for p in folder.iterdir()] == ["return-contract.yaml"]
    return yaml.safe_load((folder / "return-contract.yaml").read_text("utf-8"))


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def said(done):
    """``ITERCLICK intake <status> code=<code>``: the extra fields of the line are not compared."""
    return " ".join(done.line.split()[:4])


def no_listing(world):
    """No request of the verb is a listing of tasks (``GET /team/{id}/task``)."""
    assert not [p for _, p in world.requests if re.match(r"^/team/[^/]+/task", p)]


def stopped(
    world, done, code, *, status="stop", worker="failed", reason=None, outcome="stopped"
):
    """A stop with the exact code and exit, its block and its contract row, and no listing made."""
    assert said(done) == f"ITERCLICK intake {status} code={code}"
    assert done.code == exit_of(code)
    assert done.block["stop"] == code and done.block["outcome"] == outcome
    contract = contract_of(world.plan_run)
    assert (contract["worker_status"], contract["reason"]) == (worker, reason or code)
    assert contract["iteration_clickup_return"] == done.block
    no_listing(world)
    assert {m for m, _ in world.requests} <= {"GET"}


def recorded_stop(world, code):
    """A stop after the run folder was made: state.json holds the stop and S0 is not ended; no lock is left."""
    folder = world.only_run()
    current = state.read_state(folder)
    assert current["stop"]["code"] == code and current["stop"]["step"] == "S0"
    assert current["steps"]["S0"]["ended"] is False
    assert not (folder / "run.lock").exists()
    assert not (world.state_root / "writer.lock").exists()
    return folder


def nothing_written(world, before):
    assert listing(world.state_root) == before
    assert world.requests == []


# ---------------------------------------------------------------- a start that goes through
def test_a_start_that_passes_makes_the_run_folder_with_every_s0_file(tmp_path, capsys):
    world = World(tmp_path, capsys)
    done = world.go()
    match = OK_LINE.fullmatch(done.line)
    assert done.code == 0 and match and match.group(2, 3, 4) == ("0", "0", "not-named")
    assert done.block_text == ""  # a start that ends well prints no block
    folder = world.only_run()
    assert folder.parent.parent.name == OWN_KEY and folder.name in done.line
    files = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
    assert files == {
        "run.lock",
        "state.json",
        "record.md",
        "config.lock.json",
        "facts.json",
        "inputs/plan-projection.json",
        "inputs/previous-projection.json",
    }
    assert {p.name for p in folder.iterdir() if p.is_dir()} == {
        "inputs",
        "live",
        "prompts",
        "status",
    }
    # config.lock.json is a byte copy of the team file
    assert (folder / "config.lock.json").read_bytes() == world.team_path.read_bytes()
    # exactly three reads, all GET, in the order of design 6
    assert world.requests == [
        ("GET", "/user"),
        ("GET", f"/list/{world.team['list_id']}"),
        ("GET", "/team"),
    ]
    assert not (world.state_root / "writer.lock").exists()
    assert not (world.plan_run / "clickup").exists()  # no contract before finish


def test_the_run_records_s0_ended_its_files_and_the_lock_it_made(tmp_path, capsys):
    world = World(tmp_path, capsys)
    world.go()
    folder = world.only_run()
    current = state.read_state(folder)
    plan = json.loads((folder / "inputs" / "plan-projection.json").read_text("utf-8"))
    assert (current["form"], current["iteration_key"], current["stop"]) == (
        "plan-run",
        OWN_KEY,
        None,
    )
    assert current["plan_hash"] == plan["plan_hash"] == inputs.plan_hash(world.plan_run)
    step = current["steps"]["S0"]
    assert step["ended"] is True
    assert set(step["outputs"]) == {
        "config.lock.json",
        "facts.json",
        "inputs/plan-projection.json",
        "inputs/previous-projection.json",
    }
    assert "intake ok step=S0" in (folder / "record.md").read_text("utf-8")
    held = json.loads((folder / "run.lock").read_text("utf-8"))
    assert (held["verb"], held["form"], held["run"]) == (
        "intake",
        "plan-run",
        folder.name,
    )
    assert json.loads(
        (folder / "inputs" / "previous-projection.json").read_text("utf-8")
    ) == {
        "v": 1,
        "handoff": None,
        "stories": [],
        "bare_files": [],
        "warnings": [],
    }


def test_facts_hold_what_s0_found(tmp_path, capsys):
    world = World(tmp_path, capsys)
    world.go()
    facts = json.loads((world.only_run() / "facts.json").read_text("utf-8"))
    writer = world.team["people"][world.team["writer"]]["clickup_user_id"]
    assert facts["flags"] == {
        "plan_run": str(world.plan_run),
        "iteration": ITERATION_ID,
        "previous": None,
        "config": str(world.team_path),
    }
    assert facts["team_file"] == {
        "path": str(world.team_path),
        "pointer": None,
        "sha256": state.sha256(world.team_path),
    }
    assert facts["state_root"] == str(world.state_root.resolve())
    assert facts["token_user_id"] == writer
    assert facts["list"] == {
        "id": world.team["list_id"],
        "name": "Example list",
        "folder_id": world.team["folder_id"],
        "statuses": ["to do", "Closed"],
        "department_on_list": None,
    }
    assert facts["roster"] == sorted(
        p["clickup_user_id"] for p in world.team["people"].values()
    )
    assert facts["plan"] == {
        "run_dir": str(world.plan_run),
        "plan_hash": inputs.plan_hash(world.plan_run),
    }
    assert facts["iteration"] == {
        "id": ITERATION_ID,
        "key": OWN_KEY,
        "title": planrun.ITERATION["title"],
        "start": planrun.ITERATION["start"],
        "end": planrun.ITERATION["end"],
        "time_zone": "UTC",
        "due_ms": facts["iteration"]["due_ms"],
    }
    assert facts["previous"]["from"] == "not-named" and facts["env_differs"] == []
    assert facts["at"] == "2026-12-11T14:40:00Z" and NOW == 1_797_000_000.0


def test_a_pointer_file_is_followed_and_the_copy_is_of_the_target(tmp_path, capsys):
    world = World(tmp_path, capsys, pointer=True)
    assert world.go().code == 0
    folder = world.only_run()
    assert (folder / "config.lock.json").read_bytes() == world.team_path.read_bytes()
    facts = json.loads((folder / "facts.json").read_text("utf-8"))
    assert facts["team_file"]["path"] == str(world.team_path)
    assert facts["team_file"]["pointer"] == str(world.config_arg)
    assert facts["flags"]["config"] == str(world.config_arg)


@pytest.mark.parametrize("where", ["project", "home"])
def test_the_worker_agent_counts_in_either_of_its_two_places(tmp_path, capsys, where):
    assert World(tmp_path, capsys, agent=where).go().code == 0


@pytest.mark.parametrize("where", ["home", "project"])
def test_the_planning_driver_counts_in_either_of_its_two_places(
    tmp_path, capsys, where
):
    assert World(tmp_path, capsys, driver=where).go().code == 0


def test_env_differs_names_the_variables_that_are_set_and_differ_and_never_their_values(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys)
    monkeypatch.setenv("CLICKUP_WORKSPACE_ID", "someone-elses-workspace")
    monkeypatch.setenv("CLICKUP_LIST_IDS", f" {world.team['list_id']} ")  # the same
    monkeypatch.setenv("CLICKUP_MAX_PAGES", "7")
    world.go()
    text = (world.only_run() / "facts.json").read_text("utf-8")
    assert json.loads(text)["env_differs"] == [
        "CLICKUP_WORKSPACE_ID",
        "CLICKUP_MAX_PAGES",
    ]
    assert "someone-elses-workspace" not in text and '"7"' not in text


# ---------------------------------------------------------------- the due date (design 13.3)
def due_world(tmp_path, capsys, end, zone, due, start="2026-12-07"):
    iteration = {**planrun.ITERATION, "start": start, "end": end}
    run = planrun.build_planning_run(tmp_path / "plan-run", planrun.SPEC, iteration)
    planrun.edit_json(run, "config.lock.json", lambda d: d.update(time_zone=zone))

    def team(config):
        ana_team(config)
        config["due_local_time"] = due

    return World(tmp_path, capsys, plan_run=run, team=team)


def due_in_facts(world):
    return json.loads((world.only_run() / "facts.json").read_text("utf-8"))[
        "iteration"
    ]["due_ms"]


def test_the_due_date_of_2026_12_20_at_10_00_utc_is_1797760800000(tmp_path, capsys):
    world = due_world(tmp_path, capsys, "2026-12-20", "UTC", "10:00")
    assert world.go().code == 0
    assert due_in_facts(world) == DUE_MS


def test_the_due_date_of_2026_12_20_at_04_00_in_chicago_is_the_same_moment(
    tmp_path, capsys
):
    world = due_world(tmp_path, capsys, "2026-12-20", "America/Chicago", "04:00")
    assert world.go().code == 0
    assert due_in_facts(world) == DUE_MS


@pytest.mark.parametrize(
    ("end", "due", "why"),
    [
        ("2027-03-14", "02:30", "a time the clock change skips"),
        ("2027-11-07", "01:30", "a time that occurs twice"),
    ],
)
def test_a_daylight_saving_gap_or_overlap_time_is_refused_naming_due_local_time(
    tmp_path, capsys, end, due, why
):
    world = due_world(tmp_path, capsys, end, "America/Chicago", due, start="2027-03-01")
    done = world.go()
    assert said(done) == "ITERCLICK intake stop code=E-CLK-CONFIG-INVALID", why
    assert "key=due_local_time" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    recorded_stop(world, "E-CLK-CONFIG-INVALID")
    assert not (world.only_run() / "inputs" / "plan-projection.json").exists()


def test_the_time_next_to_a_clock_change_is_not_refused(tmp_path, capsys):
    world = due_world(
        tmp_path, capsys, "2027-03-14", "America/Chicago", "03:30", "2027-03-01"
    )
    assert world.go().code == 0
    assert due_in_facts(world) == 1_805_013_000_000  # 03:30 CDT is 08:30 UTC


def test_due_ms_reads_the_zone_and_refuses_an_unknown_one():
    assert iterclick.due_ms("2026-12-20", "10:00", "UTC") == DUE_MS
    assert iterclick.due_ms("2026-12-20", "04:00", "America/Chicago") == DUE_MS
    for zone in ("Nowhere/Place", "America", "../etc/passwd"):
        with pytest.raises(inputs.InputError) as caught:
            iterclick.due_ms("2026-12-20", "10:00", zone)
        assert caught.value.code == "E-CLK-PLAN-SHAPE"


# ---------------------------------------------------------------- one case per S0 stop
def test_no_team_file_is_config_missing_and_the_contract_is_skipped(tmp_path, capsys):
    world = World(tmp_path, capsys)
    world.team_path.unlink()
    before = listing(world.state_root)
    done = world.go()
    stopped(
        world, done, "E-CLK-CONFIG-MISSING", reason="config_missing", outcome="skipped"
    )
    nothing_written(world, before)


def test_the_default_team_file_path_is_looked_for_in_the_given_home(tmp_path, capsys):
    world = World(tmp_path, capsys)
    done = world.go(config=False)
    stopped(
        world, done, "E-CLK-CONFIG-MISSING", reason="config_missing", outcome="skipped"
    )
    assert (world.runner.home / ".config").exists() is False  # nothing was made there


def test_a_team_file_that_breaks_a_rule_is_config_invalid_naming_the_key(
    tmp_path, capsys
):
    world = World(tmp_path, capsys, team=lambda t: t.update(priority=9))
    before = listing(world.state_root)
    done = world.go()
    assert "key=priority" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    nothing_written(world, before)


def test_no_token_is_a_skipped_contract(tmp_path, capsys, monkeypatch):
    world = World(tmp_path, capsys)
    monkeypatch.delenv("CLICKUP_API_TOKEN")
    before = listing(world.state_root)
    done = world.go()
    stopped(world, done, "E-CLK-NO-TOKEN", reason="no_token", outcome="skipped")
    nothing_written(world, before)
    monkeypatch.setenv("CLICKUP_API_TOKEN", "   ")  # only blanks is not a token
    assert said(world.go()) == "ITERCLICK intake stop code=E-CLK-NO-TOKEN"


def test_no_copy_of_the_worker_agent_is_needs_plan_skill(tmp_path, capsys):
    world = World(tmp_path, capsys, agent=None)
    before = listing(world.state_root)
    done = world.go()
    assert "missing=worker-agent" in done.line
    stopped(world, done, "E-CLK-NEEDS-PLAN-SKILL")
    nothing_written(world, before)


def test_no_planning_driver_is_needs_plan_skill(tmp_path, capsys):
    world = World(tmp_path, capsys, driver=None)
    before = listing(world.state_root)
    done = world.go()
    assert "missing=planning-driver" in done.line
    stopped(world, done, "E-CLK-NEEDS-PLAN-SKILL")
    nothing_written(world, before)


def test_the_lookups_read_the_given_folders_and_not_the_working_directory(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys, agent=None, driver=None)
    # a checkout-style .claude in the working directory must not satisfy the lookup
    cwd = tmp_path / "cwd"
    (cwd / ".claude" / "agents").mkdir(parents=True)
    (cwd / ".claude" / "agents" / f"{world.team['text_worker']}.md").write_text(
        "x", "utf-8"
    )
    monkeypatch.chdir(cwd)
    assert said(world.go()) == "ITERCLICK intake stop code=E-CLK-NEEDS-PLAN-SKILL"


def test_a_planning_run_that_fails_the_intake_test_is_plan_not_ready(tmp_path, capsys):
    world = World(tmp_path, capsys)
    planrun.edit_json(
        world.plan_run, "plan/map.json", lambda d: d.update(note="x"), approve=False
    )
    before = listing(world.state_root)
    done = world.go()
    assert "detail=plan_approved" in done.line
    stopped(world, done, "E-CLK-PLAN-NOT-READY")
    nothing_written(world, before)


def test_a_planning_file_with_an_unknown_shape_is_plan_shape(tmp_path, capsys):
    world = World(tmp_path, capsys)
    planrun.edit_json(
        world.plan_run, "plan/map.json", lambda d: d.update(schema="other/9")
    )
    before = listing(world.state_root)
    stopped(world, world.go(), "E-CLK-PLAN-SHAPE")
    nothing_written(world, before)


def test_a_planning_run_with_no_end_date_is_no_due_date_after_the_intake_test_passed(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    planrun.edit_json(world.plan_run, "facts.json", lambda d: d["iteration"].pop("end"))
    assert (
        inputs.intake_test(world.plan_run, ITERATION_ID) is None
    )  # the test accepts it
    before = listing(world.state_root)
    stopped(world, world.go(), "E-CLK-NO-DUE-DATE")
    nothing_written(world, before)


def test_the_planning_run_of_another_iteration_is_plan_not_ready(tmp_path, capsys):
    world = World(tmp_path, capsys)
    done = world.runner.run(
        "intake", "--plan-run", str(world.plan_run), "--iteration", "someone-else",
        "--config", str(world.team_path),
    )  # fmt: skip
    assert "detail=iteration_agrees" in done.line
    assert said(done) == "ITERCLICK intake stop code=E-CLK-PLAN-NOT-READY"


@pytest.mark.parametrize("fault", ["missing", "inside a checkout"])
def test_an_unusable_state_root_is_state_invalid_and_nothing_is_read(
    tmp_path, capsys, fault
):
    def team(config):
        if fault == "missing":
            config["state_root"] = str(tmp_path / "no-such-folder")
        else:
            (tmp_path / "checkout" / ".git").mkdir(parents=True)
            (tmp_path / "checkout" / "state").mkdir()
            config["state_root"] = str(tmp_path / "checkout" / "state")

    world = World(tmp_path, capsys, team=team)
    done = world.go()
    stopped(world, done, "E-CLK-STATE-INVALID")
    assert world.requests == []
    assert not list(tmp_path.glob("checkout/state/*"))


def test_a_401_on_the_user_read_is_auth(tmp_path, capsys):
    world = World(
        tmp_path, capsys, routes={("GET", "/user"): Response({"err": "no"}, 401)}
    )
    done = world.go()
    stopped(world, done, "E-CLK-AUTH")
    assert world.requests == [("GET", "/user")]
    recorded_stop(world, "E-CLK-AUTH")


def test_a_token_user_who_is_not_the_writer_is_writer(tmp_path, capsys):
    world = World(
        tmp_path, capsys, routes={("GET", "/user"): {"user": {"id": 9000202}}}
    )
    done = world.go()
    stopped(world, done, "E-CLK-WRITER")
    assert world.requests == [("GET", "/user")]  # before the list and before any import
    folder = recorded_stop(world, "E-CLK-WRITER")
    assert not (folder / "inputs" / "plan-projection.json").exists()


def test_a_list_in_another_folder_is_list(tmp_path, capsys):
    world = World(tmp_path, capsys)
    world.fake.routes[("GET", "/list/{list_id}")] = list_body(
        world.team, folder_id="9009999"
    )
    done = world.go()
    stopped(world, done, "E-CLK-LIST")
    recorded_stop(world, "E-CLK-LIST")


def test_a_list_that_cannot_be_read_is_list(tmp_path, capsys):
    world = World(
        tmp_path, capsys, routes={("GET", "/list/{list_id}"): Response({}, 404)}
    )
    stopped(world, world.go(), "E-CLK-LIST")


def test_a_status_closed_word_the_list_lacks_is_config_invalid_naming_the_key(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    world.fake.routes[("GET", "/list/{list_id}")] = list_body(
        world.team, statuses=["to do", "done"]
    )
    done = world.go()
    assert "key=status_closed" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    assert ("GET", "/team") not in world.requests
    recorded_stop(world, "E-CLK-CONFIG-INVALID")


def test_a_status_open_word_the_list_lacks_is_config_invalid_naming_the_key(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    world.fake.routes[("GET", "/list/{list_id}")] = list_body(
        world.team, statuses=["Closed"]
    )
    assert "key=status_open" in world.go().line


def test_a_person_with_a_task_whose_user_id_is_not_on_the_roster_is_config_invalid(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    wren = world.team["people"]["wren"]["clickup_user_id"]
    others = [
        p["clickup_user_id"]
        for p in world.team["people"].values()
        if p["clickup_user_id"] != wren
    ]
    world.fake.routes[("GET", "/team")] = team_body(world.team, users=others)
    done = world.go()
    assert "key=people.wren.clickup_user_id" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    recorded_stop(world, "E-CLK-CONFIG-INVALID")


def test_a_roster_the_workspace_does_not_give_is_config_invalid_naming_workspace_id(
    tmp_path, capsys
):
    world = World(tmp_path, capsys, routes={("GET", "/team"): {"teams": []}})
    assert "key=workspace_id" in world.go().line


def test_a_wrong_approver_is_config_invalid_naming_approver(tmp_path, capsys):
    world = World(tmp_path, capsys, team=lambda t: t.update(approver="rhea"))
    done = world.go()
    assert "key=approver" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    recorded_stop(world, "E-CLK-CONFIG-INVALID")


def test_a_person_with_a_task_and_no_people_entry_is_config_invalid_naming_the_key(
    tmp_path, capsys
):
    def team(config):
        del config["people"]["wren"]

    world = World(tmp_path, capsys, team=team)
    done = world.go()
    assert "key=people.wren" in done.line and "clickup_user_id" not in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    recorded_stop(world, "E-CLK-CONFIG-INVALID")


def test_a_second_key_waits_with_a_partial_contract_and_makes_no_run_folder(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    other = {
        "id": "other-id",
        "title": "Iteration 4",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(world.state_root, other, "sample")
    before = listing(world.state_root)
    index = world.index.read_bytes()
    done = world.go()
    assert said(done) == "ITERCLICK intake wait code=E-CLK-ITERATION-KEY"
    assert done.code == exit_of("E-CLK-ITERATION-KEY") == 5
    assert listing(world.state_root) == before and world.index.read_bytes() == index
    assert world.run_dirs() == [] and world.requests == []
    contract = contract_of(world.plan_run)
    assert contract["worker_status"] == "partial" and contract["reason"] is None
    assert contract["report_path"] is None
    block = done.block
    ruling = f"iteration-key {ITERATION_ID} {OWN_KEY}"
    assert block["waits"] == ["iteration-key ruling"] and block["run"] is None
    assert ruling in block["escalations"][0] and ruling in block["next"]
    assert contract["iteration_clickup_return"] == block
    assert not (world.state_root / "writer.lock").exists()


def test_a_missing_previous_mapping_is_previous_missing_and_the_run_stops_recorded(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    earlier = {
        "id": "earlier",
        "title": "Iteration 3",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(
        world.state_root, earlier, "sample"
    )  # in the index, no mapping.json
    done = world.go()
    assert "iteration=sample-iteration-3" in done.line
    stopped(world, done, "E-CLK-PREVIOUS-MISSING")
    recorded_stop(world, "E-CLK-PREVIOUS-MISSING")


def test_a_previous_folder_no_entry_names_is_previous_missing(tmp_path, capsys):
    world = World(tmp_path, capsys)
    done = world.go("--previous", str(tmp_path / "nobody-names-this"))
    stopped(world, done, "E-CLK-PREVIOUS-MISSING")
    recorded_stop(world, "E-CLK-PREVIOUS-MISSING")


def test_an_earlier_iteration_with_no_handoff_on_record_is_previous_missing(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    earlier = {
        "id": "earlier",
        "title": "Iteration 3",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(world.state_root, earlier, "sample")  # handoff None
    folder = world.state_root / EARLIER_KEY
    folder.mkdir()
    (folder / "mapping.json").write_text(
        json.dumps({"schema": state.MAP_SCHEMA}), "utf-8"
    )
    stopped(world, world.go(), "E-CLK-PREVIOUS-MISSING")


def test_a_ruling_by_someone_who_is_not_the_approver_is_refused_and_writes_nothing(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    other = {
        "id": "other-id",
        "title": "Iteration 4",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(world.state_root, other, "sample")
    before = listing(world.state_root)
    done = world.go(
        "--ruling", f"iteration-key {ITERATION_ID} {OWN_KEY}", "--source", "yes, that one",
        "--by", "rhea", "--channel", "chat", "--at", "2026-12-11T10:00:00Z",
    )  # fmt: skip
    stopped(world, done, "E-CLK-APPROVAL-REFUSED")
    assert listing(world.state_root) == before and world.run_dirs() == []


def test_a_ruling_from_the_approver_binds_the_key_and_the_run_goes_on(tmp_path, capsys):
    world = World(tmp_path, capsys)
    other = {
        "id": "other-id",
        "title": "Iteration 4",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(world.state_root, other, "sample")
    done = world.go(
        "--ruling", f"iteration-key {ITERATION_ID} {OWN_KEY}", "--source", "yes, that one",
        "--by", "ceri", "--channel", "chat", "--at", "2026-12-11T10:00:00Z",
        "--previous", "none",
    )  # fmt: skip
    assert OK_LINE.fullmatch(done.line) and done.code == 0
    last = [json.loads(x) for x in world.index.read_text("utf-8").splitlines()][-1]
    assert (last["ev"], last["iteration_id"], last["key"]) == (
        "iteration-key",
        ITERATION_ID,
        OWN_KEY,
    )
    assert (last["quoted"], last["by"], last["channel"]) == (
        "yes, that one",
        "ceri",
        "chat",
    )
    assert world.only_run().parent.parent.name == OWN_KEY


# ---------------------------------------------------------------- the locks
def test_a_writer_lock_held_by_another_run_stops_the_start_and_is_left_as_found(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    state.lock(
        world.state_root / "writer.lock", {"run": "icu-other-run", "verb": "derive"}
    )
    held = (world.state_root / "writer.lock").read_bytes()
    done = world.go()
    stopped(world, done, "E-CLK-RUN-LOCKED")
    assert (world.state_root / "writer.lock").read_bytes() == held
    assert world.run_dirs() == [] and not world.index.exists() and world.requests == []


def test_a_start_whose_run_folder_is_held_by_another_run_stops_and_leaves_its_lock(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys)
    assert (
        world.go().code == 0
    )  # a first run, whose run.lock is held (its invocation is not over)
    first = world.only_run()
    lock = (first / "run.lock").read_bytes()
    snapshot = (first / "state.json").read_bytes(), (first / "record.md").read_bytes()
    index = world.index.read_bytes()
    monkeypatch.setattr(
        state, "make_run_id", lambda *args, **kw: first.name
    )  # the same run id
    done = world.go()
    assert said(done) == "ITERCLICK intake stop code=E-CLK-RUN-LOCKED"
    assert (first / "run.lock").read_bytes() == lock
    assert (
        (first / "state.json").read_bytes(),
        (first / "record.md").read_bytes(),
    ) == snapshot
    assert world.index.read_bytes() == index and world.run_dirs() == [first]
    assert not (world.state_root / "writer.lock").exists()


def test_a_run_lock_the_verb_did_not_make_is_never_removed_by_it(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys)
    assert world.go().code == 0
    first = world.only_run()
    lock = (first / "run.lock").read_bytes()
    # the made folder comes back as the new run's folder: taking its run.lock fails and is a stop
    monkeypatch.setattr(state, "new_run", lambda *args, **kw: first)
    done = world.go()
    assert said(done) == "ITERCLICK intake stop code=E-CLK-RUN-LOCKED"
    assert (first / "run.lock").read_bytes() == lock
    assert (
        state.read_state(first)["stop"] is None
    )  # the held run's state was not touched


def test_the_run_lock_stays_after_a_start_that_ends_well_and_goes_after_a_stop(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    world.go()
    assert (
        world.only_run() / "run.lock"
    ).is_file()  # the invocation goes on to the next verb
    (tmp_path / "again").mkdir()
    refused = World(
        tmp_path / "again", capsys, routes={("GET", "/user"): Response({}, 401)}
    )
    refused.go()
    assert not (refused.only_run() / "run.lock").exists()


def test_import_runs_inside_the_verbs_own_writer_lock_and_the_lock_is_never_nested(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys, imports=[entry_four()], receipts=[FOUR])
    entries, holds = [], []
    real_lock, real_import = state.writer_lock, iterclick.import_receipts

    @contextmanager
    def spy(state_root, run_id, verb):
        entries.append((run_id, verb, (Path(state_root) / "writer.lock").exists()))
        with real_lock(state_root, run_id, verb) as owner:
            yield owner

    def import_spy(ctx, config, plan, own, state_root):
        held = json.loads((state_root / "writer.lock").read_text("utf-8"))
        holds.append((held["run"], held["verb"]))
        return real_import(ctx, config, plan, own, state_root)

    monkeypatch.setattr(state, "writer_lock", spy)
    monkeypatch.setattr(iterclick, "import_receipts", import_spy)
    done = world.go()
    assert OK_LINE.fullmatch(done.line)
    run_id = world.only_run().name
    # two holds, one after the other: the first fixes the key and makes the folder, the second imports
    assert entries == [(None, "intake", False), (run_id, "intake", False)]
    assert holds == [(run_id, "intake")]
    assert not (world.state_root / "writer.lock").exists()


def test_s0_is_recorded_ended_only_after_the_import_step_has_run(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys, imports=[entry_four()], receipts=[FOUR])

    def crash(*args, **kwargs):
        raise RuntimeError("the host went down")

    monkeypatch.setattr(iterclick, "import_receipts", crash)
    done = world.go()
    assert (done.code, done.line) == (1, "ITERCLICK intake stop reason=unexpected")
    folder = world.only_run()
    current = state.read_state(folder)
    assert current["steps"]["S0"]["ended"] is False and "intake ok" not in (
        folder / "record.md"
    ).read_text("utf-8")
    assert (
        not (folder / "run.lock").exists()
        and not (world.state_root / "writer.lock").exists()
    )
    assert (
        folder / "inputs" / "plan-projection.json"
    ).is_file()  # written before the import step


# ---------------------------------------------------------------- imports and the previous iteration
def test_both_receipts_import_and_the_earlier_iteration_becomes_the_previous_one(
    tmp_path, capsys
):
    world = World(
        tmp_path,
        capsys,
        imports=[entry_three(), entry_four()],
        receipts=[THREE, FOUR],
    )
    done = world.go()
    match = OK_LINE.fullmatch(done.line)
    assert done.code == 0 and match.group(2, 3, 4) == ("20", "0", "index")
    folder = world.only_run()
    assert [e["iteration_id"] for e in state.read_index(world.state_root)] == [
        ITERATION_ID,
        "iter-three",
    ]
    assert (world.state_root / OWN_KEY / "mapping.json").is_file()
    assert (world.state_root / EARLIER_KEY / "mapping.json").is_file()
    facts = json.loads((folder / "facts.json").read_text("utf-8"))
    assert facts["previous"] == {
        "from": "index",
        "iteration_id": "iter-three",
        "key": EARLIER_KEY,
        "handoff": str(HANDOFF / "iteration-3"),
    }
    projection = json.loads(
        (folder / "inputs" / "previous-projection.json").read_text("utf-8")
    )
    assert (
        projection["handoff"] == str(HANDOFF / "iteration-3") and projection["stories"]
    )
    assert any(
        s["clickup_id"] for s in projection["stories"]
    )  # joined to the previous items
    paths = [p for _, p in world.requests]
    assert paths[:3] == ["/user", f"/list/{world.team['list_id']}", "/team"]
    assert len(paths) == 3 + 20 and all(p.startswith("/task/") for p in paths[3:])
    assert {m for m, _ in world.requests} == {"GET"}


def test_a_second_start_imports_nothing_and_makes_its_own_run_folder(tmp_path, capsys):
    world = World(tmp_path, capsys, imports=[entry_four()], receipts=[FOUR])
    assert OK_LINE.fullmatch(world.go().line).group(2, 3) == ("17", "0")
    journal_bytes = (world.state_root / OWN_KEY / "journal.jsonl").read_bytes()
    index = world.index.read_bytes()
    reads = len(world.requests)
    done = world.go()
    assert OK_LINE.fullmatch(done.line).group(2, 3) == ("0", "17")
    assert (world.state_root / OWN_KEY / "journal.jsonl").read_bytes() == journal_bytes
    assert world.index.read_bytes() == index
    assert len(world.requests) == reads + 3  # the three S0 reads, no task read again
    assert len(world.run_dirs()) == 2 and done.line.split()[3].endswith("-2")


def test_the_previous_folder_a_flag_names_is_found_through_an_import(tmp_path, capsys):
    world = World(
        tmp_path, capsys, imports=[entry_three(), entry_four()], receipts=[THREE, FOUR]
    )
    done = world.go("--previous", str(HANDOFF / "iteration-3"))
    assert OK_LINE.fullmatch(done.line).group(4) == "flag"


def test_previous_none_is_recorded_as_none_and_projects_nothing(tmp_path, capsys):
    world = World(
        tmp_path, capsys, imports=[entry_three(), entry_four()], receipts=[THREE, FOUR]
    )
    done = world.go("--previous", "none")
    assert OK_LINE.fullmatch(done.line).group(4) == "none"
    facts = json.loads((world.only_run() / "facts.json").read_text("utf-8"))
    assert facts["previous"] == {"from": "none", "iteration_id": None, "key": None}
    projection = json.loads(
        (world.only_run() / "inputs" / "previous-projection.json").read_text("utf-8")
    )
    assert projection["stories"] == [] and projection["handoff"] is None


def test_no_flag_and_no_earlier_iteration_is_recorded_as_not_named_with_the_two_commands(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    assert OK_LINE.fullmatch(world.go().line).group(4) == "not-named"
    facts = json.loads((world.only_run() / "facts.json").read_text("utf-8"))
    said_text = facts["previous"]["escalation"]
    command = (
        f"/sc:iteration-clickup --plan-run {world.plan_run} --iteration {ITERATION_ID}"
    )
    assert (
        f"--config {world.team_path}" in said_text
        and "--previous <handoff folder>" in said_text
    )
    assert said_text.count("--previous") == 2 and "--previous none" in said_text
    assert command in said_text


# ---------------------------------------------------------------- the token and the reads
def test_only_get_requests_are_made_and_no_file_or_line_holds_the_token(
    tmp_path, capsys
):
    world = World(
        tmp_path, capsys, imports=[entry_three(), entry_four()], receipts=[THREE, FOUR]
    )
    done = world.go()
    assert done.code == 0
    assert {r["method"] for r in world.fake.requests} == {"GET"}
    assert world.fake.writes() == []
    assert all(r["has_auth"] for r in world.fake.requests)
    assert TOKEN not in done.out and TOKEN not in done.err
    for path in tmp_path.rglob("*"):
        if path.is_file():
            assert TOKEN.encode() not in path.read_bytes(), path


def test_a_stop_after_the_run_folder_was_made_holds_no_token_either(tmp_path, capsys):
    world = World(tmp_path, capsys, routes={("GET", "/user"): {"user": {"id": 1}}})
    done = world.go()
    assert said(done) == "ITERCLICK intake stop code=E-CLK-WRITER"
    assert TOKEN not in done.out + done.err
    for path in tmp_path.rglob("*"):
        if path.is_file():
            assert TOKEN.encode() not in path.read_bytes(), path


def test_the_intake_never_gives_the_client_a_write_entry():
    source = Path(iterclick.__file__).read_text("utf-8")
    assert ".allow(" not in source
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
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
