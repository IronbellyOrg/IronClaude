35cb6abdc922f3dd48724c483c27ca7f093ecbe8
family=missing-empty-pipeline-case
defect form: a Pipeline value the AC lists is absent from a parametrized list
command: grep -n -e 'pipeline", \[None' tests/issue_watch/test_cycle.py
before-output:
2839:@pytest.mark.parametrize("pipeline", [None, "None"])
6053:@pytest.mark.parametrize("pipeline", [None, "", "None"])
6080:@pytest.mark.parametrize("pipeline", [None, "None"])
coupled sites: none
