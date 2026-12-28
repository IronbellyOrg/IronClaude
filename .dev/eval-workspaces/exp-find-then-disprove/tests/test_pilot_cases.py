"""The saved pilot cases (SPEC.md FR-01, FR-07, FR-08, FR-32, deliverable 6)."""

import json
import os
import subprocess
from pathlib import Path

import pytest
from ftd import casecheck, difflines, draw, formats, protect

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "cases"
PILOT_IDS = ("p1", "p2", "p3")


def case_list():
    header, *records = formats.read_records(CASES / "case-list.jsonl", formats.CASE_LIST)
    return header, {record["id"]: record for record in records}


def pilots():
    records = case_list()[1]
    return [records[name] for name in PILOT_IDS]


def test_the_pilot_set_is_one_clean_and_two_planted_cases_each_confirmed():
    found = pilots()
    assert sorted((r["use"], r["kind"]) for r in found) == [
        ("pilot", "clean"), ("pilot", "planted"), ("spare-pilot", "planted")
    ]
    assert {r["ruling"]["verdict"] for r in found} == {"confirmed"}
    assert casecheck.check_list(CASES) == []


def test_no_planted_pilot_defect_is_matched_by_the_word_list_or_the_scan():
    words = protect.load_words((ROOT / "wordlist.txt").read_text(encoding="utf-8"))
    for record in (r for r in pilots() if r["kind"] == "planted"):
        diff = (CASES / "pilot" / record["id"] / "change.diff").read_text(encoding="utf-8")
        shown = {(path, number): line[1:] for line, path, number, _ in difflines.walk(diff) if number is not None}
        lines = [
            shown[place["file"], number]
            for place in record["defect"]["places"]
            for number in range(place["start"], place["end"] + 1)
        ]
        raw = " ".join([record["defect"]["wrong_result"], *lines])
        signals = protect.signals({"id": "F1", "raw": raw, "safety_tag": False}, words)
        assert not {"wordlist", "scan"} & set(signals), record["id"]


def source_at(snapshot, path, root=ROOT):
    """The file as the snapshot holds it, or None; a partial clone is not allowed to fetch it (NFR-03)."""
    env = {**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": ""}  # the second covers an older git
    done = subprocess.run(["git", "-C", str(root), "show", f"{snapshot}:{path}"], env=env, capture_output=True, text=True)
    return None if done.returncode else done.stdout


def compile_planted(samples):
    """Compile each (id, path, diff, source) sample; give the ids whose source is None, the others checked."""
    missing = []
    for name, path, diff, source in samples:
        if source is None:
            missing.append(name)
            continue
        lines = source.split("\n")
        for line, side, number, mark in difflines.walk(diff):
            if side == path and mark == "+":
                lines[number - 1] = line[1:]
        compile("\n".join(lines), path, "exec")
    return missing


def test_each_planted_python_file_still_compiles():
    drawn = {r["id"]: r for r in formats.read_records(ROOT / "draw/draw.jsonl", draw.FORMAT) if r["id"]}
    samples = []
    for record in (r for r in pilots() if r["kind"] == "planted"):
        diff = (CASES / "pilot" / record["id"] / "change.diff").read_text(encoding="utf-8")
        path = record["defect"]["places"][0]["file"]
        if not path.endswith(".py"):
            continue
        # the whole file needs the source snapshot; a clone without it cannot make this check (FR-03)
        samples.append((record["id"], path, diff, source_at(drawn[record["id"]]["end_snapshot"], path)))
    missing = compile_planted(samples)
    if missing:
        pytest.skip(f"the source snapshot of {', '.join(missing)} is not in this clone")


def test_a_missing_source_does_not_hide_a_later_sample_that_does_not_compile():
    diff = "diff --git a/x.py b/x.py\n--- a/x.py\n+++ b/x.py\n@@ -1 +1 @@\n-a = 1\n+a = (1\n"
    gone = ("first", "x.py", diff, None)
    with pytest.raises(SyntaxError):
        compile_planted([gone, ("second", "x.py", diff, "a = 1\n")])
    assert compile_planted([gone]) == ["first"]


def test_the_draw_file_and_the_case_list_are_what_the_seed_draws():
    header, records = case_list()
    rejections = ROOT / "draw/rejections.jsonl"
    drawn = draw.assign(
        formats.read_records(ROOT / "draw/candidates.jsonl", "ftd-candidate/1"),
        header["seed"],
        formats.read_records(rejections, "ftd-rejection/1") if rejections.exists() else [],
    )
    assert formats.read_records(ROOT / "draw/draw.jsonl", draw.FORMAT) == [
        formats.validate(draw.FORMAT, record) for record in drawn
    ]
    slots = {record["id"]: record for record in drawn if record["id"]}
    same = ("use", "kind", "package", "task", "start_snapshot", "end_snapshot", "changed_lines", "note")
    for name in PILOT_IDS:
        assert {key: records[name].get(key) for key in same} == {key: slots[name][key] for key in same}, name


def test_the_readers_packet_holds_the_saved_text_and_only_the_planted_places():
    import review_packet  # the program that writes the packet

    text = review_packet.build(PILOT_IDS)
    assert text == review_packet.build(PILOT_IDS)
    for question in ("1. ac-outcome-missing:", "2. false-claim:", "3. harmful-effect:", "4. quoted-constraint-breach:"):
        assert question in text
    for word in ("confirmed", "rejected", "made_by"):
        assert word in text
    # later batches add their lines to the same file
    records = [r for r in map(json.loads, (ROOT / "review/defects.jsonl").read_text().splitlines()) if r["id"] in PILOT_IDS]
    for name in PILOT_IDS:
        assert (CASES / "pilot" / name / "task.md").read_text() in text
        diff = (CASES / "pilot" / name / "change.diff").read_text()
        # the `index` lines name stored files of the checkout, the one without the planted defect included
        assert "".join(line for line in diff.splitlines(keepends=True) if not line.startswith("index ")) in text
    assert not [line for line in text.splitlines() if line.startswith("index ")]
    assert (ROOT / "review/review-packet.md").read_text() == text
    assert text.count("Planted place:") == len(records) == 2
    for record in records:
        assert record["wrong_result"] not in text and record["kind"] not in text
    # nothing points back to the checkout, and nothing tells how the cases were chosen
    for unwanted in (str(ROOT.parents[2]), "exp-find-then-disprove", "441723584"):
        assert unwanted not in text, unwanted
    # these are ordinary words in a task text, so only the packet's own words are checked for them
    own = text
    for name in PILOT_IDS:
        own = own.replace((CASES / "pilot" / name / "task.md").read_text(), "")
        diff = (CASES / "pilot" / name / "change.diff").read_text().splitlines(keepends=True)
        own = own.replace("".join(line for line in diff if not line.startswith("index ")), "")
    for unwanted in ("spare", "seed", "batch"):
        assert unwanted not in own, unwanted


def test_no_file_of_the_review_folder_holds_a_secret():
    files = [path for path in sorted((ROOT / "review").rglob("*")) if path.is_file()]
    assert files
    for path in files:
        assert casecheck.secret_lines(path.read_text(encoding="utf-8")) == [], path.name
