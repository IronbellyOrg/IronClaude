b162498d9e6ac43458143138e558143f4bf44d17
Review one task for spec compliance.

Task brief: 
Depends on: Task 1, Task 2, Task 3, Task 4

Extend `SB/scripts/iterclick.py` (563 lines today; one verb `probe`, `build_parser`, `_line`, `main(argv, transport, runner)`; the C-0 `probe` code and its tests in `TD/test_probe_read.py` must keep passing unchanged), create the class B template `SB/templates/build/result.md` (the result block of DESIGN section 3, markers only), the class A template `SB/templates/record.md` (first line `Status: incomplete`, at least three `## ` headers each with the fill-marker comment of the helper two lines below it, and a last non-blank line that is the completion-instruction comment, exactly as `check_templates_stub_first` in `tests/skills/test_coordinator_protocol.py` requires: read that function and copy its markers), add to `SB/scripts/lib/state.py` the functions `result_block(values)` and `contract_text(values)` (the WC-4 worker fields and `iteration_clickup_return` of DESIGN 12.3, hand-formatted YAML with standard-library code only, parseable by PyYAML in tests), and create `TD/test_driver.py` and the helper `TD/verbs.py` (runs a verb through `main` with injected `transport`, `runner`, `now`, `sleep`, a temporary `HOME` and a temporary `project_root`, and asserts after every call that the fake ClickUp recorded no `POST`, `PUT` or `DELETE`). Follow DESIGN section 6 (exit codes, the one-line output), section 14 ("Rules every verb follows") and 12.3 (the outcome table). The nine verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` with the flags of DESIGN 14's verb table (no `ruling`, no `apply`; a later increment adds them); `main` gains optional keyword arguments `now`, `sleep`, `clock`, `env`, `home` and `project_root` while keeping the C-0 positional order `main(argv, transport, runner)`. Each verb prints exactly one line `ITERCLICK <verb> <ok|wait|stop> key=value ...` (with `code=<E-CLK code>` when not `ok`), appends one line to `record.md`, records its input and output SHA-256 in `state.json`, takes `run.lock` first when it is the first verb of an invocation and releases it at `finish` or at the stopping verb, catches every exception at its edge and prints a closed reason (`unexpected`) with no traceback and exit 1, and exits with the code's exit from `SB/data/error-codes.json`. A usage error (a flag not in the table, two start forms, `--plan-run` without `--iteration`, `--refresh` or `--take-over` without `--resume`, a relative `--plan-run` or `--previous` path, and each removed flag `--import-receipt`, `--default-repo`, `--due`, `--list`, `--caller`, `--output-dir`, `--unattended`) prints usage, writes nothing and prints no block. Every stop of a run prints the result block last and, on a `--plan-run` start whose flags parse, writes `<planning run dir>/clickup/return-contract.yaml` with the right row of the outcome table (a stop after S0 read the planning run path included; a start where that folder does not exist writes nothing).

Acceptance criteria:
T14.AC1: `TD/test_driver.py` passes: the parser knows the nine verbs plus `probe` and no `apply` or `ruling`; each verb prints exactly one `ITERCLICK` line; each removed flag and each bad mix gives usage with no file written and no block; an injected exception prints `reason=unexpected` with no traceback and exit 1; the exit code of a stop equals the table's.
T14.AC2: A stop on a `--plan-run` start writes the contract with `worker_status` `failed` and `reason` the code, except `E-CLK-ITERATION-KEY` which writes `partial`, `report_path` null and the wait `iteration-key ruling`, and `no_token` and `config_missing` which are `skipped` (DESIGN 12.3 table); a `--resume` writes none.
T14.AC3: `SB/templates/record.md` passes the stub-first check of the coordinator protocol test helper; `SB/templates/build/result.md` has only `{{NAME}}` markers and no Status line.
T14.AC4: `E0 uv run pytest TD -q` shows no new failure of the C-0 tests and pinned ruff is clean on the changed files.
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
Start sha: b162498d9e6ac43458143138e558143f4bf44d17
Diff against the start snapshot: # diff against the start snapshot b162498d9e6ac43458143138e558143f4bf44d17 (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index 3498af9a1..e8fa9026b 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -1,4 +1,14 @@
-"""iterclick: the driver of the iteration ClickUp skill. Increment C-0, read half: one verb.
+"""iterclick: the driver of the iteration ClickUp skill.
+
+Two parts. The verb framework (below ``probe``) is shared by the nine verbs of the run
+(``intake``, ``import``, ``resume``, ``read``, ``derive``, ``texts``, ``preview``,
+``status``, ``finish``): one parser, one registry ``VERBS`` that maps a verb word to its
+handler, the one ``ITERCLICK`` line, the run lock, the record, the result block, the
+contract of a ``--plan-run`` start and the exit codes. Each later increment adds its
+handler to ``VERBS`` and touches nothing else. No verb of this increment writes to
+ClickUp: ``Context.client`` never passes a write entry to the client.
+
+The C-0 read half, ``probe``, is a verb of its own and is described next.
 
     uv run --no-project python "<skill base>/scripts/iterclick.py" probe \
         --config <team file> --out <new folder> [read options]
@@ -31,10 +41,13 @@ UNVERIFIED fact of ``data/api-surface.json`` stays UNVERIFIED until the owner ru
 
 import argparse
 import json
+import os
 import re
 import stat
 import subprocess
 import sys
+import time
+from datetime import datetime, timezone
 from pathlib import Path
 
 # this file's folder goes first on sys.path so the script runs from any working directory
@@ -42,7 +55,8 @@ from pathlib import Path
 _HERE = str(Path(__file__).resolve().parent)
 if sys.path[:1] != [_HERE]:
     sys.path.insert(0, _HERE)
-from lib import clickup_api  # noqa: E402
+from lib import clickup_api, inputs, state  # noqa: E402
+from lib import config as team_config  # noqa: E402
 
 CONFIG_LIMIT_BYTES = 64 * 1024
 GH_TIMEOUT_SECONDS = 30
@@ -200,10 +214,16 @@ class _Scrubber:
 
 
 class _Stop(Exception):
+    """A stop or a wait: a closed ``E-CLK`` code and the ``key=value`` fields of its line.
+
+    ``detail`` and ``message`` carry what a typed error held (never printed on the line)."""
+
     def __init__(self, code, **fields):
         super().__init__(code)
         self.code = code
         self.fields = fields
+        self.detail = None
+        self.message = None
 
 
 def _walk_token_shaped(value, where="$"):
@@ -433,18 +453,65 @@ def run_reads(args, config, client, api, runner):
 # --- the verb ----------------------------------------------------------------------------
 
 
+def _who_flags(parser):
+    """The flags that carry the person's quoted words (a ruling given with a start, or a take-over)."""
+    parser.add_argument("--source", help="the person's quoted words")
+    parser.add_argument("--by", help="the person id of who said them")
+    parser.add_argument("--channel", choices=("chat", "relay"))
+    parser.add_argument("--relayed-by", help="the coordinator's name, for a relay")
+    parser.add_argument("--at", help="the time the words were said")
+
+
 def build_parser():
     parser = argparse.ArgumentParser(
         prog="iterclick.py",
-        description="Driver of the iteration ClickUp skill (C-0 read half: probe).",
+        description="Driver of the iteration ClickUp skill: the nine verbs of a run and probe.",
         allow_abbrev=False,
     )
     verbs = parser.add_subparsers(dest="verb", required=True)
-    probe = verbs.add_parser(
-        "probe",
-        help="read from ClickUp and GitHub; write only scrubbed fixtures",
-        allow_abbrev=False,
+    parser.verb_parsers = {}
+
+    def add(name, help_text):
+        sub = verbs.add_parser(name, help=help_text, allow_abbrev=False)
+        parser.verb_parsers[name] = sub
+        return sub
+
+    intake = add("intake", "S0: check the inputs and make the run folder")
+    intake.add_argument(
+        "--plan-run", required=True, help="absolute planning run folder"
+    )
+    intake.add_argument("--iteration", required=True, help="the iteration id")
+    intake.add_argument("--previous", help="absolute previous handoff folder, or none")
+    intake.add_argument("--config", help="the team file")
+    intake.add_argument("--ruling", help="the iteration-key line the person gave")
+    _who_flags(intake)
+    resume = add("resume", "continue a run at its first unfinished or stale step")
+    resume.add_argument("--run-id", required=True)
+    resume.add_argument("--config", help="the team file the run started with")
+    resume.add_argument("--refresh", action="store_true", help="take new live reads")
+    resume.add_argument("--take-over", action="store_true", help="take both locks over")
+    _who_flags(resume)
+    status = add("status", "reread live state and write a status file")
+    status.add_argument("--run-id", required=True)
+    status.add_argument("--config", help="the team file the run started with")
+    for name, step in (
+        ("import", "S0"),
+        ("read", "S1"),
+        ("derive", "S2"),
+        ("texts", "S3"),
+        ("preview", "S4"),
+        ("finish", "S9"),
+    ):
+        sub = add(name, f"{step}: the {name} verb")
+        sub.add_argument("--run", required=True, help="the run folder")
+    texts = parser.verb_parsers["texts"]
+    mode = texts.add_mutually_exclusive_group(required=True)
+    mode.add_argument(
+        "--prepare", action="store_true", help="write the prompt and stub"
     )
+    mode.add_argument("--check", action="store_true", help="check the filled stub")
+    texts.add_argument("--retry", action="store_true", help="a replacement job")
+    probe = add("probe", "read from ClickUp and GitHub; write only scrubbed fixtures")
     probe.add_argument("--config", required=True, help="the team file (JSON)")
     probe.add_argument(
         "--out", required=True, help="a new or empty folder for the fixtures"
@@ -551,13 +618,478 @@ def probe(args, transport=None, runner=None):
     return 0
 
 
-def main(argv=None, transport=None, runner=None):
+# --- the verb framework ------------------------------------------------------------------
+
+_CODES = {
+    c["code"]: c
+    for c in json.loads(
+        (state.SKILL_BASE / "data" / "error-codes.json").read_text(encoding="utf-8")
+    )["codes"]
+}
+COMMAND = "/sc:iteration-clickup"
+# Verb word -> handler(ctx). A handler returns a dict (the fields of its ``ok`` line) or raises
+# ``_Stop(code, **fields)`` to stop or wait. A later increment adds its verb here and nothing else.
+VERBS = {}
+# The verbs that print the result block when they end well (every stop and wait prints it).
+BLOCK_ON_OK = ("finish", "status")
+# The verbs that end an invocation: they release the run lock they hold (a stop releases it too).
+TERMINAL = ("finish", "status")
+# Stops that a person fixes and then continues with ``--resume`` (the rest start a new run).
+RESUMABLE = frozenset(
+    {
+        "E-CLK-RATE-LIMITED",
+        "E-CLK-READ",
+        "E-CLK-WORKER-STALLED",
+        "E-CLK-TEXT-CHECK",
+        "E-CLK-AMBIGUOUS",
+    }
+)
+# What a handler may set in ``ctx.values``: the keys of the result block.
+BLOCK_KEYS = (
+    "outcome",
+    "step",
+    "preview",
+    "codes",
+    "counts",
+    "waits",
+    "escalations",
+    "next",
+)
+
+
+def register(word):
+    """Decorator: ``@register("read")`` puts a handler in ``VERBS``."""
+
+    def put(handler):
+        VERBS[word] = handler
+        return handler
+
+    return put
+
+
+class Context:
+    """What one verb run knows: its arguments, the injected pieces and the run folder and lock it holds.
+
+    A handler reads ``args``, makes reads through ``client()``, takes the run lock with ``take_lock`` when it is the
+    first verb of an invocation (``intake``, ``resume`` and ``status`` make or find their run folder themselves; the
+    verbs with ``--run`` are attached and locked before they start), lists the files it read and wrote in ``inputs``
+    and ``outputs`` (paths under the run folder; their SHA-256 go to ``state.json``), and sets keys of ``values`` that
+    the result block takes over. ``line_status`` and ``exit_code`` let an ``ok`` verb end as a wait or exit non-zero.
+    """
+
+    def __init__(
+        self, args, transport, runner, now, sleep, clock, env, home, project_root
+    ):
+        self.args = args
+        self.verb = args.verb
+        self.transport = transport
+        self.runner = runner
+        self.now = now
+        self.sleep = sleep
+        self.clock = clock
+        self.env = env
+        self.home = home
+        self.project_root = project_root
+        self.run_dir = None
+        self.run_id = None
+        self.form = "plan-run" if args.verb == "intake" else None
+        self.lock = None
+        self.inputs = []
+        self.outputs = []
+        self.values = {}
+        self.line_status = "ok"
+        self.exit_code = 0
+
+    def utcnow(self):
+        return datetime.fromtimestamp(self.now(), timezone.utc)
+
+    def client(self):
+        """A ClickUp client with the injected time pieces and no write entry: it can only read."""
+        kwargs = {"sleep": self.sleep, "clock": self.clock, "now": self.now}
+        if self.transport is not None:
+            kwargs["transport"] = self.transport
+        return clickup_api.Client(**kwargs)
+
+    def attach(self, run_dir):
+        self.run_dir = Path(os.path.abspath(run_dir))
+        current = state.read_state(self.run_dir)
+        self.run_id = current.get("run")
+        self.form = self.form or current.get("form")
+
+    def take_lock(self, run_dir, form):
+        """Attach the run folder and take ``run.lock`` as the first verb of an invocation of this ``form``."""
+        run_dir = Path(os.path.abspath(run_dir))
+        owner = {
+            "run": state.read_state(run_dir).get("run"),
+            "verb": self.verb,
+            "form": form,
+        }
+        # a verb that cannot take the lock is not attached: it writes nothing in the run it does not hold
+        self.lock = state.lock(run_dir / "run.lock", owner)
+        self.form = form
+        self.attach(run_dir)
+
+    def start_flags(self):
+        """``plan_run``, ``iteration``, ``previous`` and ``config`` of the start: the flags of ``intake``, else the
+        run's ``facts.json``."""
+        if self.verb == "intake":
+            names = ("plan_run", "iteration", "previous", "config")
+            return {name: getattr(self.args, name, None) for name in names}
+        try:
+            facts = json.loads((self.run_dir / "facts.json").read_text("utf-8"))
+            flags = facts["flags"]
+        except (AttributeError, OSError, ValueError, KeyError, TypeError):
+            return {}
+        return flags if isinstance(flags, dict) else {}
+
+
+def _value(value):
+    if value is None:
+        return "none"
+    if isinstance(value, bool):
+        return str(value).lower()
+    return re.sub(r"\s+", "_", str(value).strip()) or "none"
+
+
+def _verb_line(verb, status, fields):
+    parts = ["ITERCLICK", verb, status]
+    parts += [f"{key}={_value(value)}" for key, value in fields.items()]
+    return " ".join(parts)
+
+
+def _iso(epoch):
+    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def _as_stop(error, verb):
+    """The ``_Stop`` a typed error stands for, or None when the error is not one this skill names."""
+    if isinstance(error, _Stop):
+        return error
+    if isinstance(error, state.StateError):
+        stop = _Stop(
+            error.code, **({"iteration": error.iteration} if error.iteration else {})
+        )
+        stop.detail, stop.message = error.detail, error.message
+        return stop
+    if isinstance(error, team_config.ConfigError):
+        return _Stop(error.code, key=error.key_path)
+    if isinstance(error, inputs.InputError):
+        return _Stop(error.code, detail=error.detail)
+    if isinstance(error, clickup_api.ClickUpError) and error.reason != "not_allowed":
+        stop = _stop_for(clickup_api, error, verb)
+        if error.retry_at:
+            stop.fields["retry_after"] = _iso(error.retry_at)
+        return stop
+    return None
+
+
+def _prepare(ctx):
+    """Attach a verb that names its run folder, and take ``run.lock`` when no verb of this invocation holds it."""
+    run = getattr(ctx.args, "run", None)
+    if run is None:
+        return
+    run_dir = Path(os.path.abspath(run))
+    if not (run_dir / "state.json").is_file():
+        raise _Stop("E-CLK-RUN-NOT-FOUND")
+    held = state.held_lock(run_dir / "run.lock")
+    if held is None:
+        ctx.take_lock(run_dir, state.read_state(run_dir).get("form") or "resume")
+        return
+    ctx.attach(run_dir)
+    ctx.lock = held
+    ctx.form = held.get("form") or ctx.form
+
+
+def _execute(ctx):
+    """Run the handler; return ``(status, stop, fields)``. Every exception ends here: no traceback leaves."""
+    try:
+        _prepare(ctx)
+        fields = VERBS[ctx.verb](ctx) or {}
+        if not isinstance(fields, dict):
+            raise TypeError("a handler returns a dict")
+        return ctx.line_status, None, fields
+    except Exception as error:
+        try:
+            stop = _as_stop(error, ctx.verb)
+        except (
+            Exception
+        ):  # a typed error that cannot be turned into its stop is unexpected
+            stop = None
+        if stop is None or stop.code not in _CODES:
+            return "stop", _Stop(None, reason="unexpected"), {}
+        kind = _CODES[stop.code]["kind"]
+        return ("wait" if kind == "wait" else "stop"), stop, {}
+
+
+def _command(ctx):
+    """The ``--plan-run`` command of this run's start, or None when its flags are not known."""
+    flags = ctx.start_flags()
+    if not (flags.get("plan_run") and flags.get("iteration")):
+        return None
+    parts = [
+        COMMAND,
+        "--plan-run",
+        flags["plan_run"],
+        "--iteration",
+        flags["iteration"],
+    ]
+    if flags.get("previous"):
+        parts += ["--previous", flags["previous"]]
+    if flags.get("config"):
+        parts += ["--config", flags["config"]]
+    return " ".join(parts)
+
+
+def _next(ctx, code):
+    flags = ctx.start_flags()
+    if code in RESUMABLE and ctx.run_id:
+        config = getattr(ctx.args, "config", None) or flags.get("config")
+        return f"{COMMAND} --resume {ctx.run_id}" + (
+            f" --config {config}" if config else ""
+        )
+    return _command(ctx)
+
+
+def _values(ctx, status, stop):
+    """The values of the result block: what the run folder records, then what the stop means, then the handler's own."""
+    code = stop.code if stop else None
+    current = state.read_state(ctx.run_dir) if ctx.run_dir is not None else None
+    steps = (current or {}).get("steps", {})
+    ended = [s for s in state.STEPS if steps.get(s, {}).get("ended")]
+    codes = {}
+    for key in state.CODE_KEYS:
+        entry = ((current or {}).get("codes") or {}).get(key)
+        codes[key] = entry.get("code") if isinstance(entry, dict) else None
+    preview = ctx.run_dir / "preview.md" if ctx.run_dir is not None else None
+    values = {
+        "run": ctx.run_id,
+        "step": ended[-1] if ended else None,
+        "preview": str(preview) if preview is not None and preview.is_file() else None,
+        "codes": codes,
+        "counts": {},
+        "waits": [],
+        "escalations": [],
+        "stop": code,
+        "next": None,
+    }
+    if status != "ok":
+        values["outcome"] = "skipped" if code in state.SKIPPED_REASONS else "stopped"
+        values["next"] = _next(ctx, code)
+    if code == state.ITERATION_KEY:
+        ruling = (stop.detail or {}).get("ruling")
+        said = (
+            stop.message or "The iteration key is bound to another iteration"
+        ).rstrip(".")
+        values["waits"] = ["iteration-key ruling"]
+        values["escalations"] = [
+            f"{said}. To bind this iteration to that key, send the line: {ruling}"
+            if ruling
+            else said
+        ]
+        if ruling and _command(ctx):
+            values["next"] = f'{_command(ctx)} with the line "{ruling}"'
+    values.update({k: v for k, v in ctx.values.items() if k in BLOCK_KEYS})
+    if "outcome" not in values:
+        raise ValueError("a verb that prints the result block sets its outcome")
+    return values
+
+
+def _write_contract(ctx, values):
+    flags = ctx.start_flags()
+    plan_run = flags.get("plan_run")
+    if not plan_run or not Path(plan_run).is_dir():
+        return  # no planning folder: nothing can be written and the caller sees no contract
+    report = None
+    if values["stop"] != state.ITERATION_KEY:
+        if values["preview"]:
+            report = values["preview"]
+        elif ctx.run_dir is not None and (ctx.run_dir / "result.md").is_file():
+            report = str(ctx.run_dir / "result.md")
+    full = dict(
+        values, command=_command(ctx), report_path=report
+    )  # intake: flags known
+    try:
+        state.write_contract(plan_run, state.contract_text(full))
+    except state.StateError:
+        pass  # the planning folder cannot be written: the caller sees no contract and says so
+
+
+def _release(ctx, status):
+    if ctx.lock is not None and (status != "ok" or ctx.verb in TERMINAL):
+        held, ctx.lock = (
+            ctx.lock,
+            None,
+        )  # cleared first: a failed release is never tried twice
+        try:
+            state.release(ctx.run_dir / "run.lock", held)
+        except (OSError, state.StateError):
+            pass  # the lock stays on disk; the next invocation reports it as held
+
+
+def _conclude(ctx, status, stop, fields):
+    """Record, write ``result.md`` and the contract, release the lock; return ``(line, block, exit code)``."""
+    code = stop.code if stop else None
+    if stop is None:
+        shown, exit_code = fields, ctx.exit_code
+    else:
+        shown = ({"code": code} if code else {}) | stop.fields
+        exit_code = (_CODES[code]["exit"] or 2) if code else 1
+    if ctx.run_dir is not None:
+        step = state.STEP_OF.get(ctx.verb)
+        stopped = (
+            {
+                "code": code,
+                "step": step,
+                "retry_after": stop.fields.get("retry_after"),
+                **({} if code else {"reason": "unexpected"}),
+            }
+            if stop
+            else None
+        )
+        note = (
+            None if stop is None else (f"code={code}" if code else "reason=unexpected")
+        )
+        state.record(
+            ctx.run_dir,
+            ctx.verb,
+            ctx.inputs,
+            ctx.outputs,
+            "ok" if stop is None else status,
+            note=note,
+            stop=stopped,
+        )
+    line = _verb_line(ctx.verb, status, shown)
+    block = ""
+    if status != "ok" or ctx.verb in BLOCK_ON_OK:
+        values = _values(ctx, status, stop)
+        block = state.result_block(values)
+        if clickup_api.holds_token(line + block):
+            raise ValueError("the output holds the token")
+        if ctx.run_dir is not None:
+            state.write_result(ctx.run_dir, values)
+        if ctx.form == "plan-run" and (status != "ok" or ctx.verb == "finish"):
+            _write_contract(ctx, values)
+    _release(ctx, status)
+    return line, block, exit_code
+
+
+def _unexpected(ctx):
+    """Conclude a verb whose own ending failed: every step is guarded on its own, nothing escapes.
+
+    Prints the closed line, then the block of an unexpected stop (outcome stopped, stop null, built without reading
+    the run folder again), and on a plan-run start writes the contract row failed/unexpected. Returns exit code 1."""
+    try:
+        _release(ctx, "stop")
+    except Exception:
+        pass
+    line = _verb_line(ctx.verb, "stop", {"reason": "unexpected"})
+    values = {"outcome": "stopped", "stop": None, "run": ctx.run_id, "preview": None}
+    try:
+        block = state.result_block(values)
+        if clickup_api.holds_token(line + block):
+            block = ""
+    except Exception:
+        block = ""
+    if block:
+        if ctx.run_dir is not None:
+            try:
+                state.write_result(ctx.run_dir, values)
+            except Exception:
+                pass
+        if ctx.form == "plan-run":
+            try:
+                _write_contract(ctx, values)
+            except Exception:
+                pass
+    print(line)
+    if block:
+        print(block, end="")
+    return 1
+
+
+def run_verb(ctx):
+    """Run one verb of the run: print its one line (and the result block when it has one) and return the exit code."""
+    if ctx.verb not in VERBS:
+        # a verb no increment has built yet: one closed line, nothing written, no lock, no block
+        print(_verb_line(ctx.verb, "stop", {"reason": "unexpected"}))
+        return 1
+    status, stop, fields = _execute(ctx)
+    try:
+        if clickup_api.holds_token(_verb_line(ctx.verb, status, fields)):
+            raise ValueError("the output holds the token")
+        line, block, exit_code = _conclude(ctx, status, stop, fields)
+    except Exception:
+        return _unexpected(ctx)
+    print(line)
+    if block:
+        print(block, end="")
+    return exit_code
+
+
+def _check_usage(parser, args):
+    """The usage stops that argparse cannot say (design 3): each one prints usage and writes nothing."""
+    fail = parser.verb_parsers[args.verb].error
+    for name in ("plan_run", "previous"):
+        value = getattr(args, name, None)
+        if value is not None and not (
+            os.path.isabs(value) or (name == "previous" and value == "none")
+        ):
+            fail(f"--{name.replace('_', '-')} must be an absolute path")
+    for name in ("iteration", "run_id", "run", "ruling"):
+        value = getattr(args, name, None)
+        if value is not None and not value.strip():
+            fail(f"--{name.replace('_', '-')} must not be empty")
+    flag = given = None
+    if args.verb == "intake":
+        flag, given = "--ruling", args.ruling is not None
+    elif args.verb == "resume":
+        flag, given = "--take-over", args.take_over
+    if flag:
+        words = ("source", "by", "channel", "at")
+        if given and not all(getattr(args, name) for name in words):
+            fail(f"{flag} needs --source, --by, --channel and --at")
+        if not given and any(getattr(args, n) for n in (*words, "relayed_by")):
+            fail(
+                f"--source, --by, --channel, --relayed-by and --at go only with {flag}"
+            )
+    if args.verb == "texts" and args.retry and not args.prepare:
+        fail("--retry goes only with --prepare")
+
+
+def main(
+    argv=None,
+    transport=None,
+    runner=None,
+    *,
+    now=None,
+    sleep=None,
+    clock=None,
+    env=None,
+    home=None,
+    project_root=None,
+):
+    """Run one verb. The C-0 positional order stays; the keyword arguments inject time, the environment and the
+    two folders a lookup uses, so a test never reads the real ones. ``now`` is a ``time.time`` stand-in."""
     parser = build_parser()
     try:
         args = parser.parse_args(argv)
+        _check_usage(parser, args)
     except SystemExit as exit_:
         return int(exit_.code or 0)
-    return probe(args, transport=transport, runner=runner)
+    if args.verb == "probe":
+        return probe(args, transport=transport, runner=runner)
+    ctx = Context(
+        args,
+        transport,
+        runner,
+        now or time.time,
+        sleep or time.sleep,
+        clock or time.monotonic,
+        os.environ if env is None else env,
+        Path(home) if home is not None else Path.home(),
+        Path(project_root) if project_root is not None else Path.cwd(),
+    )
+    return run_verb(ctx)
 
 
 if __name__ == "__main__":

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
375a376,385
> def read_state(run_dir):
>     """The run's ``state.json`` as a dict; ``E-CLK-STATE-INVALID`` when it cannot be read."""
>     return _read_state(run_dir)
> 
> 
> def held_lock(path):
>     """The record of the lock at ``path``; ``{}`` when it exists but cannot be read; None when there is no lock."""
>     return _read_lock(path)
> 
> 
400c410,412
< def record(run_dir, verb, inputs, outputs, status, step=None, ended=None):
---
> def record(
>     run_dir, verb, inputs, outputs, status, step=None, ended=None, note=None, stop=None
> ):
406a419,421
> 
>     ``note`` is one more word group for the record line (``code=E-CLK-AUTH``). ``stop`` is the ``state.json`` ``stop``
>     entry (``code``, ``step``, ``retry_after``) of a verb that stopped; an ``ok`` verb clears it.
428a444,447
>     if status == "ok":
>         state["stop"] = None
>     elif stop is not None:
>         state["stop"] = stop
432c451,453
<         f"{at} {verb} {status}" + (f" step={step}" if step else ""),
---
>         f"{at} {verb} {status}"
>         + (f" step={step}" if step else "")
>         + (f" {note}" if note else ""),
764a786,973
> 
> 
> # ---------------------------------------------------------------- the result block and the contract text (design 3, 12.3)
> RESULT_TEMPLATE = SKILL_BASE / "templates" / "build" / "result.md"
> OUTCOMES = ("awaiting-approval", "complete", "partial", "skipped", "stopped")
> WAITS = (
>     "preview approval",
>     "push approval",
>     "rollover approval",
>     "hand-made approval",
>     "iteration-key ruling",
> )
> COUNT_KEYS = (
>     "create",
>     "unchanged",
>     "update",
>     "close",
>     "comment",
>     "reassign",
>     "leave",
>     "handmade",
>     "unknown",
> )
> CODE_KEYS = ("push", "rollover", "handmade")
> MARKERS = (
>     "RUN",
>     "STEP",
>     "OUTCOME",
>     "PREVIEW",
>     "CODES",
>     "COUNTS",
>     "WAITS",
>     "ESCALATIONS",
>     "STOP",
>     "NEXT",
> )
> # the two stops that make a ``skipped`` outcome, and the reason word each gives the contract
> SKIPPED_REASONS = {
>     "E-CLK-NO-TOKEN": "no_token",
>     "E-CLK-CONFIG-MISSING": "config_missing",
> }
> CONTRACT_VERSION = "1"
> RE_MARKER = re.compile(r"\{\{([A-Z_]+)\}\}")
> RE_CODE12 = re.compile(r"[0-9a-f]{12}")
> RE_WORD = re.compile(r"[A-Za-z][A-Za-z0-9_-]*")
> # plain words a YAML reader would not take as text
> YAML_WORDS = frozenset({"null", "true", "false", "yes", "no", "on", "off", "y", "n"})
> 
> 
> def _text(value):
>     """A YAML double-quoted scalar (a JSON string, ASCII only)."""
>     return json.dumps(value, ensure_ascii=True)
> 
> 
> def _word(value):
>     """null, a plain word (a run id, a step, an outcome, a code), or a quoted string."""
>     if value is None:
>         return "null"
>     if RE_WORD.fullmatch(value) and value.lower() not in YAML_WORDS:
>         return value
>     return _text(value)
> 
> 
> def _check_text(value, what, none_ok=True):
>     if value is None and none_ok:
>         return value
>     if not isinstance(value, str) or not value.strip() or "\n" in value:
>         raise ValueError(f"{what} must be one non-empty line of text")
>     return value
> 
> 
> def _block_values(values):
>     """The ten keys of the result block, each checked against the closed lists of design 3 and 12.3."""
>     if not isinstance(values, dict):
>         raise ValueError("the result values are a dict")
>     outcome = values.get("outcome")
>     if outcome not in OUTCOMES:
>         raise ValueError(f"outcome must be one of {OUTCOMES}")
>     step = values.get("step")
>     if step is not None and step not in STEPS:
>         raise ValueError(f"step must be one of {STEPS} or None")
>     stop = values.get("stop")
>     if stop is not None and stop not in _CODES:
>         raise ValueError("stop must be a code of error-codes.json or None")
>     codes = dict(values.get("codes") or {})
>     if set(codes) - set(CODE_KEYS):
>         raise ValueError(f"codes has only {CODE_KEYS}")
>     codes = {key: codes.get(key) for key in CODE_KEYS}
>     if any(c is not None and not RE_CODE12.fullmatch(str(c)) for c in codes.values()):
>         raise ValueError("a code is 12 lower-case hex digits or None")
>     counts = dict(values.get("counts") or {})
>     if set(counts) - set(COUNT_KEYS):
>         raise ValueError(f"counts has only {COUNT_KEYS}")
>     counts = {key: counts.get(key, 0) for key in COUNT_KEYS}
>     if any(type(n) is not int or n < 0 for n in counts.values()):
>         raise ValueError("a count is a whole number, 0 or more")
>     waits = list(values.get("waits") or [])
>     if any(w not in WAITS for w in waits):
>         raise ValueError(f"a wait is one of {WAITS}")
>     escalations = list(values.get("escalations") or [])
>     for line in escalations:
>         _check_text(line, "an escalation", none_ok=False)
>     preview = _check_text(values.get("preview"), "preview")
>     if preview is not None and not os.path.isabs(preview):
>         raise ValueError("preview is an absolute path or None")
>     return {
>         "RUN": _word(_check_text(values.get("run"), "run")),
>         "STEP": _word(step),
>         "OUTCOME": _word(outcome),
>         "PREVIEW": "null" if preview is None else _text(preview),
>         "CODES": json.dumps(codes, ensure_ascii=True),
>         "COUNTS": json.dumps(counts, ensure_ascii=True),
>         "WAITS": json.dumps(waits, ensure_ascii=True),
>         "ESCALATIONS": json.dumps(escalations, ensure_ascii=True),
>         "STOP": _word(stop),
>         "NEXT": "null"
>         if values.get("next") is None
>         else _text(_check_text(values["next"], "next", none_ok=False)),
>     }
> 
> 
> def result_block(values):
>     """The result block of design section 3 as YAML text, filled into ``templates/build/result.md``.
> 
>     ``values`` holds ``outcome`` and, each optional, ``run``, ``step``, ``preview``, ``codes`` (a dict of the three
>     12-hex codes or None), ``counts`` (a dict of the nine counts, missing ones 0), ``waits``, ``escalations``, ``stop``
>     (an ``E-CLK`` code) and ``next``. A value outside the closed lists is a ``ValueError``; so is a template whose
>     markers are not exactly the ten this function fills. Standard library only; PyYAML reads the result.
>     """
>     filled = _block_values(values)
>     template = RESULT_TEMPLATE.read_text(encoding="utf-8")
>     found = RE_MARKER.findall(template)
>     if sorted(found) != sorted(MARKERS):
>         raise ValueError("the result template's markers are not the ten of the block")
>     return RE_MARKER.sub(lambda m: filled[m.group(1)], template)
> 
> 
> def worker_fields(values):
>     """``(worker_status, reason)`` of the outcome table of design 12.3, from ``outcome`` and ``stop``."""
>     outcome, stop = values.get("outcome"), values.get("stop")
>     if outcome == "complete":
>         return "succeeded", None
>     if outcome in ("awaiting-approval", "partial"):
>         return "partial", None
>     if outcome == "skipped":
>         if stop not in SKIPPED_REASONS:
>             raise ValueError("a skipped run is stopped by no token or no team file")
>         return "failed", SKIPPED_REASONS[stop]
>     if outcome == "stopped":
>         if stop == ITERATION_KEY:
>             return "partial", None
>         return "failed", stop or "unexpected"
>     raise ValueError(f"outcome must be one of {OUTCOMES}")
> 
> 
> def contract_text(values):
>     """The text of ``clickup/return-contract.yaml``: the WC-4 worker fields, then the result block (design 12.3).
> 
>     ``worker_status`` and ``reason`` follow the outcome table (``worker_fields``) unless ``values`` names them.
>     ``command`` and ``report_path`` are text or None; ``artifacts`` is always empty and ``blocked_question`` null.
>     """
>     block = result_block(values)
>     status, reason = worker_fields(values)
>     status = values.get("worker_status", status)
>     reason = values.get("reason", reason)
>     if status not in ("succeeded", "partial", "failed"):
>         raise ValueError("worker_status is succeeded, partial or failed")
>     report = _check_text(values.get("report_path"), "report_path")
>     if report is not None and not os.path.isabs(report):
>         raise ValueError("report_path is an absolute path or None")
>     command = _check_text(values.get("command"), "command")
>     head = [
>         f"worker_contract_version: {_text(CONTRACT_VERSION)}",
>         f"worker_status: {status}",
>         f"command: {'null' if command is None else _text(command)}",
>         f"report_path: {'null' if report is None else _text(report)}",
>         "artifacts: []",
>         "blocked_question: null",
>         f"reason: {_word(reason)}",
>     ]
>     return "\n".join(head) + "\n" + block
> 
> 
> def write_result(run_dir, values):
>     """Write ``<run folder>/result.md`` whole (the result block) and return its path."""
>     path = Path(run_dir) / "result.md"
>     _atomic_write(path, result_block(values))
>     return path
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
```
iteration_clickup_return:
  run: {{RUN}}
  step: {{STEP}}
  outcome: {{OUTCOME}}
  preview: {{PREVIEW}}
  codes: {{CODES}}
  counts: {{COUNTS}}
  waits: {{WAITS}}
  escalations: {{ESCALATIONS}}
  stop: {{STOP}}
  next: {{NEXT}}
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/prompts/prompt-clickup-text.md
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/record.md
```
Status: incomplete

# Record of one run of the iteration ClickUp skill

## Verbs

<!-- fill -->

## Stops and waits

<!-- fill -->

## Findings

<!-- fill -->

<!-- finish alone sets the first line to "Status: complete", and only when the outcome is complete -->
```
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
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## FILE tests/skills/iteration_clickup/test_driver.py
```
"""The verb framework of ``scripts/iterclick.py`` (design sections 3, 6, 12.3 and 14) and the
result block and contract text of ``lib/state.py``.

No verb of the run is built by this increment's framework task, so every case registers a
stub handler in ``iterclick.VERBS`` and runs it through ``main`` (``verbs.VerbRunner``).
Each refusal sits beside a passing case. The fake ClickUp records every request; the runner
asserts after each call that it saw no ``POST``, ``PUT`` or ``DELETE``.
"""

import hashlib
import inspect
import json
import re
import shutil
from pathlib import Path

import pytest
import yaml

from tests.skills.test_coordinator_protocol import check_templates_stub_first

from .loader import SKILL, load_api
from .verbs import (
    ITERATION_ID,
    RUN_ID,
    VerbRunner,
    iterclick,
    listing,
    make_plan_run,
    make_run,
    state,
)

api = load_api()
TOKEN = "sentinel-made-up-token"
CODES = json.loads((SKILL / "data" / "error-codes.json").read_text(encoding="utf-8"))[
    "codes"
]
NINE = (
    "intake",
    "import",
    "resume",
    "read",
    "derive",
    "texts",
    "preview",
    "status",
    "finish",
)
FIRST = {"intake": "plan-run", "resume": "resume", "status": "status"}
ABSOLUTE_PLAN = "/made-up-planning-run"
TEMPLATES = SKILL / "templates"


@pytest.fixture
def runner(tmp_path, capsys):
    return VerbRunner(tmp_path, capsys)


@pytest.fixture
def token(monkeypatch):
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


def stub(monkeypatch, verb, handler):
    monkeypatch.setitem(iterclick.VERBS, verb, handler)


def raising(error):
    def handler(ctx):
        raise error

    return handler


def argv_for(verb, run_dir, plan_run, mode="--prepare"):
    return {
        "intake": ["intake", "--plan-run", str(plan_run), "--iteration", ITERATION_ID],
        "resume": ["resume", "--run-id", RUN_ID],
        "status": ["status", "--run-id", RUN_ID],
        "texts": ["texts", mode, "--run", str(run_dir)],
    }.get(verb, [verb, "--run", str(run_dir)])


def contract_of(plan):
    folder = plan / "clickup"
    assert [p.name for p in folder.iterdir()] == ["return-contract.yaml"]
    return yaml.safe_load((folder / "return-contract.yaml").read_text("utf-8"))


# --- the parser --------------------------------------------------------------------------------


def test_the_parser_knows_the_nine_verbs_and_probe_and_no_apply_or_ruling():
    verbs = set(iterclick.build_parser().verb_parsers)
    assert verbs == {*NINE, "probe"}
    assert not {"apply", "ruling"} & verbs


@pytest.mark.parametrize("word", ["apply", "ruling"])
def test_apply_and_ruling_are_refused_as_verbs(runner, tmp_path, word):
    before = listing(tmp_path)
    done = runner.run(word, "--run", str(tmp_path))
    assert done.code == 2 and done.out == "" and "usage:" in done.err
    assert listing(tmp_path) == before and runner.fake.requests == []


def test_main_keeps_the_c0_positional_order_and_adds_keyword_arguments():
    params = inspect.signature(iterclick.main).parameters
    names = list(params)
    assert names[:3] == ["argv", "transport", "runner"]
    keyword_only = {n for n, p in params.items() if p.kind is p.KEYWORD_ONLY}
    assert keyword_only == {"now", "sleep", "clock", "env", "home", "project_root"}


# --- one line per verb --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "verb, mode",
    [(v, "--prepare") for v in NINE] + [("texts", "--check")],
    ids=[*NINE, "texts-check"],
)
def test_each_verb_prints_exactly_one_iterclick_line(
    runner, tmp_path, monkeypatch, verb, mode
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def handler(ctx):
        if verb in FIRST:
            ctx.take_lock(run_dir, FIRST[verb])
        if verb in ("finish", "status"):
            ctx.values["outcome"] = "complete"
        return {"seen": verb}

    stub(monkeypatch, verb, handler)
    done = runner.run(*argv_for(verb, run_dir, plan, mode))
    assert done.code == 0 and done.err == ""
    assert done.lines == [f"ITERCLICK {verb} ok seen={verb}"]
    if verb in ("finish", "status"):
        assert done.block["outcome"] == "complete"
    else:
        assert done.out == done.line + "\n"  # no block after a verb that goes on


def test_the_fields_of_a_line_are_one_word_each(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    fields = {"agent": "text writer", "n": 3, "flag": True, "gone": None}
    stub(monkeypatch, "read", lambda ctx: dict(fields))
    done = runner.run("read", "--run", str(run_dir))
    assert done.line == "ITERCLICK read ok agent=text_writer n=3 flag=true gone=none"


def test_a_verb_with_no_handler_prints_one_closed_line_and_writes_nothing(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    monkeypatch.setattr(iterclick, "VERBS", {})
    before = listing(tmp_path)
    for argv in (
        ["read", "--run", str(run_dir)],
        argv_for("intake", run_dir, plan),
    ):
        done = runner.run(*argv)
        assert done.out == f"ITERCLICK {argv[0]} stop reason=unexpected\n"
        assert done.code == 1 and done.err == ""
    assert listing(tmp_path) == before and not (plan / "clickup").exists()


# --- usage stops -------------------------------------------------------------------------------

REMOVED = [
    "--import-receipt",
    "--default-repo",
    "--due",
    "--list",
    "--caller",
    "--output-dir",
    "--unattended",
]
VERB_LINES = {
    "intake": ["intake", "--plan-run", ABSOLUTE_PLAN, "--iteration", "i"],
    "resume": ["resume", "--run-id", "x"],
    "status": ["status", "--run-id", "x"],
    "read": ["read", "--run", "/made-up-run"],
    "finish": ["finish", "--run", "/made-up-run"],
}


def assert_usage_stop(runner, tmp_path, *argv):
    before = listing(tmp_path)
    done = runner.run(*argv)
    assert done.code == 2 and done.out == "", done.out
    assert "usage:" in done.err and "Traceback" not in done.err
    assert listing(tmp_path) == before and runner.fake.requests == []
    assert not Path(ABSOLUTE_PLAN).exists()


@pytest.mark.parametrize("verb", list(VERB_LINES))
@pytest.mark.parametrize("flag", REMOVED)
def test_a_removed_flag_gives_usage_and_no_block(
    runner, tmp_path, monkeypatch, verb, flag
):
    stub(monkeypatch, verb, lambda ctx: {})
    value = [] if flag == "--unattended" else ["x"]
    assert_usage_stop(runner, tmp_path, *VERB_LINES[verb], flag, *value)


def test_the_same_commands_without_a_removed_flag_pass_the_usage_check():
    for argv in VERB_LINES.values():
        parser = iterclick.build_parser()
        iterclick._check_usage(parser, parser.parse_args(argv))


BAD_MIXES = {
    "two start forms": [*VERB_LINES["intake"], "--resume", "icu-x"],
    "plan-run without iteration": ["intake", "--plan-run", ABSOLUTE_PLAN],
    "iteration without plan-run": ["intake", "--iteration", "i"],
    "previous without plan-run": ["read", "--run", "/r", "--previous", "none"],
    "refresh on intake": [*VERB_LINES["intake"], "--refresh"],
    "refresh on read": [*VERB_LINES["read"], "--refresh"],
    "take-over on intake": [*VERB_LINES["intake"], "--take-over"],
    "take-over on status": [*VERB_LINES["status"], "--take-over"],
    "a relative plan-run": ["intake", "--plan-run", "rel/dir", "--iteration", "i"],
    "a relative previous": [*VERB_LINES["intake"], "--previous", "rel/dir"],
    "take-over without the words": [*VERB_LINES["resume"], "--take-over"],
    "take-over missing the time": [
        *VERB_LINES["resume"],
        *["--take-over", "--source", "w", "--by", "clay", "--channel", "chat"],
    ],
    "words without take-over": [*VERB_LINES["resume"], "--source", "w"],
    "a ruling without the words": [
        *VERB_LINES["intake"],
        "--ruling",
        "iteration-key a b",
    ],
    "words without a ruling": [*VERB_LINES["intake"], "--by", "clay"],
    "a dashboard channel": [
        *VERB_LINES["resume"],
        *["--take-over", "--source", "w", "--by", "c", "--channel", "dashboard"],
        *["--at", "t"],
    ],
    "an empty iteration": ["intake", "--plan-run", ABSOLUTE_PLAN, "--iteration", " "],
    "retry with check": ["texts", "--check", "--run", "/r", "--retry"],
    "both texts modes": ["texts", "--prepare", "--check", "--run", "/r"],
    "no texts mode": ["texts", "--run", "/r"],
    "a run verb with no run": ["read"],
}


@pytest.mark.parametrize("name", list(BAD_MIXES))
def test_a_bad_flag_mix_gives_usage_and_writes_nothing(
    runner, tmp_path, monkeypatch, name
):
    for verb in NINE:
        stub(monkeypatch, verb, lambda ctx: {})
    assert_usage_stop(runner, tmp_path, *BAD_MIXES[name])


PASSING_MIXES = [
    VERB_LINES["intake"],
    [*VERB_LINES["intake"], "--previous", "none"],
    [*VERB_LINES["intake"], "--previous", "/abs/dir", "--config", "/abs/team.json"],
    [*VERB_LINES["intake"], "--ruling", "iteration-key a b"]
    + ["--source", "w", "--by", "clay", "--channel", "chat", "--at", "t"],
    [*VERB_LINES["intake"], "--ruling", "iteration-key a b"]
    + ["--source", "w", "--by", "clay", "--channel", "relay", "--relayed-by", "co"]
    + ["--at", "t"],
    [*VERB_LINES["resume"], "--refresh", "--config", "/abs/team.json"],
    [*VERB_LINES["resume"], "--take-over", "--source", "w", "--by", "clay"]
    + ["--channel", "chat", "--at", "t"],
    VERB_LINES["status"],
    ["texts", "--prepare", "--run", "/r", "--retry"],
    ["texts", "--check", "--run", "/r"],
]


@pytest.mark.parametrize("argv", PASSING_MIXES, ids=lambda a: " ".join(a)[:70])
def test_the_good_mixes_pass_the_usage_check(argv):
    parser = iterclick.build_parser()
    iterclick._check_usage(parser, parser.parse_args(argv))


# --- stops, waits and exit codes ---------------------------------------------------------------

STOPPING = [c for c in CODES if c["exit"] is not None and c["kind"] in ("stop", "wait")]


@pytest.mark.parametrize("entry", STOPPING, ids=lambda c: c["code"])
def test_a_stop_prints_its_code_the_exit_of_the_table_and_the_block_last(
    runner, tmp_path, monkeypatch, entry
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    code = entry["code"]
    stub(monkeypatch, "read", raising(iterclick._Stop(code)))
    done = runner.run("read", "--run", str(run_dir))
    word = "wait" if entry["kind"] == "wait" else "stop"
    assert done.code == entry["exit"]
    assert done.line == f"ITERCLICK read {word} code={code}"
    assert done.out.endswith(done.block_text) and done.out.startswith(done.line)
    skipped = code in ("E-CLK-NO-TOKEN", "E-CLK-CONFIG-MISSING")
    assert done.block["stop"] == code
    assert done.block["outcome"] == ("skipped" if skipped else "stopped")
    assert (run_dir / "result.md").read_text("utf-8") == done.block_text
    assert not (run_dir / "run.lock").exists()
    recorded = state.read_state(run_dir)["stop"]
    assert recorded == {"code": code, "step": "S1", "retry_after": None}
    last = (run_dir / "record.md").read_text("utf-8").splitlines()[-1]
    assert last.endswith(f" read {word} step=S1 code={code}")


def test_a_stop_after_a_good_verb_keeps_the_ended_step_in_the_block(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", lambda ctx: {})
    stub(monkeypatch, "derive", raising(iterclick._Stop("E-CLK-PLAN-SHAPE", key="x")))
    assert runner.run("read", "--run", str(run_dir)).code == 0
    done = runner.run("derive", "--run", str(run_dir))
    assert done.line == "ITERCLICK derive stop code=E-CLK-PLAN-SHAPE key=x"
    assert done.block["step"] == "S1" and done.block["run"] == RUN_ID
    assert state.read_state(run_dir)["steps"]["S2"]["ended"] is False


def test_an_ok_verb_clears_an_earlier_stop(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-READ", reason="network")))
    assert runner.run("read", "--run", str(run_dir)).code == 3
    assert state.read_state(run_dir)["stop"]["code"] == "E-CLK-READ"
    stub(monkeypatch, "read", lambda ctx: {})
    assert runner.run("read", "--run", str(run_dir)).code == 0
    assert state.read_state(run_dir)["stop"] is None


def test_a_run_folder_that_does_not_exist_is_run_not_found_with_a_block(
    runner, tmp_path, monkeypatch
):
    stub(monkeypatch, "read", lambda ctx: {})
    before = listing(tmp_path)
    done = runner.run("read", "--run", str(tmp_path / "no-such-run"))
    assert (
        done.code == 2 and done.line == "ITERCLICK read stop code=E-CLK-RUN-NOT-FOUND"
    )
    assert done.block["run"] is None and done.block["stop"] == "E-CLK-RUN-NOT-FOUND"
    assert listing(tmp_path) == before


def test_a_finishing_verb_sets_the_line_word_and_the_exit_code(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)

    def finish(ctx):
        ctx.values["outcome"] = "awaiting-approval"
        ctx.values["waits"] = ["preview approval"]
        ctx.line_status, ctx.exit_code = "wait", 5
        return {"outcome": "awaiting-approval"}

    stub(monkeypatch, "finish", finish)
    done = runner.run("finish", "--run", str(run_dir))
    assert done.code == 5
    assert done.line == "ITERCLICK finish wait outcome=awaiting-approval"
    assert done.block["waits"] == ["preview approval"]
    assert state.read_state(run_dir)["steps"]["S9"]["ended"] is True


def test_a_finishing_verb_without_an_outcome_is_an_unexpected_stop(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "finish", lambda ctx: {})
    done = runner.run("finish", "--run", str(run_dir))
    # the block follows the line now: an unexpected ending is a stop like any other
    assert done.code == 1 and done.line == "ITERCLICK finish stop reason=unexpected"
    assert done.block["outcome"] == "stopped" and done.block["stop"] is None
    assert not (run_dir / "run.lock").exists()


def broken(*args, **kwargs):
    raise OSError("disk trouble")


def test_a_failure_while_ending_still_prints_the_block_and_writes_the_contract(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, "read", lambda ctx: {})
    monkeypatch.setattr(state, "record", broken)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.err == "" and "Traceback" not in done.out
    assert done.line == "ITERCLICK read stop reason=unexpected"
    assert done.out.endswith(done.block_text) and done.block["outcome"] == "stopped"
    assert done.block["stop"] is None and done.block["run"] == RUN_ID
    contract = contract_of(plan)
    assert (contract["worker_status"], contract["reason"]) == ("failed", "unexpected")
    assert contract["iteration_clickup_return"] == done.block
    assert not (run_dir / "run.lock").exists()


def test_a_failure_while_ending_without_a_planning_folder_writes_no_contract(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path, plan_run=tmp_path / "no-such-plan")
    stub(monkeypatch, "read", lambda ctx: {})
    monkeypatch.setattr(state, "record", broken)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.err == "" and done.block["outcome"] == "stopped"
    assert not (tmp_path / "no-such-plan").exists()


def test_a_failure_while_ending_on_a_resume_writes_no_contract(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def resume(ctx):
        ctx.take_lock(run_dir, "resume")

    stub(monkeypatch, "resume", resume)
    monkeypatch.setattr(state, "record", broken)
    done = runner.run(*argv_for("resume", run_dir, plan))
    assert done.code == 1 and done.block["outcome"] == "stopped"
    assert not (plan / "clickup").exists()


def test_a_lock_that_cannot_be_removed_does_not_change_the_result(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-AUTH")))
    monkeypatch.setattr(state, "release", broken)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 4 and done.line == "ITERCLICK read stop code=E-CLK-AUTH"
    assert done.err == "" and done.block["stop"] == "E-CLK-AUTH"


def test_a_release_that_fails_in_any_other_way_ends_as_one_unexpected_stop(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-AUTH")))

    def explode(*args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(state, "release", explode)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.err == "" and "Traceback" not in done.out
    assert done.line == "ITERCLICK read stop reason=unexpected"
    assert done.block["outcome"] == "stopped" and done.block["stop"] is None
    assert contract_of(plan)["reason"] == "unexpected"


def test_a_typed_error_that_cannot_become_its_stop_is_unexpected_not_a_traceback(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    # a retry time no calendar holds: turning it into a date raises inside the catch
    stub(monkeypatch, "read", raising(api.ClickUpError("rate_limited", 10**30)))
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.err == "" and "Traceback" not in done.out
    assert done.line == "ITERCLICK read stop reason=unexpected"
    assert done.block["outcome"] == "stopped"


# --- typed errors and unexpected ones ----------------------------------------------------------


def test_typed_errors_become_their_closed_stops(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    cases = [
        (
            state.StateError("E-CLK-STATE-INVALID", "text", iteration="demo"),
            4,
            "ITERCLICK read stop code=E-CLK-STATE-INVALID iteration=demo",
        ),
        (
            api.ClickUpError("auth"),
            4,
            "ITERCLICK read stop code=E-CLK-AUTH step=read",
        ),
        (
            api.ClickUpError("rate_limited", retry_at=1_797_000_060),
            3,
            "ITERCLICK read stop code=E-CLK-RATE-LIMITED step=read "
            "retry_after=2026-12-11T14:41:00Z",
        ),
        (
            api.ClickUpError("network"),
            3,
            "ITERCLICK read stop code=E-CLK-READ step=read reason=network",
        ),
    ]
    for error, exit_code, line in cases:
        stub(monkeypatch, "read", raising(error))
        done = runner.run("read", "--run", str(run_dir))
        assert (done.code, done.line) == (exit_code, line)
        assert not (run_dir / "run.lock").exists()
    recorded = state.read_state(run_dir)["stop"]
    assert recorded["code"] == "E-CLK-READ" and recorded["retry_after"] is None


def test_the_rate_limit_time_reaches_state_json(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", raising(api.ClickUpError("rate_limited", 1_797_000_060)))
    runner.run("read", "--run", str(run_dir))
    stop = state.read_state(run_dir)["stop"]
    assert stop["retry_after"] == "2026-12-11T14:41:00Z"


def test_a_write_the_client_refuses_is_unexpected_not_a_read_failure(
    runner, tmp_path, monkeypatch, token
):
    run_dir = make_run(tmp_path)

    def handler(ctx):
        ctx.client().request("POST", "/list/abc/task", {"name": "x"})

    stub(monkeypatch, "read", handler)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.line == "ITERCLICK read stop reason=unexpected"
    assert runner.fake.requests == []


def test_an_injected_exception_prints_unexpected_with_no_traceback_and_exit_1(
    runner, tmp_path, monkeypatch, token
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, "read", raising(RuntimeError("boom " + TOKEN)))
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.line == "ITERCLICK read stop reason=unexpected"
    assert "Traceback" not in done.out + done.err and done.err == ""
    assert TOKEN not in done.out + (run_dir / "record.md").read_text("utf-8")
    assert done.block["outcome"] == "stopped" and done.block["stop"] is None
    assert not (run_dir / "run.lock").exists()
    recorded = state.read_state(run_dir)["stop"]
    assert recorded == {
        "code": None,
        "step": "S1",
        "retry_after": None,
        "reason": "unexpected",
    }
    assert "read stop step=S1 reason=unexpected" in (run_dir / "record.md").read_text()
    contract = contract_of(plan)
    assert contract["worker_status"] == "failed" and contract["reason"] == "unexpected"


def test_the_token_never_reaches_a_line_or_a_file(runner, tmp_path, monkeypatch, token):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", lambda ctx: {"note": TOKEN})
    done = runner.run("read", "--run", str(run_dir))
    assert done.line == "ITERCLICK read stop reason=unexpected"
    assert TOKEN not in done.out + done.err
    everything = "".join(
        p.read_text("utf-8") for p in run_dir.rglob("*") if p.is_file()
    )
    assert TOKEN not in everything


# --- the record and the hashes -----------------------------------------------------------------


def test_a_verb_appends_one_record_line_and_records_its_hashes(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    source = run_dir / "inputs" / "plan-projection.json"
    source.write_text('{"v": 1}', encoding="utf-8")

    def handler(ctx):
        (ctx.run_dir / "live" / "clickup-1.json").write_text("[]", encoding="utf-8")
        ctx.inputs.append("inputs/plan-projection.json")
        ctx.outputs.append("live/clickup-1.json")
        return {}

    stub(monkeypatch, "read", handler)
    before = (run_dir / "record.md").read_text("utf-8").splitlines()
    runner.run("read", "--run", str(run_dir))
    after = (run_dir / "record.md").read_text("utf-8").splitlines()
    assert len(after) == len(before) + 1 and after[0] == "Status: incomplete"
    assert after[-1].endswith(" read ok step=S1")
    entry = state.read_state(run_dir)["steps"]["S1"]
    sha = hashlib.sha256
    assert entry["ended"] is True
    assert entry["inputs"] == {
        "inputs/plan-projection.json": sha(b'{"v": 1}').hexdigest()
    }
    assert entry["outputs"] == {"live/clickup-1.json": sha(b"[]").hexdigest()}
    assert not list(run_dir.rglob("*.tmp"))


# --- the run lock ------------------------------------------------------------------------------


def test_the_first_verb_takes_run_lock_and_the_next_one_keeps_it(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path, form="plan-run")
    lock = run_dir / "run.lock"
    seen = []

    def handler(ctx):
        seen.append(lock.exists())
        return {}

    stub(monkeypatch, "read", handler)
    stub(monkeypatch, "derive", handler)
    runner.run("read", "--run", str(run_dir))
    held = json.loads(lock.read_text("utf-8"))
    assert (
        held["verb"] == "read" and held["run"] == RUN_ID and held["form"] == "plan-run"
    )
    runner.run("derive", "--run", str(run_dir))
    assert seen == [True, True]
    assert json.loads(lock.read_text("utf-8")) == held  # the second verb took nothing


def test_finish_and_a_stop_release_the_lock_they_hold(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", lambda ctx: {})
    stub(monkeypatch, "derive", raising(iterclick._Stop("E-CLK-PLAN-SHAPE")))
    stub(monkeypatch, "finish", lambda ctx: ctx.values.update(outcome="complete"))
    runner.run("read", "--run", str(run_dir))
    assert (run_dir / "run.lock").exists()
    runner.run("derive", "--run", str(run_dir))
    assert not (run_dir / "run.lock").exists()
    runner.run("read", "--run", str(run_dir))
    assert (run_dir / "run.lock").exists()
    assert runner.run("finish", "--run", str(run_dir)).code == 0
    assert not (run_dir / "run.lock").exists()


def test_a_verb_that_cannot_take_the_lock_leaves_the_holders_lock_alone(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    other = state.lock(
        run_dir / "run.lock", {"run": RUN_ID, "verb": "resume", "form": "resume"}
    )

    def intake(ctx):
        ctx.take_lock(run_dir, "plan-run")

    stub(monkeypatch, "intake", intake)
    done = runner.run(*argv_for("intake", run_dir, plan))
    assert done.code == 4 and done.line == "ITERCLICK intake stop code=E-CLK-RUN-LOCKED"
    assert json.loads((run_dir / "run.lock").read_text("utf-8")) == other
    assert done.block["run"] is None  # the verb never held the run


def test_the_first_verb_of_a_start_makes_its_own_lock_and_a_stop_releases_it(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def intake(ctx):
        ctx.take_lock(run_dir, "plan-run")
        assert (run_dir / "run.lock").exists()
        raise iterclick._Stop("E-CLK-AUTH")

    stub(monkeypatch, "intake", intake)
    done = runner.run(*argv_for("intake", run_dir, plan))
    assert done.code == 4 and not (run_dir / "run.lock").exists()
    assert done.block["run"] == RUN_ID
    assert (run_dir / "result.md").read_text("utf-8") == done.block_text


# --- the client --------------------------------------------------------------------------------


def test_the_client_of_a_handler_reads_with_the_injected_pieces_and_never_writes(
    runner, tmp_path, monkeypatch, token
):
    run_dir = make_run(tmp_path)

    def handler(ctx):
        client = ctx.client()
        assert client.get_user()
        with pytest.raises(api.ClickUpError) as refused:
            client.request("POST", "/list/abc/task", {"name": "x"})
        assert refused.value.reason == "not_allowed"
        assert ctx.utcnow().isoformat() == "2026-12-11T14:40:00+00:00"
        assert ctx.home == runner.home and ctx.project_root == runner.project_root
        return {}

    stub(monkeypatch, "read", handler)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 0, done.out
    assert runner.fake.paths() == ["/user"] and runner.fake.writes() == []
    assert runner.sleeps == []


def test_the_runner_fails_a_test_that_saw_a_write(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", lambda ctx: {})
    runner.fake.requests.append({"method": "POST", "path": "/list/abc/task"})
    with pytest.raises(AssertionError, match="ClickUp write"):
        runner.run("read", "--run", str(run_dir))


# --- the contract of a --plan-run start (design 12.3) ------------------------------------------


def worker_row(code):
    if code == "E-CLK-ITERATION-KEY":
        return "partial", None
    return "failed", {
        "E-CLK-NO-TOKEN": "no_token",
        "E-CLK-CONFIG-MISSING": "config_missing",
    }.get(code, code)


@pytest.mark.parametrize("entry", STOPPING, ids=lambda c: c["code"])
def test_a_stop_after_s0_writes_the_contract_row_of_its_code(
    runner, tmp_path, monkeypatch, entry
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    code = entry["code"]
    stub(monkeypatch, "derive", raising(iterclick._Stop(code)))
    done = runner.run("derive", "--run", str(run_dir))
    contract = contract_of(plan)
    status, reason = worker_row(code)
    assert (contract["worker_status"], contract["reason"]) == (status, reason)
    assert contract["worker_contract_version"] == "1" and contract["artifacts"] == []
    assert contract["blocked_question"] is None
    assert contract["command"] == (
        f"/sc:iteration-clickup --plan-run {plan} --iteration {ITERATION_ID}"
    )
    assert contract["iteration_clickup_return"] == done.block
    if code == "E-CLK-ITERATION-KEY":
        assert contract["report_path"] is None
        assert done.block["waits"] == ["iteration-key ruling"]
    else:
        assert contract["report_path"] == str(run_dir / "result.md")
        assert done.block["waits"] == []


def test_a_second_iteration_key_waits_with_a_partial_contract_and_no_run(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    root = tmp_path / "index-root"
    root.mkdir()
    same = {"title": "Iteration 4", "start": "2026-12-07", "end": "2026-12-20"}
    state.iteration_key(root, {"id": "a", **same}, "demo")

    def intake(ctx):
        state.iteration_key(root, {"id": "b", **same}, "demo")

    stub(monkeypatch, "intake", intake)
    done = runner.run("intake", "--plan-run", str(plan), "--iteration", "b")
    assert (
        done.code == 5 and done.line == "ITERCLICK intake wait code=E-CLK-ITERATION-KEY"
    )
    block = done.block
    assert block["outcome"] == "stopped" and block["waits"] == ["iteration-key ruling"]
    assert block["run"] is None and block["preview"] is None
    ruling = "iteration-key b demo-iteration-4"
    assert len(block["escalations"]) == 1 and ruling in block["escalations"][0]
    command = f"/sc:iteration-clickup --plan-run {plan} --iteration b"
    assert block["next"] == f'{command} with the line "{ruling}"'
    contract = contract_of(plan)
    assert contract["worker_status"] == "partial" and contract["reason"] is None
    assert contract["report_path"] is None and contract["command"] == command
    assert contract["iteration_clickup_return"] == block


def test_a_stop_before_any_run_folder_exists_writes_the_contract_without_a_report(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    stub(monkeypatch, "intake", raising(iterclick._Stop("E-CLK-NO-TOKEN")))
    done = runner.run("intake", "--plan-run", str(plan), "--iteration", "i")
    assert done.code == 2 and done.block["outcome"] == "skipped"
    contract = contract_of(plan)
    assert contract["worker_status"] == "failed" and contract["reason"] == "no_token"
    assert contract["report_path"] is None
    assert contract["iteration_clickup_return"]["run"] is None
    assert contract["iteration_clickup_return"]["waits"] == []


def test_a_start_whose_planning_folder_does_not_exist_writes_nothing(
    runner, tmp_path, monkeypatch
):
    stub(monkeypatch, "intake", raising(iterclick._Stop("E-CLK-AUTH")))
    before = listing(tmp_path)
    done = runner.run("intake", "--plan-run", ABSOLUTE_PLAN, "--iteration", "i")
    assert done.code == 4 and done.block["stop"] == "E-CLK-AUTH"
    assert listing(tmp_path) == before and not Path(ABSOLUTE_PLAN).exists()


def test_a_start_that_ends_well_before_finish_writes_no_contract(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def intake(ctx):
        ctx.take_lock(run_dir, "plan-run")
        return {}

    stub(monkeypatch, "intake", intake)
    stub(monkeypatch, "read", lambda ctx: {})
    assert runner.run(*argv_for("intake", run_dir, plan)).code == 0
    assert runner.run("read", "--run", str(run_dir)).code == 0
    assert not (plan / "clickup").exists()


OUTCOMES = [
    ("complete", "succeeded", [], 0),
    ("awaiting-approval", "partial", ["preview approval"], 5),
    ("partial", "partial", [], 1),
]


@pytest.mark.parametrize("outcome, status, waits, exit_code", OUTCOMES)
def test_finish_writes_the_contract_row_of_its_outcome(
    runner, tmp_path, monkeypatch, outcome, status, waits, exit_code
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    (run_dir / "preview.md").write_text("preview", encoding="utf-8")

    def finish(ctx):
        ctx.values.update(outcome=outcome, waits=waits, counts={"create": 2})
        ctx.exit_code = exit_code
        return {}

    stub(monkeypatch, "finish", finish)
    done = runner.run("finish", "--run", str(run_dir))
    assert done.code == exit_code
    contract = contract_of(plan)
    assert (contract["worker_status"], contract["reason"]) == (status, None)
    assert contract["report_path"] == str(run_dir / "preview.md")
    block = contract["iteration_clickup_return"]
    assert block == done.block and block["outcome"] == outcome
    assert block["preview"] == str(run_dir / "preview.md") and block["waits"] == waits
    assert block["counts"]["create"] == 2 and block["counts"]["unknown"] == 0


def test_a_resume_never_writes_the_contract(runner, tmp_path, monkeypatch):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, form="plan-run", plan_run=plan)

    def resume(ctx):
        ctx.take_lock(run_dir, "resume")
        raise iterclick._Stop("E-CLK-PLAN-NOT-READY")

    stub(monkeypatch, "resume", resume)
    done = runner.run(*argv_for("resume", run_dir, plan))
    assert done.code == 4 and done.block["stop"] == "E-CLK-PLAN-NOT-READY"
    assert not (plan / "clickup").exists()


def test_the_later_verbs_of_a_resume_write_no_contract_either(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, form="plan-run", plan_run=plan)

    def resume(ctx):
        ctx.take_lock(run_dir, "resume")
        return {}

    stub(monkeypatch, "resume", resume)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-READ")))
    stub(monkeypatch, "finish", lambda ctx: ctx.values.update(outcome="complete"))
    assert runner.run(*argv_for("resume", run_dir, plan)).code == 0
    assert runner.run("read", "--run", str(run_dir)).code == 3
    assert not (plan / "clickup").exists()
    resume_again = runner.run(*argv_for("resume", run_dir, plan))
    assert resume_again.code == 0
    assert runner.run("finish", "--run", str(run_dir)).code == 0
    assert not (plan / "clickup").exists()


def test_a_status_never_writes_the_contract(runner, tmp_path, monkeypatch):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, form="plan-run", plan_run=plan)

    def status(ctx):
        ctx.take_lock(run_dir, "status")
        ctx.values["outcome"] = "complete"
        return {}

    stub(monkeypatch, "status", status)
    assert runner.run(*argv_for("status", run_dir, plan)).code == 0
    assert not (plan / "clickup").exists() and not (run_dir / "run.lock").exists()


def test_the_next_command_of_a_resumable_stop_names_the_resume(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-READ")))
    done = runner.run("read", "--run", str(run_dir))
    assert done.block["next"] == f"/sc:iteration-clickup --resume {RUN_ID}"
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-AUTH")))
    fresh = runner.run("read", "--run", str(run_dir))
    assert fresh.block["next"] == (
        f"/sc:iteration-clickup --plan-run {plan} --iteration {ITERATION_ID}"
    )


# --- the result block and the contract text of lib/state.py ------------------------------------

FULL = {
    "run": RUN_ID,
    "step": "S4",
    "outcome": "awaiting-approval",
    "preview": "/made-up/runs/preview.md",
    "codes": {"push": "123456789012", "rollover": "9d484e60b603", "handmade": None},
    "counts": {"create": 3, "update": 1},
    "waits": ["preview approval", "push approval"],
    "escalations": [
        'Say which task to keep: it has a colon, "quotes" and a dash ' + chr(0x2014)
    ],
    "stop": None,
    "next": "/sc:iteration-clickup --resume icu-x (read /made-up/preview.md first)",
}
BLOCK_KEYS = {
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


def test_the_result_block_parses_and_keeps_every_value():
    text = state.result_block(FULL)
    data = yaml.safe_load(text)["iteration_clickup_return"]
    assert set(data) == BLOCK_KEYS
    assert data["codes"] == {
        "push": "123456789012",
        "rollover": "9d484e60b603",
        "handmade": None,
    }
    assert data["counts"] == {
        **dict.fromkeys(state.COUNT_KEYS, 0),
        "create": 3,
        "update": 1,
    }
    assert data["escalations"] == FULL["escalations"] and data["next"] == FULL["next"]
    assert data["run"] == RUN_ID and data["step"] == "S4" and data["stop"] is None
    assert chr(0x2014) not in text and chr(0x2013) not in text
    assert state.result_block(FULL) == text  # the same values, the same bytes


@pytest.mark.parametrize("outcome", state.OUTCOMES)
def test_the_minimal_block_has_every_key_for_every_outcome(outcome):
    data = yaml.safe_load(state.result_block({"outcome": outcome}))
    data = data["iteration_clickup_return"]
    assert set(data) == BLOCK_KEYS and data["outcome"] == outcome
    assert data["run"] is None and data["waits"] == [] and data["next"] is None
    assert data["codes"] == {"push": None, "rollover": None, "handmade": None}
    assert data["counts"] == dict.fromkeys(state.COUNT_KEYS, 0)


@pytest.mark.parametrize(
    "bad",
    [
        {"outcome": "done"},
        {"outcome": "complete", "step": "S10"},
        {"outcome": "stopped", "stop": "E-CLK-NOPE"},
        {"outcome": "complete", "waits": ["something"]},
        {"outcome": "complete", "counts": {"bogus": 1}},
        {"outcome": "complete", "counts": {"create": -1}},
        {"outcome": "complete", "counts": {"create": True}},
        {"outcome": "complete", "codes": {"push": "XYZ"}},
        {"outcome": "complete", "codes": {"nope": None}},
        {"outcome": "complete", "preview": "relative/preview.md"},
        {"outcome": "complete", "escalations": ["two\nlines"]},
        {"outcome": "complete", "next": ""},
        {},
    ],
)
def test_a_value_outside_the_closed_lists_is_refused(bad):
    assert yaml.safe_load(state.result_block({"outcome": "complete"}))
    with pytest.raises(ValueError):
        state.result_block(bad)


def test_a_template_whose_markers_are_not_the_ten_is_refused(tmp_path, monkeypatch):
    text = (TEMPLATES / "build" / "result.md").read_text("utf-8")
    for broken in (text.replace("{{STOP}}", ""), text + "extra: {{OTHER}}\n"):
        path = tmp_path / "result.md"
        path.write_text(broken, encoding="utf-8")
        monkeypatch.setattr(state, "RESULT_TEMPLATE", path)
        with pytest.raises(ValueError, match="markers"):
            state.result_block({"outcome": "complete"})


def test_the_result_template_has_only_name_markers_and_no_status_line():
    text = (TEMPLATES / "build" / "result.md").read_text("utf-8")
    assert sorted(re.findall(r"\{\{([A-Z_]+)\}\}", text)) == sorted(state.MARKERS)
    assert "{{" not in re.sub(r"\{\{[A-Z_]+\}\}", "", text)
    assert "}}" not in re.sub(r"\{\{[A-Z_]+\}\}", "", text)
    assert not any(line.startswith("Status:") for line in text.splitlines())
    assert chr(0x2014) not in text and chr(0x2013) not in text
    assert text.splitlines()[0] == "iteration_clickup_return:"


ROWS = [
    ("complete", None, "succeeded", None),
    ("awaiting-approval", None, "partial", None),
    ("partial", None, "partial", None),
    ("skipped", "E-CLK-NO-TOKEN", "failed", "no_token"),
    ("skipped", "E-CLK-CONFIG-MISSING", "failed", "config_missing"),
    ("stopped", "E-CLK-ITERATION-KEY", "partial", None),
    ("stopped", "E-CLK-AUTH", "failed", "E-CLK-AUTH"),
    ("stopped", None, "failed", "unexpected"),
]


@pytest.mark.parametrize("outcome, stop, status, reason", ROWS)
def test_the_contract_text_follows_the_outcome_table(outcome, stop, status, reason):
    values = {**FULL, "outcome": outcome, "stop": stop, "waits": []}
    values.update(command="/sc:iteration-clickup --plan-run /p --iteration i")
    values.update(report_path="/made-up/runs/result.md")
    data = yaml.safe_load(state.contract_text(values))
    assert list(data)[:7] == [
        "worker_contract_version",
        "worker_status",
        "command",
        "report_path",
        "artifacts",
        "blocked_question",
        "reason",
    ]
    assert (data["worker_status"], data["reason"]) == (status, reason)
    assert data["worker_contract_version"] == "1" and data["artifacts"] == []
    assert (
        data["blocked_question"] is None
        and data["report_path"] == values["report_path"]
    )
    assert data["iteration_clickup_return"]["outcome"] == outcome
    assert data["iteration_clickup_return"]["stop"] == stop


def test_the_contract_text_refuses_what_the_table_does_not_know():
    with pytest.raises(ValueError):
        state.contract_text({"outcome": "skipped", "stop": "E-CLK-AUTH"})
    with pytest.raises(ValueError):
        state.contract_text({"outcome": "complete", "report_path": "relative.md"})
    with pytest.raises(ValueError):
        state.contract_text({"outcome": "complete", "worker_status": "blocked"})
    assert state.contract_text({"outcome": "complete"})


# --- the two templates -------------------------------------------------------------------------


def test_the_record_template_passes_the_stub_first_check(tmp_path):
    fake_skill = tmp_path / "skill"
    (fake_skill / "templates").mkdir(parents=True)
    shutil.copy(TEMPLATES / "record.md", fake_skill / "templates" / "record.md")
    check_templates_stub_first(fake_skill)
    path = fake_skill / "templates" / "record.md"
    good = path.read_text("utf-8")
    for broken in (
        good.replace("Status: incomplete", "Status: done", 1),
        good.replace("<!-- fill -->", "", 1),
        good.rsplit("\n<!--", 1)[0] + "\n",
    ):
        path.write_text(broken, encoding="utf-8")
        with pytest.raises(AssertionError):
            check_templates_stub_first(fake_skill)
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py
## FILE tests/skills/iteration_clickup/verbs.py
```
"""Run one verb of ``scripts/iterclick.py`` through ``main`` with everything injected.

Not a test module. ``VerbRunner`` passes the fake ClickUp transport, a fake ``gh`` runner, a
fixed ``now``, a ``sleep`` that records instead of waiting, a temporary ``HOME`` and a
temporary ``project_root`` (so no lookup reads a real folder), captures what the verb
printed, and asserts after every call that the fake ClickUp recorded no ``POST``, ``PUT`` or
``DELETE``. Every test of a verb that is built in the C-1 increment runs through it.

``make_plan_run`` and ``make_run`` build a made-up planning folder and a made-up run folder
(through ``lib/state.py``) for a test that starts at a later verb.
"""

import json
from pathlib import Path

import yaml

from .fake_clickup import FakeClickUp
from .loader import load_iterclick, load_lib

iterclick = load_iterclick()
state = load_lib("state")

NOW = 1_797_000_000.0  # a made-up time.time() value
ITERATION_KEY = "demo-iteration"
RUN_ID = f"icu-{ITERATION_KEY}-20261214-0930"
ITERATION_ID = "it-demo-1"


class Done:
    """What one call printed: the exit code, stdout, stderr, the ITERCLICK lines and the block."""

    def __init__(self, code, out, err):
        self.code = code
        self.out = out
        self.err = err
        self.lines = [ln for ln in out.splitlines() if ln.startswith("ITERCLICK ")]

    @property
    def line(self):
        assert len(self.lines) == 1, self.out
        return self.lines[0]

    @property
    def block_text(self):
        """Everything printed after the ITERCLICK line (the result block, or nothing)."""
        return self.out.split(self.line + "\n", 1)[1]

    @property
    def block(self):
        text = self.block_text
        return yaml.safe_load(text)["iteration_clickup_return"] if text else None


class VerbRunner:
    def __init__(self, tmp_path, capsys, fake=None, gh=None):
        self.tmp_path = Path(tmp_path)
        self.capsys = capsys
        self.home = self.tmp_path / "home"
        self.project_root = self.tmp_path / "project"
        self.home.mkdir()
        self.project_root.mkdir()
        self.fake = fake if fake is not None else FakeClickUp()
        self.gh = gh if gh is not None else _no_gh
        self.sleeps = []

    def run(self, *argv, fake=None):
        transport = fake if fake is not None else self.fake
        code = iterclick.main(
            list(argv),
            transport=transport,
            runner=self.gh,
            now=lambda: NOW,
            sleep=self.sleeps.append,
            clock=lambda: 0.0,
            home=self.home,
            project_root=self.project_root,
        )
        captured = self.capsys.readouterr()
        assert transport.writes() == [], "a verb of this increment made a ClickUp write"
        return Done(code, captured.out, captured.err)


def _no_gh(argv, **kwargs):
    raise AssertionError(f"a test that names no GitHub read made one: {argv}")


def make_plan_run(base):
    """A made-up planning run folder (a folder only: this increment's framework reads nothing in it)."""
    plan = Path(base) / "plan-run"
    plan.mkdir()
    return plan


def make_run(base, form="plan-run", plan_run=None, with_facts=True):
    """A made-up run folder of the demo iteration; its ``facts.json`` holds the start flags."""
    state_root = Path(base) / "state"
    state_root.mkdir(exist_ok=True)
    run_dir = state.new_run(
        state_root, ITERATION_KEY, RUN_ID, form=form, plan_hash="a" * 64
    )
    if with_facts:
        flags = {
            "plan_run": None if plan_run is None else str(plan_run),
            "iteration": ITERATION_ID,
            "previous": None,
            "config": None,
        }
        (run_dir / "facts.json").write_text(
            json.dumps({"v": 1, "run": RUN_ID, "flags": flags}), encoding="utf-8"
        )
    return run_dir


def listing(root):
    """Every path under ``root`` with its size, to show that nothing was written."""
    return sorted(
        (p.relative_to(root).as_posix(), p.stat().st_size if p.is_file() else -1)
        for p in Path(root).rglob("*")
    )
```

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T14.AC2 at=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:976 anchor="Every stop of a run prints the result block last and, on a `--plan-run` start whose flags parse, writes `<planning run dir>/clickup/return-contract.yaml`" chk=y,n,n,n family=unexpected-edge fix=in the except of run_verb build the unexpected-stop block and, on a --plan-run start, the contract, each in its own try; print the block last first=unknown origin=unknown: a failure inside _conclude (record, values, result file, token check) goes to run_verb's except, which prints only the one-line unexpected stop: no block and no contract, so the 12.3 row failed/unexpected is not written. (parent Read-back: run_verb at src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:972-979 confirmed by Read; the quoted AC words are byte-present in Task 14.)
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:977 anchor="catches every exception at its edge and prints a closed reason (`unexpected`) with no traceback and exit 1" chk=n,n,n,y family=unexpected-edge fix=make _release clear ctx.lock first and swallow OSError and StateError, and guard the call in the except path first=unknown origin=unknown: if _release raises at src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:961 (state.py:261 unlink is unguarded) ctx.lock is still set, so the except path's second _release raises outside any try: a traceback prints. (parent Read-back: state.release at state.py:256-262 confirmed by Read; the quoted task text is byte-present.)
Saved-probe re-check hit locations (may be empty):  811:    except Exception as error:; 897:def _write_contract(ctx, values):; 912:        state.write_contract(plan_run, state.contract_text(full)); 917:def _release(ctx, status):; 924:            state.release(ctx.run_dir / "run.lock", held); 929:def _conclude(ctx, status, stop, fields):; 971:            _write_contract(ctx, values); 972:    _release(ctx, status); 982:        _release(ctx, "stop"); 983:    except Exception:; 991:    except Exception:; 997:            except Exception:; 1001:                _write_contract(ctx, values); 1002:            except Exception:; 1020:        line, block, exit_code = _conclude(ctx, status, stop, fields); 1021:    except Exception:;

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
