"""A pass rule over a group names where its members come from (issue 2104).

The pins hold the instruction text that the plan template, the plan gate, the plan
review and the task review must carry. Wording tests cannot show that a reviewer
behaves differently; that needs recorded model runs.
"""

from __future__ import annotations

from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
_SRC = _REPO / "src/superclaude"
_WORKFLOW = _SRC / "skills/sc-workflow-protocol"
_TEMPLATE = "00_mdtm_template_simple_task.md"
TEMPLATES = (
    _WORKFLOW / "refs" / _TEMPLATE,
    _SRC / "templates/workflow" / _TEMPLATE,
)


def _squash(path: Path) -> str:
    return " ".join(path.read_text(encoding="utf-8").split())


@pytest.mark.parametrize("path", TEMPLATES, ids=lambda p: p.parent.name)
@pytest.mark.parametrize(
    "needle",
    [
        'any pass rule over a group ("every X", "any one of X", "no X", "the shared X")',
        "say where membership is decided and what counts as one member",
        "`- Set: <group> = <members, or output of <command>>; source: <files or sections>; unit: <what one member is>`",
        "The command is `grep` or `git grep` only, takes only the options the plan gate allows (`-n`, `-E`, `-F`, `-i`, `-w`, `-e`, `--`) and names its files.",
        "Leave the bullet out when the rule's own words name the boundary",
        "narrow the rule to the cases you list and say which source wording is not covered",
        "A command that prints nothing does not show that the group is empty",
    ],
)
def test_plan_template_states_how_a_group_is_bounded(path: Path, needle: str) -> None:
    assert needle in _squash(path)


@pytest.mark.parametrize(
    "needle",
    [
        "- every `- Set:` bullet that exists has a `source:` and a `unit:` that are not empty",
        "a command in it is `grep` or `git grep` with only `-n`, `-E`, `-F`, `-i`, `-w`, `-e` and `--`, over listed files",
        '`~/.claude/skills/sc-implement-protocol/refs/qa.md`, section "Family probe"',
    ],
)
def test_plan_gate_checks_the_form_of_set_bullets(needle: str) -> None:
    gates = (_WORKFLOW / "refs/quality-gates.md").read_text(encoding="utf-8")
    schema_min = gates.split("## Schema-min (quick)")[1].split("## Full")[0]
    assert needle in " ".join(schema_min.split())


@pytest.mark.parametrize(
    "needle",
    [
        "- **Unbounded set (`/sc:workflow` plan review only).**",
        "derive the members yourself from the source before you read the plan's own list",
        "For each criterion or task sentence",
        "A sentence that names its own boundary needs no `Set:` bullet, but an omitted member still blocks.",
        "The Simple-plan exception does not apply",
    ],
)
def test_plan_reviewer_derives_the_members_first(needle: str) -> None:
    agent = _squash(_SRC / "agents/reflect-reviewer.md")
    assert needle in agent.split("## Review severity rule")[1].split("## Boundaries")[0]


@pytest.mark.parametrize(
    "needle",
    [
        "as it applies the Unbounded set rule of that severity rule for every plan",
        "Those two depths pass `--tier 2` instead, attended or unattended",
        "the coordinator also reads the Unbounded set bullet of `~/.claude/agents/reflect-reviewer.md`",
    ],
)
def test_wave_4_names_the_rule_and_forces_the_second_tier(needle: str) -> None:
    skill = _squash(_WORKFLOW / "SKILL.md")
    assert needle in skill.split("## Wave 4 — Reflect")[1].split("## Wave 4R")[0]


_IMPLEMENT = _SRC / "skills/sc-implement-protocol"
_QA = _IMPLEMENT / "refs/qa.md"


def _slot_entry() -> str:
    return " ".join(
        _QA.read_text(encoding="utf-8").split("\nSlot sources:\n")[1].split()
    )


@pytest.mark.parametrize(
    "needle",
    [
        # the fixed text
        "> Set check. Do this for each criterion or task instruction whose pass depends on the members of a group",
        "First list the members yourself from the source the brief names",
        "If the task has no such group, write `SET none: <reason>`.",
        "Point `at=` at the change's own list or check, never at the source line",
        # one pin for each note
        "It is protocol text, not a criterion added by the orchestrator.",
        "so an omission pointed at the source line would not block. `covers=` carries",
        "A review with neither a `SET` line nor `SET none: <reason>` is reviewer paperwork",
        "copied byte for byte after the set-check text in the next review's slot",
        "working out the members of a named group is not widening a criterion. An omitted member blocks.",
        "A task whose pass rests on a group is reviewed by a fresh subagent",
    ],
)
def test_task_review_brief_carries_the_set_check(needle: str) -> None:
    assert needle in _slot_entry()


def test_set_check_text_sits_outside_the_closed_prompt() -> None:
    qa = _QA.read_text(encoding="utf-8")
    prompt = qa.split("```\nReview one task for spec compliance.")[1].split("\n```")[0]
    assert "Set check" not in prompt and "SET " not in prompt
    assert qa.index("> Set check.") > qa.index("Review one task for spec compliance.")


@pytest.mark.parametrize(
    ("path", "needle"),
    [
        (
            _QA,
            "a mark with no citation, or a review with neither a `SET` line nor `SET none: <reason>`",
        ),
        (
            _QA,
            "a missing or unparseable checklist answer, or neither a `SET` line nor `SET none: <reason>`",
        ),
        (
            _QA,
            'A saved prompt whose task brief holds no "Set check." text is never sent again',
        ),
        (
            _QA,
            "and no criterion or instruction of the task depends on the members of a group. Else one Task.",
        ),
        (
            _IMPLEMENT / "SKILL.md",
            "and no criterion or instruction of the task depends on the members of a group.",
        ),
        (
            _IMPLEMENT / "SKILL.md",
            "unless its pass rests on a group: then the reviewer is a fresh subagent",
        ),
    ],
)
def test_inline_and_redo_conditions_agree(path: Path, needle: str) -> None:
    assert needle in _squash(path)


@pytest.mark.parametrize(
    "needle",
    [
        "a check that loops over the change's own list, cited as proof that the list is complete",
        "A claim that a whole group is covered needs two results.",
        "Source to list: each member found by reading the source, with its `path:line`, is on the list.",
        "List to check: the check fails when a listed member is removed, and the failure names that member.",
        "Members that share a line are removed one at a time.",
    ],
)
def test_proof_needs_the_source_as_well_as_the_list(needle: str) -> None:
    assert needle in _squash(_QA)


def test_removing_each_listed_member_cannot_show_an_omission() -> None:
    source = ["a", "b", "c"]
    listed = ["a", "b"]

    def check(copy: list[str]) -> list[str]:
        return [name for name in listed if name not in copy]

    # Every removal from the builder's own list is noticed, so this "proof" passes...
    assert all(check([m for m in source if m != gone]) == [gone] for gone in listed)
    # ...and only reading from the source to the list finds what the list left out.
    assert [name for name in source if name not in listed] == ["c"]
