"""Made-up packages for the row tests: one session file, its helper files and a task record."""

import builders as b

PKG = "TASK-WF-made-up-1"
REC = "/x/.dev/tasks/to-do/" + PKG + "/progress.md"
FINAL = "FINAL: pass evidence=x"


def start(task):
    return "T" + str(task) + ": start sha=abc"


def done(task):
    return "T" + str(task) + ": complete verdict=compliant ac=T" + str(task) + ".AC1"


def blocked(task):
    return "T" + str(task) + ": blocked verdict=missing ac=T" + str(task) + ".AC1"


def bash(call_id, *lines, rec=REC):
    """A shell call that appends the given lines to the task record."""
    quoted = " ".join('"' + line + '"' for line in lines)
    return b.call(call_id, "Bash", {"command": "printf '%s\\n' " + quoted + " >> " + rec})


def turn(reply_id, at, count, *items, served="model-a", helpers=None):
    """One reply with `count` input and output tokens (or a 4-tuple), then an ok result per tool call.

    `helpers` maps the id of a helper start call to the helper id its result names.
    """
    tokens = count if isinstance(count, tuple) else (count, 0, 0, count)
    records = [b.reply(reply_id, served=served, tokens=tokens, at=at, tool_calls=list(items))]
    for item in items:
        records.append(b.result(item["id"], helper_id=(helpers or {}).get(item["id"]), at=at))
    return records


def build(folder, main, helper_records, lines):
    """Write the package; returns (package folder, [session file])."""
    session = b.write_session(folder, "s", main)
    for helper_id, records in helper_records.items():
        b.write_helper(folder, "s", helper_id, records)
    b.write_record(folder / PKG, lines)
    return folder / PKG, [session]
