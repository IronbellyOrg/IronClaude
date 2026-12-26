"""Reader and writer for the versioned record formats of the experiment (SPEC.md, section 4).

Every record is one JSON object on one line of a JSON Lines file and carries a
`format` field. Files are opened only by `read_records_raw` and `write_records`;
every other function takes data and returns data.
"""

import json


class FormatError(ValueError):
    """A record, or a file of records, breaks its format."""


def _fail(where, message):
    raise FormatError(f"{where}: {message}")


# Value checks. Each takes (value, where) and raises FormatError.


def _any(value, where):
    """Presence only: the format fixes no type for this field."""


def _bool(value, where):
    if value is not True and value is not False:
        _fail(where, "must be true or false")


def _int(value, where):
    if type(value) is not int:  # a true or false is not an integer here
        _fail(where, "must be an integer")


def _text(value, where):
    if not isinstance(value, str) or not value.strip():  # white space alone is no text
        _fail(where, "must be a non-empty text")


def _number(value, where):
    # `value != value` is true only for "not a number"; JSON cannot hold it or an infinity
    if type(value) not in (int, float) or value != value or abs(value) == float("inf"):
        _fail(where, "must be a finite number")


def _null(value, where):
    if value is not None:
        _fail(where, "must be null")


def _nullable(check):
    def nullable(value, where):
        if value is not None:
            check(value, where)

    return nullable


def _one_of(*allowed):
    def check(value, where):
        # the type must match too: a true or a 1.0 is not the listed integer 1
        if not any(type(value) is type(a) and value == a for a in allowed):
            _fail(where, f"must be one of {list(allowed)}")

    return check


def _line(value, where):
    """One line number, a first-to-last pair of them, or null: no usable place was given."""
    if value is None:
        return
    numbers = value if isinstance(value, list) else [value]
    if len(numbers) != 2 and numbers is value:
        _fail(where, "a list of line numbers must hold two")
    for number in numbers:
        _int(number, where)
    if numbers[0] < 1:
        _fail(where, "line numbers start at 1")
    if numbers[0] > numbers[-1]:
        _fail(where, "the first line is above the last")


class _Obj:
    """An object: its fields in their fixed order; unknown keys are kept."""

    def __init__(self, fields, optional=(), rule=None, forbidden=(), exact=False):
        self.fields, self.optional, self.rule = fields, optional, rule
        self.forbidden, self.exact = forbidden, exact

    def __call__(self, value, where):
        if not isinstance(value, dict):
            _fail(where, "must be an object")
        for key, check in self.fields.items():
            if key in value:
                check(value[key], f"{where}.{key}")
            elif key not in self.optional:
                _fail(where, f"missing field {key}")
        for key in value:
            if key in self.forbidden or (self.exact and key not in self.fields):
                _fail(where, f"field {key} is not allowed here")
        if self.rule:
            self.rule(value, where)

    def order(self, value):
        """Known keys in their fixed order, then unknown keys sorted."""
        known = {k: _order(c, value[k]) for k, c in self.fields.items() if k in value}
        return {**known, **{k: value[k] for k in sorted(value) if k not in known}}


class _ListOf:
    def __init__(self, item, non_empty=False):
        self.item, self.non_empty = item, non_empty

    def __call__(self, value, where):
        if not isinstance(value, list) or (self.non_empty and not value):
            _fail(where, "must be a non-empty list" if self.non_empty else "must be a list")
        for index, entry in enumerate(value):
            self.item(entry, f"{where}[{index}]")

    def order(self, value):
        return [_order(self.item, entry) for entry in value]


def _order(check, value):
    return check.order(value) if hasattr(check, "order") else value


def _record(fields, **options):
    return _Obj({"format": _any, **fields}, **options)


# Case list: the first record of a file is the header, every later one is a case.

CASE_LIST = "ftd-case-list/1"


def _place_rule(place, where):
    if place["start"] < 1:
        _fail(where, "line numbers start at 1")
    if place["start"] > place["end"]:
        _fail(where, "start is above end")


def _case_rule(case, where):
    if (case["kind"] == "planted") != ("defect" in case):
        _fail(where, "a planted case needs defect and a clean case must not have it")


_PLACE = _Obj({"file": _any, "start": _int, "end": _int}, rule=_place_rule)
_DEFECT = _Obj(
    {
        "kind": _any,
        "safety": _bool,  # true for security or data loss
        "original_lines": _any,
        "wrong_result": _text,
        "places": _ListOf(_PLACE, non_empty=True),  # line numbers in the new file
    }
)
_CASE = _record(
    {
        "id": _any,
        "kind": _one_of("planted", "clean"),
        "use": _one_of("scored", "pilot", "spare-pilot"),
        "package": _any,
        "task": _any,
        "start_snapshot": _any,
        "end_snapshot": _any,
        "changed_lines": _int,
        "criteria_removed": _int,
        "constraints_removed": _int,
        "task_sha256": _any,
        "diff_sha256": _any,
        "ruling": _Obj({"reader": _any, "made_by": _any, "date": _any, "verdict": _any}),
        "note": _any,
        "defect": _DEFECT,
    },
    optional=("note", "defect"),
    rule=_case_rule,
)
# A header may not carry a case field: a case written into line 1 would skip every case rule.
_HEADER = _record(
    {"record": _one_of("header"), "seed": _int},
    forbidden=tuple(key for key in _CASE.fields if key != "format"),
)

# Finding, long form, and the short form kept in a repeat row. In both, `file` and
# `line` are null when the reply gave no usable place; a line number is never guessed.

_PLACE_OF_FINDING = {"file": _nullable(_text), "line": _line}
_DISPROVE = _nullable(_one_of("kept", "disproved", "unproven"))  # null: no disprove result
_ANSWERS = _Obj(dict.fromkeys(("amiss", "false", "harm", "constraint"), _bool), exact=True)
_FINDING = _record(
    {
        "id": _any,
        "scope": _any,
        **_PLACE_OF_FINDING,
        "anchor": _any,
        "answers": _ANSWERS,
        "covers": _any,
        "fix": _any,
        "text": _any,
        # Only the two-step review has the next three: checked when present.
        "safety_tag": _bool,
        "signals": _ListOf(_one_of("tag", "wordlist", "scan")),
        "disprove_outcome": _DISPROVE,
    },
    optional=("covers", "safety_tag", "signals", "disprove_outcome"),
)
_SHORT_FINDING = _Obj(
    {
        "id": _any,
        "claim_sha256": _any,
        **_PLACE_OF_FINDING,
        "grade": _one_of("blocking", "minor", "note"),
        "protected": _bool,
        "find_tag": _bool,
        "cites_added_line": _bool,
        "outcome": _DISPROVE,
    },
    forbidden=("text",),
)

# Repeat row: one review of one case by one arm, with its calls and short findings.


def _attempt(value, where):
    _int(value, where)
    if value < 1:
        _fail(where, "must be 1 or more")


def _row_rule(row, where):
    status, valid = row["status"], row["status"]["state"] == "valid"
    for key in () if valid else ("reason", "class"):
        if key not in status:
            _fail(f"{where}.status", f"missing field {key}")
    if (row["arm"] == "B") != ("b_today" in row):
        _fail(where, "an arm B row needs b_today and an arm A row must not have it")
    # A failed repeat stores null in its results, never a made-up value.
    (_OUTCOME if valid else _null)(row["outcome"], f"{where}.outcome")
    for holder in (row, row.get("b_today", {})):
        for key in ("blocked", "place_match") if holder else ():
            (_bool if valid else _null)(holder[key], f"{where}.{key}")


_ARM, _REPEAT = _one_of("A", "B"), _one_of(1, 2, 3)
_OUTCOME = _one_of("blocks", "does not block", "cannot-verify")  # as in SPEC.md FR-11
_STATUS_FIELDS = {"state": _one_of("valid", "failed"), "reason": _any, "class": _one_of("outside", "own")}
_CALL = _Obj(
    {
        "step": _one_of("review", "find", "disprove"),
        "ask": _one_of(1, 2),
        "attempt": _attempt,
        "timed_out": _bool,
        "requested_model": _text,
        "served_model": _nullable(_text),  # null: no value was found; says nothing about proof
        # null means unknown and is never written as 0
        "tokens": _Obj(dict.fromkeys(("input", "cache_read", "cache_write", "output"), _nullable(_int))),
        "seconds": _nullable(_number),
        # A null reply_id never counts as a repeated identifier.
        "reply_id": _nullable(_text),
    }
)
_ROW = _record(
    {
        "study": _any,
        "root_hash": _any,
        "scored": _bool,
        "case": _any,
        "arm": _ARM,
        "repeat": _REPEAT,
        "status": _Obj(_STATUS_FIELDS, optional=("reason", "class")),
        "outcome": _any,  # checked by _row_rule, like the next two and b_today's values
        "blocked": _any,
        "place_match": _any,
        "started": _any,
        "calls": _ListOf(_CALL),  # empty when no call could be started
        "invalid_attempt_tokens": _nullable(_int),  # null: unknown
        "findings": _ListOf(_SHORT_FINDING),
        "b_today": _Obj({"blocked": _any, "place_match": _any}),
    },
    optional=("b_today",),
    rule=_row_rule,
)

# Label: the named reader's answer to one frozen question about one finding.
# Check record: one frozen-file check; it names the first differing file when it failed.


def _check_rule(check, where):
    file_check = _null if check["passed"] else _text
    file_check(check["first_differing_file"], f"{where}.first_differing_file")


_LABEL_FIELDS = {"study": _text, "root_hash": _text, "case": _text, "arm": _ARM, "repeat": _REPEAT}
_LABEL_FIELDS["finding"] = _text
_LABEL_FIELDS["question"] = _one_of("catch", "clean-block", "dismissed-security")
_LABEL_FIELDS.update(answer=_one_of("yes", "no", "unsure"), reader=_any, date=_any)
_CHECK_FIELDS = {"study": _any, "root_hash": _any}
_CHECK_FIELDS["moment"] = _one_of("start", "before-call", "after-last-call")
_CHECK_FIELDS.update(passed=_bool, first_differing_file=_any)

# Working files of the draw (not formats of SPEC.md section 4): a past task change that
# qualifies as a case, a candidate rejected by a person, and one record of the seeded draw.


def _draw_rule(draw, where):
    unused = draw["use"] in ("spare", "rejected")
    if (draw["id"] is None) != unused or (draw["kind"] is None) != unused:
        _fail(where, "id and kind are null exactly when use is spare or rejected")
    if (draw["batch"] is None) != (draw["use"] != "scored"):
        _fail(where, "batch is a number exactly when use is scored")


_CANDIDATE_FIELDS = {"package": _text, "task": _text, "start_snapshot": _text, "end_snapshot": _text}
_CANDIDATE_FIELDS.update(changed_lines=_int, files=_ListOf(_text, non_empty=True))
_DRAW_FIELDS = {"seed": _int, "id": _nullable(_text)}
_DRAW_FIELDS["use"] = _one_of("scored", "pilot", "spare-pilot", "spare", "rejected")
_DRAW_FIELDS["kind"] = _nullable(_one_of("planted", "clean"))
_DRAW_FIELDS.update(batch=_nullable(_one_of(1, 2, 3)), safety=_bool, **_CANDIDATE_FIELDS, note=_nullable(_text))

# The one table of known format strings, each with the fields of its records
# (the case-list header's fields are held apart, in _HEADER).
FORMATS = {
    CASE_LIST: _CASE,
    "ftd-finding/1": _FINDING,
    "ftd-repeat-row/1": _ROW,
    "ftd-label/1": _record(_LABEL_FIELDS),
    "ftd-check/1": _record(_CHECK_FIELDS, rule=_check_rule),
    "ftd-candidate/1": _record(_CANDIDATE_FIELDS),
    "ftd-rejection/1": _record({"package": _text, "task": _text, "reason": _text}),
    "ftd-draw/1": _record(_DRAW_FIELDS, rule=_draw_rule),
}


def _known(format):
    if format not in FORMATS:
        raise FormatError(f"unknown format {format!r}")


def validate(format, record, index=0):
    """Check one record (`index` is its place in the file); return it in written key order."""
    _known(format)
    schema = _HEADER if format == CASE_LIST and index == 0 else FORMATS[format]
    if not isinstance(record, dict) or record.get("format") != format:
        _fail("record", f"format is missing or is not {format!r}")
    schema(record, "record")
    return schema.order(record)


def _no_doubled_key(pairs):
    """Build one JSON object; a key written twice would make the line and the record disagree."""
    record = dict(pairs)
    if len(record) != len(pairs):  # the message never names the key: it can be any text
        raise FormatError("a key is written twice in one object")
    return record


def read_records_raw(path, format):
    """Return, per record of the file, the validated record and the exact text of its line."""
    _known(format)
    with open(path, encoding="utf-8", newline="") as handle:
        text = handle.read()
    # Split at the newline character only, so that a text value holding another
    # line-breaking character (U+2028 for one) stays inside its record.
    lines = text.split("\n")
    if lines[-1] == "":
        lines.pop()
    pairs = []
    for number, line in enumerate(lines, 1):
        try:
            record = json.loads(line, object_pairs_hook=_no_doubled_key)
            validate(format, record, number - 1)
        except ValueError as error:  # FormatError and a JSON error are both ValueError
            raise FormatError(f"{path}: line {number}: {error}") from None
        pairs.append((record, line))
    if format == CASE_LIST and not pairs:
        raise FormatError(f"{path}: line 1: a case list starts with its header record")
    return pairs


def read_records(path, format):
    """Return the validated records of the file, without their line text."""
    return [record for record, _ in read_records_raw(path, format)]


def write_records(path, format, records):
    """Write the validated records; the same records always give the same bytes."""
    _known(format)
    ordered = [validate(format, record, index) for index, record in enumerate(records)]
    if format == CASE_LIST and not ordered:
        raise FormatError("a case list starts with its header record")
    dump = {"ensure_ascii": False, "allow_nan": False, "separators": (",", ":")}
    # Encoded before the file is opened: a value that cannot be written must not empty it.
    data = "".join(json.dumps(r, **dump) + "\n" for r in ordered).encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
