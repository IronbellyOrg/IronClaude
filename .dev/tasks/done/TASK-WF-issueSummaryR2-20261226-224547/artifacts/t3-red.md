argv: uv run pytest tests/skills/test_workflow_remediation.py::test_workflow_wording_states_the_medium_pass -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=8 of=15 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryR2-20261226-224547/t3-red-20261226T231951Z-f1bee573.log sha256=f1bee573b4dd20de7c566a9133bedefecac4023c80d4496f57a3b3fa10201178 bytes=1650 lines=15 redactions=0
@@ raw 2-6 sha256=cd2d5673471a5e9cb2effbc187cef51358a850b4044b6236611bd0bf72e27150
=================================== FAILURES ===================================
_________________ test_workflow_wording_states_the_medium_pass _________________
tests/skills/test_workflow_remediation.py:3111: in test_workflow_wording_states_the_medium_pass
    assert (
E   AssertionError: assert 'Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief, except th...eparate Medium pass after no blocking finding is open, and then runs one final review outside the cap of 2 fix cycles.' in '---\nname: Pragmatic\ndescription: Direct, plain-English communication with evidence-based implementation and quality...et.\n- When scaffolding is present, declare it AS scaffolding explicitly; NEVER let a stub read as finished or real.\n'
@@ raw 13-15 sha256=5800738b5a84420328a71cd13a0a76b7a38630e3709d70b72c76a4db36b0abb8
=========================== short test summary info ============================
FAILED tests/skills/test_workflow_remediation.py::test_workflow_wording_states_the_medium_pass
1 failed, 1 warning in 8.15s
