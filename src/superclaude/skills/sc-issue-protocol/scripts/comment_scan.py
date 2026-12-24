#!/usr/bin/env python3
"""Scan a comment file for secret-like text before it is posted (issue 963).

    comment_scan.py --file <path>

Prints one line and never the matching text: ``comment scan: ok`` (exit 0) or
``comment scan: secret-like text (<kinds>)`` (exit 1). Exit 2 means the file could
not be read. The patterns are a safety net for the Secrets rule of refs/create.md,
not a proof that a text holds no secret: they cover well-known token shapes, a
``password: value`` style assignment and credentials inside a URL. Standard library
only.

The assignment kind is one pattern and an added check (issue 1741). The pattern
reports four or more characters with no space, comma or semicolon after a listed
name, when no letter, digit or underscore comes just before the name. The added check
reads what that pattern cuts short or never reaches: a comma or semicolon early in a
value, a quoted value with a space among its first characters, a quoted name as in
JSON, and a name joined to a prefix by an underscore.

The added check does not report: a value under four characters, a grouped number such
as 1,000, or one of the words null, none, true, false and string; a value that has a
comma or semicolon and is made only of names (it reads as a list); an unquoted value
past its first space; a name followed by a suffix, or joined to letters or digits
before it; after a quoted or underscore-joined name, the word "is", a value on a later
line, and a single unquoted name followed by a comma or semicolon; after "is", a
quoted value with a space, unless a comma or semicolon comes among its first three
characters; a value that starts with ``$(`` or ``${``, or is only upper-case ``$NAME``
variables and ``<placeholders>``; a quoted value that starts with something other than
a letter or digit while a quotation opened before the name by the same mark is still
open on its line (an apostrophe right after a word, as in users', opens none).

Reported although harmless: code, calls, objects (JSON without spaces too) and masked
values assigned to a listed name; a quoted phrase after a colon or equals sign; an
explanation after a quoted or underscore-joined name and a colon, when its first word
has four or more characters, is not one of the five words above and has no comma or
semicolon after it; a list holding a typed name, a plain number or a name with a digit
(sha1, sha256, sha512, md5, base64, ipv4, ipv6, oauth2 and utf8 excepted).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PATTERNS = {
    "github token": r"\bgh[pousr]_[A-Za-z0-9]{20,}|\bgithub_pat_[A-Za-z0-9_]{20,}",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "cloud key": r"\bAKIA[0-9A-Z]{16}\b|\bAIza[0-9A-Za-z_-]{30,}",
    "api token": r"\bsk-[A-Za-z0-9_-]{20,}|\bxox[abprs]-[A-Za-z0-9-]{10,}",
    "assignment": (
        r"(?i)\b(?:password|passwd|passphrase|secret|token|api[_-]?key|apikey)"
        r"(?:\s*[:=]\s*|\s+is\s+)[^\s,;]{4,}"
    ),
    "bearer": r"(?i)\bbearer\s+[A-Za-z0-9._~+/-]{16,}",
    "url credentials": r"://[^/\s:@]+:[^/\s@]+@",
}
_COMPILED = {name: re.compile(rx) for name, rx in PATTERNS.items()}

# The added check of the assignment kind (issue 1741). The pattern above is unchanged,
# so nothing it flags is lost; this reads the values that pattern cuts short.
_NAMED = re.compile(
    r"(?i)(?<![^\W_])(?:password|passwd|passphrase|secret|token|api[_-]?key|apikey)"
    r"([\"']?)"
)
_JOINER = re.compile(r"(?i)\s*[:=]\s*|\s+is\s+")
# A quoted or underscore-joined name takes only a colon or equals sign, on its own line.
_SAME_LINE = re.compile(r"[ \t]*[:=][ \t]*")
_QUOTED = re.compile(r""""((?:\\.|[^"\\\n])*)"|'((?:\\.|[^'\\\n])*)'|`([^`\n]*)`""")
_UNQUOTED = re.compile(r"<[^>\n]*>\S*|\S*")
# An escaped quote, a possessive 's, or a mark with an optional string prefix or shell
# option before it: group 1 is that prefix, group 2 the mark.
_MARK = re.compile(
    r"""(?i)\\[\\"']|(?<=[\w.)\]*`"])'s\b(?!')"""
    r"""|((?<![a-z0-9_])(?:[bfru]|[bf]r|r[bf]|-[a-z]))?(["'`])"""
)
_ENDS_WORD = re.compile(r"[^\W_]|[.!?)\]}]")
_TRAILING = ".,;:*`\"')]}"
_LITERAL = re.compile(r"(?i)null|none|true|false|string")
_GROUPED = r"[$€£]?\d{1,3}(?:,\d{3})+(?:\.\d+)?"
_NUMBER = re.compile(rf"[+~-]?{_GROUPED}(?:-{_GROUPED})?")
# A value that points elsewhere: a command or braced variable, or whole placeholders.
_REFERENCE = re.compile(r"\$[({].*|(?:\$[A-Z_][A-Z0-9_]*|<[A-Za-z][A-Za-z0-9 _.-]*>)+")
_DIGIT_WORDS = re.compile(r"(?i)sha1|sha256|sha512|md5|base64|ipv4|ipv6|oauth2|utf8")
_NAME = re.compile(r"[A-Za-z_]+(?:[.-][A-Za-z_]+)*")


def _is_name(part: str) -> bool:
    return _NAME.fullmatch(_DIGIT_WORDS.sub("x", part)) is not None


def _read_marks(is_open: dict[str, bool], text: str, start: int, end: int) -> None:
    """Carry ``is_open``, the quote marks open on the line, from ``start`` to ``end``.

    Each stretch is read once, so a long line with many names stays quick."""
    newline = text.rfind("\n", start, end)
    if newline >= 0:
        is_open.clear()
        start = newline + 1
    for found in _MARK.finditer(text, start, end):
        mark = found[2]
        if mark is None:
            continue
        at = found.start(2)
        prev = text[max(at - 1, 0) : at]
        after = text[at + 1 : min(at + 2, end)]
        if is_open.get(mark):  # the apostrophe of "don't" does not close a span
            is_open[mark] = mark == "'" and prev.isalnum() and after.isalnum()
        else:
            is_open[mark] = mark == "`" or bool(found[1]) or not _ENDS_WORD.match(prev)


def _is_secret_value(value: str, joiner: str) -> bool:
    core = value.rstrip(_TRAILING)
    if len(value) < 4 or any(
        rx.fullmatch(core) for rx in (_LITERAL, _NUMBER, _REFERENCE)
    ):
        return False
    # "the token is "a short-lived one"" is a sentence, unless a comma comes early.
    if joiner.strip().lower() == "is" and re.search(r"\s", value):
        if not re.search(r"[,;]", value[:3]):
            return False
    if re.search(r"[,;]", value):
        # "and" or "or" inside a joined name (read-and-write) does not split it.
        parts = re.split(
            r"[,;]|(?<![\w.-])(?:and|or)(?![\w.-])", core.strip("()[]{}.*")
        )
        parts = [part.strip("\"'` ") for part in parts]
        if all(_is_name(part) for part in parts if part):
            return False  # a list of field names
    return True


def _added_assignment(text: str) -> bool:
    is_open: dict[str, bool] = {}
    read = 0
    for named in _NAMED.finditer(text):
        # named[1] is the quote that closes a quoted name, as in JSON.
        before = text[max(named.start() - 1, 0) : named.start()]
        new_shape = bool(named[1]) or before == "_"
        joiner = (_SAME_LINE if new_shape else _JOINER).match(text, named.end())
        if joiner is None:
            continue
        # Read to the end of the name, so a quoted key's own two quotes cancel out.
        _read_marks(is_open, text, read, named.end())
        read = named.end()
        start = joiner.end()
        mark = text[start : start + 1]
        if is_open.get(mark) and not text[start + 1 : start + 2].isalnum():
            continue  # it closes a span opened before the name: "`token=`"
        quoted = _QUOTED.match(text, start)
        if quoted:
            value = quoted[quoted.lastindex]
        else:
            token = _UNQUOTED.match(text, start)[0]
            value = token.rstrip(",;")
            # After a new name shape, "user_id, name" is the start of a list.
            if new_shape and value != token:
                if _is_name(value.rstrip(_TRAILING).lstrip("([{\"'`")):
                    continue
        if _is_secret_value(value, joiner[0]):
            return True
    return False


def kinds_found(text: str) -> list[str]:
    return [
        name
        for name, rx in _COMPILED.items()
        if rx.search(text) or (name == "assignment" and _added_assignment(text))
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--file", required=True)
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        print("comment scan: could not read the file")
        return 2
    found = kinds_found(text)
    if not found:
        print("comment scan: ok")
        return 0
    print(f"comment scan: secret-like text ({', '.join(found)})")
    return 1


if __name__ == "__main__":
    sys.exit(main())
