"""The rollover review (design section 8). Pure: no file, no network, standard library only.

``review`` takes the previous iteration's projection, the new plan's projection, what GitHub and ClickUp said, the
approver's rulings and the closed word lists, and returns one row per story of the union of both plans and one row per
old ClickUp item. No model and no score judge anything: each story carries the one rule (1 to 12) that fired, and a story
the rules cannot decide is ``unclear`` or ``unknown``, never guessed, and its old item is left.

Shapes of the arguments (the design leaves them open; each is a documented choice):

* ``previous``: what ``lib/inputs.py previous_projection`` returns (``stories``, ``warnings``), plus ``items``, the
  ``items`` of the previous iteration's ``mapping.json``.
* ``plan``: what ``plan_projection`` returns (``tasks`` with ``feature``, ``person`` and ``stories``; ``stories``).
* ``github``: ``{"Owner/Repo#N": {"state", "state_reason", "repository", "number", "url"}}`` (the last two are what the
  issue is numbered and addressed as where it lives now); a story with no entry, or a value that is
  not a dict, is a read that failed.
* ``clickup``: ``{"tasks": {id: live task | "not_found" | "inaccessible"}, "subtasks": {parent id: [live tasks read by
  id]}, "comments": {id: [comment text]}, "people": {person id: {"clickup_user_id", "names", "aliases"}},
  "iteration_key": the run's iteration key}``. The people come from the team file.
* ``rulings``: the rows of ``rulings.tsv`` (``kind``, ``key``, ``value``, ``by``, ``n``). A row of kind ``keep`` (key: a
  ClickUp id) may also be given in memory, because ``keep`` is a word of the approved line and not a ruling of the file.

``handmade`` (design section 9, at the end of this module) finds the tasks of the scanned lists that no record names. It
reads the listing it is given and nothing else; the caller computes ``mapped_ids`` (every id any iteration's mapping or
journal names, a duplicate's included) and ``imports`` (the ids the imported receipts name).
"""

import hashlib
import json
import re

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
    # a feature or legacy parent lists the issues of its children: task items go first, so a story is held by its own
    # task item (whose assignees are the previous person) and a parent holds only the stories no task item names
    for item in sorted(items, key=lambda i: i.get("kind") in PARENT_KINDS):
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
            # a transferred issue is numbered anew in its new repository: use the number GitHub returned, and the
            # old one only when the answer carries none
            returned = answer.get("number")
            number = returned if isinstance(returned, int) else base["number"]
            how, destination = "moved", f"{answer['repository']}#{number}"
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


# ---------------------------------------------------------------- hand-made tasks (design section 9)
# copies of ``lib/journal.py`` (this module imports no other lib module); a test pins them to the journal's own
RECOVERY_PREFIX = "Sync reference: "
LINE_KINDS = ("feature", "task", "probe")
HANDMADE_OFFERS = (
    "close",
    "comment",
)  # the only two actions ever offered for a hand-made task
RELATED_BY = ("parent", "link", "assignee")  # the order in which the reasons are tried


def _valid_line(value):
    return (
        isinstance(value, list)
        and len(value) == 5
        and all(isinstance(v, str) and v for v in value[:4])
        and value[2] in LINE_KINDS
        and (
            (value[2] == "task" and isinstance(value[4], str) and bool(value[4]))
            or (value[2] != "task" and value[4] is None)
        )
    )


def _recovery_teams(text):
    """The team slug of every valid ``Sync reference: [...]`` line of a text."""
    if not isinstance(text, str):
        return []
    found = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith(RECOVERY_PREFIX):
            continue
        try:
            value = json.loads(line[len(RECOVERY_PREFIX) :])
        except ValueError:
            continue
        if _valid_line(value):
            found.append(value[0])
    return found


def _description(task):
    text = task.get("markdown_description") or task.get("description") or ""
    return text if isinstance(text, str) else ""


def _carries_line(task, team_slug):
    """True when the task carries a recovery line of this team (any team when ``team_slug`` is None)."""
    teams = _recovery_teams(_description(task)) + _recovery_teams(
        task.get("recovery_line")
    )
    return bool(teams) if team_slug is None else team_slug in teams


def _strings(value):
    """Every string inside a value (a copy of the walk of ``match_rule`` in the issue skill)."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in _strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in _strings(v)]
    if value is None or isinstance(value, bool):
        return []
    return [str(value)]


def _story_url(story):
    url = story.get("url")
    if isinstance(url, str) and url.strip():
        return url.strip()
    ref = story.get("ref")
    if isinstance(ref, str) and "#" in ref:
        repo, number = ref.rsplit("#", 1)
        return f"https://github.com/{repo}/issues/{number}"
    return None


def _linked(task, stories):
    """The refs of the stories the task's description or a custom field value links.

    The GitHub-link rule of ``match_rule`` in the issue skill: the issue url, not followed by a digit (so issue 12 is
    not found inside the url of issue 123), in any case. The task name is not read.
    """
    texts = _strings(task.get("markdown_description") or task.get("description") or "")
    for field in task.get("custom_fields") or []:
        if isinstance(field, dict):
            texts.extend(_strings(field.get("value")))
    found = []
    for story in stories:
        url = _story_url(story) if isinstance(story, dict) else None
        if not url or story.get("ref") in found:
            continue
        pattern = re.escape(url.rstrip("/")) + r"(?![0-9])"
        if any(re.search(pattern, text, re.IGNORECASE) for text in texts):
            found.append(story.get("ref"))
    return found


def _under_mapped(task, by_id, mapped):
    """True when a parent, grandparent and so on of the task (as far as the listing shows) is a mapped id."""
    seen, parent = set(), task.get("parent")
    while parent and str(parent) not in seen:
        parent = str(parent)
        if parent in mapped:
            return True
        seen.add(parent)
        parent = (by_id.get(parent) or {}).get("parent")
    return False


def _list_id(task):
    found = task.get("list")
    found = found.get("id") if isinstance(found, dict) else found
    return str(found) if found not in (None, "") else None


def _status_word(task):
    status = task.get("status")
    status = status.get("status") if isinstance(status, dict) else status
    return status if isinstance(status, str) else None


def _creator_id(task):
    creator = task.get("creator")
    return _uid(creator.get("id") if isinstance(creator, dict) else creator)


def handmade(
    listing,
    mapped_ids,
    imports,
    scanned_lists,
    people,
    previous_assignee_ids,
    stories=(),
    team_slug=None,
):
    """The hand-made tasks of the scanned lists, with why each is related (or not) to the iteration (design section 9).

    ``listing``: the live tasks of the scanned lists (dicts as ClickUp gives them: ``id``, ``name``, ``url``, ``parent``,
    ``list``, ``status``, ``assignees``, ``creator``, ``markdown_description`` or ``description``, ``custom_fields``,
    ``date_closed``). ``mapped_ids``: every ClickUp id any iteration under the state root names, a duplicate's included.
    ``imports``: the ids the imported receipts name. ``scanned_lists``: the list ids searched (a task of another list is
    ignored; a task with no list is kept, the listing being already scoped). ``people``: the team file's people (person
    id to ``clickup_user_id``). ``previous_assignee_ids``: the assignee ids read live on the old items of the previous
    iteration. ``stories`` (keyword, not in the design's argument list): the stories of both iterations, each a dict
    with ``ref`` and optionally ``url`` (built from the ref when missing). ``team_slug`` (keyword, likewise): the team
    whose recovery line makes a task an unmapped match; None means a recovery line of any team does.

    A task is hand-made when its id is in ``mapped_ids`` or ``imports`` nowhere and it carries no recovery line of this
    team; a task that carries one is an unmapped match and is returned apart. A hand-made task is ``related`` by
    ``parent`` (it sits under a mapped id at any depth the listing shows), else by ``link`` (its description or a custom
    field value links a story), else by ``assignee`` (it is open by ``is_closed`` and an assignee is a person of the team
    file or one of ``previous_assignee_ids``), else not (None). Only a related task has ``offers``: ``close`` and
    ``comment``, each with an action id ``h-<nn>`` counted over the whole listing. The description text is never
    returned, only its SHA-256, and nothing is reduced to a count: ``others`` holds every unrelated task.
    """
    mapped = {str(i) for i in mapped_ids or ()} | {str(i) for i in imports or ()}
    scanned = {str(i) for i in scanned_lists or ()}
    stories = [s for s in stories or () if isinstance(s, dict)]
    tasks = [
        t for t in listing or () if isinstance(t, dict) and t.get("id") is not None
    ]
    by_id = {str(t["id"]): t for t in tasks}
    team = {
        n
        for n in (
            _uid(p.get("clickup_user_id"))
            for p in (people or {}).values()
            if isinstance(p, dict)
        )
        if n is not None
    }
    known = team | {n for n in map(_uid, previous_assignee_ids or ()) if n is not None}

    rows, matches, number = [], [], 0
    for task in tasks:
        tid, in_list = str(task["id"]), _list_id(task)
        if tid in mapped or (
            scanned and in_list is not None and in_list not in scanned
        ):
            continue
        if _carries_line(task, team_slug):
            matches.append(
                {
                    "task_id": tid,
                    "name": task.get("name"),
                    "url": task.get("url"),
                    "list": in_list,
                }
            )
            continue
        links = _linked(task, stories)
        owners = assignee_ids(task)
        if _under_mapped(task, by_id, mapped):
            related = "parent"
        elif links:
            related = "link"
        elif not is_closed(task) and any(n in known for n in owners):
            related = "assignee"
        else:
            related = None
        parent = task.get("parent")
        row = {
            "task_id": tid,
            "name": task.get("name"),
            "url": task.get("url"),
            "parent_clickup_id": str(parent) if parent else None,
            "list": in_list,
            "status": _status_word(task),
            "assignee_ids": owners,
            "creator_id": _creator_id(task),
            "desc_sha256": hashlib.sha256(
                _description(task).encode("utf-8")
            ).hexdigest(),
            "issues": links,
            "related": related,
        }
        if related:
            offers = []
            for action in HANDMADE_OFFERS:
                number += 1
                offers.append({"id": f"h-{number:02d}", "action": action})
            row["offers"] = offers
        rows.append(row)
    return {
        "v": 1,
        "handmade": rows,
        # every unrelated hand-made task, one entry each (the line "other tasks in these lists, left alone")
        "others": [
            {"task_id": r["task_id"], "name": r["name"], "url": r["url"]}
            for r in rows
            if not r["related"]
        ],
        "unmapped_matches": matches,
    }
