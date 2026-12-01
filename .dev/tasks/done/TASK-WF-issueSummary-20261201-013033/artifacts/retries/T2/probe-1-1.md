e98f81d5a85185b5f1a3aa9b423638f1d479bead
# probe for review r1-1 (written after the fix was drafted; before-output from the reviewer's cited lines)

## family mutation-guard
defect form: the weak-scorer check does not run the real assertion against the mutated scorer
command: grep -n -E "_finds_702|_title_only_screen" tests/skills/test_issue_candidate_overlap.py
coupled sites: none outside the test module
after:
46:def _title_only_screen(description: str, candidates: list[dict], limit=None):
63:def _finds_702(screen) -> bool:
70:    assert _finds_702(overlap.screen)
75:    assert _finds_702(_title_only_screen) is False

## family distractor-shortlist
defect form: a distractor named by the AC is shortlisted
command: grep -n -E "COVERAGE|needed" src/superclaude/skills/sc-issue-protocol/scripts/candidate_overlap.py
coupled sites: the module docstring (updated), tests test_the_closeout_issues_are_not_shortlisted and test_only_702_is_shortlisted_among_the_nine
after:
36:COVERAGE = 0.5
70:    needed = max(MIN_SHARED, math.ceil(COVERAGE * len(wanted)))
81:                "shortlisted": len(shared) >= needed,
