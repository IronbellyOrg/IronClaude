f9c53ec66b14d88c00dec91d41271dbced8f6966
family=safety-tag-pattern
form: the tag pattern cuts a longer word or misses a spaced mark around the separator
command: grep -n '_TAG' .dev/eval-workspaces/exp-find-then-disprove/ftd/rows.py
before:
13:_TAG = re.compile(rf"{_MARKS}safety{_MARKS}\s*[=:]\s*{_MARKS}\s*(?:yes|no|y|n)(?![A-Za-z0-9]){_MARKS}", re.I)
34:    return " ".join(_TAG.sub(" ", text or "").split())
coupled: the test of the tag removal in .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py
after:
13:_GAP = r"[*`_\s]*"  # spaces and marks in any order
15:_TAG = re.compile(rf"{_MARKS}safety{_GAP}[=:]{_GAP}(?:yes|no|y|n)(?![A-Za-z0-9]|[_-]+[A-Za-z0-9]){_MARKS}", re.I)
36:    return " ".join(_TAG.sub(" ", text or "").split())
