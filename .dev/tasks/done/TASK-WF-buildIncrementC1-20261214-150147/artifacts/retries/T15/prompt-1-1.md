52351024eb47c6e6a3adaa4b7a27c7ad89c68696
Review one task for spec compliance.

Task brief: 
Depends on: Task 6, Task 8, Task 14

Add the `import --run <dir>` verb to `SB/scripts/iterclick.py` and a run-folder helper `TD/runs.py` (builds a made-up run folder with `facts.json`, `config.lock.json`, `inputs/plan-projection.json` and a fake state root, without running `intake`), with tests in `TD/test_import_verb.py`. From DESIGN sections 6 (S0 steps 9 and 10) and 7 ("Importing the receipts made by hand"): under `<state_root>/writer.lock` it imports every `receipt_imports` entry of `config.lock.json` whose content SHA-256 is not yet recorded: adds the iteration to `iterations.jsonl` when absent (the usual key rule, with the same `E-CLK-ITERATION-KEY` wait), reads each listed ClickUp id live through `Client.get_task` (a GET only), calls `lib/journal.py` `import_receipt`, rebuilds the mapping, and prints `ITERCLICK import ok imported=<n> skipped=<n> unmatched=<n>`. It passes no write entry to the client. A receipt it cannot read, or an entry that matches nothing for the run's own iteration, stops with `E-CLK-IMPORT-UNMATCHED` or `E-CLK-STATE-INVALID` and writes nothing partial beyond complete events.

Acceptance criteria:
T15.AC1: `TD/test_import_verb.py` passes: the scrubbed Iteration 3 shaped receipt and the Iteration 4 shaped receipt import through the verb into temporary state roots; running the verb twice imports nothing the second time and appends no event; a crash injected between two `imported` events leaves a state the next run finishes without repeating events; the writer lock is released after a failure and after success; a held `writer.lock` gives `E-CLK-RUN-LOCKED`.
T15.AC2: The fake ClickUp transport recorded only `GET` requests (asserted by `TD/verbs.py`).
T15.AC3: Under E0 `uv run pytest TD/test_import_verb.py TD/test_import_receipt.py -q` and pinned ruff pass.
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
Start sha: 52351024eb47c6e6a3adaa4b7a27c7ad89c68696
Diff against the start snapshot: # diff against the start snapshot 52351024eb47c6e6a3adaa4b7a27c7ad89c68696 (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index e8fa9026b..21dc40a43 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -55,7 +55,7 @@ from pathlib import Path
 _HERE = str(Path(__file__).resolve().parent)
 if sys.path[:1] != [_HERE]:
     sys.path.insert(0, _HERE)
-from lib import clickup_api, inputs, state  # noqa: E402
+from lib import clickup_api, inputs, journal, state  # noqa: E402
 from lib import config as team_config  # noqa: E402
 
 CONFIG_LIMIT_BYTES = 64 * 1024
@@ -1026,6 +1026,151 @@ def run_verb(ctx):
     return exit_code
 
 
+# --- the import verb (S0 steps 9 and 10, design 6 and 7) ---------------------------------
+
+
+def _run_file(run_dir, name):
+    """One JSON object of the run folder; anything else is ``E-CLK-STATE-INVALID``."""
+    try:
+        data = json.loads((run_dir / name).read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        data = None
+    if not isinstance(data, dict):
+        raise state.StateError(state.STATE_INVALID, f"cannot read {name} of the run")
+    return data
+
+
+def _import_people(config, plan):
+    """``{person id: {names, clickup_user_id}}``: the planning name (when the plan has the person) and the aliases."""
+    planned = {p["id"]: p["name"] for p in plan.get("people") or []}
+    return {
+        pid: {
+            "names": ([planned[pid]] if pid in planned else []) + list(e["aliases"]),
+            "clickup_user_id": e["clickup_user_id"],
+        }
+        for pid, e in config["people"].items()
+    }
+
+
+def _read_receipts(config):
+    """Every receipt of ``receipt_imports``, read before anything is written, so one that cannot be read stops the verb."""
+    found = []
+    for entry in config["receipt_imports"]:
+        receipt = inputs.read_receipt(entry["path"], entry.get("default_repo"))
+        if not receipt["entries"]:
+            raise state.StateError(
+                state.STATE_INVALID, f"receipt {Path(entry['path']).name} lists no item"
+            )
+        found.append((entry, receipt))
+    return found
+
+
+def _check_recorded(folder, receipt):
+    """The import counts as recorded only when every listed id has an ``imported`` event of this receipt's SHA-256."""
+    have = {
+        e["clickup_id"]
+        for e in journal.events(folder)
+        if e["ev"] == "imported"
+        and e.get("receipt_sha256") == receipt["sha256"]
+        and not e.get("duplicate_id")
+    }
+    absent = [
+        e["clickup_id"] for e in receipt["entries"] if e["clickup_id"] not in have
+    ]
+    if absent:
+        raise state.StateError(
+            state.STATE_INVALID,
+            f"the import of {Path(receipt['path']).name} left {len(absent)} listed items without an imported event",
+            iteration=Path(folder).name,
+        )
+
+
+def import_receipts(ctx, config, plan, own, state_root):
+    """Import every ``receipt_imports`` entry whose content SHA-256 is not yet recorded; return the counts.
+
+    The caller holds ``<state_root>/writer.lock`` (the ``import`` verb takes it; ``intake`` may hold it already).
+    ``own`` is the run's iteration (``id`` and ``key``): the entry for that id is matched against ``plan``, every
+    other entry becomes legacy items. Each task is read live with one ``GET`` (``Client.get_task``) and nothing else is
+    sent. ``mapping.json`` is rebuilt after every entry, also when nothing new was imported, so a stop between the last
+    event and the rebuild is repaired by the next run.
+    """
+    receipts = _read_receipts(config)
+    people = _import_people(config, plan)
+    client = ctx.client()
+
+    def read_task(task_id):
+        try:
+            return client.get_task(task_id)
+        except clickup_api.ClickUpError as error:
+            if error.reason in ("not_found", "inaccessible"):
+                return error.reason
+            raise
+
+    imported = skipped = 0
+    for entry, receipt in receipts:
+        # the handoff folder is read only for a receipt with bare numbers, and before the index is touched
+        has_bare = any(i["bare"] for e in receipt["entries"] for i in e["issues"])
+        bare = (
+            inputs.previous_projection(entry["handoff"])["bare_files"]
+            if has_bare
+            else ()
+        )
+        iteration = {
+            "id": entry["iteration_id"],
+            "title": entry["title"],
+            "start": entry["start"],
+            "end": entry["end"],
+            "handoff": entry["handoff"],
+            "run": ctx.run_id,
+            "receipt_sha256": receipt["sha256"],
+        }
+        key = state.iteration_key(state_root, iteration, config["team_slug"])
+        is_own = entry["iteration_id"] == own["id"]
+        if is_own and key != own["key"]:
+            raise state.StateError(
+                state.STATE_INVALID,
+                f"the index gives the run's iteration the key {key}, not {own['key']}",
+            )
+        folder = state_root / key
+        done = journal.import_receipt(
+            folder,
+            receipt,
+            ctx.run_id,
+            people,
+            read_task,
+            plan=plan if is_own else None,
+            bare_files=bare,
+            workspace_id=config["workspace_id"],
+        )
+        _check_recorded(folder, receipt)
+        journal.rebuild(folder)
+        imported += done["imported"]
+        skipped += done["skipped"]
+    return {"imported": imported, "skipped": skipped, "unmatched": 0}
+
+
+@register("import")
+def _import(ctx):
+    """``import --run <dir>``: S0 step 10 under ``writer.lock``. Any entry that matches nothing for the run's own
+    iteration stops the verb (``E-CLK-IMPORT-UNMATCHED``), so ``unmatched`` on an ``ok`` line is always 0."""
+    run_dir = ctx.run_dir
+    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
+    facts = _run_file(run_dir, "facts.json")
+    plan = _run_file(run_dir, "inputs/plan-projection.json")
+    iteration = facts.get("iteration")
+    if not (isinstance(iteration, dict) and isinstance(iteration.get("id"), str)):
+        raise state.StateError(state.STATE_INVALID, "facts.json has no iteration")
+    state_root = state.check_state_root(config["state_root"])
+    if state_root not in Path(os.path.realpath(run_dir)).parents:
+        raise state.StateError(
+            state.STATE_INVALID, "the run folder is not under the state root"
+        )
+    own = {"id": iteration["id"], "key": state.read_state(run_dir)["iteration_key"]}
+    ctx.inputs += ["config.lock.json", "facts.json", "inputs/plan-projection.json"]
+    with state.writer_lock(state_root, ctx.run_id, "import"):
+        return import_receipts(ctx, config, plan, own, state_root)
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
580c580,581
<     """The key of ``iteration`` (a dict of ``id``, ``title``, ``start``, ``end``, optional ``handoff`` and ``run``).
---
>     """The key of ``iteration`` (a dict of ``id``, ``title``, ``start``, ``end``, optional ``handoff``, ``run`` and, for
>     a receipt import, ``receipt_sha256``: the new line is then an ``imported`` line that carries it).
601a603,605
>     sha = iteration.get(
>         "receipt_sha256"
>     )  # set by a receipt import: its line is an ``imported`` line
604c608
<         "ev": "new",
---
>         "ev": "imported" if sha else "new",
612a617,618
>     if sha:
>         entry["receipt_sha256"] = sha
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
## FILE tests/skills/iteration_clickup/runs.py
```
"""A made-up run folder for the verbs that start after ``intake``. Not a test module.

``make_import_run`` builds what ``intake`` would have left for the ``import`` verb, without running ``intake``: a state
root with the run's own iteration in ``iterations.jsonl``, the run folder (through ``lib/state.py``), ``facts.json``,
``config.lock.json`` (a copy of a valid team file whose ``receipt_imports`` the caller chooses) and
``inputs/plan-projection.json``. ``task_route`` is the fake ClickUp's answer to ``GET /task/{id}``: it serves every item of
the receipts it is given as a live task, assigned to the user id of the person its receipt names. Every id, name and path
is made up; the folders are written under the caller's folder.
"""

import json
from pathlib import Path

from . import planrun
from .fake_clickup import Response
from .loader import FIXTURES, load_lib

inputs = load_lib("inputs")
state = load_lib("state")

TEAM = "sample"
OWN_KEY = "sample-iteration-4"
EARLIER_KEY = "sample-iteration-3"
RUN_ID = f"icu-{OWN_KEY}-20261214-0930"
WEB = "sample-org/web"
RECEIPTS = FIXTURES / "receipts"
HANDOFF = FIXTURES / "handoff"
THREE = RECEIPTS / "iteration3-shape.json"
FOUR = RECEIPTS / "iteration4-shape.json"
LEFT_USER = 9000299  # a ClickUp user who is in no team file

# the planning name first, then the team file's aliases; the user ids are made up
NAMES = {
    "ceri": (9000201, ["Ceri", "Ceri Dunmore"]),
    "rhea": (9000202, ["Rhea", "Rhea Marsh"]),
    "wren": (9000203, ["Wren"]),
    "omar": (9000204, ["Omar", "Omar Tolliver", "omar-ib"]),
}


def entry_four(path=FOUR, handoff=HANDOFF / "iteration-4"):
    """The ``receipt_imports`` entry of the Iteration 4 shaped receipt: the run's own iteration."""
    it = planrun.ITERATION
    return {
        "path": str(path),
        "iteration_id": it["id"],
        "title": it["title"],
        "start": it["start"],
        "end": it["end"],
        "handoff": str(handoff),
    }


def entry_three(path=THREE, handoff=HANDOFF / "iteration-3"):
    """The entry of the Iteration 3 shaped receipt: an earlier iteration whose bare numbers take ``default_repo``."""
    return {
        "path": str(path),
        "iteration_id": "iter-three",
        "title": "Iteration 3",
        "start": "2026-12-21",
        "end": "2027-01-01",
        "handoff": str(handoff),
        "default_repo": WEB,
    }


def team_file(state_root, imports=()):
    """A valid team file: the fixture one with these people, this state root and these imports."""
    team = json.loads((FIXTURES / "config" / "team-full.json").read_text("utf-8"))
    team["approver"] = team["writer"] = "ceri"
    team["people"] = {
        pid: {"clickup_user_id": uid, "aliases": names[1:] if pid != "omar" else names}
        for pid, (uid, names) in NAMES.items()
    }
    team["state_root"] = str(state_root)
    team["receipt_imports"] = list(imports)
    return team


def user_id(name):
    """The made-up ClickUp user id of a name a receipt holds (a person who left gets ``LEFT_USER``)."""
    want = " ".join(name.split()).casefold()
    for uid, names in NAMES.values():
        if want in {n.casefold() for n in names}:
            return uid
    return LEFT_USER


def task_of(entry, **change):
    """One receipt item as ClickUp would answer ``GET /task/{id}``."""
    task = {
        "id": entry["clickup_id"],
        "name": entry["name"],
        "markdown_description": f"The text of {entry['clickup_id']}.",
        "assignees": [{"id": user_id(n)} for n in entry["assignees"]],
        "parent": entry["parent"],
        "url": entry["url"],
        "due_date": "1798000000000",
    }
    return {**task, **change}


def task_route(receipts, overrides=None):
    """The callable route of ``FakeClickUp`` for ``("GET", "/task/{task_id}")``.

    ``overrides`` maps a task id to a ``Response`` (a 404, a 500) or to a dict of fields that change the task."""
    entries = {e["clickup_id"]: e for r in receipts for e in r["entries"]}
    overrides = overrides or {}

    def answer(request):
        task_id = request["path"].rsplit("/", 1)[1]
        change = overrides.get(task_id)
        if isinstance(change, Response):
            return change
        if task_id not in entries:
            return Response({"err": "Task not found"}, 404)
        return task_of(entries[task_id], **(change or {}))

    return {("GET", "/task/{task_id}"): answer}


class ImportRun:
    """The made-up run: ``run_dir``, ``state_root``, ``plan_run``, the ``plan`` projection and the ``team`` file."""

    def __init__(self, run_dir, state_root, plan_run, plan, team):
        self.run_dir = run_dir
        self.state_root = state_root
        self.plan_run = plan_run
        self.plan = plan
        self.team = team

    @property
    def iteration_dir(self):
        return self.state_root / OWN_KEY

    @property
    def index(self):
        return self.state_root / "iterations.jsonl"

    def write_team(self, imports):
        """Change the run's ``config.lock.json`` to a team file with these imports."""
        self.team = team_file(self.state_root, imports)
        (self.run_dir / "config.lock.json").write_text(
            json.dumps(self.team, indent=2), encoding="utf-8"
        )


def make_import_run(base, plan, plan_run, imports=()):
    """The run folder ``intake`` would leave before the import (S0 steps 1 to 9), for the Iteration 4 shaped plan."""
    base = Path(base)
    state_root = base / "state"
    state_root.mkdir(exist_ok=True)
    it = planrun.ITERATION
    own = {**it, "handoff": None, "run": RUN_ID}
    key = state.iteration_key(state_root, own, TEAM)
    assert key == OWN_KEY
    run_dir = state.new_run(
        state_root, key, RUN_ID, form="plan-run", plan_hash=plan["plan_hash"]
    )
    flags = {
        "plan_run": str(plan_run),
        "iteration": it["id"],
        "previous": None,
        "config": None,
    }
    facts = {
        "v": 1,
        "run": RUN_ID,
        "flags": flags,
        "state_root": str(state_root),
        "iteration": {**it, "key": key, "time_zone": "UTC", "due_ms": None},
    }
    (run_dir / "facts.json").write_text(json.dumps(facts, indent=2), encoding="utf-8")
    (run_dir / "inputs" / "plan-projection.json").write_text(
        json.dumps(plan, indent=2), encoding="utf-8"
    )
    made = ImportRun(run_dir, state_root, plan_run, plan, {})
    made.write_team(imports)
    return made
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_driver.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## FILE tests/skills/iteration_clickup/test_import_verb.py
```
"""The ``import`` verb of ``scripts/iterclick.py`` (design 6, S0 step 10, and design 7).

Every case runs the verb through ``main`` (``verbs.VerbRunner``) on a made-up run folder (``runs.py``), a temporary state
root and the fake ClickUp transport, which serves ``GET /task/{id}`` from the receipt fixtures. The runner asserts after
each call that the fake saw no ``POST``, ``PUT`` or ``DELETE``; the cases here also show what the verb read. Nothing
reaches a real ClickUp, a real home folder or a real state folder.
"""

import hashlib
import json
from pathlib import Path

import pytest

from . import planrun
from .fake_clickup import FakeClickUp, Response
from .journal_kit import install_clock
from .loader import load_lib
from .runs import (
    EARLIER_KEY,
    FOUR,
    OWN_KEY,
    RUN_ID,
    TEAM,
    THREE,
    WEB,
    entry_four,
    entry_three,
    make_import_run,
    task_route,
)
from .verbs import VerbRunner

inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")

TOKEN = "sentinel-made-up-token"
UNMATCHED = "E-CLK-IMPORT-UNMATCHED"
OK_FOUR = "ITERCLICK import ok imported=17 skipped=0 unmatched=0"


class Crash(Exception):
    """A made-up failure that stops the verb between two events."""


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


def receipts(*paths):
    return [inputs.read_receipt(p, WEB) for p in paths]


def setup(tmp_path, capsys, plan, plan_run, imports, paths=(FOUR,), overrides=None):
    """A run with these imports and a runner whose fake serves the receipts at ``paths``."""
    run = make_import_run(tmp_path, plan, plan_run, imports)
    fake = FakeClickUp(routes=task_route(receipts(*paths), overrides))
    return run, VerbRunner(tmp_path, capsys, fake=fake)


def go(runner, run):
    return runner.run("import", "--run", str(run.run_dir))


def journal_bytes(run, key=OWN_KEY):
    return (run.state_root / key / "journal.jsonl").read_bytes()


def events(run, key=OWN_KEY):
    return journal.events(run.state_root / key)


def mapping(run, key=OWN_KEY):
    return json.loads((run.state_root / key / "mapping.json").read_text("utf-8"))


def edited_receipt(tmp_path, source, change):
    data = json.loads(Path(source).read_text("utf-8"))
    change(data)
    path = tmp_path / "edited-receipt.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def writer_free(run):
    """After a verb that ends well: the writer lock is gone (the run lock stays until a verb that ends the invocation)."""
    assert not (run.state_root / "writer.lock").exists()


def no_lock_left(run):
    """After a stop or a wait: neither lock of this invocation is left."""
    writer_free(run)
    assert not (run.run_dir / "run.lock").exists()


def said(done):
    """The first four words of the line: ``ITERCLICK import <status> code=<code>``; the extra fields are not compared."""
    return " ".join(done.line.split()[:4])


# ---------------------------------------------------------------- the two receipts
def test_the_iteration_4_shaped_receipt_imports_as_the_runs_own_iteration(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    done = go(runner, run)
    assert (done.code, done.line) == (0, OK_FOUR)
    assert done.block_text == ""  # an import that goes well prints no block
    found = mapping(run)
    assert (found["origin"], found["iteration"]["key"]) == ("imported", OWN_KEY)
    assert (
        found["imported_from"]["sha256"]
        == hashlib.sha256(FOUR.read_bytes()).hexdigest()
    )
    kinds = sorted(i["kind"] for i in found["items"])
    assert kinds == ["feature"] * 5 + ["task"] * 12
    assert sum(len(i["issues"]) for i in found["items"]) == 129
    assert {tuple(i["item_key"]) for i in found["items"] if i["kind"] == "task"} == {
        ("task", t["feature"], t["person"]) for t in plan["tasks"]
    }
    # one GET for each listed task and nothing else; the iteration was already in the index
    wanted = [e["clickup_id"] for e in receipts(FOUR)[0]["entries"]]
    assert runner.fake.paths() == [f"/task/{i}" for i in wanted]
    assert {r["method"] for r in runner.fake.requests} == {"GET"}
    assert len(state.read_index(run.state_root)) == 1
    writer_free(run)


def test_the_iteration_3_shaped_receipt_imports_as_an_earlier_iteration_and_joins_the_index(
    tmp_path, capsys, plan, plan_run
):
    entry = entry_three()
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry], (THREE,))
    done = go(runner, run)
    assert (done.code, done.line) == (
        0,
        "ITERCLICK import ok imported=3 skipped=0 unmatched=0",
    )
    line = state.read_index(run.state_root)[-1]
    assert (line["ev"], line["iteration_id"], line["key"]) == (
        "imported",
        "iter-three",
        EARLIER_KEY,
    )
    assert line["receipt_sha256"] == hashlib.sha256(THREE.read_bytes()).hexdigest()
    assert (line["handoff"], line["title"]) == (entry["handoff"], "Iteration 3")
    found = mapping(run, EARLIER_KEY)
    assert found["iteration"]["id"] == "iter-three"
    items = {i["clickup_id"]: i for i in found["items"]}
    assert {i["kind"] for i in items.values()} == {"legacy-parent", "legacy-task"}
    assert (len(items["task0302"]["issues"]), len(items["task0303"]["issues"])) == (
        12,
        2,
    )
    # a bare 552 took the default repository, because the handoff has an unprefixed story file 552
    assert f"{WEB}#552" in items["task0302"]["issues"]
    assert set(items["task0302"]["repo_sources"].values()) == {"default-repo"}
    assert not (
        run.iteration_dir / "journal.jsonl"
    ).exists()  # the run's own iteration is untouched
    writer_free(run)


def test_both_receipts_import_in_one_run_in_the_order_of_the_team_file(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path,
        capsys,
        plan,
        plan_run,
        [entry_three(), entry_four()],
        (THREE, FOUR),
    )
    done = go(runner, run)
    assert done.line == "ITERCLICK import ok imported=20 skipped=0 unmatched=0"
    assert [e["iteration_id"] for e in state.read_index(run.state_root)] == [
        "iter-four",
        "iter-three",
    ]
    assert len(mapping(run, EARLIER_KEY)["items"]) == 3
    assert len(mapping(run)["items"]) == 17


def test_the_run_records_its_step_and_the_files_it_read(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    go(runner, run)
    step = state.read_state(run.run_dir)["steps"]["S0"]
    assert step["ended"] is True
    assert set(step["inputs"]) == {
        "config.lock.json",
        "facts.json",
        "inputs/plan-projection.json",
    }
    assert "import ok step=S0" in (run.run_dir / "record.md").read_text("utf-8")


# ---------------------------------------------------------------- a repeat, a crash and the mapping
def test_running_the_verb_twice_imports_nothing_the_second_time(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path, capsys, plan, plan_run, [entry_three(), entry_four()], (THREE, FOUR)
    )
    go(runner, run)
    journals = (journal_bytes(run), journal_bytes(run, EARLIER_KEY))
    index = run.index.read_bytes()
    reads = len(runner.fake.requests)
    done = go(runner, run)
    assert (done.code, done.line) == (
        0,
        "ITERCLICK import ok imported=0 skipped=20 unmatched=0",
    )
    assert (journal_bytes(run), journal_bytes(run, EARLIER_KEY)) == journals
    assert run.index.read_bytes() == index
    assert len(runner.fake.requests) == reads  # a recorded receipt is not read again
    writer_free(run)


def test_a_crash_between_two_imported_events_is_finished_by_the_next_run_without_repeating_one(
    tmp_path, capsys, plan, plan_run, monkeypatch
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    real, written = journal.append, []

    def flaky(folder, event):
        if len(written) == 5:
            raise Crash("the host went down")
        written.append(event["clickup_id"])
        return real(folder, event)

    with monkeypatch.context() as patch:
        patch.setattr(journal, "append", flaky)
        done = go(runner, run)
    assert (done.code, done.line) == (1, "ITERCLICK import stop reason=unexpected")
    half = journal_bytes(run)
    assert len(events(run)) == 5
    assert not (
        run.iteration_dir / "mapping.json"
    ).exists()  # the stop came before the rebuild
    no_lock_left(
        run
    )  # the writer lock and the run lock are both released after a failure

    done = go(runner, run)
    assert (done.code, done.line) == (
        0,
        "ITERCLICK import ok imported=12 skipped=5 unmatched=0",
    )
    assert journal_bytes(run).startswith(half)  # the first five lines were not touched
    ids = [e["clickup_id"] for e in events(run)]
    assert len(ids) == len(set(ids)) == 17 and ids[:5] == written
    assert len(mapping(run)["items"]) == 17
    writer_free(run)


def test_a_missing_or_stale_mapping_is_rebuilt_by_a_repeat_that_imports_nothing(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    go(runner, run)
    good, journal_before = (
        (run.iteration_dir / "mapping.json").read_bytes(),
        journal_bytes(run),
    )

    (run.iteration_dir / "mapping.json").unlink()
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=0 skipped=17 unmatched=0"
    )
    assert (run.iteration_dir / "mapping.json").read_bytes() == good

    stale = json.loads(good)
    stale["items"] = stale["items"][:3]
    (run.iteration_dir / "mapping.json").write_text(json.dumps(stale), encoding="utf-8")
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=0 skipped=17 unmatched=0"
    )
    assert (run.iteration_dir / "mapping.json").read_bytes() == good
    assert journal_bytes(run) == journal_before


def test_a_mapping_this_skill_cannot_read_stops_the_verb_and_is_left_as_it_was(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    go(runner, run)
    (run.iteration_dir / "mapping.json").write_text("{not json", encoding="utf-8")
    done = go(runner, run)
    assert said(done) == "ITERCLICK import stop code=E-CLK-STATE-INVALID"
    assert (run.iteration_dir / "mapping.json").read_text("utf-8") == "{not json"
    no_lock_left(run)


def test_an_import_counts_as_recorded_only_when_every_listed_id_has_an_imported_event(
    tmp_path, capsys, plan, plan_run, monkeypatch
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    real = journal.import_receipt

    def short(folder, receipt, *args, **kwargs):
        # records only three of the 17 ids and still answers as though it had finished
        return real(
            folder, dict(receipt, entries=receipt["entries"][:3]), *args, **kwargs
        ) | {
            "recorded": True,
            "imported": 17,
            "skipped": 0,
        }

    with monkeypatch.context() as patch:
        patch.setattr(journal, "import_receipt", short)
        done = go(runner, run)
    assert (done.code, said(done)) == (
        4,
        "ITERCLICK import stop code=E-CLK-STATE-INVALID",
    )
    assert len(events(run)) == 3 and len(mapping(run)["items"]) == 3
    assert "import ok" not in (run.run_dir / "record.md").read_text("utf-8")
    no_lock_left(run)
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=14 skipped=3 unmatched=0"
    )


# ---------------------------------------------------------------- the locks
def test_a_held_writer_lock_gives_run_locked_and_is_never_removed(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    other = state.lock(
        run.state_root / "writer.lock", {"run": "icu-other-run", "verb": "derive"}
    )
    held = (run.state_root / "writer.lock").read_bytes()
    done = go(runner, run)
    assert (done.code, said(done)) == (
        exit_of("E-CLK-RUN-LOCKED"),
        "ITERCLICK import stop code=E-CLK-RUN-LOCKED",
    )
    assert (run.state_root / "writer.lock").read_bytes() == held
    assert json.loads(held)["started"] == other["started"]
    assert (
        runner.fake.requests == []
        and not run.iteration_dir.joinpath("journal.jsonl").exists()
    )
    assert not (
        run.run_dir / "run.lock"
    ).exists()  # the one this invocation took itself is released
    (run.state_root / "writer.lock").unlink()
    assert (
        go(runner, run).line == OK_FOUR
    )  # the same command goes through once the lock is gone
    writer_free(run)


def test_a_run_lock_that_an_earlier_verb_of_the_invocation_holds_stays_after_a_good_import(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    held = state.lock(
        run.run_dir / "run.lock", {"run": RUN_ID, "verb": "intake", "form": "plan-run"}
    )
    assert go(runner, run).line == OK_FOUR
    assert json.loads((run.run_dir / "run.lock").read_text("utf-8")) == held
    assert not (run.state_root / "writer.lock").exists()


def test_the_writer_lock_is_released_after_a_stop_too(tmp_path, capsys, plan, plan_run):
    path = edited_receipt(tmp_path, FOUR, lambda d: d["created"][1].update(issues=[]))
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four(path)])
    assert go(runner, run).code == exit_of(UNMATCHED)
    no_lock_left(run)


# ---------------------------------------------------------------- the iteration key
@pytest.mark.parametrize(
    "why, other",
    [
        (
            "the same key",
            {
                "id": "iter-other",
                "title": "Iteration 3",
                "start": "2026-11-02",
                "end": "2026-11-13",
            },
        ),
        (
            "the same dates",
            {
                "id": "iter-other",
                "title": "Another name",
                "start": "2026-12-21",
                "end": "2027-01-01",
            },
        ),
    ],
)
def test_a_key_another_iteration_holds_waits_and_writes_nothing(
    tmp_path, capsys, plan, plan_run, why, other
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_three()], (THREE,))
    held = state.iteration_key(run.state_root, other, TEAM)
    index = run.index.read_bytes()
    done = go(runner, run)
    assert (done.code, said(done)) == (
        exit_of("E-CLK-ITERATION-KEY"),
        "ITERCLICK import wait code=E-CLK-ITERATION-KEY",
    )
    assert done.block["waits"] == ["iteration-key ruling"], why
    assert f"iteration-key iter-three {held}" in done.block["escalations"][0]
    assert run.index.read_bytes() == index
    assert runner.fake.requests == []
    assert not (run.state_root / EARLIER_KEY / "journal.jsonl").exists()
    no_lock_left(run)


# ---------------------------------------------------------------- what stops the verb
def test_a_receipt_that_cannot_be_read_stops_with_state_invalid_and_writes_nothing(
    tmp_path, capsys, plan, plan_run
):
    bad = tmp_path / "bad-receipt.json"
    bad.write_text("{not json", encoding="utf-8")
    # the good receipt comes first: nothing of it is imported either, because every receipt is read before the first write
    imports = [entry_three(), entry_four(bad)]
    run, runner = setup(tmp_path, capsys, plan, plan_run, imports, (THREE,))
    index = run.index.read_bytes()
    done = go(runner, run)
    assert (done.code, said(done)) == (
        4,
        "ITERCLICK import stop code=E-CLK-STATE-INVALID",
    )
    assert runner.fake.requests == [] and run.index.read_bytes() == index
    assert not (run.state_root / EARLIER_KEY).exists()
    no_lock_left(run)


def test_an_item_that_matches_nothing_of_the_runs_own_iteration_stops_and_writes_no_event(
    tmp_path, capsys, plan, plan_run
):
    path = edited_receipt(
        tmp_path,
        FOUR,
        lambda d: [e for e in d["created"] if e["type"] == "subtask"][2].update(
            issues=[f"{WEB}#999"]
        ),
    )
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four(path)])
    done = go(runner, run)
    assert (done.code, said(done)) == (4, f"ITERCLICK import stop code={UNMATCHED}")
    assert not (run.iteration_dir / "journal.jsonl").exists()
    assert not (run.iteration_dir / "mapping.json").exists()
    assert (
        len(runner.fake.paths("GET")) == 17
    )  # matching needs the live reads, which are reads only
    assert state.read_state(run.run_dir)["stop"]["code"] == UNMATCHED
    no_lock_left(run)


def test_a_person_who_left_fails_the_runs_own_iteration_but_not_an_earlier_one(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path,
        capsys,
        plan,
        plan_run,
        [
            entry_four(
                edited_receipt(
                    tmp_path,
                    FOUR,
                    lambda d: d["created"][1].update(assignees=["Wes Harlan"]),
                )
            )
        ],
    )
    assert said(go(runner, run)) == f"ITERCLICK import stop code={UNMATCHED}"
    # the Iteration 3 shaped receipt names "Wes Harlan", who is in no team file: an earlier iteration takes a null person
    (tmp_path / "earlier").mkdir()
    run, runner = setup(
        tmp_path / "earlier", capsys, plan, plan_run, [entry_three()], (THREE,)
    )
    assert go(runner, run).code == 0
    left = next(e for e in events(run, EARLIER_KEY) if e["clickup_id"] == "task0302")
    assert left["entry"]["assignees"] == ["Wes Harlan"] and left["person_id"] is None


def test_a_task_the_token_cannot_find_is_journaled_missing_and_does_not_stop_the_import(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path,
        capsys,
        plan,
        plan_run,
        [entry_three()],
        (THREE,),
        {"task0303": Response({"err": "Task not found"}, 404)},
    )
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=3 skipped=0 unmatched=0"
    )
    followed = [
        (e["ev"], e["clickup_id"])
        for e in events(run, EARLIER_KEY)
        if e["ev"] == "missing"
    ]
    assert followed == [("missing", "task0303")]


def test_a_failed_read_stops_the_verb_before_the_first_event(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path,
        capsys,
        plan,
        plan_run,
        [entry_three()],
        (THREE,),
        {"task0303": Response({}, 500)},
    )
    done = go(runner, run)
    assert (done.code, said(done)) == (3, "ITERCLICK import stop code=E-CLK-READ")
    assert "reason=http_500" in done.line
    assert not (run.state_root / EARLIER_KEY / "journal.jsonl").exists()
    no_lock_left(run)
    # the same command with a healthy transport finishes it, and the index holds the iteration once
    runner.fake.routes.update(task_route(receipts(THREE)))
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=3 skipped=0 unmatched=0"
    )
    assert [e["iteration_id"] for e in state.read_index(run.state_root)].count(
        "iter-three"
    ) == 1


def test_without_a_token_the_verb_stops_with_auth_and_sends_nothing(
    tmp_path, capsys, plan, plan_run, monkeypatch
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    monkeypatch.delenv("CLICKUP_API_TOKEN")
    done = go(runner, run)
    assert (done.code, said(done)) == (4, "ITERCLICK import stop code=E-CLK-AUTH")
    assert runner.fake.requests == []
    assert not (run.iteration_dir / "journal.jsonl").exists()


def test_the_handoff_folder_is_read_only_for_a_receipt_with_bare_numbers(
    tmp_path, capsys, plan, plan_run
):
    gone = tmp_path / "no-such-handoff"
    full, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four(handoff=gone)])
    assert (
        go(runner, full).line == OK_FOUR
    )  # every reference is full: the folder is never opened
    (tmp_path / "bare").mkdir()
    bare, runner = setup(
        tmp_path / "bare", capsys, plan, plan_run, [entry_three(handoff=gone)], (THREE,)
    )
    done = go(runner, bare)
    assert (done.code, said(done)) == (
        exit_of("E-CLK-PREVIOUS-MISSING"),
        "ITERCLICK import stop code=E-CLK-PREVIOUS-MISSING",
    )
    assert not (bare.state_root / EARLIER_KEY).exists()
    assert (
        len(state.read_index(bare.state_root)) == 1
    )  # not even the index line was written


def test_a_run_folder_whose_config_names_another_state_root_is_refused(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    other = tmp_path / "elsewhere"
    other.mkdir()
    team = dict(run.team, state_root=str(other))
    (run.run_dir / "config.lock.json").write_text(json.dumps(team), encoding="utf-8")
    done = go(runner, run)
    assert said(done) == "ITERCLICK import stop code=E-CLK-STATE-INVALID"
    assert runner.fake.requests == [] and list(other.iterdir()) == []


# ---------------------------------------------------------------- what the verb is not
def test_the_verb_is_registered_and_passes_no_write_entry_to_the_client(
    tmp_path, capsys, plan, plan_run, monkeypatch
):
    from .verbs import iterclick

    assert "import" in iterclick.VERBS
    seen = []
    client_class = iterclick.clickup_api.Client
    real = client_class.allow

    def spy(self, writes):
        seen.append(set(writes))
        return real(self, writes)

    monkeypatch.setattr(client_class, "allow", spy)
    run, runner = setup(
        tmp_path, capsys, plan, plan_run, [entry_three(), entry_four()], (THREE, FOUR)
    )
    assert go(runner, run).code == 0
    assert seen == [] and runner.fake.writes() == []
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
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
