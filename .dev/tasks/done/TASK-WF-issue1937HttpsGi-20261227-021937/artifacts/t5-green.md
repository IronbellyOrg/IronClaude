argv: uv run pytest tests/skills/test_workflow_remediation.py -q -p no:cacheprovider --tb=short
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=8 of=20 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/t5-green-20261227T040635Z-f3f1e2a1.log sha256=f3f1e2a116492098ba9b71b974eb4c114fbde2853240ad601fc3769eca4a3a5b bytes=1965 lines=20 redactions=0
@@ raw 7-11 sha256=c7ccc3b708ccff043f82b7c536eb1f04e9d94a9f75ba29ca540a74af31ae437d
=================================== FAILURES ===================================
_ test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count __
tests/skills/test_workflow_remediation.py:3274: in test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count
    assert (
E   AssertionError: assert 'REM medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...]' in '# Remediation (Wave 4R)\n\nHow workflow repairs a reviewed plan. Blocking findings are repaired first; once no blocki...n an explicit owner order. `/sc:implement` refuses it there, because a managed plan must sit in `to-do/` or `done/`.\n'
@@ raw 18-20 sha256=cc93840f1bf3be27d9564cdc260baaf0e31bf6b26e847fdac4e4ccf19cb3b844
=========================== short test summary info ============================
FAILED tests/skills/test_workflow_remediation.py::test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count
1 failed, 388 passed, 1 warning in 14.66s
