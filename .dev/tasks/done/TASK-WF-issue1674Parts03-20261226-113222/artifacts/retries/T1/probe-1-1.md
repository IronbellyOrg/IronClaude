9d6d481210ccddb7a0fbe47eb527cfc9d767d2e4
family: line-numbering
defect form: file text is split into numbered lines with str.splitlines(), which also breaks on U+2028, U+2029, form feed and similar characters, so line numbers can differ from git's
command: grep -n -e splitlines -- .dev/eval-workspaces/exp-finding-followups/answer.py
before:
18:    return "\n".join([f"BEGIN DATA {label}", *(f"| {line}" for line in text.splitlines() or [""]), f"END DATA {label}"])
52:    rows = text.splitlines()
62:    return "\n".join(text.splitlines()[span[0] - 1:span[1]]) if text is not None and span else ""
coupled sites: line 18 (data_block) numbers nothing; it splits on every kind of line break on purpose, so that no part of a data text can start a packet line without "| " in front. It stays as it is. Lines 52 and 62 are the two sites to fix.
after:
18:    return "\n".join([f"BEGIN DATA {label}", *(f"| {line}" for line in text.splitlines() or [""]), f"END DATA {label}"])
