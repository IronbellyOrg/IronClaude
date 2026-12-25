e8549df0e652265aee462426ed96af77c36177c2
family=gate-rejects-genuine-instruction
defect form: the gate fails a line that only quotes instructions code extracted
search: grep -n -E 'NEEDLE_CHARS|_quotes_only|quotes' src/superclaude/cli/review/handoff/contract.py
before:
63:NEEDLE_CHARS = 80  # how much of a critical fact must appear in the document
64:QUOTE_CHARS = 200  # the document quotes at most this much; a marker inside it must stay
96:    end = NEEDLE_CHARS
116:def _quotes_only(line: str, quotes: list[str]) -> bool:
120:    for quote in quotes:
121:        needle = quote[:NEEDLE_CHARS]
174:    quotes = [
184:                if line.strip() and not _quotes_only(line, quotes)
coupled sites: the claim at handoff/publish.py:437-438 that the deterministic document passes the final check.
after:
after: 63:NEEDLE_CHARS = 80  # how much of a critical fact must appear in the document
after: 64:QUOTE_CHARS = 200  # the document quotes at most this much; a marker inside it must stay
after: 96:    end = NEEDLE_CHARS
after: 116:def _quotes_only(line: str, quotes: list[str]) -> bool:
after: 122:        for quote in quotes:
after: 123:            needle = quote[:NEEDLE_CHARS]
after: 182:    quotes = [
after: 188:    quotes += [BULLET.sub("", q) for q in quotes]
after: 194:                if line.strip() and not _quotes_only(line, quotes)
