"""The preview of step S4 (design sections 8, 9, 5.4 and 10.5): the create rows, the change rows, the hand-made offers
and the text of the three owner files. Pure: no file, no network, no clock. ``iterclick.py`` reads the run folder and
passes everything in; this module returns values. Standard library and sibling ``lib`` modules only.

``build(p)`` takes one dict ``p`` (every key is read, none is written):

* ``run``: the run id. ``config``: the team file. ``plan``: the plan projection. ``facts``: ``facts.json``.
* ``desired``, ``rollover``, ``handmade``: the three files ``derive`` wrote. ``rows``: ``{ClickUp id: snapshot row}`` of the
  read generation ``desired`` names. ``rendered``: ``{item key as JSON: texts.render answer}``.
* ``templates``: ``{file name: text}`` of the five class B templates of this module. ``mapped_people``: ``{item key as JSON:
  person id}`` of the run's iteration mapping. ``duplicates``: ``[{"item_key", "clickup_id"}]``, the tasks of the run's
  mapping that carry an item's recovery line, were not adopted and are not closed yet.
* ``previous``: ``{"key", "title", "list_id", "from", "escalation"}`` of the previous iteration (``key`` None when there is
  none). ``pending``: ``[{"verb", "method", "path", "row", "note"}]``, each read still UNVERIFIED in ``data/api-surface.json``.
  ``scope``: the list ids the snapshot searched.

It returns ``preview`` (``preview.json``), ``changes`` (``changes.json``), ``handmade`` (``handmade.json`` with the full
comment of each offer), ``docs`` (``preview.md``, ``rollover.md`` and ``handmade.md``, each still holding the marker of its
approval-lines block: ``with_codes`` puts the code lines in), ``parts`` (how many rows each of the three approval kinds
has) and ``counts``. Nothing that changes per generation is in any of them, so a rebuild with nothing new is byte-identical.

Decisions made here and not in the design (each is also a line of ``deviations.md``): a skill-made item is ``unchanged``
unless its issue set, its person or its name differs (design 7 names those three); a feature item of an imported
iteration never compares issues (the receipt holds none for it); the mapped person comes from the iteration's
``mapping.json``; a person change is an ``update-text`` row only, because ``reassign`` is not offered in this version.
"""

import hashlib
import json
import re

from lib import rollover, state, texts

CODE_MARKER = "{{CODE_LINES}}"
_MARKER = re.compile(r"\{\{([A-Z_]+)\}\}")
_TOKEN = re.compile(r"<link of (\[[^\]]*\])>")
TIME_LINE = "Time logged on this task stays here."
RULE_WORDS = {
    1: "you gave a handled ruling",
    2: "you decided it",
    3: "GitHub could not be read, or the repository is not known",
    4: "GitHub shows it moved to another repository",
    5: "closed on GitHub as a duplicate",
    6: "closed on GitHub as completed",
    7: "closed on GitHub as not planned",
    8: "closed on GitHub with no usable reason, so it needs a decided ruling",
    9: "open, in both plans, with the same person",
    10: "open, in both plans, with another person",
    11: "open, only in the new plan",
    12: "open, only in the previous plan",
}
HOW_PHRASES = {
    "duplicate": ("a duplicate of {}", "closed on GitHub as a duplicate"),
    "replaced": ("replaced by {}", "replaced by another issue"),
    "merged-into": ("merged into {}", "merged into another issue"),
    "split-into": ("split into {}", "split into other issues"),
    "moved": ("moved to {}", "moved to another repository"),
}


RELATED = {
    "parent": "it sits under an item of the previous iteration",
    "link": "it links a story of one of the two plans",
    "assignee": "it is open and assigned to a person of the team",
}


def plural(count, one, many=None):
    return f"{count} {one if count == 1 else (many or one + 's')}"


def _sentence(text):
    """A reason as the first words of a sentence."""
    return text[:1].upper() + text[1:]


def _bad(message):
    return state.StateError(state.STATE_INVALID, message)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def one_line(text):
    """A name written by another person, on one line: runs of white space become one space."""
    return " ".join(str(text if text is not None else "").split())


def fill(template, values, later=()):
    """Fill every ``{{NAME}}`` of ``template`` in one pass. The markers must be exactly ``values`` and ``later``.

    A marker named in ``later`` is left as it is (the approval-lines block is filled once the codes are known)."""
    found = set(_MARKER.findall(template))
    if found != set(values) | set(later):
        raise texts.TextError(
            texts.UNEXPECTED,
            f"template markers {sorted(found)} differ from {sorted(set(values) | set(later))}",
        )
    return _MARKER.sub(lambda m: values.get(m.group(1), m.group(0)), template)


def with_codes(text, lines):
    """Put the code lines in the one block of an owner file (the last marker: nothing follows the block)."""
    head, marker, tail = text.rpartition(CODE_MARKER)
    if not marker:
        raise texts.TextError(texts.UNEXPECTED, "an owner file has no code marker")
    return head + lines + tail


# ---------------------------------------------------------------- the texts of the items
def read_blocks(filled, desired):
    """``{item key as JSON: {"what_why", "acceptance"}}`` of a filled ``texts.md`` (its first line ``Status: complete``).

    ``acceptance`` is the lines without their leading ``- `` (empty for a feature item). The filled file must be the stub of
    ``desired`` with each marker replaced: anything else says S3 is not done for these items."""
    done = "Status: complete"
    if not filled.startswith(done):
        raise _bad("texts.md is not complete: run texts --check first")
    items = desired["items"]
    parts = texts._fragments(
        "Status: incomplete" + filled[len(done) :], texts.make_stub(desired)
    )
    if parts is None or len(parts) != 2 * len(items):
        raise _bad("texts.md is not the filled stub of desired.json: run texts again")
    found = {}
    for item, (what, acceptance) in zip(items, zip(parts[::2], parts[1::2])):
        lines = (
            [ln[2:] for ln in acceptance.split("\n")] if item["kind"] == "task" else []
        )
        found[json.dumps(item["key"])] = {"what_why": what, "acceptance": lines}
    return found


def render_items(desired, blocks, shown, templates):
    """``{item key as JSON: render answer}``; the rendered name must be the name ``derive`` recorded."""
    out = {}
    for item in desired["items"]:
        key = json.dumps(item["key"])
        out[key] = texts.render(item, blocks[key], shown, templates[item["kind"]])
        if out[key]["name"] != item["name"]:
            raise _bad(f"the text of {key} renders another name than desired.json")
    return out


def create_body(item, rendered):
    """The exact ClickUp create body of an item, without ``parent`` (the push adds it from the mapping)."""
    fields = item["fields"]
    department = fields["department"]
    return {
        "name": rendered["name"],
        "markdown_description": rendered["markdown_description"],
        "status": fields["status"],
        "priority": fields["priority"],
        "tags": fields["tags"],
        "due_date": fields["due_ms"],
        "assignees": fields["assignees"],
        "custom_fields": [
            {"id": department["field_id"], "value": department["option_id"]}
        ],
    }


# ---------------------------------------------------------------- comments (design 8 and 9)
def _ref_text(ref):
    owner_repo, _, number = ref.rpartition("#")
    return f"{owner_repo} #{number}"


def _how_text(row):
    with_dest, without = HOW_PHRASES[row["how"]]
    return with_dest.format(row["destination"]) if row["destination"] else without


def story_line(row, iteration, names, approver):
    """The line of one story in an old item's comment (design 8, "What each outcome writes"), or None for a story with
    no line (``newly-planned``, ``unclear``, ``unknown``)."""
    word, ref = row["word"], row.get("ref")
    if not ref:
        return None
    head = _ref_text(ref)
    if word == "done":
        return f"{head}: done (closed on GitHub)."
    if word == "cancelled":
        by = (
            f"decided by {approver}"
            if row["rule"] == 2
            else "closed on GitHub as not planned"
        )
        return f"{head}: cancelled ({by})."
    if word == "rolled-over-unchanged":
        return f"{head}: continues in {iteration} on {row['link']}."
    if word == "rolled-over-reassigned":
        who = names.get(row["plan_person"]) or row["plan_person"]
        return f"{head}: continues in {iteration} with {who} on {row['link']}."
    if word == "dropped":
        return f"{head}: still open on GitHub and not planned for {iteration}."
    if word == "handled-elsewhere":
        return f"{head}: {_how_text(row)}."
    return None


def _join(parts):
    parts = list(parts)
    if len(parts) < 2:
        return "".join(parts)
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def comment(templates, lines, kind, task_id, iteration_key):
    """``{"text", "sha256", "marker"}`` of a comment built from ``templates["close-comment.md"]``."""
    marker = f"Sync record: {iteration_key} {kind} {task_id}"
    text = fill(
        templates["close-comment.md"],
        {"STORY_LINES": "\n".join(lines), "MARKER": marker},
    ).removesuffix("\n")
    return {"text": text, "sha256": sha(text), "marker": marker}


def parent_comment(templates, iteration, count, new_iteration, links, task_id, key):
    marker = f"Sync record: {key} close {task_id}"
    closed = f"{count} task is closed" if count == 1 else f"{count} tasks are closed"
    continues = (
        f"open work continues in {new_iteration} on {_join(links)}."
        if links
        else f"none of its work continues in {new_iteration}."
    )
    text = fill(
        templates["parent-close-comment.md"],
        {
            "ITERATION": iteration,
            "TASKS_CLOSED": closed,
            "CONTINUES": continues,
            "MARKER": marker,
        },
    ).removesuffix("\n")
    return {"text": text, "sha256": sha(text), "marker": marker}


# ---------------------------------------------------------------- the build
class _World:
    """What the writers below share: the lookups of one preview."""

    def __init__(self, p):
        self.p = p
        self.plan, self.config, self.desired = p["plan"], p["config"], p["desired"]
        self.names = {x["id"]: x["name"] for x in self.plan["people"]}
        self.by_user = {
            e["clickup_user_id"]: self.names.get(pid, pid)
            for pid, e in self.config["people"].items()
        }
        self.items = self.desired["items"]
        self.by_key = {json.dumps(i["key"]): i for i in self.items}
        self.stories = {r["key"]: r for r in p["rollover"]["stories"]}
        self.old = {r["clickup_id"]: r for r in p["rollover"]["items"]}
        self.task_key = {
            t["id"]: ["task", t["feature"], t["person"]] for t in self.plan["tasks"]
        }
        self.rows = p["rows"]
        self.approver = self.names.get(self.config["approver"], self.config["approver"])
        self.writer = self.names.get(self.config["writer"], self.config["writer"])
        self.iteration = self.plan["title"]
        self.prev_title = (p["previous"].get("title")) or self.iteration
        self.creates = {}  # item key as JSON -> action id of its create row

    def person(self, uid):
        return self.by_user.get(uid, f"ClickUp user {uid}")

    def link(self, name, url):
        return f"{one_line(name)} ({url})" if url else one_line(name)

    def show(self, text):
        """The text of a comment as the owner reads it: a link token becomes the task's url, or says it comes later."""

        def put(match):
            key = match.group(1)
            item = self.by_key.get(key)
            mapped = (item or {}).get("mapping") or {}
            if mapped.get("url") and mapped.get("state") == "verified":
                return mapped["url"]
            if item is None:
                return "the new task (link added when the task exists)"
            if item["kind"] == "task":
                return f"{item['person']}'s new task for {item['feature']} (link added when the task exists)"
            return (
                f"the new item for {item['feature']} (link added when the task exists)"
            )

        return _TOKEN.sub(put, text)

    def requires(self, text):
        """The create rows a comment's link tokens name."""
        found = []
        for key in _TOKEN.findall(text):
            row = self.creates.get(key)
            if row and row not in found:
                found.append(row)
        return found


def _seen(row):
    return {
        "status": row["status"],
        "assignee_ids": row["assignee_ids"],
        "name": row["name"],
        "parent_clickup_id": row["parent"],
        "desc_sha256": row["description_sha256"],
    }


def _decide(world, item):
    """``(kind, detail)`` of one desired item: ``create``, ``unchanged``, ``update``, ``edited``, ``gone``, ``unsettled``,
    or ``off`` (a create or an update that the team file switches off)."""
    kind, detail = _classify(world, item)
    if kind in ("create", "update") and not item["planned"]:
        return "off", kind
    return kind, detail


def _classify(world, item):
    mapping = item["mapping"]
    if mapping is None:
        return "create", None
    if mapping["state"] in ("missing", "inaccessible"):
        return "gone", mapping["state"]
    row = world.rows.get(str(mapping["clickup_id"])) if mapping["clickup_id"] else None
    if (
        mapping["state"] != "verified"
        or row is None
        or row["read"] not in ("listed", "direct")
    ):
        return "unsettled", mapping["state"] if mapping[
            "state"
        ] != "verified" else "not read"
    person = world.p["mapped_people"].get(json.dumps(item["key"]))
    skill = mapping["origin"] == "skill"
    why = []
    if item["kind"] == "task" or skill:
        added = sorted(set(item["issues"]) - set(mapping["issues"]))
        removed = sorted(set(mapping["issues"]) - set(item["issues"]))
        if added or removed:
            why.append(
                "its issues changed"
                + (f" (added {', '.join(added)})" if added else "")
                + (f" (removed {', '.join(removed)})" if removed else "")
            )
    if person != item["person_id"]:
        was = world.names.get(person, person or "nobody")
        why.append(f"its person changed from {was} to {item['person'] or 'nobody'}")
    if skill and mapping["name"] != item["name"]:
        why.append("its name changed")
    if not why:
        return "unchanged", None
    live, held = row["description_sha256"], mapping["live_desc_sha256"]
    if held is not None and live != held:
        return "edited", "; ".join(why)
    return "update", "; ".join(why)


def build(p):
    world = _World(p)
    config, desired, rollover_ = world.config, world.desired, p["rollover"]
    templates, rendered, run = p["templates"], p["rendered"], p["run"]
    own_key = desired["iteration"]["key"]
    prev = p["previous"]
    no_push = bool(desired["no_push"])

    # ---- the decision per item, and the create rows
    kinds = {}
    for item in world.items:
        kinds[json.dumps(item["key"])] = _decide(world, item)
    create_rows, unchanged = [], []
    for item in world.items:
        key = json.dumps(item["key"])
        kind, _ = kinds[key]
        if kind == "create":
            world.creates[key] = f"p-{len(create_rows) + 1:02d}"
            create_rows.append(item)
        elif kind == "unchanged":
            unchanged.append(item["key"])
    preview_rows = []
    for item in create_rows:
        key = json.dumps(item["key"])
        parent = json.dumps(item["parent_key"]) if item["parent_key"] else None
        preview_rows.append(
            {
                "action": world.creates[key],
                "item_key": item["key"],
                "kind": item["kind"],
                "parent_key": item["parent_key"],
                "requires": [world.creates[parent]] if parent in world.creates else [],
                "issues": item["issues"],
                "recovery_line": item["fixed"]["recovery_line"],
                "body": create_body(item, rendered[key]),
            }
        )
    preview = {
        "v": 1,
        "run": run,
        "list_id": config["list_id"],
        "due_ms": desired["due_ms"],
        "unchanged": unchanged,
        "rows": preview_rows,
    }

    # ---- the change rows, in the order the rollover step works: updates, old tasks, tasks made twice, parents
    draft = []
    for item in world.items:
        key = json.dumps(item["key"])
        kind, why = kinds[key]
        if kind != "update":
            continue
        live = world.rows[str(item["mapping"]["clickup_id"])]
        draft.append(
            {
                "task_id": str(item["mapping"]["clickup_id"]),
                "item_key": item["key"],
                "iteration_key": own_key,
                "kind": "update-text",
                "list": live["list"],
                "seen": _seen(live),
                "new": {
                    "name": rendered[key]["name"],
                    "markdown_description": rendered[key]["markdown_description"],
                },
                "comment": None,
                "_text": "",
                "_why": why,
                "_added": set(item["issues"]) - set(item["mapping"]["issues"]),
                "_removed": set(item["mapping"]["issues"]) - set(item["issues"]),
            }
        )
    old_plain = [
        r for r in rollover_["items"] if r["kind"] not in rollover.PARENT_KINDS
    ]
    old_parents = [r for r in rollover_["items"] if r["kind"] in rollover.PARENT_KINDS]
    iteration = world.iteration

    def old_row(row, text_lines, kind):
        live = world.rows[str(row["clickup_id"])]
        built = comment(templates, text_lines, kind, row["clickup_id"], own_key)
        return live, built

    for row in old_plain:
        if row["action"] not in ("close", "comment"):
            continue
        lines = [
            ln
            for k in row["lines"]
            if (
                ln := story_line(
                    world.stories[k], iteration, world.names, world.approver
                )
            )
        ]
        live, built = old_row(row, lines, row["action"])
        draft.append(
            {
                "task_id": str(row["clickup_id"]),
                "item_key": row["item_key"],
                "iteration_key": prev["key"],
                "kind": row["action"],
                "list": live["list"],
                "seen": _seen(live),
                "new": {"status": config["status_closed"]}
                if row["action"] == "close"
                else {},
                "comment": built,
                "_text": built["text"],
                "_old": str(row["clickup_id"]),
            }
        )
    for dup in p["duplicates"]:
        live = world.rows.get(str(dup["clickup_id"]))
        if live is None or live["read"] not in ("listed", "direct"):
            continue
        token = f"<link of {json.dumps(dup['item_key'])}>"
        built = comment(
            templates,
            [f"This task was made twice; the work is tracked on {token}."],
            "close",
            dup["clickup_id"],
            own_key,
        )
        draft.append(
            {
                "task_id": str(dup["clickup_id"]),
                "item_key": dup["item_key"],
                "iteration_key": own_key,
                "kind": "close-duplicate",
                "list": live["list"],
                "seen": _seen(live),
                "new": {"status": config["status_closed"]},
                "comment": built,
                "_text": built["text"],
            }
        )
    for row in old_parents:
        if row["action"] not in ("close", "comment"):
            continue
        cid = str(row["clickup_id"])
        children = [
            r
            for r in world.rows.values()
            if r.get("parent") == cid and r["read"] in ("listed", "direct")
        ]
        child_ids = {c["id"] for c in children}
        links = []
        for story in rollover_["stories"]:
            if (
                str(story["old_item"]) in child_ids
                and story["link"]
                and story["link"] not in links
            ):
                links.append(story["link"])
        live = world.rows[cid]
        built = parent_comment(
            templates, world.prev_title, len(children), iteration, links, cid, own_key
        )
        draft.append(
            {
                "task_id": cid,
                "item_key": row["item_key"],
                "iteration_key": prev["key"],
                "kind": row["action"],
                "list": live["list"],
                "seen": _seen(live),
                "new": {"status": config["status_closed"]}
                if row["action"] == "close"
                else {},
                "comment": built,
                "_text": built["text"],
                "_old": cid,
                "_children": child_ids,
            }
        )
    for number, row in enumerate(draft, 1):
        row["action"] = f"r-{number:02d}"
    by_old = {r["_old"]: r["action"] for r in draft if "_old" in r}
    for row in draft:
        need = world.requires(row["_text"])
        if row["kind"] == "update-text":
            for other in draft:
                if (
                    other is not row
                    and other["kind"] == "update-text"
                    and row["_added"] & other["_removed"]
                ):
                    need.append(other["action"])
        need += sorted(by_old[c] for c in row.get("_children", ()) if c in by_old)
        row["requires"] = need
    changes_rows = [
        {k: v for k, v in row.items() if not k.startswith("_")} for row in draft
    ]
    changes = {"v": 1, "run": run, "rows": changes_rows}

    # ---- the hand-made offers, each with its full comment
    handmade, offers = _handmade(world, templates, own_key)

    parts = {
        "push": 0 if no_push else len(preview_rows),
        "rollover": len(changes_rows),
        "handmade": offers,
    }
    context = {
        "world": world,
        "kinds": kinds,
        "create_rows": create_rows,
        "preview_rows": preview_rows,
        "draft": draft,
        "handmade": handmade,
        "no_push": no_push,
    }
    docs = {
        "preview.md": _preview_md(p, context, templates),
        "rollover.md": _rollover_md(p, context, templates),
        "handmade.md": _handmade_md(p, context, templates),
    }
    counts = {
        "items": len(world.items),
        "creates": len(preview_rows),
        "unchanged": len(unchanged),
        "updates": sum(1 for r in draft if r["kind"] == "update-text"),
        "changes": len(changes_rows),
        "handmade": offers,
        "findings": context["findings"],
    }
    return {
        "preview": preview,
        "changes": changes,
        "handmade": handmade,
        "docs": docs,
        "parts": parts,
        "counts": counts,
    }


# ---------------------------------------------------------------- hand-made tasks (design 9)
def _handmade(world, templates, own_key):
    """``handmade.json`` with a comment on every offer; the count of offers. The description never appears."""
    given = world.p["handmade"]
    iteration, name = world.iteration, world.approver
    prev_title = world.prev_title
    rows, offers = [], 0
    for row in given["handmade"]:
        new = dict(row)
        if row.get("offers"):
            made = []
            for offer in row["offers"]:
                lines = [
                    ln
                    for ref in row["issues"]
                    if (story := world.stories.get(ref))
                    and (ln := story_line(story, iteration, world.names, name))
                ]
                if not lines:
                    lines = [
                        f"This task is closed as part of the review of {prev_title}, approved by {name}."
                        if offer["action"] == "close"
                        else f"This task was reviewed with {prev_title}; nothing was changed on it."
                    ]
                made.append(
                    {
                        "id": offer["id"],
                        "action": offer["action"],
                        "comment": comment(
                            templates, lines, offer["action"], row["task_id"], own_key
                        ),
                    }
                )
            new["offers"] = made
            offers += len(made)
        rows.append(new)
    return {**given, "handmade": rows}, offers


# ---------------------------------------------------------------- the owner files
def _premises(world, p):
    desired, facts, config = world.desired, p["facts"], world.config
    listing = facts.get("list") or {}
    shown = {
        "end": desired["iteration"]["end"],
        "due_local_time": config["due_local_time"],
        "time_zone": world.plan["time_zone"],
    }
    prev = p["previous"]
    if prev.get("list_id") is None:
        same = "The previous iteration's list is not known, so the two lists are not compared."
    elif prev["list_id"] == config["list_id"]:
        same = "This list is the same list as the previous iteration's."
    else:
        same = f"This list is not the previous iteration's list (that was list {prev['list_id']})."
    lists = ", ".join(desired_scope(p))
    return "\n".join(
        [
            f"- Target list: {one_line(listing.get('name') or 'name not returned')} (list id {config['list_id']}, folder id {config['folder_id']}).",
            f"- {same}",
            f"- Iteration: {one_line(world.iteration)}, {desired['iteration']['start']} to {desired['iteration']['end']}. Every item is due {texts._due_words(shown)}.",
            f"- The skill keeps its records in the state folder {facts.get('state_root') or config['state_root']}.",
            f"- This run sees only the tasks that the ClickUp user {one_line(world.writer)} can see, in the lists {lists}; a private task, or one in another list, is in no check. It assumes that no automation on these lists changes tasks when this run closes or changes one.",
            '- Every item ends with one line that starts "Sync reference". The skill uses it to find an item again if a create is cut short. Do not edit or delete it.',
        ]
    )


def desired_scope(p):
    return [str(i) for i in p["scope"]]


def _closed_note(world, item, closed):
    """The line above a task's rendering when one of its issues is already closed on GitHub (design 8)."""
    done = [c["story"] for c in closed if world.task_key.get(c["task"]) == item["key"]]
    if not done:
        return None
    return (
        f"Already closed on GitHub: {', '.join(done)}. The plan lists an issue that is already closed on GitHub; "
        "refresh the planning run before you approve the push."
    )


def _item_line(item):
    return f"{one_line(item['name'])}"


def _creates_part(p, c):
    world, closed = c["world"], c["world"].p["rollover"]["closed_planned"]
    rows = c["preview_rows"]
    features = sum(1 for r in rows if r["kind"] == "feature")
    kept_count = sum(1 for k, _ in c["kinds"].values() if k == "unchanged")
    out = [
        f"{plural(len(rows), 'item')} to create ({plural(features, 'feature item')} and {plural(len(rows) - features, 'task item')}); "
        f"{kept_count} already in ClickUp and left as {'it is' if kept_count == 1 else 'they are'}.",
        "Reassign is not offered in this version: an existing task keeps its assignees.",
    ]
    if closed:
        many = len(closed) != 1
        out.append(
            f"{plural(len(closed), 'planned issue')} {'are' if many else 'is'} already closed on GitHub. "
            f"The plan is stale for {'them' if many else 'it'}: refresh the planning run "
            "(/sc:iteration-plan --resume <plan run id> --refresh) before you approve the push. Until the rollover is applied, "
            "a carried story may be linked from both its old open item and its new task."
        )
    if c["no_push"]:
        out.append(
            "No push line is offered while a finding in part 4 is open, so nothing below can be sent yet."
        )
    for row in rows:
        item = world.by_key[json.dumps(row["item_key"])]
        text = world.p["rendered"][json.dumps(row["item_key"])]["text"]
        under = f", under row {row['requires'][0]}" if row["requires"] else ""
        out.append(f"\nRow {row['action']}: create a {item['kind']} item{under}.")
        note = _closed_note(world, item, closed)
        if note:
            out.append(note)
        out.append("\n" + text.rstrip("\n"))
    kept = [
        i for i in world.items if c["kinds"][json.dumps(i["key"])][0] == "unchanged"
    ]
    if kept:
        out.append("\nAlready in ClickUp and unchanged:")
        out += [
            f"- {world.link(i['name'], (i['mapping'] or {}).get('url'))}" for i in kept
        ]
    return "\n".join(out)


def _rollover_part(p, c):
    world, draft = c["world"], c["draft"]
    rollover_ = p["rollover"]
    counts = rollover_["counts"]
    said = ", ".join(f"{k} {counts[k]}" for k in sorted(counts)) or "none"
    previous = p["previous"]["key"]
    tally = {}
    for r in draft:
        tally[r["kind"]] = tally.get(r["kind"], 0) + 1
    left = [
        r for r in rollover_["items"] if r["action"] in ("leave", "already-correct")
    ]
    out = [
        f"Previous iteration: {previous or 'none'}. Stories reviewed: {len(rollover_['stories'])} ({said}).",
        f"Old items: {len(rollover_['items'])}; changes planned: "
        + (", ".join(f"{n} {k}" for k, n in sorted(tally.items())) or "none")
        + f"; left as they are: {len(left)}.",
        "Each old item's action and full comment is in rollover.md.",
    ]
    for r in draft:
        out.append(
            f"- {r['action']} {r['kind']}: {world.link(_name_of(world, r), _url_of(world, r))}"
        )
    return "\n".join(out)


def _name_of(world, row):
    live = world.rows.get(row["task_id"]) or {}
    return live.get("name") or row["task_id"]


def _url_of(world, row):
    return (world.rows.get(row["task_id"]) or {}).get("url")


def _handmade_part(p, c):
    world = c["world"]
    related = [r for r in c["handmade"]["handmade"] if r["related"]]
    others = c["handmade"]["others"]
    out = [
        f"{plural(len(related), 'hand-made task')} {'relates' if len(related) == 1 else 'relate'} to this iteration; "
        f"{len(others)} other{'' if len(others) == 1 else 's'} {'is' if len(others) == 1 else 'are'} left alone. "
        "The full list is in handmade.md."
    ]
    for r in related:
        ids = ", ".join(f"{o['id']} {o['action']}" for o in r["offers"])
        out.append(
            f"- {world.link(r['name'], r['url'])}: {RELATED[r['related']]}. Offered: {ids}."
        )
    return "\n".join(out)


def _findings(p, c):
    """The lines of part 4 and their count. ``Pending`` reads are listed after the count."""
    world, desired = c["world"], p["desired"]
    lines = []
    prev = p["previous"]
    if prev.get("from") == "not-named":
        lines.append(f"- {prev.get('escalation')}")
    for f in desired["findings"]:
        key = json.dumps(f["item_key"])
        name = _item_line(world.by_key[key]) if key in world.by_key else key
        if f.get("code") == "E-CLK-AMBIGUOUS":
            tasks = "; ".join(world.link(t["name"], t["url"]) for t in f["tasks"])
            lines.append(
                f"- Two or more tasks carry the recovery line of {name}: {tasks}. A ruling `adopt {key} <task id>` would keep one; rulings are not built in this version."
            )
        elif f.get("code") == "E-CLK-UNMAPPED-MATCH":
            t = f["task"]
            lines.append(
                f"- A task looks like {name} and no record names it: {world.link(t['name'], t['url'])} (found by {f['found_by']}). "
                f"Add the receipt that made it to receipt_imports in the team file, or give the ruling `adopt {key} {t['clickup_id']}`."
            )
        else:
            lines.append(
                f"- The ruling for {name} names task {f['clickup_id']}, which is not in the listing."
            )
    lost = {
        json.dumps(r["item_key"])
        for r in desired["reconcile"]
        if r["outcome"] == "unknown"
    }
    named = {json.dumps(f["item_key"]) for f in desired["findings"]}
    for item in world.items:
        key = json.dumps(item["key"])
        kind, detail = c["kinds"][key]
        mapped = item["mapping"] or {}
        where = world.link(item["name"], mapped.get("url"))
        if key in lost or key in named:  # said once, with its own finding
            continue
        if kind == "gone":
            how = "not found" if detail == "missing" else "refused"
            lines.append(
                f"- {where} (ClickUp id {mapped.get('clickup_id')}): its read answered {how}. The skill keeps its record and creates nothing in its place; "
                "a replacement needs a recreate ruling, which is not built in this version."
            )
        elif kind == "unsettled":
            lines.append(
                f"- {where}: its record says {detail}, so it is neither created nor changed here."
            )
        elif kind == "edited":
            lines.append(
                f"- {where}: {detail}, but its text was edited by hand; the text is left as it is and no change is planned."
            )
        elif kind == "off":
            lines.append(
                f"- {one_line(item['name'])}: not planned, because its kind of write is switched off in the team file."
            )
    for r in desired["reconcile"]:
        if r["outcome"] == "unknown":
            s = r["search"]
            key = json.dumps(r["item_key"])
            name = _item_line(world.by_key[key]) if key in world.by_key else key
            lines.append(
                f"- {name}: a create was sent and no answer was seen. The search of lists {', '.join(str(i) for i in s['scope'])} found "
                f"{s['matches']} tasks with its recovery line and {s['candidates']} with the same name and parent. It is not created again; "
                "a recreate ruling would be needed, and rulings are not built in this version."
            )
    unresolved = p["rollover"]["unresolved"]
    if unresolved:
        lines.append(
            f"- {len(unresolved)} stories cannot be settled yet (unclear or unknown); their old items are left open. They are listed in rollover.md."
        )
    for w in p["rollover"].get("warnings") or []:
        lines.append(f"- {one_line(w)}")
    for d in p["duplicates"]:
        live = world.rows.get(str(d["clickup_id"]))
        if live is None or live["read"] not in ("listed", "direct"):
            lines.append(
                f"- Task {d['clickup_id']}, made twice, is not in the listing, so no close is planned for it."
            )
    return lines


def _pending(p):
    return [
        f"- Not yet checked against live ClickUp: the {x['verb']} step reads {x['method']} {x['path']} ({x['row']}). {x['note']}"
        for x in p["pending"]
    ]


def _findings_part(p, c):
    lines = c["finding_lines"]
    out = lines or ["No findings."]
    pending = _pending(p)
    if pending:
        out += [
            "",
            "Facts still unverified (the live read probe has not been run):",
        ] + pending
    return "\n".join(out)


def _preview_md(p, c, templates):
    world = c["world"]
    c["finding_lines"] = _findings(p, c)
    c["findings"] = len(c["finding_lines"])
    return fill(
        templates["preview.md"],
        {
            "ITERATION": one_line(world.iteration),
            "RUN": p["run"],
            "PREMISES": _premises(world, p),
            "CREATES": _creates_part(p, c),
            "ROLLOVER": _rollover_part(p, c),
            "HANDMADE": _handmade_part(p, c),
            "FINDINGS": _findings_part(p, c),
        },
        later=("CODE_LINES",),
    )


def _story_lines(world, p):
    out = []
    for row in p["rollover"]["stories"]:
        ref = row["ref"]
        head = (
            _ref_text(ref)
            if ref
            else f"Issue number {row['number']} (no repository known)"
        )
        old = world.old.get(row["old_item"])
        old_text = world.link(old["name"], old["url"]) if old else "no old item"
        task = world.task_key.get(row["new_task"])
        new_item = world.by_key.get(json.dumps(task)) if task else None
        new_text = (
            f"{new_item['person']}'s task in {new_item['feature']}"
            if new_item
            else "none"
        )
        line = f"- {head}: {row['word']} (rule {row['rule']}: {RULE_WORDS[row['rule']]}). Old item: {old_text}. New task: {new_text}."
        if row["note"]:
            line += f" Note: {row['note']}."
        if row["unresolved"]:
            line += " Its old item is left open until this is settled."
        out.append(line)
    return "\n".join(out) or "No stories."


def _indent(text):
    return "\n".join(f"    {ln}" if ln else "" for ln in text.split("\n"))


def _old_items(world, c, p):
    out = []
    changed = {r.get("_old"): r for r in c["draft"] if r.get("_old")}
    for row in p["rollover"]["items"]:
        head = world.link(row["name"], row["url"])
        made = changed.get(str(row["clickup_id"]))
        if made:
            out.append(
                f"- {made['action']} {made['kind']}: {head}. {_sentence(row['reason'])}."
            )
            out.append("  The comment it would get:")
            out.append(_indent(world.show(made["comment"]["text"])))
            if made["new"]:
                out.append(f"  Then its status becomes {made['new']['status']}.")
        elif row["action"] == "already-correct":
            out.append(f"- {head}: nothing to do. {_sentence(row['reason'])}.")
        else:
            out.append(f"- {head}: left as it is. {_sentence(row['reason'])}.")
    return "\n".join(out) or "No old items."


def _changes(world, c):
    out = []
    for r in c["draft"]:
        if r["kind"] != "update-text":
            continue
        item = world.by_key[json.dumps(r["item_key"])]
        out.append(
            f"- {r['action']} update-text: {world.link(item['name'], (item['mapping'] or {}).get('url'))}. Why: {r['_why']}. "
            "The assignee is not changed in this version."
        )
        out.append(f"  New name: {r['new']['name']}")
        out.append("  New text:")
        out.append(_indent(r["new"]["markdown_description"]))
    return "\n".join(out) or "No change to an item of this iteration."


def _twice(world, c):
    out = []
    for r in c["draft"]:
        if r["kind"] != "close-duplicate":
            continue
        out.append(
            f"- {r['action']} close-duplicate: {world.link(_name_of(world, r), _url_of(world, r))}. The comment it would get:"
        )
        out.append(_indent(world.show(r["comment"]["text"])))
        out.append(
            f"  Then its status becomes {r['new']['status']}. It is never deleted."
        )
    return "\n".join(out) or "No task was made twice."


def _rollover_md(p, c, templates):
    world = c["world"]
    return fill(
        templates["rollover.md"],
        {
            "ITERATION": one_line(world.iteration),
            "RUN": p["run"],
            "STORIES": _story_lines(world, p),
            "OLD_ITEMS": _old_items(world, c, p),
            "CHANGES": _changes(world, c),
            "DUPLICATES": _twice(world, c),
        },
        later=("CODE_LINES",),
    )


def _handmade_md(p, c, templates):
    world = c["world"]
    given = c["handmade"]
    listing = {i: r for i, r in p["rows"].items() if r["read"] in ("listed", "direct")}
    related = []
    for row in given["handmade"]:
        if not row["related"]:
            continue
        parent = listing.get(row["parent_clickup_id"] or "")
        under = (
            world.link(parent["name"], parent["url"])
            if parent
            else "no parent in the listing"
        )
        who = ", ".join(world.person(n) for n in row["assignee_ids"]) or "nobody"
        made = (
            world.person(row["creator_id"])
            if row["creator_id"] is not None
            else "not known"
        )
        related.append(f"- {world.link(row['name'], row['url'])}")
        related.append(
            f"  Under: {under}. Status: {row['status']}. Assigned to: {who}. Made by: {made}. Related because {RELATED[row['related']]}."
        )
        if row["issues"]:
            said = "; ".join(
                f"{_ref_text(r)}: {world.stories[r]['word']}"
                if r in world.stories
                else _ref_text(r)
                for r in row["issues"]
            )
            related.append(f"  Stories it links: {said}.")
        related.append(f"  {_suggest(row)}")
        for offer in row["offers"]:
            related.append(
                f"  {offer['id']} {offer['action']}: the comment it would post:"
            )
            related.append(_indent(world.show(offer["comment"]["text"])))
    others = [f"- {world.link(o['name'], o['url'])}" for o in given["others"]]
    lists = ", ".join(desired_scope(p))
    return fill(
        templates["handmade.md"],
        {
            "WRITER": one_line(world.writer),
            "RUN": p["run"],
            "LISTS": lists,
            "RELATED": "\n".join(related)
            or "No hand-made task relates to this iteration.",
            "OTHERS": "\n".join(others) or "None.",
        },
        later=("CODE_LINES",),
    )


def _suggest(row):
    if row["related"] == "parent":
        return "It sits under an item of the previous iteration; leaving it open keeps that item open."
    if row["related"] == "link":
        return "It links a story that is now settled or planned elsewhere; closing it would avoid two places for one piece of work."
    return "It is open and assigned to a person of the team; whether to close it is your call."


# ---------------------------------------------------------------- the approval-lines block (this version)
LABELS = (("push", "push"), ("rollover", "rollover"), ("handmade", "hand-made"))


def code_lines(kinds, codes, no_push):
    """The lines of the block: each present part's code with the words "not usable yet", the others with none."""
    out = []
    for kind, label in LABELS:
        if kind not in kinds:
            continue
        if codes.get(kind):
            out.append(f"{label}: {codes[kind]} (not usable yet)")
        elif kind == "push" and no_push:
            out.append(f"{label}: no code, because a finding in part 4 is open")
        else:
            out.append(f"{label}: nothing to approve")
    return "\n".join(out)
