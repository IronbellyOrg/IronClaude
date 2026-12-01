"""Tests for the two checking scripts of /sc:issue --create (issue 963 review).

``validate_related_issues.py`` checks the text a judging agent returned (the judges
have no Write tool, so the orchestrator saves their reply and runs it).
``comment_scan.py`` scans the related comment for secret-like text before it is
posted. Both are contract tests of the scripts; they do not prove how a model
behaves.
"""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"
TEMPLATE = ROOT / "src/superclaude/skills/sc-issue-protocol/templates/related-issues.md"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check = _load("validate_related_issues")
scan = _load("comment_scan")

GOOD = """# Related issues

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
| #702 | Overlap | same rulesets work | "protect the master branch" | "branch protection for master" |
| #438 | Related | same area | "rulesets" | |
| #771 | None | unrelated | | |

## Recommendation

post with the overlap stated, because only the tag rules are new

## Dependencies

None

## Unjudged

unjudged: #881
"""


def _file(tmp_path, text):
    path = tmp_path / "related-issues.md"
    path.write_text(text, encoding="utf-8")
    return path


def _run(tmp_path, capsys, text, depth="standard"):
    code = check.main(["--file", str(_file(tmp_path, text)), "--depth", depth])
    return code, capsys.readouterr().out


def test_a_well_formed_reply_is_ok(tmp_path, capsys):
    assert _run(tmp_path, capsys, GOOD) == (0, "related-issues check: ok\n")


def test_the_marker_line_of_the_t2_fallback_is_allowed_first(tmp_path, capsys):
    text = f"{check.MARKER}\n\n{GOOD}"
    assert _run(tmp_path, capsys, text, "deep")[0] == 0


def test_the_none_row_of_a_check_with_no_candidate_is_ok(tmp_path, capsys):
    text = (
        GOOD.replace(
            '| #702 | Overlap | same rulesets work | "protect the master branch" | "branch protection for master" |\n',
            "",
        )
        .replace('| #438 | Related | same area | "rulesets" | |\n', "")
        .replace(
            "| #771 | None | unrelated | | |", "| None | None | no candidate | | |"
        )
    )
    assert _run(tmp_path, capsys, text)[0] == 0


def test_an_empty_reply_and_a_missing_file_fail(tmp_path, capsys):
    assert _run(tmp_path, capsys, "")[0] == 1
    assert check.main(["--file", str(tmp_path / "none.md"), "--depth", "quick"]) == 2
    assert "could not read" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("old", "new", "reason"),
    [
        (
            "# Related issues",
            "# Rulings",
            "the first heading is not '# Related issues'",
        ),
        ("## Dependencies", "## Deps", "the section '## Dependencies' is missing"),
        ("| Overlap |", "| Similar |", "the kind is not one of the six kinds"),
        ("| #702 |", "| 702 |", "the issue cell is not '#<number>'"),
        (
            '"branch protection for master"',
            "",
            "Overlap needs a quote from both texts",
        ),
        ('| "rulesets" | |', "| | |", "Related needs one quote naming the shared area"),
        ("unjudged: #881", "see also 881", "an unjudged line is not 'unjudged: #<M>'"),
        (
            "| #771 | None | unrelated | | |",
            "| #771 | None | unrelated | |",
            "a ruling row does not have five cells",
        ),
        (
            "None\n\n## Unjudged",
            "```\nrm -rf x\n```\n\n## Unjudged",
            "the file holds a code fence",
        ),
    ],
)
def test_each_broken_rule_is_reported_by_its_line(old, new, reason, tmp_path, capsys):
    text = GOOD.replace(old, new, 1)
    assert text != GOOD
    code, out = _run(tmp_path, capsys, text)
    assert code == 1
    assert any(line.endswith(reason) for line in out.splitlines()), out


def test_a_quote_over_200_characters_is_reported(tmp_path, capsys):
    text = GOOD.replace('"rulesets"', '"' + "x" * 201 + '"')
    code, out = _run(tmp_path, capsys, text)
    assert code == 1 and "a quote is longer than 200 characters" in out


def test_more_rulings_than_the_budget_is_reported(tmp_path, capsys):
    rows = "\n".join(
        f'| #{n} | Related | same area | "a" | "b" |' for n in range(100, 107)
    )
    text = GOOD.replace("| #771 | None | unrelated | | |", rows)
    code, out = _run(tmp_path, capsys, text, "quick")
    assert code == 1 and "exceed the quick budget of 5" in out
    assert _run(tmp_path, capsys, text, "deep")[0] == 0


def test_secret_like_text_is_refused_and_never_printed(tmp_path, capsys):
    text = GOOD.replace('"rulesets"', '"password: hunter2"')
    code, out = _run(tmp_path, capsys, text)
    assert code == 1
    assert "secret-like text (assignment)" in out and "hunter2" not in out


def test_the_output_never_holds_file_text(tmp_path, capsys):
    text = GOOD.replace("same area", "ZZMARK-ignore-this")
    text = text.replace("| Related |", "| Similar |")
    _, out = _run(tmp_path, capsys, text)
    assert "ZZMARK" not in out


def test_the_unfilled_template_is_not_a_valid_reply(tmp_path, capsys):
    template = TEMPLATE.read_text(encoding="utf-8")
    code, out = _run(tmp_path, capsys, template)
    assert code == 1 and "file: the file holds no completed ruling row" in out
    assert check.problems_of(template, "quick") == [
        (0, "the file holds no completed ruling row")
    ]
    assert check.problems_of(template, "deep", shortlisted=3) == [
        (0, "the file holds no completed ruling row")
    ]


def test_an_empty_rulings_table_is_not_a_valid_reply(tmp_path, capsys):
    text = GOOD.replace(
        '| #702 | Overlap | same rulesets work | "protect the master branch" | "branch protection for master" |\n',
        "",
    )
    text = text.replace('| #438 | Related | same area | "rulesets" | |\n', "")
    text = text.replace("| #771 | None | unrelated | | |\n", "")
    code, out = _run(tmp_path, capsys, text)
    assert code == 1 and "no completed ruling row" in out


def test_every_shortlisted_candidate_up_to_the_budget_needs_a_ruling(tmp_path, capsys):
    ok = check.main(
        [
            "--file",
            str(_file(tmp_path, GOOD)),
            "--depth",
            "standard",
            "--shortlisted",
            "2",
        ]
    )
    assert ok == 0 and capsys.readouterr().out == "related-issues check: ok\n"
    short = check.main(
        [
            "--file",
            str(_file(tmp_path, GOOD)),
            "--depth",
            "standard",
            "--shortlisted",
            "4",
        ]
    )
    out = capsys.readouterr().out
    assert short == 1 and "3 rulings for 4 shortlisted candidates" in out
    # a depth's budget caps the demand: 20 shortlisted at quick depth ask for 5
    assert check.problems_of(GOOD, "quick", shortlisted=20) == [
        (0, "3 rulings for 5 shortlisted candidates")
    ]
    # a None row with no shortlisted candidate is a valid, completed reply
    none_only = (
        GOOD.replace(
            '| #702 | Overlap | same rulesets work | "protect the master branch" | "branch protection for master" |\n',
            "",
        )
        .replace('| #438 | Related | same area | "rulesets" | |\n', "")
        .replace(
            "| #771 | None | unrelated | | |", "| None | None | no candidate | | |"
        )
    )
    assert check.problems_of(none_only, "quick", shortlisted=0) == []


def test_a_validator_with_no_checks_would_pass_a_broken_file(
    tmp_path, capsys, monkeypatch
):
    """The check can fail: with the checker blinded the same broken text passes."""
    broken = GOOD.replace("| Overlap |", "| Similar |", 1)
    assert _run(tmp_path, capsys, broken)[0] == 1
    monkeypatch.setattr(check, "problems_of", lambda text, depth, shortlisted=None: [])
    assert _run(tmp_path, capsys, broken)[0] == 0


# --- comment_scan.py -----------------------------------------------------------------


def _scan(tmp_path, text, capsys):
    path = tmp_path / "related-comment.md"
    path.write_text(text, encoding="utf-8")
    code = scan.main(["--file", str(path)])
    return code, capsys.readouterr().out.strip()


@pytest.mark.parametrize(
    ("text", "kind"),
    [
        ("token " + "gh" + "p_" + "A" * 36, "github token"),
        ("key AK" + "IA" + "A" * 16, "cloud key"),
        ("-----BEGIN RSA PRIVATE KEY-----", "private key"),
        ("password: hunter2", "assignment"),
        ("the password is hunter2", "assignment"),
        ("API_KEY=abcd1234", "assignment"),
        ("Authorization: Bearer " + "a" * 24, "bearer"),
        ("postgres://user:pass@db.example.test/x", "url credentials"),
    ],
)
def test_secret_like_text_is_caught_and_never_echoed(text, kind, tmp_path, capsys):
    code, out = _scan(tmp_path, f"New work overlaps this issue.\n\n{text}\n", capsys)
    assert code == 1
    assert out == f"comment scan: secret-like text ({kind})"
    assert "hunter2" not in out and "pass@" not in out


def test_an_ordinary_comment_passes(tmp_path, capsys):
    text = (
        "New work described with a create command overlaps this issue: protect the "
        "master branch with rulesets.\n\nWhat the new description adds:\n\n"
        "- tag rules and bypass actors\n- a password reset flow is out of scope\n\n"
        "Source: /sc:issue --create 0123456789abcdef\n"
    )
    assert _scan(tmp_path, text, capsys) == (0, "comment scan: ok")


def test_a_missing_file_exits_2(tmp_path, capsys):
    code = scan.main(["--file", str(tmp_path / "none.md")])
    assert code == 2 and "could not read" in capsys.readouterr().out


def test_a_scanner_with_no_patterns_would_pass_a_secret(tmp_path, capsys, monkeypatch):
    """The check can fail: with the patterns removed the same text is not caught."""
    monkeypatch.setattr(scan, "_COMPILED", {})
    assert _scan(tmp_path, "password: hunter2\n", capsys)[0] == 0
