e870f8659026cdb092a28ca6040d391c42e7f3bf
family: timeout-not-skipped (a skip decided by the text of an answer without the exit code)
command: grep -nE 'log not found|HTTP 410|rc -ne 0|rc=' src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
before:
  161:        out=$(gh_call run view "$id" --repo "$CODER_REPO_ARG" --log 2>&1) && rc=0 || rc=$?
  165:            if [ "$event" != workflow_dispatch ] && { [[ "$out" == *"log not found"* ]] || [[ "$out" == *"HTTP 410"* ]]; }; then
coupled sites: tests/skills/test_release_testing_build_template.py test_the_log_of_an_old_scheduled_run_that_is_gone_is_skipped_with_a_note and test_another_failure_for_a_scheduled_run_is_not_skipped (the tests of the skip rule)
after: 
