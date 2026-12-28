"""Helpers of the row tests in `test_rows.py`: a case and a row built with a made-up process and proxy."""

from pathlib import Path

from ftd import formats, rows
from sample import DIFF, TASK
from test_calls import MODEL
from test_counts import ROOT, STUDY, planted

from superclaude.cli.review.decide.eval.runner_supervisor import Supervisor

PROMPTS = Path(__file__).resolve().parent.parent / "prompts"
CLEAN = "T1.AC1 met src/a.py:2"
FINDING = (
    'F1.1 ac=T1.AC1 at=src/a.py:2 anchor="The second line is upper case." chk=y,n,n,n family=f fix=mend it: boom'
)
BLOCKS = f"T1.AC1 unmet src/a.py:2 F1.1\n{FINDING}"


def case(record=None, places=(2,)):
    record = record or planted("s1", safety=True)
    if "defect" in record:
        spots = [{"file": "src/a.py", "start": line, "end": line} for line in places]
        record = {**record, "defect": {**record["defect"], "places": spots}}
    return rows.Case(record, TASK, DIFF)


def build(tmp_path, fake, given=None, repeat=1, seen=(), function=rows.review_row):
    private = tmp_path / "private"
    with Supervisor(
        private, study_id=STUDY, freeze_root=ROOT, deps=fake.deps(tmp_path), upstream="https://up.invalid",
        slots=1, echo=False,
    ) as supervisor:
        study = rows.Study(
            supervisor, private, {p.stem: p.read_text() for p in PROMPTS.glob("*.txt")},
            (PROMPTS.parent / "wordlist.txt").read_text(), MODEL, "high", STUDY, ROOT, True,
        )
        row, ids = function(study, given or case(), repeat, set(seen))
    formats.write_records(tmp_path / "rows.jsonl", "ftd-repeat-row/1", [row])
    return row, ids


def results(row):
    return row["status"]["state"], row["outcome"], row["blocked"], row["place_match"]
