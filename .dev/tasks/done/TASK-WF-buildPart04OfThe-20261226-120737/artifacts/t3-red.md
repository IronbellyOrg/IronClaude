argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=663 of=665 truncated=no
raw: .dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/t3-red-20261226T222625Z-98562a01.log sha256=98562a012a7ec084cbfda82ef5e7bd1cd2ab98b4fa730fe11e9679f3a1dc3b10 bytes=53788 lines=665 redactions=0
@@ raw 3-665 sha256=bcd8db7ee3a6fd4443d1c96bee0cea3dd78ec0e7e1e3981bd710a11104c3b94b
=================================== FAILURES ===================================
______________ test_a_call_gets_only_the_allow_listed_environment ______________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:216: in test_a_call_gets_only_the_allow_listed_environment
    process = sides.CleanProcess(prompt="p", output_file=tmp_path / "o", error_file=tmp_path / "e")
              ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'CleanProcess'
________ test_a_sign_in_held_only_by_the_settings_file_reaches_the_call ________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:230: in test_a_sign_in_held_only_by_the_settings_file_reaches_the_call
    env = sides.child_env(tmp_path / "call", "m")
          ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'child_env'
_______________ test_a_call_without_a_gateway_address_is_refused _______________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:238: in test_a_call_without_a_gateway_address_is_refused
    sides.child_env(tmp_path / "call", "m")
    ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'child_env'
____ test_known_secrets_hold_the_header_value_and_its_part_after_the_colon _____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:242: in test_known_secrets_hold_the_header_value_and_its_part_after_the_colon
    got = sides.known_secrets({"ANTHROPIC_CUSTOM_HEADERS": "x-key: made-up-header-1234\nx-b: short", "ANTHROPIC_API_KEY": "k"})
          ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'known_secrets'
_______ test_tokens_come_from_the_result_record_and_not_from_the_replies _______
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:269: in test_tokens_come_from_the_result_record_and_not_from_the_replies
    got = read([reply(), result()])
          ^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
________________ test_a_usage_table_is_summed_over_its_entries _________________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:275: in test_a_usage_table_is_summed_over_its_entries
    assert read([reply(), result(table={"m": entry()})])["tokens"] == {"input": 10, "cache_write": 20, "cache_read": 30, "output": 40}
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records0-0-served-model-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records1-0-served-model-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records2-1-service-error-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
____ test_what_breaks_a_call_and_what_only_limits_it[records3-1-None-turns] ____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records4-1-service-error-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records5-1-service-error-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records6-1-service-error-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records7-124-service-error-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records8-124-service-error-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
__ test_what_breaks_a_call_and_what_only_limits_it[records9-0-no-tokens-None] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records10-0-no-tokens-None] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records11-1-served-model-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
____ test_what_breaks_a_call_and_what_only_limits_it[records12-0-None-None] ____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records13-0-served-model-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
_ test_what_breaks_a_call_and_what_only_limits_it[records14-0-outside-read-None] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
____ test_what_breaks_a_call_and_what_only_limits_it[records15-0-None-None] ____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:300: in test_what_breaks_a_call_and_what_only_limits_it
    got = read(records, exit_code)
          ^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
___ test_a_time_limit_without_a_result_record_keeps_the_summed_reply_tokens ____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:308: in test_a_time_limit_without_a_result_record_keeps_the_summed_reply_tokens
    got = read([reply(usage={"input_tokens": 99}), reply(usage=usage), reply(usage=usage, ident="msg2")], 124)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
______ test_the_served_model_is_the_requested_one_another_one_or_unknown _______
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:314: in test_the_served_model_is_the_requested_one_another_one_or_unknown
    assert read([reply("m[1m]"), result()], requested="m")["served"] == "m"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:265: in read
    return sides.read_call(raw, requested, exit_code, Path(cwd), Path(own))
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'read_call'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input0-False] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input1-False] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input2-False] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input3-False] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input4-False] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input5-False] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input6-False] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input7-False] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Write-tool_input8-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Edit-tool_input9-False] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Grep-tool_input10-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Grep-tool_input11-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input12-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input13-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input14-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input15-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input16-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input17-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input18-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input19-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input20-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input21-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input22-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input23-False] __
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input24-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input25-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input26-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input27-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input28-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Grep-tool_input29-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input30-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input31-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input32-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input33-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input34-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input35-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input36-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input37-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input38-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input39-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input40-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input41-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input42-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input43-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input44-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input45-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input46-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input47-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input48-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input49-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input50-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input51-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input52-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input53-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input54-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input55-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input56-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input57-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input58-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
__ test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input59-True] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:375: in test_a_read_outside_the_folders_of_a_call_is_seen
    assert bool(sides.outside(tool, filled_in, cwd, own)) is out
                ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
_ test_a_folder_named_by_its_real_path_or_through_a_link_counts_as_the_calls_own _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:382: in test_a_folder_named_by_its_real_path_or_through_a_link_counts_as_the_calls_own
    assert sides.outside("Read", {"file_path": f"{cwd}/a.py"}, spelled, own) is None
           ^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'outside'
_________ test_a_read_only_call_and_a_writing_call_get_their_arguments _________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:439: in test_a_read_only_call_and_a_writing_call_get_their_arguments
    got = sides.call_models([stand(1), stand(2, tools="default"), stand(3, tools="")], Stand)
          ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_models'
_________ test_two_calls_are_both_started_before_either_is_waited_for __________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:453: in test_two_calls_are_both_started_before_either_is_waited_for
    got = sides.call_models([stand(1), stand(2)], Stand)
          ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_models'
_______ test_a_broken_first_call_still_returns_the_record_of_the_second ________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:460: in test_a_broken_first_call_still_returns_the_record_of_the_second
    got = sides.call_models([stand(1), stand(2)], Stand)
          ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_models'
_____ test_the_measured_seconds_stand_in_when_the_result_record_gives_none _____
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:467: in test_the_measured_seconds_stand_in_when_the_result_record_gives_none
    got = sides.call_model(Stand, **stand(1))
          ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_model'
_____________ test_no_sign_in_value_is_saved_and_no_raw_file_stays _____________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:479: in test_no_sign_in_value_is_saved_and_no_raw_file_stays
    got = sides.call_model(Stand, **stand(1))
          ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_model'
__________ test_an_interruption_stops_both_calls_and_still_cleans_up ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:492: in test_an_interruption_stops_both_calls_and_still_cleans_up
    sides.call_models([stand(1), stand(2)], Stand)
    ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_models'
___________ test_no_group_is_killed_without_a_real_process_id[None] ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:504: in test_no_group_is_killed_without_a_real_process_id
    assert sides.call_model(Stand, **stand(1))["broken"] is None and Stand.killed == []
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_model'
_____________ test_no_group_is_killed_without_a_real_process_id[0] _____________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:504: in test_no_group_is_killed_without_a_real_process_id
    assert sides.call_model(Stand, **stand(1))["broken"] is None and Stand.killed == []
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_model'
_____________ test_no_group_is_killed_without_a_real_process_id[1] _____________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:504: in test_no_group_is_killed_without_a_real_process_id
    assert sides.call_model(Stand, **stand(1))["broken"] is None and Stand.killed == []
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_model'
____________ test_no_group_is_killed_without_a_real_process_id[12] _____________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:504: in test_no_group_is_killed_without_a_real_process_id
    assert sides.call_model(Stand, **stand(1))["broken"] is None and Stand.killed == []
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_model'
________________ test_a_group_that_is_already_gone_is_no_error _________________
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:511: in test_a_group_that_is_already_gone_is_no_error
    assert sides.call_model(Stand, **stand(1))["broken"] is None
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_model'
__ test_a_second_call_that_cannot_start_leaves_the_first_stopped_and_cleaned ___
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:517: in test_a_second_call_that_cannot_start_leaves_the_first_stopped_and_cleaned
    sides.call_models([stand(1), stand(2)], Stand)
    ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_models'
_ test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start[change0] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:526: in test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start
    sides.call_models([stand(1), stand(2, **change)], Stand)
    ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_models'
_ test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start[change1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:526: in test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start
    sides.call_models([stand(1), stand(2, **change)], Stand)
    ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_models'
_ test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start[change2] _
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:526: in test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start
    sides.call_models([stand(1), stand(2, **change)], Stand)
    ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'sides' has no attribute 'call_models'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_call_gets_only_the_allow_listed_environment
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_sign_in_held_only_by_the_settings_file_reaches_the_call
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_call_without_a_gateway_address_is_refused
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_known_secrets_hold_the_header_value_and_its_part_after_the_colon
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_tokens_come_from_the_result_record_and_not_from_the_replies
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_usage_table_is_summed_over_its_entries
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records0-0-served-model-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records1-0-served-model-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records2-1-service-error-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records3-1-None-turns]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records4-1-service-error-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records5-1-service-error-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records6-1-service-error-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records7-124-service-error-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records8-124-service-error-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records9-0-no-tokens-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records10-0-no-tokens-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records11-1-served-model-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records12-0-None-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records13-0-served-model-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records14-0-outside-read-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_what_breaks_a_call_and_what_only_limits_it[records15-0-None-None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_time_limit_without_a_result_record_keeps_the_summed_reply_tokens
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_served_model_is_the_requested_one_another_one_or_unknown
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input0-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input1-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input2-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input3-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input4-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input5-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input6-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input7-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Write-tool_input8-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Edit-tool_input9-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Grep-tool_input10-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Grep-tool_input11-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input12-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input13-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input14-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input15-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input16-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input17-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input18-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input19-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input20-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input21-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input22-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input23-False]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input24-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input25-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input26-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input27-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input28-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Grep-tool_input29-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input30-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input31-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input32-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input33-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input34-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input35-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input36-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input37-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input38-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input39-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input40-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input41-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input42-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input43-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input44-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input45-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input46-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input47-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input48-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input49-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input50-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input51-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input52-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input53-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input54-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input55-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Bash-tool_input56-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Glob-tool_input57-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input58-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_outside_the_folders_of_a_call_is_seen[Read-tool_input59-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_folder_named_by_its_real_path_or_through_a_link_counts_as_the_calls_own
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_read_only_call_and_a_writing_call_get_their_arguments
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_two_calls_are_both_started_before_either_is_waited_for
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_broken_first_call_still_returns_the_record_of_the_second
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_the_measured_seconds_stand_in_when_the_result_record_gives_none
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_no_sign_in_value_is_saved_and_no_raw_file_stays
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_an_interruption_stops_both_calls_and_still_cleans_up
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_no_group_is_killed_without_a_real_process_id[None]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_no_group_is_killed_without_a_real_process_id[0]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_no_group_is_killed_without_a_real_process_id[1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_no_group_is_killed_without_a_real_process_id[12]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_group_that_is_already_gone_is_no_error
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_second_call_that_cannot_start_leaves_the_first_stopped_and_cleaned
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start[change0]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start[change1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py::test_a_call_inside_this_checkout_or_without_a_model_is_refused_before_any_start[change2]
100 failed, 29 passed in 4.05s
