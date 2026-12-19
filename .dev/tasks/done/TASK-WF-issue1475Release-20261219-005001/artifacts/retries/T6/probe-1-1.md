e982f3c1bd530929b970bd3ea831188ca39242a5
family vacuous-check: a check whose marker can only be touched by a step the runner never runs
command: grep -n 'mark' tests/skills/test_release_testing_run_test.py
before:
  37:pytestmark = pytest.mark.skipif(
  143:        self.mark = tmp_path / "must-not-exist"
  147:            GROUP_STEPS.replace("__MARK__", str(self.mark)), encoding="utf-8"
  194:    assert not fx.mark.exists()  # plan runs no block
  229:    assert not fx.mark.exists()
coupled sites: the fixture constructor, the plan test, the group test
after:
  37:pytestmark = pytest.mark.skipif(
  144:        self.mark = tmp_path / "must-not-exist"  # touched by a NOT RUN step
  149:            GROUP_STEPS.replace("__MARK__", str(self.mark)).replace(
  199:    assert not fx.ran.exists() and not fx.mark.exists()  # plan runs no block
  234:    assert fx.ran.exists() and not fx.mark.exists()  # NOT RUN steps stay unrun
family ac-not-green: an AC names a test command whose logged run has a failure
command: grep -n 'failed' <package>/artifacts/t6-test.log
before: 3:  1 failed, 464 passed (logged run of the 8 faster files)
coupled sites: ./artifacts/t6-test.log lines 2 to 4
after:
family evidence-missing: an AC asks for a statement that the log does not hold
command: grep -n 'size against' <package>/artifacts/t6-test.log
before: (no match)
coupled sites: ./artifacts/t6-test.log
after:
  6:size against the merge base with origin/integration (38317
