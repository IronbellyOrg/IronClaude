"""The secret check: what it holds, what it sends and what it promises.

Every secret-like value is assembled at run time, so this file holds no key-shaped
string. The four form groups are a copy of the design's probe, kept here because CI
does not check out ``.dev``.
"""

from __future__ import annotations

import base64
import json
import re
from pathlib import Path

import pytest

from superclaude.cli.preflight import screen

value = "Zq7" + "mT2vLx9" + "Rb4nKp8" + "Wc3"  # made up
long_value = value * 30
pw = "pass" + "word"
tok = "to" + "ken"
up = pw.upper()
url_host = "@" + "host.example/x"
encoded = base64.b64encode(("user:" + value).encode()).decode()

CREDENTIAL = {
    "code host token": "gh" + "p_" + long_value[:36],
    "model key": "s" + "k-" + long_value[:32],
    "cloud key id": "AK" + "IA" + "Q7" * 8,
    "key block header": "-----BEGIN " + "PRIVATE KEY-----",
    "three-part web token": ".".join(["ey" + "J" + value, value, value]),
    "login in a URL": "https://" + "user:" + value + url_host,
    "password=": pw + "=" + value,
    "password:": pw + ": " + value,
    "password is": "the " + pw + " is " + value,
    "password then space": "login fails with " + pw + " " + value + " on staging",
    "assignment with :=": f"{pw} := {value}",
    "token=": tok + "=" + value,
    "key name then space": "JEV_" + "API_KEY " + value,
    "token name then space": "GITHUB_" + "TOKEN " + value,
    "PASS= suffix": "DB_" + "PASS=" + value,
    "--password value": "mytool --" + pw + " " + value,
    "bare Bearer": "Bear" + "er " + value,
    "Authorization Basic": "Authori" + "zation: Ba" + "sic " + value,
    "cookie header": "Coo" + "kie: session=" + value,
    "XML element": f"<{pw}>{value}</{pw}>",
    "XML element, long value": f"<{pw}>{long_value}</{pw}>",
    "XML element, CDATA": f"<{pw}><![CDATA[{value}]]></{pw}>",
    "XML element, cut off": f"<{pw}>{value}",
    "XML written as entities": f"&lt;{pw}&gt;{value}&lt;/{pw}&gt;",
    "XML entry with key": f'<entry key="{pw}">{value}</entry>',
    "XML name and value attributes": f'<add name="Db{pw.title()}" value="{value}" />',
    "XML name and value elements": f"<name>db.{pw}</name><value>{value}</value>",
    "XML name attribute, value element": (
        f'<setting name="Db{pw.title()}"><value>{value}</value></setting>'
    ),
    "JSON field": f'{{"{pw}": "{value}"}}',
    "JSON name and value": f'{{"name": "DB_{up}", "value": "{value}"}}',
    "JSON value on next line": f'{{"db_{pw}":\n  "{value}"}}',
    "YAML name and value": f"- name: DB_{up}\n  value: {value}",
    "value field before name": f"value: {value}\n  name: DB_{up}",
    "YAML block": f"{pw}: |\n  {value}",
    "key=value, camel case": f"dbPassword={value}",
    "connection string": f"Server=db;Uid=bot;Pwd={value};",
    "address, password only": "redis://" + ":" + value + "@10.0.0.5:6379 refuses",
    "curl -u": "curl -u " + "user:" + value + " https://host.example",
    "--user name:value": "curl --user " + "user:" + value + " https://host.example",
    "bare Basic value": "Ba" + "sic " + encoded,
    "XML pass element": f"<pass>{value}</pass>",
    "XML pass element, long value": f"<pass>{long_value}</pass>",
    "account key setting": f"AccountName=a;AccountKey={value};",
    "shared access key setting": f"SharedAccessKey={value}",
}
CLEAN = {
    "plain report": "the build fails with a timeout after the last change",
    "names a token": "Unexpected token in the parser when the file is empty",
    "tests pass": "the tests pass locally but fail in CI",
    "tests pass with a count": "tests pass: 12 of 12",
    "error code holding a word": "failed with AuthorizationPermissionMismatch",
    "generic type in code": "Promise<TokenResponse> was rejected in the parser",
    "env without a secret": "- name: LOG_LEVEL\n  value: debug",
    "-u without a login": "git push -u origin main fails",
    "the word basic": "the basic configuration fails to load",
}
UNDETECTED = {
    "bare value in a sentence": "log in as admin with " + value,
    "after the word token": "call it with " + tok + " " + value,
    "after the word pass": "the pass " + value + " is rejected",
    "glued to a short flag": "mysql -p" + value,
    "Basic value that is no login": "Ba" + "sic " + value,
    "address, key as the user": "https://" + value + url_host,
    "pass, then a colon": f"pass: {value}",
    "pass, JSON field": f'{{"pass": "{value}"}}',
    "name ending PASS, no underscore": f"DBPASS={value}",
    "--pass value": f"tool --pass {value}",
    "--token value": f"tool --{tok} {value}",
    "XML token element": f"<{tok}>{value}</{tok}>",
    "XML pwd element": f"<pwd>{value}</pwd>",
    "name and value fields, token": f'{{"name": "{tok}", "value": "{value}"}}',
}
HARMLESS_HELD = {
    "password, no value": "the " + pw + " reset email never arrives",
    "empty XML element": f"<{pw}></{pw}> fails schema validation",
    "HTML label": f'<label for="{pw}">name</label> is not shown',
    "token is": "the " + tok + " is expired",
    "--user with two numbers": "docker run --user 1000:1000 image",
}

PROMPTS = [
    json.loads(line)
    for line in (Path(__file__).parent / "fixtures" / "study_prompts.jsonl")
    .read_text(encoding="utf-8")
    .splitlines()
    if line.strip()
]

# Made-up words: none holds a word of the word rule or has a known key shape.
USER = "orchid"
WORD = "plumtree"


def _basic(login: str, coding: str = "utf-8") -> str:
    return "Ba" + "sic " + base64.b64encode(login.encode(coding)).decode()


def _lists() -> tuple[str, str]:
    """The docstring's `Held:` and `Known misses:` lists."""
    doc = screen.__doc__
    held, misses = doc.split("\nHeld:\n")[1].split("\nKnown misses:\n")
    return held, misses


def _line(block: str, start: str) -> str:
    (found,) = [line for line in block.splitlines() if line.startswith(start)]
    return found


@pytest.mark.parametrize("text", CREDENTIAL.values(), ids=CREDENTIAL.keys())
def test_every_credential_form_is_held(text: str) -> None:
    assert screen.secret_like(text) is True


@pytest.mark.parametrize("text", HARMLESS_HELD.values(), ids=HARMLESS_HELD.keys())
def test_every_harmless_held_form_is_held(text: str) -> None:
    assert screen.secret_like(text) is True


@pytest.mark.parametrize("text", CLEAN.values(), ids=CLEAN.keys())
def test_every_clean_form_is_sent(text: str) -> None:
    assert screen.secret_like(text) is False


@pytest.mark.parametrize("text", UNDETECTED.values(), ids=UNDETECTED.keys())
def test_every_known_miss_is_sent(text: str) -> None:
    assert screen.secret_like(text) is False


@pytest.mark.parametrize("row", PROMPTS, ids=[row["id"] for row in PROMPTS])
def test_no_study_prompt_is_held(row: dict) -> None:
    assert screen.secret_like(row["text"]) is False


def test_the_study_fixture_holds_thirty_prompts() -> None:
    assert len(PROMPTS) == 30
    assert all(set(row) == {"id", "text", "source"} for row in PROMPTS)


def test_address_password_holding_a_slash_is_held() -> None:  # R4-7
    text = "redis://" + ":" + "plum/tree" + "@cachehost refuses"
    assert not re.search(r"://:[^/\s@]+@", text)
    assert screen.secret_like(text) is True


@pytest.mark.parametrize(
    "text",
    [
        "curl -su " + USER + ":" + WORD + " https://host.example",
        "curl -u" + USER + ":" + WORD + " https://host.example",
    ],
    ids=["short-flag group", "glued"],
)
def test_short_flag_logins_are_held(text: str) -> None:  # R4-8
    design = r"(?<![\w-])(?:-u|--user)(?:=|[ \t]+)[^\s:]+:\S"
    assert not re.search(design, text, re.IGNORECASE)
    assert screen.secret_like(text) is True


def test_git_push_u_is_sent() -> None:  # R4-8
    assert screen.secret_like("git push -u origin main fails") is False


def test_xml_element_promise_is_as_narrow_as_the_pattern() -> None:  # R4-9
    held, misses = _lists()
    line = _line(held, "- An XML element")
    assert "at most 200 characters" in line
    assert "no `<`" in line
    assert "/>" in line
    for clause in (
        "more than 200 characters",
        "with `/>` or `<` inside an attribute after `pass`",
        "An element value (a CDATA value included) whose first character other than "
        "white space is `<`",
        "whose first `<` does not begin `</`",
        "A CDATA value that starts with white space",
    ):
        assert clause in misses


def test_the_text_limit_counts_the_cdata_close() -> None:  # R4-9
    def cdata(length: int) -> str:
        return "<Pass><![CDATA[" + "a" * length + "]]></Pass>"

    held, _ = _lists()
    assert "the closing `]]>` of a CDATA value counts" in _line(
        held, "- An XML element"
    )
    assert screen.secret_like(cdata(1998)) is True
    assert screen.secret_like(cdata(2000)) is False


@pytest.mark.parametrize(
    "text",
    [
        "<pass " + "a" * 201 + ">" + WORD + "</pass>",
        "<" + "a" * 201 + " pass>" + WORD + "</pass>",
        "<Pass><" + WORD + "></Pass>",
        "<Pass>" + WORD + "<br/></Pass>",
        "<Pass><![CDATA[<" + WORD + "]]></Pass>",
        "<Pass><![CDATA[ " + WORD + "]]></Pass>",
        '<Pass note="a/>b">' + WORD + "</Pass>",
    ],
    ids=[
        "200 after",
        "200 before",
        "value starts with <",
        "first < does not close",
        "CDATA starts with <",
        "CDATA starts with space",
        "/> in an attribute",
    ],
)
def test_xml_forms_outside_the_promise_are_sent(text: str) -> None:  # R4-9
    assert screen.secret_like(text) is False


def test_basic_login_with_a_non_ascii_password_is_held() -> None:  # R4-10
    assert screen.secret_like(_basic(USER + ":plüm")) is True


@pytest.mark.parametrize(
    "text",
    [_basic("ab:cd"), _basic(USER + ":plüm", "latin-1")],
    ids=["five bytes", "Latin-1"],
)
def test_basic_forms_outside_the_promise_are_sent(text: str) -> None:  # R4-10
    assert screen.secret_like(text) is False


def test_basic_known_misses_are_named() -> None:  # R4-10
    _, misses = _lists()
    assert "under six bytes" in misses
    assert "other than UTF-8" in misses


@pytest.mark.parametrize("glue", ["x", "_", "7"])
def test_basic_inside_another_word_is_sent(glue: str) -> None:
    text = glue + _basic(USER + ":" + WORD)
    assert screen.secret_like(text) is False
    held, _ = _lists()
    assert "not right after a letter, digit or `_`" in _line(held, "- `Basic`")


@pytest.mark.parametrize(
    ("name", "text"),
    [
        ("element", "<Pass>" + WORD + "</Pass>"),
        ("keyset", '{"account' + 'Key": "' + WORD + '"}'),
        ("keyset", "Account" + "Key=" + WORD),
    ],
    ids=["Pass element", "quoted accountKey", "AccountKey setting"],
)
def test_the_patterns_ignore_case(name: str, text: str) -> None:  # R4-11
    assert not re.search(screen.PATTERNS[name].pattern, text)
    assert screen.secret_like(text) is True


def test_a_group_with_a_digit_is_held() -> None:
    text = "curl -4su " + USER + ":" + WORD + " https://host.example"
    assert screen.secret_like(text) is True


@pytest.mark.parametrize(
    ("text", "named"),
    [
        ("redis://" + ":@" + WORD + "@cachehost", "starts with `@`"),
        (
            "send Ba" + "sic\n" + _basic(USER + ":" + WORD)[6:],
            "`Basic` value on the line after",
        ),
        ("curl -u\n" + USER + ":" + WORD, "on the line after the flag"),
        ('<a note="x>y" pass>' + WORD + "</a>", "`>` inside an attribute before"),
    ],
    ids=[
        "password starts with @",
        "Basic value on the next line",
        "login on the next line",
        "> before pass",
    ],
)
def test_forms_at_the_edges(text: str, named: str) -> None:
    assert screen.secret_like(text) is False
    _, misses = _lists()
    assert named in misses


@pytest.mark.parametrize(
    ("text", "named"),
    [
        (
            "curl -u :" + WORD + " https://host.example",
            "`-u` login with an empty user name",
        ),
        ("curl -u " + WORD + ": https://host.example", "an empty password"),
    ],
    ids=["empty user name", "empty password"],
)
def test_a_login_needs_both_parts(text: str, named: str) -> None:
    assert screen.secret_like(text) is False
    held, misses = _lists()
    assert _line(held, "- `-u`").count("at least one character") == 2
    assert named in misses


def test_the_marker_is_never_written_out(
    capsys: pytest.CaptureFixture[str], caplog: pytest.LogCaptureFixture
) -> None:
    marker = "marker" + "Qx81"
    result = screen.secret_like(pw + "=" + marker)
    captured = capsys.readouterr()
    assert result is True
    assert marker not in captured.out + captured.err + caplog.text
    assert captured.out + captured.err == ""
