7df79449a8016e16cdff4b29f29177ba5b7e904a
family: code-removed-unreadable-file
defect form: a file that is there but is not UTF-8 text is read as an absent file, because `_file` returns None for both
command: grep -n -e '_file(' -- .dev/eval-workspaces/exp-finding-followups/answer.py
before:
24:def _file(repo, commit, path):
57:    text = _file(repo, pool, path)
69:    text, span = _file(repo, landing, path), _span(lines)
143:    span, now = _span(finding["lines"]) or (0, -1), _file(repo, pool, path)
coupled sites: line 143 (check_fixed) is the site of the finding: `code-removed` skipped both presence tests for None. Line 57 (code_window, text of Task 1) printed "(not present at the pool commit)" for such a file; recorded as a note in the notes of Tasks 1 and 2 and corrected in this pass, because it is the same defect form in the same file. Line 69 (landing_text) returns "" for such a file, so `code-removed` fails with `failed:not the cited code`; that is the strict side and stays. For `before-landing` a None at line 143 fails with `failed:gone at the pool commit`; strict side, stays.
after:
24:def _file(repo, commit, path):
57:    text = _file(repo, pool, path)
69:    text, span = _file(repo, landing, path), _span(lines)
143:    span, now = _span(finding["lines"]) or (0, -1), _file(repo, pool, path)
after note: the hits stay because they are the calls themselves. `code-removed` now asks `notes._tree` whether the path is there and fails with `failed:still present` when it is there and cannot be read (answer.py:157-159); code_window names the two cases apart (answer.py:58-59).
