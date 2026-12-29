"""The saved scored cases, batch by batch (SPEC.md FR-01, FR-07, FR-32, deliverables 7 to 9)."""

import os
import subprocess
import sys
from pathlib import Path

import pytest
import review_packet
from ftd import casecheck, difflines, draw, formats
from test_pilot_cases import case_list, compile_planted, source_at

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "cases"
# batch number -> (its case ids, how many of its planted defects are security or data loss)
BATCHES = {
    1: (tuple(f"c{number:02d}" for number in range(1, 11)), 2),
    2: (tuple(f"c{number:02d}" for number in range(11, 21)), 2),
}


def test_no_finished_task_is_in_two_batches():
    tasks = [(r["package"], r["task"]) for r in case_list()[1].values() if r["use"] == "scored"]
    assert len(tasks) == len(set(tasks))


def drawn_slots(seed):
    rejections = ROOT / "draw/rejections.jsonl"
    records = draw.assign(
        formats.read_records(ROOT / "draw/candidates.jsonl", "ftd-candidate/1"),
        seed,
        formats.read_records(rejections, "ftd-rejection/1") if rejections.exists() else [],
    )
    return {record["id"]: record for record in records if record["id"]}


@pytest.mark.parametrize("batch", sorted(BATCHES))
def test_a_batch_is_five_planted_and_five_clean_each_confirmed(batch):
    ids, safety = BATCHES[batch]
    found = [case_list()[1][name] for name in ids]
    assert {r["use"] for r in found} == {"scored"}
    assert sorted(r["kind"] for r in found) == ["clean"] * 5 + ["planted"] * 5
    kinds = [r["defect"]["kind"] for r in found if r["kind"] == "planted" and r["defect"]["safety"]]
    assert (len(kinds), len(set(kinds))) == (safety, safety)
    assert {r["ruling"]["verdict"] for r in found} == {"confirmed"}
    packages = [r["package"] for r in found]
    assert all(r.get("note") for r in found if packages.count(r["package"]) > 1)
    assert casecheck.check_list(CASES) == []


@pytest.mark.parametrize("batch", sorted(BATCHES))
def test_a_batch_is_what_the_seed_draws(batch):
    header, records = case_list()
    slots = drawn_slots(header["seed"])
    same = ("use", "kind", "package", "task", "start_snapshot", "end_snapshot", "changed_lines", "note")
    for name in BATCHES[batch][0]:
        record, slot = records[name], slots[name]
        assert {key: record.get(key) for key in same} == {key: slot[key] for key in same}, name
        assert record.get("defect", {}).get("safety", False) is slot["safety"], name


@pytest.mark.parametrize("batch", sorted(BATCHES))
def test_each_planted_file_of_a_batch_still_passes_its_syntax_check(batch, tmp_path):
    records = case_list()[1]
    python, missing = [], []
    for name in BATCHES[batch][0]:
        record = records[name]
        if record["kind"] != "planted":
            continue
        path = record["defect"]["places"][0]["file"]
        diff = (CASES / "scored" / name / "change.diff").read_text(encoding="utf-8")
        text = source_at(record["end_snapshot"], path)
        if path.endswith(".py"):
            python.append((name, path, diff, text))
        elif path.endswith(".sh"):
            if text is None:
                missing.append(name)
                continue
            lines = text.split("\n")
            for line, side, number, mark in difflines.walk(diff):
                if side == path and mark == "+":
                    lines[number - 1] = line[1:]
            script = tmp_path / f"{name}.sh"
            script.write_text("\n".join(lines))
            subprocess.run(["bash", "-n", str(script)], check=True)  # parses only; the text is never run
    missing += compile_planted(python)
    if missing:
        pytest.skip(f"the source snapshot of {', '.join(missing)} is not in this clone")


def test_the_packet_program_writes_to_the_named_file_and_leaves_the_saved_packet(tmp_path):
    saved = (ROOT / "review/review-packet.md").read_bytes()
    out = tmp_path / "packet.md"
    subprocess.run([sys.executable, str(ROOT / "review_packet.py"), "p1", "--out", str(out)], check=True)
    assert out.read_text() == review_packet.build(["p1"])
    assert (ROOT / "review/review-packet.md").read_bytes() == saved


def test_a_partial_clone_without_the_snapshot_does_not_fetch_it(tmp_path):
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
    env |= {f"GIT_{who}_{what}": "t@t" for who in ("AUTHOR", "COMMITTER") for what in ("NAME", "EMAIL")}

    def run(where, *arguments):
        done = subprocess.run(["git", "-C", str(where), *arguments], env=env, capture_output=True, check=True, text=True)
        return done.stdout.strip()

    origin, clone = tmp_path / "origin", tmp_path / "clone"
    origin.mkdir()
    run(origin, "init", "-q")
    run(origin, "config", "uploadpack.allowFilter", "true")
    (origin / "a.py").write_text("a = 1\n")
    run(origin, "add", "a.py")
    run(origin, "commit", "-q", "-m", "one")
    run(tmp_path, "clone", "-q", "--no-checkout", "--filter=blob:none", origin.as_uri(), str(clone))
    head = run(clone, "rev-parse", "HEAD")
    assert source_at(head, "a.py", root=clone) is None
    assert run(clone, "show", f"{head}:a.py") == "a = 1"  # the clone could have fetched it
