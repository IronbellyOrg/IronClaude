fa39b222e6d79f99aadbeb89aefc557556ba8b13 tree=018a811d23fb2a2ad9bf8cfa3f7876a60450d1ca
F1.1 resolved
AC marks: T1.AC1 unmet (F2.1); T1.AC2 met (t1-green.log:7, common.sh:95,99-102); T1.AC3 met (a6-baseline.md:27-29); T1.AC4 met (common.sh:40-44,95-174,190-192); T1.AC5 met (common.sh:89-177, 92, 43)
F2.1 sev=blocking trigger=B1 ac=T1.AC1 at=tests/skills/test_release_testing_build_template.py:108 anchor="The new tests in `tests/skills/test_release_testing_build_template.py` fail before the `common.sh` edit (output saved to `./artifacts/t1-red.log`) and pass after it." chk=y,n,n,n family=red-evidence fix=Make test_a_value_that_starts_with_a_dash_is_refused_for_each_coder_flag assert the flag-specific message through refused(...), then rerun the red run and re-save t1-red.log first=A1 origin=late: the three dash-value cases pass at the start sha because unknown argument also exits 2 with empty stdout, so they do not show the new refusal
F2.1 resolved
