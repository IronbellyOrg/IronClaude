5183a4024720f65bf05deea8da578dbc76defb1e
Review one task for spec compliance.

Task brief: 
Depends on: Task 12, Task 14, Task 18

Add `texts --prepare --run <dir> [--retry]` and `texts --check --run <dir>` to `SB/scripts/iterclick.py` and write `TD/test_texts_verbs.py`, from DESIGN section 15 and section 11.2 (the worker rows). `--prepare` writes `prompts/clickup-text.md` (a replacement job gets `prompts/clickup-text-r2.md`, a new name), fills the class P prompt (an `@@` left is refused), writes the stub `texts.md` and its byte copy `texts-stub.md`, records the run folder's file listing and hashes, calls `lib/texts.py` `worker_step("prepare", ...)` with worker id `clickup-text-1` (`clickup-text-2` on the replacement) and, on `ok`, prints `ITERCLICK texts ok agent=<the agent name from the config's text_worker>`; a refusal stops with `E-CLK-WORKER-STALLED` and the cause and starts nothing. The input files it passes to the worker are `desired.json` and only those `handoff/features/<feature id>.md` files of the planning run that exist (I-1 writes none, see the Constraints; a feature file that does not exist is not passed, and the omission is recorded in `./artifacts/deviations.md`). `--retry` restores only the failing blocks' markers and names each failing rule in the replacement prompt. The session, not this verb, starts the worker. `--check` calls `worker_step("end", ...)` first (a cause `install-changed` stops at once and is recorded in `state.json` so every later verb refuses), then the foreign-change check (every file of the run folder except `texts.md` and `guard/`, the iteration's `journal.jsonl`, `mapping.json` and `rulings.tsv`, and `<state_root>/iterations.jsonl` equal what `--prepare` recorded, else cause `foreign-change` with the changed files named in `record.md` and left as found), then "the job ran" (a filled `texts.md` and a guard log with an allowed edit; a worker with no output is replaced once, then `E-CLK-WORKER-STALLED` cause `no-output`, or `guard-not-run` from the end mode), then `lib/texts.py` `check`; a first failure gives the failing blocks back once, a second is `E-CLK-TEXT-CHECK` naming the item and the rule; only a pass sets the stub's first line to `Status: complete`. The skill text never reads `texts.md` or the prompt; only these verb lines.

Acceptance criteria:
T19.AC1: `TD/test_texts_verbs.py` passes with the fake planning driver: `--prepare` prints the agent name of a non-default `text_worker`; a refusing driver stops S3 with its cause and no stub is left half written; `--check` on a correctly filled stub flips the first line, and on a stub with one bad block gives it back once and then `E-CLK-TEXT-CHECK`; `install-changed`, `guard-not-run` (from the driver's end mode) and the verb's own `foreign-change` and `no-output` each stop with `E-CLK-WORKER-STALLED`; `--retry` restores only the failing blocks; a run whose planning folder has no feature files passes only `desired.json`.
T19.AC2: The fake driver's recorded argv never holds the token, and the fake ClickUp records no request at all during `texts`.
T19.AC3: Under E0 `uv run pytest TD/test_texts_verbs.py TD/test_texts.py -q` and pinned ruff pass.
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
Start sha: 5183a4024720f65bf05deea8da578dbc76defb1e
Diff against the start snapshot: # diff against the start snapshot 5183a4024720f65bf05deea8da578dbc76defb1e (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index eee5b89e6..1639c9a34 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -709,6 +709,9 @@ class Context:
         self.values = {}
         self.line_status = "ok"
         self.exit_code = 0
+        # None: the step ends when the verb ends ``ok``. A verb that ends ``ok`` before its step is done (``texts
+        # --prepare``, a first ``texts --check`` that gives blocks back) sets False.
+        self.step_ended = None
 
     def utcnow(self):
         return datetime.fromtimestamp(self.now(), timezone.utc)
@@ -804,10 +807,22 @@ def _prepare(ctx):
     held = state.held_lock(run_dir / "run.lock")
     if held is None:
         ctx.take_lock(run_dir, state.read_state(run_dir).get("form") or "resume")
-        return
-    ctx.attach(run_dir)
-    ctx.lock = held
-    ctx.form = held.get("form") or ctx.form
+    else:
+        ctx.attach(run_dir)
+        ctx.lock = held
+        ctx.form = held.get("form") or ctx.form
+    refuse_if_blocked(ctx)
+
+
+def refuse_if_blocked(ctx):
+    """A run that ``texts --check`` found changed under it (``state.json`` key ``blocked``) refuses every later verb.
+
+    The person reinstalls and starts a new run, so the ``next`` of the block is the start command, never ``--resume``."""
+    blocked = state.read_state(ctx.run_dir).get("blocked")
+    if isinstance(blocked, dict) and blocked.get("code") in _CODES:
+        ctx.values["next"] = _command(ctx)
+        cause = blocked.get("cause")
+        raise _Stop(blocked["code"], **({"cause": cause} if cause else {}))
 
 
 def _execute(ctx):
@@ -965,6 +980,7 @@ def _conclude(ctx, status, stop, fields):
             ctx.inputs,
             ctx.outputs,
             "ok" if stop is None else status,
+            ended=ctx.step_ended if stop is None else None,
             note=note,
             stop=stopped,
         )
@@ -2220,6 +2236,436 @@ def _derive(ctx):
     }
 
 
+# --- the texts verbs (S3, design 15) -----------------------------------------------------
+#
+# texts --prepare writes, under the run folder, ``prompts/clickup-text.md`` (``-r2`` for the replacement job), ``texts.md``
+# (the stub) and its byte copy ``texts-stub.md``, then asks the planning skill's worker verb (through ``lib/texts.py``) to
+# start its guard, and only then records ``texts-prepared.json``:
+#   {v, run, job (1 or 2), worker_id, agent, prompt, inputs [absolute paths, desired.json first], omitted_features [ids],
+#    snapshot {files {relative path: sha256}, state {name: sha256}}, complete_sha256 (after a pass only)}
+# texts --check writes ``texts-failures.json`` when it gives blocks back once:
+#   {v, run, job, cause (check, no-output or guard-not-run), restore (blocks or all), failures [{key, rule, detail}]}
+# The session starts the worker; no verb here does. The skill text reads only the lines these verbs print.
+
+_WORKER_STALLED = "E-CLK-WORKER-STALLED"
+_TEXT_CHECK = "E-CLK-TEXT-CHECK"
+_STUB, _STUB_COPY = "texts.md", "texts-stub.md"
+_PREPARED, _FAILURES = "texts-prepared.json", "texts-failures.json"
+_PROMPT_FILES = ("prompts/clickup-text.md", "prompts/clickup-text-r2.md")
+_WORKER_IDS = ("clickup-text-1", "clickup-text-2")
+# the verbs' own bookkeeping: what ``--prepare`` records is every other file of the run folder, outside ``guard/``
+_BOOKKEEPING = frozenset(
+    {"state.json", "record.md", "result.md", "run.lock", _STUB, _PREPARED, _FAILURES}
+)
+# the words the planning skill's worker verb answers with (design 15) and this verb's own
+_INSTALL_CHANGED, _GUARD_NOT_RUN = "install-changed", "guard-not-run"
+_NO_OUTPUT, _FOREIGN_CHANGE, _PROMPT_MARKER = (
+    "no-output",
+    "foreign-change",
+    "prompt-marker",
+)
+_NAMED_FILES = 20
+
+
+def _stalled(cause, **fields):
+    return _Stop(_WORKER_STALLED, cause=cause, **fields)
+
+
+def _digest(path):
+    try:
+        return state.sha256(path)
+    except OSError:
+        return "absent"
+
+
+def _read_text(path):
+    try:
+        return Path(path).read_text(encoding="utf-8")
+    except (OSError, ValueError):
+        return None
+
+
+def _texts_desired(run_dir):
+    desired = _run_file(run_dir, "desired.json")
+    items = desired.get("items")
+    if not (
+        isinstance(items, list)
+        and items
+        and all(
+            isinstance(i, dict)
+            and isinstance(i.get("key"), list)
+            and isinstance(i.get("name"), str)
+            for i in items
+        )
+    ):
+        raise state.StateError(state.STATE_INVALID, "desired.json has no items")
+    return desired
+
+
+def _feature_files(facts, desired):
+    """``(paths, omitted ids)``: the planning run's ``handoff/features/<feature id>.md`` that exist, and the ids that have none.
+
+    The planning skill's first increment writes none of these files (design 12.6), so a missing file is the usual case
+    and is recorded, never an error."""
+    flags = facts.get("flags")
+    plan_run = flags.get("plan_run") if isinstance(flags, dict) else None
+    found, omitted = [], []
+    for item in desired["items"]:
+        if item["key"][0] != "feature":
+            continue
+        fid = item["key"][1]
+        path = None
+        if isinstance(fid, str) and _ID.fullmatch(fid) and plan_run:
+            path = Path(plan_run) / "handoff" / "features" / f"{fid}.md"
+        if path is not None and path.is_absolute() and path.is_file():
+            found.append(str(path))
+        else:
+            omitted.append(fid)
+    return found, omitted
+
+
+def _people_for_check(config, plan):
+    """``{person id: {name, aliases}}`` in the plan's order: the planning name, then the team file's aliases."""
+    planned = {p["id"]: p["name"] for p in plan.get("people") or []}
+    out = {}
+    for pid in [*planned, *(p for p in config["people"] if p not in planned)]:
+        aliases = list(config["people"].get(pid, {}).get("aliases", []))
+        name = planned.get(pid) or (aliases.pop(0) if aliases else None)
+        if name:
+            out[pid] = {"name": name, "aliases": aliases}
+    return out
+
+
+def _snapshot(run_dir, state_root, key):
+    """What ``--check`` compares: every file of the run folder but the verbs' own and ``guard/``, and the records of the
+    iteration and of the state root that a worker has no business with."""
+    files = {}
+    for folder, dirs, names in os.walk(run_dir):
+        rel_dir = Path(folder).relative_to(run_dir).as_posix()
+        if rel_dir == "guard":
+            dirs[:] = []
+            continue
+        for name in names:
+            rel = name if rel_dir == "." else f"{rel_dir}/{name}"
+            if rel not in _BOOKKEEPING:
+                files[rel] = _digest(Path(folder) / name)
+    outside = {
+        f"{key}/{name}": _digest(state_root / key / name)
+        for name in ("journal.jsonl", "mapping.json", "rulings.tsv")
+    }
+    outside["iterations.jsonl"] = _digest(state_root / "iterations.jsonl")
+    return {"files": files, "state": outside}
+
+
+def _changed(before, after):
+    out = []
+    for part in ("files", "state"):
+        old, new = before.get(part) or {}, after[part]
+        prefix = "" if part == "files" else "state:"
+        out += [prefix + n for n in sorted({*old, *new}) if old.get(n) != new.get(n)]
+    return out
+
+
+def _restore(filled, stub, keys):
+    """``stub`` with the fill markers of the blocks of ``keys`` put back; every other block keeps the worker's text.
+
+    A filled file whose text outside the markers is not the stub's cannot be split, so the whole stub comes back."""
+    frags = texts._fragments(filled, stub) if filled is not None else None
+    if frags is None:
+        return stub
+    pieces = texts._FILL_MARKER.split(stub)
+    markers = texts._FILL_MARKER.findall(stub)
+    blocks = [json.loads(h) for h in re.findall(r"(?m)^## (.*)$", stub)]
+    out = [pieces[0]]
+    for index, marker in enumerate(markers):
+        out.append(marker if blocks[index // 2] in keys else frags[index])
+        out.append(pieces[index + 1])
+    return "".join(out)
+
+
+def _prepared_record(run_dir):
+    data = None
+    text = _read_text(run_dir / _PREPARED)
+    if text is not None:
+        try:
+            data = json.loads(text)
+        except ValueError:
+            data = None
+    if not (isinstance(data, dict) and data.get("job") in (1, 2)):
+        raise state.StateError(
+            state.STATE_INVALID, "texts --prepare has not run for this run"
+        )
+    return data
+
+
+def _worker_runner(ctx):
+    return ctx.runner or subprocess.run
+
+
+def _jargon():
+    return json.loads(
+        (state.SKILL_BASE / "data" / "jargon.json").read_text(encoding="utf-8")
+    )
+
+
+def _texts_prepare(ctx):
+    run_dir, args = ctx.run_dir, ctx.args
+    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
+    facts = _run_file(run_dir, "facts.json")
+    desired = _texts_desired(run_dir)
+    try:
+        stub = texts.make_stub(desired)
+    except texts.TextError as error:
+        raise _plan_shape(str(error)) from None
+    job, failures, filled = 1, [], None
+    if args.retry:
+        before = _prepared_record(run_dir)
+        doc = _read_json_file(run_dir / _FAILURES)
+        if (
+            before["job"] != 1
+            or doc is None
+            or doc.get("job") != 1
+            or not doc["failures"]
+            or _read_text(run_dir / _STUB_COPY) != stub
+        ):
+            raise state.StateError(
+                state.STATE_INVALID,
+                "there is no first check to give back (run texts --prepare, then texts --check)",
+            )
+        job, failures = 2, doc["failures"]
+        if doc.get("restore") == "all":
+            filled = None
+        else:
+            keys = [f["key"] for f in failures if f["key"] is not None]
+            filled = _restore(_read_text(run_dir / _STUB), stub, keys)
+    found, omitted = _feature_files(facts, desired)
+    paths = [str(run_dir / "desired.json"), *found]
+    prompt_rel = _PROMPT_FILES[job - 1]
+    template = (
+        state.SKILL_BASE / "templates" / "prompts" / "prompt-clickup-text.md"
+    ).read_text(encoding="utf-8")
+    values = {
+        "STUB": str(run_dir / _STUB),
+        "INPUTS": "\n".join(f"- {p}" for p in paths),
+        "ITEM_COUNT": str(len(desired["items"])),
+        "RULES": texts.rules_text(_jargon()),
+        "TITLES": texts.data_block(desired),
+        "REPLACEMENT": texts.failure_notes(failures),
+    }
+    prompt = texts.fill_prompt(template, values)
+    if (
+        "@@" in prompt
+    ):  # a title or a path that holds a marker: nothing is written and no worker starts
+        raise _stalled(_PROMPT_MARKER)
+    _put(run_dir / prompt_rel, prompt)
+    _put(run_dir / _STUB_COPY, stub)
+    _put(run_dir / _STUB, stub if filled is None else filled)
+    if (
+        not args.retry and (run_dir / _FAILURES).exists()
+    ):  # a new job forgets an old check
+        _put_json(
+            run_dir / _FAILURES,
+            {"v": 1, "run": ctx.run_id, "job": 0, "failures": []},
+        )
+    ctx.inputs += [str(p) for p in paths]
+    ctx.outputs += [prompt_rel, _STUB, _STUB_COPY]
+    ctx.step_ended = False
+    worker_id = _WORKER_IDS[job - 1]
+    done = texts.worker_step(
+        "prepare",
+        "S3",
+        run_dir,
+        worker_id,
+        {
+            "prompt": run_dir / prompt_rel,
+            "stub": run_dir / _STUB,
+            "inputs": paths,
+            "root": ctx.project_root,
+        },
+        config,
+        runner=_worker_runner(ctx),
+        home=ctx.home,
+        project_root=ctx.project_root,
+    )
+    if not done["ok"]:
+        raise _stalled(done["cause"])
+    state_root = state.check_state_root(config["state_root"])
+    key = state.read_state(run_dir)["iteration_key"]
+    _put_json(
+        run_dir / _PREPARED,
+        {
+            "v": 1,
+            "run": ctx.run_id,
+            "job": job,
+            "worker_id": worker_id,
+            "agent": config["text_worker"],
+            "prompt": prompt_rel,
+            "inputs": paths,
+            "omitted_features": omitted,
+            "items": len(desired["items"]),
+            "state_root": str(state_root),
+            "iteration_key": key,
+            "snapshot": _snapshot(run_dir, state_root, key),
+        },
+    )
+    ctx.outputs.append(_PREPARED)
+    return {"agent": config["text_worker"]}
+
+
+def _read_json_file(path):
+    text = _read_text(path)
+    try:
+        data = json.loads(text) if text is not None else None
+    except ValueError:
+        data = None
+    ok = isinstance(data, dict) and isinstance(data.get("failures"), list)
+    return data if ok else None
+
+
+def _give_back(ctx, prepared, cause, failures, restore):
+    """The first failure of a job is given back once; the second stops the run."""
+    if prepared["job"] == 2:
+        if cause != "check":
+            raise _stalled(cause)
+        first = failures[0]
+        raise _Stop(
+            _TEXT_CHECK,
+            item="/".join(first["key"]) if first["key"] else None,
+            rule=first["rule"],
+            failures=len(failures),
+        )
+    _put_json(
+        ctx.run_dir / _FAILURES,
+        {
+            "v": 1,
+            "run": ctx.run_id,
+            "job": 1,
+            "cause": cause,
+            "restore": restore,
+            "failures": failures,
+        },
+    )
+    ctx.outputs.append(_FAILURES)
+    ctx.step_ended = False
+    blocks = {json.dumps(f["key"]) for f in failures}
+    given = {"result": "retry", "failing": len(blocks)}
+    return given if cause == "check" else {**given, "cause": cause}
+
+
+def _block_run(ctx, cause):
+    """Record in ``state.json`` that this run cannot go on, so every later verb of it refuses; then stop."""
+    current = state.read_state(ctx.run_dir)
+    current["blocked"] = {"code": _WORKER_STALLED, "cause": cause}
+    state._write_state(ctx.run_dir, current)
+    ctx.values["next"] = _command(ctx)
+    raise _stalled(cause)
+
+
+def _trusted_config(ctx, prepared):
+    """The team file copy of the run, or None when it is not the file ``--prepare`` saw (or cannot be read).
+
+    The planning driver is found through it, so a copy that changed is never used to find one."""
+    path = ctx.run_dir / "config.lock.json"
+    if _digest(path) != prepared["snapshot"]["files"].get("config.lock.json"):
+        return None
+    try:
+        return team_config.load(path, home=ctx.home)
+    except team_config.ConfigError:
+        return None
+
+
+def _texts_check(ctx):
+    run_dir = ctx.run_dir
+    # Only what the end call and the comparison need is read first: the verbs' own record, and the team file copy
+    # (through its hash). The files a worker could have changed are read after the comparison has named them.
+    prepared = _prepared_record(run_dir)
+    ctx.inputs += prepared["inputs"]
+    stub_path = run_dir / _STUB
+    state_root, key = Path(prepared["state_root"]), prepared["iteration_key"]
+    if prepared.get("complete_sha256") == _digest(stub_path) and not _changed(
+        prepared["snapshot"], _snapshot(run_dir, state_root, key)
+    ):  # a second check of a passed job, nothing else changed
+        ctx.step_ended = True
+        return {"result": "pass", "items": prepared["items"]}
+    config = _trusted_config(ctx, prepared)
+    ended = {"ok": True, "cause": ""}
+    if config is not None:
+        ended = texts.worker_step(
+            "end",
+            "S3",
+            run_dir,
+            prepared["worker_id"],
+            {},
+            config,
+            runner=_worker_runner(ctx),
+            home=ctx.home,
+            project_root=ctx.project_root,
+        )
+    cause = ended["cause"]
+    if cause == _INSTALL_CHANGED:
+        _block_run(ctx, cause)
+    changed = _changed(prepared["snapshot"], _snapshot(run_dir, state_root, key))
+    if changed:
+        named = json.dumps(changed[:_NAMED_FILES])
+        more = len(changed) - _NAMED_FILES
+        state._append_record(
+            run_dir,
+            f"{_iso(ctx.now())} texts {_FOREIGN_CHANGE} files={named}"
+            + (f" and {more} more" if more > 0 else ""),
+        )
+        raise _stalled(_FOREIGN_CHANGE, files=len(changed))
+    if config is None:  # the copy cannot be read although it is the one that was saved
+        raise state.StateError(state.STATE_INVALID, "config.lock.json cannot be read")
+    if not ended["ok"] and cause != _GUARD_NOT_RUN:
+        raise _stalled(cause)
+    desired = _texts_desired(run_dir)
+    plan = _run_file(run_dir, "inputs/plan-projection.json")
+    stub = _read_text(run_dir / _STUB_COPY)
+    if stub is None:
+        raise state.StateError(state.STATE_INVALID, "texts-stub.md cannot be read")
+    jargon, people = _jargon(), _people_for_check(config, plan)
+    filled = _read_text(stub_path)
+    judged = (
+        texts.check(filled, stub, desired, people, jargon) if filled is not None else []
+    )
+    if (
+        filled is None
+        or texts.MARK_WHAT_WHY in filled
+        or texts.MARK_ACCEPTANCE in filled
+    ):
+        left = [f for f in judged if f["detail"] == "a fill marker is left"]
+        return _give_back(
+            ctx,
+            prepared,
+            _NO_OUTPUT,
+            left
+            or [{"key": None, "rule": _NO_OUTPUT, "detail": "the stub was not filled"}],
+            "blocks",
+        )
+    if not ended["ok"]:
+        gone = {
+            "key": None,
+            "rule": _GUARD_NOT_RUN,
+            "detail": "the guard logged no allowed edit, so the whole stub is written again",
+        }
+        return _give_back(ctx, prepared, _GUARD_NOT_RUN, [gone], "all")
+    if judged:
+        return _give_back(ctx, prepared, "check", judged, "blocks")
+    whole = "Status: complete" + filled[len("Status: incomplete") :]
+    _put(stub_path, whole)
+    _put_json(run_dir / _PREPARED, {**prepared, "complete_sha256": _digest(stub_path)})
+    ctx.outputs += [_STUB, _PREPARED]
+    ctx.step_ended = True
+    return {"result": "pass", "items": len(desired["items"])}
+
+
+@register("texts")
+def _texts(ctx):
+    """``texts --prepare|--check --run <dir>``: S3 (design 15). ``--prepare`` ends ``ok`` with the step still open; only a
+    pass of ``--check`` ends the step. Neither verb reads or writes ClickUp, and neither starts the worker."""
+    return _texts_prepare(ctx) if ctx.args.prepare else _texts_check(ctx)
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
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_derive.py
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
## FILE tests/skills/iteration_clickup/test_texts_verbs.py
```
"""The ``texts`` verbs of ``scripts/iterclick.py`` (design section 15, step S3).

Every case runs the verbs through ``main`` (``verbs.VerbRunner``) on a run folder that the ``derive`` verb really made
(a small made-up plan, a temporary state root, the fake ClickUp transport). The planning skill's ``worker`` verb is a fake
driver script that the test writes under a temporary home: it records its argv and its environment to a file and
answers ``ok`` or a cause, and the runner that stands in for ``subprocess.run`` runs it in this process, so no real
process starts. The test plays the text worker itself (it edits ``texts.md`` and writes a guard log). Whether the real
planning driver takes these arguments is UNVERIFIED (see ``lib/texts.py``). Every id, name and url is made up.
"""

import contextlib
import io
import json
import os
import runpy
import subprocess
import sys

import pytest
import yaml

from . import planrun
from .journal_kit import install_clock
from .loader import load_iterclick, load_lib
from .runs import WEB, make_import_run
from .verbs import VerbRunner

api = load_lib("clickup_api")
inputs = load_lib("inputs")
state = load_lib("state")
team_config = load_lib("config")
texts = load_lib("texts")
iterclick = load_iterclick()

TOKEN = "sentinel-made-up-token"
WORKSPACE, TARGET = "9000101", "9000103"
AGENT = "made-up-text-agent"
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
RHEA = ["task", "alpha", "rhea"]
ITEMS = 5  # two feature items and three task items
FEATURE_TEXT = (
    "This feature groups one part of the planned work. "
    "It matters because the team needs one place to see it."
)
TASK_TEXT = "This work covers the stories listed below. It keeps the plan for the iteration moving."
TASK_ACCEPT = "- Every listed story is finished or has a note saying what is left"
BAD_TEXT = "This is an epic piece of work. It matters to the team."

# The planning skill's worker verb, as a fake: it records what it was called with and answers by mode.
DRIVER = f"""
import json, os, sys
argv = sys.argv[1:]
mode = "cleanup" if "--cleanup" in argv else "end" if "--end-check" in argv else "prepare"
files = [argv[i + 1] for i, a in enumerate(argv) if a in ("--prompt", "--stub", "--input")]
with open(os.environ["FAKE_DRIVER_LOG"], "a", encoding="utf-8") as fh:
    fh.write(json.dumps({{
        "mode": mode,
        "argv": argv,
        "token_in_env": {api.TOKEN_VARIABLE!r} in os.environ,
        "files_exist": all(os.path.exists(f) for f in files),
    }}) + "\\n")
answer = os.environ.get("FAKE_DRIVER_" + mode.upper(), "ok")
print(answer)
sys.exit(0 if answer == "ok" else 4)
"""


class DriverRunner:
    """Stands in for ``subprocess.run``: checks the command shape, then runs the fake driver in this process."""

    def __init__(self):
        self.calls = []

    def __call__(self, argv, **kwargs):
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


@pytest.fixture(autouse=True)
def clock(monkeypatch, tmp_path):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)
    monkeypatch.setenv("FAKE_DRIVER_LOG", str(tmp_path / "driver.log"))
    for name in ("PREPARE", "END", "CLEANUP"):
        monkeypatch.delenv(f"FAKE_DRIVER_{name}", raising=False)


class Built:
    """One derived run: the verbs' runner, the made-up run folder, ``desired.json`` and the fake driver's log."""

    def __init__(self, runner, run, desired, tmp_path):
        self.runner = runner
        self.run = run
        self.run_dir = run.run_dir
        self.desired = desired
        self.log = tmp_path / "driver.log"
        self.plan_run = run.plan_run

    def prepare(self, *more):
        return self.runner.run("texts", "--prepare", "--run", str(self.run_dir), *more)

    def check(self):
        return self.runner.run("texts", "--check", "--run", str(self.run_dir))

    def calls(self):
        if not self.log.exists():
            return []
        return [json.loads(x) for x in self.log.read_text("utf-8").splitlines()]

    def modes(self):
        return [c["mode"] for c in self.calls()]

    def read(self, name):
        return (self.run_dir / name).read_text(encoding="utf-8")

    def blocks(self):
        return {json.dumps(i["key"]): i for i in self.desired["items"]}

    def worker(self, what_why=None, job=1, **override):
        """Play the text worker: fill each block of ``texts.md`` that still holds its markers (``override`` maps an item
        key as JSON to a pair)."""
        head, *parts = self.read("texts.md").split("\n## ")
        filled = []
        for part in parts:
            header = part.split("\n", 1)[0]
            item = self.blocks()[header]
            pair = override.get(header) or (
                (FEATURE_TEXT, "none")
                if item["kind"] == "feature"
                else (what_why or TASK_TEXT, TASK_ACCEPT)
            )
            part = part.replace(texts.MARK_WHAT_WHY, pair[0], 1)
            filled.append(part.replace(texts.MARK_ACCEPTANCE, pair[1], 1))
        text = "\n## ".join([head, *filled])
        (self.run_dir / "texts.md").write_text(text, encoding="utf-8")
        guard = self.run_dir / "guard"
        guard.mkdir(exist_ok=True)
        (guard / f"clickup-text-{job}.log").write_text(
            "allowed Edit of texts.md\n", encoding="utf-8"
        )

    def stub_state(self):
        return state.read_state(self.run_dir)["steps"].get("S3")


def build(tmp_path, capsys, spec=None, features=(), planning_scripts=True):
    """The run folder after ``derive``, with the fake planning driver installed under the runner's home."""
    plan_run = planrun.build_planning_run(tmp_path / "plan-run", spec or SPEC)
    for fid in features:
        path = plan_run / "handoff" / "features" / f"{fid}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"The text of feature {fid}.\n", encoding="utf-8")
    if features:
        planrun.write_approval(plan_run)  # the plan hash holds the handoff files
    plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
    run = make_import_run(tmp_path, plan, plan_run)
    run.team["text_worker"] = AGENT
    run.team["planning_scripts"] = "fake-plan/scripts/driver.py"
    (run.run_dir / "config.lock.json").write_text(json.dumps(run.team), "utf-8")
    facts_path = run.run_dir / "facts.json"
    facts = json.loads(facts_path.read_text("utf-8"))
    facts["iteration"]["due_ms"] = 1_797_760_800_000
    facts_path.write_text(json.dumps(facts), "utf-8")
    empty = {"v": 1, "handoff": None, "stories": [], "bare_files": [], "warnings": []}
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(empty), "utf-8"
    )
    live = run.run_dir / "live"
    live.mkdir(exist_ok=True)
    head = {"v": 1, "generation": 1, "read_at": "at-a-time"}
    seen = {
        s["ref"]: {
            "read": "ok",
            "state": "open",
            "state_reason": None,
            "repository": WEB,
            "assignees": [],
        }
        for s in plan["stories"]
    }
    (live / "github-1.json").write_text(json.dumps({**head, "stories": seen}), "utf-8")
    (live / "clickup-1.json").write_text(
        json.dumps(
            {
                **head,
                "workspace_id": WORKSPACE,
                "scope": [TARGET],
                "max_pages": 20,
                "listed": 0,
                "tasks": [],
            }
        ),
        "utf-8",
    )
    runner = VerbRunner(tmp_path, capsys, gh=DriverRunner())
    if planning_scripts:
        driver = runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
        driver.mkdir(parents=True)
        (driver / "driver.py").write_text(DRIVER, encoding="utf-8")
    done = runner.run("derive", "--run", str(run.run_dir))
    assert done.code == 0, done.out
    desired = json.loads((run.run_dir / "desired.json").read_text("utf-8"))
    return Built(runner, run, desired, tmp_path)


@pytest.fixture
def built(tmp_path, capsys):
    return build(tmp_path, capsys)


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def stalled(done, cause, verb="texts", **more):
    tail = "".join(f" {k}={v}" for k, v in more.items())
    assert done.line == (
        f"ITERCLICK {verb} stop code=E-CLK-WORKER-STALLED cause={cause}{tail}"
    )
    assert done.code == exit_of("E-CLK-WORKER-STALLED")
    assert done.block["outcome"] == "stopped"


def first_line(text):
    return text.split("\n", 1)[0]


# ------------------------------------------------------------------------------------ --prepare
def test_prepare_prints_the_agent_name_the_team_file_gives_and_writes_the_four_files(
    built,
):
    done = built.prepare()
    assert done.code == 0
    assert done.line == f"ITERCLICK texts ok agent={AGENT}"
    assert built.stub_state()["ended"] is False
    stub = texts.make_stub(built.desired)
    assert built.read("texts.md") == stub == built.read("texts-stub.md")
    assert first_line(stub) == "Status: incomplete"
    prompt = built.read("prompts/clickup-text.md")
    assert "@@" not in prompt and str(built.run_dir / "texts.md") in prompt
    assert f"The stub holds {ITEMS} items" in prompt
    assert (
        "Sample iteration 4: Alpha work" in prompt
    )  # the titles block names the items
    assert not (built.run_dir / "prompts" / "clickup-text-r2.md").exists()


def test_the_driver_script_holds_no_name_of_the_planning_agent_or_driver():
    default = team_config.DEFAULTS
    source = (state.SKILL_BASE / "scripts" / "iterclick.py").read_text("utf-8")
    assert default["text_worker"] not in source
    assert os.path.basename(default["planning_scripts"]) not in source
    assert default["planning_scripts"].split("/")[0] not in source


def test_prepare_calls_the_driver_once_for_the_first_worker_with_desired_json_only(
    built,
):
    assert built.prepare().code == 0
    (call,) = built.calls()
    assert call["mode"] == "prepare" and call["files_exist"] is True
    run, argv = str(built.run_dir), call["argv"]
    assert argv == [
        "worker",
        "--step",
        "S3",
        "--id",
        "clickup-text-1",
        "--prompt",
        os.path.join(run, "prompts", "clickup-text.md"),
        "--stub",
        os.path.join(run, "texts.md"),
        "--input",
        os.path.join(run, "desired.json"),
        "--root",
        str(built.runner.project_root),
        "--caller-run",
        run,
        "--caller-base",
        str(state.SKILL_BASE),
        "--caller-config",
        os.path.join(run, "config.lock.json"),
    ]
    record = json.loads(built.read("texts-prepared.json"))
    assert record["job"] == 1 and record["agent"] == AGENT
    assert record["omitted_features"] == ["alpha", "beta"]
    assert record["inputs"] == [os.path.join(run, "desired.json")]


def test_a_run_whose_planning_folder_has_feature_files_passes_only_those_that_exist(
    tmp_path, capsys
):
    built = build(tmp_path, capsys, features=("alpha", "stray-id"))
    assert built.prepare().code == 0
    argv = built.calls()[0]["argv"]
    passed = [argv[i + 1] for i, a in enumerate(argv) if a == "--input"]
    feature = os.path.join(str(built.plan_run), "handoff", "features", "alpha.md")
    assert passed == [os.path.join(str(built.run_dir), "desired.json"), feature]
    record = json.loads(built.read("texts-prepared.json"))
    assert record["omitted_features"] == ["beta"]
    assert feature in built.read("prompts/clickup-text.md")
    assert "stray-id" not in built.read("prompts/clickup-text.md")


def test_a_refusing_driver_stops_the_step_with_its_cause_and_leaves_no_half_written_stub(
    built, monkeypatch
):
    monkeypatch.setenv("FAKE_DRIVER_PREPARE", "preflight-refused")
    done = built.prepare()
    stalled(done, "preflight-refused")
    assert built.modes() == ["prepare"]  # nothing else was started
    stub = texts.make_stub(built.desired)
    assert built.read("texts.md") == stub == built.read("texts-stub.md")
    assert not (built.run_dir / "texts-prepared.json").exists()
    assert not [p for p in built.run_dir.rglob("*") if p.name.endswith(".tmp")]
    assert built.stub_state()["ended"] is False
    assert done.block["stop"] == "E-CLK-WORKER-STALLED"
    assert not (built.run_dir / "run.lock").exists()


@pytest.mark.parametrize(
    "answer, cause",
    [(None, "driver-missing"), ("", "driver-failed"), ("Not A Cause", "bad-answer")],
)
def test_a_driver_that_cannot_answer_gives_its_own_cause(
    built, monkeypatch, answer, cause
):
    if answer is None:
        script = built.runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
        (script / "driver.py").unlink()
    else:
        monkeypatch.setenv("FAKE_DRIVER_PREPARE", answer)
    stalled(built.prepare(), cause)


def test_a_title_that_holds_a_prompt_marker_is_refused_before_anything_is_written(
    tmp_path, capsys
):
    for title in ("Mind the @@STUB@@ marker", "Fix a @@ b"):
        spec = json.loads(json.dumps(SPEC))
        spec["tasks"][1]["stories"] = [title]
        folder = tmp_path / title.split()[1]
        folder.mkdir()
        built = build(folder, capsys, spec=spec)
        done = built.prepare()
        stalled(done, "prompt-marker")
        assert done.err == ""  # no traceback
        assert built.calls() == []  # no driver call
        for name in ("texts.md", "texts-stub.md", "prompts/clickup-text.md"):
            assert not (built.run_dir / name).exists(), name
        assert not (built.run_dir / "texts-prepared.json").exists()


def test_the_prompt_names_each_rule_word_for_word_and_holds_the_titles_as_data(built):
    assert built.prepare().code == 0
    prompt = built.read("prompts/clickup-text.md")
    assert 'the word "epic"' in prompt
    assert "<<<DATA-BEGIN" in prompt and "third story" in prompt
    assert "This is the first job. No earlier block failed." in prompt


# ------------------------------------------------------------------------------------ --check
def test_check_on_a_correctly_filled_stub_flips_the_first_line_and_ends_the_step(built):
    assert built.prepare().code == 0
    built.worker()
    filled = built.read("texts.md")
    done = built.check()
    assert done.code == 0
    assert done.line == f"ITERCLICK texts ok result=pass items={ITEMS}"
    after = built.read("texts.md")
    assert first_line(after) == "Status: complete"
    assert after.split("\n", 1)[1] == filled.split("\n", 1)[1]
    assert first_line(built.read("texts-stub.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is True
    assert built.modes() == ["prepare", "end"]
    end = built.calls()[1]["argv"]
    assert end == [
        "worker",
        "--step",
        "S3",
        "--end-check",
        "--caller-run",
        str(built.run_dir),
    ]
    # a second check of the job that passed asks nothing again and changes nothing
    again = built.check()
    assert again.line == f"ITERCLICK texts ok result=pass items={ITEMS}"
    assert built.read("texts.md") == after and built.modes() == ["prepare", "end"]


def test_the_driver_never_sees_the_token_and_the_fake_clickup_records_no_request_at_all(
    built,
):
    assert built.prepare().code == 0
    built.worker()
    assert built.check().code == 0
    calls = built.calls()
    assert [c["token_in_env"] for c in calls] == [False, False]
    assert TOKEN not in built.log.read_text("utf-8")
    assert all(TOKEN not in " ".join(c["argv"]) for c in calls)
    assert os.environ[api.TOKEN_VARIABLE] == TOKEN
    for path in built.run_dir.rglob("*"):
        if path.is_file():
            assert TOKEN not in path.read_text("utf-8", errors="replace"), path
    assert built.runner.fake.requests == []


def test_a_stub_with_one_bad_block_is_given_back_once_and_then_stops_naming_item_and_rule(
    built,
):
    assert built.prepare().code == 0
    built.worker(**{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    first = built.check()
    assert first.code == 0
    assert first.line == "ITERCLICK texts ok result=retry failing=1"
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is False
    failed = json.loads(built.read("texts-failures.json"))
    assert [(f["key"], f["rule"]) for f in failed["failures"]] == [(RHEA, "jargon")]
    assert "piece of work" not in json.dumps(
        failed
    )  # the worker's text is never repeated
    # the replacement job
    second = built.prepare("--retry")
    assert second.line == f"ITERCLICK texts ok agent={AGENT}"
    assert built.stub_state()["ended"] is False
    assert "This is the first job" in built.read(
        "prompts/clickup-text.md"
    )  # the old prompt stays
    notes = built.read("prompts/clickup-text-r2.md")
    assert '["task", "alpha", "rhea"]: jargon' in notes and "@@" not in notes
    argv = built.calls()[-1]["argv"]
    assert argv[argv.index("--id") + 1] == "clickup-text-2"
    assert argv[argv.index("--prompt") + 1].endswith("prompts/clickup-text-r2.md")
    built.worker(job=2, **{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    last = built.check()
    assert last.line == (
        "ITERCLICK texts stop code=E-CLK-TEXT-CHECK item=task/alpha/rhea rule=jargon failures=1"
    )
    assert last.code == exit_of("E-CLK-TEXT-CHECK")
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is False
    assert last.block["outcome"] == "stopped"
    assert last.block["next"].startswith("/sc:iteration-clickup --resume ")


def test_retry_restores_the_markers_of_the_failing_blocks_only(built):
    assert built.prepare().code == 0
    built.worker(**{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    assert built.check().line.endswith("result=retry failing=1")
    before = built.read("texts.md")
    assert built.prepare("--retry").code == 0
    after = built.read("texts.md")
    assert after.count(texts.MARK_WHAT_WHY) == 1
    assert after.count(texts.MARK_ACCEPTANCE) == 1
    assert BAD_TEXT in before and BAD_TEXT not in after
    assert after.count(TASK_TEXT) == before.count(TASK_TEXT) == 2  # the other two tasks
    assert after.count(FEATURE_TEXT) == 2
    # the one restored block is the failing one: put the same pair back and the file is as it was
    block = after.split("## ")[3]  # header, then alpha feature, alpha ceri, alpha rhea
    assert block.startswith(json.dumps(RHEA)) and texts.MARK_WHAT_WHY in block
    assert built.read("texts-stub.md") == texts.make_stub(built.desired)
    # a replacement is asked for once: a second one is refused
    again = built.prepare("--retry")
    assert again.line.startswith("ITERCLICK texts stop code=E-CLK-STATE-INVALID")


def test_a_line_break_inside_the_what_and_why_is_not_passed_as_one_block(built):
    assert built.prepare().code == 0
    split = (
        "One sentence stands here. A second sentence follows.\nA third line is added."
    )
    built.worker(**{json.dumps(RHEA): (split, "- the one line the worker meant")})
    done = built.check()
    assert done.line == "ITERCLICK texts ok result=retry failing=1"
    failed = json.loads(built.read("texts-failures.json"))
    assert [(f["key"], f["rule"]) for f in failed["failures"]] == [(RHEA, "form")]


def test_install_changed_stops_at_once_and_every_later_verb_of_the_run_refuses(
    built, monkeypatch
):
    assert built.prepare().code == 0
    built.worker()
    monkeypatch.setenv("FAKE_DRIVER_END", "install-changed")
    done = built.check()
    monkeypatch.delenv("FAKE_DRIVER_END")
    stalled(done, "install-changed")
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert state.read_state(built.run_dir)["blocked"] == {
        "code": "E-CLK-WORKER-STALLED",
        "cause": "install-changed",
    }
    # a new run is needed: the block's next is the start command, never --resume
    assert "--resume" not in done.block["next"]
    assert done.block["next"].startswith(
        f"/sc:iteration-clickup --plan-run {built.plan_run} --iteration {planrun.ITERATION['id']}"
    )
    calls = built.modes()
    for argv in (
        ("texts", "--check"),
        ("texts", "--prepare"),
        ("read",),
        ("derive",),
    ):
        again = built.runner.run(*argv, "--run", str(built.run_dir))
        stalled(again, "install-changed", verb=argv[0])
    assert built.modes() == calls  # none of them reached the driver
    assert built.runner.fake.requests == []


def test_guard_not_run_from_the_drivers_end_mode_is_replaced_once_then_stops(
    built, monkeypatch
):
    assert built.prepare().code == 0
    built.worker()
    monkeypatch.setenv("FAKE_DRIVER_END", "guard-not-run")
    first = built.check()
    assert first.line == "ITERCLICK texts ok result=retry failing=1 cause=guard-not-run"
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.prepare("--retry").code == 0
    # the writes of a worker that ran without the guard are not trusted: the whole stub is back
    assert built.read("texts.md") == built.read("texts-stub.md")
    built.worker(job=2)
    stalled(built.check(), "guard-not-run")
    assert built.stub_state()["ended"] is False
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.modes() == ["prepare", "end", "prepare", "end"]


def test_a_worker_with_no_output_is_replaced_once_then_stops_with_no_output(built):
    assert built.prepare().code == 0
    first = built.check()
    assert (
        first.line == f"ITERCLICK texts ok result=retry failing={ITEMS} cause=no-output"
    )
    assert built.prepare("--retry").code == 0
    assert built.read("texts.md") == built.read("texts-stub.md")
    stalled(built.check(), "no-output")
    assert built.stub_state()["ended"] is False


def test_a_half_filled_stub_is_no_output_and_keeps_the_blocks_that_were_filled(built):
    assert built.prepare().code == 0
    text = built.read("texts.md")
    text = text.replace(texts.MARK_WHAT_WHY, FEATURE_TEXT, 1)
    text = text.replace(texts.MARK_ACCEPTANCE, "none", 1)
    (built.run_dir / "texts.md").write_text(text, encoding="utf-8")
    first = built.check()
    assert (
        first.line
        == f"ITERCLICK texts ok result=retry failing={ITEMS - 1} cause=no-output"
    )
    assert built.prepare("--retry").code == 0
    assert FEATURE_TEXT in built.read("texts.md")


def tamper_desired(built):
    path = built.run_dir / "desired.json"
    path.write_text(path.read_text("utf-8") + " ", encoding="utf-8")
    return "desired.json"


def tamper_new_file(built):
    (built.run_dir / "inputs" / "another.json").write_text("{}", encoding="utf-8")
    return "inputs/another.json"


def tamper_index(built):
    path = built.run.state_root / "iterations.jsonl"
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    return "state:iterations.jsonl"


def tamper_journal(built):
    path = built.run.iteration_dir / "journal.jsonl"
    path.write_text("{}\n", encoding="utf-8")
    return f"state:{built.run.iteration_dir.name}/journal.jsonl"


def tamper_stub_copy(built):
    path = built.run_dir / "texts-stub.md"
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    return "texts-stub.md"


@pytest.mark.parametrize(
    "tamper",
    [tamper_desired, tamper_new_file, tamper_index, tamper_journal, tamper_stub_copy],
)
def test_a_file_the_worker_had_no_business_with_is_a_foreign_change_named_and_left_as_found(
    built, tamper
):
    assert built.prepare().code == 0
    built.worker()
    name = tamper(built)
    tampered = {
        p: p.read_bytes()
        for p in (built.run_dir / "desired.json", built.run_dir / "texts-stub.md")
    }
    done = built.check()
    stalled(done, "foreign-change", files=1)
    record = built.read("record.md")
    assert "foreign-change" in record and json.dumps(name) in record
    assert {p: p.read_bytes() for p in tampered} == tampered  # left as found
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is False


@pytest.mark.parametrize("damage", ["delete", "truncate"])
@pytest.mark.parametrize(
    "name",
    [
        "desired.json",
        "inputs/plan-projection.json",
        "texts-stub.md",
        "config.lock.json",
    ],
)
def test_a_run_file_the_check_reads_that_is_deleted_or_cut_is_a_foreign_change_not_a_read_error(
    built, name, damage
):
    assert built.prepare().code == 0
    built.worker()
    path = built.run_dir / name
    if damage == "delete":
        path.unlink()
    else:
        path.write_text("", encoding="utf-8")
    done = built.check()
    stalled(done, "foreign-change", files=1)
    assert done.err == ""
    assert json.dumps(name) in built.read("record.md")
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is False
    # the end call was made, except when the copy of the team file that finds the driver is itself the changed file
    expected = ["prepare"] if name == "config.lock.json" else ["prepare", "end"]
    assert built.modes() == expected


def test_a_second_check_of_a_passed_job_after_a_change_is_not_a_pass(built):
    assert built.prepare().code == 0
    built.worker()
    assert built.check().code == 0
    (built.run_dir / "desired.json").unlink()
    stalled(built.check(), "foreign-change", files=1)


def test_the_stub_and_the_guard_folder_are_not_foreign(built):
    assert built.prepare().code == 0
    built.worker()
    (built.run_dir / "guard" / "another-worker.log").write_text("x\n", "utf-8")
    assert built.check().line == f"ITERCLICK texts ok result=pass items={ITEMS}"


# ------------------------------------------------------------------------------------ usage and state
def test_a_check_before_any_prepare_and_a_retry_before_any_check_are_refused(built):
    assert built.check().line.startswith(
        "ITERCLICK texts stop code=E-CLK-STATE-INVALID"
    )
    assert built.prepare().code == 0
    assert built.prepare("--retry").line.startswith(
        "ITERCLICK texts stop code=E-CLK-STATE-INVALID"
    )
    assert built.modes() == ["prepare"]


def test_a_new_prepare_after_a_stop_starts_the_first_job_again(built):
    assert built.prepare().code == 0
    built.worker(**{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    assert built.check().line.endswith("result=retry failing=1")
    assert built.prepare("--retry").code == 0
    built.worker(job=2, **{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    assert built.check().code == exit_of("E-CLK-TEXT-CHECK")
    again = built.prepare()
    assert again.line == f"ITERCLICK texts ok agent={AGENT}"
    argv = built.calls()[-1]["argv"]
    assert argv[argv.index("--id") + 1] == "clickup-text-1"
    assert built.read("texts.md") == built.read("texts-stub.md")
    assert built.prepare("--retry").line.startswith(
        "ITERCLICK texts stop code=E-CLK-STATE-INVALID"
    )


def test_the_step_records_desired_json_as_its_input_and_ends_only_with_a_pass(built):
    assert built.prepare().code == 0
    assert built.stub_state()["ended"] is False
    built.worker()
    assert built.check().code == 0
    entry = built.stub_state()
    assert entry["ended"] is True
    assert "desired.json" in entry["inputs"]
    assert {"texts.md", "texts-prepared.json"} <= set(entry["outputs"])


def test_no_verb_of_this_step_sends_any_request(built):
    assert built.prepare().code == 0
    built.worker()
    assert built.check().code == 0
    assert built.runner.fake.requests == []
    assert built.runner.fake.writes() == []


def test_the_result_block_of_a_stop_names_no_text_of_the_worker(built, monkeypatch):
    monkeypatch.setenv("FAKE_DRIVER_PREPARE", "preflight-refused")
    done = built.prepare()
    assert TOKEN not in done.out and "Sample iteration" not in yaml.safe_dump(
        done.block
    )
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/verbs.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index 7b067e4ca..1639c9a34 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -2502,6 +2502,9 @@ def _texts_prepare(ctx):
             "prompt": prompt_rel,
             "inputs": paths,
             "omitted_features": omitted,
+            "items": len(desired["items"]),
+            "state_root": str(state_root),
+            "iteration_key": key,
             "snapshot": _snapshot(run_dir, state_root, key),
         },
     )
@@ -2558,38 +2561,49 @@ def _block_run(ctx, cause):
     raise _stalled(cause)
 
 
+def _trusted_config(ctx, prepared):
+    """The team file copy of the run, or None when it is not the file ``--prepare`` saw (or cannot be read).
+
+    The planning driver is found through it, so a copy that changed is never used to find one."""
+    path = ctx.run_dir / "config.lock.json"
+    if _digest(path) != prepared["snapshot"]["files"].get("config.lock.json"):
+        return None
+    try:
+        return team_config.load(path, home=ctx.home)
+    except team_config.ConfigError:
+        return None
+
+
 def _texts_check(ctx):
     run_dir = ctx.run_dir
-    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
+    # Only what the end call and the comparison need is read first: the verbs' own record, and the team file copy
+    # (through its hash). The files a worker could have changed are read after the comparison has named them.
     prepared = _prepared_record(run_dir)
-    desired = _texts_desired(run_dir)
-    plan = _run_file(run_dir, "inputs/plan-projection.json")
-    stub = _read_text(run_dir / _STUB_COPY)
-    if stub is None:
-        raise state.StateError(state.STATE_INVALID, "texts-stub.md cannot be read")
     ctx.inputs += prepared["inputs"]
     stub_path = run_dir / _STUB
-    if prepared.get("complete_sha256") == _digest(
-        stub_path
-    ):  # a second check of a passed job
+    state_root, key = Path(prepared["state_root"]), prepared["iteration_key"]
+    if prepared.get("complete_sha256") == _digest(stub_path) and not _changed(
+        prepared["snapshot"], _snapshot(run_dir, state_root, key)
+    ):  # a second check of a passed job, nothing else changed
         ctx.step_ended = True
-        return {"result": "pass", "items": len(desired["items"])}
-    ended = texts.worker_step(
-        "end",
-        "S3",
-        run_dir,
-        prepared["worker_id"],
-        {},
-        config,
-        runner=_worker_runner(ctx),
-        home=ctx.home,
-        project_root=ctx.project_root,
-    )
+        return {"result": "pass", "items": prepared["items"]}
+    config = _trusted_config(ctx, prepared)
+    ended = {"ok": True, "cause": ""}
+    if config is not None:
+        ended = texts.worker_step(
+            "end",
+            "S3",
+            run_dir,
+            prepared["worker_id"],
+            {},
+            config,
+            runner=_worker_runner(ctx),
+            home=ctx.home,
+            project_root=ctx.project_root,
+        )
     cause = ended["cause"]
     if cause == _INSTALL_CHANGED:
         _block_run(ctx, cause)
-    state_root = state.check_state_root(config["state_root"])
-    key = state.read_state(run_dir)["iteration_key"]
     changed = _changed(prepared["snapshot"], _snapshot(run_dir, state_root, key))
     if changed:
         named = json.dumps(changed[:_NAMED_FILES])
@@ -2600,8 +2614,15 @@ def _texts_check(ctx):
             + (f" and {more} more" if more > 0 else ""),
         )
         raise _stalled(_FOREIGN_CHANGE, files=len(changed))
+    if config is None:  # the copy cannot be read although it is the one that was saved
+        raise state.StateError(state.STATE_INVALID, "config.lock.json cannot be read")
     if not ended["ok"] and cause != _GUARD_NOT_RUN:
         raise _stalled(cause)
+    desired = _texts_desired(run_dir)
+    plan = _run_file(run_dir, "inputs/plan-projection.json")
+    stub = _read_text(run_dir / _STUB_COPY)
+    if stub is None:
+        raise state.StateError(state.STATE_INVALID, "texts-stub.md cannot be read")
     jargon, people = _jargon(), _people_for_check(config, plan)
     filled = _read_text(stub_path)
     judged = (
diff --git a/tests/skills/iteration_clickup/test_texts_verbs.py b/tests/skills/iteration_clickup/test_texts_verbs.py
index a55fe8847..5d9531698 100644
--- a/tests/skills/iteration_clickup/test_texts_verbs.py
+++ b/tests/skills/iteration_clickup/test_texts_verbs.py
@@ -653,6 +653,45 @@ def test_a_file_the_worker_had_no_business_with_is_a_foreign_change_named_and_le
     assert built.stub_state()["ended"] is False
 
 
+@pytest.mark.parametrize("damage", ["delete", "truncate"])
+@pytest.mark.parametrize(
+    "name",
+    [
+        "desired.json",
+        "inputs/plan-projection.json",
+        "texts-stub.md",
+        "config.lock.json",
+    ],
+)
+def test_a_run_file_the_check_reads_that_is_deleted_or_cut_is_a_foreign_change_not_a_read_error(
+    built, name, damage
+):
+    assert built.prepare().code == 0
+    built.worker()
+    path = built.run_dir / name
+    if damage == "delete":
+        path.unlink()
+    else:
+        path.write_text("", encoding="utf-8")
+    done = built.check()
+    stalled(done, "foreign-change", files=1)
+    assert done.err == ""
+    assert json.dumps(name) in built.read("record.md")
+    assert first_line(built.read("texts.md")) == "Status: incomplete"
+    assert built.stub_state()["ended"] is False
+    # the end call was made, except when the copy of the team file that finds the driver is itself the changed file
+    expected = ["prepare"] if name == "config.lock.json" else ["prepare", "end"]
+    assert built.modes() == expected
+
+
+def test_a_second_check_of_a_passed_job_after_a_change_is_not_a_pass(built):
+    assert built.prepare().code == 0
+    built.worker()
+    assert built.check().code == 0
+    (built.run_dir / "desired.json").unlink()
+    stalled(built.check(), "foreign-change", files=1)
+
+
 def test_the_stub_and_the_guard_folder_are_not_foreign(built):
     assert built.prepare().code == 0
     built.worker()
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:2563 anchor="calls `worker_step(\"end\", ...)` first" chk=n,n,n,y family=check-order fix=in _texts_check read only the config and texts-prepared.json before the end call and the snapshot comparison; move the desired.json, plan-projection and stub-copy reads after them; add a delete and a truncate case to the tamper tests first=A1 origin=new: texts --check reads desired.json, inputs/plan-projection.json and texts-stub.md (src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:2563-2569) before it calls worker_step end (2577) and compares the snapshot (2593); a deleted or unparsable one raises E-CLK-STATE-INVALID, not E-CLK-WORKER-STALLED foreign-change, nothing is named in record.md, install-changed is never looked at and the end mode never runs. The tamper tests (tests/skills/iteration_clickup/test_texts_verbs.py:604-632) only append a space to a valid file. (parent Read-back: iterclick.py:2561-2593 read; the quoted task text is byte-present in Task 19.)
Saved-probe re-check hit locations (may be empty):  1058:def _run_file(run_dir, name):; 1184:    facts = _run_file(run_dir, "facts.json"); 1185:    plan = _run_file(run_dir, "inputs/plan-projection.json"); 1623:    plan = _run_file(run_dir, "inputs/plan-projection.json"); 1624:    previous = _run_file(run_dir, "inputs/previous-projection.json"); 1702:    github = _run_file(run_dir, f"live/github-{number}.json"); 1703:    clickup = _run_file(run_dir, f"live/clickup-{number}.json"); 2158:    facts = _run_file(run_dir, "facts.json"); 2159:    plan = _run_file(run_dir, "inputs/plan-projection.json"); 2160:    previous = _run_file(run_dir, "inputs/previous-projection.json"); 2281:def _read_text(path):; 2288:def _texts_desired(run_dir):; 2289:    desired = _run_file(run_dir, "desired.json"); 2339:def _snapshot(run_dir, state_root, key):; 2360:def _changed(before, after):; 2386:def _prepared_record(run_dir):; 2388:    text = _read_text(run_dir / _PREPARED); 2414:    facts = _run_file(run_dir, "facts.json"); 2415:    desired = _texts_desired(run_dir); 2422:        before = _prepared_record(run_dir); 2429:            or _read_text(run_dir / _STUB_COPY) != stub; 2440:            filled = _restore(_read_text(run_dir / _STUB), stub, keys); 2474:    done = texts.worker_step(; 2508:            "snapshot": _snapshot(run_dir, state_root, key),; 2516:    text = _read_text(path); 2581:    prepared = _prepared_record(run_dir); 2585:    if prepared.get("complete_sha256") == _digest(stub_path) and not _changed(; 2586:        prepared["snapshot"], _snapshot(run_dir, state_root, key); 2593:        ended = texts.worker_step(; 2607:    changed = _changed(prepared["snapshot"], _snapshot(run_dir, state_root, key)); 2621:    desired = _texts_desired(run_dir); 2622:    plan = _run_file(run_dir, "inputs/plan-projection.json"); 2623:    stub = _read_text(run_dir / _STUB_COPY); 2627:    filled = _read_text(stub_path);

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
