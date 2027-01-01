import importlib.util
from pathlib import Path

from superclaude.cli.issue_pipeline.claim_status import STATUS_WORDS
from superclaude.cli.issue_watch.predicates import ALLOWED_STATUSES
from superclaude.cli.project_setup import requirements as req

SCRIPT = Path(__file__).resolve().parents[2] / (
    "src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py"
)


def _skill():
    spec = importlib.util.spec_from_file_location("issue_prepare_for_setup", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    import sys

    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_rows_are_exactly_the_planned_ids_with_their_marks():
    ids = [
        f"{p}-{n}"
        for p, top in (("O", 5), ("R", 13), ("P", 7), ("C", 9), ("T", 5))
        for n in range(1, top + 1)
    ]
    assert [r.id for r in req.REQUIREMENTS] == ids
    recommended = {"R-7", "R-8", "R-9", "R-10", "R-11", "R-12", "R-13", "P-5", "P-7"}
    recommended |= {f"T-{n}" for n in range(1, 6)}
    assert {r.id for r in req.REQUIREMENTS if not r.required} == recommended


def test_names_agree_with_the_code_and_the_issue_skill():
    assert sorted(req.STATUS_OPTIONS) == sorted(STATUS_WORDS)
    assert set(ALLOWED_STATUSES) <= set(req.STATUS_OPTIONS)
    skill = _skill()
    assert tuple(skill.STATUS_WORDS.values()) == req.ISSUE_STATUS_OPTIONS
    assert set(req.ISSUE_STATUS_OPTIONS) <= set(req.STATUS_OPTIONS)
    assert tuple(skill.LEVEL_WORDS.values()) == req.PIPELINE_OPTIONS
    assert tuple(skill.COMPLEXITY_WORDS.values()) == req.COMPLEXITY_OPTIONS
    assert tuple(skill.PRIORITY_WORDS.values()) == req.PRIORITY_OPTIONS
