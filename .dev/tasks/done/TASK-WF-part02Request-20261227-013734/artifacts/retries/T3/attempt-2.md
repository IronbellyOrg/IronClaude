argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1671 diff --no-renames --patch-with-stat 00cb8ae77a6cb5f3deeb77135e33ae4a42746868 5ba58585d8e089ccae378818eab5db7f41d67250 -- ':(literal).dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py' ':(literal).dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=474 of=474 truncated=no
raw: .dev/evidence/TASK-WF-part02Request-20261227-013734/attempt-2-20261227T023228Z-a4a7cf18.log sha256=a4a7cf1829150047c3b45d3289d53ef87a7c2b65e82e58596dfbe0fb973387aa bytes=23064 lines=474 redactions=0
@@ raw 1-474 sha256=a4a7cf1829150047c3b45d3289d53ef87a7c2b65e82e58596dfbe0fb973387aa
 .../exp-find-then-disprove/ftd/reply.py            | 231 +++++++++++++++++++++
 .../exp-find-then-disprove/tests/test_reply.py     | 227 ++++++++++++++++++++
 2 files changed, 458 insertions(+)

diff --git a/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py b/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
new file mode 100644
index 0000000000..85ec294960
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
@@ -0,0 +1,231 @@
+"""Reader of a reviewer's reply: finding records and criterion marks (issue 1671, part 02).
+
+Pure functions over text. `parse_review` returns for every text and never raises: a reply it
+cannot read is reported by a short code. It accepts harmless differences of form: list marks,
+bold and code marks, and keys in another order.
+"""
+
+import re
+from typing import NamedTuple
+
+from . import formats
+
+ERRORS = ("finding-no-answers", "no-mark", "mark-no-citation", "unmet-no-finding")  # checked in this order
+NAMES = ("amiss", "false", "harm", "constraint")
+_NUM = r"\d{1,9}"  # a longer run of digits is never turned into a number
+_RUN = "[*_`]*"  # bold and code marks
+_FID = r"F\d+\.\d+"
+_CID = rf"(?i:(?:T[0-9A-Za-z.-]*?\.)?AC({_NUM}))(?!\d)"
+_LIST = re.compile(r"(?:[-*+]|\d+[.)]) ")
+_LEAD = re.compile(rf"({_RUN})(?:({_FID})(?!\d)|{_CID})({_RUN}):?{_RUN}")
+_FIDS = re.compile(rf"(?<![A-Za-z0-9]){_FID}")  # an underscore before an id is a bold mark
+_KEY = re.compile(r"(?<=\s)([*`]*)(\[?)(ac|at|anchor|chk|family|fix|covers|sev|trigger|first|origin)[*`]*=\**")
+_TIGHT_CHK = re.compile(r"chk[*`]*=")
+# No two runs of marks stand side by side in the pattern, so a long run of marks is read once.
+_MARK = re.compile(rf"{_RUN}{_CID}{_RUN}(?:\s*[:=-]{_RUN}(?:\s+{_RUN})?|\s+{_RUN})(?i:(unmet|met))(?!{_RUN}[A-Za-z0-9])")
+_CITE = re.compile(rf"(.+):({_NUM})(?:-({_NUM}))?(?!\d)")
+_NO_PATH = re.compile(r"""[\s,;()\[\]{}@"'`]+""")
+_QUOTE_BRACKET, _BRACKET = re.compile(r'(") *\]'), re.compile(r"()\]")
+_COLON = re.compile(r":(?=\s|$)")
+_SPACE = re.compile(r"\s*")
+_ANSWER = "(y|n|yes|no)"
+_CHK = re.compile(
+    "|".join((",".join([_ANSWER] * 4), ",".join(f"{name}[=:]{_ANSWER}" for name in NAMES), "([yn])" * 4)), re.I
+)
+
+
+class Review(NamedTuple):
+    """`error` is None or one of ERRORS; with an error, `marks` and `findings` are empty."""
+
+    error: str
+    marks: list
+    findings: list
+
+
+class Mark(NamedTuple):
+    """One criterion mark: its number, met or not, its (path, first line, last line) citations, its finding ids."""
+
+    criterion: int
+    met: bool
+    citations: list
+    findings: list
+
+
+def place(value):
+    """Turn `path:line` or `path:first-last` into (file, line); a part that cannot be read is null, never guessed."""
+    head, colon, tail = value.rpartition(":")
+    span = re.fullmatch(rf"({_NUM})(?:-({_NUM}))?", tail) if colon else None
+    numbers = [int(number) for number in span.groups() if number] if span else [0]
+    line = None if numbers[0] < 1 or numbers[0] > numbers[-1] else numbers[0] if len(numbers) == 1 else numbers
+    file = (head if colon else value).strip("`").removeprefix("./").strip()
+    return file or None, line
+
+
+def _clean(line):
+    """A line or piece without outer white space, its list mark and the code marks around the whole of it."""
+    line = line.strip()
+    line = line[_LIST.match(line).end() :] if _LIST.match(line) else line
+    lead = _LEAD.match(line)
+    if lead and lead[1].count("`") == 1 and "`" not in lead[4] and line.endswith("`"):
+        line = line[:-1]
+    return line, lead
+
+
+def _usable(key, seen):
+    """The first occurrence of a key counts, and only `covers` may stand in a square bracket."""
+    return key and key[3] not in seen and (not key[2] or key[3] == "covers")
+
+
+def _next_key(rest, start, seen):
+    return next((key for key in _KEY.finditer(rest, start) if _usable(key, seen)), None)
+
+
+def _closing(rest, start, seen, coded):
+    """Where the quoted value that starts at `start` ends: after its closing quote, or None when it has none."""
+    at = rest.find('"', start + 1 + coded)
+    while at != -1:
+        for end in (at + 2, at + 1) if coded and rest.startswith("`", at + 1) else (at + 1,):
+            after = _SPACE.match(rest, end).end()
+            if end == len(rest) or rest[end] == ":" or (after > end and _usable(_KEY.match(rest, after), seen)):
+                return end
+        at = rest.find('"', at + 1)
+    return None
+
+
+def _cut(tail):
+    """(the text before the colon that starts the closing text, the closing text)."""
+    colon = _COLON.search(tail)
+    return (tail[: colon.start()], tail[colon.end() :].strip()) if colon else (tail, "")
+
+
+def _strip(raw, coded):
+    """A value without outer white space, bold marks at its end and one pair of quote or code marks."""
+    value = raw.strip().rstrip("*").strip()
+    if coded and value.endswith("`") and not value.startswith("`"):  # code marks around a whole key=value pair
+        value = value[:-1]
+    both = value.startswith('`"')
+    for mark in '`"' if both else '"`':
+        if len(value) > 1 and value[0] == value[-1] == mark:
+            value = value[1:-1]
+            if not both:
+                break
+    return value
+
+
+def _values(rest):
+    """({known key: cleaned value}, closing text) of the text after a finding id; None when it holds no known key."""
+    values, seen, text = {}, set(), ""
+    key = _next_key(rest, 0, seen)
+    if not key:
+        return None
+    while key:
+        name, coded, start, end = key[3], key[1].endswith("`"), key.end(), None
+        seen.add(name)
+        if coded and rest.startswith("`", start) and not rest.startswith("``", start):
+            start += 1  # code marks around the key and its equals sign only
+        quoted = rest.startswith('"', start)
+        if key[2]:  # [covers=...]: the value ends at the bracket, which belongs to no value
+            closer = (_QUOTE_BRACKET if quoted else _BRACKET).search(rest, start + quoted)
+            if closer:
+                raw, end = rest[start : closer.end(1)], closer.end()
+        if end is None and (quoted or rest.startswith('`"', start)):
+            end = _closing(rest, start, seen, not quoted)
+            raw = rest[start:end]
+        following = _next_key(rest, start if end is None else end, seen)
+        if end is not None:
+            text = "" if following else _cut(rest[end:])[1]
+        elif following:
+            raw = rest[start : following.start()]
+        else:
+            raw, text = _cut(rest[start:])
+        values[name] = _strip(raw, coded)
+        key = following
+    return values, text
+
+
+def _answers(value):
+    form = _CHK.fullmatch(re.sub(r"\s", "", value))
+    return form and dict(zip(NAMES, (answer[0] in "yY" for answer in form.groups() if answer)))
+
+
+def _record(fid, values, text):
+    """The finding record of one finding line, or None when its four answers cannot be read."""
+    answers = _answers(values.get("chk", ""))
+    if not answers:
+        return None
+    file, line = place(values["at"]) if "at" in values else (None, None)
+    record = {"format": "ftd-finding/1", "id": fid, "scope": values.get("ac"), "file": file, "line": line}
+    record.update(anchor=values.get("anchor"), answers=answers, fix=values.get("fix"), text=text)
+    if "covers" in values:
+        record["covers"] = values["covers"]
+    return formats.validate("ftd-finding/1", record)
+
+
+def _wrapped(line):
+    """The finding ids of a line that holds nothing else but `and`, commas, semicolons, spaces, brackets, a full stop."""
+    bare = re.sub(r"^(?:findings=|Findings:)", "", re.sub("[*_`]+", "", line).strip())
+    left = re.sub(r"\band\b", "", _FIDS.sub("", bare)).rstrip().removesuffix(".")
+    return [] if re.search(r"[^\s,;()\[\]]", left) else _FIDS.findall(bare)
+
+
+def _citations(rest):
+    cites = []
+    for token in _NO_PATH.split(rest):
+        cite = _CITE.match(token)
+        path = cite and cite[1].strip("*").removeprefix("./")
+        if path:
+            cites.append((path, int(cite[2]), int(cite[3] or cite[2])))
+    return cites
+
+
+def _marks(line):
+    """The marks of a line that is no finding line; a piece that starts no mark belongs to the mark before it."""
+    found = []
+    for piece in line.split(";"):
+        cleaned = _clean(piece)[0]
+        mark = _MARK.match(cleaned)
+        if mark:
+            found.append([int(mark[1]), mark[2].lower() == "met", cleaned[mark.end() :]])
+        elif found:
+            found[-1][2] += ";" + piece
+    return [Mark(n, met, _citations(rest), list(dict.fromkeys(_FIDS.findall(rest)))) for n, met, rest in found]
+
+
+def parse_review(text):
+    """Return Review(error, marks, findings) for the reply of one review, for any text."""
+    lines = [_clean(line) for line in text.split("\n")]
+    findings, known, errors, keyed = [], set(), set(), set()
+    for number, (line, lead) in enumerate(lines):
+        values = _values(line[lead.end() :]) if lead and lead[2] else None
+        if values:
+            keyed.add(number)
+            known.add(lead[2])
+            findings.append(_record(lead[2], *values))
+    if None in findings:
+        errors.add(ERRORS[0])
+    marks, last = [], None  # last: the unmet mark that wrapped finding ids on the next lines belong to
+    for number, (line, lead) in enumerate(lines):
+        if not line:
+            continue
+        ids = [] if number in keyed else _FIDS.findall(line)
+        wrapped = _wrapped(line) if last and number not in keyed else []
+        if wrapped:
+            last.findings.extend(fid for fid in wrapped if fid not in last.findings)
+        if lead and lead[2] and number not in keyed and lead[2] not in known:
+            errors.add(ERRORS[0])  # a finding written without its answers must not vanish
+        elif not lead and ids and any(key[3] == "chk" and not key[2] for key in _KEY.finditer(line)):
+            errors.add(ERRORS[0])  # a finding under a heading mark, in brackets, after a label, in a table row
+        elif not lead and ids and _TIGHT_CHK.search(line) and not set(ids) <= known:
+            errors.add(ERRORS[0])  # the same in a tight form, unless every id on the line has its finding line
+        if not wrapped:
+            new = [] if number in keyed else _marks(line)
+            marks += new
+            last = new[-1] if new and not new[-1].met else None
+    if not marks:
+        errors.add(ERRORS[1])
+    if not all(mark.citations for mark in marks):
+        errors.add(ERRORS[2])
+    if any(not mark.met and not (mark.findings and set(mark.findings) <= known) for mark in marks):
+        errors.add(ERRORS[3])
+    error = next((code for code in ERRORS if code in errors), None)
+    return Review(error, [], []) if error else Review(None, marks, findings)
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py
new file mode 100644
index 0000000000..ad9ec21cdb
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_reply.py
@@ -0,0 +1,227 @@
+"""The reply reader (`ftd/reply.py`): finding records and criterion marks from made-up reviewer replies."""
+
+import pytest
+from ftd import formats
+from ftd.reply import Mark, Review, parse_review, place
+
+
+def finding(fid, scope, file, line, anchor, answers, fix, text, **more):
+    amiss, false, harm, constraint = (answer == "y" for answer in answers)
+    record = {"format": "ftd-finding/1", "id": fid, "scope": scope, "file": file, "line": line, "anchor": anchor}
+    record["answers"] = {"amiss": amiss, "false": false, "harm": harm, "constraint": constraint}
+    return formats.validate("ftd-finding/1", {**record, **more, "fix": fix, "text": text})
+
+
+LINE_1 = 'F1.1 ac=T1.AC2 at=src/a.py:7 anchor="the count is saved" chk=y,n,n,n family=missing-save fix=save the count'
+TEXT_1 = "The count is never written."
+BRACKET = ' [covers="the count is saved"]'
+PLAIN = f"""T1.AC1 met src/a.py:3
+T1.AC2 unmet src/a.py:7-9 findings=F1.1
+T1.AC3 met T1.AC3@./artifacts/t1-green.md:2
+{LINE_1} covers="the count is saved": {TEXT_1}
+F1.2 ac=scope at=./src/b.py:4-6 anchor=src/b.py:4-6 chk=n,y,n,n family=stale fix=drop the line: The comment names a file that is gone."""
+MARKS = [
+    Mark(1, True, [("src/a.py", 3, 3)], []),
+    Mark(2, False, [("src/a.py", 7, 9)], ["F1.1"]),
+    Mark(3, True, [("artifacts/t1-green.md", 2, 2)], []),
+]
+ONE = finding("F1.1", "T1.AC2", "src/a.py", 7, "the count is saved", "ynnn", "save the count", TEXT_1, covers="the count is saved")
+TWO = finding("F1.2", "scope", "src/b.py", [4, 6], "src/b.py:4-6", "nynn", "drop the line", "The comment names a file that is gone.")
+DECORATED = f"""- **T1.AC1** met src/a.py:3
+* **T1.AC2:** unmet src/a.py:7-9 findings=F1.1
+1. `T1.AC3` met T1.AC3@./artifacts/t1-green.md:2
+- `F1.1 fix=save the count chk=Yes,NO,n,n family=missing-save at=src/a.py:7 ac=T1.AC2 covers="the count is saved" anchor="the count is saved": {TEXT_1}`
+2) **F1.2** **ac**=scope **at=**`./src/b.py:4-6` anchor=`src/b.py:4-6` chk=`n,y,n,n` family=stale fix=drop the line: The comment names a file that is gone."""
+MARK = "T1.AC1 met a.py:1\n"
+UNMET = "T1.AC1 unmet a.py:1 F1.1\n"
+SHORT = "F1.1 ac=AC1 at=a.py:1 chk=n,n,n,n fix=f: T"
+KNOWN = MARK + SHORT + "\n"  # a reply that holds the finding line F1.1
+
+
+def test_a_plain_reply_gives_its_marks_and_finding_records():
+    review = parse_review(PLAIN)
+    assert review == Review(None, MARKS, [ONE, TWO])
+    assert [list(record.items()) for record in review.findings] == [list(ONE.items()), list(TWO.items())]
+    assert "family" not in ONE and "family" not in review.findings[0] and "covers" not in review.findings[1]
+
+
+@pytest.mark.parametrize(
+    "line, expected",
+    [
+        (f"{LINE_1}{BRACKET}: {TEXT_1}", ONE),
+        (LINE_1.replace(" chk=", BRACKET + " chk=") + ": " + TEXT_1, ONE),
+        (f'{LINE_1} [covers="the rule: no new file"]: {TEXT_1}', {**ONE, "covers": "the rule: no new file"}),
+        (f'{LINE_1} [covers="x"].', {**ONE, "covers": "x", "text": ""}),
+        (f'{LINE_1} [covers="x"] more text', {**ONE, "covers": "x", "text": ""}),
+        (f"{LINE_1} [covers=x y]: T", {**ONE, "covers": "x y", "text": "T"}),
+        ("F1.1 ac=AC1 at=a.py:1 anchor=cfg[chk=0] chk=n,y,n,n fix=f: T", finding("F1.1", "AC1", "a.py", 1, "cfg[chk=0]", "nynn", "f", "T")),
+        (f"{LINE_1} covers=list[int]: T", {**ONE, "covers": "list[int]", "text": "T"}),
+    ],
+    ids=["then the text", "then a key", "a colon inside", "then a full stop", "then other text", "no quote marks", "a bracket in an anchor", "no bracket before the key"],
+)
+def test_a_covers_key_in_square_brackets_is_read(line, expected):
+    assert parse_review(UNMET + line).findings == [expected]
+
+
+def test_list_marks_bold_marks_code_marks_and_another_key_order_change_nothing():
+    assert parse_review(DECORATED) == parse_review(PLAIN) == Review(None, MARKS, [ONE, TWO])
+    last = 'F1.1 ac=AC1 at=a.py:1 chk=n,n,n,n fix=f anchor=`"the rule: no new file"`: T'
+    assert parse_review(MARK + last).findings == [finding("F1.1", "AC1", "a.py", 1, "the rule: no new file", "nnnn", "f", "T")]
+
+
+@pytest.mark.parametrize(
+    "chk",
+    ["chk=y,n,n,y", "chk=amiss=y,false=n,harm=n,constraint=y", "chk=amiss:y,false:n,harm:n,constraint:y", "chk=ynny", "`chk=y,n,n,y`", "`chk=`y,n,n,y", "**chk=**y,n,n,y"],
+)
+def test_the_four_answers_are_read_in_three_forms(chk):
+    assert parse_review(f"{MARK}F1.1 ac=AC1 at=a.py:1 {chk} fix=f: T").findings == [finding("F1.1", "AC1", "a.py", 1, None, "ynny", "f", "T")]
+
+
+@pytest.mark.parametrize(
+    "reply, code",
+    [
+        ("T1.AC1 met as described", "mark-no-citation"),
+        ("T1.AC1 unmet a.py:1", "unmet-no-finding"),
+        ("T1.AC1 unmet a.py:1 F1.9", "unmet-no-finding"),
+        (MARK + "F1.1 ac=AC1 at=a.py:1 fix=f: T", "finding-no-answers"),
+        (MARK + "F1.1 ac=AC1 chk=y,n,n fix=f: T", "finding-no-answers"),
+        (MARK + "F1.1 ac=AC1 chk=y,n,x,n fix=f: T", "finding-no-answers"),
+        (MARK + "F1.1 is a serious defect", "finding-no-answers"),
+        (KNOWN + "## F1.1 ac=AC1 chk=y,n,n,n fix=f: T", "finding-no-answers"),
+        (KNOWN + "[F1.1 ac=AC1 chk=y,n,n,n fix=f: T]", "finding-no-answers"),
+        (KNOWN + "Finding: F1.1 ac=AC1 chk=y,n,n,n fix=f: T", "finding-no-answers"),
+        (KNOWN + "| F1.1 | ac=AC1 chk=y,n,n,n | fix=f |", "finding-no-answers"),
+        (MARK + "|F1.1|chk=y,n,n,n|", "finding-no-answers"),
+        (MARK + "## F1.1 [chk=y,n,n,n]", "finding-no-answers"),
+        (MARK + "## F1.1 **chk**=y,n,n,y", "finding-no-answers"),
+        (KNOWN.replace("F1.1", "F1.2") + "## __F1.1__ chk=y,n,n,n", "finding-no-answers"),
+        (MARK + "T1.AC2: __unmet__ b.py:2", "unmet-no-finding"),
+        (SHORT, "no-mark"),
+        ("", "no-mark"),
+    ],
+)
+def test_an_unparseable_reply_gives_its_code_and_nothing_else(reply, code):
+    assert parse_review(reply) == Review(code, [], [])
+
+
+def test_the_keys_of_the_parent_session_and_lines_about_a_known_finding_are_ignored():
+    keyed = PLAIN.replace("F1.1 ac=", "F1.1 sev=blocking trigger=B1 ac=").replace('saved": ', 'saved" first=A1 origin=new: ')
+    assert keyed != PLAIN
+    remarks = "\nF1.1 resolved\nF1.1: open\nF1.1 stays the main point of this review.\nSummary: F1.1 (chk=y,n,n,n) blocks"
+    assert parse_review(keyed + remarks) == Review(None, MARKS, [ONE, TWO])
+    wrapped = parse_review(PLAIN.replace("findings=F1.1", "findings=F1.1\nF1.2"))
+    assert wrapped.error is None and wrapped.marks[1] == Mark(2, False, [("src/a.py", 7, 9)], ["F1.1", "F1.2"])
+
+
+@pytest.mark.parametrize(
+    "tail, expected",
+    [
+        ("\nF1.1, F1.2", ["F1.1", "F1.2"]),
+        ("\n\nF1.1", ["F1.1"]),
+        ("\nF1.1,\nF1.2", ["F1.1", "F1.2"]),
+        ("\nfindings=F1.1", ["F1.1"]),
+        ("\nFindings: F1.1 and F1.2", ["F1.1", "F1.2"]),
+        ("\n**F1.1**, `F1.2`", ["F1.1", "F1.2"]),
+        ("\n(F1.1, [F1.2] and F1.1).", ["F1.1", "F1.2"]),
+        ("\nF1.9, F1.1", "finding-no-answers"),
+        ("\nF1.1, F1.9", "unmet-no-finding"),
+    ],
+)
+def test_finding_ids_wrapped_under_an_unmet_mark_belong_to_it(tail, expected):
+    review = parse_review(f"T1.AC1 unmet a.py:1{tail}\n{SHORT}\n{SHORT.replace('F1.1', 'F1.2')}")
+    assert (review.marks[0].findings if review.marks else review.error) == expected
+
+
+@pytest.mark.parametrize(
+    "value, expected",
+    [
+        ("src/a.py:12", ("src/a.py", 12)),
+        ("./src/a.py:3-5", ("src/a.py", [3, 5])),
+        ("src/a.py:0", ("src/a.py", None)),
+        ("src/a.py:5-3", ("src/a.py", None)),
+        ("src/a.py:-3", ("src/a.py", None)),
+        ("src/a.py", ("src/a.py", None)),
+        ("a.py:12,14", ("a.py", None)),
+        (" :5", (None, 5)),
+        ("", (None, None)),
+    ],
+)
+def test_a_place_is_a_file_and_a_line_and_nothing_is_guessed(value, expected):
+    assert place(value) == expected
+
+
+def test_marks_on_one_line_and_the_forms_of_a_citation():
+    three = parse_review("T1.AC1 met a.py:1; T1.AC2 met b.py:2; T1.AC3 met c.py:3-4").marks
+    assert three == [Mark(1, True, [("a.py", 1, 1)], []), Mark(2, True, [("b.py", 2, 2)], []), Mark(3, True, [("c.py", 3, 4)], [])]
+    assert parse_review("T2.AC3 met T2.AC3@./artifacts/x.md:54").marks == [Mark(3, True, [("artifacts/x.md", 54, 54)], [])]
+    assert parse_review(f"**AC2**: unmet src/a.py:4 findings=F1.1\n{SHORT}").marks == [Mark(2, False, [("src/a.py", 4, 4)], ["F1.1"])]
+
+
+@pytest.mark.parametrize(
+    "line, expected",
+    [
+        ("T9.AC2: met (indirect evidence; .gitignore:13-14)", [Mark(2, True, [(".gitignore", 13, 14)], [])]),
+        ("AC1 unmet a.py:1; see F1.1", [Mark(1, False, [("a.py", 1, 1)], ["F1.1"])]),
+        *[
+            (f"AC1{sep}met a.py:1; AC2{sep}unmet b.py:2 F1.1", [Mark(1, True, [("a.py", 1, 1)], []), Mark(2, False, [("b.py", 2, 2)], ["F1.1"])])
+            for sep in (": ", "=", " - ", " ")
+        ],
+    ],
+)
+def test_a_piece_after_a_semicolon_belongs_to_the_mark_before_it_unless_it_starts_a_mark(line, expected):
+    assert parse_review(f"{line}\n{SHORT}") == Review(None, expected, [finding("F1.1", "AC1", "a.py", 1, None, "nnnn", "f", "T")])
+
+
+@pytest.mark.parametrize(
+    "line, expected",
+    [
+        ("**AC2:** unmet a.py:4 F1.1", Mark(2, False, [("a.py", 4, 4)], ["F1.1"])),
+        ("AC2: **met** a.py:4", Mark(2, True, [("a.py", 4, 4)], [])),
+        ("**T3.AC6 met.** a.py:1", Mark(6, True, [("a.py", 1, 1)], [])),
+        ("AC2 met **src/a.py:4**", Mark(2, True, [("src/a.py", 4, 4)], [])),
+        ("AC2: __met__ a.py:4", Mark(2, True, [("a.py", 4, 4)], [])),
+        ("__AC2__ - __unmet__ a.py:4 __F1.1__", Mark(2, False, [("a.py", 4, 4)], ["F1.1"])),
+    ],
+)
+def test_bold_marks_around_a_criterion_mark_are_accepted(line, expected):
+    assert parse_review(f"{line}\n{SHORT}").marks == [expected]
+
+
+def test_mark_forms_that_are_not_read_give_no_mark():
+    unread = ["AC2 (met) a.py:1", "AC2 partly met a.py:1", "AC2 and AC3 met a.py:1", "AC2 \u2014 met a.py:1", "| AC2 | met | a.py:1 |"]
+    assert parse_review("\n".join(unread)) == Review("no-mark", [], [])
+
+
+@pytest.mark.parametrize(
+    "keys, changed",
+    [
+        ("fix=use a: b now: T", {"fix": "use a", "text": "b now: T"}),
+        ('anchor="set fix=x: then stop" fix=f: T', {"anchor": "set fix=x: then stop"}),
+        ('anchor="he said "no": then left" fix=f: T', {"anchor": 'he said "no'}),
+        ('fix=f [covers="a "b"] c"]: T', {"covers": 'a "b'}),
+    ],
+    ids=["an unquoted last value is cut at a colon and a space", "a quoted value keeps a key look-alike and a colon", "a quote before a colon ends a quoted value", "a quote before a bracket ends a bracketed value"],
+)
+def test_the_stated_limits_of_the_reader(keys, changed):
+    expected = {**finding("F1.1", "AC1", "a.py", 1, None, "nnnn", "f", "T"), **changed}
+    assert parse_review(f"{MARK}F1.1 ac=AC1 at=a.py:1 chk=n,n,n,n {keys}").findings == [formats.validate("ftd-finding/1", expected)]
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "",
+        "\x00\x01\x1b\x7f\ufffd\ufffd \x0c\x85 F1.1 \ufffd=\x00",
+        "x" * 1_000_000,
+        "AC1 met " + '" ' * 500_000,
+        "AC1:" + "*" * 1_000_000,
+        f"AC{'1' * 5000} met a.py:{'2' * 5000}\nF1.{'3' * 5000} ac=AC1 at=a.py:{'4' * 5000} chk=n,n,n,n fix=f: T",
+    ],
+    ids=["empty", "control characters", "a long line", "a long line of quote marks", "a long run of bold marks", "numbers of 5,000 digits"],
+)
+def test_the_reader_returns_for_every_text(text):
+    assert isinstance(parse_review(text), Review)
+
+
+def test_a_place_of_white_space_gives_a_record_without_a_file():
+    assert parse_review(f'{MARK}F1.1 ac=AC1 at=" :5" chk=n,n,n,n fix=f: T').findings == [finding("F1.1", "AC1", None, 5, None, "nnnn", "f", "T")]
