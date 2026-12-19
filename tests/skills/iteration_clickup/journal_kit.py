"""Builders shared by ``test_mapping_journal.py`` and ``test_reconcile_read_side.py``.

Not a test module. Every id, name and url built here is made up (the rule of ``idrules.py`` is checked on each event
and task, leaving out the ``at`` times and the run id, which hold dates by design). Nothing here touches the real home
folder or a real state folder: the callers pass a ``tmp_path`` folder.
"""

import json
from datetime import datetime, timedelta, timezone

from .idrules import problems
from .loader import load_lib

state = load_lib("state")
journal = load_lib("journal")

TEAM = "teamone"
KEY = "teamone-iteration-4"
EARLIER = "teamone-iteration-3"
RUN = "icu-teamone-iteration-4-run-a"
FEATURE = ["feature", "coordinators"]
TASK = ["task", "coordinators", "dana"]
SECOND = ["task", "coordinators", "robin"]
PROBE = ["probe", "icu-probe-run-a"]
T0 = datetime(2027, 1, 4, 9, 30, 12, tzinfo=timezone.utc)
HEX = "ab" * 32


def make_root(tmp_path):
    root = tmp_path / "state"
    root.mkdir()
    return root


def iteration_dir(root, key=KEY):
    folder = root / key
    folder.mkdir(exist_ok=True)
    return folder


def install_clock(monkeypatch):
    """Every ``at`` the module under test makes is one second after the one before."""
    count = {"n": 0}

    def tick():
        count["n"] += 1
        return T0 + timedelta(seconds=count["n"])

    monkeypatch.setattr(state, "_now", tick)


def made_up(obj):
    shown = {k: v for k, v in obj.items() if k not in ("at", "run")}
    assert problems(shown) == [], problems(shown)
    return obj


def line_for(key, iteration=KEY):
    if key[0] == "feature":
        return journal.recovery_line(TEAM, iteration, "feature", key[1], None)
    if key[0] == "task":
        return journal.recovery_line(TEAM, iteration, "task", key[1], key[2])
    return journal.recovery_line(TEAM, "_probe", "probe", key[1], None)


def ev(word, key=TASK, action="1:p-01", **extra):
    return made_up({"ev": word, "run": RUN, "action": action, "item_key": key, **extra})


def intent(key=TASK, action="1:p-01", iteration=KEY, **extra):
    """A create intent as the push writes it (the fields the design leaves open are named in deviations.md)."""
    fields = {
        "op": "create",
        "list": "list0001",
        "name": "Name of " + "-".join(key[1:]),
        "parent_clickup_id": None if key[0] == "feature" else "task0001",
        "sent_sha256": HEX,
        "attempt": 1,
        "recovery_line": line_for(key, iteration),
    }
    fields.update(extra)
    return ev("intent", key, action, **fields)


def full(event, at=None):
    """An event as it is written to the file (for journals the tests write by hand)."""
    return dict({"v": 1}, **event, at=at or "2027-01-04T09:30:12Z")


def write_journal(folder, events, tail=b"", at=None):
    folder.mkdir(exist_ok=True)
    text = "".join(json.dumps(full(e, at)) + "\n" for e in events)
    (folder / "journal.jsonl").write_bytes(text.encode("utf-8") + tail)
    return folder / "journal.jsonl"


def task(task_id, name, parent=None, line=None, created="1798000000000", **extra):
    text = "What this is for.\n" + (line + "\n" if line else "") + "Time logged here."
    out = {
        "id": task_id,
        "name": name,
        "parent": parent,
        "url": f"https://app.clickup.com/t/{task_id}",
        "date_created": created,
        "list": {"id": "list0001"},
        "markdown_description": text,
        "status": {"status": "to do"},
        "assignees": [{"id": 9000001}],
    }
    out.update(extra)
    made_up({k: v for k, v in out.items() if k != "markdown_description"})
    return out


class ReadBack:
    """The ``read_back`` callable of ``reconcile``: serves the tasks it holds and records every id asked."""

    def __init__(self, tasks=()):
        self.tasks = {t["id"]: t for t in tasks}
        self.calls = []

    def __call__(self, task_id):
        self.calls.append(task_id)
        return self.tasks.get(task_id)
