00cb8ae77a6cb5f3deeb77135e33ae4a42746868
family: underscore-marks
defect form: a pattern counts the underscore as a letter of a word, so a mark word or a finding id written in underscore bold is not read
command: grep -n -F -e A-Za-z0-9_ -e '_RUN = ' -- .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
before (the same search over the file of the reviewed tree r1-1):
16:_RUN = "[*_`]*"  # bold and code marks
21:_FIDS = re.compile(rf"(?<![A-Za-z0-9_]){_FID}")
24:_MARK = re.compile(rf"{_RUN}{_CID}{_RUN}(?:\s*[:=-]{_RUN}\s*|\s+){_RUN}(?i:(unmet|met))(?![A-Za-z0-9_])")
coupled sites: .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py the patterns _FIDS and _MARK (the two hits); _RUN, _LEAD and _wrapped already take the underscore as a bold mark; .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py the table of bold marks and the table of unparseable replies get rows in underscore bold
after:
16:_RUN = "[*_`]*"  # bold and code marks
family: docstring-pointer
defect form: a module comment says a list stands in a file that does not hold it
command: grep -n -F -e LEFT-OUT-RULES -- .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
before (the same search over the file of the reviewed tree r1-1):
5:and code marks, key order) and what it cannot tell apart are listed in `LEFT-OUT-RULES.md`.
coupled sites: none in .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py beyond the hit; .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py does not name that file
after:
