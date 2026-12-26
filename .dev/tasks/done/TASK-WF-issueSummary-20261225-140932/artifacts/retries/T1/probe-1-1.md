74431bbe772f2685c161db46c004ddf6d72743cb
family: format-check
defect form: a new code line longer than 88 characters, which the formatter wraps
command: grep -n -E '^.{89,}' tests/hooks/test_estimate_agent_guard.py
before:
141 (comment, present at start)
175 (def line, present at start)
266 (new comment line; the formatter does not wrap comments)
288 (new code line)
289 (new code line)
836 (def line, present at start)
888 (comment, present at start)
coupled sites: none; no other line depends on the wrapping of lines 288-289
after:
141
175
840
892
