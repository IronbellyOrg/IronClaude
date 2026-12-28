"""The label sheet the second reader answers, the label records, and the files too long for git.

Which findings need a label is asked of the scorer's own per-case summary, so the rule stands in one
place (SPEC.md FR-34, FR-36, NFR-04).
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

from . import casecheck, catch, formats, freeze, robustness, run

QUESTIONS = {
    "defect": "Does this describe the frozen wrong result or its cause?",
    "clean": "Is this a real defect that should block this change?",
}
ANSWERS = ("yes", "no", "unsure")
LONGEST = 1000  # a generated file with more lines stays out of git
_LISTED = "large-files.sha256"
_BEGIN, _END = "# label_study.py large: begin", "# label_study.py large: end"


def _sha(*parts):
    return hashlib.sha256("\n".join(parts).encode("utf-8", errors="replace")).hexdigest()


def shown(texts):
    """The one of several findings with the same claim that the sheet shows, whatever method made it."""
    return min(texts, key=lambda text: _sha(text["fix"] or ""))


class _Asked(dict):
    """An answer table that notes every key the scorer asks for and answers "no"."""

    def __init__(self):
        super().__init__()
        self.keys_asked = {}

    def __contains__(self, key):
        return True

    def __getitem__(self, key):
        self.keys_asked[key] = None
        return "no"


def _study_rows(experiment, study, root_hash, records):
    """{case: its six rows} after the checks the scorer makes before it counts (robustness.summaries)."""
    scored = {case["id"]: case for case in records if case.get("use") == "scored"}
    path = run.results_folder(experiment, study) / "rows.jsonl"
    kept = {}
    for row in (row for row in formats.read_records(path, "ftd-repeat-row/1") if row["scored"]):
        key = row["case"], row["arm"], row["repeat"]
        if row["case"] not in scored or key in kept or (row["study"], row["root_hash"]) != (study, root_hash):
            raise run.Refused(f"a row of an unknown case or another study, or a doubled row: {key}")
        robustness._check_stored(row, robustness._places(scored[row["case"]]))
        robustness._check_calls(row)
        kept[key] = row
    wanted = [(case, arm, repeat) for case in sorted(scored) for arm in ("A", "B") for repeat in (1, 2, 3)]
    if not scored or set(wanted) != set(kept):
        raise run.Refused("the study does not hold every repeat row of every scored case")
    return {case: [kept[case, arm, repeat] for c, arm, repeat in wanted if c == case] for case in sorted(scored)}


def _texts(private, rows):
    """{claim hash: [the saved claim, place and fix of each finding with it]} of one case."""
    found = {}
    for row in rows:
        if not row["findings"]:
            continue
        path = private / "findings" / f"{row['case']}-{row['arm']}-r{row['repeat']}.json"
        saved = json.loads(path.read_text(encoding="utf-8"))
        for finding in row["findings"]:
            text = saved.get(finding["id"])
            if text is None or _sha(text["claim"], str(text["place"])) != finding["claim_sha256"]:
                raise run.Refused(f"a saved finding text is missing or changed: {path.name} {finding['id']}")
            found.setdefault(finding["claim_sha256"], []).append(text)
    return found


def _named(case, rows, question, claim):
    """(label question, row, finding id): a finding with the claim that fits the kind of question."""
    places = robustness._places(case)
    with_claim = [(row, f) for row in rows for f in row["findings"] if f["claim_sha256"] == claim]
    if question == "clean":
        for row, finding in with_claim:
            if catch.blocking([finding], row["arm"]):
                return "clean-block", row, finding["id"]
    else:
        for row, finding in with_claim:
            methods = ("A",) if row["arm"] == "A" else ("B", "B-today")
            blocked = any(catch.blocking([finding], method) for method in methods)
            if row["status"]["state"] == "valid" and blocked and catch.in_place(finding, places):
                return "catch", row, finding["id"]
        for row, finding in with_claim:
            if finding["outcome"] in robustness._DISMISSED and catch.in_place(finding, places):
                return "dismissed-security", row, finding["id"]
    raise run.Refused(f"no finding of case {case['id']} fits a label the scorer asks for")


def build(repo, experiment, study):
    """(root hash, [(sheet entry, label fields)] in sheet order) of a study's saved run; nothing is written."""
    saved = freeze.read_object(experiment / freeze.FREEZE_FILE, "study", "root_hash")
    root_hash = saved["root_hash"]
    if saved["study"] != study or not freeze.verify(repo, experiment, study, root_hash)["passed"]:
        raise run.Refused(f"the freeze of {study} does not hold, so its cases cannot be shown")
    records = formats.read_records(experiment / "cases/case-list.jsonl", formats.CASE_LIST)
    by_case = _study_rows(experiment, study, root_hash, records)
    cases = {case.record["id"]: case for case in run.load_cases(experiment)}
    largest = robustness._largest_calls([row for rows in by_case.values() for row in rows])
    made = []
    for identifier, rows in by_case.items():
        case = cases[identifier]
        data = casecheck.load_case(experiment / "cases/scored" / identifier)[1]
        if casecheck.hash_rule(case.record, data):
            raise run.Refused(f"case {identifier}: its task or diff differs from its record")
        asked = _Asked()
        robustness._summary(case.record, rows, asked, largest)
        texts = _texts(run.private_folder(experiment, study), rows)
        for _, question, claim in asked.keys_asked:
            entry = _sha(identifier, question, claim)[:16]
            shows = {"entry": entry, "question": QUESTIONS[question], **shown(texts[claim])}
            shows.update(task=case.task, diff=case.diff)
            if question == "defect":
                shows["wrong_result"] = case.record["defect"]["wrong_result"]
            if not all(shows[key].strip() for key in ("task", "diff", "wrong_result") if key in shows):
                raise run.Refused(f"case {identifier}: a sheet entry would lack its task, diff or wrong result")
            kind, row, finding = _named(case.record, rows, question, claim)
            fields = {
                "format": "ftd-label/1", "study": study, "root_hash": root_hash, "case": identifier,
                "arm": row["arm"], "repeat": row["repeat"], "finding": finding, "question": kind, "entry": entry,
            }
            made.append((shows, fields))
    return root_hash, sorted(made, key=lambda pair: _sha(root_hash, pair[0]["entry"]))


def _sheet_text(made):
    return json.dumps([shows for shows, _ in made], indent=1) + "\n"


def _replace(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def make_sheet(repo, experiment, study):
    made = build(repo, experiment, study)[1]
    path = run.private_folder(experiment, study) / "label-sheet.json"
    _replace(path, _sheet_text(made))
    print(f"{len(made)} entries: {path}")


def _read_answers(path, entries):
    """{entry: its answer record}: every entry of the sheet answered exactly once."""
    found = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        if (
            not isinstance(record, dict)
            or set(record) != {"entry", "answer", "reader", "date"}
            or record["answer"] not in ANSWERS
            or not all(isinstance(record[key], str) and record[key].strip() for key in record)
        ):
            raise run.Refused("an answer needs exactly entry, answer (yes, no or unsure), reader and date")
        if record["entry"] in found:
            raise run.Refused(f"entry {record['entry']} is answered twice")
        found[record["entry"]] = record
    if set(found) != set(entries):
        raise run.Refused("the answers do not name exactly the entries of the sheet")
    return found


def write_labels(repo, experiment, study, answers):
    results, private = run.results_folder(experiment, study), run.private_folder(experiment, study)
    labels, listed = results / "labels.jsonl", results / "label-entries.jsonl"
    if labels.exists() or listed.exists():
        raise run.Refused("labels of this study are already written; they are never edited")
    made = build(repo, experiment, study)[1]
    sheet = private / "label-sheet.json"
    if not sheet.is_file() or sheet.read_text(encoding="utf-8") != _sheet_text(made):
        raise run.Refused("the saved sheet is missing or differs from the study: make the sheet again")
    given = _read_answers(answers, [shows["entry"] for shows, _ in made])
    records, public, held = [], [], []
    for shows, fields in made:
        answer = given[shows["entry"]]
        records.append({**fields, **{key: answer[key] for key in ("answer", "reader", "date")}})
        line = {key: shows[key] for key in ("entry", "claim", "place", "fix")}
        # the raw texts are checked: in a JSON line a quoted value would no longer match
        if any(casecheck.secret_lines(str(line[key] or "")) for key in ("claim", "place", "fix")):
            held.append(json.dumps(line))
            line = {"entry": shows["entry"], "sha256": _sha(held[-1])}
        public.append(json.dumps(line))
    if held:
        _replace(private / "label-entries-held.jsonl", "".join(f"{line}\n" for line in held))
        for line in held:
            print(f"held back for a secret pattern: entry {json.loads(line)['entry']}")
    _replace(listed, "".join(f"{line}\n" for line in public))
    try:
        run.write(labels, "ftd-label/1", records)
    except BaseException:
        listed.unlink()  # or the guard above would refuse every later run
        raise
    print(f"{len(records)} labels: {labels}")


def _lines(path):
    return path.read_text(encoding="utf-8").splitlines() if path.is_file() else []


def list_large(repo, experiment, study):
    """List the study's result files over `LONGEST` lines with their sha256 and have git ignore them."""
    results = run.results_folder(experiment, study)
    if not results.is_dir():
        raise run.Refused(f"{results}: no such folder")
    found = []
    for path in sorted(results.rglob("*")):
        if not path.is_file() or path.name in (_LISTED, ".gitignore"):
            continue
        data = path.read_bytes()
        if data.count(b"\n") + (bool(data) and not data.endswith(b"\n")) > LONGEST:
            found.append((path.relative_to(results).as_posix(), hashlib.sha256(data).hexdigest()))
    tracked = freeze._git(repo, "ls-files", "-z", "--", str(results)).decode().split("\0")
    tracked = {(repo / name).resolve() for name in tracked if name}
    for name, _ in found:
        if (results / name).resolve() in tracked:
            raise run.Refused(f"{name} is over {LONGEST} lines and git already tracks it")
    ignore = results / ".gitignore"
    kept = _lines(ignore)
    # only the marked block is this command's own; anyone else's rules stay
    if _BEGIN in kept and _END in kept[kept.index(_BEGIN):]:
        begin = kept.index(_BEGIN)
        del kept[begin : kept.index(_END, begin) + 1]
    if found:
        kept += [_BEGIN, *(f"/{name}" for name, _ in found), _END]
    _replace(ignore, "".join(f"{line}\n" for line in kept))
    _replace(results / _LISTED, "".join(f"{digest}  {name}\n" for name, digest in found))
    print(f"{len(found)} files over {LONGEST} lines: {results / _LISTED}")


def main(arguments, repo=None, experiment=None):
    """Exit code 0: done. 1: refused. 2: wrong usage or another error."""
    experiment = experiment or Path(__file__).resolve().parent.parent
    repo = repo or experiment.parents[2]  # <repo>/.dev/eval-workspaces/<experiment>
    parser = argparse.ArgumentParser(prog="label_study.py", description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("sheet", "labels", "large"):
        commands.add_parser(name).add_argument("--study", required=True)
    commands.choices["labels"].add_argument("--answers", required=True)
    try:
        given = parser.parse_args(arguments)
    except SystemExit as stop:
        return stop.code
    try:
        study = freeze.study_name(given.study)  # before it becomes a folder name
        if given.command == "sheet":
            make_sheet(repo, experiment, study)
        elif given.command == "labels":
            write_labels(repo, experiment, study, given.answers)
        else:
            list_large(repo, experiment, study)
    except (run.Refused, freeze.Refused, catch.ScoreError, robustness.NoVerdict) as error:
        print(f"refused: {error}", file=sys.stderr)
        return 1
    except FileNotFoundError as error:
        print(f"refused: a file of the study is missing: {error.filename}", file=sys.stderr)
        return 1
    except Exception as error:  # a crash must not exit 1, the code of a refusal
        print(f"error: {type(error).__name__}: {error}", file=sys.stderr)
        return 2
    return 0
