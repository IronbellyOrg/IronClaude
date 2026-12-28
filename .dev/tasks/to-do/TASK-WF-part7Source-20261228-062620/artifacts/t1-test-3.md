argv: uv run pytest /tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py --rootdir /tmp/sc-1774-p7-old.uXNuQZ -q -p no:cacheprovider -k 'typed or documented_line or blank_lines or conflicted_path or message_file'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=529 of=536 truncated=no
raw: .dev/evidence/TASK-WF-part7Source-20261228-062620/t1-test-3-20261228T172049Z-4ca52c8f.log sha256=4ca52c8ffa117098b969cc56bebdb27c5eac6acecb2d38dac0ff6f68f8bce2ee bytes=51083 lines=536 redactions=0
@@ raw 2-468 sha256=6991a4937e6361b2f73509fc052451eea179915adc19a2a2f4c38486105631a8
=================================== FAILURES ===================================
_ test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-intent.md---path <p>] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   assert '--path <p>' not in '# Conflict ... no round.\n'
E     
E     '--path <p>' is contained here:
E       idence.sh --path <p> --out <cycle_dir><n>/ --base-sha <base_sha> --merge-base <merge_base>
E     ?           ++++++++++
E       ```
E       
E       - Success prints one JSON line `{"dir": "<out>", "files": [...], "missing": [...], "truncated": <bool>}`. The files are `stage1`, `stage2`, `stage3` (each stage the index lists for the path; an absent stage is named in `missing`, for example `stage1` for an add-add), `worktree` (the file with its zdiff3 conflict markers), `log.txt` (the left-right log of the merge) and `diff-ours.txt`, `diff-theirs.txt` (each side's diff from the merg...
E     
E     ...Full output truncated, use '-vv' to show
_ test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-intent.md-git grep -n -F -- <symbol>] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   AssertionError: assert 'git grep -n -F -- <symbol>' not in '# Conflict ... no round.\n'
E     
E     'git grep -n -F -- <symbol>' is contained here:
E       
E       
E       ```bash
E       git grep -n -F -- <symbol>
E       ```...
E     
E     ...Full output truncated, use '-vv' to show
_ test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-intent.md-git add -- <path>] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   AssertionError: assert 'git add -- <path>' not in '# Conflict ... no round.\n'
E     
E     'git add -- <path>' is contained here:
E       
E       
E       ```bash
E       git add -- <path>
E       git rm -- <path>...
E     
E     ...Full output truncated, use '-vv' to show
_ test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-intent.md-git rm -- <path>] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   AssertionError: assert 'git rm -- <path>' not in '# Conflict ... no round.\n'
E     
E     'git rm -- <path>' is contained here:
E       -- <path>
E       git rm -- <path>
E       ```
E       
E       Use `git rm -- <path>` only when the resolution is a deletion. Never stage everything, never take one side for the whole tree, never stash, never skip hooks, never amend....
E     
E     ...Full output truncated, use '-vv' to show
_ test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-mechanical.md-git add -- <path>] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   AssertionError: assert 'git add -- <path>' not in '# Conflict ..._sha>\n```\n'
E     
E     'git add -- <path>' is contained here:
E     ?          ------     ^^
E       ath with `git add -- <path>` or `git rm -- <path>` (J-56); then any `regen:*` path by its rule above, after the precheck. A Tier 2 halt condition: abort, `sync_tier3`.
E     ?               ^^^            ++++++++++++++++++++++
E       
E       **Step 6 (Tier 2 only). Record and grounding check.** Write `<cycle_dir>resolution.md` as `refs/conflict-intent.md` (Tier 2) describes; `resolution_record_ok(parse_resolution_record(text), plan.text_paths)` must return `[]`. Then the Tier 2 grounding check: spawn `evidence-validator` once (Tier 2...
E     
E     ...Full output truncated, use '-vv' to show
_ test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-mechanical.md-git rm -- <path>] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   AssertionError: assert 'git rm -- <path>' not in '# Conflict ..._sha>\n```\n'
E     
E     'git rm -- <path>' is contained here:
E       ath>` or `git rm -- <path>` (J-56); then any `regen:*` path by its rule above, after the precheck. A Tier 2 halt condition: abort, `sync_tier3`.
E     ?           ++++++++++++++++
E       
E       **Step 6 (Tier 2 only). Record and grounding check.** Write `<cycle_dir>resolution.md` as `refs/conflict-intent.md` (Tier 2) describes; `resolution_record_ok(parse_resolution_record(text), plan.text_paths)` must return `[]`. Then the Tier 2 grounding check: spawn `evidence-validator` once (Tier 2 only) over `resolution.md` and the evidence directory; one revision pass....
E     
E     ...Full output truncated, use '-vv' to show
_ test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-mechanical.md-uv run pytest <] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   AssertionError: assert 'uv run pytest <' not in '# Conflict ..._sha>\n```\n'
E     
E     'uv run pytest <' is contained here:
E       k --check
E       uv run pytest <tests covering the resolved paths>
E     ? +++++++++++++++
E       make test
E       ```...
E     
E     ...Full output truncated, use '-vv' to show
_ test_no_path_or_symbol_is_typed_into_a_command[SKILL.md-git add -- <paths>] __
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   AssertionError: assert 'git add -- <paths>' not in '---\nname: ...ads:end-->\n'
E     
E     'git add -- <paths>' is contained here:
E     ?                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                ...
E     
E     ...Full output truncated, use '-vv' to show
_ test_no_path_or_symbol_is_typed_into_a_command[SKILL.md-git commit --only -- <paths>] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   AssertionError: assert 'git commit ...y -- <paths>' not in '---\nname: ...ads:end-->\n'
E     
E     'git commit --only -- <paths>' is contained here:
E     ?           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   ...
E     
E     ...Full output truncated, use '-vv' to show
___ test_no_path_or_symbol_is_typed_into_a_command[SKILL.md-uv run pytest <] ___
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1813: in test_no_path_or_symbol_is_typed_into_a_command
    assert old not in _text(relative)
E   AssertionError: assert 'uv run pytest <' not in '---\nname: ...ads:end-->\n'
E     
E     'uv run pytest <' is contained here:
E       d tests (`uv run pytest <changed-area>`). Advisory only: before running them, invoke `> Skill sc:impact-protocol` with `--diff <base_sha> --tests --output-dir <output-dir>/impact/vg1 --caller sc-pr-submit-protocol`, `<base_sha>` being the commit id the base commit id block of section Branch name commands prints, read only `status`, `degraded`, `tests[]` and `selection_source`, copy its `degraded` tokens into the run-log, and print the `tests[]` paths that fall outside `<changed-area>` as a suggestion for the operator. The VG-1 gate itself is u...
E     
E     ...Full output truncated, use '-vv' to show
_________________ test_the_conflicted_path_is_read_from_a_file _________________
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1823: in test_the_conflicted_path_is_read_from_a_file
    assert block.index(check) < block.index(read) < block.index(call)
           ^^^^^^^^^^^^^^^^^^
E   ValueError: substring not found
_ test_a_documented_line_acts_only_on_what_its_file_lists[add-refs/conflict-intent.md-add --pathspec-from-file-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_acts_only_on_what_its_file_lists[add-refs/conflict-intent.md-add --pathspec-from-file-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_acts_only_on_what_its_file_lists[rm-refs/conflict-intent.md-rm --pathspec-from-file-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'rm --pathspec-from-file'
_ test_a_documented_line_acts_only_on_what_its_file_lists[rm-refs/conflict-intent.md-rm --pathspec-from-file-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'rm --pathspec-from-file'
_ test_a_documented_line_acts_only_on_what_its_file_lists[add-refs/conflict-mechanical.md-add --pathspec-from-file-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_acts_only_on_what_its_file_lists[add-refs/conflict-mechanical.md-add --pathspec-from-file-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_acts_only_on_what_its_file_lists[add-SKILL.md-add --pathspec-from-file-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_acts_only_on_what_its_file_lists[add-SKILL.md-add --pathspec-from-file-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_acts_only_on_what_its_file_lists[commit-SKILL.md-commit --only -F-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
_ test_a_documented_line_acts_only_on_what_its_file_lists[commit-SKILL.md-commit --only -F-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
_ test_a_documented_line_acts_only_on_what_its_file_lists[search-refs/conflict-intent.md-git grep -n -F-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1936: in test_a_documented_line_acts_only_on_what_its_file_lists
    assert done.returncode == 0, done.stdout + done.stderr
E   AssertionError: bash: -c: line 1: syntax error near unexpected token `newline'
E     bash: -c: line 1: `git grep --untracked -n -F -- <symbol>'
E     
E   assert 2 == 0
E    +  where 2 = CompletedProcess(args=['bash', '-c', 'git grep --untracked -n -F -- <symbol>'], returncode=2, stdout='', stderr="bash: -c: line 1: syntax error near unexpected token `newline'\nbash: -c: line 1: `git grep --untracked -n -F -- <symbol>'\n").returncode
_ test_a_documented_line_acts_only_on_what_its_file_lists[search-refs/conflict-intent.md-git grep -n -F-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1936: in test_a_documented_line_acts_only_on_what_its_file_lists
    assert done.returncode == 0, done.stdout + done.stderr
E   AssertionError: zsh:1: parse error near `>'
E     
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['zsh', '-c', 'git grep --untracked -n -F -- <symbol>'], returncode=1, stdout='', stderr="zsh:1: parse error near `>'\n").returncode
_ test_a_documented_line_acts_only_on_what_its_file_lists[tests-refs/conflict-mechanical.md-console_main-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'console_main'
_ test_a_documented_line_acts_only_on_what_its_file_lists[tests-refs/conflict-mechanical.md-console_main-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'console_main'
_ test_a_documented_line_acts_only_on_what_its_file_lists[tests-SKILL.md-console_main-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'console_main'
_ test_a_documented_line_acts_only_on_what_its_file_lists[tests-SKILL.md-console_main-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1932: in test_a_documented_line_acts_only_on_what_its_file_lists
    script = _fill(_documented(relative, marker), **files)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'console_main'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-intent.md-add --pathspec-from-file--bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-intent.md-add --pathspec-from-file--zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-intent.md-add --pathspec-from-file-  \n\n-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-intent.md-add --pathspec-from-file-  \n\n-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[rm-refs/conflict-intent.md-rm --pathspec-from-file--bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'rm --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[rm-refs/conflict-intent.md-rm --pathspec-from-file--zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'rm --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[rm-refs/conflict-intent.md-rm --pathspec-from-file-  \n\n-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'rm --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[rm-refs/conflict-intent.md-rm --pathspec-from-file-  \n\n-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-intent.md documents no command holding 'rm --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-mechanical.md-add --pathspec-from-file--bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-mechanical.md-add --pathspec-from-file--zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-mechanical.md-add --pathspec-from-file-  \n\n-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-mechanical.md-add --pathspec-from-file-  \n\n-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-SKILL.md-add --pathspec-from-file--bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-SKILL.md-add --pathspec-from-file--zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-SKILL.md-add --pathspec-from-file-  \n\n-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[add-SKILL.md-add --pathspec-from-file-  \n\n-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'add --pathspec-from-file'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[commit-SKILL.md-commit --only -F--bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[commit-SKILL.md-commit --only -F--zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[commit-SKILL.md-commit --only -F-  \n\n-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[commit-SKILL.md-commit --only -F-  \n\n-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[tests-refs/conflict-mechanical.md-console_main--bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'console_main'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[tests-refs/conflict-mechanical.md-console_main--zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'console_main'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[tests-refs/conflict-mechanical.md-console_main-  \n\n-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'console_main'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[tests-refs/conflict-mechanical.md-console_main-  \n\n-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'console_main'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[tests-SKILL.md-console_main--bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'console_main'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[tests-SKILL.md-console_main--zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'console_main'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[tests-SKILL.md-console_main-  \n\n-bash] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'console_main'
_ test_a_documented_line_stops_on_an_empty_or_blank_file[tests-SKILL.md-console_main-  \n\n-zsh] _
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1954: in test_a_documented_line_stops_on_an_empty_or_blank_file
    done = _status(shell, _fill(_documented(relative, marker), **files), work)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'console_main'
______ test_the_fix_commit_stops_on_an_empty_or_blank_message_file[-bash] ______
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1969: in test_the_fix_commit_stops_on_an_empty_or_blank_message_file
    line = _documented("SKILL.md", "commit --only -F")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
______ test_the_fix_commit_stops_on_an_empty_or_blank_message_file[-zsh] _______
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1969: in test_the_fix_commit_stops_on_an_empty_or_blank_message_file
    line = _documented("SKILL.md", "commit --only -F")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
___ test_the_fix_commit_stops_on_an_empty_or_blank_message_file[  \n\n-bash] ___
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1969: in test_the_fix_commit_stops_on_an_empty_or_blank_message_file
    line = _documented("SKILL.md", "commit --only -F")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
___ test_the_fix_commit_stops_on_an_empty_or_blank_message_file[  \n\n-zsh] ____
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1969: in test_the_fix_commit_stops_on_an_empty_or_blank_message_file
    line = _documented("SKILL.md", "commit --only -F")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: SKILL.md documents no command holding 'commit --only -F'
_________________ test_blank_lines_in_a_test_list_are_dropped __________________
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1976: in test_blank_lines_in_a_test_list_are_dropped
    assert "if line.strip()" in _documented(relative, "console_main")
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py:1794: in _documented
    raise AssertionError(f"{relative} documents no command holding {marker!r}")
E   AssertionError: refs/conflict-mechanical.md documents no command holding 'console_main'
@@ raw 475-536 sha256=53a7a6d97232be26a07a33f1af76388f731adab4532d0b9c4740e3fcbef713f9
=========================== short test summary info ============================
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-intent.md---path <p>]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-intent.md-git grep -n -F -- <symbol>]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-intent.md-git add -- <path>]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-intent.md-git rm -- <path>]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-mechanical.md-git add -- <path>]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-mechanical.md-git rm -- <path>]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[refs/conflict-mechanical.md-uv run pytest <]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[SKILL.md-git add -- <paths>]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[SKILL.md-git commit --only -- <paths>]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_no_path_or_symbol_is_typed_into_a_command[SKILL.md-uv run pytest <]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_the_conflicted_path_is_read_from_a_file
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[add-refs/conflict-intent.md-add --pathspec-from-file-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[add-refs/conflict-intent.md-add --pathspec-from-file-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[rm-refs/conflict-intent.md-rm --pathspec-from-file-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[rm-refs/conflict-intent.md-rm --pathspec-from-file-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[add-refs/conflict-mechanical.md-add --pathspec-from-file-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[add-refs/conflict-mechanical.md-add --pathspec-from-file-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[add-SKILL.md-add --pathspec-from-file-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[add-SKILL.md-add --pathspec-from-file-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[commit-SKILL.md-commit --only -F-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[commit-SKILL.md-commit --only -F-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[search-refs/conflict-intent.md-git grep -n -F-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[search-refs/conflict-intent.md-git grep -n -F-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[tests-refs/conflict-mechanical.md-console_main-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[tests-refs/conflict-mechanical.md-console_main-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[tests-SKILL.md-console_main-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_acts_only_on_what_its_file_lists[tests-SKILL.md-console_main-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-intent.md-add --pathspec-from-file--bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-intent.md-add --pathspec-from-file--zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-intent.md-add --pathspec-from-file-  \n\n-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-intent.md-add --pathspec-from-file-  \n\n-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[rm-refs/conflict-intent.md-rm --pathspec-from-file--bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[rm-refs/conflict-intent.md-rm --pathspec-from-file--zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[rm-refs/conflict-intent.md-rm --pathspec-from-file-  \n\n-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[rm-refs/conflict-intent.md-rm --pathspec-from-file-  \n\n-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-mechanical.md-add --pathspec-from-file--bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-mechanical.md-add --pathspec-from-file--zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-mechanical.md-add --pathspec-from-file-  \n\n-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-refs/conflict-mechanical.md-add --pathspec-from-file-  \n\n-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-SKILL.md-add --pathspec-from-file--bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-SKILL.md-add --pathspec-from-file--zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-SKILL.md-add --pathspec-from-file-  \n\n-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[add-SKILL.md-add --pathspec-from-file-  \n\n-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[commit-SKILL.md-commit --only -F--bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[commit-SKILL.md-commit --only -F--zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[commit-SKILL.md-commit --only -F-  \n\n-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[commit-SKILL.md-commit --only -F-  \n\n-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[tests-refs/conflict-mechanical.md-console_main--bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[tests-refs/conflict-mechanical.md-console_main--zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[tests-refs/conflict-mechanical.md-console_main-  \n\n-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[tests-refs/conflict-mechanical.md-console_main-  \n\n-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[tests-SKILL.md-console_main--bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[tests-SKILL.md-console_main--zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[tests-SKILL.md-console_main-  \n\n-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_a_documented_line_stops_on_an_empty_or_blank_file[tests-SKILL.md-console_main-  \n\n-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_the_fix_commit_stops_on_an_empty_or_blank_message_file[-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_the_fix_commit_stops_on_an_empty_or_blank_message_file[-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_the_fix_commit_stops_on_an_empty_or_blank_message_file[  \n\n-bash]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_the_fix_commit_stops_on_an_empty_or_blank_message_file[  \n\n-zsh]
FAILED ../../../../../../tmp/sc-1774-p7-old.uXNuQZ/tests/pr_submit/test_static_grep.py::test_blank_lines_in_a_test_list_are_dropped
60 failed, 4 passed, 181 deselected, 1 warning in 3.22s
