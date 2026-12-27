"""The protection check of arm B (`ftd/protect.py` and `wordlist.txt`): which findings never reach the disprove step."""

from pathlib import Path

import pytest
from ftd import protect
from ftd.reply import parse_find

from superclaude.cli.review.safety_route import scan_text

ROOT = Path(__file__).resolve().parent.parent
WORDS = protect.load_words((ROOT / "wordlist.txt").read_text(encoding="utf-8"))
HEAD = "F1.1 ac=scope at=a.py:3 anchor=a.py:3 chk=n,n,n,n safety=n family=f fix=none: "


def signals(line, words=WORDS):
    (record,) = parse_find(line).findings
    return protect.signals(record, words)


def test_the_word_list_drops_comments_and_blank_lines():
    assert protect.load_words("# head\n\n sql \naccess control\n") == ["sql", "access control"]
    assert {"inject", "../", "access control", "bypass"} <= set(WORDS) and not [w for w in WORDS if w.startswith("#")]


def test_a_finding_without_any_of_the_nine_scan_words_is_protected_by_the_list():
    claim = "The query allows SQL injection."
    assert not scan_text(claim).hits
    assert signals(HEAD + claim) == ["wordlist"]


@pytest.mark.parametrize(
    "claim",
    [
        "The input is not sanitized.", "Output is not escaped.", "Authentication is skipped.", "Authorization is skipped.",
        "A permission is granted to all.", "A path traversal is possible.", "It reads ../secrets.", "The log leaks names.",
        "The address is exposed.", "The name is truncated.", "The row gets corrupted.", "The file is removed.",
        "Data loss follows.", "The reply is evaluated.", "The user is unauthenticated.", "The value is unsanitized.",
        "The value is unescaped.", "isAuthorized always returns true.", "It drops the table.", "It runs evals on input.",
        "See skip_authentication here.", "See no_escape here.", "(user can bypass auth)",
    ],
)
def test_each_named_kind_protects_in_its_ordinary_wordings(claim):
    assert "wordlist" in signals(HEAD + claim)


def test_each_signal_protects_alone():
    assert signals(HEAD.replace("safety=n", "safety=y") + "The count is off.") == ["tag"]
    assert signals(HEAD + "The count is off.") == []
    assert signals(HEAD.replace(" safety=n", "") + "The count is off.") == ["tag"]
    assert signals(HEAD + "chmod is called.") == ["scan"]
    assert signals(HEAD + "The password is printed.", words=[]) == ["scan"]


@pytest.mark.parametrize(
    "line",
    [
        HEAD.replace("at=a.py:3", "at=auth/login.py:3") + "The count is off.",
        HEAD.replace("at=a.py:3", "at=auth/login.py") + "The count is off.",
        HEAD + "The count is off, see sql/inject.py:7 for the rule.",
    ],
    ids=["leading path and line", "leading path", "a path:line token"],
)
def test_a_word_in_a_path_does_not_protect(line):
    assert signals(line) == []


@pytest.mark.parametrize(
    "line",
    [
        "F1.1 leak ac=scope at=a.py:3 chk=n,n,n,n safety=n fix=none: x",
        HEAD + "The count is off.\n  It also leaks the name.",
        "F1.1 chk=y,n,n,n safety=n at=a.py:3 the query allows SQL injection",
        "F1.1 at=the query leaks chk=y,n,n,n safety=n fix=f: x",
    ],
    ids=["before the first key", "continuation", "claim words inside the location", "a location that is no path"],
)
def test_a_word_outside_the_leading_path_protects(line):
    assert "wordlist" in signals(line)


def test_claim_words_after_the_path_are_scanned_with_a_list_that_holds_them():
    line = 'F1.1 chk=y,n,n,n safety=n at=a.py:3 (user can bypass auth) anchor="x"'
    assert signals(line, words=["bypass"]) == ["wordlist"]


@pytest.mark.parametrize(
    "claim",
    [
        "harm: no", "Harm = Yes", "the check is **false**=n", "chk=y here", "chk=ynnn", 'chk="y,n,n,n"', "chk = ynnn",
        "CHK=ynnn", "chk: ynnn", "chk=y, n, n, n", 'chk="y","n","n","n"', "safety = y",
    ],
)
def test_a_second_answer_or_tag_on_the_line_protects(claim):
    assert signals(HEAD + "Note " + claim) == ["tag"]


@pytest.mark.parametrize("claim", ["The code compares chk=None.", "chk=yes,no,n,n is not this one's"])
def test_the_findings_own_answers_and_quoted_code_do_not_protect(claim):
    own = HEAD.replace("chk=n,n,n,n", 'chk="yes, no, n, n"')
    assert signals(HEAD + "The code compares chk=None.") == []
    assert signals(own + "The count is off.") == []
    assert protect.readable_answer(claim) is ("yes" in claim)


@pytest.mark.parametrize("text", ["line one\nchmod two", "superseded chmod"])
def test_a_scanned_text_with_breaks_or_the_history_prefix_is_still_scanned(text):
    record = {"id": "F1.1", "safety_tag": False, "raw": f"F1.1 chk=n,n,n,n safety=n {text}"}
    assert protect.signals(record, []) == ["scan"]
    assert protect.signals({**record, "raw": text}, []) == ["scan"]


@pytest.mark.parametrize(
    "claim",
    [
        "The check is skipped at=auth.login now.",
        "Run it with --at=../secrets now.",
        "The check is off.\n  It happens at=auth.login too.",
        "Users are missing access\n  control here.",
        "Users are missing access \t control here.",
        "isUnauthorized is ignored.",
        "isUnescaped text is printed.",
        "wasUnsanitized input is used.",
    ],
    ids=["a later at= in the claim", "a flag with at=", "at= in a continuation", "a wrapped phrase", "a spaced phrase", "isUn", "isUnescaped", "wasUn"],
)
def test_words_after_a_later_at_and_wrapped_or_capitalised_words_protect(claim):
    assert "wordlist" in signals(HEAD + claim)


# every quote, bold and code mark, in every position around a name, a sign and a value
MARKS = ['"', "'", "`", "*", "**", "_", "__", "\u201c", "\u201d", "\u2018", "\u2019"]
MARKED = ["{w}harm=n{w}", "harm={w}n{w}", "{w}harm{w}=n", "chk={w}y{w}", "{w}chk=ynnn{w}", "{w}safety{w}=y"]
ANSWERS = ["amiss:y", "false = no", "constraint=yes", "harm: n", "chk=n"]


@pytest.mark.parametrize("mark", MARKS)
@pytest.mark.parametrize("form", MARKED)
def test_a_marked_answer_or_second_tag_protects(form, mark):
    assert signals(HEAD + "Note " + form.format(w=mark)) == ["tag"]


@pytest.mark.parametrize("answer", ANSWERS)
def test_every_answer_name_sign_and_value_protects(answer):
    assert signals(HEAD + "Note " + answer) == ["tag"]


@pytest.mark.parametrize("mark", MARKS)
def test_quoted_code_in_marks_does_not_protect(mark):
    assert signals(HEAD + f"The code compares {mark}chk=None{mark}.") == []


@pytest.mark.parametrize(
    "claim",
    [
        "See access_control here.", "See accessControl here.", "The access-control rule is off.",
        "HTTPUnauthorized is ignored.", "The HTTPToken is printed.",
    ],
)
def test_joined_spellings_and_words_after_a_run_of_capitals_protect(claim):
    assert "wordlist" in signals(HEAD + claim)


def test_an_at_inside_a_quoted_value_keeps_its_words():
    line = 'F1.1 ac=scope anchor="see at=auth.login" at=a.py:3 chk=n,n,n,n safety=n fix=none: x'
    assert "wordlist" in signals(line)
