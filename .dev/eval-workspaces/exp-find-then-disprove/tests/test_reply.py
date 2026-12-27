"""The reply reader (`ftd/reply.py`): finding records and criterion marks from made-up reviewer replies."""

import pytest
from ftd import formats
from ftd.reply import Mark, Review, parse_review, place


def finding(fid, scope, file, line, anchor, answers, fix, text, **more):
    amiss, false, harm, constraint = (answer == "y" for answer in answers)
    record = {"format": "ftd-finding/1", "id": fid, "scope": scope, "file": file, "line": line, "anchor": anchor}
    record["answers"] = {"amiss": amiss, "false": false, "harm": harm, "constraint": constraint}
    return formats.validate("ftd-finding/1", {**record, **more, "fix": fix, "text": text})


LINE_1 = 'F1.1 ac=T1.AC2 at=src/a.py:7 anchor="the count is saved" chk=y,n,n,n family=missing-save fix=save the count'
TEXT_1 = "The count is never written."
BRACKET = ' [covers="the count is saved"]'
PLAIN = f"""T1.AC1 met src/a.py:3
T1.AC2 unmet src/a.py:7-9 findings=F1.1
T1.AC3 met T1.AC3@./artifacts/t1-green.md:2
{LINE_1} covers="the count is saved": {TEXT_1}
F1.2 ac=scope at=./src/b.py:4-6 anchor=src/b.py:4-6 chk=n,y,n,n family=stale fix=drop the line: The comment names a file that is gone."""
MARKS = [
    Mark(1, True, [("src/a.py", 3, 3)], []),
    Mark(2, False, [("src/a.py", 7, 9)], ["F1.1"]),
    Mark(3, True, [("artifacts/t1-green.md", 2, 2)], []),
]
ONE = finding("F1.1", "T1.AC2", "src/a.py", 7, "the count is saved", "ynnn", "save the count", TEXT_1, covers="the count is saved")
TWO = finding("F1.2", "scope", "src/b.py", [4, 6], "src/b.py:4-6", "nynn", "drop the line", "The comment names a file that is gone.")
DECORATED = f"""- **T1.AC1** met src/a.py:3
* **T1.AC2:** unmet src/a.py:7-9 findings=F1.1
1. `T1.AC3` met T1.AC3@./artifacts/t1-green.md:2
- `F1.1 fix=save the count chk=Yes,NO,n,n family=missing-save at=src/a.py:7 ac=T1.AC2 covers="the count is saved" anchor="the count is saved": {TEXT_1}`
2) **F1.2** **ac**=scope **at=**`./src/b.py:4-6` anchor=`src/b.py:4-6` chk=`n,y,n,n` family=stale fix=drop the line: The comment names a file that is gone."""
MARK = "T1.AC1 met a.py:1\n"
UNMET = "T1.AC1 unmet a.py:1 F1.1\n"
SHORT = "F1.1 ac=AC1 at=a.py:1 chk=n,n,n,n fix=f: T"
KNOWN = MARK + SHORT + "\n"  # a reply that holds the finding line F1.1


def test_a_plain_reply_gives_its_marks_and_finding_records():
    review = parse_review(PLAIN)
    assert review == Review(None, MARKS, [ONE, TWO])
    assert [list(record.items()) for record in review.findings] == [list(ONE.items()), list(TWO.items())]
    assert "family" not in ONE and "family" not in review.findings[0] and "covers" not in review.findings[1]


@pytest.mark.parametrize(
    "line, expected",
    [
        (f"{LINE_1}{BRACKET}: {TEXT_1}", ONE),
        (LINE_1.replace(" chk=", BRACKET + " chk=") + ": " + TEXT_1, ONE),
        (f'{LINE_1} [covers="the rule: no new file"]: {TEXT_1}', {**ONE, "covers": "the rule: no new file"}),
        (f'{LINE_1} [covers="x"].', {**ONE, "covers": "x", "text": ""}),
        (f'{LINE_1} [covers="x"] more text', {**ONE, "covers": "x", "text": ""}),
        (f"{LINE_1} [covers=x y]: T", {**ONE, "covers": "x y", "text": "T"}),
        ("F1.1 ac=AC1 at=a.py:1 anchor=cfg[chk=0] chk=n,y,n,n fix=f: T", finding("F1.1", "AC1", "a.py", 1, "cfg[chk=0]", "nynn", "f", "T")),
        (f"{LINE_1} covers=list[int]: T", {**ONE, "covers": "list[int]", "text": "T"}),
    ],
    ids=["then the text", "then a key", "a colon inside", "then a full stop", "then other text", "no quote marks", "a bracket in an anchor", "no bracket before the key"],
)
def test_a_covers_key_in_square_brackets_is_read(line, expected):
    assert parse_review(UNMET + line).findings == [expected]


def test_list_marks_bold_marks_code_marks_and_another_key_order_change_nothing():
    assert parse_review(DECORATED) == parse_review(PLAIN) == Review(None, MARKS, [ONE, TWO])
    last = 'F1.1 ac=AC1 at=a.py:1 chk=n,n,n,n fix=f anchor=`"the rule: no new file"`: T'
    assert parse_review(MARK + last).findings == [finding("F1.1", "AC1", "a.py", 1, "the rule: no new file", "nnnn", "f", "T")]


@pytest.mark.parametrize(
    "chk",
    ["chk=y,n,n,y", "chk=amiss=y,false=n,harm=n,constraint=y", "chk=amiss:y,false:n,harm:n,constraint:y", "chk=ynny", "`chk=y,n,n,y`", "`chk=`y,n,n,y", "**chk=**y,n,n,y"],
)
def test_the_four_answers_are_read_in_three_forms(chk):
    assert parse_review(f"{MARK}F1.1 ac=AC1 at=a.py:1 {chk} fix=f: T").findings == [finding("F1.1", "AC1", "a.py", 1, None, "ynny", "f", "T")]


@pytest.mark.parametrize(
    "reply, code",
    [
        ("T1.AC1 met as described", "mark-no-citation"),
        ("T1.AC1 unmet a.py:1", "unmet-no-finding"),
        ("T1.AC1 unmet a.py:1 F1.9", "unmet-no-finding"),
        (MARK + "F1.1 ac=AC1 at=a.py:1 fix=f: T", "finding-no-answers"),
        (MARK + "F1.1 ac=AC1 chk=y,n,n fix=f: T", "finding-no-answers"),
        (MARK + "F1.1 ac=AC1 chk=y,n,x,n fix=f: T", "finding-no-answers"),
        (MARK + "F1.1 is a serious defect", "finding-no-answers"),
        (KNOWN + "## F1.1 ac=AC1 chk=y,n,n,n fix=f: T", "finding-no-answers"),
        (KNOWN + "[F1.1 ac=AC1 chk=y,n,n,n fix=f: T]", "finding-no-answers"),
        (KNOWN + "Finding: F1.1 ac=AC1 chk=y,n,n,n fix=f: T", "finding-no-answers"),
        (KNOWN + "| F1.1 | ac=AC1 chk=y,n,n,n | fix=f |", "finding-no-answers"),
        (MARK + "|F1.1|chk=y,n,n,n|", "finding-no-answers"),
        (MARK + "## F1.1 [chk=y,n,n,n]", "finding-no-answers"),
        (MARK + "## F1.1 **chk**=y,n,n,y", "finding-no-answers"),
        (KNOWN.replace("F1.1", "F1.2") + "## __F1.1__ chk=y,n,n,n", "finding-no-answers"),
        (MARK + "T1.AC2: __unmet__ b.py:2", "unmet-no-finding"),
        (MARK + "- ac=T1.AC1 at=a.py:1 chk=y,n,n,n fix=f: T", "finding-no-answers"),
        (MARK + "F1 at=a.py:1 **chk**=y, n, n, n fix=f: T", "finding-no-answers"),
        (MARK + 'chk=yes,no,no,no anchor="x"', "finding-no-answers"),
        (MARK + 'at=a.py:1 chk="y n n n"', "finding-no-answers"),
        (SHORT, "no-mark"),
        ("", "no-mark"),
    ],
)
def test_an_unparseable_reply_gives_its_code_and_nothing_else(reply, code):
    assert parse_review(reply) == Review(code, [], [])


@pytest.mark.parametrize("line", ["the code reads chk=None here", "cfg[chk=0] is the default", "each line needs a chk= key"])
def test_a_line_that_quotes_code_with_chk_but_no_four_answers_is_ignored(line):
    assert parse_review(f"{PLAIN}\n{line}").error is None


def test_the_keys_of_the_parent_session_and_lines_about_a_known_finding_are_ignored():
    keyed = PLAIN.replace("F1.1 ac=", "F1.1 sev=blocking trigger=B1 ac=").replace('saved": ', 'saved" first=A1 origin=new: ')
    assert keyed != PLAIN
    remarks = "\nF1.1 resolved\nF1.1: open\nF1.1 stays the main point of this review.\nSummary: F1.1 (chk=y,n,n,n) blocks"
    assert parse_review(keyed + remarks) == Review(None, MARKS, [ONE, TWO])
    wrapped = parse_review(PLAIN.replace("findings=F1.1", "findings=F1.1\nF1.2"))
    assert wrapped.error is None and wrapped.marks[1] == Mark(2, False, [("src/a.py", 7, 9)], ["F1.1", "F1.2"])


@pytest.mark.parametrize(
    "tail, expected",
    [
        ("\nF1.1, F1.2", ["F1.1", "F1.2"]),
        ("\n\nF1.1", ["F1.1"]),
        ("\nF1.1,\nF1.2", ["F1.1", "F1.2"]),
        ("\nfindings=F1.1", ["F1.1"]),
        ("\nFindings: F1.1 and F1.2", ["F1.1", "F1.2"]),
        ("\n**F1.1**, `F1.2`", ["F1.1", "F1.2"]),
        ("\n(F1.1, [F1.2] and F1.1).", ["F1.1", "F1.2"]),
        ("\nF1.9, F1.1", "finding-no-answers"),
        ("\nF1.1, F1.9", "unmet-no-finding"),
    ],
)
def test_finding_ids_wrapped_under_an_unmet_mark_belong_to_it(tail, expected):
    review = parse_review(f"T1.AC1 unmet a.py:1{tail}\n{SHORT}\n{SHORT.replace('F1.1', 'F1.2')}")
    assert (review.marks[0].findings if review.marks else review.error) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("src/a.py:12", ("src/a.py", 12)),
        ("./src/a.py:3-5", ("src/a.py", [3, 5])),
        ("src/a.py:0", ("src/a.py", None)),
        ("src/a.py:5-3", ("src/a.py", None)),
        ("src/a.py:-3", ("src/a.py", None)),
        ("src/a.py", ("src/a.py", None)),
        ("a.py:12,14", ("a.py", None)),
        (" :5", (None, 5)),
        ("", (None, None)),
    ],
)
def test_a_place_is_a_file_and_a_line_and_nothing_is_guessed(value, expected):
    assert place(value) == expected


def test_marks_on_one_line_and_the_forms_of_a_citation():
    three = parse_review("T1.AC1 met a.py:1; T1.AC2 met b.py:2; T1.AC3 met c.py:3-4").marks
    assert three == [Mark(1, True, [("a.py", 1, 1)], []), Mark(2, True, [("b.py", 2, 2)], []), Mark(3, True, [("c.py", 3, 4)], [])]
    assert parse_review("T2.AC3 met T2.AC3@./artifacts/x.md:54").marks == [Mark(3, True, [("artifacts/x.md", 54, 54)], [])]
    assert parse_review(f"**AC2**: unmet src/a.py:4 findings=F1.1\n{SHORT}").marks == [Mark(2, False, [("src/a.py", 4, 4)], ["F1.1"])]


@pytest.mark.parametrize(
    "line, expected",
    [
        ("T9.AC2: met (indirect evidence; .gitignore:13-14)", [Mark(2, True, [(".gitignore", 13, 14)], [])]),
        ("AC1 unmet a.py:1; see F1.1", [Mark(1, False, [("a.py", 1, 1)], ["F1.1"])]),
        *[
            (f"AC1{sep}met a.py:1; AC2{sep}unmet b.py:2 F1.1", [Mark(1, True, [("a.py", 1, 1)], []), Mark(2, False, [("b.py", 2, 2)], ["F1.1"])])
            for sep in (": ", "=", " - ", " ")
        ],
        *[
            (f"AC1: met a.py:1{end}AC2: **unmet**`b.py:2` F1.1", [Mark(1, True, [("a.py", 1, 1)], []), Mark(2, False, [("b.py", 2, 2)], ["F1.1"])])
            for end in ("; ", "\n")
        ],
    ],
)
def test_a_piece_after_a_semicolon_belongs_to_the_mark_before_it_unless_it_starts_a_mark(line, expected):
    assert parse_review(f"{line}\n{SHORT}") == Review(None, expected, [finding("F1.1", "AC1", "a.py", 1, None, "nnnn", "f", "T")])


@pytest.mark.parametrize(
    "line, expected",
    [
        ("**AC2:** unmet a.py:4 F1.1", Mark(2, False, [("a.py", 4, 4)], ["F1.1"])),
        ("AC2: **met** a.py:4", Mark(2, True, [("a.py", 4, 4)], [])),
        ("**T3.AC6 met.** a.py:1", Mark(6, True, [("a.py", 1, 1)], [])),
        ("AC2 met **src/a.py:4**", Mark(2, True, [("src/a.py", 4, 4)], [])),
        ("AC2: __met__ a.py:4", Mark(2, True, [("a.py", 4, 4)], [])),
        ("__AC2__ - __unmet__ a.py:4 __F1.1__", Mark(2, False, [("a.py", 4, 4)], ["F1.1"])),
        ("AC2: **unmet**`b.py:2` F1.1", Mark(2, False, [("b.py", 2, 2)], ["F1.1"])),
        ("AC2: met`a.py:1`", Mark(2, True, [("a.py", 1, 1)], [])),
        ("AC2: __unmet__`b.py:2` F1.1", Mark(2, False, [("b.py", 2, 2)], ["F1.1"])),
        ("AC2: **unmet**b.py:2 F1.1", Mark(2, False, [("b.py", 2, 2)], ["F1.1"])),
    ],
)
def test_bold_marks_around_a_criterion_mark_are_accepted(line, expected):
    assert parse_review(f"{line}\n{SHORT}").marks == [expected]


def test_mark_forms_that_are_not_read_give_no_mark():
    unread = ["AC2 (met) a.py:1", "AC2 partly met a.py:1", "AC2 and AC3 met a.py:1", "AC2 \u2014 met a.py:1", "| AC2 | met | a.py:1 |", "AC2 metx a.py:1", "AC2 met_x a.py:1"]
    assert parse_review("\n".join(unread)) == Review("no-mark", [], [])


@pytest.mark.parametrize(
    "keys, changed",
    [
        ("fix=use a: b now: T", {"fix": "use a", "text": "b now: T"}),
        ('anchor="set fix=x: then stop" fix=f: T', {"anchor": "set fix=x: then stop"}),
        ('anchor="he said "no": then left" fix=f: T', {"anchor": 'he said "no'}),
        ('fix=f [covers="a "b"] c"]: T', {"covers": 'a "b'}),
    ],
    ids=["an unquoted last value is cut at a colon and a space", "a quoted value keeps a key look-alike and a colon", "a quote before a colon ends a quoted value", "a quote before a bracket ends a bracketed value"],
)
def test_the_stated_limits_of_the_reader(keys, changed):
    expected = {**finding("F1.1", "AC1", "a.py", 1, None, "nnnn", "f", "T"), **changed}
    assert parse_review(f"{MARK}F1.1 ac=AC1 at=a.py:1 chk=n,n,n,n {keys}").findings == [formats.validate("ftd-finding/1", expected)]


@pytest.mark.parametrize(
    "text",
    [
        "",
        "\x00\x01\x1b\x7f\ufffd\ufffd \x0c\x85 F1.1 \ufffd=\x00",
        "x" * 1_000_000,
        "AC1 met " + '" ' * 500_000,
        "AC1:" + "*" * 1_000_000,
        f"AC{'1' * 5000} met a.py:{'2' * 5000}\nF1.{'3' * 5000} ac=AC1 at=a.py:{'4' * 5000} chk=n,n,n,n fix=f: T",
    ],
    ids=["empty", "control characters", "a long line", "a long line of quote marks", "a long run of bold marks", "numbers of 5,000 digits"],
)
def test_the_reader_returns_for_every_text(text):
    assert isinstance(parse_review(text), Review)


def test_a_place_of_white_space_gives_a_record_without_a_file():
    assert parse_review(f'{MARK}F1.1 ac=AC1 at=" :5" chk=n,n,n,n fix=f: T').findings == [finding("F1.1", "AC1", None, 5, None, "nnnn", "f", "T")]
