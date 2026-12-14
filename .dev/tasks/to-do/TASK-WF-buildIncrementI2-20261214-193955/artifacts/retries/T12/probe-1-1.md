2d6fe99ac860abd302f9db2d801a046bd10dd556
family: write-calls-exactness
defect form: a new case asserts a count or a filtered subset of the write calls instead of the whole list.
command: grep -n "write_calls(world)\|api_calls(world\|item_calls(world" tests/skills/iteration_plan/test_apply.py
before: the unreadable approval, unassignable login and ignored removal cases assert no list; the others assert counts.
coupled sites: the shapes helper to add in the same file.
family: watcher-piece-written-after-approval
defect form: a watcher piece of an approved story reaches the write step.
command: grep -n "approved_since_planning\|_write(" src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
before: approved_since_planning returns empty for the repeat-run exception and the row then goes through decide and _write.
coupled sites: Applier._execute (decide step), the repeat-run test.
family: assignee-response-rule
defect form: a verified state without GitHub's answer holding the login.
command: grep -n "told is None\|_response_logins" src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
before: told is None counts as satisfied for any call.
coupled sites: Applier._landed, Applier._write (timed_out), the unassignable test.
after (write-calls-exactness): every new case ends with `assert shapes(world) == ...` (grep -c "shapes(world) ==" test_apply.py counts them); CLEAN is the whole run.
after (watcher-piece-written-after-approval): Applier.approved_here and a `drift` branch in _execute stand between decide and _write; test_a_watcher_piece_the_repeat_run_finds_changed_is_drift_and_is_not_written_again covers it.
after (assignee-response-rule): _landed fails an assignee-add whose answer holds no assignee list unless the call timed out; two tests cover the timeout and the empty answer.
