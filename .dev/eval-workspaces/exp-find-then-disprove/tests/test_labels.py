"""The label sheet, the label records and the list of large files (`ftd/labels.py`), over a made-up run."""

import json
from collections import Counter

import pytest
from ftd import formats, freeze, labels, run, score
from sample import secret_value, sha
from test_freeze import STUDY, commit, git
from test_run import FOUND, Brain, command, results, rows_of, study

assert study  # the fixture of the scored-run tests: a frozen study of four planted cases and one clean case


class Reader(Brain):
    """s1's finding comes out unproven, s2's disproved, and the clean case c1 is blocked by find, then disprove."""

    def reply(self, prompt):
        step, case, text = super().reply(prompt)
        if step == "find" and case == "s1":  # its anchor is in the task, so today's grading blocks on it
            text = text.replace("The second line is upper", "The second line of s1. is upper")
        if step == "find" and case == "c1":
            text = FOUND
        if step == "disprove" and case == "s1":
            text = "F1.1 unproven"
        if step == "disprove" and case == "s2":
            text = 'F1.1 disproved quote="TWO"'
        return step, case, text


def call(tree, *arguments, name=STUDY):
    return labels.main([*arguments, "--study", name], repo=tree.repo, experiment=tree.experiment)


def ran(tree, brain):
    assert command(tree, brain) == 0
    return tree


def sheet_path(tree):
    return tree.experiment / "private" / STUDY / "label-sheet.json"


def sheet(tree):
    assert call(tree, "sheet") == 0
    return json.loads(sheet_path(tree).read_text())


def answers(tree, entries, change=None):
    """An answers file with a yes for every entry, after `change` edited the list of records."""
    records = [{"entry": e["entry"], "answer": "yes", "reader": "r", "date": "d"} for e in entries]
    if change:
        records = change(records)
    path = tree.experiment / "answers.jsonl"
    path.write_text("".join(json.dumps(record) + "\n" for record in records))
    return path


def label(tree, path):
    return call(tree, "labels", "--answers", str(path))


def score_of(tree):
    out = results(tree, "result.md")
    given = {
        "cases": tree.experiment / "cases/case-list.jsonl", "rows": results(tree, "rows.jsonl"),
        "checks": results(tree, "checks.jsonl"), "labels": results(tree, "labels.jsonl"),
        "freeze": tree.experiment / "plan/freeze.json", "rule": tree.experiment / "plan/pass-rule.json",
        "markers": tree.experiment / "markers", "results": tree.experiment / "results", "out": out,
    }
    code = score.main([part for name, path in given.items() for part in (f"--{name}", str(path))])
    return code, out.read_text().rstrip().splitlines()[-1] if out.exists() else ""


def outputs(tree):
    paths = [results(tree, name) for name in ("labels.jsonl", "label-entries.jsonl")]
    return {path.name: path.read_bytes() for path in paths if path.exists()}


@pytest.mark.parametrize(("answer", "word"), [("yes", "PASS"), ("no", "FAIL")])
def test_a_study_goes_from_its_freeze_through_the_sheet_to_a_result(study, answer, word):
    entries = sheet(ran(study, Brain()))
    assert entries
    assert label(study, answers(study, entries, lambda records: [{**r, "answer": answer} for r in records])) == 0
    code, last = score_of(study)
    assert code == 0 and last.startswith(word)


def test_the_sheet_holds_every_kind_the_scorer_asks_for_and_nothing_that_names_a_method(study):
    entries = sheet(ran(study, Reader()))
    assert Counter(e["question"] for e in entries) == {labels.QUESTIONS["defect"]: 4, labels.QUESTIONS["clean"]: 1}
    for entry in entries:
        wanted = {"entry", "question", "claim", "place", "fix", "task", "diff"}
        assert set(entry) == wanted | ({"wrong_result"} if entry["question"] == labels.QUESTIONS["defect"] else set())
    first = sheet_path(study).read_bytes()
    sheet(study)
    assert sheet_path(study).read_bytes() == first
    assert label(study, answers(study, entries)) == 0
    assert score_of(study)[0] == 0  # not "no verdict": no label the scorer asks for is missing
    written = formats.read_records(results(study, "labels.jsonl"), "ftd-label/1")
    # s1 is asked only under B-today, s2 is only a dismissed security finding, c1 is the blocked clean case
    assert {r["case"]: r["question"] for r in written} == {
        "s1": "catch", "s2": "dismissed-security", "s3": "catch", "s4": "catch", "c1": "clean-block",
    }
    assert {r["entry"] for r in written} == {e["entry"] for e in entries}
    rows = {(r["case"], r["arm"], r["repeat"]): r for r in rows_of(study)}
    for record in written:
        row = rows[record["case"], record["arm"], record["repeat"]]
        finding = next(f for f in row["findings"] if f["id"] == record["finding"])
        if record["question"] == "dismissed-security":
            assert finding["outcome"] in ("disproved", "unproven")


def test_of_two_proposed_fixes_the_one_with_the_lowest_hash_is_shown():
    texts = [{"claim": "c", "place": "p", "fix": fix} for fix in ("first", "second")]
    lowest = min(texts, key=lambda text: sha(text["fix"].encode()))
    assert labels.shown(texts) == labels.shown(texts[::-1]) == lowest


def drop_text(tree):
    next((tree.experiment / "private" / STUDY / "findings").glob("*.json")).unlink()


def change_text(tree):
    path = next((tree.experiment / "private" / STUDY / "findings").glob("*.json"))
    path.write_text(path.read_text().replace("boom", "bang"))


def change_diff(tree):
    path = tree.experiment / "cases/scored/s1/change.diff"
    path.write_text(path.read_text() + " four\n")


def drop_row(tree):
    path = results(tree, "rows.jsonl")
    path.write_text("".join(path.read_text().splitlines(keepends=True)[:-1]))


def double_row(tree):
    path = results(tree, "rows.jsonl")
    path.write_text(path.read_text() + path.read_text().splitlines(keepends=True)[-1])


@pytest.mark.parametrize("damage", [drop_text, change_text, change_diff, drop_row, double_row])
def test_a_damaged_study_gives_no_sheet(study, damage):
    damage(ran(study, Brain()))
    assert call(study, "sheet") == 1
    assert not sheet_path(study).exists()


def blank_diff(case):
    return case._replace(diff=" ")


def blank_wrong_result(case):
    if "defect" not in case.record:
        return case
    return case._replace(record={**case.record, "defect": {**case.record["defect"], "wrong_result": " "}})


@pytest.mark.parametrize("damage", [blank_diff, blank_wrong_result])
def test_an_entry_without_its_diff_or_wrong_result_is_refused(study, monkeypatch, capsys, damage):
    ran(study, Brain())
    loaded = run.load_cases
    monkeypatch.setattr(run, "load_cases", lambda experiment: [damage(case) for case in loaded(experiment)])
    assert call(study, "sheet") == 1
    assert "would lack" in capsys.readouterr().err and not sheet_path(study).exists()


def test_a_case_file_that_differs_from_its_record_gives_no_sheet(study, monkeypatch, capsys):
    change_diff(ran(study, Brain()))
    monkeypatch.setattr(freeze, "verify", lambda *given: {"passed": True})  # leaves the record check alone to refuse
    assert call(study, "sheet") == 1
    assert "differs from its record" in capsys.readouterr().err and not sheet_path(study).exists()


@pytest.mark.parametrize("name", ["..", "../x", "another"])
def test_a_bad_or_unfrozen_study_name_is_refused(study, name):
    ran(study, Brain())
    before = sorted(study.experiment.rglob("*"))
    for arguments in (("sheet",), ("large",), ("labels", "--answers", "none")):
        assert call(study, *arguments, name=name) == 1
    assert sorted(study.experiment.rglob("*")) == before  # nothing was written anywhere


@pytest.mark.parametrize("change", [
    lambda records: records[1:],
    lambda records: [*records, {**records[0], "entry": "other"}],
    lambda records: [*records, records[0]],
    lambda records: [{**records[0], "answer": "maybe"}, *records[1:]],
    lambda records: [{**records[0], "reader": ""}, *records[1:]],
    lambda records: [{**records[0], "date": ""}, *records[1:]],
    lambda records: [{"entry": records[0]["entry"]}, *records[1:]],
])
def test_wrong_answers_are_refused_with_nothing_written(study, change):
    entries = sheet(ran(study, Brain()))
    assert label(study, answers(study, entries, change)) == 1
    assert outputs(study) == {}


def test_labels_are_written_once_and_only_for_the_sheet_that_was_read(study):
    entries = sheet(ran(study, Brain()))
    path, saved = answers(study, entries), sheet_path(study).read_text()
    sheet_path(study).write_text(saved.replace("boom", "bang"))
    assert (label(study, path), outputs(study)) == (1, {})
    sheet_path(study).write_text(saved)
    assert label(study, path) == 0
    before = outputs(study)
    assert label(study, answers(study, entries, lambda records: [{**r, "answer": "no"} for r in records])) == 1
    assert outputs(study) == before


class Quoting(Reader):
    """The proposed fix of a finding quotes a value that the secret patterns match."""

    def reply(self, prompt):
        step, case, text = super().reply(prompt)
        if step == "find" and case == "s1":
            text = text.replace("fix=m:", f'fix=token = "{secret_value()}":')
        return step, case, text


def test_an_entry_with_a_secret_pattern_keeps_its_text_out_of_the_committed_file(study, capsys):
    entries = sheet(ran(study, Quoting()))
    held = next(e for e in entries if secret_value() in e["fix"])
    capsys.readouterr()
    assert label(study, answers(study, entries)) == 0
    printed = capsys.readouterr().out
    assert held["entry"] in printed and secret_value() not in printed
    committed = outputs(study)
    assert all(secret_value().encode() not in data for data in committed.values())
    listed = [json.loads(line) for line in committed["label-entries.jsonl"].splitlines()]
    assert next(r for r in listed if r["entry"] == held["entry"]).keys() == {"entry", "sha256"}
    assert secret_value() in (study.experiment / "private" / STUDY / "label-entries-held.jsonl").read_text()
    assert score_of(study)[0] == 0


class OneStep(Brain):
    """The one-step review of s1 reports a finding that the two-step review does not."""

    def reply(self, prompt):
        step, case, text = super().reply(prompt)
        if step == "review" and case == "s1":
            text = (
                "T1.AC1 unmet src/a.py:2 F1.1\n"
                'F1.1 ac=T1.AC1 at=src/a.py:2 anchor="The second line of s1. is upper" chk=y,n,n,n family=f '
                "fix=mend it: only one step"
            )
        return step, case, text


def test_a_finding_of_the_one_step_review_gets_an_entry_and_a_label(study):
    entries = sheet(ran(study, OneStep()))
    entry = next(e for e in entries if e["claim"] == "only one step")
    assert label(study, answers(study, entries)) == 0
    written = formats.read_records(results(study, "labels.jsonl"), "ftd-label/1")
    record = next(r for r in written if r["entry"] == entry["entry"])
    assert (record["case"], record["arm"], record["question"]) == ("s1", "A", "catch")
    assert score_of(study)[0] == 0


def test_a_failed_write_of_the_labels_leaves_nothing_that_blocks_a_second_run(study, monkeypatch):
    path = answers(study, sheet(ran(study, Brain())))

    def fail(*given):
        raise OSError("disk full")

    with monkeypatch.context() as patched:
        patched.setattr(run, "write", fail)
        assert (label(study, path), outputs(study)) == (2, {})
    assert label(study, path) == 0


@pytest.mark.parametrize("before", ["*.tmp\n", "*.tmp\n/long.txt\n"])  # the second already names the file
def test_large_keeps_the_ignore_lines_it_did_not_write(study, before):
    folder = study.experiment / "results" / STUDY
    study.write(folder / ".gitignore", before)
    study.write(folder / "long.txt", "x\n" * 1001)
    assert call(study, "large") == 0
    written = (folder / ".gitignore").read_text()
    assert written.startswith(before) and "\n/long.txt\n" in written[len(before) - 1:]
    assert (call(study, "large"), (folder / ".gitignore").read_text()) == (0, written)
    study.write(folder / "long.txt", "x\n")  # no longer large: only the command's own lines go
    assert call(study, "large") == 0
    assert (folder / ".gitignore").read_text() == before


def test_large_files_are_listed_and_ignored_and_a_tracked_one_is_refused(study):
    folder = study.experiment / "results" / STUDY
    study.write(folder / "long.txt", "x\n" * 1001)
    study.write(folder / "short.txt", "x\n" * 1000)
    assert call(study, "large") == 0
    listed = (folder / "large-files.sha256").read_bytes()
    assert listed.decode().split() == [sha((folder / "long.txt").read_bytes()), "long.txt"]
    git(study.repo, "check-ignore", str(folder / "long.txt"))  # fails unless the file is ignored
    assert (call(study, "large"), (folder / "large-files.sha256").read_bytes()) == (0, listed)
    study.write(folder / "other.txt", "x\n" * 1001)
    commit(study)
    before = (folder / "large-files.sha256").read_bytes()
    assert (call(study, "large"), (folder / "large-files.sha256").read_bytes()) == (1, before)
