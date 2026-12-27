argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=216 of=218 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t5-red-20261227T114835Z-053a8bb9.log sha256=053a8bb9e170447dcb3af8bf6ebbac9d3ed2ef9b6a897745be2875efb950ca16 bytes=15533 lines=218 redactions=0
@@ raw 3-218 sha256=967cc4d454502058d3599bdcc09489925be0fb52aab595dbb3ff0b4bc61b127d
=================================== FAILURES ===================================
_______ test_a_finding_counts_only_where_its_quote_stands[at its place] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:478: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
_____ test_a_finding_counts_only_where_its_quote_stands[not at that line] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:478: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
_______ test_a_finding_counts_only_where_its_quote_stands[no such file] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:478: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
______ test_a_finding_counts_only_where_its_quote_stands[absent, quoted] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:478: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
___ test_a_finding_counts_only_where_its_quote_stands[absent, changed quote] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:478: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
________ test_a_finding_counts_only_where_its_quote_stands[a step out] _________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:478: in test_a_finding_counts_only_where_its_quote_stands
    assert len(judged(bench, answer)["findings"]) == counted
               ^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
_ test_the_judge_reads_the_code_the_task_and_the_change_and_nothing_of_the_old_run _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:482: in test_the_judge_reads_the_code_the_task_and_the_change_and_nothing_of_the_old_run
    tree, case = bench
    ^^^^^^^^^^
E   TypeError: cannot unpack non-iterable function object
_ test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[no verdict] __
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:506: in test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises
    judged(bench, bad, bad)
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
_ test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[fail without a finding] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:506: in test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises
    judged(bench, bad, bad)
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
_ test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[an unreadable finding] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:506: in test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises
    judged(bench, bad, bad)
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
_ test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[a broken call] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:506: in test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises
    judged(bench, bad, bad)
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:468: in judged
    bench[1]["answers"] = list(answers) or bench[1]["answers"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
__________ test_a_case_with_no_delivered_list_raises_before_any_call ___________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:512: in test_a_case_with_no_delivered_list_raises_before_any_call
    bench[1]["id"] = "P/T2"
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
____________________ test_each_try_is_told_before_it_starts ____________________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:520: in test_each_try_is_told_before_it_starts
    bench[1]["answers"] = ["no verdict", "verdict: pass"]
    ^^^^^^^^
E   TypeError: 'function' object is not subscriptable
_ test_a_held_record_is_judged_on_the_rebuilt_tree_and_becomes_a_line_without_the_code _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:554: in test_a_held_record_is_judged_on_the_rebuilt_tree_and_becomes_a_line_without_the_code
    judge, seen = held_judge(made, monkeypatch, tmp_path)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:540: in held_judge
    return run.judge_held(made[1]), seen
           ^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_held'
_________ test_accepted_needs_passing_checks_and_no_finding[a finding] _________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:567: in test_accepted_needs_passing_checks_and_no_finding
    judge, _ = held_judge(made, monkeypatch, tmp_path, findings, passed)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:540: in held_judge
    return run.judge_held(made[1]), seen
           ^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_held'
________ test_accepted_needs_passing_checks_and_no_finding[checks fail] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:567: in test_accepted_needs_passing_checks_and_no_finding
    judge, _ = held_judge(made, monkeypatch, tmp_path, findings, passed)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:540: in held_judge
    return run.judge_held(made[1]), seen
           ^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_held'
________ test_a_side_already_not_accepted_is_neither_checked_nor_judged ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:573: in test_a_side_already_not_accepted_is_neither_checked_nor_judged
    judge, seen = held_judge(made, monkeypatch, tmp_path)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:540: in held_judge
    return run.judge_held(made[1]), seen
           ^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_held'
_______ test_a_deletion_that_leaves_the_tree_is_refused[out of the tree] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:580: in test_a_deletion_that_leaves_the_tree_is_refused
    judge, seen = held_judge(made, monkeypatch, tmp_path)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:540: in held_judge
    return run.judge_held(made[1]), seen
           ^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_held'
_______ test_a_deletion_that_leaves_the_tree_is_refused[through a link] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:580: in test_a_deletion_that_leaves_the_tree_is_refused
    judge, seen = held_judge(made, monkeypatch, tmp_path)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:540: in held_judge
    return run.judge_held(made[1]), seen
           ^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'judge_held'
_ test_the_judge_function_gets_the_code_of_the_valid_run_of_a_side_that_broke_once _
.dev/eval-workspaces/exp-subtract-first/run.py:442: in run_cases
    record = sides.run_side(case, side, repeat, plan, folder, place, code)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/sides.py:788: in run_side
    STEP[step](run)
.dev/eval-workspaces/exp-subtract-first/sides.py:686: in execute
    ask(run, ("executor", "executor", prompt("executor", run["guard"], brief=run["brief"]), "default", start))
.dev/eval-workspaces/exp-subtract-first/sides.py:456: in ask
    got = call_models(specs)
          ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:662: in __call__
    answer = answer.pop(0) if isinstance(answer, list) else answer
             ^^^^^^^^^^^^^
E   IndexError: pop from empty list

During handling of the above exception, another exception occurred:
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:596: in test_the_judge_function_gets_the_code_of_the_valid_run_of_a_side_that_broke_once
    bench(Models(executor=[BREAK, deliver]), judge=judge)
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:973: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/run.py:188: in guarded
    return command(folder, **more)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/run.py:454: in run_cases
    judging or judged()
               ^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/run.py:412: in judged
    for (code, one), line in zip(wanted.items(), judge(given), strict=True):
                                                 ^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:593: in judge
    seen.extend(r["code"] for r in records)
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:593: in <genexpr>
    seen.extend(r["code"] for r in records)
                ^^^^^^^^^
E   KeyError: 'code'
----------------------------- Captured stdout call -----------------------------
broken: PKG/T1 repeat 1 side A: service-error: the detail
ran: PKG/T1 repeat 1 side A
__ test_no_further_side_starts_when_pass_is_out_of_reach_also_after_a_restart __
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:614: in test_no_further_side_starts_when_pass_is_out_of_reach_also_after_a_restart
    assert code == 0 and asked == [0, 0, 2] and len(lines_of(made[1], "results.jsonl")) == 2
E   assert (0 == 0 and [] == [0, 0, 2]
E     
E     Right contains 3 more items, first extra item: 0
E     Use -v to get more diff)
_______________ test_run_hands_its_judge_function_to_the_runner ________________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:624: in test_run_hands_its_judge_function_to_the_runner
    assert run.main(["run"]) == 0 and callable(seen[0]["judge"])
                                               ^^^^^^^^^^^^^^^^
E   KeyError: 'judge'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[at its place]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[not at that line]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[no such file]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[absent, quoted]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[absent, changed quote]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_where_its_quote_stands[a step out]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_judge_reads_the_code_the_task_and_the_change_and_nothing_of_the_old_run
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[no verdict]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[fail without a finding]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[an unreadable finding]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_bad_answer_is_asked_again_once_and_then_the_judge_raises[a broken call]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_with_no_delivered_list_raises_before_any_call
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_each_try_is_told_before_it_starts
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_held_record_is_judged_on_the_rebuilt_tree_and_becomes_a_line_without_the_code
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_accepted_needs_passing_checks_and_no_finding[a finding]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_accepted_needs_passing_checks_and_no_finding[checks fail]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_side_already_not_accepted_is_neither_checked_nor_judged
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_deletion_that_leaves_the_tree_is_refused[out of the tree]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_deletion_that_leaves_the_tree_is_refused[through a link]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_judge_function_gets_the_code_of_the_valid_run_of_a_side_that_broke_once
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_no_further_side_starts_when_pass_is_out_of_reach_also_after_a_restart
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_run_hands_its_judge_function_to_the_runner
22 failed, 51 passed, 1 skipped in 11.07s
