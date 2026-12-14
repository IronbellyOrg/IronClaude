89c7630f556151ca49d4a7edc27458e159aed79d
family: question-ending (F1.1)
defect form: the short ending Next: fix | resume is used for stops the plan does not list (index-locked, E-PLAN-NOT-REVIEWED, E-ARCHIVE-BLOCKED)
command: grep -n -E -e 'NO_RULING_STOPS|Next: fix \| resume|next_ending' src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py tests/skills/test_implement_unattended_report.py
before:
src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:473:NO_RULING_STOPS = ("index-locked", "E-PLAN-NOT-REVIEWED", "E-ARCHIVE-BLOCKED")
src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:612:def next_ending(stop, halt_reason) -> str:
src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:616:    if stop in NO_RULING_STOPS or halt_reason in INELIGIBLE_HALTS:
src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:617:        return "Next: fix | resume"
src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:639:    ending = "\n" + next_ending(stop, halt_reason)
tests/skills/test_implement_unattended_report.py:919:        extra = ["--question-file", str(env.text_file("q.txt", "Fix T3. Next: fix | resume"))]
tests/skills/test_implement_unattended_report.py:937:    q = wenv.text_file("q.txt", "Operator review did not run. Next: fix | resume")
tests/skills/test_implement_unattended_report.py:1078:        "Next: fix | resume"
tests/skills/test_implement_unattended_report.py:1244:    q = wenv.text_file("q.txt", "Fix T1. Next: fix | resume")
tests/skills/test_implement_unattended_report.py:1250:        "Fix T1. Next: fix | resume\nNext: fix | ruling | resume"
tests/skills/test_implement_unattended_report.py:1685:        assert question.endswith("\nNext: fix | resume") and "ruling" not in question.lower()
tests/skills/test_implement_unattended_report.py:1705:    assert c["blocked_question"].endswith("\nNext: fix | resume")
tests/skills/test_implement_unattended_report.py:1718:    assert c["blocked_question"].endswith("\nNext: fix | resume")  # the helper's ending, not the file's
tests/skills/test_implement_unattended_report.py:1728:    ["", "   \n", "Next: fix | resume\n", "\nNext: fix\nNext: resume\n"],
coupled sites: src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py (INELIGIBLE_HALTS, NO_RULING_STOPS, next_ending, build_question docstring) and the tests that assert the ending for index-locked, fail-review and E-ARCHIVE-BLOCKED rows in tests/skills/test_implement_unattended_report.py
