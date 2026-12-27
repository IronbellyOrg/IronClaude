argv: uv run pytest .dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=208 of=209 truncated=no
raw: .dev/evidence/TASK-WF-plan02EarlyStop-20261227-102954/t1-red-20261227T104908Z-21981a48.log sha256=21981a48a57ad5bbe57c41a209a57de2196c55a20cb86cc3c4d82390eefb3fe8 bytes=15844 lines=209 redactions=0
@@ raw 2-209 sha256=fadbb564de6702dfe9129062363d627b724c30c16c64f7d627830ffb574f218c
=================================== FAILURES ===================================
_______________ test_greptile_leaves_no_event_and_moves_no_time ________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:32: in test_greptile_leaves_no_event_and_moves_no_time
    found = record(data)["events"]
            ^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:8: in record
    return events.commits(data)[head]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
___________ test_a_force_push_uses_the_push_time_not_the_commit_date ___________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:45: in test_a_force_push_uses_the_push_time_not_the_commit_date
    assert of(data, "push", NEXT)[0]["at"] == at(20)
           ^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:12: in of
    return [e for e in record(data, head)["events"] if e["kind"] == kind]
                       ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:8: in record
    return events.commits(data)[head]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'
__________________ test_triggers_acknowledgements_and_answers __________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:58: in test_triggers_acknowledgements_and_answers
    started = {(e["reviewer"], e["at"]) for e in of(data, "review_started")}
                                                 ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:12: in of
    return [e for e in record(data, head)["events"] if e["kind"] == kind]
                       ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:8: in record
    return events.commits(data)[head]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
_________ test_a_clean_summary_answers_and_a_security_comment_does_not _________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:79: in test_a_clean_summary_answers_and_a_security_comment_does_not
    assert [e["at"] for e in of(data, "review_answered")] == [at(4)]
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:12: in of
    return [e for e in record(data, head)["events"] if e["kind"] == kind]
                       ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:8: in record
    return events.commits(data)[head]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
________ test_an_edit_time_that_cannot_be_recovered_excludes_the_commit ________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:88: in test_an_edit_time_that_cannot_be_recovered_excludes_the_commit
    assert record(pull(comments=[summary]))["excluded"]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:8: in record
    return events.commits(data)[head]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
____________________ test_severity_labels_and_stable_order _____________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:99: in test_severity_labels_and_stable_order
    first, second = of(data, "bot_comment")
                    ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:12: in of
    return [e for e in record(data, head)["events"] if e["kind"] == kind]
                       ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:8: in record
    return events.commits(data)[head]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
_____________________ test_only_a_non_bot_reply_is_a_reply _____________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:110: in test_only_a_non_bot_reply_is_a_reply
    assert [e["data"]["root"] for e in of(pull(threads=[asked]), "reply")] == [7]
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:12: in of
    return [e for e in record(data, head)["events"] if e["kind"] == kind]
                       ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py:8: in record
    return events.commits(data)[head]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
______________ test_a_late_answer_does_not_move_the_ready_moment _______________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:23: in test_a_late_answer_does_not_move_the_ready_moment
    silent = judged(comments=[TRIGGER, SECURITY])
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:19: in judged
    return replay.replay(events.commits(pull(**fields))[HEAD], END)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
_________ test_a_late_request_changes_nothing_and_an_early_one_extends _________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:32: in test_a_late_request_changes_nothing_and_an_early_one_extends
    assert judged(comments=[TRIGGER, SECURITY, after])["tA"] == at(10)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:19: in judged
    return replay.replay(events.commits(pull(**fields))[HEAD], END)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
_______________ test_a_missing_security_answer_adds_ten_minutes ________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:37: in test_a_missing_security_answer_adds_ten_minutes
    assert judged(comments=[TRIGGER])["tA"] == at(20)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:19: in judged
    return replay.replay(events.commits(pull(**fields))[HEAD], END)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
________________ test_green_needs_a_run_and_every_run_finished _________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:41: in test_green_needs_a_run_and_every_run_finished
    assert judged(runs=[run(end=None, conclusion=None)])["reason"] == "not green"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:19: in judged
    return replay.replay(events.commits(pull(**fields))[HEAD], END)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
________________ test_green_after_the_next_push_is_not_eligible ________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:60: in test_green_after_the_next_push_is_not_eligible
    result = judged(
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:19: in judged
    return replay.replay(events.commits(pull(**fields))[HEAD], END)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
______________ test_an_open_thread_moves_the_moment_to_its_reply _______________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:68: in test_an_open_thread_moves_the_moment_to_its_reply
    assert judged(comments=[TRIGGER, SECURITY], threads=[open_then])["tA"] == at(40)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:19: in judged
    return replay.replay(events.commits(pull(**fields))[HEAD], END)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
_________________ test_later_replies_and_reviews_are_invisible _________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:75: in test_later_replies_and_reviews_are_invisible
    base = judged(comments=[TRIGGER, SECURITY])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:19: in judged
    return replay.replay(events.commits(pull(**fields))[HEAD], END)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
___________________ test_held_dropped_and_outside_the_window ___________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:86: in test_held_dropped_and_outside_the_window
    assert judged(comments=[TRIGGER, active])["reason"] == "held"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:19: in judged
    return replay.replay(events.commits(pull(**fields))[HEAD], END)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
______________________ test_the_simulated_record_releases ______________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:93: in test_the_simulated_record_releases
    assert replay.release(HEAD, unanswered=1, security="unobservable").name == "RELEASE"
           ^^^^^^^^^^^^^^
E   AttributeError: module 'replay' has no attribute 'release'
__________________ test_four_fails_and_five_continues[4-FAIL] __________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:123: in test_four_fails_and_five_continues
    assert (code, count["count"], count["verdict"]) == (0, n, verdict)
                  ^^^^^^^^^^^^^^
E   TypeError: 'NoneType' object is not subscriptable
________________ test_four_fails_and_five_continues[5-continue] ________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:123: in test_four_fails_and_five_continues
    assert (code, count["count"], count["verdict"]) == (0, n, verdict)
                  ^^^^^^^^^^^^^^
E   TypeError: 'NoneType' object is not subscriptable
_________________ test_held_and_recent_commits_are_not_counted _________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:133: in test_held_and_recent_commits_are_not_counted
    assert (count["count"], count["left_out"]["held"]) == (0, 1)
            ^^^^^^^^^^^^^^
E   TypeError: 'NoneType' object is not subscriptable
________________________ test_sample_writes_no_verdict _________________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:140: in test_sample_writes_no_verdict
    assert "verdict" not in count and not (out / "result.md").exists()
           ^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: argument of type 'NoneType' is not iterable
_____________________________ test_unread_entries ______________________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:145: in test_unread_entries
    assert code == 0 and count["unread"] == ["pr 9: timeout"]
E   assert (2 == 0)
_________________ test_a_damaged_file_writes_no_count[change] __________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:156: in test_a_damaged_file_writes_no_count
    (tmp_path / "out" / "count.json").unlink()
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1342: in unlink
    os.unlink(self)
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-4377/test_a_damaged_file_writes_no_0/out/count.json'
_________________ test_a_damaged_file_writes_no_count[remove] __________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:156: in test_a_damaged_file_writes_no_count
    (tmp_path / "out" / "count.json").unlink()
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1342: in unlink
    os.unlink(self)
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-4377/test_a_damaged_file_writes_no_1/out/count.json'
_________________ test_without_recorded_hashes_nothing_is_read _________________
.dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py:171: in test_without_recorded_hashes_nothing_is_read
    assert replay.main(argv) == 1
E   AssertionError: assert 2 == 1
E    +  where 2 = <function main at 0x7180938085e0>(['/tmp/pytest-of-coder/pytest-4377/test_without_recorded_hashes_n0', '--out', '/tmp/pytest-of-coder/pytest-4377/test_without_recorded_hashes_n0', '--window-end', '2026-12-02', '--collected-at', ...])
E    +    where <function main at 0x7180938085e0> = replay.main
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py::test_greptile_leaves_no_event_and_moves_no_time
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py::test_a_force_push_uses_the_push_time_not_the_commit_date
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py::test_triggers_acknowledgements_and_answers
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py::test_a_clean_summary_answers_and_a_security_comment_does_not
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py::test_an_edit_time_that_cannot_be_recovered_excludes_the_commit
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py::test_severity_labels_and_stable_order
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_events.py::test_only_a_non_bot_reply_is_a_reply
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_a_late_answer_does_not_move_the_ready_moment
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_a_late_request_changes_nothing_and_an_early_one_extends
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_a_missing_security_answer_adds_ten_minutes
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_green_needs_a_run_and_every_run_finished
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_green_after_the_next_push_is_not_eligible
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_an_open_thread_moves_the_moment_to_its_reply
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_later_replies_and_reviews_are_invisible
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_held_dropped_and_outside_the_window
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_the_simulated_record_releases
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_four_fails_and_five_continues[4-FAIL]
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_four_fails_and_five_continues[5-continue]
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_held_and_recent_commits_are_not_counted
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_sample_writes_no_verdict
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_unread_entries
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_a_damaged_file_writes_no_count[change]
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_a_damaged_file_writes_no_count[remove]
FAILED .dev/eval-workspaces/exp-readiness-verdict/tests/test_replay.py::test_without_recorded_hashes_nothing_is_read
24 failed in 0.32s
