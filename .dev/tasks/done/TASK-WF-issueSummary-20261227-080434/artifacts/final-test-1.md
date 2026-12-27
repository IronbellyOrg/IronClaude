argv: uv run --no-sync pytest tests/commands tests/skills/test_worker_contract.py -q -p no:cacheprovider -W ignore
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=8 of=43 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-080434/final-test-1-20261227T102216Z-accd4568.log sha256=accd456806d2fcb9a98d582c97c4cd9e04db9b3cb72959c73849d7cabce464e3 bytes=3907 lines=43 redactions=0
@@ raw 36-43 sha256=e41c640861b576f664c5d9557586edd717f628e1f4a130aaf23e3805eeedfa9f
=================================== FAILURES ===================================
________________ test_skill_required_input_and_output_contract _________________
tests/commands/test_auggie_review_engine.py:285: in test_skill_required_input_and_output_contract
    assert "--force" in req and "`git diff --merge-base <base>`" in req
E   AssertionError: assert ('--force' in '## Required Input (STOP if missing)\n\nThe skill receives one of three target modes from `/sc:auggie-review`:\n\n| Mo...ed (see Wave 0 step 1)\n\n**WARN (proceed)** if:\n\n- More than 30 files changed (recommend `--focus` to scope down)\n' and '`git diff --merge-base <base>`' in '## Required Input (STOP if missing)\n\nThe skill receives one of three target modes from `/sc:auggie-review`:\n\n| Mo...ed (see Wave 0 step 1)\n\n**WARN (proceed)** if:\n\n- More than 30 files changed (recommend `--focus` to scope down)\n')
=========================== short test summary info ============================
FAILED tests/commands/test_auggie_review_engine.py::test_skill_required_input_and_output_contract
1 failed, 2453 passed in 13.19s
