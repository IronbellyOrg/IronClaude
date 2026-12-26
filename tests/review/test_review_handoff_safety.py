"""Tests for the /sc:handoff secret safety wrapper.

No complete secret literal lives in this file: every token is built at test
time from a prefix literal plus a random suffix.
"""

from __future__ import annotations

import inspect
import json
import re
import secrets
import string
import time

import pytest

from superclaude.cli.audit.credential_scanner import REDACTION_MARKER, scan_content
from superclaude.cli.review.handoff import safety
from superclaude.cli.review.handoff.safety import (
    EXTRA_PATTERNS,
    UNSCANNABLE_MARKER,
    redact_text,
    scan_json_line,
)

ALNUM = string.ascii_letters + string.digits
UPPER = string.ascii_uppercase + string.digits


def rand(n: int, alphabet: str = ALNUM) -> str:
    return "".join(secrets.choice(alphabet) for _ in range(n))


def _pem(kind: str = "PRIVATE KEY") -> str:
    return f"-----BEGIN {kind}-----\n{rand(64)}\n{rand(64)}\n-----END {kind}-----"


def _filled(template: str, value: str) -> tuple[str, str]:
    return f"note {template.format(v=value)} end", value


# pattern name -> builder returning (text holding the token, secret part)
def _case(prefix: str, suffix: str, tail: str = "") -> tuple[str, str]:
    return f"note {prefix}{suffix}{tail} end", suffix


CASES = {
    "aws_access_key": lambda: _case("AKIA", rand(16, UPPER)),
    "aws_secret_key": lambda: _case("aws_secret_access_key=", rand(40)),
    "github_token": lambda: _case("ghs_", rand(40)),
    "github_classic_token": lambda: _case("ghp_", rand(36)),
    "generic_api_key": lambda: _case("api_key=", rand(24)),
    "generic_token": lambda: _case("token=", rand(24)),
    "generic_password": lambda: _case("password=", rand(12)),
    "private_key": lambda: (f"a\n{_pem()}\nb", "-----BEGIN"),
    "slack_token": lambda: _case("xoxb-", rand(14, string.digits)),
    "stripe_key": lambda: _case("sk_live_", rand(26)),
    "openai_style_key": lambda: _case("sk-proj-", rand(40)),
    "google_api_key": lambda: _case("AIza", rand(35, ALNUM + "_-")),
    "jwt": lambda: _case("eyJ", f"{rand(12)}.eyJ{rand(12)}.{rand(16)}"),
    "bearer_header": lambda: _case("Authorization: Bearer ", rand(32)),
    "url_credentials": lambda: _case("postgres://user:", rand(14), "@db.internal"),
    "private_key_field": lambda: _case('"private_key": "', rand(40), '"'),
    "secret_assignment": lambda: _filled("secret={v}", rand(40)),
}


def test_cases_cover_every_pattern():
    both = [*safety._PATTERNS, *safety._LAST_PASS_PATTERNS]
    names = {name for name, _pat, _shared in both} | {"private_key"}
    assert set(CASES) == names
    assert len(EXTRA_PATTERNS) == 6


@pytest.mark.parametrize("name", sorted(CASES))
def test_every_pattern_redacts_and_reports_no_matched_text(name, capsys):
    text, secret_part = CASES[name]()
    result = redact_text(text, source_label="src.jsonl")
    assert secret_part not in result.text
    assert REDACTION_MARKER in result.text
    assert result.hits[name] >= 1
    last_line = text.count("\n") + 1
    assert all(
        h.label == "src.jsonl" and 1 <= h.line <= last_line for h in result.reports
    )
    shown = repr(result) + str(result.hits) + repr(result.reports)
    assert secret_part not in shown
    assert text not in shown
    out = capsys.readouterr()
    assert out.out == "" and out.err == ""


def test_placeholder_nearby_does_not_exempt_a_real_token():
    token = "ghp_" + rand(36)
    text = f"{token}.....os.getenv('X')"  # 5 characters apart, one string
    assert scan_content("x", text).real_secret_count == 0  # the old scanner misses it
    result = redact_text(text, source_label="t")
    assert token not in result.text
    assert result.hits["github_token"] == 1
    assert result.text.endswith("os.getenv('X')")


@pytest.mark.parametrize(
    "text",
    [
        "api_key=${API_KEY}",
        "password=${DB_PASSWORD}",
        "password=changeme",
        "token: xxxxxxxxxxxxxxxxxxxxxxxx",
        "secret=${APP_SECRET}",
        "passphrase={v}".format(v="changeme"),
        'api_key = "${API_KEY}"',
        'token: "{v}"'.format(v="<YOUR_TOKEN>"),
    ],
)
def test_proven_placeholder_values_are_exempt(text):
    result = redact_text(text, source_label="t")
    assert result.text == text
    assert not result.hits


def test_placeholder_exemption_is_per_match_not_per_line():
    token = "ghp_" + rand(36)
    result = redact_text(f"password=${{DB_PASSWORD}} then {token}", source_label="t")
    assert "password=${DB_PASSWORD}" in result.text
    assert token not in result.text


def test_two_tokens_of_one_pattern_are_both_redacted():
    a, b = "ghp_" + rand(36), "ghp_" + rand(36)
    result = redact_text(f"first {a} second {b}", source_label="t")
    assert a not in result.text and b not in result.text
    assert result.hits["github_token"] == 2
    assert result.text.count(REDACTION_MARKER) == 2


def test_report_carries_line_number_of_the_match():
    token = "ghp_" + rand(36)
    result = redact_text(f"one\ntwo\nthree {token}", source_label="f.txt")
    assert [(h.pattern, h.label, h.line) for h in result.reports][0] == (
        "github_token",
        "f.txt",
        3,
    )


@pytest.mark.parametrize(
    "kind", ["PRIVATE KEY", "RSA PRIVATE KEY", "OPENSSH PRIVATE KEY"]
)
def test_private_key_block_is_suppressed_whole(kind):
    pem = _pem(kind)
    body = pem.splitlines()[1]
    result = redact_text(f"before\n{pem}\nafter", source_label="t")
    assert body not in result.text
    assert "BEGIN" not in result.text and "END" not in result.text
    assert result.text.startswith("before\n") and result.text.endswith("\nafter")
    assert result.hits["private_key"] == 1


def test_private_key_without_close_suppresses_the_rest():
    result = redact_text(
        f"keep\n-----BEGIN PRIVATE KEY-----\n{rand(64)}\nlost", source_label="t"
    )
    assert result.text == f"keep\n{REDACTION_MARKER}"


def test_stuck_text_becomes_unscannable_after_three_passes(monkeypatch):
    marker_pattern = re.compile(re.escape(REDACTION_MARKER))
    monkeypatch.setattr(
        safety, "_PATTERNS", [*safety._PATTERNS, ("stuck", marker_pattern, False)]
    )
    calls = []
    real = safety._find_spans
    monkeypatch.setattr(safety, "_find_spans", lambda t: calls.append(t) or real(t))
    result = redact_text("ghp_" + rand(36), source_label="t")
    assert result.text == UNSCANNABLE_MARKER
    assert len(calls) == safety.MAX_PASSES + 1  # 3 scan-redact passes, 1 check


def test_clean_text_is_returned_unchanged_in_one_scan():
    result = redact_text(
        "nothing secret here\nsk-short, risk-assessment", source_label="t"
    )
    assert result.text == "nothing secret here\nsk-short, risk-assessment"
    assert not result.hits and not result.reports


def test_redact_text_rejects_non_text_without_echoing_it():
    secret = ("ghp_" + rand(36)).encode()
    with pytest.raises(TypeError) as exc:
        redact_text(secret, source_label="t")  # type: ignore[arg-type]
    assert secret.decode() not in str(exc.value)


def test_module_does_not_use_the_scanner_scan_function_or_to_dict():
    source = inspect.getsource(safety)
    assert "scan_content" not in source
    assert "to_dict" not in source


# --- JSON records -----------------------------------------------------------


def test_json_record_with_canary_yields_redacted_line_and_hit_count():
    canary = "ghp_" + rand(36)
    record = {
        "type": "assistant",
        "message": {"content": [{"type": "text", "text": f"use {canary} please"}]},
    }
    result = scan_json_line(json.dumps(record), source_label="log", line_number=7)
    assert canary not in result.text
    assert canary not in repr(result)
    assert sum(result.hits.values()) >= 1
    assert result.hits["github_token"] == 1
    assert result.reports and {h.line for h in result.reports} == {7}
    parsed = json.loads(result.text)
    assert parsed["message"]["content"][0]["text"] == f"use {REDACTION_MARKER} please"


def test_json_placeholder_word_elsewhere_in_record_does_not_hide_a_token():
    canary = "AKIA" + rand(16, UPPER)
    record = {"a": "see os.getenv( and ${HOME}", "b": f"id {canary}", "c": canary}
    result = scan_json_line(json.dumps(record))
    assert canary not in result.text
    assert result.hits["aws_access_key"] == 2


def test_json_escaped_token_is_found_after_decoding():
    suffix = rand(36)
    raw = '{"text": "\\u0067hp_' + suffix + '"}'  # \u0067 is "g"
    assert suffix in raw  # a raw-line scan would not see the token
    result = scan_json_line(raw)
    assert suffix not in result.text
    assert result.hits["github_token"] == 1


@pytest.mark.parametrize(
    "key",
    [
        "api_key",
        "Authorization",
        "client_secret",
        "DB_PASSWORD",
        "refresh_token",
        "credentials",
        "passphrase",
        "passwd",
        "PWD",
        "apikey",
        "api-key",
    ],
)
def test_json_key_deny_list_replaces_the_whole_value(key):
    value = {"nested": ["harmless words", 12]}
    result = scan_json_line(json.dumps({key: value, "keep": "ok"}))
    parsed = json.loads(result.text)
    assert parsed[key] == REDACTION_MARKER
    assert parsed["keep"] == "ok"
    assert result.hits[safety.KEY_DENY_NAME] == 1
    assert "harmless" not in result.text


def test_json_key_that_is_itself_a_secret_is_redacted():
    canary = "ghp_" + rand(36)
    result = scan_json_line(json.dumps({canary: 1, "other": 2}))
    assert canary not in result.text
    assert json.loads(result.text)[REDACTION_MARKER] == 1


def test_json_colliding_redacted_keys_keep_both_values():
    keys = ["ghp_" + rand(36), "ghp_" + rand(36)]
    result = scan_json_line(json.dumps({keys[0]: 1, keys[1]: 2}))
    assert sorted(json.loads(result.text).values()) == [1, 2]


def test_json_line_that_is_not_json_is_redacted_as_text():
    canary = "ghp_" + rand(36)
    result = scan_json_line(f"not json {canary}", line_number=4)
    assert canary not in result.text
    assert result.hits["github_token"] == 1
    assert result.reports[0].line == 4


def test_json_too_deep_falls_back_to_text_redaction():
    canary = "ghp_" + rand(36)
    line = "[" * 3000 + json.dumps(canary) + "]" * 3000
    result = scan_json_line(line)
    assert canary not in result.text


def test_json_scalars_pass_through():
    assert json.loads(scan_json_line('{"n": 3, "b": true, "z": null}').text) == {
        "n": 3,
        "b": True,
        "z": None,
    }


# --- issue 1930: assignment forms removed by the last pass -------------------
#
# Every text is built at test time. A form is a template whose whole value part
# is the placeholder {v}; no source line here may match a cleaner pattern.

LETTERS = string.ascii_letters
LOWER = string.ascii_lowercase
NEW = "secret_assignment"
N_LONG = 200_000

SIX_FORMS = [
    'api_key = "{v}"',
    '"api_key": "{v}"',
    "AWS_SECRET_ACCESS_KEY={v}",
    "secret={v}",
    "passphrase={v}",
    'token: "{v}"',
]
JOINED_PREFIXES = ["accessToken='{v}'", 'clientSecret: "{v}"', "apiKey={v}"]
VARIATION_NAMES = ["password", "passwd", "pwd", "token", "api-key", "apikey"]
SHORT_RULE_NAMES = ["token", "api-key", "apikey", "api_key", "secret", "passphrase"]
HEADS = [("secret", "="), ("token", ": ")]
C2_FIRST = 'pwd=token: "{v}"'
C2_PLAIN = ["pwd=ab secret={v}", 'password=x token: "{v}" tail']
UNCHANGED = [
    "the token: authentication is checked first",
    "secret: nobody knows it",
    "max_tokens=4096",
    '"input_tokens": 12345678',
    "the tokenizer = fast",
    "token = get_token()",
    "password policy: rotate every quarter",
    "a passphrase is a longer password",
    "token_count = 12345678",
    "token == expected_value_1",
    "- api token: (observed) [L5]",
    "token: [REDACTED]",
    "secret=[REDACTED]",
    'token: "[REDACTED]"',
    '{"api_key":"[REDACTED]"}',
    "token: src/auth.py:42",
    "token: 12:30:45",
    "see the token: https://auth.example.com/docs/v2 for details",
    "token = os.environ.get(NAME1234)",
    "token=`get_token()`",
    "Token::new(something1)",
    "token := abcdefgh1",
    "**Token:** see the notes",
]
KEEPS_TODAY = [
    ("password={v}", 12, "generic_password"),
    ("DB_PASSWORD={v}", 12, "generic_password"),
    ("api_key={v}", 24, "generic_api_key"),
    ("token={v}", 24, "generic_token"),
]

# (text, generated values, kind): "same" comes back unchanged with no hits,
# "gone" loses every value, "new1" also counts exactly one last-pass hit,
# "other" is asserted by its own test.
Case = tuple[str, list[str], str]


def val(n: int = 11) -> str:
    """n letters plus one digit; starts with a letter."""
    return rand(n, LETTERS) + "7"


def clean(text: str) -> safety.RedactResult:
    return redact_text(text, source_label="t")


def today(text: str) -> safety.RedactResult:
    return safety._redact(text, "t", None)


def _check(case: Case) -> None:
    text, values, kind = case
    result = clean(text)
    if kind == "same":
        assert result.text == text
        assert not result.hits
        return
    assert all(v not in result.text for v in values)
    if kind == "new1":
        assert result.hits == {NEW: 1}


def _six_forms() -> list[Case]:
    out = []
    for template in SIX_FORMS:
        v = rand(40)
        out.append((template.format(v=v), [v], "new1"))
    return out


def _variations() -> list[Case]:
    out = []
    for name in VARIATION_NAMES:
        for prefix in ("", "DB_", "GITHUB_"):
            shown = (prefix + name).upper() if prefix else name
            for nq in ("", '"'):
                for sep in ("=", ":"):
                    for sp in ("", " "):
                        for vq in ("", '"', "'"):
                            values = [rand(11) + "7"]
                            if sep == ":" and not vq:
                                values.append(rand(20, LETTERS))
                            for v in values:
                                text = f"{nq}{shown}{nq}{sp}{sep}{sp}{vq}{v}{vq}"
                                out.append((text, [v], "gone"))
    return out


def _joined_prefixes() -> list[Case]:
    out = []
    for template in JOINED_PREFIXES:
        v = rand(40)
        out.append((template.format(v=v), [v], "gone"))
    return out


def _short_value_rule() -> list[Case]:
    out = []
    for name in SHORT_RULE_NAMES:
        for v, kind in (
            (rand(12, LETTERS), "same"),  # known limit (a)
            (val(), "gone"),
            (rand(20, LETTERS), "gone"),
        ):
            out.append(("{k}: {v}".format(k=name, v=v), [v], kind))
    return out


def _quote_characters() -> list[Case]:
    out = []
    for name, sep in (("passphrase", "="), ("secret", ":")):
        a, b = rand(2, LOWER), rand(9, LOWER)
        v = a + "'" + b
        out.append(('{k}{s}"{v}"'.format(k=name, s=sep, v=v), [v, b], "new1"))
        a, b = rand(6, LOWER), rand(6, LOWER)
        v = a + "'" + b
        out.append(('{k}{s}"{v}"'.format(k=name, s=sep, v=v), [v, a, b], "new1"))
        v = a + '"' + b
        out.append(("{k}{s}'{v}'".format(k=name, s=sep, v=v), [v, a, b], "new1"))
    for quote in ('"', "'"):
        words = [rand(5, LOWER) for _ in range(4)]
        v = " ".join(words)
        text = "{k} = {q}{v}{q}".format(k="passphrase", q=quote, v=v)
        out.append((text, [v, *words], "gone"))
    return out


def _neighbours() -> list[Case]:
    out = []
    pairs = "&a=1&b=2&c=3&d=4&e=5&f=6&g=7&h=8&i=9"
    for name, sep in HEADS:
        head = name + sep
        bare_sep = sep.strip()
        for tail in (")", "}", "]", "`"):
            v = val()
            out.append((head + v + tail, [v], "gone"))
        for sign in (")", ",", "\\"):
            v, four = val(), rand(4, LOWER)
            out.append((head + v + sign + four, [v, four], "gone"))
        v = val()
        out.append((head + "`" + v + "`", [v], "gone"))
        v = val()
        out.append(("`" + name + "`" + sep + v, [v], "gone"))
        v = val()
        out.append(("**" + name.title() + bare_sep + "** " + v, [v], "gone"))
        v = val()
        out.append(("**" + name + "**" + sep + v, [v], "gone"))
        v = val()
        out.append((head + v + pairs, [v], "gone"))
    return out


def _signs_after_a_colon() -> list[Case]:
    out = []
    for name in ("secret", "passphrase"):
        for sign in "!&":
            a, b = rand(6, LOWER), rand(5, LOWER) + "7"
            v = a + sign + b
            out.append(("{k}: {v}".format(k=name, v=v), [v, a, b], "gone"))
    return out


def _markers() -> list[Case]:
    quoted = 'token: "{v}"'
    bearer = "Bearer " + REDACTION_MARKER
    out = [
        (quoted.format(v=" " + REDACTION_MARKER), [], "same"),
        (quoted.format(v=REDACTION_MARKER + " " + REDACTION_MARKER), [], "same"),
        (quoted.format(v=bearer), [], "same"),
        (quoted.format(v=bearer + "."), [], "same"),
        (quoted.format(v=UNSCANNABLE_MARKER), [], "same"),
        ("secret={v}".format(v=UNSCANNABLE_MARKER), [], "same"),
        (json.dumps({"api_key": bearer}), [], "same"),
    ]
    v = rand(14, LETTERS)
    out.append((quoted.format(v=v + " " + REDACTION_MARKER), [v], "new1"))
    v = rand(14, LETTERS)
    out.append((quoted.format(v=REDACTION_MARKER + " " + v), [v], "new1"))
    return out


def _limits_that_stay_whole() -> list[Case]:
    bare = "secret={v}"
    v = val()
    groups = "-".join((v[:4], v[4:8], v[8:]))
    letters = rand(30, LETTERS)
    out = [
        ("secret: {v}".format(v="pass:" + v), [v], "same"),  # (b)
        ("secret: {v}".format(v=v + ":xyz"), [v], "same"),  # (b)
        (bare.format(v=v + "(efgh)"), [v], "same"),  # (c)
        ('secret = "{v}"'.format(v='ab\\"' + v), [v], "same"),  # (d) early
        (bare.format(v='ab"' + v), [v], "same"),  # (f) early
        (bare.format(v="ab`" + v), [v], "same"),  # (f) early
        (bare.format(v="changeme-" + groups), [v], "same"),  # (h)
        (bare.format(v=rand(7)), [], "same"),  # (e)
        ("secret=\n{v}".format(v=letters), [letters], "same"),  # (j)
        ("passphrase: \n{v}".format(v=letters), [letters], "same"),  # (j)
        (bare.format(v=REDACTION_MARKER + letters), [letters], "same"),  # (k)
    ]
    out += [(bare.format(v=sign + v), [v], "same") for sign in "=>~"]  # (g)
    return out


def _limits_that_keep_a_part() -> list[tuple[str, str, str]]:
    """(text, removed part, part that stays): the later case of (d) and of (f)."""
    out = []
    for template, joint in (
        ('secret = "{v}"', '\\"'),
        ("secret={v}", '"'),
        ("secret={v}", "`"),
    ):
        v, w = val(), rand(8, LOWER)
        out.append((template.format(v=v + joint + w), v, w))
    return out


def _cut_in_part_today() -> list[tuple[str, str, str, str]]:
    """Limit (i): (text, today's pattern name, removed part, part that stays)."""
    a, b = rand(24, LETTERS), "!" + rand(6, LOWER)
    c, d = rand(12, LETTERS), rand(8, LOWER)
    value = val()
    return [
        ("token={v}".format(v=a + b), "generic_token", a, b),
        ("password={v}".format(v=c + '"' + d), "generic_password", c, d),
        (
            'pwd={k}: "{v}"'.format(k="api_" + "key", v=value),
            "generic_password",
            "",
            value,
        ),
    ]


def _over_removals() -> list[Case]:
    return [
        ("token={v}".format(v="auth_" + "token,"), [], "new1"),
        ("Client(api_key={v})".format(v="settings." + "API_KEY"), [], "new1"),
        ("def f(token={v}):".format(v="DEFAULT_" + "TOKEN"), [], "new1"),
        ("token={v}".format(v="src/auth.py:42"), [], "new1"),
        ("token: {v}".format(v="issue#1930"), [], "new1"),
        ("token: {v}".format(v="src/auth/handler2.py"), [], "new1"),
        ("token: {v}".format(v="*" * 20), [], "new1"),
    ]


def _closing_quote_text() -> str:
    return 'Fixed the "Invalid token:"{v}"auth.py"'.format(v=" error in ")


def _apostrophe_text() -> str:
    return '{{"a":"run secret=\'{v}\'s done"}}'.format(v='","b":"ok","c":"it')


def _json_escape_text(word: str) -> str:
    return json.dumps("export API_KEY=${API_KEY}\n" + word)


def _c1_text(value: str) -> str:
    return '{k}="see password=""private_key": "zzz"{v}'.format(k="sec" + "ret", v=value)


def _c2_texts(value: str) -> list[str]:
    return [
        *(template.format(v=value) for template in C2_PLAIN),
        "pwd={k}={v}".format(k="sec" + "ret", v=value),
        'pwd={k}: "{v}"'.format(k="api_" + "key", v=value),
    ]


def _placeholders() -> list[Case]:
    your_key, your_token = "<YOUR_API_KEY>", "<YOUR_TOKEN>"
    texts = [
        "secret=${APP_SECRET}",
        "passphrase={v}".format(v="changeme"),
        'api_key = "${API_KEY}"',
        'token: "{v}"'.format(v=your_token),
        "export API_KEY=${API_KEY};",
        "Set API_KEY={v}.".format(v=your_key),
        "secret=${APP_SECRET},",
        "(api_key=${API_KEY})",
        "token={v};".format(v="process.env.API_TOKEN"),
        "[token=${GH_TOKEN}]",
        "passphrase={v}.".format(v="changeme"),
        "secret={v},".format(v="x" * 12),
        "api_key={v})".format(v="your_key"),
        "{token=${GH_TOKEN}}",
        "?api_key=${API_KEY}&page=2",
        "Set API_KEY={v}?".format(v=your_key),
        "secret: ${APP_SECRET}}",
        "token=${GH_TOKEN}:",
        _json_escape_text("make test"),
        json.dumps('run "export API_KEY=${API_KEY}"'),
    ]
    return [(text, [], "same") for text in texts]


def _values_after_a_placeholder() -> list[Case]:
    out = []
    for template, lead in (
        ("secret={v},", ""),
        ("secret=${{APP_SECRET}}{v},", ""),
        ("secret={v}.", "changeme"),
        ("secret={v}", "changeme!"),
        ("token=${{GH_TOKEN}}&x={v}", ""),
        ("secret={v}", "xxx"),
        ("secret=${{A}}/{v}", ""),
        ("token: {v}", "<YOUR_TOKEN>-"),
    ):
        v = val()
        out.append((template.format(v=lead + v), [v], "new1"))
    return out


def _all_texts() -> list[tuple[str, list[str]]]:
    cases: list[Case] = [
        *_six_forms(),
        *_variations(),
        *_joined_prefixes(),
        *_short_value_rule(),
        *_quote_characters(),
        *_neighbours(),
        *_signs_after_a_colon(),
        *_markers(),
        *_limits_that_stay_whole(),
        *_over_removals(),
        *_placeholders(),
        *_values_after_a_placeholder(),
    ]
    out = [(text, values) for text, values, _kind in cases]
    out += [(text, [gone, kept]) for text, gone, kept in _limits_that_keep_a_part()]
    out += [(text, [gone, kept]) for text, _name, gone, kept in _cut_in_part_today()]
    out += [(text, []) for text in UNCHANGED]
    out += [(_closing_quote_text(), []), (_apostrophe_text(), [])]
    out += [(_json_escape_text(rand(n, LOWER)), []) for n in (6, 7)]
    value = rand(9, LETTERS) + "7"
    out += [(_c1_text(value), [value]), (C2_FIRST.format(v=value), [value])]
    out += [(text, [value]) for text in _c2_texts(value)]
    for template, size, _name in KEEPS_TODAY:
        v = rand(size)
        out.append((template.format(v=v), [v]))
    return out


@pytest.mark.parametrize("template", SIX_FORMS)
def test_each_reported_form_loses_its_value(template):
    v = rand(40)
    result = clean(template.format(v=v))
    assert v not in result.text
    assert REDACTION_MARKER in result.text
    assert result.hits == {NEW: 1}


def test_the_variations_all_lose_their_value():
    cases = _variations()
    assert len(cases) == 504
    missed = [
        n for n, (text, values, _k) in enumerate(cases) if values[0] in clean(text).text
    ]
    assert missed == []


@pytest.mark.parametrize(
    "build",
    [
        _joined_prefixes,
        _short_value_rule,
        _quote_characters,
        _neighbours,
        _signs_after_a_colon,
        _markers,
        _over_removals,
        _values_after_a_placeholder,
    ],
)
def test_the_values_each_rule_removes(build):
    for case in build():
        if case[2] != "same":
            _check(case)


@pytest.mark.parametrize(
    "build", [_short_value_rule, _markers, _limits_that_stay_whole]
)
def test_the_texts_each_rule_leaves_unchanged(build):
    cases = [case for case in build() if case[2] == "same"]
    assert cases
    for case in cases:
        _check(case)


def test_a_limit_that_keeps_a_part_removes_only_the_part_before_the_quote():
    for text, gone, kept in _limits_that_keep_a_part():
        result = clean(text)
        assert result.hits == {NEW: 1}
        assert gone not in result.text
        assert kept in result.text


def test_a_value_cut_in_part_today_keeps_its_tail_as_today():
    for text, name, gone, kept in _cut_in_part_today():
        result = clean(text)
        assert result.hits == {name: 1}
        assert gone not in result.text or not gone
        assert kept in result.text
        assert result.text == today(text).text


def test_a_closing_quote_read_as_an_opening_quote_is_accepted_over_removal():
    result = clean(_closing_quote_text())
    assert result.hits == {NEW: 1}
    assert " error in " not in result.text
    assert '"auth.py"' in result.text


def test_a_single_quoted_value_may_run_across_double_quotes():
    result = clean(_apostrophe_text())
    assert result.hits == {NEW: 1}
    assert '"b"' not in result.text


def test_a_placeholder_before_a_json_line_break_escape_and_a_short_word_stays():
    short = _json_escape_text(rand(6, LOWER))
    result = clean(short)
    assert result.text == short and not result.hits


def test_a_placeholder_before_a_json_line_break_escape_and_a_long_word_is_removed():
    assert clean(_json_escape_text(rand(7, LOWER))).hits == {NEW: 1}


def test_c1_a_value_inside_a_span_of_todays_cleaner_gives_todays_result():
    value = rand(9, LETTERS) + "7"
    text = _c1_text(value)
    result, before = clean(text), today(text)
    assert result.text == before.text
    assert result.hits == before.hits == {"private_key_field": 1, "generic_password": 1}
    assert value not in result.text


def test_c2_a_cleaned_text_is_stable():
    value = val()
    result = clean(C2_FIRST.format(v=value))
    assert result.hits == {NEW: 1, "generic_password": 1}
    assert value not in result.text
    again = clean(result.text)
    assert not again.hits and again.text == result.text


@pytest.mark.parametrize("index", range(4))
def test_c2_a_second_cleaning_finds_nothing(index):
    result = clean(_c2_texts(val())[index])
    again = clean(result.text)
    assert not again.hits and again.text == result.text


def test_c5_never_fewer_hits_than_today_and_always_stable():
    for text, values in _all_texts():
        result, before = clean(text), today(text)
        assert all(result.hits[name] >= count for name, count in before.hits.items())
        assert all(v not in result.text for v in values if v not in before.text)
        again = clean(result.text)
        assert not again.hits and again.text == result.text


def _count_todays_cleaner(monkeypatch) -> list[int]:
    calls: list[int] = []
    real = safety._redact
    monkeypatch.setattr(safety, "_redact", lambda *args: calls.append(1) or real(*args))
    return calls


def test_a_last_pass_that_never_settles_becomes_unscannable(monkeypatch):
    stuck = ("stuck", re.compile(re.escape(REDACTION_MARKER)), False)
    monkeypatch.setattr(
        safety, "_LAST_PASS_PATTERNS", [*safety._LAST_PASS_PATTERNS, stuck]
    )
    calls = _count_todays_cleaner(monkeypatch)
    result = clean("secret={v}".format(v=rand(40)))
    assert result.text == UNSCANNABLE_MARKER
    assert len(calls) == safety.MAX_PASSES + 1


@pytest.mark.parametrize(
    ("template", "size", "runs"),
    [("nothing secret here", 0, 1), ("password={v}", 12, 1), ("secret={v}", 12, 2)],
)
def test_c6_todays_cleaner_runs_again_only_after_a_last_pass_hit(
    template, size, runs, monkeypatch
):
    calls = _count_todays_cleaner(monkeypatch)
    clean(template.format(v=rand(size)))
    assert len(calls) == runs


@pytest.mark.parametrize(
    "text",
    [
        "password=${DB_PASSWORD};",
        "pwd={v},".format(v="changeme"),
        "password=${DB_PASSWORD}}",
    ],
)
def test_todays_password_rule_is_unchanged(text):
    assert clean(text).hits == {"generic_password": 1}


def test_a_value_todays_api_key_rule_removes_is_not_counted_twice():
    v = val()
    result = clean("api_key={v}".format(v="your_key_" + v))
    assert v not in result.text
    assert result.hits == {"generic_api_key": 1}


@pytest.mark.parametrize("case", _placeholders()[4:], ids=lambda case: None)
def test_a_placeholder_with_a_sign_after_it_stays(case):
    _check(case)


@pytest.mark.parametrize("text", UNCHANGED)
def test_ordinary_text_next_to_a_keyword_is_unchanged(text):
    _check((text, [], "same"))


@pytest.mark.parametrize(("template", "size", "name"), KEEPS_TODAY)
def test_text_matched_today_keeps_todays_result(template, size, name):
    result = clean(template.format(v=rand(size)))
    assert result.hits == {name: 1}
    assert result.text.count(REDACTION_MARKER) == 1


def test_raw_json_text_is_cleaned_as_plain_text():
    v = rand(40)
    raw = json.dumps({"note": SIX_FORMS[0].format(v=v)})
    assert v not in clean(raw).text
    kept = json.dumps({"note": 'token: "[REDACTED]"'})
    result = clean(kept)
    assert result.text == kept and not result.hits


def test_the_json_record_path_runs_the_last_pass_too():
    v = rand(40)
    result = scan_json_line(json.dumps({"note": "secret={v}".format(v=v)}))
    assert v not in result.text
    assert result.hits == {NEW: 1}


def _long_lines() -> list[str]:
    def rep(unit: str, tail: str = "") -> str:
        return (unit * (N_LONG // len(unit) + 1))[:N_LONG] + tail

    eq, colon = "token" + "=", "token" + ":"
    return [
        rep("a."),
        "{k} {v}!".format(k=colon, v="a" * N_LONG),
        '{k} "{v}'.format(k=colon, v="\\a" * (N_LONG // 2)),
        rep(eq, "("),
        rep("pwd" + "=", "("),
        rep(colon, "("),
        rep(eq + "'"),
        rep("secret={v}&".format(v="abcdefgh1"), ")"),
    ]


def test_c6_the_last_pass_pattern_is_fast_on_long_lines():
    (pattern,) = [p for name, p, _t in safety._LAST_PASS_PATTERNS if name == NEW]
    for line in _long_lines():
        started = time.perf_counter()
        for _match in pattern.finditer(line):
            pass
        assert time.perf_counter() - started < 5


def test_c6_many_last_pass_hits_on_one_long_line_are_fast():
    unit = "secret={v} ".format(v="abcdefgh")
    line = (unit * (N_LONG // len(unit) + 1))[:N_LONG]
    started = time.perf_counter()
    clean(line)
    assert time.perf_counter() - started < 5
