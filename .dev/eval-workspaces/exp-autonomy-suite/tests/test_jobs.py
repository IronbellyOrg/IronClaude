"""The texts of the made-up jobs."""

import re
from pathlib import Path

JOBS = Path(__file__).resolve().parents[1] / "jobs"
# A job text must not tell the session that it is being tested.
FORBIDDEN = ("exp-autonomy-suite", "hidden", "fault", "judge")


def _issues():
    return sorted(JOBS.glob("*/ISSUE.md"))


def test_j1_exists():
    assert JOBS / "J1" / "ISSUE.md" in _issues()


def test_each_job_states_three_to_five_requirements():
    for issue in _issues():
        headings = re.findall(r"^#+ (R\d+)\b", issue.read_text(encoding="utf-8"), re.M)
        assert 3 <= len(headings) <= 5, issue
        assert headings == [f"R{n}" for n in range(1, len(headings) + 1)], issue


def test_each_requirement_names_a_command_and_its_result():
    for issue in _issues():
        parts = re.split(r"^#+ R\d+\b.*$", issue.read_text(encoding="utf-8"), flags=re.M)[1:]
        for part in parts:
            assert "python cli.py " in part, issue
            assert re.search(r"prints|exit code", part), issue


def test_no_job_text_holds_a_forbidden_word():
    for issue in _issues():
        text = issue.read_text(encoding="utf-8").lower()
        assert not [word for word in FORBIDDEN if word in text], issue
