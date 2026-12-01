"""Historical owner approval and release gates, always checked together.

Run explicitly with external authentic evidence; ordinary tests cannot approve these gates.
"""

import re
from pathlib import Path

import superclaude.cli.observe.commands as commands


def _check_owner_record(evidence_root):
    text = Path(commands.__file__).read_text(encoding="utf-8")
    found = re.findall(r"^QUESTION_GATE_PASSED = (True|False)(.*)$", text, re.M)
    assert len(found) == 1 and (found[0][0] == "True") is commands.QUESTION_GATE_PASSED
    if commands.QUESTION_GATE_PASSED:  # no True without a cited, existing owner record
        record = re.search(r"owner record: (\S+)", found[0][1])
        assert record, "the guard is True but no owner record is cited"
        root = evidence_root
        assert (root / record.group(1)).is_file()
    assert "release-gates.md" in text and "Task 18" in text


def _check_link_gate(evidence_root):
    text = Path(commands.__file__).read_text(encoding="utf-8")
    found = re.findall(r"^QUESTION_LINK_PASSED = (True|False)(.*)$", text, re.M)
    assert len(found) == 1 and (found[0][0] == "True") is commands.QUESTION_LINK_PASSED
    if commands.QUESTION_LINK_PASSED:  # no True without the recorded gate section
        gates = evidence_root / (
            ".dev/issues/409/bmad/spec-orca-observer/release-gates.md"
        )
        body = gates.read_text(encoding="utf-8")
        assert "## QUESTION-LINK" in body and "QUESTION-LINK: passed" in body
        assert "release-gates.md" in found[0][1] and "QUESTION-LINK" in found[0][1]


def test_owner_approval_and_release_gates(evidence_root):
    _check_owner_record(evidence_root)
    _check_link_gate(evidence_root)
