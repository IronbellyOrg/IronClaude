4d2ed8f089260419102ca99212ee97620a20f6e3
Implementer claims (not evidence; the reviewer does not read this file):
- Built: refreshed every named test citation with a script, hand-edited the text citations and reader notes, relabelled the historical blocks, and logged the checks in t8-citations.log.
- Why: the script re-points `path:line test_name` tokens at the live `def` line, which is mechanical and checkable.
- Believed met: T8.AC1 (all 71 named citations read OK, text citations re-read) and T8.AC2 (statuses, counts and local-only markers unchanged).
- Missed: the helper scripts counted lines with Python `str.splitlines()`, which also breaks at U+2028, U+2029 and U+0085; `tests/skills/test_release_testing_record.py` holds those characters, so its citations after line 2018 were 4 too high.
- Extras: none apply (documentation only); no lint, type check or test ran.
