205db9756d3780d18afa8e9b7e02995dff287f80
## family: served-count
defect form: a log line that holds the marker `RESPONSE backend served model=` after a timestamp but whose id has a space (or is empty) is not counted by SERVED_RE (`(\S+)[ \t]*$`), so the served-line count (rule A1) and the parsed id (rule I3) miss it and a call can come out VALID. Same shape on ALIAS_RE (`alias=\S+`): `REQUEST alias= -> ...` (empty alias) is not counted (rule A2).
search: grep -n -E -i -e 'SERVED_RE|ALIAS_RE|served model=|RESPONSE backend|REQUEST alias' -- src/superclaude/cli/review/decide/eval/evidence.py tests/review/decide/eval/test_evidence.py
before-output:
src/superclaude/cli/review/decide/eval/evidence.py:12:    2026-12-18T10:00:00 RESPONSE backend served model=<served id>
src/superclaude/cli/review/decide/eval/evidence.py:13:    2026-12-18T10:00:00 REQUEST alias=<claude-gw-id> -> real=<real id>
src/superclaude/cli/review/decide/eval/evidence.py:15:A call is VALID only when all hold: exactly one `RESPONSE backend served model=` line (rule
src/superclaude/cli/review/decide/eval/evidence.py:16:A1), no `REQUEST alias=` line (A2), a complete stream-json result (A3), and none of I1, I2,
src/superclaude/cli/review/decide/eval/evidence.py:54:SERVED_RE = re.compile(rf"^{_STAMP} RESPONSE backend served model=(\S+)[ \t]*$", re.M)
src/superclaude/cli/review/decide/eval/evidence.py:55:ALIAS_RE = re.compile(rf"^{_STAMP} REQUEST alias=\S+", re.M)
src/superclaude/cli/review/decide/eval/evidence.py:112:    """`(served ids in order, count of REQUEST alias= lines)` of a call's own proxy log.
src/superclaude/cli/review/decide/eval/evidence.py:118:    return SERVED_RE.findall(text), len(ALIAS_RE.findall(text))
src/superclaude/cli/review/decide/eval/evidence.py:358:        hit("A2", f"{alias_lines} REQUEST alias= line(s) in the call's log")
tests/review/decide/eval/test_evidence.py:21:    return f"{STAMP} RESPONSE backend served model={model}"
tests/review/decide/eval/test_evidence.py:25:    return f"{STAMP} REQUEST alias={alias} -> real={real}"
tests/review/decide/eval/test_evidence.py:403:        "noise RESPONSE backend served model=model-z\n"
tests/review/decide/eval/test_evidence.py:404:        f"{STAMP} RESPONSE backend served model=model-b extra words\n"
tests/review/decide/eval/test_evidence.py:408:    assert evidence.SERVED_RE.findall(log) == [REQUESTED]
tests/review/decide/eval/test_evidence.py:409:    assert len(evidence.ALIAS_RE.findall(log + alias_line() + "\n")) == 1
coupled sites (every use of the served-line count or the parsed id):
- evidence.py:54 SERVED_RE (the pattern itself) and evidence.py:55 ALIAS_RE
- evidence.py:118 read_log (SERVED_RE.findall -> ids; len(ALIAS_RE.findall) -> alias count)
- evidence.py:306-310 capture -> _attribute (ids -> served model, proof, status; status unknown when more than one id)
- evidence.py:353-354 rule I3 (served id vs requested)
- evidence.py:355-356 rule A1 (len(served_lines) != 1)
- evidence.py:357-358 rule A2 (alias_lines)
- evidence.py:12-16 module docstring (rule text)
- tests: test_evidence.py:95 (one matching line VALID), :112 (two served lines, A1), :118 (alias line, A2), :400-410 (parser reads only whole timestamped lines)
after:
after (same grep, final files):
after: src/superclaude/cli/review/decide/eval/evidence.py:12:    2026-12-18T10:00:00 RESPONSE backend served model=<served id>
after: src/superclaude/cli/review/decide/eval/evidence.py:13:    2026-12-18T10:00:00 REQUEST alias=<claude-gw-id> -> real=<real id>
after: src/superclaude/cli/review/decide/eval/evidence.py:15:A call is VALID only when all hold: exactly one `RESPONSE backend served model=` line (rule
after: src/superclaude/cli/review/decide/eval/evidence.py:16:A1), no `REQUEST alias=` line (A2), a complete stream-json result (A3), and none of I1, I2,
after: src/superclaude/cli/review/decide/eval/evidence.py:56:SERVED_RE = re.compile(
after: src/superclaude/cli/review/decide/eval/evidence.py:57:    rf"^{_STAMP} RESPONSE backend served model=(.*?)[ \t\r]*$", re.M
after: src/superclaude/cli/review/decide/eval/evidence.py:59:ALIAS_RE = re.compile(rf"^{_STAMP} REQUEST alias=", re.M)
after: src/superclaude/cli/review/decide/eval/evidence.py:116:    """`(served ids in order, count of REQUEST alias= lines)` of a call's own proxy log.
after: src/superclaude/cli/review/decide/eval/evidence.py:122:    return SERVED_RE.findall(text), len(ALIAS_RE.findall(text))
after: src/superclaude/cli/review/decide/eval/evidence.py:362:        hit("A2", f"{alias_lines} REQUEST alias= line(s) in the call's log")
after: tests/review/decide/eval/test_evidence.py:21:    return f"{STAMP} RESPONSE backend served model={model}"
after: tests/review/decide/eval/test_evidence.py:25:    return f"{STAMP} REQUEST alias={alias} -> real={real}"
after: tests/review/decide/eval/test_evidence.py:403:        "noise RESPONSE backend served model=model-z\n"
after: tests/review/decide/eval/test_evidence.py:407:    assert evidence.SERVED_RE.findall(log) == [REQUESTED]
after: tests/review/decide/eval/test_evidence.py:408:    assert len(evidence.ALIAS_RE.findall(log + alias_line() + "\n")) == 1
after: tests/review/decide/eval/test_evidence.py:413:    log = f"{served_line()}\n{STAMP} RESPONSE backend served model=model-b extra words\n"
after: tests/review/decide/eval/test_evidence.py:414:    assert evidence.SERVED_RE.findall(log) == [REQUESTED, "model-b extra words"]
after: tests/review/decide/eval/test_evidence.py:416:    assert len(evidence.ALIAS_RE.findall(f"{STAMP} REQUEST alias= -> real=x\n")) == 1
after: tests/review/decide/eval/test_evidence.py:422:    log = (served_line(), f"{STAMP} RESPONSE backend served model=model-b extra words")
after: tests/review/decide/eval/test_evidence.py:429:        tmp_path, log=(f"{STAMP} RESPONSE backend served model=model-a extra words",)
after: tests/review/decide/eval/test_evidence.py:436:    log = (served_line(), "noise RESPONSE backend served model=model-z")
