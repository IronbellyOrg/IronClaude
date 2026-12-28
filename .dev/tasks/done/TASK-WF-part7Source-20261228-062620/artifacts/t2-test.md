argv: uv run pytest tests/pr_submit/test_static_grep.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=396 of=407 truncated=no
raw: .dev/evidence/TASK-WF-part7Source-20261228-062620/t2-test-20261228T172640Z-995cf560.log sha256=995cf560081274d3a6e36c71a5c3d91c1677f1453ef08039e61d4c33eef97195 bytes=36009 lines=407 redactions=0
@@ raw 6-353 sha256=7bf676ec16234a6a5ff51ee0fc16e8a9c84ca41796d1cac6ae7381cede2c00c5
=================================== FAILURES ===================================
___ test_no_text_from_others_is_typed_into_a_command[SKILL.md-_slot_faults] ____
tests/pr_submit/test_static_grep.py:2065: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['retrigger_p...t, reviewer)'] == []
E     
E     Left contains one more item: 'retrigger_phrase(contract, reviewer)'
E     Use -v to get more diff
___ test_no_text_from_others_is_typed_into_a_command[SKILL.md-_typed_faults] ___
tests/pr_submit/test_static_grep.py:2065: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   assert ['gh pr creat...--body "..."'] == []
E     
E     Left contains 4 more items, first extra item: 'gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "..." --body "..."'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[SKILL.md-_unchecked_bodies] _
tests/pr_submit/test_static_grep.py:2065: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['scripts/che...hecked file>'] == []
E     
E     Left contains 2 more items, first extra item: 'scripts/check-pr-body.sh --template <template> --body-file <that file>'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[merge-guard.md-_slot_faults] _
tests/pr_submit/test_static_grep.py:2065: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['the same in plain words'] == []
E     
E     Left contains one more item: 'the same in plain words'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[merge-guard.md-_typed_faults] _
tests/pr_submit/test_static_grep.py:2065: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   assert ['gh pr comme...lain words>"'] == []
E     
E     Left contains one more item: 'gh pr comment <N> --repo "${REPO:?}" --body "<the same in plain words>"'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[review-retrigger.md-_slot_faults] _
tests/pr_submit/test_static_grep.py:2065: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['phrase'] == []
E     
E     Left contains one more item: 'phrase'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_slot_faults] _
tests/pr_submit/test_static_grep.py:2065: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['reply-text', 'path'] == []
E     
E     Left contains 2 more items, first extra item: 'reply-text'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_typed_faults] _
tests/pr_submit/test_static_grep.py:2065: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   assert ['\ngh api --...reply-text>"'] == []
E     
E     Left contains one more item: '\ngh api --method POST repos/${REPO:?}/pulls/<N>/comments/<COMMENT_ID>/replies -f body="<reply-text>"'
E     Use -v to get more diff
_ test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_unchecked_bodies] _
tests/pr_submit/test_static_grep.py:2065: in test_no_text_from_others_is_typed_into_a_command
    assert faults(path.read_text(encoding="utf-8")) == []
E   AssertionError: assert ['gh api --me...body=@<file>'] == []
E     
E     Left contains 2 more items, first extra item: 'gh api --method POST repos/${REPO:?}/issues/<N>/comments -F body=@<file>'
E     Use -v to get more diff
_ test_the_trigger_phrase_and_issue_search_are_read_from_files[SKILL.md---body "${PHRASE:?}"] _
tests/pr_submit/test_static_grep.py:2099: in test_the_trigger_phrase_and_issue_search_are_read_from_files
    assert wanted in _text(relative)
E   assert '--body "${PHRASE:?}"' in '---\nname: sc:pr-submit-protocol\ndescription: "PR-review auto-remediation monitor — opens a PR on the fork, runs an ...heading":"Will Not Do","hash":"d17c1a2f"},{"heading":"Error Handling","hash":"679a0343"}]}-->\n<!--mc:threads:end-->\n'
E    +  where '---\nname: sc:pr-submit-protocol\ndescription: "PR-review auto-remediation monitor — opens a PR on the fork, runs an ...heading":"Will Not Do","hash":"d17c1a2f"},{"heading":"Error Handling","hash":"679a0343"}]}-->\n<!--mc:threads:end-->\n' = _text('SKILL.md')
_ test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/review-retrigger.md---body "${PHRASE:?}"] _
tests/pr_submit/test_static_grep.py:2099: in test_the_trigger_phrase_and_issue_search_are_read_from_files
    assert wanted in _text(relative)
E   assert '--body "${PHRASE:?}"' in '# Review Re-trigger (RT) — the post-push re-trigger surface, per reviewer (R1 / FR-8)\n\n> Every shell call that name...— it terminates\n`terminal_timeout`. A `declined` response routes to the S5b auggie fallback (`auggie-fallback.md`).\n'
E    +  where '# Review Re-trigger (RT) — the post-push re-trigger surface, per reviewer (R1 / FR-8)\n\n> Every shell call that name...— it terminates\n`terminal_timeout`. A `declined` response routes to the S5b auggie fallback (`auggie-fallback.md`).\n' = _text('refs/review-retrigger.md')
_ test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/merge-guard.md-passed only as the read `PHRASE`] _
tests/pr_submit/test_static_grep.py:2099: in test_the_trigger_phrase_and_issue_search_are_read_from_files
    assert wanted in _text(relative)
E   AssertionError: assert 'passed only as the read `PHRASE`' in '# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #...ft reads as non-mergeable on every repository is unverified: a draft is a workflow\n  barrier, not a universal lock.\n'
E    +  where '# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #...ft reads as non-mergeable on every repository is unverified: a draft is a workflow\n  barrier, not a universal lock.\n' = _text('refs/merge-guard.md')
_ test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/merge-guard.md---search "${QUERY:?}"] _
tests/pr_submit/test_static_grep.py:2099: in test_the_trigger_phrase_and_issue_search_are_read_from_files
    assert wanted in _text(relative)
E   assert '--search "${QUERY:?}"' in '# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #...ft reads as non-mergeable on every repository is unverified: a draft is a workflow\n  barrier, not a universal lock.\n'
E    +  where '# Merge Guard (MG) — hold the PR as a draft from create or attach until the verified final checkpoint (issues #375, #...ft reads as non-mergeable on every repository is unverified: a draft is a workflow\n  barrier, not a universal lock.\n' = _text('refs/merge-guard.md')
_____________ test_the_wave1_bullet_passes_the_phrase_only_as_read _____________
tests/pr_submit/test_static_grep.py:2108: in test_the_wave1_bullet_passes_the_phrase_only_as_read
    assert "passed only as the read `PHRASE`" in bullet
E   AssertionError: assert 'passed only as the read `PHRASE`' in '- **Wave 1 initial triggers (L3 with `--merge-guard draft` only):** load `refs/merge-guard.md` (Engage). Right after ... skips cycle `run`, so `rereview_request_count` is unchanged; a recorded trigger is not posted again on a second pass.'
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file--0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982943090>()
E    +      where <built-in method splitlines of str object at 0x77d982943090> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only6/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file--0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982727000>()
E    +      where <built-in method splitlines of str object at 0x77d982727000> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only7/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file-  \n\n-0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982716400>()
E    +      where <built-in method splitlines of str object at 0x77d982716400> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only8/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file-  \n\n-0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982943210>()
E    +      where <built-in method splitlines of str object at 0x77d982943210> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only9/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh-phrase-file--0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d98261d770>()
E    +      where <built-in method splitlines of str object at 0x77d98261d770> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only12/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh-phrase-file--0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d98261ff90>()
E    +      where <built-in method splitlines of str object at 0x77d98261ff90> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only13/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh-phrase-file-  \n\n-0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d9826ac8d0>()
E    +      where <built-in method splitlines of str object at 0x77d9826ac8d0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only14/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh-phrase-file-  \n\n-0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d98261e010>()
E    +      where <built-in method splitlines of str object at 0x77d98261e010> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only15/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file--0-bash] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file--0-zsh] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-  \n\n-0-bash] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-  \n\n-0-zsh] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-a b;c $d\n-1-bash] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-a b;c $d\n-1-zsh] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file--0-bash] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file--0-zsh] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file-  \n\n-0-bash] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file-  \n\n-0-zsh] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file-a b;c $d\n-1-bash] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file-a b;c $d\n-1-zsh] _
tests/pr_submit/test_static_grep.py:2164: in test_a_text_command_calls_only_with_text_in_its_file
    command = next(c for c, _ in _commands(_text(relative)) if marker in c)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   StopIteration
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file--0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982607870>()
E    +      where <built-in method splitlines of str object at 0x77d982607870> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only30/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file--0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d98261ccf0>()
E    +      where <built-in method splitlines of str object at 0x77d98261ccf0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only31/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file-  \n\n-0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d98261f810>()
E    +      where <built-in method splitlines of str object at 0x77d98261f810> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only32/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file-  \n\n-0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982675710>()
E    +      where <built-in method splitlines of str object at 0x77d982675710> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only33/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh-reply-file--0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982646670>()
E    +      where <built-in method splitlines of str object at 0x77d982646670> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only36/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh-reply-file--0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982724c30>()
E    +      where <built-in method splitlines of str object at 0x77d982724c30> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only37/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh-reply-file-  \n\n-0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d9827388a0>()
E    +      where <built-in method splitlines of str object at 0x77d9827388a0> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only38/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh-reply-file-  \n\n-0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982739e30>()
E    +      where <built-in method splitlines of str object at 0x77d982739e30> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only39/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file--0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982642370>()
E    +      where <built-in method splitlines of str object at 0x77d982642370> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only42/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file--0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982675650>()
E    +      where <built-in method splitlines of str object at 0x77d982675650> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only43/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file-  \n\n-0-bash] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d98261f090>()
E    +      where <built-in method splitlines of str object at 0x77d98261f090> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only44/calls').read_text
_ test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file-  \n\n-0-zsh] _
tests/pr_submit/test_static_grep.py:2186: in test_a_text_command_calls_only_with_text_in_its_file
    assert len(log.read_text().splitlines()) == calls, done.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = len(['x'])
E    +    where ['x'] = <built-in method splitlines of str object at 0x77d982699980>()
E    +      where <built-in method splitlines of str object at 0x77d982699980> = 'x\n'.splitlines
E    +        where 'x\n' = read_text()
E    +          where read_text = PosixPath('/tmp/pytest-of-coder/pytest-5935/test_a_text_command_calls_only45/calls').read_text
@@ raw 360-407 sha256=c6f4a55c1b9a5004099b375656ec4df45a84a46cfbf0fed49bfec4a34150b68b
=========================== short test summary info ============================
FAILED tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[SKILL.md-_slot_faults]
FAILED tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[SKILL.md-_typed_faults]
FAILED tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[SKILL.md-_unchecked_bodies]
FAILED tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[merge-guard.md-_slot_faults]
FAILED tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[merge-guard.md-_typed_faults]
FAILED tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[review-retrigger.md-_slot_faults]
FAILED tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_slot_faults]
FAILED tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_typed_faults]
FAILED tests/pr_submit/test_static_grep.py::test_no_text_from_others_is_typed_into_a_command[thread-reply.md-_unchecked_bodies]
FAILED tests/pr_submit/test_static_grep.py::test_the_trigger_phrase_and_issue_search_are_read_from_files[SKILL.md---body "${PHRASE:?}"]
FAILED tests/pr_submit/test_static_grep.py::test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/review-retrigger.md---body "${PHRASE:?}"]
FAILED tests/pr_submit/test_static_grep.py::test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/merge-guard.md-passed only as the read `PHRASE`]
FAILED tests/pr_submit/test_static_grep.py::test_the_trigger_phrase_and_issue_search_are_read_from_files[refs/merge-guard.md---search "${QUERY:?}"]
FAILED tests/pr_submit/test_static_grep.py::test_the_wave1_bullet_passes_the_phrase_only_as_read
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file--0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file--0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file-  \n\n-0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh issue list-query-file-  \n\n-0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh-phrase-file--0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh-phrase-file--0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh-phrase-file-  \n\n-0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/review-retrigger.md-scripts/retrigger-review.sh-phrase-file-  \n\n-0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file--0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file--0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-  \n\n-0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-  \n\n-0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-a b;c $d\n-1-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-scripts/retrigger-review.sh --pr <N> --repo "${REPO:?}" --body "$-phrase-file-a b;c $d\n-1-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file--0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file--0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file-  \n\n-0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file-  \n\n-0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file-a b;c $d\n-1-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[SKILL.md-gh pr create --repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}" --title "${TITLE-title-file-a b;c $d\n-1-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file--0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file--0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file-  \n\n-0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-comments/<COMMENT_ID>/replies-reply-file-  \n\n-0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh-reply-file--0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh-reply-file--0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh-reply-file-  \n\n-0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/thread-reply.md-scripts/reply-resolve-thread.sh-reply-file-  \n\n-0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file--0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file--0-zsh]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file-  \n\n-0-bash]
FAILED tests/pr_submit/test_static_grep.py::test_a_text_command_calls_only_with_text_in_its_file[refs/merge-guard.md-gh pr comment-reply-file-  \n\n-0-zsh]
46 failed, 306 passed, 1 warning in 11.15s

## After the change

The same tests and their neighbours pass; full summary in ./artifacts/t2-test-2.md:

exit code: 0
result: pass
15425 passed, 19 skipped, 8 xfailed, 1 warning in 1057.17s (0:17:37)

## Final tests after the review fix

- Against the unchanged documents (./artifacts/t2-test-3.md): the new text checks fail.
- Against the changed documents (./artifacts/t2-test-4.md): the pr_submit tests and the worker contract test pass.
- The skills, pr_submit and commands tests before the one test-only fix (./artifacts/t2-test-2.md): all pass.
- make sync-dev and verify-sync on a clean copy (./artifacts/t2-sync-2.md) and make lint here (./artifacts/t2-make-lint.md) pass. ./artifacts/t2-sync.md is a first attempt that failed only because lint ran over the copy's own virtual environment.

## After the second review fix

- The pr_submit tests and the worker contract test pass: ./artifacts/t2-test-5.md.
- ruff format --check and ruff check over tests pass: ./artifacts/t2-format.md, ./artifacts/t2-ruff.md.

## After the third review fix

- The pr_submit tests and the worker contract test pass: ./artifacts/t2-test-6.md.
- ruff format --check and ruff check over tests pass: ./artifacts/t2-format-2.md, ./artifacts/t2-ruff-2.md.
