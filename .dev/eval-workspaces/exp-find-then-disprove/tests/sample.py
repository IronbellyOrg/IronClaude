"""Build a made-up valid case set for the tests; no sample case file is committed.

Run as a script with one folder argument, it builds the full set there: 30 scored
cases (15 planted, five of them security or data loss, and 15 clean) and three pilot cases.
"""

import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ftd import formats  # noqa: E402

HEADER = {"format": formats.CASE_LIST, "record": "header", "seed": 7}
TASK = "# Task\n\nMake the second line upper case.\n\nAcceptance criteria:\n- The second line is upper case.\n"
DIFF_HEAD = "diff --git a/src/a.py b/src/a.py\n--- a/src/a.py\n+++ b/src/a.py\n"
DIFF = DIFF_HEAD + "@@ -1,3 +1,3 @@\n one\n-two\n+TWO\n three\n"
PILOTS = (("p1", "clean", "pilot"), ("p2", "planted", "pilot"), ("p3", "planted", "spare-pilot"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def secret_value():
    """A text that the secret patterns match, built from parts so that no file holds it."""
    return "s" + "k-" + "Ab3x" * 6


# name: a line shape the wider scan refuses; VALUE stands where the test puts `long_value()`
SHAPES = {
    "quoted assignment": 'api_key = "VALUE"',
    "json pair": '"api_key": "VALUE"',
    "upper-case environment name": "AWS_SECRET_ACCESS_KEY=VALUE",
    "bare assignment": "secret=VALUE",
    "phrase": "passphrase=VALUE",
}


def long_value():
    """40 letters and digits that no imported pattern matches alone, built at run time."""
    return "Ab3x" * 10


def folder_of(root, case):
    return Path(root) / ("scored" if case["use"] == "scored" else "pilot") / case["id"]


def record(case_id, kind, use, safety=False):
    case = {
        "format": formats.CASE_LIST,
        "id": case_id,
        "kind": kind,
        "use": use,
        "package": f"pkg-{case_id}",
        "task": "T1",
        "start_snapshot": "a" * 40,
        "end_snapshot": "b" * 40,
        "changed_lines": 2,
        "criteria_removed": 0,
        "constraints_removed": 0,
        "task_sha256": sha(TASK.encode()),
        "diff_sha256": sha(DIFF.encode()),
        "ruling": {"reader": "second-reader", "made_by": "a-person", "date": "2026-12-25", "verdict": "confirmed"},
    }
    if kind == "planted":
        place = {"file": "src/a.py", "start": 2, "end": 2}  # the one added line of DIFF
        case["defect"] = {"kind": "wrong-value", "safety": safety, "original_lines": "two"}
        case["defect"].update(wrong_result="The second line is wrong.", places=[place])
    return case


def add_folder(root, case):
    folder = folder_of(root, case)
    folder.mkdir(parents=True)
    (folder / "task.md").write_bytes(TASK.encode())
    (folder / "change.diff").write_bytes(DIFF.encode())
    return folder


def refresh(root, case):
    """Take the two fingerprints of the case again from its files, where they exist."""
    for name, key in (("task.md", "task_sha256"), ("change.diff", "diff_sha256")):
        path = folder_of(root, case) / name
        if path.is_file():
            case[key] = sha(path.read_bytes())


def write(root, records, header=HEADER):
    formats.write_records(Path(root) / "case-list.jsonl", formats.CASE_LIST, [header, *records])


def build(root, planted=1, clean=1, safety=0):
    """Build the set in `root`; return its case records, the three pilot cases first."""
    records = [record(*pilot) for pilot in PILOTS]
    for index in range(planted + clean):
        kind = "planted" if index < planted else "clean"
        records.append(record(f"c{index + 1:02d}", kind, "scored", safety=index < safety))
    Path(root).mkdir(parents=True, exist_ok=True)
    for case in records:
        add_folder(root, case)
    write(root, records)
    return records


if __name__ == "__main__":
    build(sys.argv[1], planted=15, clean=15, safety=5)
