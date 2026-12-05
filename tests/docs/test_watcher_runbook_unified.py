"""Pin the settled wording of the owner runbook (issue 823, decision 2 option A): the automatic path
leads, the old "sections 14.1 and 17 disagree" notes are gone, and the headings that other files link
to still exist."""

from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
_RUNBOOK = "docs/designs/issue-watcher-setup.md"
_AUTOMATIC_PATH_HEADING = "### 0.1 The automatic path"
_CONFIG_HEADING = "## 2. The configuration file"
_COMMANDS_HEADING = "### 1.4 The watcher's own check"


def _text(rel: str) -> str:
    return (_REPO / rel).read_text(encoding="utf-8")


def _section(text: str, heading: str) -> str:
    """The text from ``heading`` (a whole line) to the next heading of the same or a higher level."""
    lines = text.splitlines()
    level = len(heading) - len(heading.lstrip("#"))
    body = []
    in_fence = False
    for line in lines[lines.index(heading) + 1 :]:
        if line.startswith("```"):
            in_fence = not in_fence
        hashes = len(line) - len(line.lstrip("#"))
        if not in_fence and 0 < hashes <= level and line[hashes : hashes + 1] == " ":
            break
        body.append(line)
    return "\n".join(body)


@pytest.mark.parametrize(
    "stale",
    [
        "tracked as item W15",
        "neither accepts nor fixes it",
        "`enabled` changes to `true` only in section 8.6",
    ],
)
def test_runbook_no_longer_carries_the_contradiction_notes(stale):
    assert stale not in _text(_RUNBOOK)


def test_automatic_path_comes_before_the_hand_steps():
    text = _text(_RUNBOOK)
    lines = text.splitlines()
    assert _AUTOMATIC_PATH_HEADING in lines
    assert _CONFIG_HEADING in lines
    assert lines.index(_AUTOMATIC_PATH_HEADING) < lines.index(_CONFIG_HEADING)
    lead = text[: text.index(_CONFIG_HEADING)]
    assert "run-all" in lead
    assert "first-run.txt" in lead


def test_command_list_names_run_all():
    assert "run-all" in _section(_text(_RUNBOOK), _COMMANDS_HEADING)


@pytest.mark.parametrize(
    "heading",
    [
        "### 8.5 The live-test record",
        "### 14.1 The live test (follow-up FU-1)",
        "### 14.2 Permissions of the launched session",
    ],
)
def test_headings_that_other_files_link_to_still_exist(heading):
    assert heading in _text(_RUNBOOK).splitlines()
