"""Wording regression for the launch-context plan-gate rules (issue 1339).

The plan gate (`quality-gates.md`) and the plan template (`00_mdtm_template_simple_task.md`)
carry the tested A1b wording: the four launch-context clauses, the narrow delivery-evidence
exception, the start-state bullet shape, the evidence-file shape and one worked example with
its counter-example. This file pins that wording. It proves the instructions are present; it
does not prove that a model obeys them (the evidence for that is single model calls, not real
`/sc:workflow` runs). Copy equality of the gate and template copies is pinned by
`test_workflow_criteria_citation.py` and `tests/commands/test_workflow_command.py`.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
REFS = ROOT / "src" / "superclaude" / "skills" / "sc-workflow-protocol" / "refs"
GATE = REFS / "quality-gates.md"
TEMPLATE = REFS / "00_mdtm_template_simple_task.md"

CITATION_BULLET = "- when `source.md` holds an `sc:issue:criteria` block"
LAUNCH_BULLET = "- Launch contexts:"
FULL_HEADING = "## Full (standard/deep)"

GATE_FRAGMENTS = {
    "clause-a": (
        "(a) A `## Task N:` that adds or changes a CLI command or flag, an automation or its "
        "prompt, a hook, or a rule an agent reads at session start holds at least one "
        "`- Start state:` bullet in its `Acceptance criteria:`, whether or not `source.md` "
        "holds a Launch contexts block."
    ),
    "optout-reads-no-id": "`- Start state: none, reads no runtime id at start: <file:line>`",
    "optout-launch-unchanged": "`- Start state: none, launch path unchanged: <file:line>`",
    "any-other-none": "any other `none` text is a STOP `E-GATE`",
    "clause-b": (
        "(b) When the block holds at least one `| LC-` row, every row whose Id source is not "
        "`withdrawn:` is on exactly one `Start state:` bullet inside the `Acceptance criteria:` "
        "of a `## Task N:` body"
    ),
    "clause-b-cells": (
        "that bullet's Trigger, Session, Binding, Runtime id and Id source values equal the "
        "row's cells"
    ),
    "clause-b-no-other-line": "no `LC-` id appears on any other plan line",
    "clause-c": (
        "(c) When the file passed to `/sc:workflow` sits in a folder that also holds "
        "`merged-requirements.md`"
    ),
    "clause-c-stop": "Otherwise STOP `E-GATE` and name the missing ids.",
    "clause-d": (
        "(d) If `source.md` holds `Launch contexts: not applicable` and also an angle-bracket "
        "placeholder whose text names an id or a Run, session, dispatch or automation, "
        "STOP `E-GATE`."
    ),
    "exception": (
        "One exception, a final task that runs the shipped command unchanged in a named start "
        "state and changes no file outside `./artifacts/`, is delivery evidence; it is defined "
        "in the task template's authoring comment."
    ),
    "evidence-is-a-summary": (
        "Task-owned evidence, launch evidence included, is a Markdown summary, so an "
        "acceptance criterion names it with a `.md` ending (e.g. `./artifacts/t2-test.md`); "
        "the summary of a command's output is written by `superclaude evidence capture`, and "
        "raw output (full logs, transcripts) is never placed under `./artifacts/`."
    ),
}

TEMPLATE_FRAGMENTS = {
    "exception": (
        "One exception: a final task that runs the shipped command unchanged in a start state "
        "named by the Source's `## Launch contexts` block is delivery evidence, not a "
        "verification-only task; its acceptance criteria hold the `Start state:` bullets and it "
        "changes no file outside `./artifacts/`."
    ),
    "one-bullet-per-row": (
        "give each `LC-` row that is not withdrawn exactly one bullet in the "
        "`Acceptance criteria:` of the task that delivers it"
    ),
    "bullet-shape": (
        "`- Start state: LC-3 automation, fresh, no Run bound; id: Run id from cmd: <command> "
        "(<file:line>); lookups: 0; expected: <result>; row: ./source.md#LC-3; evidence: "
        "./artifacts/t4-lc3.md`"
    ),
    "evidence-is-a-summary": (
        "Task-owned evidence, launch evidence included, is a Markdown summary whose name "
        "ends `.md`; the summary of a command's output is written by `superclaude evidence "
        "capture --kind <pytest|lint|command|diff|prompt|review|transcript> --out "
        "<name>.md --owner <plan slug> -- <command>`."
    ),
    "raw-never-in-artifacts": (
        "Raw output (full logs, transcripts) is never placed under ./artifacts/; capture "
        "keeps it in the ignored spool `.dev/evidence/`."
    ),
    "launch-capture": (
        "run `superclaude evidence capture --kind command --keep-first 1 --out <that file> "
        "--owner <plan slug> -- <exact command>`"
    ),
    "evidence-failed-run": "If the run did not work, replace the whole file with a `not run` file",
    "optout-reads-no-id": "`- Start state: none, reads no runtime id at start: <file:line>`",
    "optout-launch-unchanged": "`- Start state: none, launch path unchanged: <file:line>`",
    "none-is-a-claim": "A `none` bullet is a claim the reviewer checks against the diff.",
    "evidence-line-1": "Line 1: `LC-<n> result: works|not run|not applicable`.",
    "evidence-line-2": "Line 2: `argv: <exact command>`.",
    "evidence-exit-code": (
        "A `works` file then holds an exit code line (`exit code: <n>`) and the output."
    ),
    "evidence-not-run": (
        "a `not run` file carries `#<N>` (an issue number) or `issue: pending coordinator`"
    ),
    "works-needs-same-session": "Record `works` only for a row whose Session is `same`.",
    "example-intro": (
        "Worked example (taken from a different plan, shown for the shape only; its paths and "
        "command are not real targets)."
    ),
    "example-row": "| LC-2 | `pre-dispatch.sh` hook | worker-start | fresh | no Dispatch bound |",
    "example-bullet": (
        "- Start state: LC-2 worker-start, fresh, no Dispatch bound; id: Dispatch id from "
        "`cmd: orchestration worker-list --json (src/jobs/dispatch.py:44)`; lookups: 1; "
        "expected: no worker found stops and reports; row: ./source.md#LC-2; evidence: "
        "./artifacts/t4-lc2.md"
    ),
    "example-evidence-name": (
        "The evidence name carries the task number and the row number (`t4-lc2`)."
    ),
    "counter-example": (
        "Wrong shape, seen in real answers to this gate: an extra acceptance bullet that talks "
        "about a row in prose,"
    ),
    "counter-example-bullet": (
        "- LC-2 has Session `fresh`, so its evidence is `not run` or `not applicable`, "
        "never `works`."
    ),
    "counter-example-consequence": (
        "It carries an `LC-` id on a line that is not a `Start state:` bullet, and the gate "
        "stops on it."
    ),
}

BRITTLE = re.compile(r"template line", re.I)


def _flat(text: str) -> str:
    return " ".join(text.split())


def missing_wording(gate: str, template: str) -> list[str]:
    """Names of the pinned pieces of wording that the gate or template text lacks."""
    g, t = _flat(gate), _flat(template)
    problems = [f"gate:{k}" for k, v in GATE_FRAGMENTS.items() if v not in g]
    problems += [f"template:{k}" for k, v in TEMPLATE_FRAGMENTS.items() if v not in t]
    ordered = (
        0 <= g.find(CITATION_BULLET) < g.find(LAUNCH_BULLET) < g.find(FULL_HEADING)
        and g.find(LAUNCH_BULLET) >= 0
    )
    if not ordered:
        problems.append("gate:order")
    if BRITTLE.search(g) or BRITTLE.search(t):
        problems.append("brittle template-line reference")
    return problems


def _texts() -> tuple[str, str]:
    return GATE.read_text(encoding="utf-8"), TEMPLATE.read_text(encoding="utf-8")


def test_the_shipped_gate_and_template_carry_the_whole_wording():
    gate, template = _texts()
    assert missing_wording(gate, template) == []


def test_every_pinned_piece_is_a_non_empty_distinct_sentence():
    # An empty or repeated pin would make the removal checks below pass without checking anything.
    for pins in (GATE_FRAGMENTS, TEMPLATE_FRAGMENTS):
        assert pins and all(len(v) > 20 for v in pins.values())
        assert len(set(pins.values())) == len(pins)


@pytest.mark.parametrize("key", sorted(GATE_FRAGMENTS))
def test_removing_a_gate_clause_is_reported(key):
    gate, template = _texts()
    broken = _flat(gate).replace(GATE_FRAGMENTS[key], "", 1)
    assert broken != _flat(gate)
    assert f"gate:{key}" in missing_wording(broken, template)


@pytest.mark.parametrize("key", sorted(TEMPLATE_FRAGMENTS))
def test_removing_a_template_rule_is_reported(key):
    gate, template = _texts()
    broken = _flat(template).replace(TEMPLATE_FRAGMENTS[key], "", 1)
    assert broken != _flat(template)
    assert f"template:{key}" in missing_wording(gate, broken)


def test_the_launch_bullet_must_sit_between_the_citation_bullet_and_the_full_list():
    gate, template = _texts()
    start = gate.index(LAUNCH_BULLET)
    end = gate.index(FULL_HEADING)
    block = gate[start:end]
    moved = gate[:start] + gate[end:] + "\n" + block
    assert "gate:order" in missing_wording(moved, template)


def test_putting_back_the_template_line_sentence_is_reported():
    gate, template = _texts()
    old = gate.rstrip() + " It is defined at template line 18.\n"
    assert "brittle template-line reference" in missing_wording(old, template)


def test_every_evidence_example_name_is_a_markdown_summary():
    for text in _texts():
        names = re.findall(r"\./artifacts/[\w<>\[\]-]+\.\(?[a-z|]+", text)
        assert names and all(name.endswith(".md") for name in names), names


def test_neither_file_points_at_a_template_line_number():
    gate, template = _texts()
    assert not BRITTLE.search(gate)
    assert not BRITTLE.search(template)
