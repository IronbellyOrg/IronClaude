"""Task 17 acceptance check: settle.sh refuses a [fix_approach] criterion and accepts the others.

Run from the repo root:
  PYTHONPATH=. uv run pytest -p no:cacheprovider .dev/tasks/to-do/<pkg>/artifacts/checks/closeout_t17_check.py
"""

from tests.skills.test_closeout_protocol import (  # noqa: F401  (scratch is a fixture)
    _expect_line,
    _no_write_and_refused,
    issue_with_verdict,
    make_world,
    scratch,
    verdict_text,
)


def test_a_done_verdict_citing_fix_approach_is_refused(scratch):
    make_world(scratch)
    text = verdict_text().replace("[done_when]", "[fix_approach]")
    assert "[fix_approach]" in text
    res = issue_with_verdict(scratch, text)
    _no_write_and_refused(res, scratch)
    assert res.stderr.strip()


def test_a_done_verdict_with_acceptance_and_test_plan_criteria_passes(scratch):
    make_world(scratch)
    criteria = [
        "- [acceptance] The widget works | delivered | PR #34: a.py, b.py",
        "- [test_plan] A test covers the widget | delivered | PR #34: a.py",
    ]
    res = issue_with_verdict(scratch, verdict_text(criteria=criteria))
    _expect_line(res, "ISSUE", 0, how="closed_now")
