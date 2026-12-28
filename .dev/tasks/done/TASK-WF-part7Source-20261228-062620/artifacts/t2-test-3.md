argv: uv run pytest /tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py --rootdir /tmp/sc-1774-p7-old.6bzz2Z -q -p no:cacheprovider -k 'text or trigger or wave1 or create_lines or longer_backtick'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=470 of=478 truncated=no
raw: .dev/evidence/TASK-WF-part7Source-20261228-062620/t2-test-3-20261228T180912Z-5faee20a.log sha256=5faee20a10631ddecdea89a2937f9e9b652917bd77793e7eba72c47d2facf840 bytes=44136 lines=478 redactions=0
@@ raw 3-419 sha256=e7d0f749503c1ecfefc420d9fba6e82034af30105ea3c58b441ff3194510f440
=================================== FAILURES ===================================
__________ test_the_create_lines_make_no_call_without_an_origin[bash] __________
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:1599: in test_the_create_lines_make_no_call_without_an_origin
    assert _run(shell, script, work, gh="exit 0") == [
E   AssertionError: assert ['gh pr creat.... --body ...'] == ['gh pr creat...ke_no_0/body']
E     
E     At index 0 diff: 'gh pr create --repo acme/widgets --base integration --head topic --title ... --body ...' != 'gh pr create --repo acme/widgets --base integration --head topic --title fix: a title --body-file /tmp/pytest-of-coder/pytest-5961/test_the_create_lines_make_no_0/body'
E     Use -v to get more diff
__________ test_the_create_lines_make_no_call_without_an_origin[zsh] ___________
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:1599: in test_the_create_lines_make_no_call_without_an_origin
    assert _run(shell, script, work, gh="exit 0") == [
E   AssertionError: assert ['gh pr creat.... --body ...'] == ['gh pr creat...ke_no_1/body']
E     
E     At index 0 diff: 'gh pr create --repo acme/widgets --base integration --head topic --title ... --body ...' != 'gh pr create --repo acme/widgets --base integration --head topic --title fix: a title --body-file /tmp/pytest-of-coder/pytest-5961/test_the_create_lines_make_no_1/body'
E     Use -v to get more diff
___ test_no_text_from_others_is_typed_into_a_command[SKILL.md-_slot_faults] ____
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['paths', 'pa...changed-area'] == []
E     
E     Left contains 4 more items, first extra item: 'paths'
E     Use -v to get more diff
___ test_no_text_from_others_is_typed_into_a_command[SKILL.md-_typed_faults] ___
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   assert ['gh pr creat...--body "..."'] == []
E     
E     Left contains 4 more items, first extra item: 'gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "..." --body "..."'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[SKILL.md-_unchecked_bodies] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['scripts/che... <that file>'] == []
E     
E     Left contains one more item: 'scripts/check-pr-body.sh --template <template> --body-file <that file>'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[conflict-intent.md-_slot_faults] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['p', 'symbol...path', 'path'] == []
E     
E     Left contains 5 more items, first extra item: 'p'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[conflict-mechanical.md-_slot_faults] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['path', 'pat...solved paths'] == []
E     
E     Left contains 3 more items, first extra item: 'path'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[merge-guard.md-_slot_faults] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['the same in plain words'] == []
E     
E     Left contains one more item: 'the same in plain words'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[merge-guard.md-_typed_faults] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   assert ['gh pr comme...lain words>"'] == []
E     
E     Left contains one more item: 'gh pr comment <N> --repo "${REPO:?}" --body "<the same in plain words>"'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[review-retrigger.md-_slot_faults] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['phrase'] == []
E     
E     Left contains one more item: 'phrase'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_slot_faults] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['reply-text', 'path'] == []
E     
E     Left contains 2 more items, first extra item: 'reply-text'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_typed_faults] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   assert ['\ngh api --...reply-text>"'] == []
E     
E     Left contains one more item: '\ngh api --method POST repos/${REPO:?}/pulls/<N>/comments/<COMMENT_ID>/replies -f body="<reply-text>"'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_unchecked_bodies] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2075: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   assert ['scripts/rep...body=@<file>'] == []
E     
E     Left contains 3 more items, first extra item: 'scripts/reply-resolve-thread.sh --pr <N> --repo "${REPO:?}" --comment-id <ROOT_DATABASE_ID> --body-file <path>'
E     Use -v to get more diff
_ test_the_trigger_phrase_and_issue_search_are_read_from_files[SKILL.md---body "${PHRASE:?}"] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2120: in test_the_trigger_phrase_and_issue_search_are_read_from_files
    assert wanted in _text(relative)
E   assert '--body "${PHRASE:?}"' in '---\nname: sc:pr-submit-protocol\ndescription: "PR-review auto-remediation monitor — opens a PR on the fork, runs an ...heading":"Will Not Do","hash":"d17c1a2f"},{"heading":"Error Handling","hash":"679a0343"}]}-->\n<!--mc:threads:end-->\n'
E    +  where '---\nname: sc:pr-submit-protocol\ndescription: "PR-review auto-remediation monitor — opens a PR on the fork, runs an ...heading":"Will Not Do","hash":"d17c1a2f"},{"heading":"Error Handling","hash":"679a0343"}]}-->\n<!--mc:threads:end-->\n' = _text('SKILL.md')
_ test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/review-retrigger.md---body "${PHRASE:?}"] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2120: in test_the_trigger_phrase_and_issue_search_are_read_from_files
    assert wanted in _text(relative)
E   assert '--body "${PHRASE:?}"' in '# Review Re-trigger (RT) — the post-push re-trigger surface, per reviewer (R1 / FR-8)\n\n> Every shell call that name...— it terminates\n`terminal_timeout`. A `declined` response routes to the S5b auggie fallback (`auggie-fallback.md`).\n'
E    +  where '# Review Re-trigger (RT) — the post-push re-trigger surface, per reviewer (R1 / FR-8)\n\n> Every shell call that name...— it terminates\n`terminal_timeout`. A `declined` response routes to the S5b auggie fallback (`auggie-fallback.md`).\n' = _text('refs/review-retrigger.md')
_ test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/merge-guard.md-passed only as the read `"${PHRASE:?}"`] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2120: in test_the_trigger_phrase_and_issue_search_are_read_from_files
    assert wanted in _text(relative)
E   assert 'passed only as the read `"${PHRASE:?}"`' in '# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #...ft reads as non-mergeable on every repository is unverified: a draft is a workflow\n  barrier, not a universal lock.\n'
E    +  where '# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #...ft reads as non-mergeable on every repository is unverified: a draft is a workflow\n  barrier, not a universal lock.\n' = _text('refs/merge-guard.md')
_ test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/merge-guard.md---search "${QUERY:?}"] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2120: in test_the_trigger_phrase_and_issue_search_are_read_from_files
    assert wanted in _text(relative)
E   assert '--search "${QUERY:?}"' in '# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #...ft reads as non-mergeable on every repository is unverified: a draft is a workflow\n  barrier, not a universal lock.\n'
E    +  where '# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #...ft reads as non-mergeable on every repository is unverified: a draft is a workflow\n  barrier, not a universal lock.\n' = _text('refs/merge-guard.md')
_____________ test_the_wave1_bullet_passes_the_phrase_only_as_read _____________
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2129: in test_the_wave1_bullet_passes_the_phrase_only_as_read
    assert 'passed only as the read `"${PHRASE:?}"`' in bullet
E   assert 'passed only as the read `"${PHRASE:?}"`' in '- **Wave 1 initial triggers (L3 with `--merge-guard draft` only):** load `refs/merge-guard.md` (Engage). Right after ... skips cycle `run`, so `rereview_request_count` is unchanged; a recorded trigger is not posted again on a second pass.'
_ test_a_text_command_calls_only_with_text_in_its_file[refs/conflict-intent.md-scripts/collect-conflict-evidence.sh --path-path-file--0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272d64540>()
E    +      where <built-in method splitlines of str object at 0x748272d64540> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only0/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/conflict-intent.md-scripts/collect-conflict-evidence.sh --path-path-file--0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1e790>()
E    +      where <built-in method splitlines of str object at 0x748272c1e790> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only1/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/conflict-intent.md-scripts/collect-conflict-evidence.sh --path-path-file-  \n\n-0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272ab9290>()
E    +      where <built-in method splitlines of str object at 0x748272ab9290> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only2/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/conflict-intent.md-scripts/collect-conflict-evidence.sh --path-path-file-  \n\n-0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1a910>()
E    +      where <built-in method splitlines of str object at 0x748272c1a910> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only3/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file--0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c18570>()
E    +      where <built-in method splitlines of str object at 0x748272c18570> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only6/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file--0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1cbd0>()
E    +      where <built-in method splitlines of str object at 0x748272c1cbd0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only7/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file-  \n\n-0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1d980>()
E    +      where <built-in method splitlines of str object at 0x748272c1d980> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only8/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file-  \n\n-0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1bbd0>()
E    +      where <built-in method splitlines of str object at 0x748272c1bbd0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only9/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh --pr-phrase-file--0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x7482722b7a20>()
E    +      where <built-in method splitlines of str object at 0x7482722b7a20> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only12/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh --pr-phrase-file-  \n\n-0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1e190>()
E    +      where <built-in method splitlines of str object at 0x748272c1e190> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only14/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh --pr-phrase-file-a b;c $d\n-1-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: zsh:2: bad pattern: [--body
E     
E   assert 0 == 1
E    +  where 0 = len([])
E    +    where [] = <built-in method splitlines of str object at 0x153b6e8>()
E    +      where <built-in method splitlines of str object at 0x153b6e8> = ''.splitlines
E    +        where '' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only17/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file--0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2185: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file--0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2185: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-  \n\n-0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2185: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-  \n\n-0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2185: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-a b;c $d\n-1-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2185: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-a b;c $d\n-1-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2185: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-Create the pull request-title-file--0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272abc4b0>()
E    +      where <built-in method splitlines of str object at 0x748272abc4b0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only24/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-Create the pull request-title-file--0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272ac08d0>()
E    +      where <built-in method splitlines of str object at 0x748272ac08d0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only25/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-Create the pull request-title-file-  \n\n-0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1b600>()
E    +      where <built-in method splitlines of str object at 0x748272c1b600> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only26/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-Create the pull request-title-file-  \n\n-0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272ac3510>()
E    +      where <built-in method splitlines of str object at 0x748272ac3510> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only27/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file--0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272ac3150>()
E    +      where <built-in method splitlines of str object at 0x748272ac3150> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only30/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file--0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272d64540>()
E    +      where <built-in method splitlines of str object at 0x748272d64540> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only31/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file-  \n\n-0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c16f40>()
E    +      where <built-in method splitlines of str object at 0x748272c16f40> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only32/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file-  \n\n-0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272abdad0>()
E    +      where <built-in method splitlines of str object at 0x748272abdad0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only33/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh --pr-reply-file--0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c16fd0>()
E    +      where <built-in method splitlines of str object at 0x748272c16fd0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only36/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh --pr-reply-file--0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1e010>()
E    +      where <built-in method splitlines of str object at 0x748272c1e010> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only37/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh --pr-reply-file-  \n\n-0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x7482722b7210>()
E    +      where <built-in method splitlines of str object at 0x7482722b7210> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only38/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh --pr-reply-file-  \n\n-0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272ac17d0>()
E    +      where <built-in method splitlines of str object at 0x748272ac17d0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only39/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file--0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1e0d0>()
E    +      where <built-in method splitlines of str object at 0x748272c1e0d0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only42/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file--0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272c1dad0>()
E    +      where <built-in method splitlines of str object at 0x748272c1dad0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only43/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file-  \n\n-0-bash] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272ac22b0>()
E    +      where <built-in method splitlines of str object at 0x748272ac22b0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only44/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file-  \n\n-0-zsh] _
/tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py:2207: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x748272ac3de0>()
E    +      where <built-in method splitlines of str object at 0x748272ac3de0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5961/test_a_text_command_calls_only45/calls').read_text
@@ raw 426-478 sha256=ab9858cce9a2cd8ae2c0c09b4b21436dc4cd04e971ebc8ded0aec108bdf735ec
=========================== short test summary info ============================
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_the_create_lines_make_no_call_without_an_origin[bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_the_create_lines_make_no_call_without_an_origin[zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[SKILL.md-_slot_faults]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[SKILL.md-_typed_faults]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[SKILL.md-_unchecked_bodies]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[conflict-intent.md-_slot_faults]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[conflict-mechanical.md-_slot_faults]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[merge-guard.md-_slot_faults]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[merge-guard.md-_typed_faults]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[review-retrigger.md-_slot_faults]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_slot_faults]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_typed_faults]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_unchecked_bodies]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_the_trigger_phrase_and_issue_search_are_read_from_files[SKILL.md---body "${PHRASE:?}"]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/review-retrigger.md---body "${PHRASE:?}"]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/merge-guard.md-passed only as the read `"${PHRASE:?}"`]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/merge-guard.md---search "${QUERY:?}"]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_the_wave1_bullet_passes_the_phrase_only_as_read
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/conflict-intent.md-scripts/collect-conflict-evidence.sh --path-path-file--0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/conflict-intent.md-scripts/collect-conflict-evidence.sh --path-path-file--0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/conflict-intent.md-scripts/collect-conflict-evidence.sh --path-path-file-  \n\n-0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/conflict-intent.md-scripts/collect-conflict-evidence.sh --path-path-file-  \n\n-0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file--0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file--0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file-  \n\n-0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file-  \n\n-0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh --pr-phrase-file--0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh --pr-phrase-file-  \n\n-0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh --pr-phrase-file-a b;c $d\n-1-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file--0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file--0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-  \n\n-0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-  \n\n-0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-a b;c $d\n-1-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-a b;c $d\n-1-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-Create the pull request-title-file--0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-Create the pull request-title-file--0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-Create the pull request-title-file-  \n\n-0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-Create the pull request-title-file-  \n\n-0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file--0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file--0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file-  \n\n-0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file-  \n\n-0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh --pr-reply-file--0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh --pr-reply-file--0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh --pr-reply-file-  \n\n-0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh --pr-reply-file-  \n\n-0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file--0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file--0-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file-  \n\n-0-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.6bzz2Z/tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file-  \n\n-0-zsh]
51 failed, 92 passed, 211 deselected, 1 warning in 17.49s
