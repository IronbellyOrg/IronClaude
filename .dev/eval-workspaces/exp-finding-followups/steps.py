"""The hand steps of the finding follow-ups experiment (issue 1674, part 7): one function each, no rule of their own.

Run as `uv run python steps.py <step> <values>`; a stage is `trial`, `1` or `2`. No model is started here.
"""

import json
import os
import pathlib
import shutil
import sys
import tempfile

import answer
import collect as collector
import drafts
import freeze as freezer
import issues
import notes
import readers
import score as scorer

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
EXPORT = pathlib.Path(tempfile.gettempdir()) / "exp-1674-export"
ROLES = {"trial": "pilot", "1": "stage1", "2": "stage2"}


def _json(path, none=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else none


def _rule():
    return _json(HERE / "pass-rule.json")


def _packages(stage=None):
    return [each for each in _json(HERE / "cases.json")["packages"] if stage is None or each["role"] == ROLES[stage]]


def _findings(stage=None):
    kept = {name for package in _packages(stage) for name in package["kept"]}
    return [row for row in notes.load_findings(str(REPO), _rule()["pool_commit"]) if row["id"] in kept]


def _issues():
    return issues.load_snapshot(HERE / "local" / "issues")


def _file(kind, stage):
    return HERE / "local" / "rows" / f"{kind}-{stage}.json"


def _rows(kind, stage):
    return _json(_file(kind, stage), [])  # a row file that does not exist reads as no rows


def _write(files):
    """Write {path: text} through part files: all renamed at the end, or no part file and no new file stays."""
    new = [path for path in files if not path.exists()]
    parts = {path: path.with_name(path.name + ".part") for path in files}
    try:
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            parts[path].unlink(missing_ok=True)  # a link left here would be written through
            parts[path].write_text(text, encoding="utf-8")
        for path, part in parts.items():
            part.replace(path)
    except BaseException:
        for path in [*parts.values(), *new]:
            path.unlink(missing_ok=True)
        raise


def _guard():
    if (HERE / "freeze.json").exists() and (difference := freezer.check(HERE, REPO, EXPORT)):
        raise SystemExit(difference)


def cases():
    with tempfile.TemporaryDirectory() as folder:
        out = pathlib.Path(folder) / "cases.json"
        notes.write_cases(str(REPO), _rule()["pool_commit"], out)
        if out.read_bytes() != (HERE / "cases.json").read_bytes():
            raise SystemExit("cases.json differs from a new build")
    print("cases.json is unchanged")


def snapshot():
    _guard()
    if (HERE / "local" / "issues" / "snapshot.json").exists():
        return print("skipped: the snapshot exists")
    issues.main(HERE / "local" / "issues")


def export():
    if EXPORT.exists():
        return print(f"skipped: {EXPORT} exists")
    listed = freezer.build_export(REPO, _rule()["pool_commit"], _findings(), HERE / "local" / "issues", EXPORT)
    print(f"{len(listed)} files in {EXPORT}")


def answer_packets(stage):
    _guard()
    paths = {name["package"]: HERE / "local" / "packets" / f"answer-{name['package']}.md" for name in _packages(stage)}
    if all(path.exists() for path in paths.values()):
        return print(f"skipped: the answering packets of stage {stage} exist")
    findings, rows, pool = _findings(stage), _issues(), _rule()["pool_commit"]
    _write({path: answer.build_packet(str(REPO), pool, name, [each for each in findings if each["package"] == name],
                                      rows, EXPORT) for name, path in paths.items()})
    print(*paths.values(), sep="\n")


def collect(stage, role, packet, record):
    if stage != "trial" and not (HERE / "freeze.json").exists():
        raise SystemExit("freeze.json does not exist: no scored call is collected")
    _guard()
    packet = HERE / "local" / "packets" / pathlib.Path(packet).name  # only the name counts: the leak check allows it
    call_id, usage = f"{role}-{packet.stem}", _rows("usage", stage)
    if any(row["call_id"] == call_id for row in usage):
        return print(f"skipped: {call_id} has its usage row")
    record = "" if record == "none" else os.path.abspath(record)
    rule, sections, seat = _rule(), _json(_file("sections", stage), {}), role
    if role == "answer":
        name = packet.stem.removeprefix("answer-")
        shape = "answers", "finding_id", next(each["kept"] for each in _packages(stage) if each["package"] == name)
    else:
        at = int(packet.stem.rsplit("-", 1)[1]) - 1  # packets are numbered from 1
        if role == "check":
            checked = _rows("checks", stage)[at]
            seat, numbers = checked["reader"], [sections[checked["item_id"]]["number"]]
        else:
            size = rule["packet_size"]
            numbers = sorted(each["number"] for each in sections.values())[at * size:(at + 1) * size]
        shape = "checks" if role == "check" else "ratings", "item", numbers
    row, reply = collector.collect_call(record or None, packet, EXPORT, HERE / "local" / "replies", call_id, stage, role,
                                        rule["models"][seat], *shape)
    made = []
    if role == "check":  # a failed check call still has its row, with empty fields
        made = [readers.check_row(reply, sections[checked["item_id"]], checked["item_id"], stage, seat, str(REPO),
                                  rule["pool_commit"])]
    elif role != "answer" and reply:
        made = readers.rating_rows(reply, sections, stage, role, str(REPO), rule["pool_commit"], _issues())
    if made:
        _write({_file("ratings", stage): json.dumps([*_rows("ratings", stage), *made])})
    _write({_file("records", stage): json.dumps({**_json(_file("records", stage), {}), call_id: record})})
    _write({_file("usage", stage): json.dumps([*usage, row])})  # last: a call with its usage row is collected
    print(call_id, row["status"], row["served_model"])


def check_answers(stage):
    _guard()
    if _file("answers", stage).exists():
        return print(f"skipped: the answer rows of stage {stage} exist")
    rule, findings, known, rows = _rule(), _findings(stage), _issues(), []
    usage, records = _rows("usage", stage), _json(_file("records", stage), {})
    for name in (each["package"] for each in _packages(stage)):
        call_id, reply = f"answer-answer-{name}", None
        mine = [row for row in usage if row["call_id"] == call_id]
        if len(mine) != 1:
            raise SystemExit(f"{name}: {len(mine)} usage rows, one is needed")
        if mine[0]["status"] == "valid":
            if not records.get(call_id):
                raise SystemExit(f"{name}: no saved record path")
            reply = collector.load_reply(HERE / "local" / "replies" / f"{call_id}.json", records[call_id])
        rows += answer.check_reply(str(REPO), rule["pool_commit"],
                                   [each for each in findings if each["package"] == name], reply, known, stage)
    drafts.apply_serious(rows, findings, rule["serious_words"])
    every, both = (_rows("answers", "1"), _findings("1") + findings) if stage == "2" else ([], findings)
    groups = [group for group in drafts.join(every + rows, both)[0] if group["stage"] == stage]
    folder = HERE / "local" / "drafts" / stage
    try:
        made, stats = drafts.write_drafts(groups, every + rows, both, folder)
        _write({_file("drafts", stage): json.dumps(made), _file("answers", stage): json.dumps(rows)})
    except BaseException:
        shutil.rmtree(folder, ignore_errors=True)
        raise
    print(f"{len(rows)} answer rows", stats)


def reader_packets(stage):
    _guard()
    if _file("sections", stage).exists():
        return print(f"skipped: the reader packets of stage {stage} exist")
    stages = ["trial"] if stage == "trial" else ["1", "2"]
    rows = [row for each in stages for row in _rows("answers", each)]  # every stage, as the scorer reads them
    findings, drafted, rule = [row for each in stages for row in _findings(each)], _rows("drafts", stage), _rule()
    items = readers.select(rows, stage, rule)
    sections = readers.sections(items, rows, findings, drafted, _issues(), str(REPO), rule["pool_commit"])
    texts = readers.packets(sections, EXPORT, rule)
    files = {HERE / "local" / "packets" / f"reader-{stage}-{at}.md": text for at, text in enumerate(texts, 1)}
    kept = [row for row in _rows("ratings", stage) if row["reader"] != "scan"]
    files[_file("ratings", stage)] = json.dumps(kept + readers.scan_rows(drafted, items, stage))
    files[_file("items", stage)], files[_file("sections", stage)] = json.dumps(items), json.dumps(sections)
    _write(files)  # the sections are renamed last
    print(*list(files)[:len(texts)], sep="\n")


def check_packets(stage):
    _guard()
    if _file("checks", stage).exists():
        return print(f"skipped: the check packets of stage {stage} exist")
    found = readers.check_packets(_rows("ratings", stage), _json(_file("sections", stage), {}), EXPORT)
    files = {HERE / "local" / "packets" / f"check-{stage}-{at}.md": each["text"] for at, each in enumerate(found, 1)}
    files[_file("checks", stage)] = json.dumps([{"item_id": e["item_id"], "reader": e["reader"]} for e in found])
    _write(files)
    print(*list(files)[:-1], sep="\n")


def freeze():
    if (HERE / "freeze.json").exists():
        raise SystemExit("freeze.json exists: run `void` first")
    trial = _json(HERE / "trial.json", {})
    freezer.refuse(HERE, trial)  # before the export is removed, so that a refused freeze changes nothing
    shutil.rmtree(EXPORT, ignore_errors=True)
    listed = freezer.build_export(REPO, _rule()["pool_commit"], _findings(), HERE / "local" / "issues", EXPORT)
    made = freezer.make_freeze(HERE, REPO, listed, trial, freezer.HELPERS)
    _write({HERE / "local" / "export-list.json": freezer.export_text(listed),
            HERE / "freeze.json": json.dumps(made, indent=1, sort_keys=True) + "\n"})
    print("freeze.json written")


def verify(*served):
    frozen = (HERE / "freeze.json").exists()
    difference = freezer.check(HERE, REPO, EXPORT, served) if frozen else "freeze.json does not exist"
    print(difference or "the freeze holds")
    if difference:
        raise SystemExit(1)


def decide():
    _guard()
    answers, ratings, rule = _rows("answers", "1"), _rows("ratings", "1"), _rule()
    cases = _json(HERE / "cases.json")
    why = scorer.incomplete(answers, ratings, cases, rule, "1") or scorer.stop(answers, ratings, rule)
    print(why or "stage 2 may start")
    if why:
        raise SystemExit(1)


def score():
    _guard()
    number = 1
    while (out := HERE / "local" / f"result-{number}").exists():
        number += 1
    out.mkdir(parents=True)
    for name, kind in (("answers", "answer"), ("ratings", "rating"), ("usage", "usage")):
        rows = [row for stage in ("1", "2") for row in _rows(name, stage)]
        scorer.write_rows(out / f"{name}.csv", kind, rows, scan=lambda path: (0, ""))  # masked only: never leaves local/
    answers, ratings, usage = (scorer.read_rows(out / f"{name}.csv") for name in ("answers", "ratings", "usage"))
    rule, cases = _rule(), _json(HERE / "cases.json")
    scorer.write_result(out, scorer.outcome(answers, ratings, cases, rule), answers, ratings, usage,
                        _rows("drafts", "1") + _rows("drafts", "2"), _findings("1") + _findings("2"), cases, rule,
                        scan=drafts.run_scan, voided=freezer.voids(HERE))
    local = HERE / "local"
    listed = [path for top in (out, local / "packets", local / "drafts", local / "replies")
              for path in sorted(top.rglob("*")) if path.is_file()]
    data = json.loads((out / "result.json").read_text(encoding="utf-8"))
    data["sha256"] = {path.relative_to(HERE).as_posix(): freezer._hash(path) for path in listed}
    public = {HERE / "result.md": (out / "result.md").read_text(encoding="utf-8"),
              HERE / "result.json": json.dumps(data, sort_keys=True) + "\n"}
    for path, text in public.items():  # both are asked first: neither file is replaced when one is flagged
        if scorer._write(path, text, drafts.run_scan, probe=True):
            scorer._write(path, text, drafts.run_scan)  # raises with the kind of hit, never the text
    for path, text in public.items():
        scorer._write(path, text, drafts.run_scan)
    print((out / "result.md").read_text(encoding="utf-8").splitlines()[-1], out)


def void():
    print(freezer.void(HERE))


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
