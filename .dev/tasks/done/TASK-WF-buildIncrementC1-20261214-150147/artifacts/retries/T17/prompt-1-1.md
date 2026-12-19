18c436c1d1a53b6c5e5bea0673c3417ee9be3586
Review one task for spec compliance.

Task brief: 
Depends on: Task 5, Task 14, Task 16

Add `read --run <dir>` to `SB/scripts/iterclick.py` and write `TD/test_read.py`, from DESIGN section 6 (S1 row), section 5.2 (`live/clickup-<n>.json`, `live/github-<n>.json`), section 8 ("When a task counts as closed") and section 14 (`Client.list_tasks`, `get_task`, `lib/gh_read.py`). The search scope is the target list plus every list a mapping under `state_root` names (read from the mappings, never typed). It calls `Client.list_tasks(workspace_id, list_ids, max_pages)` until ClickUp's `last_page` flag or an empty page ends the listing (a listing that reaches `max_pages` without either is `E-CLK-PAGE-CAP`, exit 3, nothing planned), then reads directly each mapped id the listing does not show with `get_task` (a refused read of one task is recorded as `inaccessible` with the helper's rule, a not-found as `missing`, neither a stop), and reads the GitHub state of every story of both iterations through `lib/gh_read.py` (a failed read is recorded `read: failed` and is not a stop; that story becomes `unknown` in task 18). The snapshot per task holds id, name, parent, list, status, status type, `date_closed`, `closed` (by `is_closed`, never by which listing returned it), assignee ids, tags, url, the description SHA-256, the GitHub issue links and the recovery line found in the description, and the creator id; never the token and never the description text. Each call writes the next `<n>`: a second call writes generation 2 and keeps generation 1 (task 21's `resume --refresh` marks S1 stale so that the next `read` runs again). A 401 or 403 is `E-CLK-AUTH`, a rate limit the helper does not absorb is `E-CLK-RATE-LIMITED` with `retry_after` in `state.json`, another failed GET is `E-CLK-READ`. It passes no write entry.

Acceptance criteria:
T17.AC1: `TD/test_read.py` passes: a listing ended by `last_page` and one ended by an empty page are complete, a short page without the flag is not the end, a listing stopped by the cap gives `E-CLK-PAGE-CAP`; a task with status type `done`, or a `date_closed`, reads closed whichever listing returned it; a mapped id absent from the listing is read directly and recorded `missing` (not found) or `inaccessible` (refused while `GET /user` works); a failed GitHub read is recorded and the run goes on; a second call writes `clickup-2.json` and keeps `clickup-1.json`.
T17.AC2: No snapshot file holds the sentinel token or any description text (a test scans every file written).
T17.AC3: The fake transport recorded only `GET` requests.
T17.AC4: Under E0 `uv run pytest TD/test_read.py -q` and pinned ruff pass.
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
Start sha: 18c436c1d1a53b6c5e5bea0673c3417ee9be3586
Diff against the start snapshot: # diff against the start snapshot 18c436c1d1a53b6c5e5bea0673c3417ee9be3586 (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index 0a92976e2..fcd049aa2 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -56,7 +56,15 @@ from zoneinfo import ZoneInfo
 _HERE = str(Path(__file__).resolve().parent)
 if sys.path[:1] != [_HERE]:
     sys.path.insert(0, _HERE)
-from lib import clickup_api, inputs, journal, state, texts  # noqa: E402
+from lib import (  # noqa: E402
+    clickup_api,
+    gh_read,
+    inputs,
+    journal,
+    rollover,
+    state,
+    texts,
+)
 from lib import config as team_config  # noqa: E402
 
 CONFIG_LIMIT_BYTES = 64 * 1024
@@ -1460,6 +1468,187 @@ def _intake(ctx):
     return {"run": ctx.run_id, "key": key, **done, "previous": previous["from"]}
 
 
+# --- the read verb (S1, design 6 and 8) --------------------------------------------------
+
+_ISSUE_LINK = re.compile(
+    r"https://github\.com/([A-Za-z0-9._-]+)/([A-Za-z0-9._-]+)/issues/([0-9]+)(?![0-9])",
+    re.IGNORECASE,
+)
+_LIVE_FILE = re.compile(r"(?:clickup|github)-([0-9]+)\.json")
+
+
+def _search_scope(config, state_root):
+    """The list ids to search: the target list, then every list a mapping under the state root names.
+
+    Read from the mappings (a journal whose mapping is not rebuilt yet gives its events' lists), never typed."""
+    scope = [config["list_id"]]
+    for folder in journal._iteration_folders(state_root):
+        mapping = journal._read_mapping(folder)
+        if mapping is not None:
+            named = [(mapping.get("list") or {}).get("id")]
+        else:
+            named = [e.get("list") for e in journal.events(folder)]
+        scope += [str(n) for n in named if n and str(n) not in scope]
+    return scope
+
+
+def _description(task):
+    text = task.get("markdown_description") or task.get("description") or ""
+    return text if isinstance(text, str) else ""
+
+
+def _task_row(task, task_id, how):
+    """One task of ``live/clickup-<n>.json``: the fields of design 5.2, never the description text.
+
+    ``closed`` is the rule of design 8 (``rollover.is_closed``), whichever listing or read returned the task."""
+    status = task.get("status") if isinstance(task.get("status"), dict) else {}
+    text = _description(task)
+    links = []
+    for owner, repo, number in _ISSUE_LINK.findall(text):
+        ref = f"{owner}/{repo}#{number}"
+        if ref not in links:
+            links.append(ref)
+    line = next(
+        (
+            ln.strip()
+            for ln in text.splitlines()
+            if journal.parse_recovery_line(ln) is not None
+        ),
+        None,
+    )
+    tags = [t.get("name") if isinstance(t, dict) else t for t in task.get("tags") or []]
+    return {
+        "id": task_id,
+        "read": how,
+        "name": task.get("name"),
+        "parent": str(task["parent"]) if task.get("parent") else None,
+        "list": rollover._list_id(task),
+        "status": rollover._status_word(task),
+        "status_type": status.get("type"),
+        "date_closed": task.get("date_closed"),
+        "closed": rollover.is_closed(task),
+        "assignee_ids": rollover.assignee_ids(task),
+        "tags": [t for t in tags if isinstance(t, str)],
+        "url": task.get("url"),
+        "description_sha256": journal._digest(text),
+        "issue_links": links,
+        "recovery_line": line,
+        "creator_id": rollover._creator_id(task),
+    }
+
+
+def _read_listing(client, config, scope):
+    """The whole listing of the scope as task rows (a task listed twice counts once), or the page cap stop."""
+    tasks, complete = client.list_tasks(
+        config["workspace_id"], scope, config["max_pages"]
+    )
+    if not complete:
+        raise _Stop("E-CLK-PAGE-CAP", max_pages=config["max_pages"])
+    rows = {}
+    for task in tasks:
+        if isinstance(task, dict) and task.get("id") is not None:
+            rows.setdefault(str(task["id"]), _task_row(task, str(task["id"]), "listed"))
+    return rows
+
+
+def _read_mapped(client, rows, mapped):
+    """Read by id each mapped task the listing did not show: a refused read is ``inaccessible`` and a not-found read is
+    ``missing`` (the helper's own rule, which asks ``GET /user`` to tell a hidden task from a bad token). Neither stops."""
+    for task_id in sorted(mapped - rows.keys()):
+        try:
+            task = client.get_task(task_id)
+        except clickup_api.ClickUpError as error:
+            if error.reason not in ("not_found", "inaccessible"):
+                raise
+            rows[task_id] = {
+                "id": task_id,
+                "read": "missing" if error.reason == "not_found" else "inaccessible",
+            }
+        else:
+            rows[task_id] = _task_row(task, task_id, "direct")
+
+
+def _story_refs(*projections):
+    """``Owner/Repo#N`` of every story of the projections, once each (a bare story has no ``ref`` and no read)."""
+    refs = []
+    for projection in projections:
+        for story in projection.get("stories") or []:
+            ref = story.get("ref") if isinstance(story, dict) else None
+            if isinstance(ref, str) and ref not in refs:
+                refs.append(ref)
+    return refs
+
+
+def _read_issue(ref, runner, sleep):
+    """One GitHub issue through ``lib/gh_read.py``: its four fields, or ``read: failed`` (never a stop)."""
+    try:
+        repo, number = ref.rsplit("#", 1)
+        found = gh_read.issue(repo, int(number), runner, sleep)
+    except ValueError:  # a ref that forms no allowed path (GhRefused is a ValueError)
+        found = None
+    return {"read": "ok", **found} if found else {"read": "failed"}
+
+
+def _next_generation(live):
+    live.mkdir(exist_ok=True)
+    found = [int(m.group(1)) for m in map(_LIVE_FILE.fullmatch, os.listdir(live)) if m]
+    return max(found, default=0) + 1
+
+
+@register("read")
+def _read(ctx):
+    """``read --run <dir>``: S1. Lists the whole search scope, reads the mapped ids the listing lacks and the GitHub
+    state of every story of both iterations, then writes the next generation ``<n>`` of ``live/github-<n>.json`` and
+    ``live/clickup-<n>.json`` (an earlier generation is kept). Nothing is written when a read stops the verb; the
+    ClickUp file is written last, so a generation that has both files is complete. No write is ever sent."""
+    run_dir = ctx.run_dir
+    config = team_config.load(run_dir / "config.lock.json", home=ctx.home)
+    plan = _run_file(run_dir, "inputs/plan-projection.json")
+    previous = _run_file(run_dir, "inputs/previous-projection.json")
+    ctx.inputs += [
+        "config.lock.json",
+        "inputs/plan-projection.json",
+        "inputs/previous-projection.json",
+    ]
+    state_root = state.check_state_root(config["state_root"])
+    scope = _search_scope(config, state_root)
+    client = ctx.client()
+    rows = _read_listing(client, config, scope)
+    listed = len(rows)
+    _read_mapped(client, rows, journal._mapped_ids(state_root, {}))
+    refs = _story_refs(plan, previous)
+    runner = ctx.runner or subprocess.run
+    stories = {ref: _read_issue(ref, runner, ctx.sleep) for ref in refs}
+
+    number = _next_generation(run_dir / "live")
+    head = {"v": 1, "generation": number, "read_at": _iso(ctx.now())}
+    github = f"live/github-{number}.json"
+    clickup = f"live/clickup-{number}.json"
+    _put_json(run_dir / github, {**head, "stories": stories})
+    _put_json(
+        run_dir / clickup,
+        {
+            **head,
+            "workspace_id": config["workspace_id"],
+            "scope": scope,
+            "max_pages": config["max_pages"],
+            "listed": listed,
+            "tasks": list(rows.values()),
+        },
+    )
+    ctx.outputs += [github, clickup]
+    reads = [row["read"] for row in rows.values()]
+    return {
+        "generation": number,
+        "tasks": listed,
+        "direct": reads.count("direct"),
+        "missing": reads.count("missing"),
+        "inaccessible": reads.count("inaccessible"),
+        "stories": len(refs),
+        "github_failed": sum(s["read"] == "failed" for s in stories.values()),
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
## FILE tests/skills/iteration_clickup/test_read.py
```
"""The ``read`` verb of ``scripts/iterclick.py`` (design 6, step S1, and design 8, "When a task counts as closed").

Every case runs the verb through ``main`` (``verbs.VerbRunner``) on a made-up run folder (``runs.py``), a temporary state
root, the fake ClickUp transport (which serves the task listing page by page and ``GET /task/{id}``) and a fake runner
for the GitHub reader (``lib/gh_read.py`` takes an injected runner and sleep, so the real program never starts). The runner
asserts after each call that the fake saw no ``POST``, ``PUT`` or ``DELETE``; the cases here also show the verb sent
nothing but ``GET`` and never asked the client for a write entry. Every id, name and url is made up.
"""

import hashlib
import json
from types import SimpleNamespace

import pytest

from .fake_clickup import BAD_BODY, FakeClickUp, Response, http
from .journal_kit import ev, install_clock, intent, iteration_dir, write_journal
from .loader import load_lib
from .runs import EARLIER_KEY, make_import_run
from .verbs import NOW, VerbRunner, iterclick

journal = load_lib("journal")
state = load_lib("state")

TOKEN = "sentinel-made-up-token"
DESC = "SENTINEL-DESCRIPTION-TEXT of a made-up task"
WORKSPACE = "9000101"  # the workspace and target list of fixtures/config/team-full.json
TARGET = "9000103"
LISTING = ("GET", "/team/{workspace_id}/task")
WEB = "sample-org/web"
LINE = (
    'Sync reference: ["sample", "sample-iteration-4", "task", "coordinators", "ceri"]'
)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


# ---------------------------------------------------------------- builders
def story(ref):
    owner_repo, number = ref.rsplit("#", 1)
    return {
        "ref": ref,
        "title": f"Story {number}",
        "url": f"https://github.com/{owner_repo}/issues/{number}",
    }


def make_run(tmp_path, plan_refs=(), previous_refs=(), max_pages=None):
    """The run folder ``intake`` would leave, plus the previous projection ``read`` also takes."""
    plan = {"plan_hash": "ab" * 32, "stories": [story(r) for r in plan_refs]}
    run = make_import_run(tmp_path, plan, tmp_path / "plan-run")
    previous = {
        "v": 1,
        "handoff": None,
        "stories": [
            story(r) if r else {"ref": None, "title": "Bare"} for r in previous_refs
        ],
        "bare_files": [],
        "warnings": [],
    }
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(previous), encoding="utf-8"
    )
    if max_pages is not None:
        run.team["max_pages"] = max_pages
        (run.run_dir / "config.lock.json").write_text(
            json.dumps(run.team), encoding="utf-8"
        )
    return run


def add_mapping(run, ids, list_id="list0001", key=EARLIER_KEY):
    """An earlier iteration whose journal and rebuilt mapping name these ClickUp ids in this list."""
    events = []
    for n, task_id in enumerate(ids, 1):
        item, action = ["task", "coordinators", f"person{n}"], f"1:p-{n:02d}"
        events.append(intent(item, action, key, list=list_id))
        events.append(
            ev(
                "created",
                item,
                action,
                clickup_id=task_id,
                url=f"https://app.clickup.com/t/{task_id}",
                found_by="response",
            )
        )
    folder = iteration_dir(run.state_root, key)
    write_journal(folder, events)
    journal.rebuild(folder)


def ctask(task_id, kind="open", **extra):
    out = {
        "id": task_id,
        "name": f"Name of {task_id}",
        "parent": None,
        "url": f"https://app.clickup.com/t/{task_id}",
        "list": {"id": TARGET},
        "status": {"status": "to do", "type": kind},
        "date_closed": None,
        "assignees": [{"id": 9000201}, {"id": 9000202}],
        "creator": {"id": 9000203},
        "tags": [{"name": "sample-tag"}],
        "markdown_description": DESC,
    }
    out.update(extra)
    return out


def pages(*bodies):
    """The listing route: page ``i`` answers ``bodies[i]``; a page past the end is an empty one."""

    def answer(request):
        page = int(request["params"]["page"][0])
        return bodies[page] if page < len(bodies) else {"tasks": []}

    return {LISTING: answer}


def by_id(answers):
    """The ``GET /task/{id}`` route: ``answers`` maps an id to a task dict or a ``Response``."""

    def answer(request):
        return answers[request["path"].rsplit("/", 1)[1]]

    return {("GET", "/task/{task_id}"): answer}


def gh_issue(state_word="closed", reason="completed", repo=WEB):
    return {
        "state": state_word,
        "state_reason": reason,
        "repository_url": f"https://api.github.com/repos/{repo}",
        "assignees": [{"login": "sample-login"}],
    }


class Gh:
    """The fake runner of the GitHub reader: serves ``answers`` by the path word of the argv and records every argv."""

    def __init__(self, answers=None):
        self.answers = answers or {}
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append(list(argv))
        answer = self.answers.get(argv[2])
        if answer is None:
            return SimpleNamespace(returncode=1, stdout="")
        return SimpleNamespace(returncode=0, stdout=json.dumps(answer))

    def paths(self):
        return [argv[2] for argv in self.calls]


def setup(tmp_path, capsys, routes, gh=None, forced=None, **make):
    run = make_run(tmp_path, **make)
    fake = FakeClickUp(routes=routes, forced=forced)
    return run, VerbRunner(tmp_path, capsys, fake=fake, gh=gh)


def go(runner, run):
    return runner.run("read", "--run", str(run.run_dir))


def live(run, name):
    return json.loads((run.run_dir / "live" / name).read_text("utf-8"))


def rows(run, number=1):
    return {t["id"]: t for t in live(run, f"clickup-{number}.json")["tasks"]}


def live_files(run):
    return sorted(p.name for p in (run.run_dir / "live").iterdir())


def listing_calls(runner):
    return [
        r for r in runner.fake.calls("GET") if r["path"] == f"/team/{WORKSPACE}/task"
    ]


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def stopped(done, code):
    assert done.line.startswith(f"ITERCLICK read stop code={code}"), done.out
    assert done.code == exit_of(code)


# ---------------------------------------------------------------- where a listing ends
def test_a_listing_ended_by_last_page_is_complete(tmp_path, capsys):
    routes = pages(
        {"tasks": [ctask("task0101"), ctask("task0102")], "last_page": False},
        {"tasks": [ctask("task0103")], "last_page": True},
        {"tasks": [ctask("task0199")]},  # a third page is never asked for
    )
    run, runner = setup(tmp_path, capsys, routes)
    done = go(runner, run)
    assert done.code == 0
    assert done.line == (
        "ITERCLICK read ok generation=1 tasks=3 direct=0 missing=0 inaccessible=0 stories=0 github_failed=0"
    )
    assert sorted(rows(run)) == ["task0101", "task0102", "task0103"]
    assert [r["params"]["page"] for r in listing_calls(runner)] == [["0"], ["1"]]


def test_a_listing_with_no_flag_ended_by_an_empty_page_is_complete(tmp_path, capsys):
    routes = pages({"tasks": [ctask("task0101")]}, {"tasks": []})
    run, runner = setup(tmp_path, capsys, routes)
    done = go(runner, run)
    assert (done.code, done.line.split()[2]) == (0, "ok")
    assert list(rows(run)) == ["task0101"]
    assert len(listing_calls(runner)) == 2


def test_a_short_page_without_the_flag_is_not_the_end(tmp_path, capsys):
    routes = pages(
        {"tasks": [ctask("task0101")]},  # one task: a short page, and no last_page flag
        {"tasks": [ctask("task0102")]},
        {"tasks": []},
    )
    run, runner = setup(tmp_path, capsys, routes)
    done = go(runner, run)
    assert done.code == 0 and " tasks=2 " in done.line
    assert len(listing_calls(runner)) == 3


@pytest.mark.parametrize("flag", [{}, {"last_page": False}])
def test_a_listing_stopped_by_the_cap_gives_the_page_cap_stop_and_plans_nothing(
    tmp_path, capsys, flag
):
    full = {"tasks": [ctask("task0101")], **flag}
    other = {"tasks": [ctask("task0102")], **flag}
    run, runner = setup(tmp_path, capsys, pages(full, other, full), max_pages=2)
    done = go(runner, run)
    stopped(done, "E-CLK-PAGE-CAP")
    assert done.code == 3
    assert len(listing_calls(runner)) == 2  # the cap is the config's max_pages
    assert live_files(run) == []  # nothing for the later steps to plan from
    assert state.read_state(run.run_dir)["stop"]["code"] == "E-CLK-PAGE-CAP"
    assert not (run.run_dir / "run.lock").exists()


# ---------------------------------------------------------------- when a task counts as closed
@pytest.mark.parametrize(
    "task, closed",
    [
        (ctask("task0101", kind="done"), True),
        (ctask("task0102", kind="closed"), True),
        (ctask("task0103", kind="open", date_closed="1798000000000"), True),
        (ctask("task0104", kind="custom"), False),
        (ctask("task0105", status={"status": "closed", "type": "open"}), False),
    ],
)
def test_a_task_reads_closed_by_its_status_type_or_date_closed_whichever_listing_returned_it(
    tmp_path, capsys, task, closed
):
    # the client marks ``closed`` itself; a lying ``closed`` key of the answer is never believed either
    lie = {**task, "closed": not closed}
    routes = {**pages({"tasks": [lie], "last_page": True}), **by_id({})}
    run, runner = setup(tmp_path, capsys, routes)
    assert go(runner, run).code == 0
    row = rows(run)[task["id"]]
    assert (row["closed"], row["read"]) == (closed, "listed")

    # the same task read directly, because it is mapped and no listing showed it, reads the same way
    add_mapping(run, [task["id"]])
    routes = {**pages({"tasks": [], "last_page": True}), **by_id({task["id"]: lie})}
    runner.fake.routes.update(routes)
    assert go(runner, run).code == 0
    row = rows(run, 2)[task["id"]]
    assert (row["closed"], row["read"]) == (closed, "direct")


# ---------------------------------------------------------------- mapped ids the listing does not show
def test_a_mapped_id_the_listing_lacks_is_read_directly_and_recorded_as_found_missing_or_inaccessible(
    tmp_path, capsys
):
    routes = {
        **pages({"tasks": [ctask("task0201")], "last_page": True}),
        **by_id(
            {
                "task0202": ctask("task0202", kind="done"),
                "task0203": Response({"err": "not found"}, 404),
                "task0204": Response({"err": "no access"}, 403),
            }
        ),
    }
    run, runner = setup(tmp_path, capsys, routes)
    add_mapping(run, ["task0201", "task0202", "task0203", "task0204"])
    done = go(runner, run)
    assert done.code == 0
    assert done.line == (
        "ITERCLICK read ok generation=1 tasks=1 direct=1 missing=1 inaccessible=1 stories=0 github_failed=0"
    )
    found = rows(run)
    assert {i: found[i]["read"] for i in found} == {
        "task0201": "listed",
        "task0202": "direct",
        "task0203": "missing",
        "task0204": "inaccessible",
    }
    assert found["task0202"]["closed"] is True
    assert set(found["task0203"]) == {
        "id",
        "read",
    }  # no field of a task nobody could read
    # a task the listing showed is not read again; the refused read asked GET /user, which answered
    assert runner.fake.paths("GET").count("/task/task0201") == 0
    assert runner.fake.paths("GET").count("/user") == 1
    assert sorted(p for p in runner.fake.paths("GET") if p.startswith("/task/")) == [
        "/task/task0202",
        "/task/task0203",
        "/task/task0204",
    ]


def test_the_search_scope_is_the_target_list_then_every_list_a_mapping_names(
    tmp_path, capsys
):
    run, runner = setup(
        tmp_path, capsys, pages({"tasks": [ctask("task0101")], "last_page": True})
    )
    add_mapping(run, ["task0301"], list_id="list0001", key=EARLIER_KEY)
    add_mapping(run, ["task0302"], list_id="list0002", key="sample-iteration-2")
    add_mapping(run, ["task0303"], list_id="list0001", key="sample-iteration-1")
    runner.fake.routes.update(
        by_id({i: ctask(i) for i in ("task0301", "task0302", "task0303")})
    )
    assert go(runner, run).code == 0
    asked = listing_calls(runner)[0]["params"]["list_ids[]"]
    assert asked == [TARGET, "list0001", "list0002"]
    assert live(run, "clickup-1.json")["scope"] == asked
    assert listing_calls(runner)[0]["path"] == f"/team/{WORKSPACE}/task"
    assert listing_calls(runner)[0]["params"]["include_closed"] == ["true"]
    assert listing_calls(runner)[0]["params"]["subtasks"] == ["true"]


def test_with_no_mapping_the_scope_is_the_target_list_alone(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": [], "last_page": True}))
    assert go(runner, run).code == 0
    assert listing_calls(runner)[0]["params"]["list_ids[]"] == [TARGET]


# ---------------------------------------------------------------- the snapshot of one task
def test_a_task_snapshot_holds_the_fields_of_the_design_and_never_the_description(
    tmp_path, capsys
):
    text = f"{DESC}\nSee https://github.com/{WEB}/issues/12 and https://github.com/{WEB}/issues/123.\n{LINE}\nlast"
    task = ctask(
        "task0101",
        kind="done",
        parent="task0100",
        date_closed="1798000000000",
        markdown_description=text,
        tags=[{"name": "sample-tag"}, {"name": "second"}],
    )
    run, runner = setup(tmp_path, capsys, pages({"tasks": [task], "last_page": True}))
    assert go(runner, run).code == 0
    assert rows(run)["task0101"] == {
        "id": "task0101",
        "read": "listed",
        "name": "Name of task0101",
        "parent": "task0100",
        "list": TARGET,
        "status": "to do",
        "status_type": "done",
        "date_closed": "1798000000000",
        "closed": True,
        "assignee_ids": [9000201, 9000202],
        "tags": ["sample-tag", "second"],
        "url": "https://app.clickup.com/t/task0101",
        "description_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "issue_links": [f"{WEB}#12", f"{WEB}#123"],
        "recovery_line": LINE,
        "creator_id": 9000203,
    }
    head = live(run, "clickup-1.json")
    assert (head["v"], head["generation"], head["workspace_id"]) == (1, 1, WORKSPACE)
    assert head["listed"] == 1 and head["max_pages"] == 20


def test_a_task_listed_twice_counts_once(tmp_path, capsys):
    page = {"tasks": [ctask("task0101"), ctask("task0101")], "last_page": True}
    run, runner = setup(tmp_path, capsys, pages(page))
    assert " tasks=1 " in go(runner, run).line
    assert list(rows(run)) == ["task0101"]


# ---------------------------------------------------------------- the GitHub reads
def test_the_github_state_of_every_story_of_both_iterations_is_read_once_and_a_failed_read_goes_on(
    tmp_path, capsys
):
    gh = Gh(
        {
            "repos/sample-org/web/issues/1": gh_issue(),
            "repos/sample-org/tools/issues/7": gh_issue(
                "open", None, "sample-org/tools"
            ),
        }
    )
    run, runner = setup(
        tmp_path,
        capsys,
        pages({"tasks": [], "last_page": True}),
        gh=gh,
        plan_refs=[f"{WEB}#1", f"{WEB}#2"],
        previous_refs=[
            f"{WEB}#2",
            "sample-org/tools#7",
            None,
        ],  # a bare story has no ref and no read
    )
    done = go(runner, run)
    assert done.code == 0
    assert done.line.endswith("stories=3 github_failed=1")
    # one read of web#1 and of tools#7, three tries of web#2 (1 and 2 seconds apart), never the real program
    assert sorted(gh.paths()) == sorted(
        ["repos/sample-org/web/issues/1"]
        + ["repos/sample-org/web/issues/2"] * 3
        + ["repos/sample-org/tools/issues/7"]
    )
    assert all(argv[0] == "gh" and len(argv) == 3 for argv in gh.calls)
    assert runner.sleeps == [1, 2]
    assert live(run, "github-1.json")["stories"] == {
        f"{WEB}#1": {
            "read": "ok",
            "state": "closed",
            "state_reason": "completed",
            "repository": WEB,
            "assignees": ["sample-login"],
        },
        f"{WEB}#2": {"read": "failed"},
        "sample-org/tools#7": {
            "read": "ok",
            "state": "open",
            "state_reason": None,
            "repository": "sample-org/tools",
            "assignees": ["sample-login"],
        },
    }
    # the ClickUp file is complete although a GitHub read failed
    assert live_files(run) == ["clickup-1.json", "github-1.json"]


# ---------------------------------------------------------------- generations
def test_a_second_call_writes_generation_2_and_keeps_generation_1(tmp_path, capsys):
    first = pages({"tasks": [ctask("task0101")], "last_page": True})
    run, runner = setup(
        tmp_path,
        capsys,
        first,
        gh=Gh({"repos/sample-org/web/issues/1": gh_issue()}),
        plan_refs=[f"{WEB}#1"],
    )
    assert go(runner, run).line.startswith("ITERCLICK read ok generation=1 ")
    kept = {n: (run.run_dir / "live" / n).read_bytes() for n in live_files(run)}
    runner.fake.routes.update(
        pages({"tasks": [ctask("task0101"), ctask("task0102")], "last_page": True})
    )
    assert go(runner, run).line.startswith("ITERCLICK read ok generation=2 ")
    assert live_files(run) == [
        "clickup-1.json",
        "clickup-2.json",
        "github-1.json",
        "github-2.json",
    ]
    assert {n: (run.run_dir / "live" / n).read_bytes() for n in kept} == kept
    assert sorted(rows(run, 1)) == ["task0101"]
    assert sorted(rows(run, 2)) == ["task0101", "task0102"]
    assert live(run, "clickup-2.json")["generation"] == 2


def test_a_run_with_a_half_written_generation_continues_after_it(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": [], "last_page": True}))
    (run.run_dir / "live" / "github-1.json").write_text("{}", encoding="utf-8")
    assert go(runner, run).line.startswith("ITERCLICK read ok generation=2 ")


# ---------------------------------------------------------------- the stops
def test_a_401_on_the_listing_is_the_auth_stop(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}), forced=[http(401)])
    stopped(go(runner, run), "E-CLK-AUTH")
    assert live_files(run) == []


def test_a_403_on_the_listing_is_the_auth_stop(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}), forced=[http(403)])
    stopped(go(runner, run), "E-CLK-AUTH")


def test_a_refused_read_of_a_mapped_task_while_the_token_is_refused_is_the_auth_stop(
    tmp_path, capsys
):
    routes = {
        **pages({"tasks": [], "last_page": True}),
        **by_id({"task0201": Response({"err": "no"}, 401)}),
        ("GET", "/user"): Response({"err": "no"}, 401),
    }
    run, runner = setup(tmp_path, capsys, routes)
    add_mapping(run, ["task0201"])
    stopped(go(runner, run), "E-CLK-AUTH")
    assert live_files(run) == []


def test_a_rate_limit_the_helper_does_not_absorb_is_the_rate_limit_stop_with_retry_after(
    tmp_path, capsys
):
    wait = {"X-RateLimit-Reset": str(int(NOW) + 5)}
    run, runner = setup(
        tmp_path,
        capsys,
        pages({"tasks": []}),
        forced=[
            http(429, **wait),
            http(429, **wait),
        ],  # the helper waits once and retries once
    )
    done = go(runner, run)
    stopped(done, "E-CLK-RATE-LIMITED")
    assert "retry_after=" in done.line
    assert runner.sleeps == [6.0]
    stop = state.read_state(run.run_dir)["stop"]
    assert stop["code"] == "E-CLK-RATE-LIMITED"
    assert stop["step"] == "S1" and stop["retry_after"].endswith("Z")
    assert live_files(run) == []


@pytest.mark.parametrize(
    "forced",
    [[http(500)], [http(404)], [http(400)]],
)
def test_any_other_failed_listing_read_is_the_read_stop(tmp_path, capsys, forced):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}), forced=forced)
    done = go(runner, run)
    stopped(done, "E-CLK-READ")
    assert f"reason=http_{forced[0].status}" in done.line
    assert live_files(run) == []


def test_a_listing_answer_that_is_not_json_is_the_read_stop(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}), forced=[BAD_BODY])
    stopped(go(runner, run), "E-CLK-READ")


def test_a_failed_direct_read_that_is_neither_refused_nor_missing_is_the_read_stop(
    tmp_path, capsys
):
    routes = {
        **pages({"tasks": [], "last_page": True}),
        **by_id({"task0201": Response({"err": "boom"}, 500)}),
    }
    run, runner = setup(tmp_path, capsys, routes)
    add_mapping(run, ["task0201"])
    done = go(runner, run)
    stopped(done, "E-CLK-READ")
    assert "reason=http_500" in done.line
    assert live_files(run) == []


def test_a_run_folder_without_its_previous_projection_stops_and_writes_nothing(
    tmp_path, capsys
):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}))
    (run.run_dir / "inputs" / "previous-projection.json").unlink()
    stopped(go(runner, run), "E-CLK-STATE-INVALID")
    assert runner.fake.requests == [] and live_files(run) == []


# ---------------------------------------------------------------- the record, the token, no write
def test_the_step_is_recorded_with_its_inputs_and_outputs(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": [], "last_page": True}))
    assert go(runner, run).code == 0
    step = state.read_state(run.run_dir)["steps"]["S1"]
    assert step["ended"] is True
    assert sorted(step["inputs"]) == [
        "config.lock.json",
        "inputs/plan-projection.json",
        "inputs/previous-projection.json",
    ]
    assert sorted(step["outputs"]) == ["live/clickup-1.json", "live/github-1.json"]
    assert " read ok step=S1" in (run.run_dir / "record.md").read_text("utf-8")


def test_no_file_written_and_nothing_printed_holds_the_token_or_any_description_text(
    tmp_path, capsys
):
    gh = Gh({"repos/sample-org/web/issues/1": gh_issue()})
    routes = {
        **pages({"tasks": [ctask("task0101"), ctask("task0102")], "last_page": True}),
        **by_id({"task0201": ctask("task0201")}),
    }
    run, runner = setup(tmp_path, capsys, routes, gh=gh, plan_refs=[f"{WEB}#1"])
    add_mapping(run, ["task0201"])
    done = go(runner, run)
    assert done.code == 0
    written = [p for p in tmp_path.rglob("*") if p.is_file()]
    assert any(p.name == "clickup-1.json" for p in written)
    for path in written:
        data = path.read_bytes()
        assert TOKEN.encode() not in data, path
        assert b"SENTINEL-DESCRIPTION-TEXT" not in data, path
    assert TOKEN not in done.out + done.err
    assert "SENTINEL-DESCRIPTION-TEXT" not in done.out + done.err
    # the digest stands in for the text
    assert (
        rows(run)["task0101"]["description_sha256"]
        == hashlib.sha256(DESC.encode("utf-8")).hexdigest()
    )


def test_the_verb_sends_only_get_requests_and_passes_no_write_entry_to_the_client(
    tmp_path, capsys, monkeypatch
):
    def refuse(self, writes):
        raise AssertionError("the read verb passed a write entry to the client")

    monkeypatch.setattr(iterclick.clickup_api.Client, "allow", refuse)
    routes = {
        **pages({"tasks": [ctask("task0101")], "last_page": True}),
        **by_id({"task0201": Response({"err": "no"}, 404)}),
    }
    run, runner = setup(tmp_path, capsys, routes)
    add_mapping(run, ["task0201"])
    assert go(runner, run).code == 0
    assert {r["method"] for r in runner.fake.requests} == {"GET"}
    assert runner.fake.writes() == []


def test_the_driver_registers_the_read_verb():
    assert "read" in iterclick.VERBS
    assert state.STEP_OF["read"] == "S1"
```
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
