7ea8a1b6a3f706b68b752208d76b3ef9a7d6a6ff
families=underscore-marks,repair-red-run (written after the brief run, not before it)
search: grep -n -E '_MARKS|_END|_SAFETY' .dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py
14:_MARKS = re.compile("""["'`*_\u201c\u201d\u2018\u2019]""")
15:_END = r"(?![A-Za-z0-9])"
16:_NAMED = re.compile(rf"(?:amiss|false|harm|constraint)\s*[=:]\s*(?:yes|no|y|n){_END}", re.I)
17:_SINGLE = re.compile(rf"chk\s*=\s*(?:yes|no|y|n){_END}", re.I)
20:_SAFETY = re.compile(r"safety\s*=", re.I)
35:    text = _MARKS.sub(" ", text)
80:        or len(_SAFETY.findall(_MARKS.sub(" ", raw))) > 1
coupled: .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py mark cases; .dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/t3-red.md
