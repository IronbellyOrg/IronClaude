e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
family=committed-roles-in-test
form: a handoff test that reaches prepare with no HandoffSeam context object, so prepare reads the committed roles file
search: grep -nE "invoke\(\"prepare\"|\[\"prepare\"|prepare\(tmp_path" tests/review/test_review_handoff_*.py, then check each caller's context object
before: tests/review/test_review_handoff_prepare.py:529 passed vars(seam) (not a HandoffSeam); every other caller passes a fixture seam (tests/review/test_review_handoff_cmd.py:110-113 injects one for prepare; tests/review/test_review_handoff_accept.py and _assemble.py use their seam fixtures)
coupled: none
after: tests/review/test_review_handoff_prepare.py no longer calls prepare with a non-HandoffSeam object; grep -n "vars(make_seam" tests/review/test_review_handoff_prepare.py prints nothing
