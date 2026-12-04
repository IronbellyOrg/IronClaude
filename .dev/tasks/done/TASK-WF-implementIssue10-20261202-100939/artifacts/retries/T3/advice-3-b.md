model: opus family: claude rung: top launch: opus family-fallback: no GPT T1 model launchable
outcome: ready

differs-by: The test author no longer writes any expected outcome in leg D. Each case supplies only test inputs and words that find the rule; whether the input is accepted or refused, and which parser runs, both come from the matching part of GRADING_STATEMENT while the test runs.

Why earlier attempts missed T3.AC2: the expected outcomes are written by the test author inside the _check_* functions (attempt-2.diff:177-199); RP-5 is consulted only by a keyword gate (attempt-2.diff:229-233; review-2.md:8); attempt 1 left empty stubs (review-1.md:6). AC1, AC3, AC4 are not missed (review-2.md:2,4,5; extras-2.log:19).

Steps (summary of the adviser's answer, saved by the parent):
1. In tests/review/test_review_cross_caller.py delete the four _check_* functions and the GRADING_CASES table (lines 301-344); keep _wait_for_issue_1002 and _v2_lines.
2. Add _statement_parts(stmt): split a string into sentences/lines, or walk a dict/list and emit "key path: value" leaves.
3. Add _rule_part(rule, words): the parts containing every locator word; fail naming the rule if none.
4. Add _outcome(part, rule): False on refus|reject|invalid|not allowed|must not|error; True on optional|allowed|accepted|valid|may omit|complete; otherwise fail quoting the part.
5. Add _parsers(part): findings-v1 parser, findings-v2 parser or both, from the part's text; otherwise fail quoting the part.
6. LEG_D table: rule name -> locator words and probe inputs only (anchor/citation; prior; assigned/observed with two clause-tagged probes; reflect_category/blocking).
7. Rewrite test_leg_d_grading_rule: wait for 1002, find the part, take the expected outcome and parsers from it, assert result["ok"] is expected with the part quoted in the message.
8. Add one test that runs today and checks only the extraction helpers (AssertionError naming the rule when no part matches, and when no outcome word).
9. Run ruff check, ruff format --check, pytest; expect 8 passed and 6 skipped.

Adviser's caveat: could not run anything; the outcome-word patterns in step 4 are a guess at RP-5's wording and may need adjusting when the cases are rerun after issue 1002 merges.
