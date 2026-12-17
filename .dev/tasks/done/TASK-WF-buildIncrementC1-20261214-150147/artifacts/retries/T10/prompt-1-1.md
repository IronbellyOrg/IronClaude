a90d2b41f6826053f8078ce539e954ce7584a594
Review one task for spec compliance.

Task brief: 
Depends on: Task 9

Extend `SB/scripts/lib/rollover.py` with `handmade(listing, mapped_ids, imports, scanned_lists, people, previous_assignee_ids)` and create `TD/test_handmade.py`, from DESIGN section 9 ("How they are found", "How they are listed") and the hand-made row of section 5.4 (`handmade.json`). A task of the scanned lists is hand-made when its id is in no mapping under `state_root` (every iteration, not only the two the run reads; an id in an item's `duplicates` counts as mapped), in no imported receipt, and carries no recovery line of this team (that is an unmapped match, not hand-made). It is related when it sits under a mapped parent at any depth the listing shows, or its description or a custom field value links a story of either iteration by the GitHub-link rule of `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` `match_rule` (read lines 148 to 160: the issue URL not followed by a digit; copy the rule, do not import it), or it is open (use `is_closed`) and assigned to a person of either iteration (a ClickUp user id in the team file's `people`, or an assignee id read live on an old item of the previous iteration). Return, per hand-made task, `task_id`, `name`, `url`, `parent_clickup_id`, `list`, `status`, `assignee_ids`, `creator_id`, `desc_sha256` (never the description text), `issues`, `related` (`parent`, `link`, `assignee` or null) and, for a related task only, `offers`: exactly `close` and `comment`, each with an action id `h-<nn>`; never a reassignment, rename, text edit, move, tag change or deletion. Every unmapped task that is not related is returned for the line under "other tasks in these lists, left alone"; none is reduced to a count.

Acceptance criteria:
T10.AC1: `TD/test_handmade.py` passes: detection by parent, by link and by assignee each has a passing case and a negative; a hand-made task is never in the data that becomes `changes.json`; every unmapped task is listed and none only counted; a task carrying this team's recovery line is returned as an unmapped match, not hand-made; a task mapped in any iteration under `state_root` is not hand-made; `offers` hold only `close` and `comment` with ids `h-01`, `h-02` and so on; the description text of a hand-made task appears in no returned value or file the test writes.
T10.AC2: The apply cases ("a hand-made action runs only when its `h-<nn>` is in the line") are named in `./artifacts/deviations.md` as C-3, not built.
T10.AC3: Under E0 `uv run pytest TD/test_handmade.py TD/test_rollover_rules.py -q` and pinned ruff pass.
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
Start sha: a90d2b41f6826053f8078ce539e954ce7584a594
Diff against the start snapshot: # diff against the start snapshot a90d2b41f6826053f8078ce539e954ce7584a594 (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
19a20,23
> 
> ``handmade`` (design section 9, at the end of this module) finds the tasks of the scanned lists that no record names. It
> reads the listing it is given and nothing else; the caller computes ``mapped_ids`` (every id any iteration's mapping or
> journal names, a duplicate's included) and ``imports`` (the ids the imported receipts name).
21a26
> import hashlib
22a28
> import re
565a572,811
>     }
> 
> 
> # ---------------------------------------------------------------- hand-made tasks (design section 9)
> # copies of ``lib/journal.py`` (this module imports no other lib module); a test pins them to the journal's own
> RECOVERY_PREFIX = "Sync reference: "
> LINE_KINDS = ("feature", "task", "probe")
> HANDMADE_OFFERS = (
>     "close",
>     "comment",
> )  # the only two actions ever offered for a hand-made task
> RELATED_BY = ("parent", "link", "assignee")  # the order in which the reasons are tried
> 
> 
> def _valid_line(value):
>     return (
>         isinstance(value, list)
>         and len(value) == 5
>         and all(isinstance(v, str) and v for v in value[:4])
>         and value[2] in LINE_KINDS
>         and (
>             (value[2] == "task" and isinstance(value[4], str) and bool(value[4]))
>             or (value[2] != "task" and value[4] is None)
>         )
>     )
> 
> 
> def _recovery_teams(text):
>     """The team slug of every valid ``Sync reference: [...]`` line of a text."""
>     if not isinstance(text, str):
>         return []
>     found = []
>     for line in text.splitlines():
>         line = line.strip()
>         if not line.startswith(RECOVERY_PREFIX):
>             continue
>         try:
>             value = json.loads(line[len(RECOVERY_PREFIX) :])
>         except ValueError:
>             continue
>         if _valid_line(value):
>             found.append(value[0])
>     return found
> 
> 
> def _description(task):
>     text = task.get("markdown_description") or task.get("description") or ""
>     return text if isinstance(text, str) else ""
> 
> 
> def _carries_line(task, team_slug):
>     """True when the task carries a recovery line of this team (any team when ``team_slug`` is None)."""
>     teams = _recovery_teams(_description(task)) + _recovery_teams(
>         task.get("recovery_line")
>     )
>     return bool(teams) if team_slug is None else team_slug in teams
> 
> 
> def _strings(value):
>     """Every string inside a value (a copy of the walk of ``match_rule`` in the issue skill)."""
>     if isinstance(value, str):
>         return [value]
>     if isinstance(value, dict):
>         return [s for v in value.values() for s in _strings(v)]
>     if isinstance(value, list):
>         return [s for v in value for s in _strings(v)]
>     if value is None or isinstance(value, bool):
>         return []
>     return [str(value)]
> 
> 
> def _story_url(story):
>     url = story.get("url")
>     if isinstance(url, str) and url.strip():
>         return url.strip()
>     ref = story.get("ref")
>     if isinstance(ref, str) and "#" in ref:
>         repo, number = ref.rsplit("#", 1)
>         return f"https://github.com/{repo}/issues/{number}"
>     return None
> 
> 
> def _linked(task, stories):
>     """The refs of the stories the task's description or a custom field value links.
> 
>     The GitHub-link rule of ``match_rule`` in the issue skill: the issue url, not followed by a digit (so issue 12 is
>     not found inside the url of issue 123), in any case. The task name is not read.
>     """
>     texts = _strings(task.get("markdown_description") or task.get("description") or "")
>     for field in task.get("custom_fields") or []:
>         if isinstance(field, dict):
>             texts.extend(_strings(field.get("value")))
>     found = []
>     for story in stories:
>         url = _story_url(story) if isinstance(story, dict) else None
>         if not url or story.get("ref") in found:
>             continue
>         pattern = re.escape(url.rstrip("/")) + r"(?![0-9])"
>         if any(re.search(pattern, text, re.IGNORECASE) for text in texts):
>             found.append(story.get("ref"))
>     return found
> 
> 
> def _under_mapped(task, by_id, mapped):
>     """True when a parent, grandparent and so on of the task (as far as the listing shows) is a mapped id."""
>     seen, parent = set(), task.get("parent")
>     while parent and str(parent) not in seen:
>         parent = str(parent)
>         if parent in mapped:
>             return True
>         seen.add(parent)
>         parent = (by_id.get(parent) or {}).get("parent")
>     return False
> 
> 
> def _list_id(task):
>     found = task.get("list")
>     found = found.get("id") if isinstance(found, dict) else found
>     return str(found) if found not in (None, "") else None
> 
> 
> def _status_word(task):
>     status = task.get("status")
>     status = status.get("status") if isinstance(status, dict) else status
>     return status if isinstance(status, str) else None
> 
> 
> def _creator_id(task):
>     creator = task.get("creator")
>     return _uid(creator.get("id") if isinstance(creator, dict) else creator)
> 
> 
> def handmade(
>     listing,
>     mapped_ids,
>     imports,
>     scanned_lists,
>     people,
>     previous_assignee_ids,
>     stories=(),
>     team_slug=None,
> ):
>     """The hand-made tasks of the scanned lists, with why each is related (or not) to the iteration (design section 9).
> 
>     ``listing``: the live tasks of the scanned lists (dicts as ClickUp gives them: ``id``, ``name``, ``url``, ``parent``,
>     ``list``, ``status``, ``assignees``, ``creator``, ``markdown_description`` or ``description``, ``custom_fields``,
>     ``date_closed``). ``mapped_ids``: every ClickUp id any iteration under the state root names, a duplicate's included.
>     ``imports``: the ids the imported receipts name. ``scanned_lists``: the list ids searched (a task of another list is
>     ignored; a task with no list is kept, the listing being already scoped). ``people``: the team file's people (person
>     id to ``clickup_user_id``). ``previous_assignee_ids``: the assignee ids read live on the old items of the previous
>     iteration. ``stories`` (keyword, not in the design's argument list): the stories of both iterations, each a dict
>     with ``ref`` and optionally ``url`` (built from the ref when missing). ``team_slug`` (keyword, likewise): the team
>     whose recovery line makes a task an unmapped match; None means a recovery line of any team does.
> 
>     A task is hand-made when its id is in ``mapped_ids`` or ``imports`` nowhere and it carries no recovery line of this
>     team; a task that carries one is an unmapped match and is returned apart. A hand-made task is ``related`` by
>     ``parent`` (it sits under a mapped id at any depth the listing shows), else by ``link`` (its description or a custom
>     field value links a story), else by ``assignee`` (it is open by ``is_closed`` and an assignee is a person of the team
>     file or one of ``previous_assignee_ids``), else not (None). Only a related task has ``offers``: ``close`` and
>     ``comment``, each with an action id ``h-<nn>`` counted over the whole listing. The description text is never
>     returned, only its SHA-256, and nothing is reduced to a count: ``others`` holds every unrelated task.
>     """
>     mapped = {str(i) for i in mapped_ids or ()} | {str(i) for i in imports or ()}
>     scanned = {str(i) for i in scanned_lists or ()}
>     stories = [s for s in stories or () if isinstance(s, dict)]
>     tasks = [
>         t for t in listing or () if isinstance(t, dict) and t.get("id") is not None
>     ]
>     by_id = {str(t["id"]): t for t in tasks}
>     team = {
>         n
>         for n in (
>             _uid(p.get("clickup_user_id"))
>             for p in (people or {}).values()
>             if isinstance(p, dict)
>         )
>         if n is not None
>     }
>     known = team | {n for n in map(_uid, previous_assignee_ids or ()) if n is not None}
> 
>     rows, matches, number = [], [], 0
>     for task in tasks:
>         tid, in_list = str(task["id"]), _list_id(task)
>         if tid in mapped or (
>             scanned and in_list is not None and in_list not in scanned
>         ):
>             continue
>         if _carries_line(task, team_slug):
>             matches.append(
>                 {
>                     "task_id": tid,
>                     "name": task.get("name"),
>                     "url": task.get("url"),
>                     "list": in_list,
>                 }
>             )
>             continue
>         links = _linked(task, stories)
>         owners = assignee_ids(task)
>         if _under_mapped(task, by_id, mapped):
>             related = "parent"
>         elif links:
>             related = "link"
>         elif not is_closed(task) and any(n in known for n in owners):
>             related = "assignee"
>         else:
>             related = None
>         parent = task.get("parent")
>         row = {
>             "task_id": tid,
>             "name": task.get("name"),
>             "url": task.get("url"),
>             "parent_clickup_id": str(parent) if parent else None,
>             "list": in_list,
>             "status": _status_word(task),
>             "assignee_ids": owners,
>             "creator_id": _creator_id(task),
>             "desc_sha256": hashlib.sha256(
>                 _description(task).encode("utf-8")
>             ).hexdigest(),
>             "issues": links,
>             "related": related,
>         }
>         if related:
>             offers = []
>             for action in HANDMADE_OFFERS:
>                 number += 1
>                 offers.append({"id": f"h-{number:02d}", "action": action})
>             row["offers"] = offers
>         rows.append(row)
>     return {
>         "v": 1,
>         "handmade": rows,
>         # every unrelated hand-made task, one entry each (the line "other tasks in these lists, left alone")
>         "others": [
>             {"task_id": r["task_id"], "name": r["name"], "url": r["url"]}
>             for r in rows
>             if not r["related"]
>         ],
>         "unmapped_matches": matches,
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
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
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## FILE tests/skills/iteration_clickup/test_handmade.py
```
"""Hand-made task detection of ``lib/rollover.py`` (design section 9).

Detection by parent, by link and by assignee, each with a passing case and a negative; the unmapped matches; the ids that
count as mapped (read from real mapping files in a temporary state root); the offers; and that no description text is ever
returned or written. Everything is built here: no ClickUp or GitHub call, and every id, name and url is made up (the rule
of ``idrules.py``). The apply cases ("a hand-made action runs only when its h-<nn> is in the line") are C-3 and not built.
"""

import copy
import hashlib
import json

import pytest

from .loader import DATA, load_lib

rollover = load_lib("rollover")
journal = load_lib("journal")

REPO = "acme-test/app"
OTHER = "acme-test/other"
TEAM = "teamone"
LIST = "list0001"
ELSEWHERE = "list0002"
ALICE, BOB, STRANGER, PREVIOUS, CREATOR = 9000101, 9000102, 9000150, 9000160, 9000170
PEOPLE = {
    "alice": {"clickup_user_id": ALICE, "names": ["Alice Marsh"], "aliases": []},
    "bob": {"clickup_user_id": str(BOB), "names": ["Bob Tolliver"], "aliases": []},
}
STORIES = [
    {"ref": f"{REPO}#12", "url": f"https://github.com/{REPO}/issues/12"},
    {"ref": f"{REPO}#7"},  # no url given: built from the ref
]
SENTINEL = "SENTINEL-text-that-must-never-leave-the-task"


def task(tid, name=None, **fields):
    found = {
        "id": tid,
        "name": name or f"name of {tid}",
        "url": f"https://app.clickup.com/t/{tid}",
        "list": {"id": LIST},
        "status": {"status": "to do", "type": "open"},
        "assignees": [],
        "creator": {"id": CREATOR},
    }
    found.update(fields)
    return found


def run(listing, mapped=(), imports=(), people=PEOPLE, previous=(), **extra):
    return rollover.handmade(
        listing, mapped, imports, [LIST], people, previous, STORIES, **extra
    )


def ids(rows):
    return [r["task_id"] for r in rows]


def row_of(result, tid):
    return next(r for r in result["handmade"] if r["task_id"] == tid)


# ---------------------------------------------------------------- by parent
def test_a_task_under_a_mapped_parent_is_related_by_parent_at_any_depth():
    listing = [
        task("task0010", parent="parent0001"),
        task(
            "task0011", parent="task0010"
        ),  # a grandchild: its parent is hand-made, the grandparent mapped
        task("task0012", parent="task0011"),
    ]
    result = run(listing, mapped=["parent0001"])
    assert [row_of(result, t)["related"] for t in ids(result["handmade"])] == [
        "parent"
    ] * 3


def test_a_task_under_an_unmapped_parent_is_not_related_by_parent():
    listing = [task("task0010", parent="task0011"), task("task0011", parent="task0012")]
    result = run(listing, mapped=["parent0001"])
    assert [r["related"] for r in result["handmade"]] == [None, None]
    assert ids(result["others"]) == ["task0010", "task0011"]


def test_a_parent_loop_in_the_listing_ends():
    listing = [task("task0010", parent="task0011"), task("task0011", parent="task0010")]
    assert [r["related"] for r in run(listing)["handmade"]] == [None, None]


# ---------------------------------------------------------------- by link
def test_a_description_that_links_a_story_relates_the_task_by_link():
    text = f"see https://github.com/{REPO}/issues/12 for the work"
    result = run([task("task0010", description=text)])
    assert row_of(result, "task0010")["related"] == "link"
    assert row_of(result, "task0010")["issues"] == [f"{REPO}#12"]


def test_the_markdown_description_a_custom_field_a_trailing_slash_and_the_case_are_read():
    listing = [
        task(
            "task0010", markdown_description=f"x HTTPS://GITHUB.COM/{REPO}/ISSUES/12/"
        ),
        task(
            "task0011",
            custom_fields=[
                {"name": "x", "value": f"https://github.com/{REPO}/issues/7"},
                {"name": "y", "value": None},
                "not a field",
            ],
        ),
    ]
    result = run(listing)
    assert row_of(result, "task0010")["issues"] == [f"{REPO}#12"]
    assert row_of(result, "task0011")["issues"] == [f"{REPO}#7"]  # a story with no url


def test_a_task_that_links_two_stories_names_both_once_in_story_order():
    text = f"https://github.com/{REPO}/issues/7 and https://github.com/{REPO}/issues/12 and again .../issues/12"
    text += f" https://github.com/{REPO}/issues/12"
    assert row_of(run([task("task0010", description=text)]), "task0010")["issues"] == [
        f"{REPO}#12",
        f"{REPO}#7",
    ]


@pytest.mark.parametrize(
    "text",
    [
        f"https://github.com/{REPO}/issues/123",  # the issue url followed by a digit
        f"https://github.com/{REPO}/issues/120",
        f"https://github.com/{OTHER}/issues/12",  # another repository
        f"https://github.com/{REPO}/pull/12",
        f"{REPO}#12 and issue 12",  # no url at all
        "",
    ],
)
def test_a_text_that_does_not_link_a_story_gives_no_link(text):
    found = row_of(run([task("task0010", description=text)]), "task0010")
    assert (found["related"], found["issues"]) == (None, [])


def test_the_task_name_is_not_read_for_a_link():
    name = f"look at https://github.com/{REPO}/issues/12 and #12"
    assert row_of(run([task("task0010", name)]), "task0010")["related"] is None


# ---------------------------------------------------------------- by assignee
def test_an_open_task_assigned_to_a_person_of_the_team_file_is_related_by_assignee():
    listing = [
        task("task0010", assignees=[{"id": ALICE}]),
        task("task0011", assignees=[BOB]),  # a plain id; the team file holds it as text
        task("task0012", assignees=[{"id": str(STRANGER)}, {"id": ALICE}]),
    ]
    assert [r["related"] for r in run(listing)["handmade"]] == ["assignee"] * 3


def test_an_assignee_read_live_on_an_old_item_of_the_previous_iteration_counts():
    listing = [task("task0010", assignees=[{"id": PREVIOUS}])]
    assert row_of(run(listing), "task0010")["related"] is None
    assert (
        row_of(run(listing, previous=[PREVIOUS]), "task0010")["related"] == "assignee"
    )


def test_a_stranger_gives_no_assignee_relation():
    listing = [task("task0010", assignees=[{"id": STRANGER}]), task("task0011")]
    assert [r["related"] for r in run(listing)["handmade"]] == [None, None]


@pytest.mark.parametrize(
    "fields",
    [
        {"status": {"status": "complete", "type": "closed"}},
        {
            "status": {"status": "shipped", "type": "done"}
        },  # the word differs, the type decides
        {"date_closed": "1700000000000"},
    ],
)
def test_a_closed_task_is_not_related_by_assignee(fields):
    listing = [task("task0010", assignees=[{"id": ALICE}], **fields)]
    assert row_of(run(listing), "task0010")["related"] is None


def test_the_reasons_are_tried_in_the_order_parent_link_assignee():
    assert rollover.RELATED_BY == ("parent", "link", "assignee")
    text = f"https://github.com/{REPO}/issues/12"
    both = task(
        "task0010", parent="parent0001", description=text, assignees=[{"id": ALICE}]
    )
    linked = task("task0011", description=text, assignees=[{"id": ALICE}])
    result = run([both, linked], mapped=["parent0001"])
    assert [r["related"] for r in result["handmade"]] == ["parent", "link"]


def test_a_closed_task_under_a_mapped_parent_is_still_related_by_parent():
    closed = task(
        "task0010", parent="parent0001", status={"status": "x", "type": "closed"}
    )
    assert (
        row_of(run([closed], mapped=["parent0001"]), "task0010")["related"] == "parent"
    )


# ---------------------------------------------------------------- never in changes.json
def test_a_hand_made_task_is_never_in_the_data_that_becomes_changes_json(tmp_path):
    vocabulary = json.loads((DATA / "vocabulary.json").read_text(encoding="utf-8"))
    parent = {
        "item_key": ["feature", "web"],
        "kind": "feature",
        "clickup_id": "parent0001",
        "name": "feature",
        "url": "https://app.clickup.com/t/parent0001",
        "issues": [],
    }
    made_by_hand = task("task0010", parent="parent0001", assignees=[{"id": ALICE}])
    listing = [made_by_hand]
    assert (
        row_of(run(listing, mapped=["parent0001"]), "task0010")["related"] == "parent"
    )
    review = rollover.review(
        {"stories": [], "warnings": [], "items": [parent]},
        {"tasks": [], "stories": []},
        {},
        {
            "tasks": {"parent0001": {"id": "parent0001", "status": {"type": "open"}}},
            "subtasks": {
                "parent0001": [made_by_hand]
            },  # the open hand-made subtask blocks the parent
            "people": PEOPLE,
            "iteration_key": "iter-b",
        },
        [],
        vocabulary,
    )
    assert review["items"][0]["action"] == "leave"
    changes = [  # the shape changes.json takes: one row per item the review acts on
        {"task_id": r["clickup_id"], "action": r["action"]}
        for r in review["items"]
        if r["action"] in ("close", "comment", "reassign")
    ]
    assert "task0010" not in json.dumps(changes) + json.dumps(review)
    # and the hand-made result holds no key of a changes file
    assert set(run(listing)) == {"v", "handmade", "others", "unmapped_matches"}


# ---------------------------------------------------------------- every unmapped task is listed
def test_every_unmapped_task_is_listed_and_none_is_only_counted():
    listing = [task(f"task{n:04d}", f"plain task {n}") for n in range(1, 8)]
    listing.append(task("task0050", parent="parent0001"))
    result = run(listing, mapped=["parent0001"])
    assert ids(result["handmade"]) == [f"task{n:04d}" for n in range(1, 8)] + [
        "task0050"
    ]
    assert ids(result["others"]) == [f"task{n:04d}" for n in range(1, 8)]
    assert result["others"][0] == {
        "task_id": "task0001",
        "name": "plain task 1",
        "url": "https://app.clickup.com/t/task0001",
    }
    assert "offers" not in row_of(result, "task0003")
    assert len(result["others"]) == 7  # a list of entries, not a count


def test_a_task_outside_the_scanned_lists_is_in_no_list_of_the_result():
    listing = [
        task("task0010"),
        task("task0011", list={"id": ELSEWHERE}),
        task("task0012", list=LIST),
    ]
    result = run(listing)
    assert ids(result["handmade"]) == ["task0010", "task0012"]
    assert ids(result["others"]) == ["task0010", "task0012"]
    assert run([task("task0013", list=None)])["handmade"][0]["list"] is None


def test_a_listing_entry_with_no_id_is_skipped_and_the_input_is_not_changed():
    listing = [{"name": "no id"}, "not a task", task("task0010")]
    before = copy.deepcopy(listing)
    assert ids(run(listing)["handmade"]) == ["task0010"]
    assert listing == before


# ---------------------------------------------------------------- an unmapped match is not hand-made
def line_for(slug=TEAM, key="teamone-iteration-4"):
    return journal.recovery_line(slug, key, "task", "web", "alice")


def test_a_task_that_carries_this_teams_recovery_line_is_an_unmapped_match_not_hand_made():
    mine = task("task0010", description=f"text\n{line_for()}\nmore")
    result = run([mine, task("task0011")], team_slug=TEAM)
    assert ids(result["handmade"]) == ["task0011"]
    assert ids(result["others"]) == ["task0011"]
    assert result["unmapped_matches"] == [
        {
            "task_id": "task0010",
            "name": "name of task0010",
            "url": "https://app.clickup.com/t/task0010",
            "list": LIST,
        }
    ]


def test_the_recovery_line_is_read_from_the_markdown_description_and_from_the_recovery_line_field():
    by_markdown = task("task0010", markdown_description=line_for())
    by_field = task("task0011", recovery_line=line_for())
    result = run([by_markdown, by_field], team_slug=TEAM)
    assert result["handmade"] == [] and ids(result["unmapped_matches"]) == [
        "task0010",
        "task0011",
    ]


def test_another_teams_line_or_a_broken_line_leaves_the_task_hand_made():
    listing = [
        task("task0010", description=line_for("otheream")),
        task(
            "task0011",
            description='Sync reference: ["teamone", "k", "task", "web", null]',
        ),  # a task needs a person
        task("task0012", description="Sync reference: [not json"),
        task(
            "task0013",
            description="talks about a Sync reference: in the middle of a line",
        ),
    ]
    result = run(listing, team_slug=TEAM)
    assert ids(result["handmade"]) == ["task0010", "task0011", "task0012", "task0013"]
    assert result["unmapped_matches"] == []


def test_without_a_team_slug_a_recovery_line_of_any_team_is_a_match():
    result = run([task("task0010", description=line_for("otheream"))])
    assert result["handmade"] == [] and ids(result["unmapped_matches"]) == ["task0010"]


def test_the_copy_of_the_recovery_rule_agrees_with_the_journals():
    assert rollover.RECOVERY_PREFIX == journal.RECOVERY_PREFIX
    assert rollover.LINE_KINDS == journal.LINE_KINDS
    texts = [
        journal.recovery_line(TEAM, "k", "feature", "web", None),
        journal.recovery_line(TEAM, "k", "task", "web", "alice"),
        journal.recovery_line(TEAM, "k", "probe", "p", None),
        journal.RECOVERY_PREFIX + '["teamone", "k", "task", "web", null]',
        journal.RECOVERY_PREFIX + '["teamone", "k", "feature", "web", "alice"]',
        journal.RECOVERY_PREFIX + '["teamone", "k", "other", "web", null]',
        journal.RECOVERY_PREFIX + '["teamone", "k", "task"]',
        "no line here",
    ]
    for text in texts:
        parsed = journal.parse_recovery_line(text)
        found = rollover._carries_line(task("task0010", description=text), TEAM)
        assert found == (parsed is not None and parsed[0] == TEAM), text


# ---------------------------------------------------------------- mapped in any iteration is not hand-made
def write_mapping(root, key, items):
    folder = root / key
    folder.mkdir(parents=True)
    (folder / "mapping.json").write_text(
        json.dumps({"schema": journal.SCHEMA, "items": items}), encoding="utf-8"
    )


def test_a_task_mapped_in_any_iteration_a_duplicate_or_an_import_is_not_hand_made(
    tmp_path,
):
    root = tmp_path / "state"
    root.mkdir()
    write_mapping(
        root,
        "teamone-iteration-3",  # an iteration the run does not read
        [
            {"clickup_id": "task0020", "duplicates": [{"clickup_id": "task0021"}]},
            {"clickup_id": "task0022", "duplicates": []},
        ],
    )
    write_mapping(root, "teamone-iteration-4", [{"clickup_id": "task0023"}])
    mapped = journal._mapped_ids(root, {})
    assert {"task0020", "task0021", "task0022", "task0023"} <= mapped
    listing = [task(f"task{n:04d}") for n in (20, 21, 22, 23, 24, 25)]
    result = run(listing, mapped=mapped, imports=["task0024"])
    assert ids(result["handmade"]) == ["task0025"]
    assert result["unmapped_matches"] == []
    # without the other iteration's mapping the same tasks would be hand-made (the check is the state root's)
    assert ids(run(listing, mapped=["task0023"])["handmade"]) == [
        f"task{n:04d}" for n in (20, 21, 22, 24, 25)
    ]


def test_a_mapped_task_is_not_an_unmapped_match_either():
    mine = task("task0010", description=line_for())
    assert run([mine], mapped=["task0010"], team_slug=TEAM)["unmapped_matches"] == []


def test_a_numeric_id_and_a_text_id_are_the_same_id():
    assert run([task(9000555)], mapped=["9000555"])["handmade"] == []
    assert run([task("9000556")], imports=[9000556])["handmade"] == []


# ---------------------------------------------------------------- the offers
def test_offers_hold_only_close_and_comment_with_ids_counted_over_the_whole_listing():
    text = f"https://github.com/{REPO}/issues/12"
    listing = [
        task("task0010", parent="parent0001"),
        task("task0011"),  # not related: no offers, and no id taken
        task("task0012", description=text),
        task("task0013", assignees=[{"id": BOB}]),
    ]
    result = run(listing, mapped=["parent0001"])
    assert [r.get("offers") for r in result["handmade"]] == [
        [{"id": "h-01", "action": "close"}, {"id": "h-02", "action": "comment"}],
        None,
        [{"id": "h-03", "action": "close"}, {"id": "h-04", "action": "comment"}],
        [{"id": "h-05", "action": "close"}, {"id": "h-06", "action": "comment"}],
    ]
    assert rollover.HANDMADE_OFFERS == ("close", "comment")
    given = [o["action"] for r in result["handmade"] for o in r.get("offers", [])]
    assert set(given) == {"close", "comment"}
    for word in ("reassign", "rename", "move", "delete", "edit", "tag"):
        assert word not in json.dumps(result)


def test_the_action_ids_stay_unique_past_nine_tasks():
    listing = [task(f"task{n:04d}", parent="parent0001") for n in range(1, 13)]
    offered = [
        o["id"]
        for r in run(listing, mapped=["parent0001"])["handmade"]
        for o in r["offers"]
    ]
    assert offered[:3] == ["h-01", "h-02", "h-03"] and offered[-1] == "h-24"
    assert len(set(offered)) == 24


# ---------------------------------------------------------------- what a row holds
def test_a_row_holds_exactly_the_named_fields():
    listing = [
        task(
            "task0010",
            parent="parent0001",
            description="plain text",
            assignees=[{"id": ALICE}, {"id": str(BOB)}, {"id": ALICE}],
            status={"status": "in progress", "type": "custom"},
            creator={"id": str(CREATOR)},
        )
    ]
    found = row_of(run(listing, mapped=["parent0001"]), "task0010")
    assert set(found) == {
        "task_id", "name", "url", "parent_clickup_id", "list", "status", "assignee_ids",
        "creator_id", "desc_sha256", "issues", "related", "offers",
    }  # fmt: skip
    assert found["parent_clickup_id"] == "parent0001" and found["list"] == LIST
    assert found["status"] == "in progress"
    assert found["assignee_ids"] == [ALICE, BOB] and found["creator_id"] == CREATOR
    assert found["desc_sha256"] == hashlib.sha256(b"plain text").hexdigest()
    assert (
        row_of(run([task("task0011", status="open", creator=None)]), "task0011")[
            "creator_id"
        ]
        is None
    )
    assert (
        row_of(run([task("task0012")]), "task0012")["desc_sha256"]
        == hashlib.sha256(b"").hexdigest()
    )


# ---------------------------------------------------------------- the description never leaves the task
def test_the_description_text_appears_in_no_returned_value_and_no_file_written(
    tmp_path,
):
    link = f"https://github.com/{REPO}/issues/12"
    listing = [
        task("task0010", description=f"{SENTINEL} {link}"),
        task(
            "task0011", markdown_description=f"{SENTINEL}-markdown", parent="parent0001"
        ),
        task("task0012", custom_fields=[{"value": f"{SENTINEL}-field {link}"}]),
        task("task0013", description=f"{SENTINEL}-plain", assignees=[{"id": ALICE}]),
        task("task0014", description=f"{SENTINEL}-match\n{line_for()}"),
    ]
    result = run(listing, mapped=["parent0001"], team_slug=TEAM)
    assert [r["related"] for r in result["handmade"]] == [
        "link",
        "parent",
        "link",
        "assignee",
    ]
    text = json.dumps(result)
    assert SENTINEL not in text and "SENTINEL" not in text
    written = tmp_path / "handmade.json"
    written.write_text(json.dumps(result, indent=2), encoding="utf-8")
    assert SENTINEL not in written.read_text(encoding="utf-8")
    assert SENTINEL not in repr(result)
    # only the digest of the text is kept, and it changes with the text
    digests = {r["task_id"]: r["desc_sha256"] for r in result["handmade"]}
    assert (
        digests["task0010"] == hashlib.sha256(f"{SENTINEL} {link}".encode()).hexdigest()
    )
    assert len(set(digests.values())) == 4
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
966c966,967
<     assert imported == {"json"}  # the one call that needs a module: the link token
---
>     # json: the link token; hashlib and re: the hand-made task digest and the GitHub-link rule (task 10)
>     assert imported == {"hashlib", "json", "re"}
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py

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
