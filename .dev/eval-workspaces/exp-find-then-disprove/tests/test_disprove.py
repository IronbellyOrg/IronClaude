"""The rulings of the disprove step and the outcomes of arm B (`parse_disprove` of `ftd/reply.py`, `ftd/disprove.py`)."""

import pytest
from ftd import disprove, formats, numbered_diff
from ftd.reply import ERRORS, parse_disprove

DIFF = """diff --git a/a.py b/a.py
--- a/a.py
+++ b/a.py
@@ -1,3 +1,3 @@
 keep = 1
-removed_check = True
+two == keep or 2
 say = "no" + x
@@ -20,1 +20,2 @@
 far = 2
+unsent_line = 3
"""
CRITERIA = "AC1: the count is saved"
TASK = "Count things.\n\nAcceptance criteria:\n- the count is saved\n"
FILES = numbered_diff.render(DIFF)[1]


def finding(fid="F1.1", file="a.py", line=2, safety=False, anchor=None, answers="nnnn", text="The count is off."):
    record = {"format": "ftd-finding/1", "id": fid, "scope": "scope", "file": file, "line": line, "anchor": anchor}
    record["answers"] = dict(zip(("amiss", "false", "harm", "constraint"), (answer == "y" for answer in answers)))
    record.update(fix=None, text=text, safety_tag=safety, raw=f"{fid} chk=n,n,n,n safety={'y' if safety else 'n'} {text}")
    return formats.validate("ftd-finding/1", record)


def ruled(reply, findings=None):
    findings = findings or [finding(line=2)]
    review = parse_disprove(reply, [item["id"] for item in findings])
    assert review.error is None
    return disprove.check_rulings(review.findings, findings, DIFF, CRITERIA)["F1.1"]


@pytest.mark.parametrize(
    "reply, expected",
    [
        ('F1.1 kept trigger="an empty list" path=a.py:2 wrong="the count is lost"', "kept"),
        ('- **F1.1** kept trigger="a" path=`a.py:2` wrong="w"', "kept"),
        ('`F1.1 kept trigger="a" path=a.py:2 wrong="w"`', "kept"),
        ('F1.1 kept trigger=" " path=a.py:2 wrong="w"', "unproven"),
        ('F1.1 kept path=a.py:2 wrong="w"', "unproven"),
        ('F1.1 kept trigger="a" wrong="w"', "unproven"),
        ('F1.1 kept trigger="a" path=a.py:2', "unproven"),
        ('F1.1 kept trigger="a" path=a.py:1 wrong="w"', "unproven"),
        ('F1.1 disproved quote="two == keep"', "disproved"),
        ('F1.1 disproved quote="=="', "disproved"),
        ('F1.1 disproved quote="the count is saved"', "disproved"),
        ('F1.1 disproved quote="say = "no" + x"', "disproved"),
        ('F1.1 disproved quote="say = "yes" + x"', "unproven"),
        ('F1.1 disproved quote=""', "unproven"),
        ('F1.1 disproved quote="   "', "unproven"),
        ("F1.1 disproved", "unproven"),
        ('F1.1 disproved quote="2"', "unproven"),
        ('F1.1 disproved quote="t"', "unproven"),
        ('F1.1 disproved quote="y"', "unproven"),
        ('F1.1 disproved quote="2 +two"', "unproven"),
        ('F1.1 disproved quote="removed_check = True"', "unproven"),
        ('F1.1 disproved quote="+++ b/a.py"', "unproven"),
        ('F1.1 disproved quote="@@ -1,3 +1,3 @@"', "unproven"),
        ('F1.1 disproved quote="unsent_line = 3"', "unproven"),
        ("F1.1 unproven", "unproven"),
    ],
)
def test_each_ruling_is_checked(reply, expected):
    assert ruled(reply) == expected


@pytest.mark.parametrize(
    "reply",
    [
        "",
        "F1.1 unproven\nF1.1 unproven",
        "F1.1 unproven\nF1.2 unproven",
        "F1.2 unproven",
        "F1.1 rejected",
        "I looked at it.\nF1.1 unproven",
        'F1.1 disproved quote="two == keep" because it is equal',
        "F1.1 unproven because of the loop",
    ],
    ids=["a sent finding left out", "twice", "one not sent", "only one not sent", "other word", "prose", "text after the quote", "text after unproven"],
)
def test_a_reply_that_cannot_be_read_is_refused(reply):
    assert parse_disprove(reply, ["F1.1"]).error == ERRORS[0]


def test_arm_b_blocks_on_a_kept_finding():
    result = disprove.outcome([finding()], {"F1.1": "kept"}, TASK, FILES, [])
    assert result.outcome == "blocks" and result.findings[0]["disprove_outcome"] == "kept"


def test_arm_b_blocks_on_a_protected_blocking_finding_and_lists_a_protected_warning():
    blocking = finding("F1.1", safety=True, anchor="a.py:2", answers="nnyn")
    warning = finding("F1.2", safety=True)
    assert disprove.outcome([blocking], {}, TASK, FILES, []).outcome == "blocks"
    result = disprove.outcome([warning], {}, TASK, FILES, [])
    assert result.outcome == "does not block"
    assert result.findings[0]["signals"] == ["tag"] and result.findings[0]["disprove_outcome"] is None
    listed = disprove.outcome([finding(text="It drops rows.")], {}, TASK, FILES, ["drop"])
    assert listed.findings[0]["signals"] == ["wordlist"]


def test_arm_b_without_findings_does_not_block():
    assert disprove.outcome([], {}, TASK, FILES, []).outcome == "does not block"


def test_an_unprotected_finding_without_a_ruling_is_an_error():
    with pytest.raises(KeyError):
        disprove.outcome([finding()], {}, TASK, FILES, [])


def test_a_disproved_finding_that_cites_a_forbidden_folder_still_cannot_be_verified():
    item = {**finding(file=".dev/troubleshoot/x.md", line=None, anchor="a.py:2", answers="nnyn")}
    assert disprove.b_today([item], {}, TASK, FILES).outcome == "blocks"
    assert disprove.outcome([item], {"F1.1": "disproved"}, TASK, FILES, []).outcome == "cannot-verify"


def test_b_today_grades_every_finding_that_was_not_disproved():
    blocking = finding("F1.1", anchor="a.py:2", answers="nnyn")
    protected = finding("F1.2", safety=True, anchor="a.py:2", answers="nnyn")
    for ruling in ("kept", "unproven"):
        assert disprove.b_today([blocking], {"F1.1": ruling}, TASK, FILES).outcome == "blocks"
    assert disprove.b_today([blocking], {"F1.1": "disproved"}, TASK, FILES).outcome == "does not block"
    assert disprove.b_today([blocking, protected], {"F1.1": "disproved"}, TASK, FILES).outcome == "blocks"


@pytest.mark.parametrize(
    "reply",
    ['F1.1 kept trigger="a" path=a.py:2 (the loop) wrong="w"', 'F1.1 kept trigger="a" wrong="w" path=a.py:2 x'],
    ids=["text between path and wrong", "text after a late path"],
)
def test_a_kept_line_out_of_form_is_asked_again_and_never_read_shorter(reply):
    assert parse_disprove(reply, ["F1.1"]).error == ERRORS[0]


@pytest.mark.parametrize(
    "reply",
    ['F1.1 kept trigger="a" path=**a.py:2** wrong="w"', 'F1.1 kept trigger="a" `path=a.py:2` `wrong="w"`'],
    ids=["a bold path", "code marks around the pairs"],
)
def test_marks_around_a_path_are_accepted(reply):
    assert ruled(reply) == "kept"


FULL = 'F1.1 kept trigger="a" path=a.py:2 wrong="w"'


@pytest.mark.parametrize(
    "reply",
    [
        'F1.1 kept **trigger**="a" **path**=a.py:2 **wrong**="w"',
        'F1.1 kept __trigger__="a" __path__=a.py:2 __wrong__="w"',
        'F1.1 kept trigger="sets "x" twice" path=a.py:2 wrong="w"',
    ],
    ids=["bold keys", "underscore keys", "quote marks inside the trigger"],
)
def test_a_full_line_in_marks_is_read(reply):
    assert ruled(reply) == "kept"


def test_a_path_keeps_its_own_underscores():
    (ruling,) = parse_disprove('F1.1 kept trigger="a" path=__init__.py:2 wrong="w"', ["F1.1"]).findings
    assert ruling["path"] == "__init__.py:2"
    (ruling,) = parse_disprove('F1.1 kept trigger="a" path=__a.py:2__ wrong="w"', ["F1.1"]).findings
    assert ruling["path"] == "a.py:2"
    (ruling,) = parse_disprove('F1.1 kept __trigger="a"__ __path=a.py:2__ __wrong="w"__', ["F1.1"]).findings
    assert ruling["path"] == "a.py:2"


@pytest.mark.parametrize(
    "fields",
    [
        'trigger="a",path=a.py:2,wrong="w"',
        'trigger="a", path=a.py:2, wrong="w"',
        'trigger="a"; path: a.py:2; wrong: "w"',
        'trigger="a" path: a.py:2 wrong: "w"',
        'trigger="a" file=a.py:2 result="w"',
        'trigger="a" path="a.py:2" wrong="w"',
        'trigger="a" wrong="w" path=a.py:2',
        'trigger="a" wrong="w" path="a.py:2"',
        'trigger="a" wrong="the "x""',
        'trigger="a" path=a.py:2,wrong=w',
    ],
)
def test_a_line_whose_fields_are_not_accounted_for_is_asked_again(fields):
    assert parse_disprove(f"F1.1 kept {fields}", ["F1.1"]).error == ERRORS[0]
