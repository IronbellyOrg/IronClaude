6a72d64d7a7d78110ac8ea1814a696a8704244da

## family: verify-error-code

defect form: `verify_study` recomputes every item through `collect_items`, and the collectors raise `FreezeError` with the freeze-time codes (`E-NO-LEAK-AUDIT`, `E-NO-CASES`, `E-NO-PROBES`, `E-NO-PLAN`, `E-FREEZE-INPUT`) when an input was deleted, unreadable or invalid JSON after the freeze. Only a file that exists and parses reaches the `missing`/`changed`/`unlisted` lines, so a caller that checks for `E-FREEZE-MISMATCH` after such a tamper does not see it. `_study_cfg` and `load_arms` (study.json, arms.json) raise `E-FREEZE-INPUT` in verify the same way.

search: `grep -n -E -e 'E-NO-LEAK-AUDIT|E-NO-CASES|E-NO-PROBES|E-NO-PLAN|E-FREEZE-INPUT|raise FreezeError' -- /home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/freeze.py /home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/eval/test_freeze.py`

before (52 lines; those on the verify path or tested):
```
freeze.py:193  _read_json            E-FREEZE-INPUT (study.json, arms.json, resolved/<arm>.json, selection.json)
freeze.py:201  _plain_file           E-FREEZE-INPUT "cannot read <id>"   (frozen scorers, plan, frozen templates, v0 prompt, chair)
freeze.py:219-232 _hmac_file         E-FREEZE-INPUT (non-opaque name, cannot read, not valid JSON)  (cases, keys, requests, excerpts, probes, leak-audit)
freeze.py:243,246 _load_key          E-STUDY-KEY   (must stay)
freeze.py:274  _study_cfg            E-FREEZE-INPUT
freeze.py:282-293 load_arms          E-FREEZE-INPUT
freeze.py:304  _case_root            E-FREEZE-INPUT
freeze.py:447,468 scorer_closure     E-FREEZE-INPUT (freeze only)
freeze.py:529-531 collect_case_items E-NO-LEAK-AUDIT
freeze.py:536  collect_case_items    E-NO-CASES
freeze.py:568,577 _counts            E-FREEZE-INPUT
freeze.py:601  collect_scorer_items  E-NO-PROBES
freeze.py:604  collect_scorer_items  E-NO-PLAN
freeze.py:608  collect_scorer_items  E-FREEZE-INPUT (judges)
freeze.py:767  freeze_study          E-NO-LEAK-AUDIT (freeze-only pre-check)
tests: test_freeze.py:528 (freeze without leak-audit -> E-NO-LEAK-AUDIT), :599-606 (freeze refusals E-FREEZE-INPUT, E-NO-PROBES, E-NO-PLAN, E-NO-CASES)
no test deletes an input after freeze and expects E-FREEZE-MISMATCH
```

coupled sites:
- every FreezeError that can escape `verify_study`: `_read_json` of freeze.json (stays), `_study_cfg`, `load_arms`, `_load_key` (E-STUDY-KEY, stays), `collect_items` -> `collect_case_items` / `collect_scorer_items` / `collect_arm_items` / `_counts` / `_hmac_file` / `_plain_file` / `_read_json`, then `environment_record` (never raises FreezeError), `check_committed` (E-NOT-COMMITTED / E-FREEZE-ORDER, stays). `leak.assert_private_root` exits E-PRIVATE-ROOT (stays).
- `collect_items` callers: `freeze_study` (freeze.py:780, must KEEP the specific codes, and rolls back frozen/ and resolved/ on any error) and `verify_study` (freeze.py:876). No other caller in src/ or tests/.
- `collect_case_items` and `_hmac_file` are registered key openers (cases.py:70-71); `test_the_key_openers_are_registered_and_not_on_the_model_input_path` (test_freeze.py:836) pins them.
- tests that assert the specific codes on freeze: test_freeze.py:523-530 and :596-618.
- `verify_main` docstring (freeze.py:955-960) names the exit codes.

## after (same search command, run after the fix)

family verify-error-code, after:
```
freeze.py:179 _VERIFY_KEEP = ("E-STUDY-KEY", "E-PRIVATE-ROOT");  :184 _lose;  :199 _build;  :248 _json_item
freeze.py:262-265 _hmac_file non-opaque name: E-FREEZE-INPUT now carries a content-free `line`
freeze.py:583 E-NO-LEAK-AUDIT, :589 E-NO-CASES, :671 E-NO-PROBES, :676 E-NO-PLAN, :681 judges: all now go through `_lose` (raise on freeze, a problem line on verify)
freeze.py:638 excluded.jsonl invalid row: now a FreezeError chained from the ValueError (was an uncaught ValueError)
freeze.py:857 freeze_study keeps its own E-NO-LEAK-AUDIT pre-check
freeze.py:935 _differs;  :940 verify_study;  :975 and :983 raise _differs(exc) (study.json/arms.json and non-item errors);  :977 lost list;  :985-989 lost items are not reported twice
tests: test_freeze.py:606,612 (freeze and strict collect_items give E-NO-LEAK-AUDIT), :669, :740-747 (freeze refusals unchanged)
tests: test_freeze.py:483-542 tamper helpers, :567 parametrized verify test (15 tampers), :575 one-run test, :593 non-opaque name, :601 freeze keeps specific codes, :950 CLI exit 1
```
after: every FreezeError that can escape `verify_study` is either E-STUDY-KEY / E-PRIVATE-ROOT (kept), E-NOT-COMMITTED / E-FREEZE-ORDER (commit checks, kept, run only after the items match), or E-FREEZE-MISMATCH. `freeze` still raises the specific codes. Log: t11-fix-test.log (81 passed in test_freeze.py; tests/review 1491 passed, 1 skipped; ruff All checks passed).

