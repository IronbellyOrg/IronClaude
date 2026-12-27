"""A strict fake of the Orca CLI for the lifecycle matrix.

Standard library only (it runs on Python 3.10, the CI version). It serves exactly what the
state file ``FAKE_ORCA_STATE`` holds and nothing else: no sleep, no network, no clock. Every
call is appended to the shared receipt ``LIFECYCLE_RECEIPT`` (``O_APPEND``, one ``write``).
A call outside ``TEMPLATES``, a valid template with an extra or a missing operand, or a valid
template with no configured reply prints ``unexpected fake call: <argv>`` on stderr, writes a
rejected receipt line and exits 97.

State file: ``run_current`` (a list of replies: call n gets item n, the last repeats),
``run_list`` (one reply), ``send`` (one reply), ``replies`` (argv joined by single spaces to
a reply, for every other read). A reply is ``{"stdout": str, "exit": int}``; ``exit`` is 0 by
default. The position in ``run_current`` lives in ``<state file>.counters``.
"""

from __future__ import annotations

import json
import os
import re
import sys

REJECTED = 97
DEFAULT_SEND = {"stdout": json.dumps({"ok": True, "result": {"id": "msg_1"}})}

# The thirteen read templates of ``superclaude.cli.sweep.probes.ALLOWED_ORCA``, the project
# Run list, and the send form of ``superclaude.cli.asks.relay.orca_send``.
TEMPLATES = (
    ("orchestration", "run-current"),
    ("orchestration", "worker-list", "--run", "<run>", "--json"),
    ("orchestration", "worker-list", "--run", "<run>", "--json", "--limit", "<limit>"),
    (
        "orchestration",
        "worker-list",
        "--run",
        "<run>",
        "--json",
        "--limit",
        "<limit>",
        "--cursor",
        "<cursor>",
    ),
    ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json", "--full"),
    ("orchestration", "task-list", "--ready", "--run", "<run>", "--json"),
    ("orchestration", "task-list", "--run", "<run>", "--json"),
    ("worktree", "ps", "--json"),
    ("worktree", "list", "--json"),
    ("worktree", "current", "--json"),
    ("worktree", "ps", "--agent-wait"),
    ("worktree", "ps", "--agent-wait", "--json"),
    ("terminal", "list", "--json", "--limit", "10000"),
    ("orchestration", "run-list", "--json", "--limit", "100"),
    ("orchestration", "run-list", "--json", "--limit", "100", "--cursor", "<cursor>"),
    (
        "orchestration",
        "send",
        "--to",
        "run:<run>",
        "--type",
        "status",
        "--subject",
        "<text>",
        "--body",
        "<text>",
        "--from",
        "ask-relay",
        "--json",
    ),
)

_SHAPES = {
    "<run>": r"run_[0-9a-f]{12}",
    "run:<run>": r"run:run_[0-9a-f]{12}",
    "<dispatch>": r"ctx_[0-9a-f]{12}",
    "<limit>": r"[0-9]+",
    "<cursor>": r".+",
    "<text>": r".+",
}


def _token_ok(template: str, token: str) -> bool:
    shape = _SHAPES.get(template)
    if shape is None:
        return template == token
    return re.fullmatch(shape, token, re.DOTALL) is not None


def _matching_template(argv: list[str]) -> tuple[str, ...] | None:
    for template in TEMPLATES:
        if len(template) == len(argv) and all(
            _token_ok(t, a) for t, a in zip(template, argv)
        ):
            return template
    return None


def _receipt(path: str, argv: list[str], accepted: bool, code: int, why: str) -> None:
    if not path:
        return
    clip = 1000
    while True:
        entry = {
            "kind": "orca",
            "argv": [a[:clip] for a in argv],
            "pid": os.getpid(),
            "ppid": os.getppid(),
            "accepted": accepted,
            "exit": code,
            "why": why,
        }
        data = (json.dumps(entry) + "\n").encode("utf-8")
        if len(data) < 4096 or clip <= 20:
            break
        clip //= 2
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)


def _next_run_current(state_path: str, items: list) -> object:
    counters_path = state_path + ".counters"
    try:
        with open(counters_path, encoding="utf-8") as fh:
            position = int(json.load(fh).get("run_current", 0))
    except (OSError, ValueError, AttributeError):
        position = 0
    reply = items[min(position, len(items) - 1)]
    tmp = counters_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump({"run_current": position + 1}, fh)
    os.replace(tmp, counters_path)
    return reply


def _reply_for(template: tuple[str, ...], argv: list[str], state: dict, path: str):
    if template == ("orchestration", "run-current"):
        items = state.get("run_current")
        return (
            _next_run_current(path, items)
            if isinstance(items, list) and items
            else None
        )
    if template[:2] == ("orchestration", "run-list"):
        return state.get("run_list")
    if template[:2] == ("orchestration", "send"):
        return state.get("send", DEFAULT_SEND)
    replies = state.get("replies")
    return replies.get(" ".join(argv)) if isinstance(replies, dict) else None


def main(argv: list[str]) -> int:
    receipt = os.environ.get("LIFECYCLE_RECEIPT", "")
    state_path = os.environ.get("FAKE_ORCA_STATE", "")
    template = _matching_template(argv)
    reply = None
    why = "rejected: not an allowed call"
    if template is not None:
        try:
            with open(state_path, encoding="utf-8") as fh:
                state = json.load(fh)
        except (OSError, ValueError):
            state = {}
        reply = _reply_for(
            template, argv, state if isinstance(state, dict) else {}, state_path
        )
        why = "rejected: no reply configured"
    if reply is None:
        sys.stderr.write(f"unexpected fake call: {argv}\n")
        _receipt(receipt, argv, False, REJECTED, why)
        return REJECTED
    if isinstance(reply, str):
        reply = {"stdout": reply}
    code = int(reply.get("exit", 0))
    _receipt(receipt, argv, True, code, "ok")
    sys.stdout.write(str(reply.get("stdout", "")))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
