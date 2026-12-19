8272798e10dd1446fd36a653ff7d98de3c6330a6
Review one task for spec compliance.

Task brief: 
Depends on: Task 2, Task 6, Task 7

Add the negation line `!src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/` to `.gitignore` (the `build/` rule on line 7 hides `templates/build/`; confirm with `git check-ignore -v` before and after; record the deviation: DESIGN section 16 item 11 said `.gitignore` is untouched, and I-1 and C-0 both needed such a line). Create `SB/templates/build/item-parent.md` and `SB/templates/build/item-subtask.md` exactly as DESIGN section 15 prints them (each line at the margin; `{{NAME}}` markers only; no Status line), extend `SB/scripts/lib/texts.py` (which holds `clean_title` from task 7) with `render(item, block, facts, template) -> dict` (fills the template and returns the whole rendering, its `name` (line 1 after `### `) and its `markdown_description` (line 5 to the end with no final newline)), and write `TD/test_item_templates.py` with golden files under `TD/fixtures/golden/`. The markers and their values are the table of DESIGN 15 ("The parts of a rendering"): `{{ITEM_PREFIX}}`, `{{ITERATION}}` (title with first letter lower case, DV-C7), `{{FEATURE}}`, `{{PERSON}}`, `{{PARENT}}`, `{{ISSUE_COUNT}}` and `{{ISSUES_WORD}}` (`issue` for 1, else `issues`), `{{STATUS}}`, `{{PRIORITY}}` (word from `SB/data/vocabulary.json`), `{{TAGS}}`, `{{DEPARTMENT}}`, `{{DUE}}` (the due date and time in words with the time zone, DESIGN 13.3), `{{WHAT_WHY}}`, `{{ISSUE_LINES}}` (one line per story `- <repository name> #<N>: <cleaned title> - <link>` sorted by repository name then number, repository name without its owner), `{{ACCEPTANCE_LINES}}`, `{{PERSON_COUNTS}}` and `{{SYNC_REFERENCE}}` (from `lib/journal.py` `recovery_line`). `render` refuses a template whose markers are not exactly the set for its kind (one more, one fewer or one misspelt) by raising an error whose reason is `unexpected`. The Sync reference line is its own paragraph just before a task's time line and the last paragraph of a feature item. Where the real Iteration 4 preview layout is needed to settle a fixed wording, read `IRONFLOW/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-4-20261210-preview.md` read only; if it is absent, the text of DESIGN section 15 is the source.

Acceptance criteria:
T11.AC1: `git check-ignore -v SB/templates/build/item-subtask.md` prints nothing after the change and `git status` shows the new templates as untracked, not ignored.
T11.AC2: On scrubbed fixtures a rendered entry equals its template with only the `{{NAME}}` markers replaced, byte for byte against a golden file, for a feature item, a task item with one issue (`GitHub issue (1):`, `(1 issue)`), a task item with many issues (sorted by repository name and number), and a task item that lists an issue closed on GitHub (the finding stays outside the entry and the entry's bytes do not change).
T11.AC3: The `name` and `markdown_description` returned equal line 1 (after `### `) and line 5 onward of the rendering; the Sync reference paragraph position is asserted for both kinds.
T11.AC4: A template copy with an extra part, a missing part (for example the "All instructions" line) or an extra, missing or misspelt marker fails by the golden comparison or by `render`'s refusal.
T11.AC5: Under E0 `uv run pytest TD/test_item_templates.py -q` and pinned ruff pass.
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
Start sha: 8272798e10dd1446fd36a653ff7d98de3c6330a6
Diff against the start snapshot: # diff against the start snapshot 8272798e10dd1446fd36a653ff7d98de3c6330a6 (tracked changes)
diff --git a/.gitignore b/.gitignore
index 40f362b43..ea39fd51e 100644
--- a/.gitignore
+++ b/.gitignore
@@ -16,6 +16,8 @@ lib/
 !src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/
 # and its generated-file templates sit in templates/build (the build/ rule at the top would hide them)
 !src/superclaude/skills/sc-iteration-plan-protocol/templates/build/
+# the iteration ClickUp skill's two item templates sit in templates/build too
+!src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/
 lib64/
 parts/
 sdist/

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
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
1c1
< """The text of the items the skill builds (design sections 5.2 and 15). Standard library only, no I/O.
---
> """The text of the items the skill builds (design sections 5.2 and 15). Standard library and sibling ``lib`` modules.
3,5c3,22
< Only ``clean_title`` exists so far: the story titles of the plan projection are cleaned once, here, so that the
< projection holds the title the item text will show. The two item templates, ``render``, ``check`` and ``worker_step``
< join this module in a later task; nothing else in the skill builds item text.
---
> The only file it reads is ``data/vocabulary.json``, once, when the module is imported.
> 
> ``clean_title`` cleans the story titles of the plan projection once, so that the projection holds the title the item
> text will show. ``render`` fills one of the two item templates (``templates/build/item-parent.md`` for a feature item,
> ``item-subtask.md`` for a person's task item) and returns the whole rendering. Nothing else in the skill builds item
> text. The text check, the stub and ``worker_step`` join this module in a later task.
> 
> The arguments of ``render`` (the design names them and leaves their shapes open):
> 
> * ``item``: ``key`` (``["feature", <feature id>]`` or ``["task", <feature id>, <person id>]``), ``feature`` (the
>   feature's name), ``stories`` (each ``ref`` as ``Owner/Repo#N``, ``title`` already cleaned by the plan projection and
>   ``url``; a task's stories, or all the stories of a feature item); a task item adds ``person`` and ``parent`` (the
>   person's name and the feature item's name), a feature item adds ``person_counts`` (``[name, k]`` pairs in the order of
>   the planning config's people). Any other key (a note that a story is closed on GitHub, for example) is ignored.
> * ``block``: the worker's block: ``what_why`` (its sentences) and, for a task, ``acceptance`` (its lines without the
>   leading ``- ``).
> * ``facts``: ``team_slug``, ``iteration_key``, ``iteration_title``, ``item_prefix``, ``status_open``, ``priority`` (1 to
>   4), ``tags`` (``common`` list, ``feature`` and ``task`` words), ``department`` (the name), and the due date as
>   ``end`` (yyyy-mm-dd), ``due_local_time`` (HH:MM) and ``time_zone``.
> * ``template``: the text of the template file.
7a25,26
> import datetime
> import json
9a29,30
> from lib import journal, state
> 
16a38,73
> # The markers each template kind holds, exactly (design section 15, "The parts of a rendering").
> _SHARED = ("ITERATION", "FEATURE", "STATUS", "PRIORITY", "TAGS", "DEPARTMENT", "DUE")
> _SHARED += ("WHAT_WHY", "ISSUE_COUNT", "ISSUES_WORD", "SYNC_REFERENCE")
> MARKERS = {
>     "task": frozenset(
>         _SHARED + ("PERSON", "PARENT", "ISSUE_LINES", "ACCEPTANCE_LINES")
>     ),
>     "feature": frozenset(_SHARED + ("ITEM_PREFIX", "PERSON_COUNTS")),
> }
> _MARKER = re.compile(r"\{\{([^{}\n]*)\}\}")
> UNEXPECTED = "unexpected"
> MONTHS = (
>     "January",
>     "February",
>     "March",
>     "April",
>     "May",
>     "June",
>     "July",
>     "August",
>     "September",
>     "October",
>     "November",
>     "December",
> )
> with open(state.SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
>     _PRIORITY_WORDS = json.load(_fh)["priority_words"]
> 
> 
> class TextError(ValueError):
>     """``render`` refused its input; ``reason`` is a fixed word (``unexpected`` for a template that does not match)."""
> 
>     def __init__(self, reason, message):
>         super().__init__(message)
>         self.reason = reason
> 
31a89,182
> 
> 
> def _due_words(facts):
>     """``20 December 2026 at 10:00 UTC``: the end date, the local time of day and the zone name as the team file has it."""
>     day = datetime.date.fromisoformat(facts["end"])
>     return f"{day.day} {MONTHS[day.month - 1]} {day.year} at {facts['due_local_time']} {facts['time_zone']}"
> 
> 
> def _story_order(story):
>     """Repository name (no owner), then issue number as a number, then owner so that equal names keep one order."""
>     owner_repo, _, number = story["ref"].rpartition("#")
>     owner, _, repo = owner_repo.partition("/")
>     return (repo, int(number), owner)
> 
> 
> def _issue_line(story):
>     owner_repo, _, number = story["ref"].rpartition("#")
>     repo = owner_repo.partition("/")[2]
>     return f"- {repo} #{number}: {story['title']} - {story['url']}"
> 
> 
> def _values(kind, item, block, facts):
>     key = item["key"]
>     count = len(item["stories"])
>     values = {
>         "ITERATION": facts["iteration_title"][:1].lower()
>         + facts["iteration_title"][1:],
>         "FEATURE": item["feature"],
>         "ISSUE_COUNT": str(count),
>         "ISSUES_WORD": "issue" if count == 1 else "issues",
>         "STATUS": facts["status_open"],
>         "PRIORITY": _PRIORITY_WORDS[str(facts["priority"])]["word"],
>         "TAGS": ", ".join([*facts["tags"]["common"], facts["tags"][kind]]),
>         "DEPARTMENT": facts["department"],
>         "DUE": _due_words(facts),
>         "WHAT_WHY": block["what_why"],
>     }
>     team, iteration_key = facts["team_slug"], facts["iteration_key"]
>     if kind == "task":
>         values["PERSON"] = item["person"]
>         values["PARENT"] = item["parent"]
>         stories = sorted(item["stories"], key=_story_order)
>         values["ISSUE_LINES"] = "\n".join(_issue_line(s) for s in stories)
>         values["ACCEPTANCE_LINES"] = "\n".join(
>             f"- {line}" for line in block["acceptance"]
>         )
>         values["SYNC_REFERENCE"] = journal.recovery_line(
>             team, iteration_key, "task", key[1], key[2]
>         )
>     else:
>         values["ITEM_PREFIX"] = facts["item_prefix"]
>         values["PERSON_COUNTS"] = ", ".join(
>             f"{name} {k}" for name, k in item["person_counts"]
>         )
>         values["SYNC_REFERENCE"] = journal.recovery_line(
>             team, iteration_key, "feature", key[1], None
>         )
>     return values
> 
> 
> def render(item, block, facts, template):
>     """Fill ``template`` for ``item`` and return ``{"text", "name", "markdown_description"}``.
> 
>     ``text`` is the whole rendering; ``name`` is line 1 after ``### ``; ``markdown_description`` is line 5 to the end
>     without its final newline (lines 1 to 3 are the head that the preview prints and ClickUp does not get). A template
>     whose markers are not exactly the set of the item's kind (one more, one fewer, one misspelt, or a stray brace) is
>     refused with a ``TextError`` whose ``reason`` is ``unexpected``; the values are put in by one pass, so a value that
>     holds ``{{NAME}}`` text is never filled again.
>     """
>     kind = item["key"][0]
>     if kind not in MARKERS:
>         raise TextError(UNEXPECTED, f"an item key of kind {kind!r} has no template")
>     found = set(_MARKER.findall(template))
>     stray = "{{" in _MARKER.sub("", template) or "}}" in _MARKER.sub("", template)
>     if found != MARKERS[kind] or stray:
>         extra = sorted(found - MARKERS[kind])
>         missing = sorted(MARKERS[kind] - found)
>         raise TextError(
>             UNEXPECTED,
>             f"the {kind} template markers differ from the set the code fills: extra {extra}, missing {missing}, stray braces {stray}",
>         )
>     values = _values(kind, item, block, facts)
>     text = _MARKER.sub(lambda match: values[match.group(1)], template)
>     head = text.split("\n", 4)
>     if not head[0].startswith("### ") or len(head) < 5:
>         raise TextError(
>             UNEXPECTED,
>             "a rendering starts with a '### ' line and has a description from line 5",
>         )
>     return {
>         "text": text,
>         "name": head[0][len("### ") :],
>         "markdown_description": head[4].removesuffix("\n"),
>     }
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
```
### {{ITEM_PREFIX}} {{ITERATION}}: {{FEATURE}}

No assignee; time is logged on the person tasks below. Status {{STATUS}}, priority {{PRIORITY}}, tags {{TAGS}}, Department {{DEPARTMENT}}, due {{DUE}}.

{{WHAT_WHY}}

{{ISSUE_COUNT}} GitHub {{ISSUES_WORD}} in this feature ({{PERSON_COUNTS}}). Each person has their own task below so time is tracked per person.

Acceptance criteria:
- Every task below is closed
- Anything left over is written on its GitHub issue

{{SYNC_REFERENCE}}
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
```
### {{PERSON}}: {{ITERATION}}, {{FEATURE}} ({{ISSUE_COUNT}} {{ISSUES_WORD}})

Assignee: {{PERSON}}. Parent: {{PARENT}}. Status {{STATUS}}, priority {{PRIORITY}}, tags {{TAGS}}, Department {{DEPARTMENT}}, due {{DUE}}.

{{WHAT_WHY}}

All instructions, results and discussion are on the GitHub issues linked below.

GitHub {{ISSUES_WORD}} ({{ISSUE_COUNT}}):
{{ISSUE_LINES}}

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
{{ACCEPTANCE_LINES}}

{{SYNC_REFERENCE}}

- Time for this work is logged on this task
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## FILE tests/skills/iteration_clickup/fixtures/golden/item-feature.md
```
### Sample iteration 9: Coordinators and watchers

No assignee; time is logged on the person tasks below. Status to do, priority high, tags ai, internal, story, Department AI, due 15 January 2027 at 10:00 UTC.

Our coordinator is the program that picks up approved work. This feature closes the gaps that lose track of it.

3 GitHub issues in this feature (Ada 2, Ben 1). Each person has their own task below so time is tracked per person.

Acceptance criteria:
- Every task below is closed
- Anything left over is written on its GitHub issue

Sync reference: ["sample", "sample-iteration-9", "feature", "coordinators", null]
```
## FILE tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
```
### Cy: iteration 9, Coordinators and watchers (2 issues)

Assignee: Cy. Parent: Sample iteration 9: Coordinators and watchers. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.

Reports are how the team sees what finished. This work keeps the report and the board in step.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (2):
- api #7: Add a status line - https://github.com/sample-org/api/issues/7
- web #2: Page loads twice - https://github.com/sample-org/web/issues/2

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The report lists every closed issue

Sync reference: ["sample", "sample-iteration-9", "task", "coordinators", "cy"]

- Time for this work is logged on this task
```
## FILE tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
```
### Ben: iteration 9, Coordinators and watchers (4 issues)

Assignee: Ben. Parent: Sample iteration 9: Coordinators and watchers. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.

Retries are how a stopped job starts again. This work fixes the delay between tries and the places that give up too early.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issues (4):
- api #7: Add a status line - https://github.com/sample-org/api/issues/7
- api #30: Fix the retry delay, which is too long when the queue is empty... - https://github.com/sample-org/api/issues/30
- web #2: Page loads twice - https://github.com/sample-org/web/issues/2
- web #12: Remove the old banner - https://github.com/other-org/web/issues/12

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The retry delay is the one the notes ask for
- No job gives up before its third try

Sync reference: ["sample", "sample-iteration-9", "task", "coordinators", "ben"]

- Time for this work is logged on this task
```
## FILE tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
```
### Ada: iteration 9, Coordinators and watchers (1 issue)

Assignee: Ada. Parent: Sample iteration 9: Coordinators and watchers. Status to do, priority high, tags ai, internal, subtask, Department AI, due 15 January 2027 at 10:00 UTC.

The status line is the one place a person sees what the coordinator did last. This work makes it show the last run.

All instructions, results and discussion are on the GitHub issues linked below.

GitHub issue (1):
- api #7: Add a status line - https://github.com/sample-org/api/issues/7

Acceptance criteria:
- Each linked issue is finished and closed, or has a short comment saying what is left and why
- The status line shows the last run

Sync reference: ["sample", "sample-iteration-9", "task", "coordinators", "ada"]

- Time for this work is logged on this task
```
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
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## FILE tests/skills/iteration_clickup/test_item_templates.py
```
"""The two item templates and ``render`` of ``lib/texts.py`` (design section 15, "The parts of a rendering").

Golden files hold the exact bytes of four rendered entries; made-up ids, names and urls only. The goldens hold a date
(a calendar year is a four-digit token that the strict id rule refuses), so each is scanned non-strict and again strict
with the due phrase taken out.
"""

import copy
import re

import pytest

from .idrules import string_problems
from .loader import FIXTURES, SKILL, load_lib

texts = load_lib("texts")
journal = load_lib("journal")

GOLDEN = FIXTURES / "golden"
TEMPLATES = SKILL / "templates" / "build"
SUBTASK = (TEMPLATES / "item-subtask.md").read_text(encoding="utf-8")
PARENT = (TEMPLATES / "item-parent.md").read_text(encoding="utf-8")
DUE = "15 January 2027 at 10:00 UTC"
HEAD = "Sample iteration 9: Coordinators and watchers"
SYNC_PREFIX = 'Sync reference: ["sample", "sample-iteration-9", '
TIME_LINE = "- Time for this work is logged on this task"

FACTS = {
    "team_slug": "sample",
    "iteration_key": "sample-iteration-9",
    "iteration_title": "Iteration 9",
    "item_prefix": "Sample",
    "status_open": "to do",
    "priority": 2,
    "tags": {"common": ["ai", "internal"], "feature": "story", "task": "subtask"},
    "department": "AI",
    "end": "2027-01-15",
    "due_local_time": "10:00",
    "time_zone": "UTC",
}


def story(ref, title):
    owner_repo, number = ref.split("#")
    return {
        "ref": ref,
        "title": title,
        "url": f"https://github.com/{owner_repo}/issues/{number}",
    }


API7 = story("sample-org/api#7", "Add a status line")
API30 = story(
    "sample-org/api#30",
    "Fix the retry delay, which is too long when the queue is empty...",
)
WEB2 = story("sample-org/web#2", "Page loads twice")
WEB12 = story("other-org/web#12", "Remove the old banner")


def task(person_id, person, stories):
    return {
        "key": ["task", "coordinators", person_id],
        "feature": "Coordinators and watchers",
        "person": person,
        "parent": HEAD,
        "stories": stories,
    }


FEATURE_ITEM = {
    "key": ["feature", "coordinators"],
    "feature": "Coordinators and watchers",
    "stories": [API7, API30, WEB2],
    "person_counts": [["Ada", 2], ["Ben", 1]],
}
FEATURE_BLOCK = {
    "what_why": "Our coordinator is the program that picks up approved work. This feature closes the gaps that lose track of it."
}
ADA = task("ada", "Ada", [API7])
ADA_BLOCK = {
    "what_why": "The status line is the one place a person sees what the coordinator did last. This work makes it show the last run.",
    "acceptance": ["The status line shows the last run"],
}
BEN = task("ben", "Ben", [WEB12, API30, API7, WEB2])
BEN_BLOCK = {
    "what_why": "Retries are how a stopped job starts again. This work fixes the delay between tries and the places that give up too early.",
    "acceptance": [
        "The retry delay is the one the notes ask for",
        "No job gives up before its third try",
    ],
}
CY_CLOSED = task("cy", "Cy", [dict(API7, github_state="closed"), WEB2])
CY_PLAIN = task("cy", "Cy", [API7, WEB2])
CY_BLOCK = {
    "what_why": "Reports are how the team sees what finished. This work keeps the report and the board in step.",
    "acceptance": ["The report lists every closed issue"],
}

# One case per golden: (golden file, template, item, block, the value each marker takes, written out by hand).
SHARED = {
    "ITERATION": "iteration 9",
    "FEATURE": "Coordinators and watchers",
    "STATUS": "to do",
    "PRIORITY": "high",
    "DEPARTMENT": "AI",
    "DUE": DUE,
}


def values_for(kind, extra):
    tags = "ai, internal, story" if kind == "feature" else "ai, internal, subtask"
    return {**SHARED, "TAGS": tags, **extra}


CASES = {
    "feature": (
        "item-feature.md",
        PARENT,
        FEATURE_ITEM,
        FEATURE_BLOCK,
        values_for(
            "feature",
            {
                "ITEM_PREFIX": "Sample",
                "WHAT_WHY": FEATURE_BLOCK["what_why"],
                "ISSUE_COUNT": "3",
                "ISSUES_WORD": "issues",
                "PERSON_COUNTS": "Ada 2, Ben 1",
                "SYNC_REFERENCE": SYNC_PREFIX + '"feature", "coordinators", null]',
            },
        ),
    ),
    "one": (
        "item-task-one-issue.md",
        SUBTASK,
        ADA,
        ADA_BLOCK,
        values_for(
            "task",
            {
                "PERSON": "Ada",
                "PARENT": HEAD,
                "WHAT_WHY": ADA_BLOCK["what_why"],
                "ISSUE_COUNT": "1",
                "ISSUES_WORD": "issue",
                "ISSUE_LINES": "- api #7: Add a status line - https://github.com/sample-org/api/issues/7",
                "ACCEPTANCE_LINES": "- The status line shows the last run",
                "SYNC_REFERENCE": SYNC_PREFIX + '"task", "coordinators", "ada"]',
            },
        ),
    ),
    "many": (
        "item-task-many-issues.md",
        SUBTASK,
        BEN,
        BEN_BLOCK,
        values_for(
            "task",
            {
                "PERSON": "Ben",
                "PARENT": HEAD,
                "WHAT_WHY": BEN_BLOCK["what_why"],
                "ISSUE_COUNT": "4",
                "ISSUES_WORD": "issues",
                "ISSUE_LINES": "\n".join(
                    [
                        "- api #7: Add a status line - https://github.com/sample-org/api/issues/7",
                        "- api #30: Fix the retry delay, which is too long when the queue is empty... - https://github.com/sample-org/api/issues/30",
                        "- web #2: Page loads twice - https://github.com/sample-org/web/issues/2",
                        "- web #12: Remove the old banner - https://github.com/other-org/web/issues/12",
                    ]
                ),
                "ACCEPTANCE_LINES": "- The retry delay is the one the notes ask for\n- No job gives up before its third try",
                "SYNC_REFERENCE": SYNC_PREFIX + '"task", "coordinators", "ben"]',
            },
        ),
    ),
    "closed": (
        "item-task-closed-issue.md",
        SUBTASK,
        CY_CLOSED,
        CY_BLOCK,
        values_for(
            "task",
            {
                "PERSON": "Cy",
                "PARENT": HEAD,
                "WHAT_WHY": CY_BLOCK["what_why"],
                "ISSUE_COUNT": "2",
                "ISSUES_WORD": "issues",
                "ISSUE_LINES": "\n".join(
                    [
                        "- api #7: Add a status line - https://github.com/sample-org/api/issues/7",
                        "- web #2: Page loads twice - https://github.com/sample-org/web/issues/2",
                    ]
                ),
                "ACCEPTANCE_LINES": "- The report lists every closed issue",
                "SYNC_REFERENCE": SYNC_PREFIX + '"task", "coordinators", "cy"]',
            },
        ),
    ),
}


def fill(template, values):
    """The template with only its ``{{NAME}}`` markers replaced, one pass, by values written out in the test."""
    return re.sub(r"\{\{([^{}\n]*)\}\}", lambda m: values[m.group(1)], template)


def run(case, **override):
    _, template, item, block, _ = CASES[case]
    return texts.render(
        override.get("item", item),
        override.get("block", block),
        override.get("facts", FACTS),
        override.get("template", template),
    )


def render_text(case, **override):
    return run(case, **override)["text"]


# --------------------------------------------------------------------------- the template files
@pytest.mark.parametrize("name", ["item-parent.md", "item-subtask.md"])
def test_the_template_files_are_plain_class_b_text(name):
    text = (TEMPLATES / name).read_text(encoding="utf-8")
    lines = text.split("\n")
    assert lines[0].startswith("### {{") and lines[1] == "" and lines[3] == ""
    assert text.endswith("\n") and not text.endswith("\n\n")
    assert not [line for line in lines if line[:1].isspace()], (
        "every line starts at the margin"
    )
    assert not any(line.startswith("Status") for line in lines), (
        "no Status line in a class B template"
    )
    assert "\u2014" not in text and "\u2013" not in text
    assert not re.search(r"@@|RF_PLACEHOLDER", text)


def test_each_template_holds_exactly_the_markers_its_kind_is_filled_with():
    assert set(re.findall(r"\{\{([^{}]*)\}\}", SUBTASK)) == texts.MARKERS["task"]
    assert set(re.findall(r"\{\{([^{}]*)\}\}", PARENT)) == texts.MARKERS["feature"]


# --------------------------------------------------------------------------- golden bytes
@pytest.mark.parametrize("case", sorted(CASES))
def test_a_rendering_is_its_golden_file_byte_for_byte(case):
    golden = (GOLDEN / CASES[case][0]).read_bytes()
    assert render_text(case).encode("utf-8") == golden


@pytest.mark.parametrize("case", sorted(CASES))
def test_a_rendering_is_its_template_with_only_the_markers_replaced(case):
    _, template, _, _, values = CASES[case]
    assert render_text(case) == fill(template, values)
    assert (GOLDEN / CASES[case][0]).read_text(encoding="utf-8") == fill(
        template, values
    )


def test_one_issue_says_issue_and_many_say_issues():
    one = render_text("one")
    assert one.splitlines()[0].endswith("(1 issue)")
    assert "\nGitHub issue (1):\n" in one and "\nGitHub issues (" not in one
    many = render_text("many")
    assert many.splitlines()[0].endswith("(4 issues)")
    assert "\nGitHub issues (4):\n" in many
    assert "\n3 GitHub issues in this feature (" in render_text("feature")


def test_many_issues_are_sorted_by_repository_name_then_number_and_not_by_owner_or_text():
    lines = [
        x for x in render_text("many").splitlines() if x.startswith("- ") and " #" in x
    ]
    assert [re.match(r"- (\S+) #(\d+):", line).groups() for line in lines] == [
        ("api", "7"),
        ("api", "30"),
        ("web", "2"),
        ("web", "12"),
    ]
    assert "other-org" in lines[3] and "sample-org" in lines[2]
    assert not any(line.startswith("- sample-org") for line in lines), (
        "the repository name has no owner"
    )


def test_an_issue_closed_on_github_leaves_the_entry_bytes_unchanged():
    closed = render_text("closed")
    assert closed == render_text("closed", item=CY_PLAIN)
    assert closed.encode("utf-8") == (GOLDEN / "item-task-closed-issue.md").read_bytes()
    assert "github_state" not in closed


def test_the_goldens_pass_the_id_scan():
    # the calendar year of the due phrase is a four-digit token, so the whole file is scanned non-strict
    # (see deviations.md) and a copy without the phrase is scanned strict
    for path in sorted(GOLDEN.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        assert string_problems(text, strict=False) == []
        assert DUE in text
        assert string_problems(text.replace(DUE, "the due time"), strict=True) == [], (
            path.name
        )


# --------------------------------------------------------------------------- name and description
@pytest.mark.parametrize("case", sorted(CASES))
def test_name_and_description_are_line_one_and_line_five_onward(case):
    result = run(case)
    text = result["text"]
    lines = text.split("\n")
    assert lines[0].startswith("### ") and result["name"] == lines[0][len("### ") :]
    assert lines[1] == "" and lines[3] == ""
    assert result["markdown_description"] == "\n".join(lines[4:]).removesuffix("\n")
    assert not result["markdown_description"].endswith("\n")
    assert text == "\n".join(lines[:4]) + "\n" + result["markdown_description"] + "\n"
    assert lines[4] == CASES[case][3]["what_why"]
    assert set(result) == {"text", "name", "markdown_description"}


def test_the_name_lines_follow_the_two_patterns_of_the_team_file():
    assert run("feature")["name"] == HEAD
    assert run("one")["name"] == "Ada: iteration 9, Coordinators and watchers (1 issue)"
    assert (
        run("many")["name"] == "Ben: iteration 9, Coordinators and watchers (4 issues)"
    )


# --------------------------------------------------------------------------- the Sync reference paragraph
@pytest.mark.parametrize("case", ["one", "many", "closed"])
def test_a_task_sync_reference_is_its_own_paragraph_just_before_the_time_line(case):
    paragraphs = render_text(case).split("\n\n")
    _, _, item, _, _ = CASES[case]
    expected = journal.recovery_line(
        "sample", "sample-iteration-9", "task", "coordinators", item["key"][2]
    )
    assert paragraphs[-2] == expected
    assert paragraphs[-1] == TIME_LINE + "\n"
    assert render_text(case).count("Sync reference: ") == 1
    assert journal.parse_recovery_line(paragraphs[-2]) == [
        "sample",
        "sample-iteration-9",
        "task",
        "coordinators",
        item["key"][2],
    ]


def test_a_feature_sync_reference_is_its_last_paragraph_and_names_no_person():
    paragraphs = render_text("feature").split("\n\n")
    expected = journal.recovery_line(
        "sample", "sample-iteration-9", "feature", "coordinators", None
    )
    assert paragraphs[-1] == expected + "\n"
    assert journal.parse_recovery_line(paragraphs[-1])[4] is None
    assert TIME_LINE not in render_text("feature")


# --------------------------------------------------------------------------- how the markers are filled
def test_markers_take_their_values_from_the_facts():
    facts = dict(
        FACTS,
        priority=4,
        end="2027-03-05",
        due_local_time="04:00",
        time_zone="America/Chicago",
    )
    facts["tags"] = {"common": ["one"], "feature": "story", "task": "subtask"}
    line = render_text("one", facts=facts).split("\n")[2]
    assert line == (
        "Assignee: Ada. Parent: "
        + HEAD
        + ". Status to do, priority low, tags one, subtask, "
        "Department AI, due 5 March 2027 at 04:00 America/Chicago."
    )
    assert (
        render_text("feature", facts=dict(FACTS, priority=2))
        .split("\n")[2]
        .count("priority high")
        == 1
    )


def test_the_iteration_title_is_used_with_its_first_letter_in_lower_case():
    facts = dict(FACTS, iteration_title="Iteration 9")
    assert run("many", facts=facts)["name"].startswith("Ben: iteration 9, ")
    assert run("feature", facts=dict(FACTS, iteration_title="iteration 9"))[
        "name"
    ].endswith("iteration 9: Coordinators and watchers")


def test_a_value_that_looks_like_a_marker_is_never_filled_a_second_time():
    block = dict(ADA_BLOCK, what_why="Keep the {{PERSON}} text as it is.")
    assert "\nKeep the {{PERSON}} text as it is.\n" in render_text("one", block=block)


def test_the_template_is_not_changed_and_the_inputs_are_not_changed():
    before = copy.deepcopy((BEN, BEN_BLOCK, FACTS))
    render_text("many")
    assert (BEN, BEN_BLOCK, FACTS) == before


# --------------------------------------------------------------------------- a template that drifted
def reasons(case, template):
    with pytest.raises(texts.TextError) as raised:
        render_text(case, template=template)
    return raised.value.reason


def test_a_template_with_one_marker_more_is_refused_as_unexpected():
    assert reasons("one", SUBTASK + "\n{{EXTRA}}\n") == "unexpected"
    assert (
        reasons("feature", PARENT.replace("due {{DUE}}", "due {{DUE}} {{PERSON}}"))
        == "unexpected"
    )


def test_a_template_with_one_marker_fewer_is_refused_as_unexpected():
    assert reasons("one", SUBTASK.replace("Parent: {{PARENT}}. ", "")) == "unexpected"
    assert (
        reasons("feature", PARENT.replace(" ({{PERSON_COUNTS}})", "")) == "unexpected"
    )
    assert (
        reasons("one", SUBTASK.replace("{{SYNC_REFERENCE}}", "Sync reference: none"))
        == "unexpected"
    )


def test_a_template_with_a_misspelt_marker_is_refused_as_unexpected():
    assert reasons("one", SUBTASK.replace("{{DUE}}", "{{DEU}}")) == "unexpected"
    assert reasons("one", SUBTASK.replace("{{DUE}}", "{{ DUE }}")) == "unexpected"
    assert reasons("one", SUBTASK.replace("{{DUE}}", "{{due}}")) == "unexpected"
    assert (
        reasons("feature", PARENT.replace("{{ITEM_PREFIX}}", "{{ITEM_PREFIXES}}"))
        == "unexpected"
    )


def test_a_template_with_a_stray_brace_is_refused_as_unexpected():
    assert reasons("one", SUBTASK.replace("{{DUE}}", "{{DUE}")) == "unexpected"
    assert reasons("one", SUBTASK + "tail }}\n") == "unexpected"


def test_a_template_of_the_other_kind_is_refused_as_unexpected():
    assert reasons("one", PARENT) == "unexpected"
    assert reasons("feature", SUBTASK) == "unexpected"


def test_an_item_key_of_an_unknown_kind_is_refused_as_unexpected():
    item = dict(ADA, key=["probe", "coordinators"])
    with pytest.raises(texts.TextError) as raised:
        texts.render(item, ADA_BLOCK, FACTS, SUBTASK)
    assert raised.value.reason == "unexpected"


def test_a_template_that_does_not_start_with_the_name_line_is_refused():
    assert reasons("one", SUBTASK.replace("### ", "## ", 1)) == "unexpected"


@pytest.mark.parametrize(
    "broken",
    [
        # a missing part: the fixed line that points at the issues
        lambda t: t.replace(
            "All instructions, results and discussion are on the GitHub issues linked below.\n\n",
            "",
        ),
        # a missing part: the time line
        lambda t: t.replace("\n\n" + TIME_LINE + "\n", "\n"),
        # an extra part
        lambda t: t.replace(
            "Acceptance criteria:", "Remember to log time.\n\nAcceptance criteria:"
        ),
        # a part that moved: the Sync reference paragraph after the time line
        lambda t: t.replace(
            "{{SYNC_REFERENCE}}\n\n" + TIME_LINE + "\n",
            TIME_LINE + "\n\n{{SYNC_REFERENCE}}\n",
        ),
        # a changed fixed word
        lambda t: t.replace("Acceptance criteria:", "Acceptance criterion:"),
    ],
)
def test_a_template_with_a_part_missing_extra_or_moved_fails_the_golden_comparison(
    broken,
):
    drifted = broken(SUBTASK)
    assert drifted != SUBTASK
    golden = (GOLDEN / "item-task-one-issue.md").read_bytes()
    assert render_text("one", template=drifted).encode("utf-8") != golden
    assert render_text("one").encode("utf-8") == golden


def test_the_feature_template_with_a_part_missing_fails_the_golden_comparison():
    drifted = PARENT.replace(
        "- Anything left over is written on its GitHub issue\n", ""
    )
    golden = (GOLDEN / "item-feature.md").read_bytes()
    assert drifted != PARENT
    assert render_text("feature", template=drifted).encode("utf-8") != golden
    assert render_text("feature").encode("utf-8") == golden


def test_the_skill_text_of_this_module_holds_no_dash_character():
    source = (SKILL / "scripts" / "lib" / "texts.py").read_text(encoding="utf-8")
    assert "\u2014" not in source and "\u2013" not in source
    for path in GOLDEN.glob("*.md"):
        assert "\u2014" not in path.read_text(encoding="utf-8")
        assert "\u2013" not in path.read_text(encoding="utf-8")
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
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
