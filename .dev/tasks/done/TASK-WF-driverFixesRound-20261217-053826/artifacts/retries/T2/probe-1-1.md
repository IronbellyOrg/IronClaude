d56c4f1ab557a670376290bf50d966126b0ba8c9
family T2-test-c-mixed-assertions: defect form: a test meant as a control (passes before and after) also asserts the new behaviour. search: grep -n "WEB-12" tests/skills/iteration_plan/test_rulings.py. coupled sites: tests (a) and (b) already assert the stub case.

after: grep -n "WEB-12" tests/skills/iteration_plan/test_rulings.py: test (c) no longer asserts the stub story WEB-12.
