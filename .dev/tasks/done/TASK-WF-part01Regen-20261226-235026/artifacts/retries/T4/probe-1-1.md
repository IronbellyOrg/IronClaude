73756aec39428a5009945e482febdd8adc3d22ca

## family hook-skip-hides-failure
defect form: a test skips itself on a sign that is also absent when the checked thing ran and gave the wrong answer, so a broken configuration is reported as skipped and not as failed
command: grep -n -B3 -E "pytest.skip|exceeds 1000 KB|check for added large files" tests/dev_archive/test_ignore_rules.py
before:
  43-@pytest.fixture
  44-def repo(tmp_path) -> Path:
  45-    if shutil.which("git") is None:
  46:        pytest.skip("git is not installed")
  --
  81-    """Output of the hook on the staged files; skips when the hook itself did not run."""
  82-    done = run(repo, *runner, "run", "check-added-large-files", timeout=600)
  83-    out = done.stdout + done.stderr
  84:    if "exceeds 1000 KB" not in out:
  85:        pytest.skip(
  --
  93-def test_the_hook_accepts_an_archive_and_refuses_the_same_file_elsewhere(repo):
  94-    runner = hook_runner()
  95-    if runner is None:
  96:        pytest.skip(
coupled sites: the three pytest.skip calls of tests/dev_archive/test_ignore_rules.py; no other test of tests/dev_archive skips
after:
  43-@pytest.fixture
  44-def repo(tmp_path) -> Path:
  45-    if shutil.which("git") is None:
  46:        pytest.skip("git is not installed")
  --
  82-    done = run(repo, *runner, "run", "check-added-large-files", timeout=600)
  83-    out = done.stdout + done.stderr
  84-    # pre-commit prints this result line whenever the hook ran, passed or failed
  85:    if "check for added large files" not in out:
  86:        pytest.skip(
  87-            "the check-added-large-files hook did not run here "
  88-            f"(exit {done.returncode}): {out.strip()[:300]}"
  89-        )
  90:    assert done.returncode == 1 and "exceeds 1000 KB" in out, out
  --
  94-def test_the_hook_accepts_an_archive_and_refuses_the_same_file_elsewhere(repo):
  95-    runner = hook_runner()
  96-    if runner is None:
  97:        pytest.skip(
