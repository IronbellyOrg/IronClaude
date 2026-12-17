61af9404a5b1e802e9412da7fec0b68fddd27547
Review one task for spec compliance.

Task brief: 
Depends on: Task 4, Task 14, Task 17, Task 20

Add `resume --run-id <id> [--config <path>] [--refresh] [--take-over --source "<quoted words>" --by <person id> --channel chat|relay [--relayed-by NAME] --at T]` and `status --run-id <id> [--config <path>]` to `SB/scripts/iterclick.py`, create the class B template `SB/templates/build/status.md`, and write `TD/test_resume_status.py`, from DESIGN section 6 ("What `--resume` recomputes", the start-form paragraph), section 3 (the flags) and section 14 (the `resume` paragraph). `resume` finds the run folder from the team file's `state_root` (the team file read only for `state_root`; `--config` must name the file the run started with), takes `run.lock` (or both locks with `--take-over`, recorded with the quoted words), compares the plan hash recorded at S0 with the planning run's current one (`E-CLK-PLAN-NOT-READY` when it differs), recomputes every recorded input hash, marks the first unfinished or stale step and every later step stale (with `--refresh`, from S1; the next `read` writes generation `<n+1>`), and prints `next=<verb>`; a state root with no run folder of that id is `E-CLK-RUN-NOT-FOUND`, a held lock `E-CLK-RUN-LOCKED`. Steps S5 to S8 are not built: `resume` never records an approval line or a ruling and never calls a write; when the next step would be S5, it prints `next=finish`. `status` rereads live state with GET calls only, lists each mapped task whose live assignee ids hold an id the preview did not plan (live drift, never planned for removal; N1), writes `status/<stamp>.md` (`<stamp>` is `yyyymmdd-hhmmss` UTC) from the template, prints the result block, and writes nothing else.

Acceptance criteria:
T21.AC1: `TD/test_resume_status.py` passes: a changed planning plan hash stops `resume` with `E-CLK-PLAN-NOT-READY`; a changed input file marks its step and every later one stale and `next` names the first; `--refresh` marks S1 stale; an unknown run id gives `E-CLK-RUN-NOT-FOUND`; `--take-over` without quoted words is a usage stop; `status` writes exactly one new file under `status/` and changes no other file (a before-and-after folder hash), and a `--resume` and a `--status` never write the planning run's contract; an assignee added after the preview by another tool is listed by `status` as live drift and no removal is planned (N1).
T21.AC2: The fake transport recorded only `GET` requests.
T21.AC3: Under E0 `uv run pytest TD/test_resume_status.py -q` and pinned ruff pass.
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
Start sha: 61af9404a5b1e802e9412da7fec0b68fddd27547
Diff against the start snapshot: # diff against the start snapshot 61af9404a5b1e802e9412da7fec0b68fddd27547 (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index 40160c8a5..d552ac357 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -646,6 +646,8 @@ VERBS = {}
 BLOCK_ON_OK = ("finish", "status")
 # The verbs that end an invocation: they release the run lock they hold (a stop releases it too).
 TERMINAL = ("finish", "status")
+# The verbs that change nothing in the run folder but their own report: no record line, no state.json entry, no result.md.
+READ_ONLY = ("status",)
 # Stops that a person fixes and then continues with ``--resume`` (the rest start a new run).
 RESUMABLE = frozenset(
     {
@@ -867,13 +869,16 @@ def _command(ctx):
     return " ".join(parts)
 
 
+def _resume_command(ctx):
+    config = getattr(ctx.args, "config", None) or ctx.start_flags().get("config")
+    return f"{COMMAND} --resume {ctx.run_id}" + (
+        f" --config {config}" if config else ""
+    )
+
+
 def _next(ctx, code):
-    flags = ctx.start_flags()
     if code in RESUMABLE and ctx.run_id:
-        config = getattr(ctx.args, "config", None) or flags.get("config")
-        return f"{COMMAND} --resume {ctx.run_id}" + (
-            f" --config {config}" if config else ""
-        )
+        return _resume_command(ctx)
     return _command(ctx)
 
 
@@ -961,7 +966,7 @@ def _conclude(ctx, status, stop, fields):
     else:
         shown = ({"code": code} if code else {}) | stop.fields
         exit_code = (_CODES[code]["exit"] or 2) if code else 1
-    if ctx.run_dir is not None:
+    if ctx.run_dir is not None and ctx.verb not in READ_ONLY:
         step = state.STEP_OF.get(ctx.verb)
         stopped = (
             {
@@ -993,7 +998,7 @@ def _conclude(ctx, status, stop, fields):
         block = state.result_block(values)
         if clickup_api.holds_token(line + block):
             raise ValueError("the output holds the token")
-        if ctx.run_dir is not None:
+        if ctx.run_dir is not None and ctx.verb not in READ_ONLY:
             state.write_result(ctx.run_dir, values)
         if ctx.form == "plan-run" and (status != "ok" or ctx.verb == "finish"):
             _write_contract(ctx, values)
@@ -1019,7 +1024,7 @@ def _unexpected(ctx):
     except Exception:
         block = ""
     if block:
-        if ctx.run_dir is not None:
+        if ctx.run_dir is not None and ctx.verb not in READ_ONLY:
             try:
                 state.write_result(ctx.run_dir, values)
             except Exception:
@@ -2882,6 +2887,348 @@ def _preview(ctx):
     }
 
 
+# --- the resume and status verbs (design 3, 6 and 14) ------------------------------------
+#
+# Both name their run by id. The team file, read only for its ``state_root``, says where
+# ``<state_root>/<iteration key>/runs/<run id>`` is, and it must be the very file the run started with (its bytes equal
+# the run's ``config.lock.json``). Neither goes through ``_prepare``: each finds its run, takes ``run.lock`` itself (or
+# both locks with ``--take-over``) and calls ``refuse_if_blocked``. ``resume`` makes no request at all. ``status`` makes
+# GET requests only and writes ``status/<stamp>.md`` and nothing else (``READ_ONLY``: no record line, no state.json entry,
+# no result.md). Neither writes the planning run's contract: the lock they take has the form ``resume`` or ``status``.
+
+_STEP_NAME = {
+    "S0": "intake",
+    "S1": "read",
+    "S2": "derive",
+    "S3": "texts",
+    "S4": "preview",
+    "S5": "approve",
+    "S6": "push",
+    "S7": "rollover",
+    "S8": "hand-made",
+    "S9": "finish",
+}
+# The verb that runs a step again. S5 to S8 are not built in this version, so a run goes from S4 to ``finish``.
+_STEP_VERB = {step: _STEP_NAME[step] for step in ("S0", "S1", "S2", "S3", "S4")}
+_NOT_BUILT = ("S5", "S6", "S7", "S8")
+_NO_APPROVALS = (
+    "approvals are not built in this version, so this preview is a report only"
+)
+
+
+def _find_run(ctx):
+    """The run folder of ``--run-id`` under the team file's state root, when the team file is the run's own."""
+    args = ctx.args
+    config = team_config.load(args.config, home=ctx.home)
+    if not state.RE_RUN_ID.fullmatch(args.run_id):
+        raise _Stop("E-CLK-RUN-NOT-FOUND")
+    state_root = state.check_state_root(config["state_root"])
+    found = [
+        p
+        for p in sorted(state_root.glob(f"*/runs/{args.run_id}"))
+        if not p.parent.parent.name.startswith("_") and (p / "state.json").is_file()
+    ]
+    if not found:
+        raise _Stop("E-CLK-RUN-NOT-FOUND")
+    source, _ = team_config.resolve(args.config, ctx.home)
+    try:
+        same = state.sha256(source) == state.sha256(found[0] / "config.lock.json")
+    except OSError:
+        same = False
+    if not same:  # a team file the run did not start with
+        raise _Stop("E-CLK-CONFIG-INVALID", key="config")
+    return found[0]
+
+
+def _lock_run(ctx, run_dir):
+    """Take ``run.lock`` as the first verb of this invocation; with ``--take-over``, move both locks first.
+
+    A held lock without ``--take-over`` is ``E-CLK-RUN-LOCKED`` and is left as it was found: nothing is attached and
+    nothing is written in the run. After a take-over this verb keeps ``run.lock`` and lets ``writer.lock`` go at once."""
+    args = ctx.args
+    ctx.run_id = args.run_id  # the block of a stop names the run
+    if not getattr(args, "take_over", False):
+        ctx.take_lock(run_dir, ctx.verb)
+        return
+    held = state.held_lock(run_dir / "run.lock")
+    owner = state.take_over(run_dir, args.source)
+    who = {"by": args.by, "channel": args.channel, "at": args.at}
+    if args.relayed_by:
+        who["relayed_by"] = args.relayed_by
+    state._append_record(
+        run_dir,
+        f"{state._iso(state._now())} take-over "
+        + " ".join(f"{k}={json.dumps(v, ensure_ascii=False)}" for k, v in who.items()),
+    )
+    if held is None:  # no run.lock was there to move
+        ctx.take_lock(run_dir, "resume")
+    else:
+        ctx.lock, ctx.form = owner, "resume"
+        ctx.attach(run_dir)
+    writer = run_dir.parents[2] / "writer.lock"
+    moved = state.held_lock(writer)
+    if moved and moved.get("verb") == "take-over" and moved.get("run") == ctx.run_id:
+        state.release(writer, owner)
+
+
+def _later_steps(current, first):
+    """``first`` and every later step that is recorded or required (the rule of ``state.stale``)."""
+    if first is None:
+        return []
+    return [
+        s
+        for s in state.STEPS[state.STEPS.index(first) :]
+        if s == first or s in current["steps"] or s in state.REQUIRED_STEPS
+    ]
+
+
+@register("resume")
+def _resume(ctx):
+    """``resume --run-id <id>``: find the run, take its lock, check the plan, mark what is stale, say what runs next.
+
+    It recomputes, never trusts a recorded end: the planning run's plan hash against the one S0 recorded
+    (``E-CLK-PLAN-NOT-READY`` when it differs) and every recorded input hash (``state.stale``). The first unfinished or
+    stale step and every later one are marked unfinished in ``state.json``; with ``--refresh`` the marks start at S1 and
+    the generation counter goes up, so the next ``read`` writes the next live generation. It makes no request, records no
+    approval or ruling and writes nothing in ClickUp. S3 is sent to ``texts --prepare`` and never to ``--check``: after a
+    ``preview`` the new files of S4 would look like foreign changes to a check. S5 to S8 are not built: from S4 on the
+    next verb is ``finish``."""
+    args = ctx.args
+    run_dir = _find_run(ctx)
+    _lock_run(ctx, run_dir)
+    refuse_if_blocked(ctx)
+    current = state.read_state(run_dir)
+    recorded, plan_run = current.get("plan_hash"), ctx.start_flags().get("plan_run")
+    if not (isinstance(recorded, str) and recorded and plan_run):
+        raise state.StateError(
+            state.STATE_INVALID, "the run holds no plan hash or planning run"
+        )
+    if inputs.plan_hash(plan_run) != recorded:
+        raise _Stop("E-CLK-PLAN-NOT-READY", condition="plan hash changed")
+    first = state.stale(run_dir)
+    if args.refresh and (first is None or state.STEPS.index(first) > 1):
+        first = "S1"
+    later = _later_steps(current, first)
+    # a step that never ran has no entry to mark: ``state.stale`` counts the required ones as unfinished already
+    marked = [s for s in later if (current["steps"].get(s) or {}).get("ended")]
+    if marked or args.refresh:
+        for step in marked:
+            current["steps"][step]["ended"] = False
+        if args.refresh:
+            current["gen"] = current.get("gen", 1) + 1
+        state._write_state(run_dir, current)
+    fields = {
+        "run": ctx.run_id,
+        "next": None if first is None else _STEP_VERB.get(first, "finish"),
+        "stale": ",".join(later) or None,
+    }
+    if first == "S3":
+        fields["mode"] = "prepare"
+    fields["refresh"] = bool(args.refresh)
+    if args.take_over:
+        fields["take_over"] = True
+    return fields
+
+
+def _optional_json(path):
+    try:
+        data = json.loads(Path(path).read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        return None
+    return data if isinstance(data, dict) else None
+
+
+def _known_assignees(run_dir, state_root):
+    """``{task id: assignee ids the run knew or planned}``, or None when there is no preview to compare with.
+
+    Union of the ids a mapping holds, the ids the preview planned for an item (``desired.json``) and the ids the live
+    snapshot the preview was built on showed (design 7: the value seen at preview)."""
+    desired = _optional_json(run_dir / "desired.json")
+    if desired is None or not (run_dir / "preview.json").is_file():
+        return None
+    known = {}
+
+    def add(task_id, ids):
+        known.setdefault(str(task_id), set()).update(str(i) for i in ids or [])
+
+    for folder in journal._iteration_folders(state_root):
+        for item in (journal._read_mapping(folder) or {}).get("items") or []:
+            if isinstance(item, dict) and item.get("clickup_id"):
+                add(item["clickup_id"], item.get("assignee_ids"))
+    for item in desired.get("items") or []:
+        mapped = item.get("mapping") or {}
+        if mapped.get("clickup_id"):
+            add(mapped["clickup_id"], (item.get("fields") or {}).get("assignees"))
+    snapshot = _optional_json(
+        run_dir / f"live/clickup-{desired.get('live_generation')}.json"
+    )
+    for row in (snapshot or {}).get("tasks") or []:
+        add(row["id"], row.get("assignee_ids"))
+    return known
+
+
+def _item_names(state_root):
+    """``{task id: "task alpha ceri"}`` for every item a mapping names."""
+    names = {}
+    for folder in journal._iteration_folders(state_root):
+        for item in (journal._read_mapping(folder) or {}).get("items") or []:
+            if isinstance(item, dict) and item.get("clickup_id"):
+                names[str(item["clickup_id"])] = " ".join(map(str, item["item_key"]))
+    return names
+
+
+def _status_counts(run_dir):
+    """The counts of the machine files the preview wrote (the ones a status can state exactly)."""
+    counts = {}
+    preview = _optional_json(run_dir / "preview.json")
+    if preview is not None:
+        counts["create"] = len(preview.get("rows") or [])
+        counts["unchanged"] = len(preview.get("unchanged") or [])
+    changes = _optional_json(run_dir / "changes.json")
+    if changes is not None:
+        kinds = [r.get("kind") for r in changes.get("rows") or []]
+        counts.update(
+            update=kinds.count("update-text"),
+            close=kinds.count("close"),
+            comment=kinds.count("comment"),
+        )
+    handmade = _optional_json(run_dir / "handmade.json")
+    if handmade is not None:
+        counts["handmade"] = sum(
+            len(r.get("offers") or []) for r in handmade.get("handmade") or []
+        )
+    return counts
+
+
+def _step_lines(current, later):
+    lines = []
+    for step in state.STEPS:
+        entry = current["steps"].get(step)
+        if step in _NOT_BUILT and entry is None:
+            word = "not built in this version"
+        elif step in later:
+            word = (
+                "not run yet"
+                if entry is None
+                else "started, not finished"
+                if not entry.get("ended")
+                else "finished, but an input changed, so it must run again"
+            )
+        else:
+            word = "finished"
+        lines.append(f"- {step} {_STEP_NAME[step]}: {word}")
+    return "\n".join(lines)
+
+
+@register("status")
+def _status(ctx):
+    """``status --run-id <id>``: read ClickUp again (GET requests only) and write ``status/<stamp>.md``, nothing else.
+
+    A mapped task whose live assignees hold an id that the preview neither planned nor saw is listed as live drift: this
+    skill never plans to remove it (design 7, N1). With no preview yet there is nothing to compare, and the file says so."""
+    run_dir = _find_run(ctx)
+    _lock_run(ctx, run_dir)
+    refuse_if_blocked(ctx)
+    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
+    facts = _run_file(run_dir, "facts.json")
+    current = state.read_state(run_dir)
+    state_root = state.check_state_root(config["state_root"])
+    client = ctx.client()
+    rows = _read_listing(client, config, _search_scope(config, state_root))
+    listed = len(rows)
+    mapped = journal._mapped_ids(state_root, {})
+    _read_mapped(client, rows, mapped)
+    known, names = _known_assignees(run_dir, state_root), _item_names(state_root)
+    drift = []
+    if known is not None:
+        for task_id, row in sorted(rows.items()):
+            extra = [
+                str(i)
+                for i in row.get("assignee_ids") or []
+                if task_id in mapped
+                and task_id in known
+                and str(i) not in known[task_id]
+            ]
+            if extra:
+                drift.append((task_id, row, extra))
+    unreadable = sorted(
+        i for i, r in rows.items() if r["read"] in ("missing", "inaccessible")
+    )
+    first = state.stale(run_dir)
+    later = _later_steps(current, first)
+    if drift:
+        drift_text = "\n".join(
+            f"- {previews.one_line(row.get('name'))} ({names.get(task_id, 'task')}, "
+            f"{row.get('url') or task_id}) has assignee id {', '.join(extra)} that the preview did not plan. "
+            "It is left alone: this skill never plans to remove an assignee."
+            for task_id, row, extra in drift
+        )
+    elif known is None:
+        drift_text = "There is no preview yet, so there is nothing to compare with."
+    else:
+        drift_text = "None."
+    reads = [r["read"] for r in rows.values()]
+    live = (
+        f"{previews.plural(listed, 'task')} listed in the lists searched; "
+        f"{previews.plural(reads.count('direct'), 'mapped task')} read by id; "
+        f"{previews.plural(len(unreadable), 'mapped task')} that could not be read."
+    )
+    verb = _STEP_VERB.get(first, "finish") if first else None
+    if first is None:
+        outcome, waits, escalations = "complete", [], []
+    elif first == "S9" and any((current.get("codes") or {}).values()):
+        outcome, waits, escalations = (
+            "awaiting-approval",
+            ["preview approval"],
+            [_NO_APPROVALS.capitalize()],
+        )
+    else:
+        outcome, waits, escalations = "partial", [], []
+    ctx.values.update(
+        outcome=outcome,
+        waits=waits,
+        escalations=escalations,
+        counts=_status_counts(run_dir),
+        next=None if first is None else _resume_command(ctx),
+    )
+    stamp = ctx.utcnow().strftime("%Y%m%d-%H%M%S")
+    path = run_dir / "status" / f"{stamp}.md"
+    for number in range(2, 100):  # a status file is never overwritten
+        if not path.exists():
+            break
+        path = run_dir / "status" / f"{stamp}-{number}.md"
+    template = (state.SKILL_BASE / "templates" / "build" / "status.md").read_text(
+        encoding="utf-8"
+    )
+    iteration = (facts.get("iteration") or {}).get("title") or current["iteration_key"]
+    text = previews.fill(
+        template,
+        {
+            "RUN": ctx.run_id,
+            "ITERATION": previews.one_line(iteration),
+            "AT": _iso(ctx.now()),
+            "STEPS": _step_lines(current, later),
+            "LIVE": live,
+            "DRIFT": drift_text,
+            "UNREADABLE": "\n".join(
+                f"- task {i} ({rows[i]['read']})" for i in unreadable
+            )
+            or "None.",
+            "NEXT": f"The next verb is {verb}. Resume with: {_resume_command(ctx)}"
+            if verb
+            else "Every step has finished.",
+        },
+    )
+    path.parent.mkdir(exist_ok=True)
+    _put(path, text)
+    return {
+        "file": path.relative_to(run_dir).as_posix(),
+        "tasks": listed,
+        "drift": len(drift),
+        "unreadable": len(unreadable),
+    }
+
+
 def _check_usage(parser, args):
     """The usage stops that argparse cannot say (design 3): each one prints usage and writes nothing."""
     fail = parser.verb_parsers[args.verb].error
@@ -2902,8 +3249,11 @@ def _check_usage(parser, args):
         flag, given = "--take-over", args.take_over
     if flag:
         words = ("source", "by", "channel", "at")
-        if given and not all(getattr(args, name) for name in words):
+        if given and not all((getattr(args, name) or "").strip() for name in words):
             fail(f"{flag} needs --source, --by, --channel and --at")
+        if given and args.verb == "resume" and args.channel == "relay":
+            if not (args.relayed_by or "").strip():
+                fail("--channel relay needs --relayed-by")
         if not given and any(getattr(args, n) for n in (*words, "relayed_by")):
             fail(
                 f"--source, --by, --channel, --relayed-by and --at go only with {flag}"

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
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/parent-close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/preview.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/rollover.md
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/status.md
```
# Status of run {{RUN}}

Iteration: {{ITERATION}}. Read at {{AT}}. This file only reports. Nothing was written to ClickUp or GitHub, and no other file of the run was changed.

## Where each step stands

{{STEPS}}

## What ClickUp shows now

{{LIVE}}

## Assignees added since the preview

{{DRIFT}}

## Mapped tasks that could not be read

{{UNREADABLE}}

## Next

{{NEXT}}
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
## CHANGED-SINCE-START tests/skills/iteration_clickup/preview_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/runs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_derive.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_drift.py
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
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## FILE tests/skills/iteration_clickup/test_resume_status.py
```
"""The ``resume`` and ``status`` verbs of ``scripts/iterclick.py`` (design 3, 6 and 14, increment C-1).

Every case runs the verbs through ``main`` (``verbs.VerbRunner``) on a run folder that has really gone through S0 to S4:
the ``import``, ``read``, ``derive`` and ``preview`` verbs ran on the fake ClickUp, and S3 is recorded the way the text
verb records it (a filled ``texts.md`` and ``state.record``), because the worker that fills the text is outside these
tests. ``resume`` makes no request at all. ``status`` makes GET requests only and writes one new file under ``status/``
and nothing else. Neither writes the planning run's contract. Steps S5 to S8 are not built, so a run at S4 resumes to
``finish``. Every id, name and url is made up.
"""

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import pytest

from .fake_clickup import Response
from .journal_kit import install_clock
from .loader import load_lib
from .preview_kit import CERI, LISTING, TOKEN, Gh, ctask, made, make
from .runs import RUN_ID
from .verbs import NOW

api = load_lib("clickup_api")
state = load_lib("state")

SENTINEL = "worker_status: partial  # a contract an earlier start wrote\n"
STAMP = datetime.fromtimestamp(NOW, timezone.utc).strftime("%Y%m%d-%H%M%S")
EXTRA_USER = 9000299  # a ClickUp user another tool added; no team file holds it


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


# ---------------------------------------------------------------- builders
def tree(root):
    """Every file under ``root`` with the SHA-256 of its bytes."""
    return {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(Path(root).rglob("*"))
        if p.is_file()
    }


class World:
    """A run that went through S0 to S4, its team file, its fake ClickUp and the tasks the listing shows."""

    def __init__(self, kit, listed, team):
        self.kit, self.listed, self.team = kit, listed, team
        self.runner, self.run_dir = kit.runner, kit.run_dir
        self.fake, self.plan_run = kit.runner.fake, kit.run.plan_run
        self.state_root = kit.run.state_root

    def resume(self, *extra, config=True):
        argv = ["resume", "--run-id", RUN_ID, *extra]
        if config:
            argv += ["--config", str(self.team)]
        return self.runner.run(*argv)

    def status(self, *extra, config=True):
        argv = ["status", "--run-id", RUN_ID, *extra]
        if config:
            argv += ["--config", str(self.team)]
        return self.runner.run(*argv)

    def calls_since(self, before):
        return self.fake.requests[before:]

    def run_tree(self):
        return tree(self.run_dir)

    def steps(self):
        return state.read_state(self.run_dir)["steps"]

    def hold(self, name="run.lock", run=RUN_ID, verb="finish", form="plan-run"):
        """A lock another invocation holds (or left behind); returns its bytes."""
        path = self.run_dir / name if name == "run.lock" else self.state_root / name
        state.lock(path, {"run": run, "verb": verb, "form": form})
        return path.read_bytes()


def build(tmp_path, capsys):
    listed = []
    routes = {
        LISTING: lambda request: {"tasks": list(listed), "last_page": True},
        ("GET", "/task/{task_id}"): Response({"err": "Task not found"}, 404),
    }
    kit = make(tmp_path, capsys, routes=routes, gh=Gh(), snapshot=False)
    d, run = str(kit.run_dir), kit.runner.run
    assert run("import", "--run", d).code == 0
    assert run("read", "--run", d).code == 0
    assert kit.derive().code == 0
    ceri = kit.item(CERI)
    assert ceri["fields"]["assignees"] == [9000201]
    kit.own_journal(made(CERI, "task0302", ceri["name"], ceri["issues"], "ceri", None))
    listed.append(ctask("task0302", name=ceri["name"]))
    assert run("read", "--run", d).code == 0
    assert kit.derive().code == 0
    kit.fill()
    state.record(kit.run_dir, "texts", ["desired.json"], ["texts.md"], "ok", ended=True)
    assert kit.preview().code == 0
    (kit.run_dir / "run.lock").unlink()  # the invocation that built the run ended
    team = tmp_path / "team.json"
    team.write_bytes((kit.run_dir / "config.lock.json").read_bytes())
    contract = kit.run.plan_run / "clickup" / "return-contract.yaml"
    contract.parent.mkdir()
    contract.write_text(SENTINEL, encoding="utf-8")
    return World(kit, listed, team)


@pytest.fixture
def world(tmp_path, capsys):
    return build(tmp_path, capsys)


def contract_of(world):
    return (world.plan_run / "clickup" / "return-contract.yaml").read_text("utf-8")


# ---------------------------------------------------------------- resume: where it goes next
def test_a_run_with_nothing_stale_resumes_to_finish_and_makes_no_request(world):
    before = len(world.fake.requests)
    done = world.resume()
    assert done.code == 0, done.out
    assert done.line.startswith("ITERCLICK resume ok run=" + RUN_ID)
    assert " next=finish " in done.line and " stale=S9 " in done.line
    assert " refresh=false" in done.line and done.block is None
    assert world.calls_since(before) == []  # a resume makes no request at all
    held = state.held_lock(world.run_dir / "run.lock")
    assert (
        held["verb"] == "resume" and held["form"] == "resume"
    )  # kept for the next verbs


def test_steps_five_to_eight_are_not_built_so_a_finished_preview_goes_to_finish(world):
    steps = world.steps()
    assert [s for s in state.STEPS if s in steps] == ["S0", "S1", "S2", "S3", "S4"]
    assert all(steps[s]["ended"] for s in steps)
    assert state.stale(world.run_dir) == "S9"
    assert " next=finish " in world.resume().line


def test_a_changed_input_marks_its_step_and_every_later_one_stale(world):
    desired = world.run_dir / "desired.json"
    desired.write_text(desired.read_text("utf-8") + "\n", encoding="utf-8")
    assert state.stale(world.run_dir, every=True) == ["S3", "S4", "S9"]
    done = world.resume()
    assert done.code == 0, done.out
    assert " stale=S3,S4,S9 " in done.line
    steps = world.steps()
    assert [steps[s]["ended"] for s in ("S0", "S1", "S2")] == [True] * 3
    assert [steps[s]["ended"] for s in ("S3", "S4")] == [False] * 2
    assert (
        "S9" not in steps
    )  # a step that never ran gets no entry; stale() still counts it
    assert state.stale(world.run_dir, every=True) == ["S3", "S4", "S9"]


def test_a_stale_text_step_is_sent_to_texts_prepare_and_never_to_check(world):
    # after a preview, a check would see the new files of S4 as foreign changes (Task 20)
    desired = world.run_dir / "desired.json"
    desired.write_text(desired.read_text("utf-8") + "\n", encoding="utf-8")
    done = world.resume()
    assert " next=texts " in done.line and " mode=prepare " in done.line
    assert "check" not in done.line


@pytest.mark.parametrize(
    "name, first, verb",
    [
        ("inputs/previous-projection.json", "S1", "read"),
        ("live/clickup-2.json", "S2", "derive"),
        ("texts.md", "S4", "preview"),
    ],
)
def test_the_first_stale_step_names_the_verb_to_run(world, name, first, verb):
    path = world.run_dir / name
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    done = world.resume()
    assert done.code == 0, done.out
    assert f" next={verb} " in done.line
    assert state.stale(world.run_dir, every=True)[0] == first
    assert world.steps()[first]["ended"] is False


def test_a_run_whose_first_step_never_ended_goes_back_to_intake(tmp_path, capsys):
    kit = make(tmp_path, capsys, gh=Gh(), snapshot=False)
    team = tmp_path / "team.json"
    team.write_bytes((kit.run_dir / "config.lock.json").read_bytes())
    done = kit.runner.run("resume", "--run-id", RUN_ID, "--config", str(team))
    assert done.code == 0, done.out
    assert " next=intake " in done.line and " stale=S0,S1,S2,S3,S4,S9 " in done.line


def test_refresh_marks_s1_and_every_later_step_stale_and_the_next_read_writes_the_next_generation(
    world,
):
    gen = state.read_state(world.run_dir)["gen"]
    live = sorted(p.name for p in (world.run_dir / "live").iterdir())
    assert live == [
        "clickup-1.json",
        "clickup-2.json",
        "github-1.json",
        "github-2.json",
    ]
    done = world.resume("--refresh")
    assert done.code == 0, done.out
    assert " next=read " in done.line and " stale=S1,S2,S3,S4,S9 " in done.line
    assert " refresh=true" in done.line
    current = state.read_state(world.run_dir)
    assert current["gen"] == gen + 1
    assert current["steps"]["S0"]["ended"] is True
    assert [current["steps"][s]["ended"] for s in ("S1", "S2", "S3", "S4")] == [
        False
    ] * 4
    # the verbs of the same invocation find the lock the resume holds and write the next generation
    assert world.runner.run("read", "--run", str(world.run_dir)).code == 0
    assert (world.run_dir / "live" / "clickup-3.json").is_file()
    assert (world.run_dir / "live" / "github-3.json").is_file()
    assert (
        world.run_dir / "live" / "clickup-2.json"
    ).is_file()  # an earlier one is kept


def test_refresh_after_an_earlier_stale_step_keeps_the_earlier_start(world):
    path = world.run_dir / "inputs" / "previous-projection.json"
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    done = world.resume("--refresh")
    assert " next=read " in done.line and " stale=S1,S2,S3,S4,S9 " in done.line


# ---------------------------------------------------------------- resume: what stops it
def test_a_changed_planning_plan_hash_stops_with_plan_not_ready(world):
    (world.plan_run / "plan" / "map.json").write_text(
        (world.plan_run / "plan" / "map.json").read_text("utf-8") + "\n",
        encoding="utf-8",
    )
    steps = json.dumps(world.steps(), sort_keys=True)
    planning = tree(world.plan_run)
    before = len(world.fake.requests)
    done = world.resume()
    assert done.code == 4 and "code=E-CLK-PLAN-NOT-READY" in done.line
    assert "condition=plan_hash_changed" in done.line
    assert (
        done.block["outcome"] == "stopped"
        and done.block["stop"] == "E-CLK-PLAN-NOT-READY"
    )
    assert done.block["next"].startswith("/sc:iteration-clickup --plan-run ")
    assert json.dumps(world.steps(), sort_keys=True) == steps  # nothing was marked
    assert not (world.run_dir / "run.lock").exists()  # a stop releases the lock it took
    assert world.calls_since(before) == []
    assert (
        tree(world.plan_run) == planning
    )  # the contract file is not written, nor anything else


def test_an_unknown_run_id_is_run_not_found_and_nothing_is_written(world):
    root = tree(world.state_root)
    for run_id in ("icu-sample-iteration-4-20990101-0000", "../x", "icu-x"):
        done = world.runner.run(
            "resume", "--run-id", run_id, "--config", str(world.team)
        )
        assert done.code == 2 and "code=E-CLK-RUN-NOT-FOUND" in done.line, run_id
        assert done.block["run"] is None and done.block["stop"] == "E-CLK-RUN-NOT-FOUND"
    done = world.runner.run(
        "status", "--run-id", "icu-x-20990101-0000", "--config", str(world.team)
    )
    assert done.code == 2 and "code=E-CLK-RUN-NOT-FOUND" in done.line
    assert tree(world.state_root) == root


def test_another_team_file_than_the_one_the_run_started_with_is_refused(
    world, tmp_path
):
    other = tmp_path / "other.json"
    team = json.loads(world.team.read_text("utf-8"))
    team["people"]["wren"]["aliases"] = [*team["people"]["wren"]["aliases"], "Wren B"]
    other.write_text(json.dumps(team), encoding="utf-8")
    root = tree(world.state_root)
    for verb in ("resume", "status"):
        done = world.runner.run(verb, "--run-id", RUN_ID, "--config", str(other))
        assert done.code == 2 and "code=E-CLK-CONFIG-INVALID key=config" in done.line
    assert tree(world.state_root) == root


def test_take_over_without_the_quoted_words_is_a_usage_stop(world, capsys):
    root = tree(world.state_root)
    bad = [
        ["--take-over"],
        ["--take-over", "--source", "yes", "--by", "ceri", "--channel", "chat"],
        [
            "--take-over",
            "--source",
            "  ",
            "--by",
            "ceri",
            "--channel",
            "chat",
            "--at",
            "t",
        ],
        [
            "--take-over",
            "--source",
            "yes",
            "--by",
            "ceri",
            "--channel",
            "relay",
            "--at",
            "t",
        ],
        ["--source", "yes"],
    ]
    for extra in bad:
        done = world.resume(*extra)
        assert done.code == 2 and done.lines == [] and done.out == "", extra
        assert "usage" in done.err.lower(), extra
    assert tree(world.state_root) == root  # no lock, no record, nothing written


# ---------------------------------------------------------------- resume: the locks
def test_a_held_run_lock_without_take_over_is_run_locked_and_left_byte_for_byte(world):
    held = world.hold()
    before = tree(world.state_root)
    done = world.resume()
    assert done.code == 4 and "code=E-CLK-RUN-LOCKED" in done.line
    assert done.block["run"] == RUN_ID and done.block["outcome"] == "stopped"
    assert (
        world.run_dir / "run.lock"
    ).read_bytes() == held  # never removed, never changed
    assert (
        tree(world.state_root) == before
    )  # no record line, no state change, no result.md


def test_a_held_run_lock_is_left_alone_by_a_status_too(world):
    held = world.hold()
    before = tree(world.state_root)
    done = world.status()
    assert done.code == 4 and "code=E-CLK-RUN-LOCKED" in done.line
    assert (world.run_dir / "run.lock").read_bytes() == held
    assert tree(world.state_root) == before


def test_take_over_moves_both_locks_records_the_words_and_keeps_only_the_run_lock(
    world,
):
    world.hold()
    world.hold("writer.lock")
    done = world.resume(
        "--take-over",
        "--source",
        "yes, take it over, that session is gone",
        "--by",
        "ceri",
        "--channel",
        "chat",
        "--at",
        "a made-up time",
    )
    assert done.code == 0, done.out
    assert " take_over=true" in done.line and " next=finish " in done.line
    held = state.held_lock(world.run_dir / "run.lock")
    assert held["verb"] == "take-over" and held["form"] == "resume"
    assert not (world.state_root / "writer.lock").exists()
    record = (world.run_dir / "record.md").read_text("utf-8")
    assert "take-over moved=run.lock,writer.lock" in record
    assert "yes, take it over, that session is gone" in record
    assert 'by="ceri" channel="chat" at="a made-up time"' in record


def test_take_over_with_no_run_lock_takes_one_and_a_writer_lock_of_another_run_stays(
    world,
):
    held = world.hold("writer.lock", run="icu-other-20261201-0900", verb="derive")
    done = world.resume(
        "--take-over",
        "--source",
        "words",
        "--by",
        "ceri",
        "--channel",
        "relay",
        "--relayed-by",
        "the coordinator",
        "--at",
        "t",
    )
    assert done.code == 0, done.out
    assert state.held_lock(world.run_dir / "run.lock")["form"] == "resume"
    assert (world.state_root / "writer.lock").read_bytes() == held
    assert 'relayed_by="the coordinator"' in (world.run_dir / "record.md").read_text(
        "utf-8"
    )


def test_a_writer_lock_with_no_run_id_is_left_where_it_is(world):
    held = world.hold("writer.lock", run=None, verb="intake")
    world.hold()
    done = world.resume(
        "--take-over",
        "--source",
        "words",
        "--by",
        "ceri",
        "--channel",
        "chat",
        "--at",
        "t",
    )
    assert done.code == 0, done.out
    assert (world.state_root / "writer.lock").read_bytes() == held


# ---------------------------------------------------------------- a run that is blocked (Task 19)
@pytest.mark.parametrize("verb", ["resume", "status"])
def test_a_blocked_run_refuses_resume_and_status_with_the_same_code_and_cause(
    world, verb
):
    current = state.read_state(world.run_dir)
    current["blocked"] = {"code": "E-CLK-WORKER-STALLED", "cause": "install-changed"}
    state._write_state(world.run_dir, current)
    before = len(world.fake.requests)
    done = getattr(world, verb)()
    assert done.code == 4, done.out
    assert "code=E-CLK-WORKER-STALLED cause=install-changed" in done.line
    assert done.block["next"].startswith("/sc:iteration-clickup --plan-run ")
    assert "--resume" not in done.block["next"]
    assert not (world.run_dir / "run.lock").exists()
    assert world.calls_since(before) == []  # refused before any read
    assert list((world.run_dir / "status").iterdir()) == []


# ---------------------------------------------------------------- status
def test_status_writes_exactly_one_new_file_and_changes_no_other(world):
    before, before_state = world.run_tree(), tree(world.state_root)
    asked = len(world.fake.requests)
    done = world.status()
    assert done.code == 0, done.out
    after = world.run_tree()
    new = sorted(set(after) - set(before))
    assert new == [f"status/{STAMP}.md"]
    assert {
        k: v for k, v in after.items() if k in before
    } == before  # no other file changed
    assert [k for k in tree(world.state_root) if k not in before_state] == [
        f"{world.run_dir.relative_to(world.state_root).as_posix()}/{new[0]}"
    ]
    assert not (world.run_dir / "run.lock").exists()  # a status releases its lock
    assert re.fullmatch(r"\d{8}-\d{6}", STAMP)
    assert f" file=status/{STAMP}.md " in done.line + " "
    # GET requests only: the listing (and nothing a write)
    methods = {r["method"] for r in world.calls_since(asked)}
    assert methods == {"GET"}
    assert (world.fake.writes()) == []


def test_status_prints_the_result_block_and_writes_no_result_file(world):
    result = (world.run_dir / "result.md").exists()
    done = world.status()
    block = done.block
    assert set(block) == {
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
    }
    assert block["run"] == RUN_ID and block["step"] == "S4" and block["stop"] is None
    assert block["outcome"] == "awaiting-approval"
    assert block["waits"] == ["preview approval"]
    assert block["escalations"] == [
        "Approvals are not built in this version, so this preview is a report only"
    ]
    assert (
        block["next"]
        == f"/sc:iteration-clickup --resume {RUN_ID} --config {world.team}"
    )
    assert block["counts"]["create"] >= 1
    assert (world.run_dir / "result.md").exists() == result


def test_status_text_is_plain_and_names_every_step(world):
    done = world.status()
    assert done.code == 0
    text = (world.run_dir / "status" / f"{STAMP}.md").read_text("utf-8")
    assert text.startswith(f"# Status of run {RUN_ID}")
    assert "{{" not in text
    assert chr(0x2014) not in text and chr(0x2013) not in text
    for step in state.STEPS:
        assert f"- {step} " in text
    assert (
        "- S0 intake: finished" in text
        and "- S5 approve: not built in this version" in text
    )
    assert "- S9 finish: not run yet" in text
    assert "## Assignees added since the preview\n\nNone." in text
    assert "The next verb is finish." in text


def test_two_status_files_in_one_second_never_overwrite_each_other(world):
    assert world.status().code == 0
    assert world.status().code == 0
    names = sorted(p.name for p in (world.run_dir / "status").iterdir())
    assert names == [f"{STAMP}-2.md", f"{STAMP}.md"]


def test_status_makes_no_github_read(world):
    calls = len(world.runner.gh.calls)
    assert world.status().code == 0
    assert len(world.runner.gh.calls) == calls


def test_status_with_no_preview_says_there_is_nothing_to_compare(tmp_path, capsys):
    kit = make(
        tmp_path,
        capsys,
        routes={LISTING: {"tasks": [], "last_page": True}},
        gh=Gh(),
        snapshot=False,
    )
    team = tmp_path / "team.json"
    team.write_bytes((kit.run_dir / "config.lock.json").read_bytes())
    done = kit.runner.run("status", "--run-id", RUN_ID, "--config", str(team))
    assert done.code == 0, done.out
    text = (kit.run_dir / "status" / f"{STAMP}.md").read_text("utf-8")
    assert "There is no preview yet, so there is nothing to compare with." in text
    assert "- S0 intake: not run yet" in text


# ---------------------------------------------------------------- status: live drift (N1)
def test_an_assignee_another_tool_added_after_the_preview_is_listed_and_never_removed(
    world,
):
    ceri = next(t for t in world.listed if t["id"] == "task0302")
    ceri["assignees"] = [{"id": 9000201}, {"id": EXTRA_USER}]
    # a hand-made task that is not mapped gets an assignee too: it is not this skill's to report
    world.listed.append(
        ctask("task0399", name="Made by hand", assignees=[{"id": EXTRA_USER}])
    )
    held = {
        name: (world.run_dir / name).read_bytes()
        for name in ("preview.json", "changes.json", "handmade.json", "desired.json")
    }
    done = world.status()
    assert done.code == 0, done.out
    assert " drift=1 " in done.line + " "
    text = (world.run_dir / "status" / f"{STAMP}.md").read_text("utf-8")
    drift = text.split("## Assignees added since the preview\n\n")[1].split("\n\n## ")[
        0
    ]
    assert drift.count("\n- ") == 0 and drift.startswith("- ")
    assert "task alpha ceri" in drift and f"assignee id {EXTRA_USER}" in drift
    assert "https://app.clickup.com/t/task0302" in drift
    assert "task0399" not in text
    assert "never plans to remove an assignee" in drift
    # no removal is planned: the machine files are as the preview left them, and nothing was sent
    for name, data in held.items():
        assert (world.run_dir / name).read_bytes() == data
    assert world.fake.writes() == []


def test_an_assignee_the_preview_saw_or_planned_is_not_drift(world):
    done = world.status()
    assert " drift=0 " in done.line + " "
    # the planned person is Ceri; a second id the snapshot of the preview already showed is not new either
    snapshot = world.run_dir / "live" / "clickup-2.json"
    data = json.loads(snapshot.read_text("utf-8"))
    for row in data["tasks"]:
        if row["id"] == "task0302":
            row["assignee_ids"] = [9000201, EXTRA_USER]
    snapshot.write_text(json.dumps(data), encoding="utf-8")
    next(t for t in world.listed if t["id"] == "task0302")["assignees"] = [
        {"id": 9000201},
        {"id": EXTRA_USER},
    ]
    assert " drift=0 " in world.status().line + " "


def test_a_mapped_task_that_cannot_be_read_is_listed_not_counted_as_drift(world):
    world.listed.clear()
    done = world.status()
    assert done.code == 0, done.out
    assert " drift=0 unreadable=1" in done.line
    text = (world.run_dir / "status" / f"{STAMP}.md").read_text("utf-8")
    assert "- task task0302 (missing)" in text


# ---------------------------------------------------------------- the planning run's contract
def test_a_resume_and_a_status_never_write_the_planning_runs_contract(world):
    planning = tree(world.plan_run)
    assert world.resume().code == 0
    (world.run_dir / "run.lock").unlink()
    assert world.status().code == 0
    assert world.status().code == 0
    world.hold(verb="resume", form="resume")
    assert world.resume().code == 4  # a stop of a resume writes none either
    assert tree(world.plan_run) == planning
    assert contract_of(world) == SENTINEL


def test_a_resume_that_stops_on_a_changed_plan_leaves_the_contract_as_it_was(world):
    path = world.plan_run / "plan" / "map.json"
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    assert world.resume().code == 4
    assert contract_of(world) == SENTINEL


def test_the_verbs_after_a_resume_write_no_contract_either(world):
    assert world.resume("--refresh").code == 0
    assert world.runner.run("read", "--run", str(world.run_dir)).code == 0
    assert contract_of(world) == SENTINEL


# ---------------------------------------------------------------- the whole folder (guards against a second writer)
def test_resume_changes_only_state_and_the_record_when_nothing_is_stale(world):
    before = world.run_tree()
    assert world.resume().code == 0
    after = world.run_tree()
    changed = {k for k in after if before.get(k) != after[k]}
    assert (
        {"record.md", "run.lock"} <= changed <= {"record.md", "run.lock", "state.json"}
    )


def test_resume_does_not_touch_the_rest_of_the_state_root(world):
    before = tree(world.state_root)
    assert world.resume().code == 0
    after = tree(world.state_root)
    run = world.run_dir.relative_to(world.state_root).as_posix()
    assert {k for k in after if before.get(k) != after[k]} <= {
        f"{run}/record.md",
        f"{run}/run.lock",
        f"{run}/state.json",
    }


def test_the_status_template_is_class_b_with_plain_markers_only():
    path = state.SKILL_BASE / "templates" / "build" / "status.md"
    text = path.read_text("utf-8")
    assert not text.startswith("Status:")  # a class B template has no Status line
    assert sorted(set(re.findall(r"\{\{([A-Z_]+)\}\}", text))) == [
        "AT",
        "DRIFT",
        "ITERATION",
        "LIVE",
        "NEXT",
        "RUN",
        "STEPS",
        "UNREADABLE",
    ]
    assert chr(0x2014) not in text and chr(0x2013) not in text
```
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
