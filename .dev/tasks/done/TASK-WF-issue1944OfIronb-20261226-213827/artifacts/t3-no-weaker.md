# For the pull request text: no review passes that fails today for a reason of substance

The change accepts one kind of grader reply that was rejected before: a reply whose only fault is a reason of more than 25 words. Its `blocking` and `q2` values are kept, so a claim the grader marked blocking is now confirmed instead of left unconfirmed. Every other fault still rejects the reply, and a reply rejected twice still leaves its claims unconfirmed (verdict FAIL, reason incomplete).

Tests in `tests/skills/test_stoprule_script.py` that show it:

- `test_every_other_fault_still_rejects_the_reply`, 18 cases: each of the nine other faults, once with a short reason and once with a reason of 26 words. Each case ends in one `grade-reject` record and no `grade` record. The nine faults: not a JSON line, wrong keys, unknown cid, repeated cid, `blocking` not a boolean, bad `q2`, `why` not a string, a missing line, a wrong canary answer.
- `test_two_bad_replies_leave_claims_unconfirmed`, unchanged: two invalid replies still leave the claims `unconfirmed`.
- `test_over_25_word_why_is_accepted_and_cut`: a 26-word reason on a claim graded blocking gives status `confirmed`; the stored reason is the first 25 words, marked `why_cut` with `why_words` 26; the full reply stays in the `grade-raw` record.
- `test_check_passes_on_a_report_that_accepted_an_overlong_why`: changing the `blocking` value of such a grade record afterwards makes `check` exit 6.
- `test_check_passes_on_a_report_that_rejected_an_overlong_why_before_the_change`: a report written before the change still passes `check`; a reject with any other reason text over a reply that is valid today makes `check` exit 6.

Also for the pull request text:

- The grader model: `finalize` no longer records `sonnet` on its own. Without `--grader-model` the record says `unknown` (`test_finalize_without_a_grader_model_records_unknown`, `test_finalize_records_the_grader_model_it_is_passed`, `test_finalize_has_no_default_grader_model`). The script cannot know which model answered; the skill text allows passing a value only when every grader call of the review shows the same served model id.
- The frozen study: the finished study grader-eval-1438-2 was scored with the old script. Its saved results stand as they are and must never be scored again with the changed script (owner rule of 2026-12-12: a changed scorer means a new run, never a rescoring). The `score` command does not hash the script, so nothing mechanical stops such a rescoring; that is a follow-up candidate. Details: `./artifacts/t1-study.md`.
- Left as it is: `docs/testing/v6.4.0/user/D15-spec-panel-stoprule.md` line 219 describes the tag v6.4.0, where `grader_model=sonnet` was the recorded default.
