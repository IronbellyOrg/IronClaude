"""The review of the previous iteration and the hand-made tasks. Pure: no file, no network, standard library only.

``old_items`` finds the live tasks that belong to the previous iteration (the ones whose description links one of
its stories, and the parents of those). ``review`` gives every story one outcome word by the first rule that
fits, and every old item one action. A story the rules cannot settle (``unclear``, ``unknown``) is never guessed:
it is listed for the approver and the old item it sits on is left. ``handmade`` lists the other tasks of the list.

Live task rows are the dicts ``live.json`` keeps: ``id``, ``name``, ``parent``, ``closed``, ``assignee_ids``,
``links`` (the ``Owner/Repo#N`` issue links of the description), ``url``.
"""

OUTCOMES = (
    "done",
    "cancelled",
    "handled-elsewhere",
    "rolled-over-unchanged",
    "rolled-over-reassigned",
    "dropped",
    "newly-planned",
)
UNRESOLVED = ("unclear", "unknown")
CLOSED_WORDS = (
    "done",
    "cancelled",
    "handled-elsewhere",
)  # a story that is no longer open work
REASONS = {
    "unknown": "GitHub could not be read, or the repository is not known",
    "moved": "GitHub shows it moved to another repository",
    "duplicate": "closed on GitHub as a duplicate",
    "done": "closed on GitHub as completed",
    "cancelled": "closed on GitHub as not planned",
    "unclear": "closed on GitHub with no usable reason",
    "same": "open, in both plans, with the same person",
    "other": "open, in both plans, with another person",
    "newly-planned": "open, only in the new plan",
    "dropped": "open, only in the previous plan",
}


def _norm(text):
    return str(text).strip().casefold()


def assignee_ids(task):
    """The ClickUp user ids of a live task's assignees, without repeats."""
    found = []
    for entry in (task or {}).get("assignee_ids") or []:
        if (
            isinstance(entry, int)
            and not isinstance(entry, bool)
            and entry not in found
        ):
            found.append(entry)
    return found


def previous_person(row, owners, people):
    """Who held an old item: the one team person whose ClickUp user id is an assignee of the live task, else the
    one person whose id, name or alias is the handoff's ``owner`` text, else None.

    ``people`` maps person id to ``{"clickup_user_id", "names"}`` (``names`` holds the display name and aliases).
    """
    ids = assignee_ids(row)
    by_id = sorted(pid for pid, p in people.items() if p["clickup_user_id"] in ids)
    if len(by_id) == 1:
        return by_id[0]
    for owner in owners:
        if not isinstance(owner, str) or not owner:
            continue
        hits = [
            pid
            for pid, p in sorted(people.items())
            if _norm(owner) in {_norm(pid), *(_norm(n) for n in p["names"])}
        ]
        if len(hits) == 1 and (not by_id or hits[0] in by_id):
            return hits[0]
    return None


def outcome(story, github):
    """``(word, reason key)`` of the first rule that fits a story.

    ``story``: ``ref`` (``Owner/Repo#N``), ``in_previous``, ``in_plan``, ``plan_person``, ``previous_person``.
    ``github``: the issue's ``state``, ``state_reason`` and ``repository``, or None when the read failed.
    """
    state = github.get("state") if isinstance(github, dict) else None
    ref = story.get("ref")
    if not ref or state not in ("open", "closed"):
        return "unknown", "unknown"
    returned = github.get("repository")
    if isinstance(returned, str) and _norm(returned) != _norm(ref.rsplit("#", 1)[0]):
        return "handled-elsewhere", "moved"
    if state == "closed":
        return {
            "duplicate": ("handled-elsewhere", "duplicate"),
            "completed": ("done", "done"),
            "not_planned": ("cancelled", "cancelled"),
        }.get(github.get("state_reason"), ("unclear", "unclear"))
    before, after = story.get("in_previous"), story.get("in_plan")
    if before and after:
        same = story.get("plan_person") is not None and story.get(
            "plan_person"
        ) == story.get("previous_person")
        return (
            ("rolled-over-unchanged", "same")
            if same
            else ("rolled-over-reassigned", "other")
        )
    if after:
        return "newly-planned", "newly-planned"
    if before:
        return "dropped", "dropped"
    return "unknown", "unknown"


# ---------------------------------------------------------------- the old items
def old_items(rows, previous_refs, exclude_ids=()):
    """The live tasks of the previous iteration: each task whose ``links`` hold a previous story (kind ``task``
    when it has a parent), and each parent of such a task (kind ``feature``). ``exclude_ids`` holds the ids of the
    wanted items that already exist, which are never old items."""
    wanted = set(previous_refs)
    by_id = {r["id"]: r for r in rows}
    skip = {str(i) for i in exclude_ids}
    items = {}
    parents = {str(r["parent"]) for r in rows if r.get("parent")}
    for row in rows:
        mine = [ref for ref in row.get("links") or [] if ref in wanted]
        if row["id"] in skip or not mine:
            continue
        # a root task with no subtasks is standalone work, settled by its own stories like a subtask
        kind = (
            "task" if row.get("parent") or str(row["id"]) not in parents else "feature"
        )
        items[row["id"]] = _item(row, kind, mine)
    for item in list(items.values()):
        parent = by_id.get(by_id[item["clickup_id"]].get("parent") or "")
        if item["kind"] == "task" and parent is not None and parent["id"] not in skip:
            held = items.setdefault(parent["id"], _item(parent, "feature", []))
            held["issues"] = sorted(set(held["issues"]) | set(item["issues"]))
    return list(items.values())


def _item(row, kind, refs):
    return {
        "clickup_id": row["id"],
        "kind": kind,
        "name": row.get("name"),
        "url": row.get("url"),
        "issues": sorted(refs),
    }


# ---------------------------------------------------------------- the action of one old item
def item_action(item, outcomes, row, children, closing):
    """``(action word, reason)`` of one old item: ``close``, ``comment``, ``already-correct`` or ``leave``.

    ``outcomes`` maps a story ref to its review row; ``row`` is the live task; ``children`` are the live rows of
    its subtasks; ``closing`` is the set of ids this run closes (they count as closed for a parent).
    A task that is closed already only gets the comment, and nothing when the comment of this iteration is there
    already (``row["synced"]``). Reassigning an old item is not offered.
    """
    keys = [k for k in item["issues"] if k in outcomes]
    if item["kind"] == "task" and not keys:
        return "leave", "none of its stories is in the previous iteration any more"
    unsettled = [
        k for k in keys if outcomes[k]["unresolved"]
    ]  # a feature too, never closed over one
    if unsettled:
        return "leave", "not settled: " + ", ".join(unsettled)
    if row.get("closed"):
        if row.get("synced"):
            return (
                "already-correct",
                "already closed live and this iteration's comment is there",
            )
        return "comment", "already closed live: the comment only, no status change"
    open_ones = [c for c in children if not c.get("closed") and c["id"] not in closing]
    if item["kind"] == "feature" and not children:
        return "leave", "its subtasks were not found"
    if (
        open_ones
    ):  # a task that is also a parent waits for its own subtasks like a feature
        return (
            "leave",
            f"{len(open_ones)} of its {len(children)} subtasks are still open",
        )
    if item["kind"] == "feature":
        return "close", "its subtasks all read closed, so it closes last"
    return "close", "every story has an outcome"


# ---------------------------------------------------------------- the review
def review(previous, plan, github, rows, items, people):
    """The whole review: ``stories`` (one row per story of the union of both plans and the old items' issues),
    ``items`` (one row per old item, tasks first and features last) and ``counts``.

    ``previous``: the previous stories (``ref``, ``number``, ``owner``, ``title``). ``plan``: the plan projection.
    ``github``: ``{ref: issue dict | "failed"}``. ``rows``: the live task rows. ``items``: ``old_items``'s answer.
    ``people``: ``{person id: {"clickup_user_id", "names"}}``.
    """
    by_id = {r["id"]: r for r in rows}
    plan_task = {ref: t for t in plan["tasks"] for ref in t["stories"]}
    prev_by_ref = {s["ref"]: s for s in previous}
    titles = {s["ref"]: s["title"] for s in plan["stories"]}
    union = list(
        dict.fromkeys(
            [*prev_by_ref, *(r for i in items for r in i["issues"]), *plan_task]
        )
    )
    task_items = [i for i in items if i["kind"] == "task"]
    holder = {}
    for item in task_items:
        for ref in item["issues"]:
            holder.setdefault(ref, item)
    stories, outcomes = [], {}
    for ref in union:
        item, prev = holder.get(ref), prev_by_ref.get(ref) or {}
        owner_row = by_id.get(item["clickup_id"]) if item else None
        who = previous_person(owner_row, [prev.get("owner")], people)
        task = plan_task.get(ref)
        answer = github.get(ref) if isinstance(github.get(ref), dict) else None
        story = {
            "ref": ref,
            "in_previous": ref in prev_by_ref or item is not None,
            "in_plan": task is not None,
            "plan_person": task["person"] if task else None,
            "previous_person": who,
        }
        word, why = outcome(story, answer)
        row = {
            **story,
            "title": titles.get(ref) or prev.get("title") or "",
            "owner": prev.get("owner"),
            "old_item": item["clickup_id"] if item else None,
            "new_task": task["id"] if task else None,
            "new_task_feature": task["feature"] if task else None,
            "word": word,
            "reason": REASONS[why],
            "unresolved": word in UNRESOLVED,
            "destination": None,
        }
        if why == "moved":
            moved = answer.get("number")
            number = (
                moved
                if isinstance(moved, int)
                else prev.get("number") or ref.rsplit("#", 1)[1]
            )
            row["destination"] = f"{answer['repository']}#{number}"
        stories.append(row)
        outcomes[ref] = row
    closing, rows_out = set(), []

    def depth(
        item,
    ):  # a task under another task is settled first, so its parent can read it closed
        steps, parent = 0, by_id[item["clickup_id"]].get("parent")
        while parent in by_id and steps < 20:
            steps, parent = steps + 1, by_id[parent].get("parent")
        return steps

    task_items.sort(key=depth, reverse=True)
    for item in task_items + [i for i in items if i["kind"] == "feature"]:
        live = by_id[item["clickup_id"]]
        kids = [r for r in rows if r.get("parent") == item["clickup_id"]]
        word, why = item_action(item, outcomes, live, kids, closing)
        if word == "close":
            closing.add(item["clickup_id"])
        rows_out.append(
            {
                **item,
                "action": word,
                "reason": why,
                "already_closed": bool(live.get("closed")),
            }
        )
    counts = {}
    for row in stories:
        counts[row["word"]] = counts.get(row["word"], 0) + 1
    return {
        "stories": stories,
        "items": rows_out,
        "counts": counts,
        "unresolved": [r["ref"] for r in stories if r["unresolved"]],
    }


# ---------------------------------------------------------------- hand-made tasks
def handmade(rows, claimed_ids, people_ids, previous_assignee_ids, refs):
    """The tasks of the list that are neither a wanted item nor an old item.

    A task is ``related`` to the iteration when it sits under a claimed task (at any depth the listing shows),
    links a story of either plan, or is open and assigned to a person of the team (or to someone who held an old
    item). Only a related task gets offers (``comment`` and ``close``, each with an id ``h-01``, ``h-02`` ...);
    the others are listed by name as left alone.
    """
    claimed = {str(i) for i in claimed_ids}
    by_id = {r["id"]: r for r in rows}
    known = set(people_ids) | set(previous_assignee_ids)
    wanted = set(refs)
    related, others, number = [], [], 0
    for row in rows:
        if row["id"] in claimed:
            continue
        parent, seen, under = row.get("parent"), set(), False
        while parent and parent not in seen:
            under = under or parent in claimed
            seen.add(parent)
            parent = (by_id.get(parent) or {}).get("parent")
        links = [r for r in row.get("links") or [] if r in wanted]
        if under:
            why = "it sits under an item of the previous iteration"
        elif links:
            why = "it links a story of one of the two plans"
        elif not row.get("closed") and known & set(assignee_ids(row)):
            why = "it is open and assigned to a person of the team"
        else:
            others.append(
                {"id": row["id"], "name": row.get("name"), "url": row.get("url")}
            )
            continue
        offers = []
        for action in ("comment", "close"):
            number += 1
            offers.append({"id": f"h-{number:02d}", "action": action})
        related.append(
            {
                "id": row["id"],
                "name": row.get("name"),
                "url": row.get("url"),
                "why": why,
                "closed": bool(row.get("closed")),
                "offers": offers,
            }
        )
    return {"related": related, "others": others}
