argv: uv run pytest tests/skills/test_workflow_remediation.py -q -p no:cacheprovider --tb=line -k 'report_template or step_5_1'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=19 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/t4-red-20261227T031158Z-28713e97.log sha256=28713e973565375be9bc83679b4981eb1de41e01d92a4d01e226eb7ef6278d3a bytes=2302 lines=19 redactions=0
@@ raw 2-8 sha256=ccf64eda61a41d7ce719b256476e3b4106f02c6f343a3a9d85f2a9e6c061d5e8
=================================== FAILURES ===================================
E   IndexError: list index out of range
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:3047: IndexError: list index out of range
E   IndexError: list index out of range
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:3047: IndexError: list index out of range
E   assert '`## Findings block` section of `refs/report-template.md`' in "**Step 5.1 (write the report draft, hand it to the evidence validator, publish it).** This is the Wave 5 step that wr...beforehand, and the publish step records the contract's hash), and hand it to the caller once the report is published."
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:3090: assert '`## Findings block` section of `refs/report-template.md`' in "**Step 5.1 (write the report draft, hand it to the evidence validator, publish it).** This is the Wave 5 step that wr...beforehand, and the publish step records the contract's hash), and hand it to the caller once the report is published."
@@ raw 15-19 sha256=1bca4a47535660cbebc62dc7e2fa155ef404a5fcdb56db93c7528deae8bdc63b
=========================== short test summary info ============================
FAILED tests/skills/test_workflow_remediation.py::test_report_template_requires_the_findings_block_of_a_full_panel_report
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_reads_the_example_block_of_the_report_template
FAILED tests/skills/test_workflow_remediation.py::test_reflect_step_5_1_writes_the_findings_block_into_the_draft
3 failed, 383 deselected, 1 warning in 0.71s
