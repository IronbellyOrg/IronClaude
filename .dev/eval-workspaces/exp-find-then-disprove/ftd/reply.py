"""Reader of a reviewer's reply: finding records and criterion marks (issue 1671, part 02).

Pure functions over text. `parse_review` returns for every text and never raises: a reply it
cannot read is reported by a short code. It accepts harmless differences of form: list marks,
bold and code marks, and keys in another order.
"""

import re
from typing import NamedTuple

from . import formats

ERRORS = ("finding-no-answers", "no-mark", "mark-no-citation", "unmet-no-finding")  # checked in this order
NAMES = ("amiss", "false", "harm", "constraint")
_NUM = r"\d{1,9}"  # a longer run of digits is never turned into a number
_RUN = "[*_`]*"  # bold and code marks
_FID = r"F\d+\.\d+"
_CID = rf"(?i:(?:T[0-9A-Za-z.-]*?\.)?AC({_NUM}))(?!\d)"
_LIST = re.compile(r"(?:[-*+]|\d+[.)]) ")
_LEAD = re.compile(rf"({_RUN})(?:({_FID})(?!\d)|{_CID})({_RUN}):?{_RUN}")
_FIDS = re.compile(rf"(?<![A-Za-z0-9]){_FID}")  # an underscore before an id is a bold mark
_KEY = re.compile(r"(?<=\s)([*`]*)(\[?)(ac|at|anchor|chk|family|fix|covers|sev|trigger|first|origin)[*`]*=\**")
_TIGHT_CHK = re.compile(r"chk[*`]*=")
# No two runs of marks stand side by side in the pattern, so a long run of marks is read once.
# `metx` and `met_x` are longer words; `*` and backticks always end the word.
_MARK = re.compile(rf"{_RUN}{_CID}{_RUN}(?:\s*[:=-]{_RUN}(?:\s+{_RUN})?|\s+{_RUN})(?i:(unmet|met))(?!_*[A-Za-z0-9])")
_CITE = re.compile(rf"(.+):({_NUM})(?:-({_NUM}))?(?!\d)")
_NO_PATH = re.compile(r"""[\s,;()\[\]{}@"'`]+""")
_QUOTE_BRACKET, _BRACKET = re.compile(r'(") *\]'), re.compile(r"()\]")
_COLON = re.compile(r":(?=\s|$)")
_SPACE = re.compile(r"\s*")
_ANSWER = "(y|n|yes|no)"
_CHK = re.compile(
    "|".join((",".join([_ANSWER] * 4), ",".join(f"{name}[=:]{_ANSWER}" for name in NAMES), "([yn])" * 4)), re.I
)


class Review(NamedTuple):
    """`error` is None or one of ERRORS; with an error, `marks` and `findings` are empty."""

    error: str
    marks: list
    findings: list


class Mark(NamedTuple):
    """One criterion mark: its number, met or not, its (path, first line, last line) citations, its finding ids."""

    criterion: int
    met: bool
    citations: list
    findings: list


def place(value):
    """Turn `path:line` or `path:first-last` into (file, line); a part that cannot be read is null, never guessed."""
    head, colon, tail = value.rpartition(":")
    span = re.fullmatch(rf"({_NUM})(?:-({_NUM}))?", tail) if colon else None
    numbers = [int(number) for number in span.groups() if number] if span else [0]
    line = None if numbers[0] < 1 or numbers[0] > numbers[-1] else numbers[0] if len(numbers) == 1 else numbers
    file = (head if colon else value).strip("`").removeprefix("./").strip()
    return file or None, line


def _clean(line):
    """A line or piece without outer white space, its list mark and the code marks around the whole of it."""
    line = line.strip()
    line = line[_LIST.match(line).end() :] if _LIST.match(line) else line
    lead = _LEAD.match(line)
    if lead and lead[1].count("`") == 1 and "`" not in lead[4] and line.endswith("`"):
        line = line[:-1]
    return line, lead


def _usable(key, seen):
    """The first occurrence of a key counts, and only `covers` may stand in a square bracket."""
    return key and key[3] not in seen and (not key[2] or key[3] == "covers")


def _next_key(rest, start, seen):
    return next((key for key in _KEY.finditer(rest, start) if _usable(key, seen)), None)


def _closing(rest, start, seen, coded):
    """Where the quoted value that starts at `start` ends: after its closing quote, or None when it has none."""
    at = rest.find('"', start + 1 + coded)
    while at != -1:
        for end in (at + 2, at + 1) if coded and rest.startswith("`", at + 1) else (at + 1,):
            after = _SPACE.match(rest, end).end()
            if end == len(rest) or rest[end] == ":" or (after > end and _usable(_KEY.match(rest, after), seen)):
                return end
        at = rest.find('"', at + 1)
    return None


def _cut(tail):
    """(the text before the colon that starts the closing text, the closing text)."""
    colon = _COLON.search(tail)
    return (tail[: colon.start()], tail[colon.end() :].strip()) if colon else (tail, "")


def _strip(raw, coded):
    """A value without outer white space, bold marks at its end and one pair of quote or code marks."""
    value = raw.strip().rstrip("*").strip()
    if coded and value.endswith("`") and not value.startswith("`"):  # code marks around a whole key=value pair
        value = value[:-1]
    both = value.startswith('`"')
    for mark in '`"' if both else '"`':
        if len(value) > 1 and value[0] == value[-1] == mark:
            value = value[1:-1]
            if not both:
                break
    return value


def _values(rest):
    """({known key: cleaned value}, closing text) of the text after a finding id; None when it holds no known key."""
    values, seen, text = {}, set(), ""
    key = _next_key(rest, 0, seen)
    if not key:
        return None
    while key:
        name, coded, start, end = key[3], key[1].endswith("`"), key.end(), None
        seen.add(name)
        if coded and rest.startswith("`", start) and not rest.startswith("``", start):
            start += 1  # code marks around the key and its equals sign only
        quoted = rest.startswith('"', start)
        if key[2]:  # [covers=...]: the value ends at the bracket, which belongs to no value
            closer = (_QUOTE_BRACKET if quoted else _BRACKET).search(rest, start + quoted)
            if closer:
                raw, end = rest[start : closer.end(1)], closer.end()
        if end is None and (quoted or rest.startswith('`"', start)):
            end = _closing(rest, start, seen, not quoted)
            raw = rest[start:end]
        following = _next_key(rest, start if end is None else end, seen)
        if end is not None:
            text = "" if following else _cut(rest[end:])[1]
        elif following:
            raw = rest[start : following.start()]
        else:
            raw, text = _cut(rest[start:])
        values[name] = _strip(raw, coded)
        key = following
    return values, text


def _answers(value):
    form = _CHK.fullmatch(re.sub(r"\s", "", value))
    return form and dict(zip(NAMES, (answer[0] in "yY" for answer in form.groups() if answer)))


def _answered(line):
    """True when a `chk=` on the line is followed by four readable answers; quoted code like `chk=None` is not."""
    return any(_CHK.match(re.sub(r"""[\s*`"']""", "", line[key.end() :])) for key in _TIGHT_CHK.finditer(line))


def _record(fid, values, text):
    """The finding record of one finding line, or None when its four answers cannot be read."""
    answers = _answers(values.get("chk", ""))
    if not answers:
        return None
    file, line = place(values["at"]) if "at" in values else (None, None)
    record = {"format": "ftd-finding/1", "id": fid, "scope": values.get("ac"), "file": file, "line": line}
    record.update(anchor=values.get("anchor"), answers=answers, fix=values.get("fix"), text=text)
    if "covers" in values:
        record["covers"] = values["covers"]
    return formats.validate("ftd-finding/1", record)


def _wrapped(line):
    """The finding ids of a line that holds nothing else but `and`, commas, semicolons, spaces, brackets, a full stop."""
    bare = re.sub(r"^(?:findings=|Findings:)", "", re.sub("[*_`]+", "", line).strip())
    left = re.sub(r"\band\b", "", _FIDS.sub("", bare)).rstrip().removesuffix(".")
    return [] if re.search(r"[^\s,;()\[\]]", left) else _FIDS.findall(bare)


def _citations(rest):
    cites = []
    for token in _NO_PATH.split(rest):
        cite = _CITE.match(token)
        path = cite and cite[1].strip("*").removeprefix("./")
        if path:
            cites.append((path, int(cite[2]), int(cite[3] or cite[2])))
    return cites


def _marks(line):
    """The marks of a line that is no finding line; a piece that starts no mark belongs to the mark before it."""
    found = []
    for piece in line.split(";"):
        cleaned = _clean(piece)[0]
        mark = _MARK.match(cleaned)
        if mark:
            found.append([int(mark[1]), mark[2].lower() == "met", cleaned[mark.end() :]])
        elif found:
            found[-1][2] += ";" + piece
    return [Mark(n, met, _citations(rest), list(dict.fromkeys(_FIDS.findall(rest)))) for n, met, rest in found]


def parse_review(text):
    """Return Review(error, marks, findings) for the reply of one review, for any text."""
    lines = [_clean(line) for line in text.split("\n")]
    findings, known, errors, keyed = [], set(), set(), set()
    for number, (line, lead) in enumerate(lines):
        values = _values(line[lead.end() :]) if lead and lead[2] else None
        if values:
            keyed.add(number)
            known.add(lead[2])
            findings.append(_record(lead[2], *values))
    if None in findings:
        errors.add(ERRORS[0])
    marks, last = [], None  # last: the unmet mark that wrapped finding ids on the next lines belong to
    for number, (line, lead) in enumerate(lines):
        if not line:
            continue
        ids = [] if number in keyed else _FIDS.findall(line)
        wrapped = _wrapped(line) if last and number not in keyed else []
        if wrapped:
            last.findings.extend(fid for fid in wrapped if fid not in last.findings)
        if lead and lead[2] and number not in keyed and lead[2] not in known:
            errors.add(ERRORS[0])  # a finding written without its answers must not vanish
        elif not lead and ids and any(key[3] == "chk" and not key[2] for key in _KEY.finditer(line)):
            errors.add(ERRORS[0])  # a finding under a heading mark, in brackets, after a label, in a table row
        elif not lead and ids and _TIGHT_CHK.search(line) and not set(ids) <= known:
            errors.add(ERRORS[0])  # the same in a tight form, unless every id on the line has its finding line
        elif not lead and not ids and number not in keyed and _answered(line):
            errors.add(ERRORS[0])  # four answers without a readable finding id
        if not wrapped:
            new = [] if number in keyed else _marks(line)
            marks += new
            last = new[-1] if new and not new[-1].met else None
    if not marks:
        errors.add(ERRORS[1])
    if not all(mark.citations for mark in marks):
        errors.add(ERRORS[2])
    if any(not mark.met and not (mark.findings and set(mark.findings) <= known) for mark in marks):
        errors.add(ERRORS[3])
    error = next((code for code in ERRORS if code in errors), None)
    return Review(error, [], []) if error else Review(None, marks, findings)
