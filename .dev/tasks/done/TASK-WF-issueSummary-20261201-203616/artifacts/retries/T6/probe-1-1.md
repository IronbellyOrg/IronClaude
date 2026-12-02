bd86e99709e057ccc8432bb1d02df17f8e76bbd4
family ac2-literal-phrase
defect form: a literal phrase the AC quotes appears only in another letter case, or only in the test and not in the file
command: grep -n -F "a test that fails without the change" src/superclaude/core/ISSUE-STANDARD.md tests/cli/test_issue_body_templates.py
before-output:
(no hit)
coupled sites: src/superclaude/core/ISSUE-STANDARD.md Done-when placeholder (line 87) and the assertion in test_standard_file_has_a_proposal_steps_item_and_a_failing_test_check (tests/cli/test_issue_body_templates.py:168)
after:
src/superclaude/core/ISSUE-STANDARD.md:54:- [ ] <REQUIRED. Name a test that fails without the change and passes with it: `<command>`, or "N/A: no automated test fits, and the manual check is: <what to run and what a pass looks like>".>
tests/cli/test_issue_body_templates.py:133:    assert "a test that fails without the change" in text
