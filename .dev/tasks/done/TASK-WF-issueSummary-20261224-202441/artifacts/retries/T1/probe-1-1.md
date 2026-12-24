23a60d44b7ebeab849ad14ef5ab2ad7cbf62e437
family list-rule-extra-marks: a mark is trimmed from each list part although the plan names only quotes, backticks and spaces
search: grep -n "strip(" src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
before:
61:    core = value.rstrip(_TRAILING)
67:    if joiner.strip().lower() == "is" and re.search(r"\s", value):
71:        parts = re.split(r"[,;]|\band\b|\bor\b", core.strip("()[]{}."))
72:        parts = [part.strip("\"'`* ") for part in parts]
100:            value = _UNQUOTED.match(text, start)[0].rstrip(",;")
coupled: the outer strip of the whole value (line 71), which the bold-value quiet test depends on
after:
61:    core = value.rstrip(_TRAILING)
67:    if joiner.strip().lower() == "is" and re.search(r"\s", value):
73:            r"[,;]|(?<![\w.-])(?:and|or)(?![\w.-])", core.strip("()[]{}.*")
75:        parts = [part.strip("\"'` ") for part in parts]
103:            value = _UNQUOTED.match(text, start)[0].rstrip(",;")
