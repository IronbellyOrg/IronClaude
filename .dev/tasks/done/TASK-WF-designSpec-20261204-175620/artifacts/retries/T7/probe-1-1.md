2ad082ec8e413013a56f47347f899e9bc6177c10
family: docstring-coverage-claim
defect form: a comment or docstring added by this task says another mechanism already covers a case, and the case is not covered (a pushed HEAD blob is not part of the local-commit object scan).
command: grep -n -i -E "already cover|name rules|object scan" scripts/worktree_cleanup.py
before:
3150:    URL in it is saved too (a token shape there is not looked for: the name rules and the
3151:    object scan already cover that). A documentation host does not count
coupled sites: only the _old_binary_hit docstring (line 3150) makes the claim; the other hits are older text about name rules in nested folders and are not this task's.
family: test-name-vs-MR
defect form: a regression test whose name differs from the exact name the merged requirements file gives.
command: grep -n -E "^def test_a_url_password_in_the_head_version" tests/worktree_cleanup/test_archive.py
before:
2441:def test_a_url_password_in_the_head_version_of_a_changed_binary_file_is_refused(
coupled sites: the merged requirements section 5 names only this test and the renamed existing test (already named as MR section 18 says); the other T7 tests are named by this plan, not by MR.
after:
the _old_binary_hit docstring now says a token shape is accepted by design and only a URL password is looked for
2441:def test_a_url_password_in_the_head_version_of_a_changed_binary_is_refused(
