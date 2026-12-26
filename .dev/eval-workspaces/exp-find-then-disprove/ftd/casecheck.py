"""Pass or refuse one saved case and the whole case list (SPEC.md decision 4, FR-01, FR-05 to FR-09).

Files are read only by the loading functions; every rule takes loaded data and returns
its refusals: a rule of one case as (code, sentence) pairs, a rule of the list as `Refusal`
values. A sentence is made of fixed words, file names of the layout, numbers and checked
identifiers: never of text from a record or a case file.
"""

import hashlib
import json
import re
from pathlib import Path
from typing import NamedTuple

from superclaude.cli.review.handoff.safety import _KEY_OPEN, _PATTERNS

from . import difflines, formats

FILES = ("task.md", "change.diff")
MAX_LINES, MAX_BYTES = 130, 24 * 1024
_SNAPSHOT = re.compile(r"[0-9a-f]{40}")
_SCORED_ID, _PILOT_ID = re.compile(r"c(?:0[1-9]|[12][0-9]|30)"), re.compile(r"p[1-3]")
# The list-level codes in the order they are returned; the last three only for the full set.
LIST_CODES = ("secret", "header-only", "bad-id", "repeated-id", "same-task", "second-package-no-note")
LIST_CODES += ("package-over-limit", "no-folder", "no-record", "extra-file", "scored-count", "pilot-mix", "safety-count")


class Refusal(NamedTuple):
    code: str
    case: str  # the checked identifier, or "-"
    sentence: str


def load_case(folder):
    """Entry names of a case folder and the bytes of its two files: the only file reads of a case."""
    names = sorted(entry.name for entry in Path(folder).iterdir())
    data = {}
    for name in FILES:
        path = Path(folder) / name
        if path.is_file() and not path.is_symlink():
            data[name] = path.read_bytes()
    return names, data


def file_rule(names, data):
    found = [("missing-file", f"{name} is not a regular file of the case folder") for name in FILES if name not in data]
    extra = sum(name not in FILES for name in names)
    if extra:
        found.append(("extra-file", f"the case folder holds {extra} entries besides task.md and change.diff"))
    return found


def hash_rule(record, data):
    pairs = (("task.md", "task_sha256"), ("change.diff", "diff_sha256"))
    return [
        ("changed-byte", f"{name} differs from the {key} of its record")
        for name, key in pairs
        if name in data and hashlib.sha256(data[name]).hexdigest() != record[key]
    ]


def _lines(data):
    return data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)


def size_rule(task, diff, line):
    """The stored bytes of both files plus the record's stored line, which counts as one line."""
    lines = _lines(task) + _lines(diff) + 1
    size = len(task) + len(diff) + len(line.encode("utf-8")) + 1
    found = []
    if lines > MAX_LINES:
        found.append(("over-lines", f"the case has {lines} lines; the limit is {MAX_LINES}"))
    if size > MAX_BYTES:
        found.append(("over-bytes", f"the case has {size} bytes; the limit is {MAX_BYTES}"))
    return found


def diff_rule(text):
    """Refusals of change.diff and, when it can be read, its lines per file (else None)."""
    try:
        files, deleted = difflines.read_diff(text)
    except difflines.DiffError as error:
        code = "cut-short-hunk" if error.code == "hunk" else "diff-path"
        return [(code, f"change.diff cannot be read: {error}")], None
    if not files and not deleted:
        return [("no-hunk", "change.diff holds no hunk")], files
    if not deleted and not any(lines.added for lines in files.values()):
        return [("empty-diff", "change.diff adds no line and deletes no line")], files
    return [], files


def snapshot_rule(record):
    return [
        ("snapshot-id", f"{key} is not a commit id of 40 characters from 0-9a-f")
        for key in ("start_snapshot", "end_snapshot")
        if not isinstance(record[key], str) or not _SNAPSHOT.fullmatch(record[key])
    ]


def has_criterion(task):
    """A top-level `- ` bullet after the line `Acceptance criteria:` and before the block ends."""
    inside = False
    for line in task.split("\n"):
        if not inside:
            inside = line.strip() == "Acceptance criteria:"
        elif line.strip():
            if not line.lstrip().startswith("- "):
                return False  # a heading or a label, indented or not, ends the block
            if line.startswith("- ") and not line[2:3].isspace() and line[2:3]:
                return True
    return False


def criterion_rule(task):
    return [] if has_criterion(task) else [("no-criterion", "task.md holds no acceptance criterion")]


def ruling_rule(ruling):
    keys = ("reader", "made_by", "date", "verdict")
    found = [("ruling-missing", f"the ruling has no {key}") for key in keys if not _is_text(ruling[key])]
    if _is_text(ruling["verdict"]) and ruling["verdict"] != "confirmed":
        found.append(("ruling-not-confirmed", "the ruling's verdict is not confirmed"))
    return found


def _is_text(value):
    return isinstance(value, str) and bool(value.strip())


def place_rule(places, files):
    """Each accepted place lies on shown lines of the diff and holds an added line (FR-06)."""
    found = []
    for position, place in enumerate(places, 1):
        lines = files.get(place["file"]) if isinstance(place["file"], str) else None
        span = range(place["start"], place["end"] + 1)
        if lines is None or not all(number in lines.shown for number in span):
            found.append(("place-outside-diff", f"accepted place {position} is not on lines the diff shows"))
        elif not any(number in lines.added for number in span):
            found.append(("place-no-added-line", f"accepted place {position} holds no line the change added"))
    return found


def line_forms(line):
    """A line as stored and without its first character (a diff line's marker)."""
    return line, line[1:]


# The experiment's own pattern: a name that says secret, then an assignment of 16 or more value characters.
_NAMES = "password|passwd|pwd|passphrase|secret|token|api_key|api-key|apikey"
_ASSIGNED = re.compile(rf"""(?i)(?:{_NAMES})[A-Za-z0-9_-]*["']?[ \t]*[:=][ \t]*["']?[A-Za-z0-9/+=_-]{{16,}}""")


def is_secret(text):
    found = bool(_KEY_OPEN.search(text)) or any(pattern.search(text) for _, pattern, _ in _PATTERNS)
    return found or bool(_ASSIGNED.search(text))


def secret_lines(text):
    """Numbers of the lines that a secret pattern matches, as stored or without the first character."""
    lines = enumerate(text.split("\n"), 1)
    return [number for number, line in lines if any(is_secret(form) for form in line_forms(line))]


def secret_rule(name, text):
    return [("secret", f"{name} line {number} matches a secret pattern") for number in secret_lines(text)]


def text_rule(data):
    """A refusal for each file that is not valid UTF-8, and the text of each file that is."""
    found, texts = [], {}
    for name in data:
        try:
            texts[name] = data[name].decode("utf-8")
        except UnicodeDecodeError:
            found.append(("not-utf8", f"{name} is not valid UTF-8"))
    return found, texts


def check_case(folder, record, line):
    """Every refusal of one case; `record` and `line` are one pair of `formats.read_records_raw`."""
    names, data = load_case(folder)
    refusals, texts = text_rule(data)
    found = file_rule(names, data) + refusals
    # From here on a rule runs only when the files it needs are there and readable.
    found += hash_rule(record, {name: data[name] for name in texts})
    if len(texts) == len(FILES):
        found += size_rule(data["task.md"], data["change.diff"], line)
    files = None
    if "change.diff" in texts:
        refusals, files = diff_rule(texts["change.diff"])
        found += refusals
    found += snapshot_rule(record)
    if "task.md" in texts:
        found += criterion_rule(texts["task.md"])
    found += ruling_rule(record["ruling"])
    if files is not None and "defect" in record:
        found += place_rule(record["defect"]["places"], files)
    for name in texts:
        found += secret_rule(name, texts[name])
    return [Refusal(code, record["id"], sentence) for code, sentence in found]


def _kind(path):
    """A symbolic link is never followed: it counts neither as a directory nor as a regular file."""
    return "link" if path.is_symlink() else "dir" if path.is_dir() else "file"


def load_list(cases_folder):
    """The raw pairs of the case list and the entries of the cases folder, of pilot/ and of scored/.

    A list that cannot be read is no refusal: the error goes to the caller.
    """
    root = Path(cases_folder)  # Path drops a trailing slash, so a linked folder is seen as a link
    path = root / "case-list.jsonl"
    if root.is_symlink() or path.is_symlink():
        raise OSError("the cases folder and case-list.jsonl may not be symbolic links")
    pairs = formats.read_records_raw(path, formats.CASE_LIST)
    entries = {"": {entry.name: _kind(entry) for entry in root.iterdir()}}
    for name in ("pilot", "scored"):
        folder = root / name
        entries[name] = {entry.name: _kind(entry) for entry in folder.iterdir()} if entries[""].get(name) == "dir" else {}
    return pairs, entries


def _texts(value):
    """Every key and every text value of a decoded line, at every depth."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield key
            yield from _texts(item)
    elif isinstance(value, list):
        for item in value:
            yield from _texts(item)


def _named(name):
    """An entry is named in a sentence only when its name has the form of an identifier."""
    return f" ({name})" if _SCORED_ID.fullmatch(name) or _PILOT_ID.fullmatch(name) else ""


def _same(value):
    return json.dumps(value, sort_keys=True)


def _sub(record):
    return "scored" if record["use"] == "scored" else "pilot"


def list_cases(pairs):
    """Per case record: its line number, the record, its stored line, and its identifier or `-` (the bad-id rule)."""
    cases = []
    for number, (record, line) in enumerate(pairs[1:], 2):
        pattern = _SCORED_ID if record["use"] == "scored" else _PILOT_ID
        valid = isinstance(record["id"], str) and pattern.fullmatch(record["id"])
        cases.append((number, record, line, record["id"] if valid else "-"))
    return cases


def _owners(cases):
    """The first record of each checked identifier: the one its folder belongs to."""
    seen, owners = set(), []
    for case in cases:
        if case[3] != "-" and case[3] not in seen:
            seen.add(case[3])
            owners.append(case)
    return owners


def list_secret_rule(pairs, cases):
    names = {1: "-", **{number: name for number, _, _, name in cases}}
    return [
        Refusal("secret", names[number], f"case-list.jsonl line {number} matches a secret pattern")
        for number, (record, line) in enumerate(pairs, 1)
        if is_secret(line) or any(is_secret(part) for text in _texts(record) for part in text.split("\n"))
    ]


def id_rule(cases):
    found = [] if cases else [Refusal("header-only", "-", "the case list holds no case record")]
    owners = _owners(cases)
    for case in cases:
        number, name = case[0], case[3]
        if name == "-":
            found.append(Refusal("bad-id", "-", f"the record on line {number} of case-list.jsonl has no valid identifier"))
        elif case not in owners:
            found.append(Refusal("repeated-id", name, f"the record on line {number} of case-list.jsonl repeats an identifier"))
    return found


def task_rule(cases):
    """No task twice; at most one scored case per package, a second one only with a note (FR-01)."""
    found, seen, packages = [], set(), {}
    for number, record, _, name in cases:
        where = f"the record on line {number} of case-list.jsonl"
        task = _same([record["package"], record["task"]])
        if task in seen:
            found.append(Refusal("same-task", name, f"{where} has the package and task of an earlier record"))
        seen.add(task)
        if record["use"] == "scored":
            earlier = packages.setdefault(_same(record["package"]), [])
            if len(earlier) >= 2:
                found.append(Refusal("package-over-limit", name, f"{where} is the third scored case of its package, or a later one"))
            elif earlier and earlier[0] != task and not _is_text(record.get("note")):
                found.append(Refusal("second-package-no-note", name, f"{where} is the second scored case of its package and has no note"))
            earlier.append(task)
    return found


def folder_rule(cases, entries):
    """Every record has its folder, every folder its record, and nothing else lies beside the cases."""
    owned = [(_sub(record), name) for _, record, _, name in _owners(cases)]
    found = [Refusal("no-folder", name, f"{sub}/{name} is not a folder") for sub, name in owned if entries[sub].get(name) != "dir"]
    for sub in ("pilot", "scored"):
        for name, kind in sorted(entries[sub].items()):
            if kind != "dir":
                found.append(Refusal("extra-file", "-", f"{sub}/ holds an entry{_named(name)} that is not a folder"))
            elif (sub, name) not in owned:
                found.append(Refusal("no-record", "-", f"a folder{_named(name)} under {sub}/ belongs to no record"))
    for name, kind in sorted(entries[""].items()):
        if name not in ("case-list.jsonl", "pilot", "scored") or (name != "case-list.jsonl" and kind != "dir"):
            found.append(Refusal("extra-file", "-", "the cases folder holds an entry that does not belong to the layout"))
    return found


def full_rule(cases):
    """The counts of the full set (FR-01, FR-07); a partial list is not held to them."""
    found, records = [], [record for _, record, _, _ in cases]
    scored = [record["kind"] for record in records if record["use"] == "scored"]
    if (len(scored), scored.count("planted")) != (30, 15):
        found.append(Refusal("scored-count", "-", "the full set needs 30 scored cases: 15 planted and 15 clean"))
    others = sorted((record["use"], record["kind"]) for record in records if record["use"] != "scored")
    if others != [("pilot", "clean"), ("pilot", "planted"), ("spare-pilot", "planted")]:
        found.append(Refusal("pilot-mix", "-", "the full set needs one clean pilot, one planted pilot and one planted spare pilot"))
    safety = sum(record["use"] == "scored" and record.get("defect", {}).get("safety") is True for record in records)
    if safety != 5:
        found.append(Refusal("safety-count", "-", f"{safety} scored planted cases are security or data loss; the full set needs exactly 5"))
    return found


def check_list(cases_folder, full=False):
    """Every refusal of the case list, rule by rule, then those of each case in list order; an empty list means pass."""
    pairs, entries = load_list(cases_folder)
    cases = list_cases(pairs)
    found = list_secret_rule(pairs, cases) + id_rule(cases) + task_rule(cases) + folder_rule(cases, entries)
    found += full_rule(cases) if full else []
    found.sort(key=lambda refusal: LIST_CODES.index(refusal.code))  # a stable sort: by rule, then in list order
    for _, record, line, name in _owners(cases):
        if entries[_sub(record)].get(name) == "dir":
            found += check_case(Path(cases_folder) / _sub(record) / name, record, line)
    return found
