"""The saved-prompt summary: template text verbatim, each filled slot on one line."""

from __future__ import annotations

import hashlib
import re

import pytest

from superclaude.cli.evidence.summarize import PROMPT_END, PROMPT_SLOTS

from .conftest import ROOT

QA = ROOT / "src/superclaude/skills/sc-implement-protocol/refs/qa.md"
SHA = "0123456789abcdef0123456789abcdef01234567"
MARKER = re.compile(
    r"<<slot elided: name=(\w+) sha256=([0-9a-f]{64}) lines=(\d+) raw=(\S+)>>"
)


def template() -> str:
    text = QA.read_text(encoding="utf-8")
    start = text.index("Review one task for spec compliance.\n")
    return text[start : text.index("\n```", start)]


def filled(**slots) -> str:
    values = dict.fromkeys((name for name, _ in PROMPT_SLOTS), "")
    values |= slots
    text = template()
    for name, value in values.items():
        text = text.replace("{%s}" % name, value)
    return f"{SHA}\n{text}\n"


def test_slot_labels_match_the_reviewer_template():
    found = re.findall(r"^(.+:) \{(\w+)\}$", template(), re.M)
    assert [(name, label.encode()) for label, name in found] == list(PROMPT_SLOTS)
    assert f"\n{PROMPT_END.decode()}\n" in template()


def test_elides_each_filled_slot_and_keeps_the_template(capture):
    diff = "diff --git a/q b/q\n" + "".join(
        f"+Do not trust {i}\n-Task brief: {i}\n" for i in range(3000)
    )
    slots = {
        "task_brief": "## Task 4\n\nDo it.",
        "global_constraints": "none",
        "start_sha": SHA,
        "diff": diff.rstrip("\n"),
    }
    done = capture("prompt", filled(**slots).encode(), exit_code=None)
    text = done.text.decode()
    assert text.startswith(f"{SHA}\nargv: make test\n")
    assert (done.header["result"], done.header["complete"]) == ("not-run", True)
    assert done.header["first_lines"] == [SHA]

    body = text.split("\nraw: ", 1)[1].split("\n", 1)[1]
    markers = {m[1]: m for m in MARKER.finditer(body)}
    assert set(markers) == set(slots)
    for name, value in slots.items():
        expected = value if value.endswith("\n") else value + "\n"
        assert markers[name][2] == hashlib.sha256(expected.encode()).hexdigest()
        assert int(markers[name][3]) == expected.count("\n")
        assert markers[name][4] == done.record.path

    # Outside the slots every template line is unchanged, empty slots included.
    def plain(lines):
        return [line.rstrip() for line in lines.split("\n") if line.strip()]

    assert plain(MARKER.sub("", body)) == plain(re.sub(r"\{\w+\}", "", template()))


@pytest.mark.parametrize(
    "data",
    [
        b"just a note\nwith a second line\n",
        filled().replace("Start sha:", "Start:").encode(),
    ],
)
def test_unknown_prompt_is_not_copied(capture, data):
    done = capture("prompt", data, exit_code=None)
    assert (done.header["result"], done.header["complete"]) == ("not-run", False)
    assert done.text.endswith(b"\nnot a saved reviewer prompt; see raw\n")
    assert b"second line" not in done.text


def test_blank_lines_inside_a_slot_are_hashed_however_many(capture):
    brief = "a\n" + " \n" * 3000 + "b"
    done = capture("prompt", filled(task_brief=brief).encode(), exit_code=None)
    found = MARKER.search(done.text.decode())
    assert found[2] == hashlib.sha256(f"{brief}\n".encode()).hexdigest()
    assert int(found[3]) == 3002
