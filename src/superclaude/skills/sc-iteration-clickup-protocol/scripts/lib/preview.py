"""The text of ``preview.md`` and the plan code. Pure: no file, no network, standard library only.

The code is the first 12 hex characters of the SHA-256 of the canonical JSON of everything an approval can
cover (the create rows, the settle actions and the hand-made offers), so any change to the preview changes the
code and an old approval goes stale.
"""

import hashlib
import json
import re

_MARKER = re.compile(r"\{\{([A-Z_]+)\}\}")


def plan_code(run, rows, settle, handmade):
    canonical = json.dumps(
        {"run": run, "rows": rows, "settle": settle, "handmade": handmade},
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:12]


def one_line(text):
    return " ".join(str(text if text is not None else "").split())


def approval_lines(code, has_rows, has_settle, offer_ids):
    """The exact lines the approver may send back."""
    lines = []
    if has_rows and has_settle:
        lines.append(f"approved {code} create settle")
    if has_rows:
        lines.append(f"approved {code} create")
    if has_settle:
        lines.append(f"approved {code} settle")
    if offer_ids:
        first = offer_ids[0]
        lines.append(
            f"Add the id of a hand-made action to any line above to approve it too, for example: {lines[0] if lines else f'approved {code}'} {first}"
        )
    return lines or ["Nothing in this preview needs an approval."]


def _bullets(items, empty):
    return "\n".join(items) if items else empty


def build(p, template):
    """``preview.md`` from ``p``: ``run``, ``plan``, ``rows`` (create rows with ``name``, ``kind``, ``text``),
    ``exist`` (wanted items already live), ``review``, ``settle`` (actions with ``id``, ``kind``, ``name``,
    ``show``, ``reason``), ``handmade``, ``findings`` (plain sentences), ``code``, ``premises``."""
    plan, review = p["plan"], p["review"]
    creates = []
    for row in p["rows"]:
        creates.append(
            f"**{row['action']}**: new {row['kind']} item\n\n```text\n{row['text'].rstrip()}\n```"
        )
    if p["exist"]:
        creates.append(
            "Already in ClickUp, so not created again:\n"
            + "\n".join(f"- {one_line(i['name'])} ({i['url']})" for i in p["exist"])
        )
    rollover = []
    if review["stories"]:
        counts = ", ".join(f"{n} {w}" for w, n in sorted(review["counts"].items()))
        rollover.append(f"Every story of the two plans, by outcome: {counts}.")
        rollover.append(
            "\n".join(
                f"- {s['ref']}: {s['word']} ({s['reason']})" for s in review["stories"]
            )
        )
    waiting = [s for s in review["stories"] if s["unresolved"]]
    if waiting:
        rollover.append(
            "Waiting for your word (the rules cannot settle these, so the old item they sit on is left open; "
            "fix the issue on GitHub and run the read step again):\n"
            + "\n".join(f"- {s['ref']}: {s['reason']}" for s in waiting)
        )
    actions = [
        f"- **{a['id']}** {a['kind']} {one_line(a['name'])}: {a['reason']}\n\n```text\n{a['show']}\n```"
        for a in p["settle"]
    ]
    left = [
        f"- {one_line(i['name'])}: left as it is ({i['reason']})"
        for i in review["items"]
        if i["action"] in ("leave", "already-correct")
    ]
    rollover.append("Old items to settle:\n\n" + _bullets(actions, "None."))
    if left:
        rollover.append("Old items left open:\n" + "\n".join(left))
    related = []
    for h in p["handmade"]["related"]:
        offers = ", ".join(f"**{o['id']}** {o['action']}" for o in h["offers"])
        related.append(
            f"- {one_line(h['name'])} ({h['url']}): {h['why']}. Offers: {offers}"
        )
    handmade = (
        "Related to this iteration (only changed when you name the action):\n"
        + _bullets(related, "None.")
        + "\n\nOther tasks in the list, left alone:\n"
        + _bullets(
            [f"- {one_line(o['name'])}" for o in p["handmade"]["others"]], "None."
        )
    )
    findings = _bullets([f"- {f}" for f in p["findings"]], "None.")
    approval = "\n".join(
        approval_lines(p["code"], bool(p["rows"]), bool(p["settle"]), p["offer_ids"])
    )
    values = {
        "ITERATION": plan["title"],
        "RUN": p["run"],
        "PREMISES": "\n".join(f"- {x}" for x in p["premises"]),
        "CREATES": "\n\n".join(creates) or "None.",
        "ROLLOVER": "\n\n".join(rollover)
        or "There is no previous iteration to review.",
        "HANDMADE": handmade,
        "FINDINGS": findings,
        "APPROVAL": (
            f"Plan code: `{p['code']}`. Send one of these lines back exactly, with the same run:\n\n```text\n{approval}\n```"
        ),
    }
    return _MARKER.sub(lambda m: values[m.group(1)], template)
