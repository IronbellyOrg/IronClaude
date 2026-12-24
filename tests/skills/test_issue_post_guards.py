"""Tests for the two checking scripts of /sc:issue --create (issue 963 review).

``validate_related_issues.py`` checks the text a judging agent returned for its
group (the judges have no Write tool, so the orchestrator saves their reply and runs
it). ``comment_scan.py`` scans the related comment for secret-like text before it is
posted. Both are contract tests of the scripts; they do not prove how a model
behaves.
"""

import importlib.util
import json
import time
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
"""

ROW_702 = '| #702 | Overlap | same rulesets work | "protect the master branch" | "branch protection for master" |\n'
ROW_438 = '| #438 | Related | same area | "rulesets" | |\n'
ROW_771 = "| #771 | None | unrelated | | |\n"


def _file(tmp_path, text):
    path = tmp_path / "related-1.md"
    path.write_text(text, encoding="utf-8")
    return path


def _run(tmp_path, capsys, text):
    code = check.main(["--file", str(_file(tmp_path, text))])
    return code, capsys.readouterr().out


def test_a_well_formed_reply_is_ok(tmp_path, capsys):
    assert _run(tmp_path, capsys, GOOD) == (0, "related-issues check: ok\n")


def test_a_reply_may_start_at_its_rulings_section(tmp_path, capsys):
    """Judges in the dry run left out the top heading; it carries nothing the merge
    needs, so the reply is accepted, while a wrong first heading is still refused."""
    bare = GOOD.replace("# Related issues\n\n", "", 1)
    assert bare.startswith("## Rulings")
    assert _run(tmp_path, capsys, bare) == (0, "related-issues check: ok\n")
    wrong = GOOD.replace("# Related issues", "## Recommendation", 1)
    assert _run(tmp_path, capsys, wrong)[0] == 1
    # Seen in the tier measurement: a judge started its reply at the table itself.
    table = GOOD.replace("# Related issues\n\n## Rulings\n\n", "", 1)
    assert table.startswith("| Issue |")
    assert _run(tmp_path, capsys, table) == (0, "related-issues check: ok\n")
    assert _run(tmp_path, capsys, "Here are my rulings.\n\n" + table)[0] == 1


def test_an_escaped_quote_or_an_html_entity_still_matches_the_text():
    """Seen in the tier measurement: a judge wrote \\" inside a quote, and replies can
    reach the orchestrator with &lt; and &gt;; both are the same words as the source."""
    desc = 'give a "not done" result somewhere to go when <Repo> & a pipe | differ'
    row = '| #438 | Related | same area | "a \\"not done\\" result" | |\n'
    assert (
        check.problems_of(
            GOOD.replace(ROW_438, row), description=desc + " protect the master branch"
        )
        == []
    )
    row = '| #438 | Related | same area | "when &lt;Repo&gt; &amp; a pipe \\| differ" | |\n'
    assert (
        check.problems_of(
            GOOD.replace(ROW_438, row), description=desc + " protect the master branch"
        )
        == []
    )
    row = '| #438 | Related | same area | "a result that is not there" | |\n'
    assert check.problems_of(
        GOOD.replace(ROW_438, row), description=desc + " protect the master branch"
    )


def test_a_dash_or_none_in_an_unused_quote_cell_is_an_empty_quote():
    """Seen in the tier measurement: a judge filled the quote cells of a None ruling
    with a dash; that is no quote, so it is not looked for in the texts."""
    for filler in ("—", "-", "None", "N/A", '""'):
        row = f"| #771 | None | unrelated | {filler} | {filler} |\n"
        assert (
            check.problems_of(
                GOOD.replace(ROW_771, row),
                description="protect the master branch, rulesets",
            )
            == []
        )
    row = '| #438 | Related | same area | "—" | |\n'
    assert check.problems_of(
        GOOD.replace(ROW_438, row), description="protect the master branch"
    )


def test_the_none_row_of_a_check_with_no_flagged_issue_is_ok(tmp_path, capsys):
    text = (
        GOOD.replace(ROW_702, "")
        .replace(ROW_438, "")
        .replace("| #771 | None | unrelated | | |", "| None | None | no issue | | |")
    )
    assert _run(tmp_path, capsys, text)[0] == 0


def test_an_empty_reply_and_a_missing_file_fail(tmp_path, capsys):
    assert _run(tmp_path, capsys, "")[0] == 1
    assert check.main(["--file", str(tmp_path / "none.md")]) == 2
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
            "## Dependencies\n\nNone",
            "## Dependencies\n\nsee also 881",
            "a dependency line is not 'Blocked by #<M>' or 'Blocks #<M>'",
        ),
        (
            "| #771 | None | unrelated | | |",
            "| #771 | None | unrelated | |",
            "a ruling row does not have five cells",
        ),
        (
            "post with the overlap stated, because only the tag rules are new",
            "```\nrm -rf x\n```",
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


def test_there_is_no_judging_budget(tmp_path, capsys):
    """Every flagged issue is judged: twenty rulings in one reply are not cut."""
    rows = "\n".join(
        f'| #{n} | Related | same area | "a" | "b" |' for n in range(100, 120)
    )
    text = GOOD.replace("| #771 | None | unrelated | | |", rows)
    assert _run(tmp_path, capsys, text) == (0, "related-issues check: ok\n")
    assert not hasattr(check, "BUDGET")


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
    assert check.problems_of(template) == [
        (0, "the file holds no completed ruling row")
    ]
    assert check.problems_of(template, {438, 702, 771}) == [
        (0, "the file holds no completed ruling row")
    ]


def test_an_empty_rulings_table_is_not_a_valid_reply(tmp_path, capsys):
    text = GOOD.replace(ROW_702, "").replace(ROW_438, "").replace(ROW_771, "")
    code, out = _run(tmp_path, capsys, text)
    assert code == 1 and "no completed ruling row" in out


def test_a_blank_reply_is_a_problem_not_a_crash():
    assert check.problems_of("\n\n") == [(0, "the file is empty")]


def test_every_issue_of_the_group_needs_a_ruling():
    assert check.problems_of(GOOD, {702, 438, 771}) == []
    assert check.problems_of(GOOD, {702, 438, 771, 5}) == [
        (0, "1 issues of the group have no ruling")
    ]
    none_only = (
        GOOD.replace(ROW_702, "")
        .replace(ROW_438, "")
        .replace(ROW_771, "| None | None | no issue | | |\n")
    )
    assert check.problems_of(none_only, set()) == []


def test_a_ruling_about_an_issue_outside_the_group_is_refused():
    """A crafted issue must not steer a dependency write to an unrelated issue."""
    problems = check.problems_of(GOOD, {702, 438})
    assert [reason for _, reason in problems] == [
        "the ruling is about an issue that is not in the group"
    ]


DESCRIPTION = "Please protect the master branch with rulesets and tag rules."
CANDIDATES = {
    702: "Branch protection\nWe need branch protection for master, with bypass actors.",
    438: "Rulesets\nsome words about rulesets",
    771: "Other\nunrelated text",
}


def test_a_quote_must_occur_in_its_source():
    ok = check.problems_of(GOOD, None, DESCRIPTION, CANDIDATES)
    assert ok == []
    fabricated = GOOD.replace(
        '"protect the master branch"', '"delete every branch immediately"'
    )
    assert [r for _, r in check.problems_of(fabricated, None, DESCRIPTION)] == [
        "the quote of the new description is not in it"
    ]
    other = GOOD.replace('"branch protection for master"', '"nothing like this"')
    assert [r for _, r in check.problems_of(other, None, None, CANDIDATES)] == [
        "the quote of the existing issue is not in it"
    ]
    missing = check.problems_of(GOOD, None, None, {438: "x", 771: "y"})
    assert [r for _, r in missing] == ["the quote of the existing issue is not in it"]


def test_the_command_line_reads_the_group_and_the_description(tmp_path, capsys):
    desc = tmp_path / "description.md"
    desc.write_text(DESCRIPTION, encoding="utf-8")
    group = tmp_path / "group-1.json"
    group.write_text(
        json.dumps(
            [
                {"number": n, "title": text.split("\n")[0], "body": text.split("\n")[1]}
                for n, text in CANDIDATES.items()
            ]
        ),
        encoding="utf-8",
    )
    full = [
        "--file",
        str(_file(tmp_path, GOOD)),
        "--group",
        str(group),
        "--description",
        str(desc),
    ]
    assert check.main(full) == 0
    assert capsys.readouterr().out == "related-issues check: ok\n"
    desc.write_text("something else entirely", encoding="utf-8")
    assert check.main(full) == 1
    assert "the quote of the new description is not in it" in capsys.readouterr().out
    group.write_text("not json", encoding="utf-8")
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


# --- shapes the assignment pattern cuts short or never reaches (issue 1741) -----------
# Every value here is made up. Each catching text is missed by the pattern alone, and
# each quiet text is one the pattern alone does not flag either. The ids keep values
# out of test names.

_QUOTE_FORMS = {"bare": "{}", "double": '"{}"', "single": "'{}'", "backtick": "`{}`"}
_JOINERS = {"colon": ": ", "equals": "=", "is": " is "}
_EARLY = {"comma": "ab,Zq9xw", "semicolon": "ab;Zq9xw"}


@pytest.mark.parametrize(
    "text",
    [
        pytest.param(
            "password" + joiner + form.format(value), id=f"{mark}-{shape}-{word}"
        )
        for mark, value in _EARLY.items()
        for shape, form in _QUOTE_FORMS.items()
        for word, joiner in _JOINERS.items()
    ],
)
def test_an_early_comma_or_semicolon_is_caught(text):
    assert scan.kinds_found(text) == ["assignment"]


@pytest.mark.parametrize(
    "text",
    [
        pytest.param('password: "ab Zq9xw"', id="space-double"),
        pytest.param("secret = 'a Zq9xw'", id="space-single"),
        pytest.param("token: `ab Zq9`", id="space-backtick"),
        pytest.param(r'password: "a,\"bcdef"', id="escaped-quote"),
        pytest.param("password: ab,cdef12", id="letters-then-digits"),
        pytest.param("password: a,9xq*", id="ends-in-asterisk"),
        pytest.param("password: $Qx,9made", id="starts-with-dollar"),
        pytest.param("password: <b,9zzz", id="starts-with-angle"),
        pytest.param('password: "ab,Zq9xw', id="unclosed-quote"),
        pytest.param("Bob's password: ',ab9x'", id="apostrophe-before-name"),
        pytest.param("password: ab*,cdefg", id="asterisk-beside-comma"),
        pytest.param(
            "the users' password: ',ab9x'", id="plural-possessive-before-name"
        ),
        pytest.param(
            "`cfg`'s password: ',ab9x'", id="code-span-possessive-before-name"
        ),
    ],
)
def test_other_cut_short_values_are_caught(text, tmp_path, capsys):
    assert _scan(tmp_path, text, capsys) == (
        1,
        "comment scan: secret-like text (assignment)",
    )


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("token: id,ts,sig", id="list"),
        pytest.param("secret: id;name", id="semicolon-list"),
        pytest.param("password: a,b,c", id="letter-list"),
        pytest.param('token: "id,ts"', id="quoted-list"),
        pytest.param("secret: `id, ts`", id="backticked-spaced-list"),
        pytest.param('token: "id, ts and sig"', id="quoted-list-with-and"),
        pytest.param("`token: id,name`", id="list-in-code-span"),
        pytest.param("(secret: id,name)", id="list-in-brackets"),
        pytest.param("**token: id,name**", id="bold-list"),
        pytest.param("password: **a,bc**", id="bold-value-list"),
        pytest.param("token: {id,user.name}", id="braced-dotted-list"),
        pytest.param("token: id,sha256,ts", id="digit-name-list"),
        pytest.param("token: id,read-and-write", id="joined-name-holding-and"),
        pytest.param("The secret is, as far as we know, elsewhere.", id="is-comma"),
        pytest.param("the token is a, b or c", id="is-short-word"),
        pytest.param('the token is "a short-lived credential"', id="is-quoted-phrase"),
        pytest.param("token is `gh auth token`", id="is-backticked-command"),
        pytest.param("max token: 128,000", id="grouped-number"),
        pytest.param("the token is 4,096", id="is-grouped-number"),
        pytest.param("token: $1,000-2,000", id="money-range"),
        pytest.param("set `token=` in `.env` first", id="closing-backtick"),
        pytest.param("pass 'secret=' on the line, not 'here'", id="closing-quote"),
        pytest.param('print(f"token=" + name + "!")', id="closing-f-string-quote"),
        pytest.param('curl -d"token=" -o "out.txt"', id="closing-shell-option-quote"),
    ],
)
def test_lists_and_ordinary_text_stay_quiet(text):
    assert scan.kinds_found(text) == []


# A name in quotes, as in JSON, or joined to a prefix by an underscore.


@pytest.mark.parametrize(
    "text",
    [
        pytest.param('{"password": "Zq9xwvu"}', id="json-double"),
        pytest.param("{'token': 'Zq9xwvu'}", id="dict-single"),
        pytest.param('{"password": ",ab9x"}', id="json-early-comma"),
        pytest.param("DB_PASSWORD=Zq9xwvu", id="underscore-upper"),
        pytest.param("my_token: Zq9xwvu", id="underscore-lower"),
        pytest.param("DB_PASSWORD=Zq9xwvu run", id="underscore-then-a-word"),
        pytest.param('{"token": null, "password": "Zq9xwvu"}', id="exempt-then-real"),
        pytest.param('{"db_password": ",ab9x"}', id="prefixed-key-early-comma"),
        pytest.param("{'client_secret': ' ab9x'}", id="prefixed-key-early-space"),
        pytest.param('{"db-password": ";ab9x"}', id="hyphen-prefixed-key"),
    ],
)
def test_quoted_and_underscore_joined_names_are_caught(text):
    assert scan.kinds_found(text) == ["assignment"]


# No value has a length limit: a cut value can read as a list of names, or lose its quote.
_LONG = "ab," + "x" * 600 + "9"


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("db_token: " + _LONG, id="long-unquoted"),
        pytest.param("db_token=$(x_token=" + _LONG, id="long-after-a-command"),
        pytest.param('db_password: "a ' + "x" * 600 + '"', id="long-quoted"),
    ],
)
def test_a_long_value_is_read_in_full(text):
    assert scan.kinds_found(text) == ["assignment"]


@pytest.mark.parametrize(
    "text",
    [
        pytest.param('the "token" is required', id="quoted-name-is"),
        pytest.param("the access_token is expired", id="underscore-name-is"),
        pytest.param(
            "Set the deploy_token:\nThen run the job.", id="heading-then-sentence"
        ),
        pytest.param("deploy_token:\n  name: ci", id="nested-block"),
        pytest.param("access_token: user_id, name, email", id="spaced-list"),
        pytest.param('"token": ["id", "name"]', id="quoted-names-in-brackets"),
        pytest.param('my_token: "id, name and email"', id="quoted-list-with-and"),
        pytest.param("f(access_token=token, x=1)", id="keyword-argument"),
        pytest.param('"token": null', id="null"),
        pytest.param('"token": none', id="none"),
        pytest.param('"token": true}', id="true"),
        pytest.param('"token": false}', id="false"),
        pytest.param('"token": "string"', id="string"),
        pytest.param("next_token = None", id="underscore-none"),
        pytest.param("API_TOKEN=$(cat ~/.key_file)", id="command"),
        pytest.param("DB_TOKEN=${DB_TOKEN}", id="braced-variable"),
        pytest.param("my_token: ${{secrets.X}}", id="actions-reference"),
        pytest.param("DB_SECRET=$DB_SECRET", id="upper-variable"),
        pytest.param('"token": "<your-token>"', id="quoted-placeholder"),
        pytest.param("API_TOKEN=<your token>", id="bare-placeholder"),
        pytest.param("`API_TOKEN=$(cat key)`", id="command-in-code-span"),
        pytest.param("`DB_TOKEN=${DB_TOKEN}`", id="braced-in-code-span"),
        pytest.param("`DB_SECRET=$DB_SECRET`", id="variable-in-code-span"),
        pytest.param("`API_TOKEN=<your-token>`", id="placeholder-in-code-span"),
        pytest.param("`token`: required", id="backticked-name"),
        pytest.param("max_tokens: 4096", id="plural-name"),
        pytest.param("max_token: 128,000", id="underscore-grouped-number"),
    ],
)
def test_the_new_name_shapes_stay_quiet_on_ordinary_text(text):
    assert scan.kinds_found(text) == []


def test_a_long_line_of_empty_values_is_read_quickly():
    """The open-quote walk reads each line once, not once per name on it."""
    text = ("tok" + 'en="" ') * 8000
    start = time.monotonic()
    assert scan.kinds_found(text) == []
    assert time.monotonic() - start < 10


# --- the dependency section and repeated rulings -------------------------------------


def _reply(rows: str, dependencies: str = "None", recommendation: str = "None") -> str:
    return f"""# Related issues

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
{rows}
## Recommendation

{recommendation}

## Dependencies

{dependencies}
"""


def _row(number, kind="Related", new='"a"', old='"b"'):
    return f"| #{number} | {kind} | why | {new} | {old} |\n"


def _reasons(text, members=None):
    return [r for _, r in check.problems_of(text, members)]


def test_a_dependency_with_only_a_none_ruling_is_refused():
    """The reply the review reproduced: Blocks #9999 beside a single None ruling."""
    text = _reply(_row(702, "None", "", ""), "Blocks #9999: it depends on this one")
    assert _reasons(text, {702}) == [
        "the dependency names an issue that is not in the group"
    ]
    assert _reasons(text) == [
        "the dependency has no completed Blocks ruling for that issue"
    ]


def test_a_dependency_must_match_a_ruling_of_the_same_kind():
    blocks = _reply(_row(702, "Blocks"), "Blocks #702: #702 would depend on this")
    assert _reasons(blocks, {702}) == []
    blocked = _reply(_row(702, "Blocked by"), "- Blocked by #702: needs it first")
    assert _reasons(blocked, {702}) == []
    wrong = _reply(_row(702, "Blocked by"), "Blocks #702: the wrong direction")
    assert _reasons(wrong, {702}) == [
        "the dependency has no completed Blocks ruling for that issue"
    ]
    related = _reply(_row(702, "Related"), "Blocked by #702: not a dependency ruling")
    assert _reasons(related, {702}) == [
        "the dependency has no completed Blocked by ruling for that issue"
    ]


def test_a_malformed_dependency_line_is_refused():
    text = _reply(_row(702, "Blocks"), "it blocks #702, maybe")
    assert _reasons(text, {702}) == [
        "a dependency line is not 'Blocked by #<M>' or 'Blocks #<M>'"
    ]
    assert _reasons(_reply(_row(702), "None"), {702}) == []


def test_a_second_ruling_for_the_same_issue_is_refused():
    text = _reply(_row(702) + _row(702, "Duplicate") + _row(5))
    assert _reasons(text, {702, 5}) == ["a second ruling about the same issue"]
    rows = _row(1) + _row(1) + _row(1) + "".join(_row(n) for n in range(2, 6))
    assert _reasons(_reply(rows)) == ["a second ruling about the same issue"] * 2


# --- a comment recommendation binds to a ruling of the same reply (issue 1051) ---------

UNBOUND = "the comment recommendation has no completed Overlap ruling for that issue"


def _none_row(number):
    return _row(number, "None", "", "")


@pytest.mark.parametrize(
    "line",
    [
        "comment on #702 instead",
        "comment on #702 instead, because the rules are the same",
        "- comment on #702 instead",
        "`comment on #702 instead`",
        "**comment on #702 instead**",
    ],
)
def test_a_comment_on_an_overlap_ruled_by_the_same_reply_is_accepted(line):
    text = _reply(_row(702, "Overlap"), recommendation=line)
    assert _reasons(text) == []
    assert _reasons(text, {702}) == []


@pytest.mark.parametrize(
    "kind", ["Related", "Blocks", "Blocked by", "Duplicate", "None"]
)
def test_a_comment_on_an_issue_ruled_otherwise_is_refused(kind):
    row = _none_row(702) if kind == "None" else _row(702, kind)
    text = _reply(row, recommendation="comment on #702 instead")
    line = text.splitlines().index("comment on #702 instead") + 1
    assert check.problems_of(text) == [(line, UNBOUND)]
    assert _reasons(text, {702}) == [UNBOUND]


def test_a_comment_on_an_issue_the_reply_does_not_rule_is_refused():
    text = _reply(_row(703, "Overlap"), recommendation="comment on #702 instead")
    assert _reasons(text) == [UNBOUND]
    assert _reasons(text, {703}) == [UNBOUND]


def test_each_unbound_comment_line_is_one_reason():
    two = _reply(
        _row(702, "Related"),
        recommendation="comment on #702 instead\ncomment on #703 instead",
    )
    assert _reasons(two) == [UNBOUND, UNBOUND]
    one = _reply(
        _row(702, "Overlap"),
        recommendation="comment on #702 instead\ncomment on #703 instead",
    )
    assert _reasons(one) == [UNBOUND]


@pytest.mark.parametrize(
    "line",
    [
        "None",
        "post with the overlap stated",
        "post with the overlap stated, because only the tag rules are new",
        "Comment on #702 instead",
        "comment on #<M> instead",
        "do not comment on #702 instead",
        "",
    ],
)
def test_a_recommendation_line_the_merge_ignores_is_ignored(line):
    text = _reply(_row(702, "Related"), recommendation=line)
    assert _reasons(text) == []
    assert _reasons(text, {702}) == []


def test_a_comment_target_is_the_whole_number():
    assert (
        _reasons(
            _reply(_row(7020, "Overlap"), recommendation="comment on #7020 instead")
        )
        == []
    )
    assert _reasons(
        _reply(_row(702, "Overlap"), recommendation="comment on #7020 instead")
    ) == [UNBOUND]
    assert _reasons(
        _reply(_row(7020, "Overlap"), recommendation="comment on #702 instead")
    ) == [UNBOUND]


def test_a_comment_line_under_an_unknown_heading_is_ignored_like_the_merge_does():
    """R2:M3: the merge ends the recommendation section at any line that starts with #."""
    under = _reply(
        _row(702, "Related"), recommendation="### x\ncomment on #702 instead"
    )
    assert _reasons(under) == []
    before = _reply(
        _row(702, "Related"),
        recommendation="comment on #702 instead\n### x\ncomment on #703 instead",
    )
    assert _reasons(before) == [UNBOUND]


WHOLE_ROWS = _row(2, "Overlap") + _row(3) + _row(5, "Blocks")
WHOLE_TAIL = "\nNone\n<!-- a trailing comment -->"


def test_a_whole_reply_with_three_kinds_binds_the_comment_to_its_own_overlap(
    tmp_path, capsys
):
    """The pair of the hardening proof: a bound comment passes, the same reply with the
    comment on the Related issue gives exit 1 with exactly one reason."""
    good = _reply(WHOLE_ROWS, "Blocks #5", "comment on #2 instead" + WHOLE_TAIL)
    assert _reasons(good) == [] and _reasons(good, {2, 3, 5}) == []
    assert _run(tmp_path, capsys, good) == (0, "related-issues check: ok\n")
    bad = _reply(WHOLE_ROWS, "Blocks #5", "comment on #3 instead" + WHOLE_TAIL)
    assert _reasons(bad) == [UNBOUND] and _reasons(bad, {2, 3, 5}) == [UNBOUND]
    line = bad.splitlines().index("comment on #3 instead") + 1
    assert _run(tmp_path, capsys, bad) == (
        1,
        f"related-issues check: 1 problem(s)\nline {line}: {UNBOUND}\n",
    )


def test_the_command_line_refuses_an_unbound_comment_and_prints_no_file_text(
    tmp_path, capsys
):
    desc = tmp_path / "description.md"
    desc.write_text(DESCRIPTION, encoding="utf-8")
    group = tmp_path / "group-1.json"
    group.write_text(
        json.dumps(
            [
                {"number": n, "title": text.split("\n")[0], "body": text.split("\n")[1]}
                for n, text in CANDIDATES.items()
            ]
        ),
        encoding="utf-8",
    )
    sentence = "post with the overlap stated, because only the tag rules are new"
    for line, code in (
        ("comment on #438 instead, ZZMARK-secret-words", 1),
        ("comment on #702 instead", 0),
    ):
        text = GOOD.replace(sentence, line)
        full = [
            "--file",
            str(_file(tmp_path, text)),
            "--group",
            str(group),
            "--description",
            str(desc),
        ]
        assert check.main(full) == code
        out = capsys.readouterr().out
        if code:
            n = text.splitlines().index(line) + 1
            assert out == f"related-issues check: 1 problem(s)\nline {n}: {UNBOUND}\n"
        else:
            assert out == "related-issues check: ok\n"
