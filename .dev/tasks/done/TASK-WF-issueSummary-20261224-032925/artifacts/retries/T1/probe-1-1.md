da345207abe6805747b51d175402367053affda6
family code-fence-removal: fences other than a closed backtick pair are not removed
search: grep -n -E "_FENCE|fence" .dev/issues/1731/research/jevforms.py tests/skills/test_issue_jev_forms.py
.dev/issues/1731/research/jevforms.py:78:_FENCE = re.compile(r"```.*?```", re.S)
.dev/issues/1731/research/jevforms.py:88:    body = _FENCE.sub(" ", _COMMENT.sub(" ", record["body"] or ""))
tests/skills/test_issue_jev_forms.py:127:        "```\n- inside a fence\n```\nPlain words.",
coupled: rich_line, the no-list-items test
family shorter-wording-coverage: a test pins only some of the form F texts
search: grep -n -E "SHORTER" .dev/issues/1731/research/jevforms.py tests/skills/test_issue_jev_forms.py
.dev/issues/1731/research/jevforms.py:47:SHORTER = {
.dev/issues/1731/research/jevforms.py:126:    texts = SHORTER if form == "F" else QUESTIONS
tests/skills/test_issue_jev_forms.py:111:    assert set(forms.SHORTER) == set(forms.QUESTIONS)
coupled: the SHORTER table
after code-fence-removal:
.dev/issues/1731/research/jevforms.py:78:_FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
.dev/issues/1731/research/jevforms.py:86:def outside_fences(text: str) -> list[str]:
.dev/issues/1731/research/jevforms.py:87:    """The lines outside code fences; a fence that is never closed runs to the end."""
.dev/issues/1731/research/jevforms.py:88:    kept, fence = [], ""
.dev/issues/1731/research/jevforms.py:90:        mark = _FENCE.match(line)
.dev/issues/1731/research/jevforms.py:91:        if not fence:
.dev/issues/1731/research/jevforms.py:93:                fence = mark[1]
.dev/issues/1731/research/jevforms.py:96:        elif mark and mark[1].startswith(fence) and not mark[2].strip():
.dev/issues/1731/research/jevforms.py:97:            fence = ""
.dev/issues/1731/research/jevforms.py:104:    items = "\n".join(line for line in outside_fences(body) if _ITEM.match(line))
tests/skills/test_issue_jev_forms.py:153:        "```\n- inside a fence\n```\nPlain words.",
tests/skills/test_issue_jev_forms.py:154:        "~~~\n- inside a tilde fence\n~~~\nPlain words.",
tests/skills/test_issue_jev_forms.py:155:        "````\n```\n- inside a wrapped fence\n```\n````\nPlain words.",
tests/skills/test_issue_jev_forms.py:156:        "Plain words.\n```\n- inside a fence that is never closed",
after shorter-wording-coverage:
.dev/issues/1731/research/jevforms.py:47:SHORTER = {
.dev/issues/1731/research/jevforms.py:141:    texts = SHORTER if form == "F" else QUESTIONS
tests/skills/test_issue_jev_forms.py:103:F_TEXTS = {  # question, true, false
tests/skills/test_issue_jev_forms.py:137:    assert asked == F_TEXTS
