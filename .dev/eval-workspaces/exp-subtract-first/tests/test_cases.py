"""Tests of cases.py and run.py. Every repository used here is a throwaway one under tmp_path."""

import hashlib
import json
import os
import subprocess

import cases
import pytest
import run

DONE = "T{t}: complete verdict=compliant ac=T{t}.AC1 evidence=a.py:1 extras=lint:skip,typecheck:skip,test:pass files={f}"
OPEN = "T{t}: retry n=3 step=open checkpoint={c} tier=x"


def git(repo, *args, data=None):
    done = subprocess.run(["git", "-C", str(repo), *args], input=data, check=True, capture_output=True, text=True)
    return done.stdout.strip()


@pytest.fixture
def repo(tmp_path):
    path = tmp_path / "repo"
    path.mkdir()
    git(path, "init", "-q")
    return path


def tree(repo, name):
    """Add one more file and return the id of the tree that now holds every file added so far."""
    target = repo / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(name + "\n")
    git(repo, "add", "-f", name)
    return git(repo, "write-tree")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return path


def row(pkg="p", task="1", **over):
    base = dict(pkg=pkg, task=task, start="s", failed="f", accepted="a", start_t="tree", failed_t="tree",
                accepted_t="tree", halts=[], ruling=False, complete=True, files=["src/a.py", "tests/test_a.py"],
                src_code=True, tests=True, review2=True, ac_block=True)
    return {**base, **over}


def test_census_reads_third_attempts(repo):
    s1, s2, c2, s3, c3, s4 = (tree(repo, f"f{i}") for i in range(6))
    blob = git(repo, "hash-object", "-w", "f0")
    gone = "0" * 39 + "1"
    pkg = repo / ".dev/tasks/done/PKG-A"
    write(pkg / "progress.md", "\n".join([
        "# implement ledger",
        f"T1: start sha={s1}", DONE.format(t=1, f="src/a.py"),
        f"T2: start sha={s2}", OPEN.format(t=2, c=c2), DONE.format(t=2, f="src/a.py,tests/test_a.py"),
        f"T3: start sha={s3}", OPEN.format(t=3, c=c3), "T3: halt review=3 reason=budget",
        "T3: Ruling: accept T3 - why - cost",
        f"T4: start sha={s4}",
        f"T10: start sha={blob}", OPEN.format(t=10, c=gone), DONE.format(t=10, f="tests/test_b.py"),
    ]) + "\n")
    write(pkg / "artifacts/retries/T2/review-2.md", "x\n")
    write(pkg / "artifacts/retries/T2_brief-3.md", "Acceptance criteria:\n- T2.AC1 x\nSteps:\n1. y\n")
    assert cases.census(repo) == [
        row("PKG-A", "2", start=s2, failed=c2, accepted=s3),
        row("PKG-A", "3", start=s3, failed=c3, accepted=s4, halts=["budget"], ruling=True, complete=False,
            files=[], src_code=False, tests=False, review2=False, ac_block=False),
        row("PKG-A", "10", start=blob, failed=gone, accepted=None, start_t="blob", failed_t="missing",
            accepted_t="none", files=["tests/test_b.py"], src_code=False, review2=False, ac_block=False),
    ]


def test_census_ruling_is_for_the_whole_task_id(repo):
    s1, c1, s10, c10 = (tree(repo, f"f{i}") for i in range(4))
    write(repo / ".dev/implement/x-1/ledger.md", "\n".join([
        f"T1: start sha={s1}", OPEN.format(t=1, c=c1), "note for T1: no Ruling recorded",
        f"T10: start sha={s10}", OPEN.format(t=10, c=c10), "T10: Ruling: accept T10 - why; also affects T1 text",
    ]) + "\n")  # a ruling on T10 that mentions T1 is not a ruling on T1
    assert {r["task"]: r["ruling"] for r in cases.census(repo)} == {"1": False, "10": True}


def test_eligible_applies_the_four_conditions():
    keep = [row(task="1"), row(task="2", review2=False, ac_block=False, complete=False)]
    drop = [row(task="3", src_code=False), row(task="4", halts=["budget"]), row(task="5", ruling=True),
            row(task="6", start_t="missing"), row(task="7", failed_t="missing"),
            row(task="8", accepted_t="none"), row(task="9", tests=False)]
    assert cases.eligible(keep + drop) == keep


def test_draw_caps_per_package_and_is_seeded():
    rows = [row(f"p{i}", "1") for i in range(15)] + [row("p0", "2"), row("p0", "3")]
    one = cases.draw(rows, "seed-a")
    assert one == cases.draw(rows, "seed-a")
    assert one["order"] != cases.draw(rows, "seed-b")["order"]
    assert sum(i.startswith("p0/") for i in one["order"]) == 2
    assert (len(one["scored"]), len(one["pilot"]), len(one["reserve"])) == (12, 2, 2)
    assert one["scored"] + one["pilot"] + one["reserve"] == one["order"]
    assert len(set(one["order"])) == 16


def test_draw_needs_fourteen_cases():
    rows = [row(f"p{i}", "1") for i in range(12)] + [row("p0", str(t)) for t in range(2, 6)]
    with pytest.raises(ValueError, match="13"):
        cases.draw(rows, "seed-a")


LIST = ".dev/issues/1670/worker-spec/snapshot-list.tsv"


def past(repo, count):
    """`count` packages with one eligible case each; returns their rows of the snapshot list."""
    blob = git(repo, "hash-object", "-w", "--stdin", data="x\n")
    made = "".join(f"100644 blob {blob}\tf{i}\n\n" for i in range(3 * count))
    ids = git(repo, "mktree", "--batch", data=made).split()  # 3 * count different trees in one call
    rows = []
    for i in range(count):
        s, c, a = ids[3 * i:3 * i + 3]
        write(repo / f".dev/tasks/done/PKG-{i:02}/progress.md", "\n".join([
            f"T1: start sha={s}", OPEN.format(t=1, c=c), DONE.format(t=1, f="src/a.py,tests/test_a.py"),
            f"T2: start sha={a}"]) + "\n")
        rows.append([f"PKG-{i:02}", "1", s, c, a])
    return rows


def listing(path, rows):
    head = ["package", "task", "start_tree", "failed_tree", "accepted_tree"]
    return write(path, "".join("\t".join(r) + "\n" for r in [head, *rows]))


def test_prepare_stops_with_too_few_cases(repo, tmp_path, capsys):
    listing(repo / LIST, past(repo, 13))
    assert run.prepare(repo, tmp_path / "frozen") != 0
    assert "13" in capsys.readouterr().out
    assert not (tmp_path / "frozen").exists()


def test_prepare_leaves_out_cases_that_differ_from_the_list(repo, tmp_path, capsys):
    rows = past(repo, 16)
    real = rows[1][3]
    rows[1][3] = "f" * 40
    listing(repo / LIST, rows[1:])
    out = tmp_path / "frozen"
    assert run.prepare(repo, out) == 0
    said = capsys.readouterr().out
    data = json.loads((out / "cases.json").read_text())
    assert [x["case"] for x in data["left_out"]] == ["PKG-00/T1", "PKG-01/T1"]
    assert "not on the snapshot list" in data["left_out"][0]["reason"]
    assert real in data["left_out"][1]["reason"] and "failed" in data["left_out"][1]["reason"]
    assert "PKG-00/T1" in said and "PKG-01/T1" in said and real in said
    order = data["scored"] + data["pilot"] + data["reserve"]
    assert len(order) == 14 and not {"PKG-00/T1", "PKG-01/T1"} & set(order)
    assert (data["eligible_before_cap"], data["eligible_after_cap"], data["replaced"]) == (16, 14, [])
    assert data["cases"]["PKG-02/T1"] == dict(zip(("package", "task", "start", "failed", "accepted"), rows[2]))
    before = hashlib.sha256((out / "cases.json").read_bytes()).hexdigest()
    (repo / LIST).unlink()  # the copy written beside cases.json is read instead
    assert run.prepare(repo, out) == 0
    assert hashlib.sha256((out / "cases.json").read_bytes()).hexdigest() == before


def test_prepare_needs_a_snapshot_list(repo, tmp_path, capsys):
    past(repo, 16)
    assert run.prepare(repo, tmp_path / "frozen") != 0
    assert "snapshot list" in capsys.readouterr().err
    assert not (tmp_path / "frozen").exists()


def snapshot(repo):
    """A tree with a normal, an executable, a nested and an ignored file, a symbolic link and a submodule link."""
    for name, text in ((".gitignore", "ignored.txt\n"), ("a.txt", "a\n"), ("sub/b.txt", "b\n"), ("ignored.txt", "i\n")):
        write(repo / name, text)
    write(repo / "run.sh", "#!/bin/sh\n").chmod(0o755)
    (repo / "link").symlink_to("a.txt")
    git(repo, "add", "-f", ".")
    git(repo, "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},module")
    return git(repo, "write-tree")


def case_of(tree_id, pkg="PKG", task="1"):
    return {"package": pkg, "task": task, "start": tree_id, "failed": tree_id, "accepted": tree_id}


def test_save_and_export_round_trip(repo, tmp_path):
    tree_id = snapshot(repo)
    saved = cases.save(case_of(tree_id), tmp_path / "private", repo)
    pack = tmp_path / "private/archives" / f"{tree_id}.pack"
    digest = hashlib.sha256(pack.read_bytes()).hexdigest()
    assert saved == dict.fromkeys(cases.ROLES, {"tree": tree_id, "sha256": digest, "size": pack.stat().st_size})
    stamp = pack.stat().st_mtime_ns
    assert cases.save(case_of(tree_id), tmp_path / "private", repo) == saved  # second save: same hashes,
    assert pack.stat().st_mtime_ns == stamp  # and the file is not rewritten
    out = cases.export(pack, tree_id, tmp_path / "out")
    assert git(out, "rev-parse", "HEAD^{tree}") == tree_id
    assert git(out, "rev-list", "--count", "HEAD") == "1" and git(out, "remote") == ""
    assert os.access(out / "run.sh", os.X_OK) and (out / "ignored.txt").read_text() == "i\n"
    assert (out / "link").is_symlink() and not (out / ".git/objects/info/alternates").exists()
    with pytest.raises(ValueError, match="not empty"):
        cases.export(pack, tree_id, out)  # never into a folder that already holds something


def test_save_names_a_missing_snapshot(repo, tmp_path):
    gone = "0" * 39 + "1"
    with pytest.raises(ValueError, match=f"PKG/T1.*accepted.*{gone}"):
        cases.save({**case_of(snapshot(repo)), "accepted": gone}, tmp_path / "private", repo)
    assert not (tmp_path / "private").exists()


def test_damaged_archive_is_refused(repo, tmp_path):
    tree_id = snapshot(repo)
    cases.save(case_of(tree_id), tmp_path / "private", repo)
    pack = tmp_path / "private/archives" / f"{tree_id}.pack"
    good = pack.read_bytes()
    pack.write_bytes(good[:40] + bytes(8) + good[48:])
    with pytest.raises(ValueError, match=pack.name):
        cases.export(pack, tree_id, tmp_path / "out")
    assert not (tmp_path / "out").exists()  # a failed restore leaves nothing, so a retry is not refused
    (tmp_path / "empty").mkdir()
    with pytest.raises(ValueError, match=pack.name):
        cases.export(pack, tree_id, tmp_path / "empty")
    assert (tmp_path / "empty").is_dir() and not any((tmp_path / "empty").iterdir())
    (tmp_path / "link").symlink_to(tmp_path / "empty")  # the same through a link to the empty folder
    with pytest.raises(ValueError, match=pack.name):
        cases.export(pack, tree_id, tmp_path / "link")
    assert (tmp_path / "link").is_symlink() and not any((tmp_path / "empty").iterdir())
    with pytest.raises(ValueError, match="not empty"):
        cases.export(pack, tree_id, pack)  # a file as destination gets the same refusal
    with pytest.raises(ValueError, match=pack.name):
        cases.save(case_of(tree_id), tmp_path / "private", repo)
    assert not pack.exists()


def test_archive_lacking_one_file_is_refused(repo, tmp_path):
    tree_id = snapshot(repo)
    lacking = git(repo, "rev-parse", f"{tree_id}:sub/b.txt")
    listed = [x.split()[2] for x in git(repo, "ls-tree", "-r", "-t", tree_id).splitlines() if " commit " not in x]
    wanted = "".join(f"{i}\n" for i in [tree_id, *listed] if i != lacking).encode()
    packed = subprocess.run(["git", "-C", str(repo), "pack-objects", "--stdout"], input=wanted,
                            check=True, capture_output=True).stdout
    pack = tmp_path / "private/archives" / f"{tree_id}.pack"
    pack.parent.mkdir(parents=True)
    pack.write_bytes(packed)
    with pytest.raises(ValueError, match=lacking):
        cases.save(case_of(tree_id), tmp_path / "private", repo)
    assert not pack.exists()


def frozen_for(repo, tmp_path, **change):
    """A small cases.json: one scored, one pilot and one reserve case, each with its own three trees."""
    rows = past(repo, 3)
    ids = [f"{r[0]}/T1" for r in rows]
    listed = {i: dict(zip(("package", "task", *cases.ROLES), r)) for i, r in zip(ids, rows)}
    listed[ids[0]].update(change)
    data = {"scored": ids[:1], "pilot": ids[1:2], "reserve": ids[2:], "cases": listed}
    write(tmp_path / "frozen/cases.json", json.dumps(data))
    return ids, data, tmp_path / "frozen", tmp_path / "private"


def test_save_command_writes_keeps_and_drops_entries(repo, tmp_path, capsys):
    ids, data, frozen, private = frozen_for(repo, tmp_path)
    assert run.save(repo, frozen, private, [ids[2]]) == 0  # the reserve is saved only when named
    assert run.save(repo, frozen, private) == 0  # and a plain save keeps its entry
    got = json.loads((frozen / "snapshots.json").read_text())
    assert sorted(got) == ids
    for case_id in ids:
        for role in cases.ROLES:
            entry = got[case_id][role]
            pack = private / "archives" / f"{entry['tree']}.pack"
            assert entry == {"tree": data["cases"][case_id][role], "size": pack.stat().st_size,
                             "sha256": hashlib.sha256(pack.read_bytes()).hexdigest()}
    assert "2 cases saved" in capsys.readouterr().out.splitlines()[-1]
    (private / "archives" / f"{got[ids[2]]['start']['tree']}.pack").unlink()
    assert run.save(repo, frozen, private) == 0  # an entry whose archive is lost is dropped
    assert sorted(json.loads((frozen / "snapshots.json").read_text())) == ids[:2]


def test_save_command_rebuilds_a_damaged_archive(repo, tmp_path, capsys):
    ids, data, frozen, private = frozen_for(repo, tmp_path)
    assert run.save(repo, frozen, private) == 0
    pack = private / "archives" / f"{data['cases'][ids[0]]['start']}.pack"
    bad = pack.read_bytes()[:40] + bytes(8) + pack.read_bytes()[48:]
    pack.write_bytes(bad)
    assert run.save(repo, frozen, private, [ids[0]]) == 0  # the scored case is also named: counted once
    said = capsys.readouterr().out.splitlines()
    entry = json.loads((frozen / "snapshots.json").read_text())[ids[0]]["start"]
    assert pack.read_bytes() != bad and entry["sha256"] == hashlib.sha256(pack.read_bytes()).hexdigest()
    assert any(line.startswith(f"saving {ids[0]} once more") for line in said)
    assert said[-1].startswith("2 cases saved, 2 cases in snapshots.json")


def test_save_command_names_a_missing_snapshot(repo, tmp_path, capsys):
    ids, _, frozen, private = frozen_for(repo, tmp_path, failed="0" * 39 + "1")
    assert run.save(repo, frozen, private) != 0
    assert any(line.startswith(f"not saved: {ids[0]}") for line in capsys.readouterr().out.splitlines())
    assert list(json.loads((frozen / "snapshots.json").read_text())) == [ids[1]]


def test_save_command_keeps_an_entry_whose_snapshot_left_the_repository(repo, tmp_path):
    ids, data, frozen, private = frozen_for(repo, tmp_path)
    assert run.save(repo, frozen, private) == 0
    before = (frozen / "snapshots.json").read_text()
    lost = data["cases"][ids[0]]["start"]
    (repo / ".git/objects" / lost[:2] / lost[2:]).unlink()  # the archives stay on disk
    assert run.save(repo, frozen, private) != 0
    assert (frozen / "snapshots.json").read_text() == before


BRIEF = ("pick: advice-3-b.md MARK-PICK\n## Task 1: do it\n\nAcceptance criteria:\nT1.AC1: it works\n\n"
         "{steps}\n1. MARK-STEP\n\ndiffers-by: MARK-DIFF\n")


def package(repo, brief):
    pkg = repo / ".dev/tasks/done/PKG"
    write(pkg / "PKG.md", "# plan\n\n## Constraints\n\n- small\n\n## Task 1: do it\n\nbody\n\n## Task 2: x\n\ny\n")
    write(pkg / "artifacts/retries/T1_brief-3.md", brief)
    for name in ("review-1.md", "attempt-1.md", "extras-1.log", "review-2.md", "attempt-2.diff",
                 "advice-3-a.md", "advice-3-b.md"):
        write(pkg / "artifacts/retries/T1" / name, f"{name} MARK-ADVICE\n" if "advice" in name else f"{name}\n")
    return {"package": "PKG", "task": "1"}


def test_inputs_hold_the_task_and_no_historical_advice(repo):
    got = cases.inputs(package(repo, BRIEF.format(steps="Steps:")), repo)
    assert got["task_text"] == "## Task 1: do it\n\nbody" and got["constraints"] == "## Constraints\n\n- small"
    assert got["criteria"] == "Acceptance criteria:\nT1.AC1: it works"
    assert got["attempts"] == {
        "1": {"review": "review-1.md\n", "attempt": "attempt-1.md\n", "extras": "extras-1.log\n"},
        "2": {"review": "review-2.md\n", "attempt": "attempt-2.diff\n", "extras": None}}
    assert "MARK-" not in json.dumps(got)


def test_inputs_are_found_after_the_package_moved_to_the_archive_folder(repo):
    case = package(repo, BRIEF.format(steps="Steps:"))
    (repo / ".dev/tasks/archive").mkdir()
    (repo / ".dev/tasks/done/PKG").rename(repo / ".dev/tasks/archive/PKG")
    assert cases.inputs(case, repo)["criteria"].endswith("it works")


def test_inputs_end_the_criteria_at_a_lower_case_steps_line(repo):
    assert cases.inputs(package(repo, BRIEF.format(steps="steps:")), repo)["criteria"].endswith("it works")


@pytest.mark.parametrize("brief", [
    BRIEF.format(steps="Then:"),  # no steps line
    BRIEF.format(steps="Steps:").replace("Acceptance criteria:", "Criteria:"),
    BRIEF.format(steps="pick: x\nSteps:"),  # a pick line inside the block
])
def test_inputs_refuse_a_brief_without_a_clean_criteria_block(repo, brief):
    with pytest.raises(ValueError, match="PKG/T1"):
        cases.inputs(package(repo, brief), repo)


def test_help_lists_the_commands(capsys):
    with pytest.raises(SystemExit):
        run.main(["--help"])
    assert {"prepare", "save", "counts", "score", "report", "chances"} <= set(capsys.readouterr().out.split())
