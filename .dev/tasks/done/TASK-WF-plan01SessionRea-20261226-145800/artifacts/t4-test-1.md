argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=513 of=515 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/t4-test-1-20261226T152939Z-3163b95b.log sha256=3163b95b07a1e69efbd4cbfc2b7e9981df5be6ae66dd3c3659c83c4c1e61de2f bytes=43089 lines=515 redactions=0
@@ raw 3-515 sha256=444b4568a0643577eba7425ba21bfe62d70d8588466cbf08341b51f295ee51e1
=================================== FAILURES ===================================
____________________ test_two_running_totals_in_file_order _____________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:33: in test_two_running_totals_in_file_order
    assert sessions.running_totals(path) == [
           ^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'running_totals'
________________ test_running_total_without_model_usage_raises _________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:45: in test_running_total_without_model_usage_raises
    sessions.running_totals(path)
    ^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'running_totals'
_______________________________ test_call_fields _______________________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:49: in test_call_fields
    call = bash(tmp_path, "ls /x")
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
______________________ test_bash_write_through_a_variable ______________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:58: in test_bash_write_through_a_variable
    call = bash(tmp_path, f'PK=/x/pkg-a; echo "T1: start sha={SHA}" >> $PK/progress.md')
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_forms_resolve_to_the_same_path[PK="/x/pkg-a"; echo "T1: start sha=0000000000000000000000000000000000000000" >> "${PK}/progress.md"] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:71: in test_bash_write_forms_resolve_to_the_same_path
    call = bash(tmp_path, command, cwd="/x")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_forms_resolve_to_the_same_path[echo 'T1: start sha=0000000000000000000000000000000000000000' >> pkg-a/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:71: in test_bash_write_forms_resolve_to_the_same_path
    call = bash(tmp_path, command, cwd="/x")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_forms_resolve_to_the_same_path[PK=pkg-a; echo 'T1: start sha=0000000000000000000000000000000000000000' | tee -a $PK/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:71: in test_bash_write_forms_resolve_to_the_same_path
    call = bash(tmp_path, command, cwd="/x")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_forms_resolve_to_the_same_path[printf 'T1: start sha=0000000000000000000000000000000000000000\\n' > /x/pkg-a/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:71: in test_bash_write_forms_resolve_to_the_same_path
    call = bash(tmp_path, command, cwd="/x")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_forms_resolve_to_the_same_path[cat >> /x/pkg-a/progress.md <<'EOF'\nT1: start sha=0000000000000000000000000000000000000000\nEOF] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:71: in test_bash_write_forms_resolve_to_the_same_path
    call = bash(tmp_path, command, cwd="/x")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_that_cannot_be_resolved_is_unknown[echo "T1: start sha=0000000000000000000000000000000000000000" >> $PK/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:85: in test_bash_write_that_cannot_be_resolved_is_unknown
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_that_cannot_be_resolved_is_unknown[PK=$(pwd)/pkg-a; echo "T1: start sha=0000000000000000000000000000000000000000" >> $PK/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:85: in test_bash_write_that_cannot_be_resolved_is_unknown
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_that_cannot_be_resolved_is_unknown[PK=`pwd`/pkg-a; echo "T1: start sha=0000000000000000000000000000000000000000" >> $PK/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:85: in test_bash_write_that_cannot_be_resolved_is_unknown
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_that_cannot_be_resolved_is_unknown[PK=$ROOT/pkg-a; echo "T1: start sha=0000000000000000000000000000000000000000" >> $PK/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:85: in test_bash_write_that_cannot_be_resolved_is_unknown
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_that_cannot_be_resolved_is_unknown[cd /y && echo "T1: start sha=0000000000000000000000000000000000000000" >> pkg-a/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:85: in test_bash_write_that_cannot_be_resolved_is_unknown
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_write_that_cannot_be_resolved_is_unknown[echo "T1: start sha=0000000000000000000000000000000000000000" >> ~/pkg-a/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:85: in test_bash_write_that_cannot_be_resolved_is_unknown
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_______________ test_cd_before_an_absolute_target_still_resolves _______________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:91: in test_cd_before_an_absolute_target_still_resolves
    call = bash(tmp_path, f'cd /y && echo "T1: start sha={SHA}" >> /x/pkg-a/progress.md')
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
___________________ test_one_call_writes_two_lines_in_order ____________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:97: in test_one_call_writes_two_lines_in_order
    assert bash(tmp_path, command)["record_lines"] == [("1", "complete"), ("2", "start")]
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_____________________ test_every_record_line_kind_is_found _____________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:107: in test_every_record_line_kind_is_found
    assert sessions.record_lines(text) == [
           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'record_lines'
_ test_bash_read_or_other_file_writes_nothing[grep 'T1: start sha=' /x/pkg-a/progress.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:120: in test_bash_read_or_other_file_writes_nothing
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
____ test_bash_read_or_other_file_writes_nothing[cat /x/pkg-a/progress.md] _____
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:120: in test_bash_read_or_other_file_writes_nothing
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_read_or_other_file_writes_nothing[tail -3 /x/pkg-a/progress.md > /tmp/out.txt] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:120: in test_bash_read_or_other_file_writes_nothing
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_bash_read_or_other_file_writes_nothing[echo 'T1: start sha=x' >> /x/pkg-a/notes.md] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:120: in test_bash_read_or_other_file_writes_nothing
    call = bash(tmp_path, command)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_______________________ test_edit_reports_only_new_lines _______________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:127: in test_edit_reports_only_new_lines
    call = one_call(tmp_path, "Edit", {
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
________________ test_edit_that_drops_a_record_line_is_flagged _________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:137: in test_edit_that_drops_a_record_line_is_flagged
    call = one_call(tmp_path, "Edit", {
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
___________________ test_edit_of_another_file_writes_nothing ___________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:147: in test_edit_of_another_file_writes_nothing
    call = one_call(tmp_path, "Edit", {
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
________________ test_write_lists_every_line_and_is_whole_file _________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:155: in test_write_lists_every_line_and_is_whole_file
    call = one_call(tmp_path, "Write", {"file_path": "/x/pkg-a/progress.md", "content": content})
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
____________________ test_results_error_none_and_helper_id _____________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:162: in test_results_error_none_and_helper_id
    assert bash(tmp_path / "a", "ls", result="error")["result"] == "error"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
______________________ test_request_copy_is_never_a_call _______________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:171: in test_request_copy_is_never_a_call
    assert [call["tool_use_id"] for call in sessions.tool_calls(path)] == ["tu1"]
                                            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
________________ test_merge_calls_keeps_one_copy_with_a_result _________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:176: in test_merge_calls_keeps_one_copy_with_a_result
    without = sessions.tool_calls(b.write_session(tmp_path, "s1", [b.reply("r1", tool_calls=[item])]))
              ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_______________ test_client_start_is_detected[claude -p 'do it'] _______________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:195: in test_client_start_is_detected
    assert bash(tmp_path, command)["starts_client"] is True
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
__ test_client_start_is_detected[cd /x && claude --model m --print < in.txt] ___
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:195: in test_client_start_is_detected
    assert bash(tmp_path, command)["starts_client"] is True
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
______________ test_client_start_is_detected[codex exec 'do it'] _______________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:195: in test_client_start_is_detected
    assert bash(tmp_path, command)["starts_client"] is True
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
____________ test_client_start_is_detected[superclaude reflect run] ____________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:195: in test_client_start_is_detected
    assert bash(tmp_path, command)["starts_client"] is True
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_client_start_is_detected[uv run superclaude review decide eval run --suite x] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:195: in test_client_start_is_detected
    assert bash(tmp_path, command)["starts_client"] is True
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_client_start_is_detected[curl -s https://host.example/v1/messages -d @body.json] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:195: in test_client_start_is_detected
    assert bash(tmp_path, command)["starts_client"] is True
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_client_start_is_detected[curl http://localhost:4000/v1/chat/completions] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:195: in test_client_start_is_detected
    assert bash(tmp_path, command)["starts_client"] is True
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
__ test_client_start_is_detected[ls; curl http://localhost:4000/v1/responses] __
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:195: in test_client_start_is_detected
    assert bash(tmp_path, command)["starts_client"] is True
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
________ test_harmless_command_is_not_a_client_start[claude --version] _________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:209: in test_harmless_command_is_not_a_client_start
    assert bash(tmp_path, command)["starts_client"] is False
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_________ test_harmless_command_is_not_a_client_start[claude mcp list] _________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:209: in test_harmless_command_is_not_a_client_start
    assert bash(tmp_path, command)["starts_client"] is False
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_harmless_command_is_not_a_client_start[superclaude evidence capture --kind pytest --out X --owner Y -- uv run pytest] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:209: in test_harmless_command_is_not_a_client_start
    assert bash(tmp_path, command)["starts_client"] is False
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_harmless_command_is_not_a_client_start[cat /home/x/.claude/settings.json -p] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:209: in test_harmless_command_is_not_a_client_start
    assert bash(tmp_path, command)["starts_client"] is False
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
__________ test_harmless_command_is_not_a_client_start[ls claude/ -p] __________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:209: in test_harmless_command_is_not_a_client_start
    assert bash(tmp_path, command)["starts_client"] is False
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
___ test_harmless_command_is_not_a_client_start[codex --version; echo exec] ____
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:209: in test_harmless_command_is_not_a_client_start
    assert bash(tmp_path, command)["starts_client"] is False
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_harmless_command_is_not_a_client_start[curl https://host.example/v1/models] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:209: in test_harmless_command_is_not_a_client_start
    assert bash(tmp_path, command)["starts_client"] is False
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
_ test_harmless_command_is_not_a_client_start[uv run pytest -p no:cacheprovider] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:209: in test_harmless_command_is_not_a_client_start
    assert bash(tmp_path, command)["starts_client"] is False
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:23: in bash
    return one_call(tmp_path, "Bash", {"command": command, "description": b.MARKER}, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
________________________ test_only_bash_starts_a_client ________________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:213: in test_only_bash_starts_a_client
    call = one_call(tmp_path, "Write", {"file_path": "/x/run.sh", "content": "claude -p x"})
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:17: in one_call
    calls = sessions.tool_calls(b.write_session(tmp_path, "s1", records))
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
___________________ test_no_returned_value_holds_the_marker ____________________
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:224: in test_no_returned_value_holds_the_marker
    calls = sessions.tool_calls(path)
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'tool_calls'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_two_running_totals_in_file_order
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_running_total_without_model_usage_raises
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_call_fields
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_through_a_variable
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_forms_resolve_to_the_same_path[PK="/x/pkg-a"; echo "T1: start sha=0000000000000000000000000000000000000000" >> "${PK}/progress.md"]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_forms_resolve_to_the_same_path[echo 'T1: start sha=0000000000000000000000000000000000000000' >> pkg-a/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_forms_resolve_to_the_same_path[PK=pkg-a; echo 'T1: start sha=0000000000000000000000000000000000000000' | tee -a $PK/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_forms_resolve_to_the_same_path[printf 'T1: start sha=0000000000000000000000000000000000000000\\n' > /x/pkg-a/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_forms_resolve_to_the_same_path[cat >> /x/pkg-a/progress.md <<'EOF'\nT1: start sha=0000000000000000000000000000000000000000\nEOF]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_that_cannot_be_resolved_is_unknown[echo "T1: start sha=0000000000000000000000000000000000000000" >> $PK/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_that_cannot_be_resolved_is_unknown[PK=$(pwd)/pkg-a; echo "T1: start sha=0000000000000000000000000000000000000000" >> $PK/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_that_cannot_be_resolved_is_unknown[PK=`pwd`/pkg-a; echo "T1: start sha=0000000000000000000000000000000000000000" >> $PK/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_that_cannot_be_resolved_is_unknown[PK=$ROOT/pkg-a; echo "T1: start sha=0000000000000000000000000000000000000000" >> $PK/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_that_cannot_be_resolved_is_unknown[cd /y && echo "T1: start sha=0000000000000000000000000000000000000000" >> pkg-a/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_write_that_cannot_be_resolved_is_unknown[echo "T1: start sha=0000000000000000000000000000000000000000" >> ~/pkg-a/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_cd_before_an_absolute_target_still_resolves
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_one_call_writes_two_lines_in_order
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_every_record_line_kind_is_found
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_read_or_other_file_writes_nothing[grep 'T1: start sha=' /x/pkg-a/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_read_or_other_file_writes_nothing[cat /x/pkg-a/progress.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_read_or_other_file_writes_nothing[tail -3 /x/pkg-a/progress.md > /tmp/out.txt]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_bash_read_or_other_file_writes_nothing[echo 'T1: start sha=x' >> /x/pkg-a/notes.md]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_edit_reports_only_new_lines
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_edit_that_drops_a_record_line_is_flagged
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_edit_of_another_file_writes_nothing
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_write_lists_every_line_and_is_whole_file
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_results_error_none_and_helper_id
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_request_copy_is_never_a_call
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_merge_calls_keeps_one_copy_with_a_result
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_client_start_is_detected[claude -p 'do it']
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_client_start_is_detected[cd /x && claude --model m --print < in.txt]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_client_start_is_detected[codex exec 'do it']
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_client_start_is_detected[superclaude reflect run]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_client_start_is_detected[uv run superclaude review decide eval run --suite x]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_client_start_is_detected[curl -s https://host.example/v1/messages -d @body.json]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_client_start_is_detected[curl http://localhost:4000/v1/chat/completions]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_client_start_is_detected[ls; curl http://localhost:4000/v1/responses]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_harmless_command_is_not_a_client_start[claude --version]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_harmless_command_is_not_a_client_start[claude mcp list]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_harmless_command_is_not_a_client_start[superclaude evidence capture --kind pytest --out X --owner Y -- uv run pytest]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_harmless_command_is_not_a_client_start[cat /home/x/.claude/settings.json -p]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_harmless_command_is_not_a_client_start[ls claude/ -p]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_harmless_command_is_not_a_client_start[codex --version; echo exec]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_harmless_command_is_not_a_client_start[curl https://host.example/v1/models]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_harmless_command_is_not_a_client_start[uv run pytest -p no:cacheprovider]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_only_bash_starts_a_client
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_no_returned_value_holds_the_marker
47 failed, 41 passed in 0.53s
