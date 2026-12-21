f058d39cb9b2295616cf2bebf315f64e3cbc2914
## family question-test-left
defect: a test of the removed QUESTION follow_up line is left
cmd: grep -n -F -e QUESTION -e no_medium_finding_means_no_question tests/skills/test_release_testing_record.py
before:
1256:    assert not [ln for ln in res.lines if ln.startswith("QUESTION")]  # nothing is asked
1266:def test_no_medium_finding_means_no_question(repo: ScratchRepo, world: World) -> None:
1269:    assert not [ln for ln in res.lines if ln.startswith(("QUESTION", "MEDIUM"))]
after:
1256:    assert not [ln for ln in res.lines if ln.startswith("QUESTION")]  # nothing is asked
