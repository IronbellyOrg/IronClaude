"""Tests for the two checking scripts of /sc:issue --create (issue 963 review).

``validate_related_issues.py`` checks the text a judging agent returned (the judges
have no Write tool, so the orchestrator saves their reply and runs it).
``comment_scan.py`` scans the related comment for secret-like text before it is
posted. Both are contract tests of the scripts; they do not prove how a model
behaves.
"""

import importlib.util
import json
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

None
"""

ROW_702 = '| #702 | Overlap | same rulesets work | "protect the master branch" | "branch protection for master" |\n'
ROW_438 = '| #438 | Related | same area | "rulesets" | |\n'
ROW_771 = "| #771 | None | unrelated | | |\n"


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
        (
            "## Unjudged\n\nNone",
            "## Unjudged\n\nsee also 881",
            "an unjudged line is not 'unjudged: #<M>'",
        ),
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
    assert check.problems_of(template, "deep", shortlist={438, 702, 771}) == [
        (0, "the file holds no completed ruling row")
    ]


def test_an_empty_rulings_table_is_not_a_valid_reply(tmp_path, capsys):
    text = GOOD.replace(ROW_702, "").replace(ROW_438, "").replace(ROW_771, "")
    code, out = _run(tmp_path, capsys, text)
    assert code == 1 and "no completed ruling row" in out


def test_a_reply_with_only_the_fallback_marker_is_a_problem_not_a_crash():
    assert check.problems_of(check.MARKER + "\n", "deep") == [
        (0, "the file holds only the fallback marker line")
    ]
    assert check.problems_of("\n\n", "deep") == [(0, "the file is empty")]


def test_every_shortlisted_candidate_up_to_the_budget_needs_a_ruling():
    assert check.problems_of(GOOD, "standard", shortlist={702, 438, 771}) == []
    assert check.problems_of(GOOD, "standard", shortlist={702, 438, 771, 5}) == [
        (0, "1 shortlisted candidates have no ruling and are not listed as unjudged")
    ]
    # a candidate beyond the budget is listed as unjudged, and only then
    over = GOOD.replace("## Unjudged\n\nNone", "## Unjudged\n\nunjudged: #5")
    assert check.problems_of(over, "standard", shortlist={702, 438, 771, 5}) == [
        (0, "a candidate is unjudged before the judging budget is used")
    ]
    rows = "".join(
        f'| #{n} | Related | same area | "a" | "b" |\n' for n in (1, 2, 3, 4, 5)
    )
    quick = (
        GOOD.replace(ROW_702, rows)
        .replace(ROW_438, "")
        .replace(ROW_771, "")
        .replace("## Unjudged\n\nNone", "## Unjudged\n\nunjudged: #6")
    )
    assert check.problems_of(quick, "quick", shortlist={1, 2, 3, 4, 5, 6}) == []
    none_only = (
        GOOD.replace(ROW_702, "")
        .replace(ROW_438, "")
        .replace(ROW_771, "| None | None | no candidate | | |\n")
    )
    assert check.problems_of(none_only, "quick", shortlist=set()) == []


def test_a_ruling_about_an_issue_that_is_not_shortlisted_is_refused():
    """A crafted issue must not steer a dependency write to an unrelated issue."""
    problems = check.problems_of(GOOD, "standard", shortlist={702, 438})
    assert [reason for _, reason in problems] == [
        "the ruling is about an issue that is not shortlisted"
    ]
    unjudged = GOOD.replace("## Unjudged\n\nNone", "## Unjudged\n\nunjudged: #999")
    reasons = [
        r for _, r in check.problems_of(unjudged, "standard", shortlist={702, 438, 771})
    ]
    assert "an unjudged candidate is not shortlisted" in reasons


DESCRIPTION = "Please protect the master branch with rulesets and tag rules."
CANDIDATES = {
    702: "Branch protection\nWe need branch protection for master, with bypass actors.",
    438: "Rulesets\nsome words about rulesets",
    771: "Other\nunrelated text",
}


def test_a_quote_must_occur_in_its_source():
    ok = check.problems_of(GOOD, "standard", None, DESCRIPTION, CANDIDATES)
    assert ok == []
    fabricated = GOOD.replace(
        '"protect the master branch"', '"delete every branch immediately"'
    )
    assert [
        r for _, r in check.problems_of(fabricated, "standard", None, DESCRIPTION)
    ] == ["the quote of the new description is not in it"]
    other = GOOD.replace('"branch protection for master"', '"nothing like this"')
    assert [
        r for _, r in check.problems_of(other, "standard", None, None, CANDIDATES)
    ] == ["the quote of the existing issue is not in it"]
    missing = check.problems_of(GOOD, "standard", None, None, {438: "x", 771: "y"})
    assert [r for _, r in missing] == ["the quote of the existing issue is not in it"]


def test_the_command_line_reads_the_scout_description_and_candidates(tmp_path, capsys):
    scout = tmp_path / "scout.md"
    scout.write_text(
        "## Create\n\n### Related issue candidates\n\n| Issue | State | Id | Found by | Score | Shared terms | Shortlisted |\n"
        "|---|---|---|---|---|---|---|\n"
        "| #702 | OPEN | 1 | 1 | 5 | a | yes |\n| #438 | OPEN | 2 | 1 | 4 | a | yes |\n"
        "| #771 | OPEN | 3 | 2 | 3 | a | yes |\n| #5 | OPEN | 4 | 2 | 1 | a | no |\n",
        encoding="utf-8",
    )
    desc = tmp_path / "description.md"
    desc.write_text(DESCRIPTION, encoding="utf-8")
    cands = tmp_path / "candidates.json"
    cands.write_text(
        json.dumps(
            [
                {"number": n, "title": body.split("\n")[0], "body": body.split("\n")[1]}
                for n, body in CANDIDATES.items()
            ]
        ),
        encoding="utf-8",
    )
    args = ["--file", str(_file(tmp_path, GOOD)), "--depth", "standard"]
    full = [
        *args,
        "--scout",
        str(scout),
        "--description",
        str(desc),
        "--candidates",
        str(cands),
    ]
    assert check.main(full) == 0
    assert capsys.readouterr().out == "related-issues check: ok\n"
    assert check.shortlist_of(scout.read_text(encoding="utf-8")) == [702, 438, 771]
    desc.write_text("something else entirely", encoding="utf-8")
    assert check.main(full) == 1
    assert "the quote of the new description is not in it" in capsys.readouterr().out
    cands.write_text("not json", encoding="utf-8")
    assert check.main(full) == 2
    assert "could not read a file" in capsys.readouterr().out


def test_a_validator_with_no_checks_would_pass_a_broken_file(
    tmp_path, capsys, monkeypatch
):
    """The check can fail: with the checker blinded the same broken text passes."""
    broken = GOOD.replace("| Overlap |", "| Similar |", 1)
    assert _run(tmp_path, capsys, broken)[0] == 1
    monkeypatch.setattr(check, "problems_of", lambda *args, **kwargs: [])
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


# --- the dependency section, repeated rulings and the best-score-first order ----------


def _reply(rows: str, dependencies: str = "None", unjudged: str = "None") -> str:
    return f"""# Related issues

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
{rows}
## Recommendation

None

## Dependencies

{dependencies}

## Unjudged

{unjudged}
"""


def _row(number, kind="Related", new='"a"', old='"b"'):
    return f"| #{number} | {kind} | why | {new} | {old} |\n"


def _reasons(text, depth="standard", shortlist=None):
    return [r for _, r in check.problems_of(text, depth, shortlist)]


def test_a_dependency_with_only_a_none_ruling_is_refused():
    """The reply the review reproduced: Blocks #9999 beside a single None ruling."""
    text = _reply(_row(702, "None", "", ""), "Blocks #9999: it depends on this one")
    assert _reasons(text, shortlist=[702]) == [
        "the dependency names an issue that is not shortlisted"
    ]
    assert _reasons(text) == [
        "the dependency has no completed Blocks ruling for that issue"
    ]


def test_a_dependency_must_match_a_ruling_of_the_same_kind():
    blocks = _reply(_row(702, "Blocks"), "Blocks #702: #702 would depend on this")
    assert _reasons(blocks, shortlist=[702]) == []
    blocked = _reply(_row(702, "Blocked by"), "- Blocked by #702: needs it first")
    assert _reasons(blocked, shortlist=[702]) == []
    wrong = _reply(_row(702, "Blocked by"), "Blocks #702: the wrong direction")
    assert _reasons(wrong, shortlist=[702]) == [
        "the dependency has no completed Blocks ruling for that issue"
    ]
    related = _reply(_row(702, "Related"), "Blocked by #702: not a dependency ruling")
    assert _reasons(related, shortlist=[702]) == [
        "the dependency has no completed Blocked by ruling for that issue"
    ]


def test_a_malformed_dependency_line_is_refused():
    text = _reply(_row(702, "Blocks"), "it blocks #702, maybe")
    assert _reasons(text, shortlist=[702]) == [
        "a dependency line is not 'Blocked by #<M>' or 'Blocks #<M>'"
    ]
    assert _reasons(_reply(_row(702), "None"), shortlist=[702]) == []


def test_a_second_ruling_for_the_same_issue_is_refused_and_not_counted():
    text = _reply(_row(702) + _row(702, "Duplicate") + _row(5))
    assert _reasons(text, "quick", [702, 5]) == ["a second ruling about the same issue"]
    # the repeated row does not use up the budget: 5 distinct rulings still fit quick
    rows = _row(1) + _row(1) + _row(1) + "".join(_row(n) for n in range(2, 6))
    assert (
        _reasons(_reply(rows), "quick") == ["a second ruling about the same issue"] * 2
    )


def test_the_judged_candidates_must_be_the_best_scored_ones_when_the_list_is_long():
    ranked = [1, 2, 3, 4, 5, 6, 7]
    best = "".join(_row(n) for n in (1, 2, 3, 4, 5))
    ok = _reply(best, unjudged="unjudged: #6\nunjudged: #7")
    assert _reasons(ok, "quick", ranked) == []
    skipped_best = "".join(_row(n) for n in (3, 4, 5, 6, 7))
    bad = _reply(skipped_best, unjudged="unjudged: #1\nunjudged: #2")
    assert _reasons(bad, "quick", ranked) == [
        "the judged candidates are not the best-scored shortlisted ones"
    ]
    # a set only fixes membership: the same reply is not an order violation
    assert (
        "the judged candidates are not the best-scored shortlisted ones"
        not in _reasons(bad, "quick", set(ranked))
    )
    # a list no longer than the budget needs no order
    assert _reasons(_reply("".join(_row(n) for n in (2, 1))), "quick", [1, 2]) == []


def test_the_shortlist_is_read_best_score_first(tmp_path):
    scout = (
        "### Related issue candidates\n\n"
        "| Issue | State | Id | Found by | Score | Shared terms | Shortlisted |\n"
        "|---|---|---|---|---|---|---|\n"
        "| #8 | OPEN | 1 | 1 | 3 | a | yes |\n"
        "| #9 | OPEN | 2 | 1 | 7 | a | yes |\n"
        "| #4 | OPEN | 3 | 1 | 7 | a | yes |\n"
        "| #2 | OPEN | 4 | 1 | 9 | a | no |\n"
    )
    assert check.shortlist_of(scout) == [9, 4, 8]
