e7cb2bdb9698011f98be469356023d856a0fe165
family=fence-line-drop form: a filter that drops a whole line by its first characters
search: grep -n -F '```' .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
before:
259:    lines = [line for line in text.split("\n") if line.strip() and not line.strip().startswith("```")]
coupled: tests/test_reply_find.py fence cases
after:
27:_FENCE = re.compile(r"```[A-Za-z]*")  # a bare code fence; a line that carries more text is never dropped
