"""Redaction of the spool copy; every token-shaped value here is built at run time."""

from __future__ import annotations

import hashlib
import importlib.util
import io
import subprocess
import sys
from pathlib import Path

import pytest

from superclaude.cli.evidence import secrets
from superclaude.cli.evidence.spool import Capture, Identity

ROOT = Path(__file__).resolve().parents[2]
TOKENS = {
    "github-token": "gh" + "p_" + "a" * 36,
    "github-pat": "github" + "_pat_" + "b" * 30,
    "sk-key": "sk" + "-ant-" + "c" * 30,
    "aws-access-key": "AK" + "IA" + "D" * 16,
    "slack-token": "xox" + "b-" + "1" * 20,
    "google-api-key": "AI" + "za" + "e" * 35,
    "jwt": ".".join(["ey" + "J" + "f" * 20, "g" * 20, "h" * 20]),
}
BEGIN = "-----BEGIN " + "RSA PRIVATE " + "KEY-----"
END = "-----END " + "RSA PRIVATE " + "KEY-----"
BODY = ["MIIE" + "k7Qz" * 15, "9fLp" * 16, "dQ" + "=="]


def _clean(data: str) -> tuple[str, secrets.Sanitized]:
    out = io.BytesIO()
    facts = secrets.sanitize(io.BytesIO(data.encode()), out)
    assert facts.sha256 == hashlib.sha256(out.getvalue()).hexdigest()
    assert facts.bytes == len(out.getvalue())
    return out.getvalue().decode(), facts


def _cleanup(monkeypatch):
    spec = importlib.util.spec_from_file_location(
        "worktree_cleanup_parity", ROOT / "scripts" / "worktree_cleanup.py"
    )
    cleanup = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, cleanup)
    spec.loader.exec_module(cleanup)
    return cleanup


def test_pattern_table_equals_the_archive_scanner(monkeypatch):
    cleanup = _cleanup(monkeypatch)
    assert [(rx.pattern, rx.flags) for _, rx in secrets.TOKEN_PATTERNS] == [
        (rx.pattern, rx.flags) for rx in cleanup.SECRET_CONTENT_RES
    ]


@pytest.mark.parametrize("name", TOKENS)
def test_each_token_is_replaced_and_counted(name):
    text, facts = _clean(f"first\nkey={TOKENS[name]} done\nlast")
    assert text == f"first\nkey=[redacted:{name}] done\nlast"
    assert (facts.redactions, facts.lines) == (1, 3)


ESC = "\x1b"
BOUNDED = ["github-token", "github-pat", "sk-key", "aws-access-key"]
# Text that ends in a letter or a digit and still comes right before a token.
LEADS = [
    "a\\n",
    "a\\t",
    "a\\r",
    "a\\\\n",
    "\\0",
    "\\012",
    "\\x0a",
    "\\u000a",
    "\\U0000000a",
    ESC + "[31m",
    ESC + "[m",
    ESC + "[1;38;5;196m",
    ESC + "[0K",
    ESC + "[?25h",
    ESC + "(B",
    ESC + "7",
    "\\u001b[31m",
    "\\x1b[0m",
    "\\033[1;32m",
    "[31m",  # the escape byte already stripped
]


@pytest.mark.parametrize("lead", LEADS, ids=repr)
@pytest.mark.parametrize("name", BOUNDED)
def test_a_token_after_an_escape_is_redacted(name, lead):
    text, facts = _clean(f"x {lead}{TOKENS[name]} done\n")
    assert text == f"x {lead}[redacted:{name}] done\n"
    assert facts.redactions == 1


@pytest.mark.parametrize("name", BOUNDED)
@pytest.mark.parametrize(
    "lead", ["a", "7", "_", "-", "ta", "1d", "\\q", "C:\\dir\\ta", "am"]
)
def test_a_token_shape_inside_a_word_is_left_alone(name, lead):
    line = f"{lead}{TOKENS[name]}\n"
    assert _clean(line)[0] == line


@pytest.mark.parametrize("lead", ["\\n", "\\u000a", "\\U0000000a", ESC + "[1;31m"])
@pytest.mark.parametrize("window", [64, 1 << 16])
def test_an_escape_is_never_split_from_its_token(monkeypatch, window, lead):
    """Both ways of cutting a long line: at the last safe byte, and inside a long run."""
    monkeypatch.setattr(secrets, "_CHUNK", 64)
    monkeypatch.setattr(secrets, "_WINDOW", window)
    token = TOKENS["github-token"]
    for filler in (",", "a", "a "):
        for pad in range(1, 90):
            head, tail = filler * pad + " x" + lead, " cd" * 60 + "\n"
            text, facts = _clean(head + token + tail)
            assert text == head + "[redacted:github-token]" + tail, (filler, pad)
            assert facts.redactions == 1


def test_the_archive_scanner_finds_a_token_after_an_escape(monkeypatch, tmp_path):
    cleanup = _cleanup(monkeypatch)
    path = tmp_path / "log.json"
    for lead in LEADS:
        for name in BOUNDED:
            path.write_text("x " + lead + TOKENS[name])
            assert cleanup.file_has_secret(str(path)), (lead, name)
    token = TOKENS["github-token"]
    for back in range(len(token) + 4):  # the escape and the token at a block edge
        path.write_text("," * ((1 << 20) - back - 3) + "a\\n" + token)
        assert cleanup.file_has_secret(str(path)), back
    path.write_text("a task-" + "c" * 30)
    assert not cleanup.file_has_secret(str(path))


def test_double_sanitation_never_counts_again():
    once, facts = _clean(f"{TOKENS['github-token']}\n{TOKENS['jwt']}\n")
    assert facts.redactions == 2
    twice, again = _clean(once)
    assert twice == once
    assert again.redactions is None  # redacted before by an unknown amount, never 0
    assert _clean("nothing here\n")[1].redactions == 0


@pytest.mark.parametrize(
    "text",
    [
        "\n".join([BEGIN, *BODY, END]),
        "\r\n".join(["+" + line for line in (BEGIN, *BODY, END)]),
        "\n".join(["  " + line for line in (BEGIN, "Proc-Type: 4,X", "", *BODY, END)]),
        '{"key": "' + "\\n".join([BEGIN, *BODY, END]) + '\\n"}',
        " ".join([BEGIN, *BODY, END]),
        "\\n".join([BEGIN, "Proc-Type: 4,X", "DEK-Info: AES,9F", "", *BODY, END]),
    ],
    ids=[
        "block",
        "diff-crlf",
        "indented-encrypted",
        "json",
        "flattened",
        "json-encrypted",
    ],
)
def test_private_key_body_is_redacted_too(text):
    cleaned, facts = _clean(f"before\n{text}\nafter: ok\n")
    assert not any(part in cleaned for part in BODY)
    assert cleaned.startswith("before\n") and cleaned.endswith("\nafter: ok\n")
    assert cleaned.count("\n") == text.count("\n") + 3
    assert facts.redactions == 1


def test_a_long_line_is_redacted_across_chunks(monkeypatch):
    monkeypatch.setattr(secrets, "_CHUNK", 64)
    token = TOKENS["github-token"]
    for pad in range(20, 70):
        text, facts = _clean("," * pad + token + ",x" * 40 + "\n")
        assert text == "," * pad + "[redacted:github-token]" + ",x" * 40 + "\n"
        assert facts.redactions == 1
    escaped = "\\n".join([BEGIN, *BODY, END])
    cleaned, _ = _clean('{"a":1,"key":"' + escaped + '","b":2}\n')
    assert not any(part in cleaned for part in BODY)
    assert cleaned.endswith('","b":2}\n')


@pytest.mark.parametrize("filler", ["ab ", "x.", "a b_-."])
def test_a_token_is_never_split_at_a_chunk_boundary(monkeypatch, filler):
    monkeypatch.setattr(secrets, "_CHUNK", 64)
    monkeypatch.setattr(secrets, "_WINDOW", 64)
    token = TOKENS["github-token"]
    for pad in range(1, 80):
        head, tail = filler * pad + " ", " cd" * 60 + "\n"
        text, facts = _clean(head + token + tail)
        assert text == head + "[redacted:github-token]" + tail
        assert facts.redactions == 1


def test_a_token_longer_than_the_window_leaves_no_tail(monkeypatch):
    monkeypatch.setattr(secrets, "_CHUNK", 64)
    monkeypatch.setattr(secrets, "_WINDOW", 64)
    for pad in range(1, 80):
        head = "." * pad
        text, facts = _clean(head + "gh" + "p_" + "a" * 500 + " done\nnext\n")
        assert text == head + "[redacted:github-token] done\nnext\n"
        assert facts.redactions == 1
    escaped = "\\n".join([BEGIN, *BODY, END])
    cleaned, _ = _clean("ab " * 50 + escaped + '","b":2}\nafter\n')
    assert not any(part in cleaned for part in BODY)
    assert cleaned.endswith('","b":2}\nafter\n')


@pytest.mark.parametrize(
    "between", ['", "', "', '", '"], ["', " app[1]: ", "\\n2026-12-23 web_1 | "]
)
def test_a_one_line_key_is_redacted_whatever_lies_between(between):
    line = '["' + between.join([BEGIN, *BODY, END]) + '"]'
    cleaned, facts = _clean(line + "\nafter: ok\n")
    assert cleaned == '["[redacted:private-key]"]\nafter: ok\n'
    assert facts.redactions == 1
    cleaned, _ = _clean(between.join([BEGIN, *BODY]) + "\nafter: ok\n")
    assert cleaned == "[redacted:private-key]\n[redacted:private-key]\n"


def test_an_earlier_marker_split_by_a_read_edge_is_still_seen(monkeypatch):
    monkeypatch.setattr(secrets, "_CHUNK", 64)
    for pad in range(1, 140):
        _, facts = _clean("," * pad + "[redacted:jwt]" + ",x" * 40 + "\n")
        assert facts.redactions is None, pad


@pytest.mark.parametrize("prefix", ["2026-12-23T00:00:00Z app[1]: ", "web_1  | ", "> "])
def test_private_key_lines_with_a_log_prefix_are_redacted(prefix):
    key = "".join(f"{prefix}{line}\n" for line in (BEGIN, *BODY, END))
    cleaned, facts = _clean(key + "after: ok\n")
    assert not any(part in cleaned for part in BODY)
    assert cleaned.endswith("\nafter: ok\n") and cleaned.count("\n") == 6
    assert facts.redactions == 1
    unfinished = "".join(f"{prefix}{line}\n" for line in (BEGIN, *BODY))
    cleaned, _ = _clean(unfinished + "after: ok\n")
    assert not any(part in cleaned for part in BODY)
    assert "after: ok" not in cleaned  # no end marker: redacted to the end of input


def test_token_is_absent_from_the_spool_and_the_hash_covers_the_copy(tmp_path):
    root = tmp_path.resolve()
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    token = TOKENS["github-token"]
    identity = Identity("TASK-1", "start", "1", "command", "out.md")
    with Capture(root, identity, stem="t1", out=root / "out.md") as capture:
        with capture.open_staging() as sink:
            sink.write(f"Authorization: {token}\n".encode())
        record = capture.publish(argv=("true",), exit_code=0, result="pass")
    copy = (root / record.path).read_bytes()
    assert token.encode() not in copy
    assert record.redactions == 1
    assert record.sha256 == hashlib.sha256(copy).hexdigest()
    for path in (root / ".dev").rglob("*"):
        assert path.is_dir() or token.encode() not in path.read_bytes()


def test_a_short_match_inside_a_longer_secret_leaves_nothing_behind():
    header = "eyJ" + "hbGciOiJIUzI1NiJ9"
    middle = "eyJzdWIiOiIx" + "1A" + "sk-" + "b" * 24
    token = ".".join((header, middle, "c2lnbmF0dXJl" * 3))
    out = secrets.redact(f"token={token} end")
    assert out == "token=[redacted:jwt] end"


@pytest.mark.parametrize(
    "text",
    [
        "[msk-connector-debezium-orders]",
        "[Ask-before-deleting-anything](x.md)",
        "docs\\ask-the-user-before-deleting",
    ],
)
def test_ordinary_bracketed_text_and_paths_are_not_secrets(text):
    assert secrets.redact(text) == text


@pytest.mark.parametrize(
    "escape", ["\x1b[m", "\x1b[K", "\\u001b[m", "\\x1b[K", "\\033[m", "\\e[m"]
)
def test_a_token_after_a_colour_code_with_no_digit_is_removed(escape):
    token = "gh" + "p_" + "a1B2" * 9
    assert token not in secrets.redact(f"x{escape}{token}")


def _web_token(header: int, payload: int, signature: int = 20) -> str:
    """A token of that many characters in each part; header and payload start alike."""
    lead = "ey" + "J"
    return ".".join(
        (lead + "a" * (header - 3), lead + "b" * (payload - 3), "c" * signature)
    )


def test_a_very_large_web_token_across_a_read_edge_is_removed():
    token = _web_token(100, 69_800, 98)
    head = "," * ((1 << 20) - 66_000)  # the first read ends inside the payload
    tail = " " + "," * 65
    assert (len(token), len(head + token + tail)) == (70_000, 1_052_642)
    text, facts = _clean(head + token + tail)
    assert text == head + "[redacted:jwt]" + tail
    assert facts.redactions == 1


def _small_reads(monkeypatch, cap: int = 1 << 12) -> None:
    monkeypatch.setattr(secrets, "_CHUNK", 64)
    monkeypatch.setattr(secrets, "_WINDOW", 64)
    monkeypatch.setattr(secrets, "_JWT_CAP", cap, raising=False)


@pytest.mark.parametrize(
    "header, payload",
    [(200, 40), (20, 200)],
    ids=["cut-in-the-header", "cut-after-the-payload-eyj"],
)
def test_an_unfinished_web_token_is_carried_whole(monkeypatch, header, payload):
    _small_reads(monkeypatch)
    token = _web_token(header, payload)
    for pad in range(1, 140):
        head, tail = "," * pad, " done\nnext\n"
        text, facts = _clean(head + token + tail)
        assert text == head + "[redacted:jwt]" + tail, pad
        assert facts.redactions == 1


@pytest.mark.parametrize("before", ["", "sk" + "-" + "d" * 20], ids=["alone", "sk-key"])
def test_a_web_token_longer_than_the_cap_is_removed_unseen(monkeypatch, before):
    _small_reads(monkeypatch, cap=256)
    token = before + _web_token(30, 2000)
    for pad in range(1, 140):
        head, tail = "," * pad, " done\nnext\n"
        text, facts = _clean(head + token + tail)
        assert text == head + "[redacted:jwt]" + tail, pad
        assert facts.redactions == 1


def test_a_long_run_that_only_holds_the_token_lead_is_kept(monkeypatch):
    _small_reads(monkeypatch)
    for pad in range(1, 140):
        line = "," * pad + "ey" + "J" + "a" * 1000 + " done\n"
        text, facts = _clean(line)
        assert text == line, pad
        assert facts.redactions == 0


def test_a_cut_never_moves_into_a_secret_to_start_at_a_shorter_one():
    # A web token that starts just after the cut, with a chat-token shape inside it.
    jwt = ".".join(
        ("eyJ" + "xox" + "b-" + "1234567890abc", "p" * 20, "s" * 20)
    ).encode()
    before = b"a" * 100
    data = before + jwt + b"a" * (secrets._WINDOW - len(jwt) - 3)
    cut, _ = secrets._cut_run(data)
    assert not len(before) < cut < len(before) + len(jwt)
