f956b3ae21096ba1b3eaa67f6c741e3054bc4876
# Family probes for review r1-1 of T3 (written before the first fix)

## family ac6-clarified-test
defect form: a command-level test that checks only part of what its AC names (here the refused-then-clarified exchange checks the refusal's detail but not its candidates, and the recorded line's words and uuid but not which ask it closed).
command: grep -n -F -e "world.run(" -- tests/asks/test_decision_matching.py
before:
2150:    result = world.run(target, path, "owner-1", *flags)
2208:    result = world.run(code_of(1002), path, "owner-2")
2517:    first = world.run(code_of(21), path, "owner-1")
2520:    second = world.run(code_of(21), path, "owner-2")
coupled sites: the other direct world.run uses are the helper run_with (2150, checked in every refusal test) and the second exchange of the two-layout test (2208, which already asserts both closed asks by id); only the clarified exchange (2517, 2520) lacks the candidate and ask-id checks.
after: 2150, 2208, 2520, 2533 (the clarified exchange now sits at 2520 and 2533; its refusal asserts both relayed asks in `candidates` with the five keys and `fits` false, and the recorded line asserts `ask_id == ask_id(21)` and the final status of both asks).

## family guard-mutant-naming
defect form: a new test that passes on the old code and has no docstring or comment naming the mutant that makes it fail.
command: grep -n -F -e "Mutant" -- tests/asks/test_decision_matching.py
before: 20 docstrings name a mutant (lines 1399 to 2476); the one new command-level test that passed on the base code, test_a_reply_ending_in_a_question_mark_is_a_context_request_with_no_candidates (line 2245), has none.
coupled sites: the 26 base-code failures in failing-first.log all fail on an assertion and need no mutant name; the other tests that passed on the base code are the existing ones, edited only by a candidates check.
after: 21 docstrings name a mutant; the question-mark test at line 2248 now says "Passes on the old code too. Mutants: ..." and names two.
