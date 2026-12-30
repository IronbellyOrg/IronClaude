"""The built Wave 5 body of the coordinator skill: the Decide step (issue 1623, Task 9).

Static text checks. Each pinned sentence of ``refs/watch.md`` is one rule of the step, and the test
fails when any one is removed.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from tests.skills.test_coordinator_protocol import (
    MAX_BUILT_REF_LINES,
    SKILL_DIR,
    _allowed_commands,
    _skill_md,
    _waves,
    check_orca_commands,
    check_refs,
)

WATCH = SKILL_DIR / "refs" / "watch.md"

# name -> the exact words that carry the rule in refs/watch.md
PINNED = {
    "relay shown first": "Show the relay to the person first",
    "trigger is a newly relayed ask": "the trigger is a newly relayed ask",
    "never the backlog": "never the outstanding list or the old backlog",
    # issue 1685: live answers are on, with one screen-question exception for a proven worker
    "live answers are on": "`superclaude asks decide route <ask id> --run-dir <folder> --live`",
    "the owner's words": '"Decide trial is also sufficien, we can turn that on officially',
    "a fact or owner reply needs no route": (
        "Neither a fact reply nor an owner reply needs a `route` result"
    ),
    "everything else stays with the person": (
        "Every other screen question, a Ruling, a grant row, a plan approval, a permission "
        "prompt and every outward action stay with the person."
    ),
    "probe first": "first probe the worker's terminal",
    "type only on an idle empty prompt": (
        "go on only when the probe positively shows an idle, empty prompt"
    ),
    "a refusal types nothing": (
        "When the probe or `type-answer` refuses, type nothing and ask the person."
    ),
    "never typed again": (
        "After `send_failed` or `not_read_back`, tell the person the line may or may not have "
        "arrived, and never type it again."
    ),
    "typed lines are labelled": (
        "Every line you type into a worker starts with `[coordinator]`"
    ),
    "never twice": "Never run Decide twice for one ask id",
    "a closed ask is routed on the folder held": (
        "When it refuses `not_open` and you already hold a run folder of that ask, run `route` "
        "on that folder instead"
    ),
    # issue 1646: a run folder that already holds a result is routed, not run again
    "a present result is routed, not run again": (
        "start no subagent and go straight to `route` with that folder"
    ),
    "sent after outstanding": "superclaude asks decide sent --since",
    "right after the outstanding decisions": "right after them",
    "reply id is the question message id": (
        "The reply id is the id of the worker's `question` message as `check` shows it"
    ),
    "nothing sent when the id is unknown": "When that id is not known, send nothing",
    # PR 1644 review: Decide reads the worker's checkout; a send is recorded only once it succeeded
    "decide runs in the workers checkout": (
        "the checkout root of that run is the `worktree` folder that `build` printed"
    ),
    "output stays in the coordinator checkout": (
        "the absolute `output_dir` stays in the Coordinator checkout"
    ),
    "worktree refusals go to the person": "`no_worktree` or `worktree_gone`",
    "record the send only after it succeeded": (
        "Only after the send succeeded, run `superclaude asks decide delivered <ask id>"
    ),
    "unsent answers are listed apart": "under their own heading",
}


def check_watch(text: str) -> None:
    for name, words in PINNED.items():
        assert words in text, f"refs/watch.md lacks: {name}"


def test_the_built_wave_body_keeps_every_pinned_rule_and_the_shared_checks_pass():
    text = WATCH.read_text(encoding="utf-8")
    check_watch(text)
    check_refs(
        SKILL_DIR
    )  # the 60-line cap, heading, owner, forbidden text, write verbs
    check_orca_commands(SKILL_DIR)  # the one orca command of the body is in the table
    lines = text.splitlines()
    assert lines[0] == "# Wave 5: Watch the worker"
    assert "Template: templates/escalation.md" in text
    assert len(lines) <= MAX_BUILT_REF_LINES
    assert "issue 716" in text and "issue 1623" in text
    assert "Scaffolding" not in text


@pytest.mark.parametrize("name", sorted(PINNED))
def test_removing_one_pinned_sentence_fails_the_check(name: str):
    text = WATCH.read_text(encoding="utf-8")
    assert PINNED[name] in text
    with pytest.raises(AssertionError, match="refs/watch.md lacks"):
        check_watch(text.replace(PINNED[name], "", 1))


def test_the_wave_row_names_the_real_commands_and_not_the_ones_that_do_not_exist():
    row = next(r for r in _waves(SKILL_DIR) if r["wave"] == "5")
    for word in (
        "superclaude asks decide build",
        "route",
        "reply-text",
        "delivered",
        "sent",
        "orca orchestration reply",
    ):
        assert word in row["commands"], word
    assert "answer-check" not in row["commands"]
    assert "coordinator escalate" not in row["commands"]
    text = _skill_md(SKILL_DIR)
    assert "superclaude coordinator answer-check" not in text


def test_the_allowed_table_has_the_reply_row_with_its_condition():
    rows = _allowed_commands(SKILL_DIR)
    row = rows[("orchestration", "reply")]
    assert row["run_by"] == "coordinator"
    assert "refs/watch.md" in row["where"]
    assert "--live" in row["condition"] and "fact or owner reply" in row["condition"]
    assert (
        len(rows) == 9
    )  # skills get, terminal list, worktree list, three Run rows, worker-start, reply, create


def test_the_skill_says_wave_5_is_built_not_only_waves_0_and_9():
    text = _skill_md(SKILL_DIR)
    assert "Waves 0, 5 and 9 are built" in text
    assert "Waves 0 and 9 are built" not in text
    description = text.split("\n", 3)[2]
    assert "Decide step of Wave 5" in description


def test_the_body_never_names_a_command_that_publishes_or_answers_a_permission_prompt():
    body = Path(WATCH).read_text(encoding="utf-8").lower()
    assert "publish" not in body and "always allow" not in body
    assert "approve a permission" not in body
