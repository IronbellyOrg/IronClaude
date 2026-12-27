"""The reader of a find reply (`parse_find` of `ftd/reply.py`), arm B's first step."""

import pytest
from ftd.reply import ERRORS, Review, parse_find, parse_review

ONE = "F1.1 ac=T1.AC1 at=a.py:3 anchor=a.py:3 chk=y,n,n,n safety=n family=f fix=save the count: The count is lost."
CLEAN = "F1.2 ac=scope at=b.py:2 anchor=b.py:2 chk=n,n,n,n safety=y family=g fix=none: Perhaps a secret is logged."
REFUSED = Review(ERRORS[0], [], [])


def test_a_reply_in_the_prompt_form_gives_records_with_raw_and_tag():
    review = parse_find(f"```\n{ONE}\n\n{CLEAN}\n```\n")
    assert review.error is None and review.marks == []
    first, second = review.findings
    assert (first["id"], first["safety_tag"], first["raw"], first["format"]) == ("F1.1", False, ONE, "ftd-finding/1")
    assert (second["id"], second["safety_tag"], second["raw"]) == ("F1.2", True, CLEAN)
    assert second["answers"] == dict.fromkeys(("amiss", "false", "harm", "constraint"), False)
    assert (first["file"], first["line"], first["fix"], first["text"]) == ("a.py", 3, "save the count", "The count is lost.")


@pytest.mark.parametrize("reply", ["NO FINDINGS", "\nNO FINDINGS\n\n", "```\nNO FINDINGS\n```"])
def test_no_findings_alone_is_a_clean_reply(reply):
    assert parse_find(reply) == Review(None, [], [])


@pytest.mark.parametrize(
    "reply",
    [
        "",
        "\n\n",
        f"AC1: the query takes user input unfiltered\n{ONE}",
        f"## Findings\n{ONE}",
        f"-  {ONE}",
        f"AC2: F1.1 at=a.py:3 chk=n,n,n: x\n{CLEAN}",
        "ac=T1.AC1 at=a.py:3 chk=y,n,n,n: no id",
        "F1.1 the count is lost",
        "F1.1 at=a.py:3 chk=y,n,n: three answers",
        f"{ONE}\n  and again chk=y,n,n,n",
        f"{ONE}\nAC2: F1.2 at=b.py:2: leaks customer data",
        f"{ONE}\n**AC2** F1.2 leaks customer data",
        f"{ONE}\n{ONE}",
        f"{ONE}\nF1.2 the count is lost",
        f"{ONE}\nNO FINDINGS",
        f"NO FINDINGS\n{ONE}",
        "NO FINDINGS\nThe change is fine.",
    ],
    ids=[
        "empty", "blank", "prose before the first finding", "heading", "two spaces after the list mark",
        "criterion id first", "no readable id", "id without keys", "three answers", "continuation with four answers",
        "continuation with criterion and finding id", "the same in bold", "repeated id", "later id without a record",
        "no findings after a finding", "no findings before a finding", "no findings with prose",
    ],
)
def test_a_reply_that_cannot_be_read_whole_is_refused(reply):
    assert parse_find(reply) == REFUSED


@pytest.mark.parametrize(
    "line",
    [
        "F1.1 careless note ac=scope at=a.py:3 anchor=a.py:3 chk=n,n,n,n safety=n family=f fix=f: T",
        "F1.1 ac=scope at=a.py:3 anchor=a.py:3 chk=n,n,n,n safety=n family=f fix=add it trigger=leaks the token: T",
    ],
    ids=["words before the first key", "a trigger inside an unquoted fix"],
)
def test_words_of_a_finding_line_stay_in_raw(line):
    (record,) = parse_find(line).findings
    assert record["raw"] == line


def test_a_continuation_line_joins_raw_and_text():
    (record,) = parse_find(f"{ONE}\n\n  and the log is emptied.").findings
    assert record["raw"] == f"{ONE}\n  and the log is emptied."
    assert record["text"] == "The count is lost. and the log is emptied."


@pytest.mark.parametrize(
    "line",
    [
        ONE.replace("safety=n", "safety=y").replace("fix=save the count", "fix=set safety=n there"),
        ONE.replace(" safety=n", "").replace("fix=save the count", "fix=set safety=n there"),
        ONE.replace(" safety=n", "").replace("fix=save the count", 'fix="set safety=n there"'),
        ONE.replace(" safety=n", "").replace("fix=save", "safety=n fix=save").replace("safety=n fix", "family=x safety=n fix"),
        ONE.replace("safety=n", "safety=maybe"),
        ONE.replace(" safety=n", ""),
        ONE + "\nsafety=n",
    ],
    ids=["two tags", "only inside the fix", "only inside a quoted fix", "not directly after chk", "unreadable value", "no tag", "a second in a continuation"],
)
def test_a_doubtful_safety_tag_is_left_out(line):
    (record,) = parse_find(line).findings
    assert "safety_tag" not in record


def test_the_review_reader_does_not_know_the_safety_key():
    assert parse_review("T1.AC1 met a.py:1\nF1.1 at=a.py:1 chk=n,n,n,n safety=y fix=f: T").error == ERRORS[0]


def test_a_line_that_starts_with_a_fence_and_carries_text_is_never_dropped():
    (record,) = parse_find(f"{ONE}\n```DROP TABLE``` runs on user data").findings
    assert "DROP TABLE" in record["raw"] and "DROP TABLE" in record["text"]
    (wrapped,) = parse_find(f"```{CLEAN}```").findings
    assert wrapped["id"] == "F1.2" and wrapped["raw"] == f"```{CLEAN}```"
    assert parse_find(f"```{CLEAN}```\nNO FINDINGS") == REFUSED
