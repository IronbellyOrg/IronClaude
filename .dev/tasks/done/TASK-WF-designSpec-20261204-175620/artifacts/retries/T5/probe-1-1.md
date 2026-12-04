da428b8c642f85a140128b990b9a284baad3cb78
family: red-precondition
defect form: a red test of this task asserts the refusal but has no in-test check of where its fixture bytes sit in the diff, so a fixture that stopped producing the placement would still fail (or pass) for another reason.
command: grep -n -E "^def test_a_(url_password|real_credential|hunk_header|documentation_url)|^def test_git_cuts" tests/worktree_cleanup/test_archive.py
before:
2185:def test_a_url_password_in_a_tracked_edit_is_refused(case, tmp_path):
2193:def test_a_url_password_in_a_staged_edit_is_refused(case, tmp_path):
2203:def test_a_url_password_in_a_local_commit_is_refused(case, tmp_path):
2217:def test_a_url_password_on_a_context_or_removed_line_is_refused(
2258:def test_a_url_password_in_a_hunk_header_tail_is_refused(case, tmp_path, staged):
2295:def test_git_cuts_a_hunk_header_tail_at_the_known_length(wc, tmp_path):
2299:def test_a_hunk_header_tail_cut_inside_a_url_password_is_refused(case, tmp_path):
2313:def test_a_documentation_url_on_a_context_line_or_header_tail_is_not_refused(wc, case):
2335:def test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused(
coupled sites: the three other red tests of this task that place a URL by diff position (2217, 2258, 2299) already assert their placement from the diff before the refusal; the guard tests (2185 to 2203 are older tests, not this task's) and the documentation control at 2313 assert placement too. Only 2335 lacks it.
after:
2185:def test_a_url_password_in_a_tracked_edit_is_refused(case, tmp_path):
2193:def test_a_url_password_in_a_staged_edit_is_refused(case, tmp_path):
2203:def test_a_url_password_in_a_local_commit_is_refused(case, tmp_path):
2217:def test_a_url_password_on_a_context_or_removed_line_is_refused(
2258:def test_a_url_password_in_a_hunk_header_tail_is_refused(case, tmp_path, staged):
2295:def test_git_cuts_a_hunk_header_tail_at_the_known_length(wc, tmp_path):
2299:def test_a_hunk_header_tail_cut_inside_a_url_password_is_refused(case, tmp_path):
2313:def test_a_documentation_url_on_a_context_line_or_header_tail_is_not_refused(wc, case):
2335:def test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused(
the test at the last line above now asserts, before the refusal, that every diff line holding hunter2pass starts with a space (a context line)
