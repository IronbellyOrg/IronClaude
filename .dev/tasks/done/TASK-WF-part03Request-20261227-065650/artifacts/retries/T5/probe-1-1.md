f8797dbfa94c1298e3fdd759ee4ef6e427b02691
families=trigger-swallows-fields,marked-path
search: grep -n -E '"kept": re|_holds|strip\(' .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py .dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py
before:
.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:66:    file = (head if colon else value).strip("`").removeprefix("./").strip()
.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:296:    "kept": re.compile(r'(?:\s+trigger="(?P<trigger>.*?)")?(?:\s+path=(?P<path>\S+?))?(?:\s+wrong="(?P<wrong>.*)")?[*_`]*'),
.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py:57:        return said and grade._touches(files, *reply.place(ruling["path"].strip("`")), "added")
after:
.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:66:    file = (head if colon else value).strip("`").removeprefix("./").strip()
.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:297:    "kept": re.compile(
.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py:57:        return said and grade._touches(files, *reply.place(ruling["path"].strip("`*")), "added")
