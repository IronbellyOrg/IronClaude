f8797dbfa94c1298e3fdd759ee4ef6e427b02691
families=trigger-swallows-fields (probe written after the brief run)
search: grep -n -E '_FULL|_PART|_AFTER_RULING' .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
305:_FULL = re.compile(
309:_PART = re.compile(
315:_AFTER_RULING = {
316:    "kept": lambda rest: _FULL.fullmatch(rest) or _PART.fullmatch(rest),
329:        fields = ruling and _AFTER_RULING[ruling[2]](ruling[3].rstrip())
coupled: .dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py
