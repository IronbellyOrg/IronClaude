bcc99f3ef7243be7ae71cf59d0d40aa5d353e56f
Review one task for spec compliance.

Task brief: 
Depends on: Task 2

Create `SB/scripts/lib/rollover.py` and `TD/test_rollover_rules.py` from DESIGN section 8 (evidence ranks, the twelve rules in order, "What each outcome writes", "When a task counts as closed", the action table, the closing order, "Reassigning an old item") and section 14 ("`lib/rollover.py`" row). Public: `review(previous, plan, github, clickup, rulings, vocabulary) -> dict` (rows for every story of the union of both plans and every previous mapping issue, and one row per old item), `outcome(story, evidence) -> (word, rule)` (the first of the 12 rules that fires: a `handled` ruling; a `decided` ruling only for an `unclear` story, a stale one reported as "ruling no longer applies" (DV-B2); an unreadable GitHub answer or a bare number with no repository is `unknown`; a different repository is `handled-elsewhere` moved; state reason `duplicate`; `completed` is `done`; `not_planned` is `cancelled`; closed with no or another reason is `unclear`; open in both plans with the same person is `rolled-over-unchanged`, with another person `rolled-over-reassigned`; only in the new plan `newly-planned`; only in the old plan `dropped`), `item_action(item, outcomes, rulings, live) -> (word, reason)` (`close` when every story has an outcome and none is `unclear` or `unknown` and it is not kept; `leave` otherwise or when kept; `comment` when the item is already closed live and holds no marker of this iteration; `reassign` only on the approver's ruling, only when every open story goes to one new person and the caller passes `reassign_allowed` true (default false, because C-0's write half has not recorded `assignees.rem`), adding the new person's id and removing only the previous person's id, DV-B3; a parent closes last and only when its own subtasks read by id are all closed, whether mapped or hand-made), and `is_closed(task)` (status type `closed` or `done`, or `date_closed` set, whichever listing returned the task, DV-R5). The previous person is found by ClickUp user id (rank 4), never by name alone. The module does no I/O and imports only the standard library. It returns structured per-story line data (outcome word, repository, number, link token) that the preview verb renders.

Acceptance criteria:
T9.AC1: `TD/test_rollover_rules.py` has one case per rule 1 to 12 and one per item action; every story of the union gets exactly one outcome or one unresolved state; a planned story that GitHub shows closed is `done` and its old item closes; a story closed with no reason is `unclear` and its old item is `leave` until a `decided` ruling; an old item with two assignees is matched by ClickUp user id; an old item already closed by hand gets `already-correct` and no status write; an item whose status type is `done`, or with a `date_closed`, reads closed although its status word differs; a parent closes only when its subtasks read by id are all closed; `keep` leaves the named item; a `reassign` of an item whose assignees are the previous person and one more gives `add` of the new id and `rem` of the previous id only.
T9.AC2: A static test shows the module has no import beyond the standard library and no file or network call.
T9.AC3: Under E0 `uv run pytest TD/test_rollover_rules.py -q` and pinned ruff pass.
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
Start sha: bcc99f3ef7243be7ae71cf59d0d40aa5d353e56f
Diff against the start snapshot: # diff against the start snapshot bcc99f3ef7243be7ae71cf59d0d40aa5d353e56f (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
```
"""The rollover review (design section 8). Pure: no file, no network, standard library only.

``review`` takes the previous iteration's projection, the new plan's projection, what GitHub and ClickUp said, the
approver's rulings and the closed word lists, and returns one row per story of the union of both plans and one row per
old ClickUp item. No model and no score judge anything: each story carries the one rule (1 to 12) that fired, and a story
the rules cannot decide is ``unclear`` or ``unknown``, never guessed, and its old item is left.

Shapes of the arguments (the design leaves them open; each is a documented choice):

* ``previous``: what ``lib/inputs.py previous_projection`` returns (``stories``, ``warnings``), plus ``items``, the
  ``items`` of the previous iteration's ``mapping.json``.
* ``plan``: what ``plan_projection`` returns (``tasks`` with ``feature``, ``person`` and ``stories``; ``stories``).
* ``github``: ``{"Owner/Repo#N": {"state", "state_reason", "repository"}}``; a story with no entry, or a value that is
  not a dict, is a read that failed.
* ``clickup``: ``{"tasks": {id: live task | "not_found" | "inaccessible"}, "subtasks": {parent id: [live tasks read by
  id]}, "comments": {id: [comment text]}, "people": {person id: {"clickup_user_id", "names", "aliases"}},
  "iteration_key": the run's iteration key}``. The people come from the team file.
* ``rulings``: the rows of ``rulings.tsv`` (``kind``, ``key``, ``value``, ``by``, ``n``). A row of kind ``keep`` (key: a
  ClickUp id) may also be given in memory, because ``keep`` is a word of the approved line and not a ruling of the file.
"""

import json

PARENT_KINDS = ("feature", "legacy-parent")
CLOSED_TYPES = ("closed", "done")
CLOSED_WORDS = (
    "done",
    "cancelled",
    "handled-elsewhere",
)  # a story that is no longer open work
ROLLED = ("rolled-over-unchanged", "rolled-over-reassigned")
KNOWN_REASONS = ("completed", "not_planned", "duplicate")
STALE = "ruling no longer applies"
ALREADY_CORRECT = "already-correct"
# the action words item_action may give; close-duplicate rows come from the duplicate scan, not from story outcomes
ACTIONS = ("close", "comment", "reassign", "leave")


# ---------------------------------------------------------------- small readers
def _uid(value):
    """A ClickUp user id as an int, or None."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.strip().isdigit():
        return int(value.strip())
    return None


def _norm(text):
    return str(text).strip().casefold()


def assignee_ids(task):
    """The ClickUp user ids of a live task's assignees (dicts with ``id``, or plain ids), without repeats."""
    found = []
    entries = task.get("assignees") if isinstance(task, dict) else None
    for entry in entries or []:
        number = _uid(entry.get("id") if isinstance(entry, dict) else entry)
        if number is not None and number not in found:
            found.append(number)
    return found


def _date_set(value):
    return value not in (None, "", 0, "0", False)


def is_closed(task):
    """A task is closed when its status type is ``closed`` or ``done``, or its ``date_closed`` is set (DV-R5).

    The status word never decides (the team file's closed word is only what this skill writes), and neither does the
    listing the task came in.
    """
    if not isinstance(task, dict):
        return False
    status = task.get("status")
    kind = status.get("type") if isinstance(status, dict) else None
    if isinstance(kind, str) and kind.strip().lower() in CLOSED_TYPES:
        return True
    return _date_set(task.get("date_closed"))


def _number(ref):
    try:
        return int(str(ref).rsplit("#", 1)[1])
    except (IndexError, ValueError):
        return None


def _latest(rulings, kind, key):
    """The latest ruling row of this kind for this key (the highest ``n``; the later row on a tie)."""
    found = None
    for row in rulings or ():
        if isinstance(row, dict) and row.get("kind") == kind and row.get("key") == key:
            number = row.get("n") if isinstance(row.get("n"), int) else 0
            if found is None or number >= found[0]:
                found = (number, row)
    return found[1] if found else None


def _handled(row, how_words):
    """``(how, destination)`` of a ``handled`` ruling, or None when its value is not ``<how> [<Owner/Repo#M>]``."""
    parts = str((row or {}).get("value") or "").split()
    if not parts or len(parts) > 2 or parts[0] not in how_words:
        return None
    return parts[0], (parts[1] if len(parts) == 2 else None)


def _words(vocabulary):
    def pick(name):
        found = (vocabulary or {}).get(name)
        if not isinstance(found, list) or not found:
            raise ValueError(f"the vocabulary has no list {name}")
        return tuple(found)

    return {
        "outcomes": pick("story_outcomes"),
        "unresolved": pick("unresolved_states"),
        "how": pick("how_words"),
        "actions": pick("old_item_actions"),
    }


# ---------------------------------------------------------------- the previous person (rank 4)
def _person_for_owner(owner, people):
    """The one person whose id, names or aliases hold the handoff's ``owner`` text, else None."""
    wanted = _norm(owner)
    hits = []
    for pid, person in sorted(people.items()):
        names = {_norm(pid)}
        for field in ("names", "aliases"):
            names |= {_norm(n) for n in (person.get(field) or [])}
        if wanted in names:
            hits.append(pid)
    return hits[0] if len(hits) == 1 else None


def previous_person(item, task, owners, people):
    """Who held an old item, found by ClickUp user id and never by name alone (design 8, rank 4).

    The planning person whose ``clickup_user_id`` equals an assignee id of the live item. With two such people the one
    that matches the handoff's ``owner`` through names and aliases; with none, the mapping's ``person_id`` when the item
    was not read or has no assignee, and last the handoff's ``owner`` text. Returns ``person_id`` (None when nobody is
    found), ``clickup_user_id``, ``by`` (``user-id``, ``user-id+owner``, ``ambiguous``, ``mapping``, ``owner``,
    ``owner-text`` or None), ``owner`` and ``owner_person_id`` (who the owner text names), both kept when they differ.
    """
    ids = assignee_ids(task)
    owners = [o for o in owners if isinstance(o, str) and o]
    by_id = sorted(
        pid for pid, p in people.items() if _uid(p.get("clickup_user_id")) in ids
    )
    by_owner = next(
        (p for p in (_person_for_owner(o, people) for o in owners) if p), None
    )
    person, by = None, None
    if len(by_id) == 1:
        person, by = by_id[0], "user-id"
    elif len(by_id) > 1:
        tied = [
            p
            for p in by_id
            if any(_person_for_owner(o, {p: people[p]}) for o in owners)
        ]
        person, by = (
            (tied[0], "user-id+owner") if len(tied) == 1 else (None, "ambiguous")
        )
    elif not ids and (item or {}).get("person_id") in people:
        person, by = item["person_id"], "mapping"
    elif by_owner:
        person, by = by_owner, "owner"
    elif owners:
        by = "owner-text"
    number = _uid(people[person].get("clickup_user_id")) if person else None
    return {
        "person_id": person,
        "clickup_user_id": number,
        "by": by,
        "owner": owners[0] if owners else None,
        "owner_person_id": by_owner,
    }


# ---------------------------------------------------------------- the twelve rules
def outcome(story, evidence):
    """The first of the twelve rules that fires for a story: ``(outcome or unresolved word, rule number)``.

    ``story``: ``ref`` (``Owner/Repo#N``, None for a bare number with no repository), ``in_previous``, ``in_plan``,
    ``plan_person`` and ``previous_person`` (person ids or None). ``evidence``: ``handled`` (``{"how", ...}`` of a valid
    ``handled`` ruling or None), ``decided`` (``done``, ``cancelled`` or None) and ``github`` (the issue's ``state``,
    ``state_reason`` and ``repository``, or None when the read failed).
    """
    if evidence.get("handled"):
        return "handled-elsewhere", 1
    github = evidence.get("github")
    github = github if isinstance(github, dict) else None
    state = github.get("state") if github else None
    reason = github.get("state_reason") if github else None
    closed = state == "closed"
    if evidence.get("decided") and closed and reason not in KNOWN_REASONS:
        return evidence["decided"], 2
    ref = story.get("ref")
    if not ref or state not in ("open", "closed"):
        return "unknown", 3
    returned = github.get("repository")
    if isinstance(returned, str) and _norm(returned) != _norm(ref.rsplit("#", 1)[0]):
        return "handled-elsewhere", 4
    if closed:
        if reason == "duplicate":
            return "handled-elsewhere", 5
        if reason == "completed":
            return "done", 6
        if reason == "not_planned":
            return "cancelled", 7
        return "unclear", 8
    before, after = story.get("in_previous"), story.get("in_plan")
    if before and after:
        same = story.get("plan_person") is not None and story.get(
            "plan_person"
        ) == story.get("previous_person")
        return ("rolled-over-unchanged", 9) if same else ("rolled-over-reassigned", 10)
    if after:
        return "newly-planned", 11
    if before:
        return "dropped", 12
    return "unknown", 3


# ---------------------------------------------------------------- the action of one old item
def _item_stories(item, outcomes):
    return [k for k in (item.get("issues") or []) if k in outcomes]


def _marker_found(live, item):
    key, comments = live.get("iteration_key"), live.get("comments")
    if not key or not isinstance(comments, list):
        return False
    wanted = [
        f"Sync record: {key} {kind} {item.get('clickup_id')}"
        for kind in ("close", "comment")
    ]
    return any(isinstance(c, str) and w in c for c in comments for w in wanted)


def reassign_change(item, outcomes, live):
    """``(change, reason)``: ``change`` is ``{"person", "add", "rem"}`` or None with the reason it is refused.

    Allowed only when every open story of the item rolled over to one and the same new person, the previous person is
    found by ClickUp user id among its live assignees and the new person's ClickUp id is known. It adds the new person's
    id and removes only the previous person's id (DV-B3); any other assignee stays.
    """
    rows = [outcomes[k] for k in _item_stories(item, outcomes)]
    open_rows = [r for r in rows if r["word"] not in CLOSED_WORDS]
    if not open_rows or any(r["word"] != "rolled-over-reassigned" for r in open_rows):
        return None, "its open stories do not all roll over to a new person"
    persons = {r.get("plan_person") for r in open_rows}
    if len(persons) != 1 or None in persons:
        return None, "its open stories go to more than one person"
    people = live.get("people") or {}
    new = persons.pop()
    new_id = _uid((people.get(new) or {}).get("clickup_user_id"))
    owners = [r.get("owner") for r in rows]
    prev = previous_person(item, live.get("task"), owners, people)
    if new_id is None:
        return None, "the new person's ClickUp user id is not known"
    if (
        prev["by"] not in ("user-id", "user-id+owner")
        or prev["clickup_user_id"] is None
    ):
        return None, "the previous person is not found by ClickUp user id"
    return {"person": new, "add": [new_id], "rem": [prev["clickup_user_id"]]}, None


def _closed_live(item, live):
    if _marker_found(live, item):
        return (
            ALREADY_CORRECT,
            "already closed live and the comment of this iteration is there",
        )
    return "comment", "already closed live: the comment only, no status write"


def _parent_action(item, live):
    if is_closed(live["task"]):
        return _closed_live(item, live)
    subtasks = live.get("subtasks")
    if not isinstance(subtasks, list) or not subtasks:
        return "leave", "its subtasks were not read by id"
    closing = live.get("closing") or ()
    open_ones = [
        s
        for s in subtasks
        if not is_closed(s)
        and (s.get("id") if isinstance(s, dict) else None) not in closing
    ]
    if open_ones:
        return (
            "leave",
            f"{len(open_ones)} of its {len(subtasks)} subtasks are still open",
        )
    return "close", "its subtasks all read closed, so it closes last"


def item_action(item, outcomes, rulings, live, reassign_allowed=False):
    """``(action word, reason)`` of one old item, from its stories' outcomes (design 8, the action table).

    ``outcomes`` maps a story key to its review row (``word``, ``plan_person``, ``owner``). ``live`` holds ``task`` (the
    live item, or ``not_found``, ``inaccessible`` or None), ``subtasks`` (live tasks read by id, for a parent), ``closing``
    (ids of items this run closes, which count as closed for a parent), ``comments`` and ``iteration_key`` (to find the
    marker), and ``people``. The word is ``close``, ``comment``, ``already-correct`` (a comment of this iteration is
    already there), ``reassign`` or ``leave``. ``reassign`` needs the approver's ruling and ``reassign_allowed`` true.
    """
    task = live.get("task")
    if not isinstance(task, dict):
        return "leave", f"the old item could not be read live ({task or 'no answer'})"
    if _latest(rulings, "keep", item.get("clickup_id")):
        return "leave", "the approver kept it open"
    if item.get("kind") in PARENT_KINDS:
        return _parent_action(item, live)
    keys = _item_stories(item, outcomes)
    if not keys:
        return "leave", "none of its stories is in the previous iteration any more"
    unsettled = [k for k in keys if outcomes[k].get("unresolved")]
    if unsettled:
        return "leave", "not settled: " + ", ".join(unsettled)
    if is_closed(task):
        return _closed_live(item, live)
    if _latest(rulings, "reassign", item.get("clickup_id")):
        if not reassign_allowed:
            return (
                "leave",
                "the reassign ruling is not applied: removing an assignee is not confirmed to work yet",
            )
        change, why = reassign_change(item, outcomes, live)
        if change is None:
            return "leave", f"the reassign ruling is not applied: {why}"
        return "reassign", f"reassign to {change['person']}"
    return "close", "every story has an outcome"


# ---------------------------------------------------------------- the review
def _story_key(row):
    return row.get("ref") or f"bare:{row.get('file') or row.get('number')}"


def _plan_index(plan):
    found = {}
    for task in (plan or {}).get("tasks") or []:
        for ref in task.get("stories") or []:
            found.setdefault(ref, task)
    return found


def _item_row(item, outcomes, rulings, live, reassign_allowed):
    word, reason = item_action(item, outcomes, rulings, live, reassign_allowed)
    closed = is_closed(live.get("task"))
    row = {
        "item_key": item.get("item_key"),
        "clickup_id": item.get("clickup_id"),
        "kind": item.get("kind"),
        "name": item.get("name"),
        "url": item.get("url"),
        "stories": _item_stories(item, outcomes),
        "action": word,
        "reason": reason,
        "already_closed": closed,
        # the status step: nothing to write on an item that is closed already
        "status_write": word == "close",
        "status_step": ALREADY_CORRECT if closed else None,
        "lines": [
            k
            for k in _item_stories(item, outcomes)
            if not outcomes[k].get("unresolved")
        ]
        if word in ("close", "comment", ALREADY_CORRECT)
        else [],
        "reassign": None,
    }
    if word == "reassign":
        row["reassign"], _ = reassign_change(item, outcomes, live)
    return row


def review(
    previous, plan, github, clickup, rulings, vocabulary, reassign_allowed=False
):
    """The whole rollover review: ``stories`` (one row per story of the union), ``items`` (one row per old item).

    The union holds every story of the previous handoff, every issue of every previous mapping item and every story of
    the new plan; each gets exactly one outcome word or one unresolved word and the rule that fired. A story row has
    ``key``, ``ref``, ``repository``, ``number``, ``title``, ``owner``, ``old_item``, ``new_task``, ``link`` (the token
    ``<link of [...]>`` the push makes real, for a rolled-over story), ``word``, ``rule``, ``unresolved``, ``how``,
    ``destination``, ``ruling`` (who decided or handled it), ``note`` and ``github``. Task items come first in ``items``
    and parents last, so a parent sees which children this run closes. Nothing is read from disk and nothing is changed.
    """
    words = _words(vocabulary)
    previous, plan = previous or {}, plan or {}
    github, clickup, rulings = github or {}, clickup or {}, list(rulings or [])
    people = clickup.get("people") or {}
    live_tasks = clickup.get("tasks") or {}
    items = [i for i in previous.get("items") or [] if isinstance(i, dict)]
    item_of = {}
    for item in items:
        for ref in item.get("issues") or []:
            item_of.setdefault(ref, item)
    plan_of = _plan_index(plan)
    titles = {s.get("ref"): s for s in plan.get("stories") or [] if isinstance(s, dict)}

    union, seen = [], {}

    def add(key, ref, number, row):
        if key not in seen:
            seen[key] = {"ref": ref, "number": number, "prev": row}
            union.append(key)

    for row in previous.get("stories") or []:
        add(_story_key(row), row.get("ref"), row.get("number"), row)
    for item in items:
        for ref in item.get("issues") or []:
            add(ref, ref, _number(ref), None)
    for ref in plan_of:
        add(ref, ref, _number(ref), None)

    found = {}  # story key -> the item that holds it
    owners = {}  # old item id -> the handoff owners of its stories
    for key in union:
        base = seen[key]
        item = item_of.get(base["ref"]) if base["ref"] else None
        prev = base["prev"] or {}
        cid = (item or {}).get("clickup_id") or prev.get("clickup_id")
        found[key] = (item, cid)
        owners.setdefault(cid, []).append(prev.get("owner"))
    persons = {}  # old item id (or the story's own key when it has no old item) -> previous person
    for key in union:
        item, cid = found[key]
        who = cid or ("story", key)
        if who not in persons:
            task = live_tasks.get(cid) if cid else None
            owner_list = (
                owners[cid] if cid else [(seen[key]["prev"] or {}).get("owner")]
            )
            persons[who] = previous_person(item, task, owner_list, people)

    rows = {}
    for key in union:
        base, (item, cid) = seen[key], found[key]
        ref, prev = base["ref"], base["prev"] or {}
        task = plan_of.get(ref) if ref else None
        pp = persons[cid or ("story", key)]
        story = {
            "ref": ref,
            "in_previous": base["prev"] is not None or item is not None,
            "in_plan": task is not None,
            "plan_person": task.get("person") if task else None,
            "previous_person": pp["person_id"],
        }
        handled_row = _latest(rulings, "handled", ref) if ref else None
        handled = _handled(handled_row, words["how"])
        decided_row = _latest(rulings, "decided", ref) if ref else None
        decided = (decided_row or {}).get("value")
        decided = decided if decided in ("done", "cancelled") else None
        answer = github.get(ref) if ref else None
        answer = answer if isinstance(answer, dict) else None
        word, rule = outcome(
            story,
            {
                "handled": handled and {"how": handled[0], "destination": handled[1]},
                "decided": decided,
                "github": answer,
            },
        )
        if word not in words["outcomes"] + words["unresolved"]:
            raise ValueError(f"outcome word {word} is not in the vocabulary")
        how = destination = ruling = note = None
        if rule == 1:
            (how, destination), ruling = handled, handled_row
        elif rule == 4:
            how, destination = "moved", f"{answer['repository']}#{base['number']}"
        elif rule == 5:
            how = "duplicate"
        elif rule == 2:
            ruling = decided_row
        if decided_row is not None and rule != 2:
            note = STALE
        link = None
        if word in ROLLED:
            link = (
                "<link of "
                + json.dumps(["task", task["feature"], task["person"]])
                + ">"
            )
        rows[key] = {
            "key": key,
            "ref": ref,
            "repository": ref.rsplit("#", 1)[0] if ref else prev.get("repo"),
            "number": base["number"],
            "title": (titles.get(ref) or {}).get("title") or prev.get("title") or "",
            "owner": prev.get("owner"),
            "old_item": cid,
            "new_task": task.get("id") if task else None,
            "link": link,
            "plan_person": story["plan_person"],
            "previous_person": pp,
            "word": word,
            "rule": rule,
            "unresolved": word in words["unresolved"],
            "how": how,
            "destination": destination,
            "ruling": (
                {
                    "kind": ruling.get("kind"),
                    "by": ruling.get("by"),
                    "n": ruling.get("n"),
                }
                if ruling
                else None
            ),
            "note": note,
            "warning": prev.get("warning"),
            "github": answer,
        }

    subtasks, comments = clickup.get("subtasks") or {}, clickup.get("comments") or {}
    marker_key, closing, done = clickup.get("iteration_key"), set(), {}

    def decide(item):
        cid = item.get("clickup_id")
        live = {
            "task": live_tasks.get(cid),
            "subtasks": subtasks.get(cid),
            "closing": closing,
            "comments": comments.get(cid),
            "iteration_key": marker_key,
            "people": people,
        }
        row = _item_row(item, rows, rulings, live, reassign_allowed)
        if row["action"] not in words["actions"] + (ALREADY_CORRECT,):
            raise ValueError(f"action word {row['action']} is not in the vocabulary")
        if row["action"] == "close":
            closing.add(cid)
        done[id(item)] = row

    ordered = [i for i in items if i.get("kind") not in PARENT_KINDS]
    ordered += [i for i in items if i.get("kind") in PARENT_KINDS]
    for item in ordered:
        decide(item)

    counts = {}
    for row in rows.values():
        counts[row["word"]] = counts.get(row["word"], 0) + 1
    return {
        "v": 1,
        "stories": [rows[k] for k in union],
        "items": [done[id(i)] for i in ordered],
        "counts": counts,
        "unresolved": [k for k in union if rows[k]["unresolved"]],
        # a planned story that GitHub shows closed: the plan is stale for it (part 1 of the preview)
        "closed_planned": [
            {"story": k, "task": rows[k]["new_task"]}
            for k in union
            if rows[k]["new_task"]
            and (rows[k]["github"] or {}).get("state") == "closed"
        ],
        "warnings": list(previous.get("warnings") or []),
    }
```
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
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## FILE tests/skills/iteration_clickup/test_rollover_rules.py
```
"""The pure rollover review of ``lib/rollover.py`` (design section 8).

One case per rule 1 to 12, one per item action, and one per acceptance line of the task. Everything is a dict built here:
no file is read, no request is sent, and the ids, names and logins are made up (the rule of ``idrules.py``).
"""

import ast
import copy
import json
import re
import sys

import pytest

from .loader import DATA, SCRIPTS, load_lib

rollover = load_lib("rollover")
VOCAB = json.loads((DATA / "vocabulary.json").read_text(encoding="utf-8"))

REPO = "acme-test/app"
OTHER = "acme-test/other"
KEY = "iter-b"  # the run's iteration key (it appears in the comment marker)
ALICE, BOB, CARA, CLAIM = 9000101, 9000102, 9000103, 9000199
PEOPLE = {
    "alice": {
        "clickup_user_id": ALICE,
        "names": ["Alice Marsh"],
        "aliases": ["alice-ib"],
    },
    "bob": {"clickup_user_id": BOB, "names": ["Bob Tolliver"], "aliases": []},
    "cara": {"clickup_user_id": CARA, "names": ["Cara Dunmore"], "aliases": []},
}


# ---------------------------------------------------------------- builders
def ref(n, repo=REPO):
    return f"{repo}#{n}"


def prev_row(n, owner="alice", repo=REPO, **extra):
    row = {
        "ref": ref(n, repo) if repo else None,
        "number": n,
        "repo": repo,
        "owner": owner,
        "title": f"story {n}",
        "file": f"{n}.md",
    }
    row.update(extra)
    return row


def old_item(cid, numbers, kind="legacy-task", parent=None, person=None):
    return {
        "item_key": ["legacy", cid],
        "kind": kind,
        "clickup_id": cid,
        "name": f"item {cid}",
        "url": f"https://app.clickup.com/t/{cid}",
        "parent_clickup_id": parent,
        "person_id": person,
        "issues": [ref(n) for n in numbers],
    }


def live(cid, assignees=(), word="to do", kind="open", closed=None):
    return {
        "id": cid,
        "status": {"status": word, "type": kind},
        "date_closed": closed,
        "assignees": [{"id": a} for a in assignees],
    }


def gh(state="open", reason=None, repo=REPO):
    return {"state": state, "state_reason": reason, "repository": repo}


def ruling(kind, key, value="", n=1, by="alice"):
    return {"kind": kind, "key": key, "value": value, "n": n, "by": by}


def make_plan(tasks):
    """``tasks``: ``(task id, feature id, person id, [story numbers])``."""
    plan = {"tasks": [], "stories": []}
    for tid, feature, person, numbers in tasks:
        plan["tasks"].append(
            {
                "id": tid,
                "feature": feature,
                "person": person,
                "stories": [ref(n) for n in numbers],
            }
        )
        plan["stories"] += [
            {"ref": ref(n), "title": f"story {n}", "url": f"https://example.test/{n}"}
            for n in numbers
        ]
    return plan


def world(
    stories=(),
    items=(),
    tasks=(),
    github=None,
    lives=None,
    rulings=(),
    subtasks=None,
    comments=None,
    allow=False,
):
    previous = {"stories": list(stories), "items": list(items), "warnings": []}
    clickup = {
        "tasks": lives or {},
        "subtasks": subtasks or {},
        "comments": comments or {},
        "people": PEOPLE,
        "iteration_key": KEY,
    }
    return rollover.review(
        previous,
        make_plan(tasks),
        github or {},
        clickup,
        list(rulings),
        VOCAB,
        reassign_allowed=allow,
    )


def story_row(result, n, repo=REPO):
    (row,) = [r for r in result["stories"] if r["ref"] == ref(n, repo)]
    return row


def item_row(result, cid):
    (row,) = [r for r in result["items"] if r["clickup_id"] == cid]
    return row


def story(**kw):
    base = {
        "ref": ref(1),
        "in_previous": True,
        "in_plan": True,
        "plan_person": "alice",
        "previous_person": "alice",
    }
    base.update(kw)
    return base


# ---------------------------------------------------------------- when a task counts as closed
@pytest.mark.parametrize(
    "task",
    [
        live("task0001", word="Complete", kind="done"),
        live("task0001", word="Closed", kind="closed"),
        live("task0001", word="to do", kind="open", closed="1790000000000"),
        live("task0001", word="Whatever", kind="custom", closed=1790000000000),
    ],
)
def test_a_status_type_of_done_or_closed_or_a_date_closed_reads_closed(task):
    assert rollover.is_closed(task) is True


@pytest.mark.parametrize(
    "task",
    [
        live("task0001", word="Closed", kind="open"),  # the status word never decides
        live("task0001", word="to do", kind="custom", closed=None),
        live("task0001", closed=""),
        live("task0001", closed="0"),
        {"id": "task0001"},
        {"id": "task0001", "status": "closed"},  # a bare word has no type
        None,
        "not_found",
    ],
)
def test_an_open_task_a_status_word_alone_or_no_task_does_not_read_closed(task):
    assert rollover.is_closed(task) is False


# ---------------------------------------------------------------- the twelve rules, one case each
RULES = [
    (
        1,
        {"handled": {"how": "replaced", "destination": None}, "github": gh()},
        {},
        "handled-elsewhere",
    ),
    (2, {"decided": "done", "github": gh("closed", None)}, {}, "done"),
    (3, {"github": None}, {}, "unknown"),
    (4, {"github": gh("open", repo=OTHER)}, {}, "handled-elsewhere"),
    (5, {"github": gh("closed", "duplicate")}, {}, "handled-elsewhere"),
    (6, {"github": gh("closed", "completed")}, {}, "done"),
    (7, {"github": gh("closed", "not_planned")}, {}, "cancelled"),
    (8, {"github": gh("closed", None)}, {}, "unclear"),
    (9, {"github": gh()}, {}, "rolled-over-unchanged"),
    (10, {"github": gh()}, {"plan_person": "bob"}, "rolled-over-reassigned"),
    (11, {"github": gh()}, {"in_previous": False}, "newly-planned"),
    (12, {"github": gh()}, {"in_plan": False}, "dropped"),
]


@pytest.mark.parametrize(
    "rule,evidence,changes,word", RULES, ids=[f"rule-{r[0]}" for r in RULES]
)
def test_each_rule_fires_for_its_own_case(rule, evidence, changes, word):
    assert rollover.outcome(story(**changes), evidence) == (word, rule)


def test_rule_3_also_fires_for_a_bare_number_and_for_an_answer_with_no_state():
    assert rollover.outcome(story(ref=None), {"github": gh()}) == ("unknown", 3)
    assert rollover.outcome(story(), {"github": {"repository": REPO}}) == ("unknown", 3)


def test_the_rules_are_taken_in_order():
    # rule 1 beats rule 3: a handled ruling settles a story whose GitHub read failed
    handled = {"how": "moved", "destination": ref(5, OTHER)}
    assert rollover.outcome(story(), {"handled": handled, "github": None}) == (
        "handled-elsewhere",
        1,
    )
    # rule 2 needs GitHub to show it closed with no known reason; it never overrides a known reason
    for reason, word, rule in (
        ("completed", "done", 6),
        ("not_planned", "cancelled", 7),
    ):
        got = rollover.outcome(
            story(), {"decided": "cancelled", "github": gh("closed", reason)}
        )
        assert got == (word, rule)
    assert rollover.outcome(story(), {"decided": "done", "github": gh("open")}) == (
        "rolled-over-unchanged",
        9,
    )
    # another reason than the three known ones is rule 8, and a decided ruling then settles it
    assert rollover.outcome(story(), {"github": gh("closed", "reopened")}) == (
        "unclear",
        8,
    )
    assert rollover.outcome(
        story(), {"decided": "cancelled", "github": gh("closed", "reopened")}
    ) == (
        "cancelled",
        2,
    )
    # rule 4 (a transfer) beats rules 5 to 8
    assert rollover.outcome(story(), {"github": gh("closed", "completed", OTHER)}) == (
        "handled-elsewhere",
        4,
    )
    # rule 5 beats rule 6; rule 6 and 7 hold whether or not the new plan has the story
    assert rollover.outcome(
        story(in_plan=False), {"github": gh("closed", "completed")}
    ) == ("done", 6)
    assert rollover.outcome(
        story(in_plan=False), {"github": gh("closed", "not_planned")}
    ) == ("cancelled", 7)


def test_the_repository_compare_ignores_case_and_a_missing_repository_is_no_transfer():
    assert rollover.outcome(story(), {"github": gh("open", repo=REPO.upper())}) == (
        "rolled-over-unchanged",
        9,
    )
    assert rollover.outcome(story(), {"github": gh("open", repo=None)}) == (
        "rolled-over-unchanged",
        9,
    )


def test_the_plan_person_must_be_known_to_count_as_the_same_person():
    got = rollover.outcome(
        story(plan_person=None, previous_person=None), {"github": gh()}
    )
    assert got == (
        "rolled-over-reassigned",
        10,
    )  # no person on either side is not "the same person"


# ---------------------------------------------------------------- the whole review: the union and the twelve rules
def twelve():
    """One story for each rule, plus a bare number; the old item of #9 and #10 is held by Alice."""
    stories = [prev_row(n) for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12)] + [
        prev_row(552, repo=None)
    ]
    items = [old_item("task0001", [9, 10])]
    tasks = [("t1", "f1", "alice", [1, 6, 9]), ("t2", "f1", "bob", [10, 11])]
    github = {
        ref(1): gh(),
        ref(2): gh("closed", None),
        ref(4): gh("open", repo=OTHER),
        ref(5): gh("closed", "duplicate"),
        ref(6): gh("closed", "completed"),
        ref(7): gh("closed", "not_planned"),
        ref(8): gh("closed", None),
        ref(9): gh(),
        ref(10): gh(),
        ref(11): gh(),
        ref(12): gh(),
    }  # ref(3) has no answer: the read failed
    rulings = [
        ruling("handled", ref(1), "duplicate " + ref(101)),
        ruling("decided", ref(2), "cancelled"),
    ]
    lives = {"task0001": live("task0001", [ALICE])}
    return world(stories, items, tasks, github, lives, rulings)


def test_every_story_of_the_union_gets_exactly_one_outcome_or_one_unresolved_state():
    result = twelve()
    keys = [r["key"] for r in result["stories"]]
    assert len(keys) == len(set(keys)) == 13  # 1 to 12 and the bare number
    outcomes, unresolved = set(VOCAB["story_outcomes"]), set(VOCAB["unresolved_states"])
    for row in result["stories"]:
        assert (row["word"] in outcomes) != (row["word"] in unresolved)
        assert row["unresolved"] == (row["word"] in unresolved)
        assert isinstance(row["rule"], int) and 1 <= row["rule"] <= 12
    assert sum(result["counts"].values()) == 13


def test_the_review_fires_each_rule_once_and_rule_3_twice():
    result = twelve()
    by_rule = {}
    for row in result["stories"]:
        by_rule.setdefault(row["rule"], []).append(row["number"])
    assert {r: sorted(n) for r, n in by_rule.items()} == {
        1: [1],
        2: [2],
        3: [3, 552],
        4: [4],
        5: [5],
        6: [6],
        7: [7],
        8: [8],
        9: [9],
        10: [10],
        11: [11],
        12: [12],
    }
    words = {r["number"]: r["word"] for r in result["stories"]}
    assert (
        words[1] == "handled-elsewhere"
        and words[2] == "cancelled"
        and words[552] == "unknown"
    )
    assert result["unresolved"] == [
        ref(3),
        ref(8),
        "bare:552.md",
    ]  # in the order of the union


def test_the_union_holds_the_handoff_the_mapping_only_issues_and_the_new_plan():
    stories = [prev_row(1, owner="alice")]
    items = [old_item("task0001", [1, 2])]  # #2 is in the mapping but in no handoff row
    tasks = [("t1", "f1", "alice", [3])]  # #3 is only in the new plan
    github = {ref(1): gh(), ref(2): gh("closed", "completed"), ref(3): gh()}
    result = world(
        stories, items, tasks, github, {"task0001": live("task0001", [ALICE])}
    )
    assert [r["number"] for r in result["stories"]] == [1, 2, 3]
    assert [story_row(result, n)["word"] for n in (1, 2, 3)] == [
        "dropped",
        "done",
        "newly-planned",
    ]
    assert (
        story_row(result, 2)["old_item"] == "task0001"
        and story_row(result, 3)["old_item"] is None
    )


def test_a_story_only_in_the_new_plan_has_no_old_item_and_changes_nothing():
    result = world([], [], [("t1", "f1", "bob", [7])], {ref(7): gh()})
    row = story_row(result, 7)
    assert (row["word"], row["rule"], row["old_item"], row["new_task"]) == (
        "newly-planned",
        11,
        None,
        "t1",
    )
    assert result["items"] == []


def test_a_rolled_over_story_carries_the_link_token_of_its_new_task_item():
    stories = [prev_row(10)]
    result = world(
        stories,
        [old_item("task0001", [10])],
        [("t2", "coords", "bob", [10])],
        {ref(10): gh()},
        {"task0001": live("task0001", [ALICE])},
    )
    row = story_row(result, 10)
    assert row["link"] == '<link of ["task", "coords", "bob"]>'
    assert (row["repository"], row["number"], row["word"]) == (
        REPO,
        10,
        "rolled-over-reassigned",
    )
    assert row["new_task"] == "t2" and row["title"] == "story 10"
    assert story_row(world(stories, [], [], {ref(10): gh()}), 10)["link"] is None


def test_a_handled_ruling_keeps_the_key_and_stores_the_destination_beside_it():
    result = world(
        [prev_row(1)],
        [],
        [],
        {ref(1): gh()},
        rulings=[ruling("handled", ref(1), "merged-into " + ref(9, OTHER), by="bob")],
    )
    row = story_row(result, 1)
    assert (row["word"], row["rule"], row["how"], row["destination"]) == (
        "handled-elsewhere",
        1,
        "merged-into",
        ref(9, OTHER),
    )
    assert row["ref"] == ref(1) and row["ruling"]["by"] == "bob"


def test_a_handled_ruling_with_a_how_word_outside_the_vocabulary_is_not_applied():
    result = world(
        [prev_row(1)],
        [],
        [],
        {ref(1): gh()},
        rulings=[ruling("handled", ref(1), "vanished")],
    )
    assert story_row(result, 1)["rule"] == 12


def test_a_transfer_and_a_duplicate_carry_their_how_word():
    github = {ref(4): gh("open", repo=OTHER), ref(5): gh("closed", "duplicate")}
    result = world([prev_row(4), prev_row(5)], [], [], github)
    moved, dup = story_row(result, 4), story_row(result, 5)
    assert (moved["how"], moved["destination"]) == ("moved", ref(4, OTHER))
    assert (dup["how"], dup["destination"]) == ("duplicate", None)


def test_the_latest_ruling_of_a_story_wins():
    rulings = [
        ruling("decided", ref(2), "done", n=1),
        ruling("decided", ref(2), "cancelled", n=2),
    ]
    result = world([prev_row(2)], [], [], {ref(2): gh("closed", None)}, rulings=rulings)
    assert story_row(result, 2)["word"] == "cancelled"


def test_a_review_changes_none_of_its_arguments_and_gives_the_same_answer_twice():
    stories = [prev_row(1), prev_row(2)]
    items = [old_item("task0001", [1, 2])]
    args = (
        {"stories": stories, "items": items, "warnings": ["w"]},
        make_plan([("t1", "f1", "alice", [1])]),
        {ref(1): gh(), ref(2): gh("closed", "completed")},
        {
            "tasks": {"task0001": live("task0001", [ALICE])},
            "people": PEOPLE,
            "iteration_key": KEY,
        },
        [ruling("keep", "task0001")],
        VOCAB,
    )
    frozen = copy.deepcopy(args)
    first = rollover.review(*args)
    assert args == frozen
    assert rollover.review(*args) == first
    assert first["warnings"] == ["w"]


def test_a_vocabulary_with_a_missing_list_is_refused():
    with pytest.raises(ValueError):
        rollover.review({}, {}, {}, {}, [], {"story_outcomes": ["done"]})


# ---------------------------------------------------------------- a planned story GitHub shows closed
def test_a_planned_story_closed_on_github_is_done_and_its_old_item_closes():
    result = world(
        [prev_row(1)],
        [old_item("task0001", [1])],
        [("t1", "f1", "bob", [1])],
        {ref(1): gh("closed", "completed")},
        {"task0001": live("task0001", [ALICE])},
    )
    assert (story_row(result, 1)["word"], story_row(result, 1)["rule"]) == ("done", 6)
    assert item_row(result, "task0001")["action"] == "close"
    assert result["closed_planned"] == [{"story": ref(1), "task": "t1"}]


# ---------------------------------------------------------------- unclear, decided rulings and stale rulings
def unclear_world(rulings=()):
    return world(
        [prev_row(2)],
        [old_item("task0002", [2])],
        [],
        {ref(2): gh("closed", None)},
        {"task0002": live("task0002", [ALICE])},
        rulings,
    )


def test_a_story_closed_with_no_reason_is_unclear_and_its_old_item_is_left_until_a_decided_ruling():
    result = unclear_world()
    assert (story_row(result, 2)["word"], story_row(result, 2)["rule"]) == (
        "unclear",
        8,
    )
    left = item_row(result, "task0002")
    assert (
        left["action"] == "leave" and ref(2) in left["reason"] and left["lines"] == []
    )
    assert result["unresolved"] == [ref(2)]

    decided = unclear_world([ruling("decided", ref(2), "done", by="clay")])
    row = story_row(decided, 2)
    assert (row["word"], row["rule"], row["note"]) == ("done", 2, None)
    assert row["ruling"] == {"kind": "decided", "by": "clay", "n": 1}
    assert item_row(decided, "task0002")["action"] == "close"
    assert decided["unresolved"] == []


def test_a_decided_ruling_on_a_story_that_is_not_unclear_is_reported_as_no_longer_applying():
    for answer, rule in (
        (gh("open"), 12),
        (gh("closed", "completed"), 6),
        (gh("closed", "not_planned"), 7),
    ):
        result = world(
            [prev_row(2)],
            [],
            [],
            {ref(2): answer},
            rulings=[ruling("decided", ref(2), "cancelled")],
        )
        row = story_row(result, 2)
        assert (row["rule"], row["note"]) == (rule, "ruling no longer applies")
        assert row["ruling"] is None


# ---------------------------------------------------------------- the previous person (rank 4)
def two_assignees(owner, assignees, plan_person="alice"):
    return world(
        [prev_row(1, owner=owner)],
        [old_item("task0003", [1])],
        [("t1", "f1", plan_person, [1])],
        {ref(1): gh()},
        {"task0003": live("task0003", assignees)},
    )


def test_an_old_item_with_two_assignees_is_matched_by_clickup_user_id():
    # the claim script added a second assignee; the handoff owner text names someone else
    result = two_assignees("Bob Tolliver", [CLAIM, ALICE])
    row = story_row(result, 1)
    assert (row["word"], row["rule"]) == ("rolled-over-unchanged", 9)
    person = row["previous_person"]
    assert (person["person_id"], person["by"], person["clickup_user_id"]) == (
        "alice",
        "user-id",
        ALICE,
    )
    assert (
        person["owner"] == "Bob Tolliver" and person["owner_person_id"] == "bob"
    )  # both kept when they differ


def test_two_planning_people_on_one_item_are_told_apart_by_the_handoff_owner():
    result = two_assignees("alice-ib", [BOB, ALICE])
    person = story_row(result, 1)["previous_person"]
    assert (person["person_id"], person["by"]) == ("alice", "user-id+owner")
    ambiguous = two_assignees("Someone Else", [BOB, ALICE])
    person = story_row(ambiguous, 1)["previous_person"]
    assert (person["person_id"], person["by"]) == (None, "ambiguous")
    assert story_row(ambiguous, 1)["word"] == "rolled-over-reassigned"


def test_the_owner_text_is_used_only_when_no_assignee_matches_and_is_recorded_as_such():
    result = two_assignees("Alice Marsh", [CLAIM])
    person = story_row(result, 1)["previous_person"]
    assert (person["person_id"], person["by"]) == ("alice", "owner")
    gone = two_assignees(
        "Leandro", [CLAIM]
    )  # a person who left: no match, the text is kept
    person = story_row(gone, 1)["previous_person"]
    assert (person["person_id"], person["by"], person["owner"]) == (
        None,
        "owner-text",
        "Leandro",
    )
    assert story_row(gone, 1)["word"] == "rolled-over-reassigned"


def test_an_item_that_was_not_read_falls_back_to_its_mapping_person():
    result = world(
        [prev_row(1, owner="nobody")],
        [old_item("task0003", [1], person="alice")],
        [("t1", "f1", "alice", [1])],
        {ref(1): gh()},
    )
    person = story_row(result, 1)["previous_person"]
    assert (person["person_id"], person["by"]) == ("alice", "mapping")


# ---------------------------------------------------------------- one case per item action
def lone_item(
    github,
    lives,
    rulings=(),
    comments=None,
    allow=False,
    tasks=(),
    numbers=(1,),
    owner="alice",
):
    return world(
        [prev_row(n, owner=owner) for n in numbers],
        [old_item("task0004", list(numbers))],
        tasks,
        github,
        lives,
        rulings,
        comments=comments,
        allow=allow,
    )


def test_action_close_when_every_story_has_an_outcome_and_none_is_unresolved():
    result = lone_item(
        {ref(1): gh("closed", "completed"), ref(2): gh()},
        {"task0004": live("task0004", [ALICE])},
        numbers=(1, 2),
        tasks=[("t1", "f1", "bob", [2])],
    )
    row = item_row(result, "task0004")
    assert row["action"] == "close" and row["status_write"] is True
    assert row["lines"] == [
        ref(1),
        ref(2),
    ]  # one line per story, and the status goes after the comment


def test_action_leave_when_a_story_is_unknown_or_unclear_and_when_the_item_cannot_be_read():
    unknown = lone_item(
        {}, {"task0004": live("task0004", [ALICE])}
    )  # the GitHub read failed
    assert item_row(unknown, "task0004")["action"] == "leave"
    for answer in ("not_found", "inaccessible", None):
        unread = lone_item(
            {ref(1): gh("closed", "completed")}, {"task0004": answer} if answer else {}
        )
        row = item_row(unread, "task0004")
        assert row["action"] == "leave" and row["status_write"] is False


def test_action_leave_when_the_approver_kept_the_item_and_only_that_item():
    both = world(
        [prev_row(1), prev_row(2)],
        [old_item("task0005", [1]), old_item("task0006", [2])],
        [],
        {ref(1): gh("closed", "completed"), ref(2): gh("closed", "completed")},
        {"task0005": live("task0005", [ALICE]), "task0006": live("task0006", [ALICE])},
        [ruling("keep", "task0005")],
    )
    kept, other = item_row(both, "task0005"), item_row(both, "task0006")
    assert (kept["action"], kept["reason"]) == ("leave", "the approver kept it open")
    assert other["action"] == "close"


def test_action_comment_when_the_item_is_already_closed_and_has_no_marker_of_this_iteration():
    closed = {"task0004": live("task0004", [ALICE], word="Done by hand", kind="done")}
    result = lone_item({ref(1): gh("closed", "completed")}, closed)
    row = item_row(result, "task0004")
    assert row["action"] == "comment" and row["already_closed"] is True
    assert row["status_write"] is False and row["status_step"] == "already-correct"
    assert row["lines"] == [ref(1)]


def test_an_item_closed_by_hand_gets_already_correct_and_no_status_write():
    closed = {"task0004": live("task0004", [ALICE], word="Done by hand", kind="done")}
    # a marker of this iteration, of either kind, means the comment is there: nothing is left to write
    for kind in ("close", "comment"):
        marker = f"IronbellyOrg done.\nSync record: {KEY} {kind} task0004"
        result = lone_item(
            {ref(1): gh("closed", "completed")},
            closed,
            comments={"task0004": ["hi", marker]},
        )
        row = item_row(result, "task0004")
        assert (row["action"], row["status_write"], row["status_step"]) == (
            "already-correct",
            False,
            "already-correct",
        )
    # another task's marker, another iteration's marker, and no comments read do not count
    for comments in (
        {"task0004": [f"Sync record: {KEY} close task0009"]},
        {"task0004": ["Sync record: other-key close task0004"]},
        {},
    ):
        row = item_row(
            lone_item({ref(1): gh("closed", "completed")}, closed, comments=comments),
            "task0004",
        )
        assert row["action"] == "comment"


def test_a_status_type_of_done_or_a_date_closed_reads_closed_although_the_status_word_differs():
    for task in (
        live("task0004", [ALICE], word="to do", kind="done"),
        live("task0004", [ALICE], word="to do", kind="open", closed="1790000000000"),
    ):
        row = item_row(
            lone_item({ref(1): gh("closed", "completed")}, {"task0004": task}),
            "task0004",
        )
        assert (
            row["already_closed"] is True
            and row["action"] == "comment"
            and row["status_write"] is False
        )
    open_row = item_row(
        lone_item(
            {ref(1): gh("closed", "completed")},
            {"task0004": live("task0004", [ALICE], word="Closed")},
        ),
        "task0004",
    )
    assert (
        open_row["already_closed"] is False and open_row["action"] == "close"
    )  # the word alone is not enough


def reassign_world(
    allow=True, rulings=None, plan=None, assignees=(ALICE, CLAIM), extra_closed=False
):
    numbers = (20, 21, 22) if extra_closed else (20, 21)
    github = {ref(20): gh(), ref(21): gh(), ref(22): gh("closed", "completed")}
    rulings = (
        [ruling("reassign", "task0020", by="clay")] if rulings is None else rulings
    )
    plan = plan or [("t2", "f2", "bob", [20, 21])]
    return world(
        [prev_row(n) for n in numbers],
        [old_item("task0020", list(numbers))],
        plan,
        github,
        {"task0020": live("task0020", list(assignees))},
        rulings,
        allow=allow,
    )


def test_action_reassign_adds_the_new_id_and_removes_only_the_previous_persons_id():
    result = reassign_world()
    row = item_row(result, "task0020")
    assert row["action"] == "reassign"
    assert row["reassign"] == {
        "person": "bob",
        "add": [BOB],
        "rem": [ALICE],
    }  # the claim's assignee stays
    assert CLAIM not in row["reassign"]["add"] + row["reassign"]["rem"]
    assert (
        row["status_write"] is False and row["lines"] == []
    )  # no comment and no status change


def test_a_reassign_counts_only_the_open_stories():
    result = reassign_world(extra_closed=True)
    assert item_row(result, "task0020")["action"] == "reassign"


def test_a_reassign_ruling_is_not_applied_by_default_or_without_the_ruling():
    refused = item_row(reassign_world(allow=False), "task0020")
    assert (
        refused["action"] == "leave"
        and "not confirmed" in refused["reason"]
        and refused["reassign"] is None
    )
    assert item_row(reassign_world(rulings=[]), "task0020")["action"] == "close"
    assert rollover.item_action.__defaults__ == (False,)


def test_an_item_whose_open_stories_go_to_two_people_is_never_reassigned():
    result = reassign_world(
        plan=[("t2", "f2", "bob", [20]), ("t3", "f2", "cara", [21])]
    )
    row = item_row(result, "task0020")
    assert row["action"] == "leave" and "more than one person" in row["reason"]


def test_a_reassign_needs_the_previous_person_found_by_user_id_and_a_story_that_continues():
    by_name = reassign_world(
        assignees=(CLAIM,)
    )  # nobody matches by id: only the owner text is left
    assert "ClickUp user id" in item_row(by_name, "task0020")["reason"]
    dropped = reassign_world(
        plan=[("t2", "f2", "bob", [20])]
    )  # #21 is open and not planned: it is dropped
    assert item_row(dropped, "task0020")["action"] == "leave"
    same_person = reassign_world(
        plan=[("t2", "f2", "alice", [20, 21])]
    )  # unchanged is not a reassign
    assert item_row(same_person, "task0020")["action"] == "leave"


def test_no_other_word_than_the_vocabulary_actions_comes_out_and_close_duplicate_is_not_decided_here():
    words = set()
    for result in (
        twelve(),
        reassign_world(),
        unclear_world(),
        lone_item(
            {ref(1): gh("closed", "completed")},
            {"task0004": live("task0004", [ALICE], kind="done")},
        ),
    ):
        words |= {r["action"] for r in result["items"]}
    assert words <= set(VOCAB["old_item_actions"]) | {"already-correct"}
    assert {"close", "comment", "reassign", "leave"} <= words
    # close-duplicate rows come from the duplicate scan of design section 7, not from a story's outcome
    assert "close-duplicate" not in words


def test_an_item_none_of_whose_stories_is_known_is_left():
    item = old_item("task0001", [1])
    live_task = {"task": live("task0001", [ALICE])}
    assert rollover.item_action(item, {}, [], live_task) == (
        "leave",
        "none of its stories is in the previous iteration any more",
    )


# ---------------------------------------------------------------- parents close last
def parent_world(children, subtasks, rulings=(), stories_closed=True):
    """A legacy parent with two mapped task items (#31 and #32), and the subtasks read by id."""
    answer = gh("closed", "completed") if stories_closed else gh("closed", None)
    items = [
        old_item("parent0001", [], kind="legacy-parent"),
        old_item("sub0001", [31], parent="parent0001"),
        old_item("sub0002", [32], parent="parent0001"),
    ]
    lives = {"parent0001": live("parent0001")}
    for cid, closed in children.items():
        lives[cid] = live(cid, [ALICE], kind="done" if closed else "open")
    return world(
        [prev_row(31), prev_row(32)],
        items,
        [],
        {ref(31): answer, ref(32): answer},
        lives,
        rulings,
        subtasks={"parent0001": subtasks} if subtasks is not None else None,
    )


def test_a_parent_closes_last_and_only_when_its_subtasks_read_by_id_are_all_closed():
    subs = [live("sub0001"), live("sub0002")]
    result = parent_world({"sub0001": False, "sub0002": False}, subs)
    # the two children close in this run, so the parent closes after them
    assert [item_row(result, c)["action"] for c in ("sub0001", "sub0002")] == [
        "close",
        "close",
    ]
    parent = item_row(result, "parent0001")
    assert parent["action"] == "close" and parent["status_write"] is True
    assert [r["clickup_id"] for r in result["items"]][
        -1
    ] == "parent0001"  # parents come last

    already = parent_world(
        {"sub0001": True, "sub0002": True},
        [live("sub0001", kind="done"), live("sub0002", kind="done")],
    )
    assert item_row(already, "parent0001")["action"] == "close"


def test_an_open_hand_made_subtask_keeps_the_parent_at_leave():
    hand_made = live("task0099", [CLAIM])  # in no mapping
    result = parent_world(
        {"sub0001": False, "sub0002": False},
        [live("sub0001"), live("sub0002"), hand_made],
    )
    parent = item_row(result, "parent0001")
    assert parent["action"] == "leave" and "1 of its 3 subtasks" in parent["reason"]
    closed = live("task0099", [CLAIM], kind="closed")
    ok = parent_world(
        {"sub0001": False, "sub0002": False}, [live("sub0001"), live("sub0002"), closed]
    )
    assert item_row(ok, "parent0001")["action"] == "close"


def test_a_parent_is_left_when_the_subtask_read_is_not_available_or_a_child_is_left():
    assert (
        item_row(
            parent_world({"sub0001": False, "sub0002": False}, None), "parent0001"
        )["action"]
        == "leave"
    )
    assert (
        item_row(parent_world({"sub0001": False, "sub0002": False}, []), "parent0001")[
            "action"
        ]
        == "leave"
    )
    subs = [live("sub0001"), live("sub0002")]
    unclear = parent_world(
        {"sub0001": False, "sub0002": False}, subs, stories_closed=False
    )
    assert item_row(unclear, "sub0001")["action"] == "leave"
    assert item_row(unclear, "parent0001")["action"] == "leave"


def test_keeping_a_subtask_keeps_its_parent_open():
    subs = [live("sub0001"), live("sub0002")]
    result = parent_world(
        {"sub0001": False, "sub0002": False}, subs, [ruling("keep", "sub0002")]
    )
    assert item_row(result, "sub0001")["action"] == "close"
    assert item_row(result, "sub0002")["action"] == "leave"
    assert item_row(result, "parent0001")["action"] == "leave"


def test_a_parent_closed_by_hand_gets_the_comment_only_and_a_feature_parent_follows_the_same_rule():
    for kind in ("feature", "legacy-parent"):
        item = old_item("parent0001", [], kind=kind)
        closed = {"task": live("parent0001", kind="done"), "subtasks": None}
        assert rollover.item_action(item, {}, [], closed)[0] == "comment"
        opened = {
            "task": live("parent0001"),
            "subtasks": [live("sub0001", kind="closed")],
        }
        assert rollover.item_action(item, {}, [], opened)[0] == "close"


# ---------------------------------------------------------------- no I/O and standard library only
SOURCE = (SCRIPTS / "lib" / "rollover.py").read_text(encoding="utf-8")
IO_MODULES = {
    "os", "io", "sys", "pathlib", "socket", "ssl", "subprocess", "urllib", "http", "shutil",
    "tempfile", "glob", "ftplib", "smtplib", "requests", "importlib", "ctypes", "multiprocessing",
}  # fmt: skip
IO_CALLS = {
    "open", "input", "exec", "eval", "compile", "__import__", "read_text", "read_bytes", "write_text",
    "write_bytes", "urlopen", "connect", "system", "popen", "run", "Popen", "print",
}  # fmt: skip


def test_the_module_imports_only_the_standard_library_and_makes_no_file_or_network_call():
    tree = ast.parse(SOURCE)
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            assert node.level == 0, "no relative import"
            imported.add((node.module or "").split(".")[0])
    assert imported <= set(sys.stdlib_module_names)
    assert not imported & IO_MODULES
    assert imported == {"json"}  # the one call that needs a module: the link token
    called = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = node.func
            called.add(fn.id if isinstance(fn, ast.Name) else getattr(fn, "attr", ""))
    assert not called & IO_CALLS


def test_the_module_text_holds_no_dash_character_and_none_of_the_forbidden_words():
    assert chr(0x2014) not in SOURCE and chr(0x2013) not in SOURCE
    assert "CLICKUP_API" + "_TOKEN" not in SOURCE
    assert "src/super" + "claude" not in SOURCE
    assert not re.search(r"\bgh\s+(?:pr|api)(?![\w-])", SOURCE)
    assert "orca " not in SOURCE
```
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
