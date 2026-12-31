"""The secret check of the preflight: may this text be sent to Jev?

``secret_like(text)`` returns True when the text is held and must not be sent. The two
lists below are the one statement of what the check promises.

Held:
- Any of these, ignoring case: `password`, `passwd`, `passphrase`, `secret`, `credential`, `api key`, `access key` or `private key` (apart, joined, or with `_` or `-`), `authorization` not followed by a letter, `bearer`, `cookie`, and `_token`, `_pass`, `_pwd` or `_auth` not followed by a letter.
- An address written `://:`, then a password that holds no white space and does not start with `@`, then `@`.
- `-u`, a short-flag group of letters and digits ending in `u` (such as `-su` or `-4su`) or `--user`, not right after a letter, digit, `_` or `-`, followed by `name:password` (after `-u` or the group spaces, tabs, `=` or nothing; after `--user` spaces, tabs or `=`), where the name has at least one character and holds no white space or colon, and the password has at least one character and does not start with white space.
- An XML element with at most 200 characters before `pass` inside its opening tag and no `>` among them, at most 200 characters after it with no `/>` or `<` among them, `pass` not followed by a letter, holding at most 2,000 characters of text with no `<` (the closing `]]>` of a CDATA value counts among them) and a closing tag.
- `Basic` not right after a letter, digit or `_`, then spaces or tabs, then at least 8 base64 characters (a login of six bytes or more) that decode as UTF-8 to text holding a colon.
- An `AccountKey=` style setting: `account key`, `access key` or `private key` joined or with `_` or `-`, then an optional quote, any spaces or tabs, and `=` or `:`.
- Whatever the repository's three existing checks report: the handoff redactor, the evidence masker and the issue comment scan.

Known misses:
- `log in as admin with <word>`
- `the pass <word>`
- `token <word>`
- `pass: <word>`
- `"pass": "<word>"`
- `DBPASS=<word>`
- `--pass <word>`
- `--token <word>`
- `<token><word></token>`
- `<pwd><word></pwd>`
- A name field `token` with a value field.
- `mysql -p<word>`
- A `Basic` value that does not decode.
- `https://<word>@host`
- An address password that holds a space or starts with `@`.
- A `-u` login whose name holds a space, whose password starts with one, or that stands on the line after the flag.
- A `-u` login with an empty user name where the colon comes straight after the flag or after spaces or tabs.
- A `--user` login with an empty user name where the colon comes straight after `--user=` or after `--user` and spaces or tabs.
- A `-u` or `--user` login with an empty password where white space or nothing follows the colon.
- An XML element with more than 200 characters before or after `pass` inside its tag, or with a `>` inside an attribute before `pass`, or with `/>` or `<` inside an attribute after `pass`.
- An element value (a CDATA value included) whose first character other than white space is `<`, or whose first `<` does not begin `</`.
- A CDATA value that starts with white space.
- A `Basic` value on the line after the word, a `Basic` login under six bytes or one in a character set other than UTF-8.
- The check holds only what the first list says, and any other secret is sent.
"""

from __future__ import annotations

import base64
import functools
import importlib.util
import re
from pathlib import Path
from types import ModuleType

from superclaude.cli.evidence.secrets import redact
from superclaude.cli.review.handoff.safety import redact_text

COMMENT_SCAN_PATH = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "sc-issue-protocol"
    / "scripts"
    / "comment_scan.py"
)

PATTERNS: dict[str, re.Pattern[str]] = {
    name: re.compile(pattern, re.IGNORECASE)
    for name, pattern in (
        (
            "words",
            r"password|passwd|passphrase|secret|credential"
            r"|(?:api|access|private)[ _-]?key|authorization(?![a-z])|bearer|cookie"
            r"|_(?:token|pass|pwd|auth)(?![a-z])",
        ),
        ("address", r"://:[^\s@]+@"),
        (
            "login",
            r"(?<![\w-])(?:-[A-Za-z0-9]*u(?:=|[ \t]*)|--user(?:=|[ \t]+))[^\s:]+:\S",
        ),
        (
            "element",
            r"<(?![/!?])[^<>]{0,200}?pass(?![a-z])[^<>]{0,200}(?<!/)>\s*"
            r"(?:<!\[CDATA\[)?[^<\s][^<]{0,2000}</",
        ),
        ("keyset", r"(?:account|access|private)[_-]?key[\"']?[ \t]*[:=]"),
    )
}
BASIC = re.compile(r"\bbasic[ \t]+([A-Za-z0-9+/]{8,}={0,2})", re.IGNORECASE)


@functools.cache
def _comment_scan() -> ModuleType:
    """The issue comment scan, loaded by path once."""
    spec = importlib.util.spec_from_file_location(
        "preflight_comment_scan", COMMENT_SCAN_PATH
    )
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {COMMENT_SCAN_PATH.name}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _basic_login(text: str) -> bool:
    for value in BASIC.findall(text):
        try:
            padded = value + "=" * (-len(value) % 4)
            decoded = base64.b64decode(padded).decode("utf-8")
        except ValueError:  # not base64, or not UTF-8 text
            continue
        if ":" in decoded:
            return True
    return False


def secret_like(text: str) -> bool:
    """True when ``text`` is held. A check that cannot load or run raises."""
    return (
        bool(redact_text(text, source_label="preflight").hits)
        or redact(text) != text
        or bool(_comment_scan().kinds_found(text))
        or any(pattern.search(text) for pattern in PATTERNS.values())
        or _basic_login(text)
    )
