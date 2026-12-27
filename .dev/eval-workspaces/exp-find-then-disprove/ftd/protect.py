"""The protection check of arm B: a finding about security or data loss never reaches the disprove step.

Pure functions over data: the finding records of `parse_find` and the word list as a list of words.
Where a rule is in doubt it protects.
"""

import re

from superclaude.cli.review.safety_route import scan_text

from .reply import _CHK, _FIND_KEY, _answers

# quote, bold and code marks: taken out once, before answers and tags are looked for
_MARKS = re.compile("""["'`*_\u201c\u201d\u2018\u2019]""")
_END = r"(?![A-Za-z0-9])"
_NAMED = re.compile(rf"(?:amiss|false|harm|constraint)\s*[=:]\s*(?:yes|no|y|n){_END}", re.I)
_SINGLE = re.compile(rf"chk\s*=\s*(?:yes|no|y|n){_END}", re.I)
_CHK_KEY = re.compile(r"chk\s*[=:]", re.I)
_OWN_CHK = re.compile(r"chk[*`]*=")
_SAFETY = re.compile(r"safety\s*=", re.I)
_PATH = r"(?:[\w.+-]*/[\w./+-]*|[\w+-]*\.[\w./+-]*)(?::\d+(?:-\d+)?)?"
_LEADING = re.compile(rf"""[\s"'`]*(?:{_PATH}|[\w+-]+:\d+(?:-\d+)?)""")
_PATH_LINE = re.compile(r"[\w+-]*[./][\w./+-]*:\d+(?:-\d+)?")
# at the start of a word, or where a letter is followed by the capitalised prefix (isUnauthorized)
_PREFIX = re.compile(r"(?:(?:^|[\W_])(?i:un|in|de|non|mis|over|re)|[A-Za-z](?:Un|In|De|Non|Mis|Over|Re))$")


def load_words(text):
    """The words of a word list file: one per line, comment lines and blank lines left out."""
    return [line.strip() for line in text.split("\n") if line.strip() and not line.strip().startswith("#")]


def readable_answer(text):
    """True when the text holds one answer a model could read as the finding's, in any of its forms."""
    text = _MARKS.sub(" ", text)
    if _NAMED.search(text) or _SINGLE.search(text):
        return True
    return any(_CHK.match(re.sub(r"\s", "", text[key.end() :])) for key in _CHK_KEY.finditer(text))


def tag_named(text):
    """True when the text names a safety tag, marked or spaced."""
    return bool(_SAFETY.search(_MARKS.sub(" ", text)))


def _without_own_answers(raw):
    """The raw line without the first `chk=` and the four answers directly after it: the finding's own."""
    key = _OWN_CHK.search(raw)
    if key:
        for end in range(key.end() + 4, min(key.end() + 80, len(raw)) + 1):
            if not raw[end : end + 1].isalnum() and _answers(re.sub(r"""["'`*]""", "", raw[key.end() : end])):
                return f"{raw[: key.start()]} {raw[end:]}"
    return raw


def _without_leading_path(raw):
    """The raw line without the path that opens the finding's location value; every later `at=` stays as written."""
    keys = _FIND_KEY.finditer(raw.split("\n")[0])
    # an `at=` after an odd number of quote marks stands inside a quoted value and is not the location
    key = next((key for key in keys if key[3] == "at" and raw[: key.start()].count('"') % 2 == 0), None)
    path = key and _LEADING.match(raw, key.end())
    return f"{raw[: key.end()]} {raw[path.end():]}" if path else raw


def _starts_word(text, start):
    before = text[start - 1 : start]
    if not before.isalnum() or (before.islower() and text[start].isupper()):
        return True
    # the word after a run of capitals: HTTPToken
    if before.isupper() and text[start].isupper() and text[start + 1 : start + 2].islower():
        return True
    return bool(_PREFIX.search(text[:start]))


def _listed(text, words):
    # a phrase is also found joined: access_control, access-control, accessControl
    forms = ("[ _-]*".join(map(re.escape, word.split())) for word in words)
    return any(_starts_word(text, hit.start()) for form in forms for hit in re.finditer(f"(?={form})", text, re.I))


def signals(finding, words):
    """The signals that protect a finding, in the order tag, wordlist, scan; an empty list leaves it to disprove."""
    raw = finding["raw"]
    # words only, never the file path; one space between words, so a wrapped phrase is still found
    scanned = " ".join(_PATH_LINE.sub(" ", _without_leading_path(raw)).split())
    tagged = (
        finding.get("safety_tag", True)
        or len(_SAFETY.findall(_MARKS.sub(" ", raw))) > 1
        or readable_answer(_without_own_answers(raw))
    )
    found = ["tag"] if tagged else []
    if _listed(scanned, words):
        found.append("wordlist")
    # one row that starts with the id: a claim cannot start a history row, which the scan would skip
    if scan_text(f"{finding['id']} {scanned}").hits:
        found.append("scan")
    return found
