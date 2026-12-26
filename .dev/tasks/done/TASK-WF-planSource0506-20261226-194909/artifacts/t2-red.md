argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=352 of=356 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/t2-red-20261226T200921Z-bc1a9ee6.log sha256=bc1a9ee686cdcce3839b0ccfb65f7f384717ee8e1bfdc53c5b515397d849dfcb bytes=26183 lines=356 redactions=0
@@ raw 5-356 sha256=1630e0e4b6c1a86b344ddbeade6d3baa859453da955b4183e6396a4a03c89353
=================================== FAILURES ===================================
________________ test_valid_call_gives_reply_file_and_usage_row ________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:156: in test_valid_call_gives_reply_file_and_usage_row
    row, parsed = call(tmp_path, said("m1", tool("Read", file_path=PACKET)), said("m2", text(reply), ts=LAST))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
___________________ test_another_served_model_fails_the_call ___________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:169: in test_another_served_model_fails_the_call
    row, parsed = call(tmp_path, said("m1", text(answers("f1", "f2")), model="gpt-6.1-sol"))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
____________ test_leak_check[block0-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
___________ test_leak_check[block1-failed:leak search with no path] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
___________ test_leak_check[block2-failed:leak search with no path] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
____________ test_leak_check[block3-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
____________ test_leak_check[block4-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
____________ test_leak_check[block5-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
____________ test_leak_check[block6-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
____________ test_leak_check[block7-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
________________ test_leak_check[block8-failed:leak tool Bash] _________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
________________________ test_leak_check[block9-valid] _________________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
________________________ test_leak_check[block10-valid] ________________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
________________________ test_leak_check[block11-valid] ________________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
________________________ test_leak_check[block12-valid] ________________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
___________ test_leak_check[block13-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
___________ test_leak_check[block14-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
___________ test_leak_check[block15-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
___________ test_leak_check[block16-failed:leak outside the export] ____________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
________________________ test_leak_check[block17-valid] ________________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
________________________ test_leak_check[block18-valid] ________________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:198: in test_leak_check
    assert status_of(tmp_path, block) == status
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:150: in status_of
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
______________ test_leak_names_the_first_call_that_is_not_allowed ______________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:204: in test_leak_names_the_first_call_that_is_not_allowed
    assert collect.leak(calls, EXPORT, PACKET) == "search with no path"
           ^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'leak'
__________ test_a_rejected_call_is_recorded_once_and_never_sent_again __________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:210: in test_a_rejected_call_is_recorded_once_and_never_sent_again
    row, parsed = call(tmp_path, said("m1", text(cut)))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
_______________________________ test_reply_shape _______________________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:222: in test_reply_shape
    row, parsed = call(tmp_path, said("m1", text(json.dumps({"answers": "f1 and f2"}))))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
______________ test_the_first_failure_that_applies_is_the_status _______________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:237: in test_the_first_failure_that_applies_is_the_status
    assert call(tmp_path, leaking)[0]["status"] == "failed:no reply"
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
_________________ test_load_reply_refuses_a_changed_reply_file _________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:245: in test_load_reply_refuses_a_changed_reply_file
    _, parsed = collect.collect_call(
                ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
_ test_bad_call_id_or_reply_folder_raises_and_writes_nothing[c1\n-local/replies] _
.dev/eval-workspaces/exp-finding-followups/test_collect.py:260: in test_bad_call_id_or_reply_folder_raises_and_writes_nothing
    call(tmp_path, said("m1", text(answers("f1", "f2"))), call_id=call_id, out=out)
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
__ test_bad_call_id_or_reply_folder_raises_and_writes_nothing[-local/replies] __
.dev/eval-workspaces/exp-finding-followups/test_collect.py:260: in test_bad_call_id_or_reply_folder_raises_and_writes_nothing
    call(tmp_path, said("m1", text(answers("f1", "f2"))), call_id=call_id, out=out)
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
_ test_bad_call_id_or_reply_folder_raises_and_writes_nothing[a/b-local/replies] _
.dev/eval-workspaces/exp-finding-followups/test_collect.py:260: in test_bad_call_id_or_reply_folder_raises_and_writes_nothing
    call(tmp_path, said("m1", text(answers("f1", "f2"))), call_id=call_id, out=out)
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
____ test_bad_call_id_or_reply_folder_raises_and_writes_nothing[c1-replies] ____
.dev/eval-workspaces/exp-finding-followups/test_collect.py:260: in test_bad_call_id_or_reply_folder_raises_and_writes_nothing
    call(tmp_path, said("m1", text(answers("f1", "f2"))), call_id=call_id, out=out)
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
_ test_bad_call_id_or_reply_folder_raises_and_writes_nothing[c1-x/local/../out] _
.dev/eval-workspaces/exp-finding-followups/test_collect.py:260: in test_bad_call_id_or_reply_folder_raises_and_writes_nothing
    call(tmp_path, said("m1", text(answers("f1", "f2"))), call_id=call_id, out=out)
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
_ test_bad_call_id_or_reply_folder_raises_and_writes_nothing[c1-mylocal/replies] _
.dev/eval-workspaces/exp-finding-followups/test_collect.py:260: in test_bad_call_id_or_reply_folder_raises_and_writes_nothing
    call(tmp_path, said("m1", text(answers("f1", "f2"))), call_id=call_id, out=out)
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
__________________________ test_collect_has_one_write __________________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:266: in test_collect_has_one_write
    assert source.count(".write_bytes(") == 1
E   assert 0 == 1
E    +  where 0 = <built-in method count of str object at 0x638ceb0c2500>('.write_bytes(')
E    +    where <built-in method count of str object at 0x638ceb0c2500> = '"""Reply collector of the finding follow-ups experiment (issue 1674, part 5).\n\nReads the saved session record of on..."\n    return (datetime.datetime.fromisoformat(last_ts) - datetime.datetime.fromisoformat(first_ts)).total_seconds()\n'.count
________________ test_missing_usage_does_not_change_the_status _________________
.dev/eval-workspaces/exp-finding-followups/test_collect.py:271: in test_missing_usage_does_not_change_the_status
    row, parsed = call(tmp_path, said("m1", text(answers("f1", "f2")), usage=None))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_collect.py:142: in call
    return collect.collect_call(
           ^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect' has no attribute 'collect_call'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_valid_call_gives_reply_file_and_usage_row
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_another_served_model_fails_the_call
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block0-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block1-failed:leak search with no path]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block2-failed:leak search with no path]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block3-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block4-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block5-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block6-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block7-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block8-failed:leak tool Bash]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block9-valid]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block10-valid]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block11-valid]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block12-valid]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block13-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block14-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block15-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block16-failed:leak outside the export]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block17-valid]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_check[block18-valid]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_leak_names_the_first_call_that_is_not_allowed
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_a_rejected_call_is_recorded_once_and_never_sent_again
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_reply_shape
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_the_first_failure_that_applies_is_the_status
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_load_reply_refuses_a_changed_reply_file
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_bad_call_id_or_reply_folder_raises_and_writes_nothing[c1\n-local/replies]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_bad_call_id_or_reply_folder_raises_and_writes_nothing[-local/replies]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_bad_call_id_or_reply_folder_raises_and_writes_nothing[a/b-local/replies]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_bad_call_id_or_reply_folder_raises_and_writes_nothing[c1-replies]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_bad_call_id_or_reply_folder_raises_and_writes_nothing[c1-x/local/../out]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_bad_call_id_or_reply_folder_raises_and_writes_nothing[c1-mylocal/replies]
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_collect_has_one_write
FAILED .dev/eval-workspaces/exp-finding-followups/test_collect.py::test_missing_usage_does_not_change_the_status
34 failed, 195 passed in 12.89s
