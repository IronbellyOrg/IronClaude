1f20de805485d7866cc2bf2ed3be4d13500758fd
family: field-read-from-quoted-text
defect form: a field of a finding line (at=, family=) is searched over the whole line, so the same words inside the quoted anchor text or the free fix text are taken for the field.
command: grep -n -E 'at=|family=|sev=blocking' .dev/eval-workspaces/exp-subtract-first/counter.py
before:
26:        if "sev=blocking" in rest.split():
35:    at = re.search(r"(?:^|\s)at=([^\s:]+)", rest)
36:    fam = re.search(r"(?:^|\s)family=(\S+)", rest)
56:                unknown = True  # no at= field, or an absolute path: like a missing file
coupled sites: counter.py:26 (sev=blocking is tested over the split words of the whole line, so the word inside a quoted anchor or the fix text would also count); counter.py:35 and :36 are the two searches; next_fix and same_place both go through place(), so no other site reads a field.
after:
26:        if "sev=blocking" in fields(rest).split():
35:    so a word such as `at=` inside an anchor or a fix sentence is never taken for a field."""
42:    at = re.search(r"(?:^|\s)at=([^\s:]+)", rest)
43:    fam = re.search(r"(?:^|\s)family=(\S+)", rest)
63:                unknown = True  # no at= field, or an absolute path: like a missing file
after note: lines 26, 42 and 43 now read only the output of fields() (counter.py:33-36), which empties quoted text and cuts the line at " fix="; line 35 is its docstring and line 63 a comment. Test: tests/test_counter.py test_fields_inside_quoted_text_or_the_fix_text_are_not_read (failing-first run in artifacts/t3-red-2.log, passing run in artifacts/t3-green-2.log).
