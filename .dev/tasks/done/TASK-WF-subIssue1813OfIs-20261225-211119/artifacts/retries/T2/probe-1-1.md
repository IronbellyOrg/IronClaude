6c9236c7f48b6b64cc6478e0d7ec8d51834ee4c9
family: fail-first-evidence
defect form: a new test of this task has no saved failing run in the failing-run log
command: grep -n -e 'keeps_spaces_of_the_folder_name' .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log tests/swarm/test_inv007_empty_pool.py
before:
tests/swarm/test_inv007_empty_pool.py:269:def test_emit_env_missing_contract_keeps_spaces_of_the_folder_name(
coupled sites: src/superclaude/cli/swarm/commands.py lines 2010 to 2013 (a comment the new refusal of this task made untrue: it says a run without an output folder exists; finding F1.2); search: grep -n -e 'spec-only smoke path' -e 'without a materialised output directory' src/superclaude/cli/swarm/commands.py gave lines 2012 and 2013
after:
.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log:146:command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_inv007_empty_pool.py -k keeps_spaces_of_the_folder_name -rA
.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log:149:________ test_emit_env_missing_contract_keeps_spaces_of_the_folder_name ________
.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log:150:tests/swarm/test_inv007_empty_pool.py:278: in test_emit_env_missing_contract_keeps_spaces_of_the_folder_name
.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log:164:FAILED tests/swarm/test_inv007_empty_pool.py::test_emit_env_missing_contract_keeps_spaces_of_the_folder_name
tests/swarm/test_inv007_empty_pool.py:269:def test_emit_env_missing_contract_keeps_spaces_of_the_folder_name(
after (coupled-site search, no hit left):
