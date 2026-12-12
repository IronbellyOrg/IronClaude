"""The rule for "no real id" in recorded fixtures and probe output.

Not a test module. Used by ``test_api_facts.py`` (the recorded fixtures) and
``test_probe_read.py`` (every file the probe writes), so one rule serves both.

A value passes only when every string, number and key in it is made up:

- no ``pk_`` (a ClickUp personal token starts with it);
- none of the real ids the design names (``REAL_IDS``), as a substring;
- no UUID except the made-up form ``00000000-0000-4000-8000-0000000000NN``;
- every token of letters and digits that holds a run of four or more digits is one of the
  made-up forms ``<word>NNNN`` (``task0001``, ``list0001``, ``team0001``, ...), a made-up
  integer from 9000001 to 9999999, or a 13-digit millisecond timestamp from 2023 to 2030.
"""

import re

REAL_IDS = (
    "14226392",  # the design's workspace (section 13.2)
    "90174360968",  # its folder
    "901715162567",  # its list
    "95355439",  # an id of the design's section 13 file
    "89277286",
    "10716339",
    "43bdc469-92f0-47b0-b4e0-b6f436734609",  # the Department field
    "38f311fa-5331-415d-9839-e8028198f19b",  # its option
)

_FORM = re.compile(
    r"^(task|list|team|user|space|folder|status|field|opt|comm|tag|sub|parent|hidden|gone)[0-9]{4}$"
)
_UUID = re.compile(
    r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
)
_MADE_UP_UUID = re.compile(r"^00000000-0000-4000-8000-0000000000[0-9]{2}$")
_TOKEN = re.compile(r"[A-Za-z0-9_]+")
_FOUR_DIGITS = re.compile(r"[0-9]{4}")


def _token_ok(token):
    if _FORM.match(token):
        return True
    if token.isdigit():
        value = int(token)
        if 9000001 <= value <= 9999999:
            return True
        return len(token) == 13 and 1_672_531_200_000 <= value <= 1_924_991_999_000
    return False


def string_problems(text, strict=True):
    """Return a list of problems found in one string.

    ``strict=False`` checks only ``pk_`` and the real ids of the design (for a prose file such
    as ``index.json``, which names dates and line numbers).
    """
    problems = []
    if "pk_" in text:
        problems.append("holds pk_")
    for real in REAL_IDS:
        if real in text:
            problems.append("holds a real id of the design")
    if not strict:
        return problems
    for uuid in _UUID.findall(text):
        if not _MADE_UP_UUID.match(uuid):
            problems.append("holds a uuid that is not the made-up form")
    # a UUID has been judged above as a whole; its hyphen-separated parts are not tokens of their own
    for token in _TOKEN.findall(_UUID.sub(" ", text)):
        if _FOUR_DIGITS.search(token) and not _token_ok(token):
            problems.append(f"holds the id-like token {token!r}")
    return problems


def problems(value, where="$", strict=True):
    """Walk any JSON value (keys, strings, numbers); return ``(where, problem)`` pairs."""
    found = []
    if isinstance(value, dict):
        for key, item in value.items():
            found += [(f"{where}.{key}", p) for p in string_problems(str(key), strict)]
            found += problems(item, f"{where}.{key}", strict)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            found += problems(item, f"{where}[{index}]", strict)
    elif isinstance(value, bool) or value is None:
        pass
    elif isinstance(value, (int, float)):
        text = str(int(value)) if float(value).is_integer() else str(value)
        found += [(where, p) for p in string_problems(text, strict)]
    elif isinstance(value, str):
        found += [(where, p) for p in string_problems(value, strict)]
    return found
