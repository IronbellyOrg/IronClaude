9fd4423368648183cf58d774b8b93a65ee40f814
family: preflight-cache
search: grep -n -F -e "base = private / " -e "UnitKey(" -e "run_id=" -- src/superclaude/cli/review/grader_eval/runner.py
before: runner.py:446 (preflight call folder), :449 (preflight unit key), :457 (preflight run id); the run-stage units at :130 to :180 hold the effort in no key either but a scored run never changes its effort after the freeze
coupled sites: the preflight row's effort field and the test of the preflight rows
after: runner.py preflight units now hold the effort in the call folder, unit key and run id; test_preflight_at_another_effort_makes_a_new_call added
