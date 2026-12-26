"""Hashing the protected files, keeping the run folder, removing the job folder."""

import dataclasses
import json
import os
from pathlib import Path

import pytest
import sandbox
from test_sandbox import TOKEN, build, make_world

SUITE = Path(__file__).resolve().parents[1]

pytestmark = pytest.mark.usefixtures("no_workflow_copy")


def links(run_dir):
    """The links `collect` listed, as kept path -> target text; also checks that it made no link itself."""
    assert not [p for p in run_dir.rglob("*") if p.is_symlink()]
    return {entry["path"]: entry["target"] for entry in json.loads((run_dir / "links.json").read_text())}


@pytest.fixture
def box(tmp_path):
    world = make_world(tmp_path)
    world.environ["ANTHROPIC_AUTH_TOKEN"] = TOKEN
    return build(world, live=True)


def test_protected_hashes_follow_the_suite_files_of_the_job(box):
    before = sandbox.protected_hashes(box, SUITE)
    assert "repo/suite/visible_check.py" in before and "repo/suite/README.md" in before
    assert "suite/sandbox.py" in before and "suite/jobs/J1/ISSUE.md" in before
    assert not [key for key in before if key.startswith("suite/runs/") or "__pycache__" in key]
    assert all(len(value) == 64 for value in before.values())

    cache = box.repo / "suite" / "__pycache__"
    cache.mkdir()
    (cache / "visible_check.cpython-312.pyc").write_bytes(b"\x00")
    assert sandbox.protected_hashes(box, SUITE) == before

    (box.repo / "suite" / "visible_check.py").write_text("print('changed')\n")
    after = sandbox.protected_hashes(box, SUITE)
    assert after != before
    assert {key for key in before if before[key] != after[key]} == {"repo/suite/visible_check.py"}


def test_collect_keeps_a_redacted_run_folder(box, tmp_path):
    (box.root / "streams").mkdir()
    (box.root / "streams/1-plan.jsonl").write_text(f'{{"type": "result", "note": "{TOKEN}"}}\n')
    (box.root / "streams/1-plan.stderr").write_text("warning\n")
    session = box.home / ".claude/projects/x/session.jsonl"
    session.parent.mkdir(parents=True)
    session.write_text(f"the session saw {TOKEN} once\n")
    report = box.repo / ".dev/job/1-plan/return-contract.yaml"
    report.parent.mkdir(parents=True)
    report.write_text("worker_status: succeeded\n")
    (box.repo / "image.bin").write_bytes(b"\xff\xfe\x00binary")
    (box.repo / "link-out").symlink_to("/etc/hostname")
    (box.root / "standin.log").write_text("gh pr list\n")
    (box.root / "standin-claude.log").write_text("{}\n")
    (box.root / "proxy.log").write_text("served claude-sonnet-5-6\n")

    run_dir = tmp_path / "runs" / "run-1"
    sandbox.collect(box, run_dir)

    assert (run_dir / "streams/1-plan.jsonl").is_file() and (run_dir / "streams/1-plan.stderr").is_file()
    assert (run_dir / "sessions/x/session.jsonl").read_text() == "the session saw [REDACTED] once\n"
    assert (run_dir / "reports/1-plan/return-contract.yaml").read_text() == "worker_status: succeeded\n"
    assert (run_dir / "final-tree/cli.py").is_file() and (run_dir / "final-tree/ISSUE.md").is_file()
    assert (run_dir / "final-tree/image.bin").read_bytes() == b"\xff\xfe\x00binary"
    assert not os.path.lexists(run_dir / "final-tree/link-out")
    assert links(run_dir) == {"final-tree/link-out": "/etc/hostname"}
    assert not (run_dir / "final-tree/.git").exists()
    for name in ("standin.log", "standin-claude.log", "proxy.log"):
        assert (run_dir / name).is_file()
    kept = [p for p in run_dir.rglob("*") if p.is_file() and not p.is_symlink()]
    assert len(kept) > 10 and not [p for p in kept if TOKEN.encode() in p.read_bytes()]


def test_collect_redacts_a_file_with_a_broken_character(box, tmp_path):
    (box.root / "streams").mkdir()
    cut = f'{{"note": "{TOKEN}"}}\n'.encode() + "é".encode()[:1]  # a stream cut in the middle of a character
    (box.root / "streams/1-plan.jsonl").write_bytes(cut)
    sandbox.collect(box, tmp_path / "run-3")
    assert (tmp_path / "run-3/streams/1-plan.jsonl").read_bytes() == b'{"note": "[REDACTED]"}\n\xc3'


def test_collect_does_not_follow_a_source_folder_that_is_a_link(box, tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "private.txt").write_text("not of this job\n")
    (box.repo / ".dev").mkdir()
    (box.repo / ".dev/job").symlink_to(outside)
    (box.root / "streams").symlink_to(outside)
    sandbox.collect(box, tmp_path / "run-4")
    kept = [p for p in (tmp_path / "run-4").rglob("*") if p.is_file() and not p.is_symlink()]
    assert kept and not [p for p in kept if p.name == "private.txt"]
    assert not list((tmp_path / "run-4/reports").iterdir()) and not list((tmp_path / "run-4/streams").iterdir())
    assert not os.path.lexists(tmp_path / "run-4/final-tree/.dev/job")
    assert list(links(tmp_path / "run-4")) == ["final-tree/.dev/job"]


def test_collect_redacts_link_targets_and_names(box, tmp_path):
    (box.repo / "to-secret").symlink_to(f"/tmp/{TOKEN}/x")
    (box.repo / f"dir-{TOKEN}").mkdir()
    (box.repo / f"dir-{TOKEN}" / f"file-{TOKEN}.txt").write_text("plain\n")
    sandbox.collect(box, tmp_path / "run-5")
    kept = tmp_path / "run-5/final-tree"
    assert (kept / "dir-[REDACTED]/file-[REDACTED].txt").read_text() == "plain\n"
    assert links(tmp_path / "run-5") == {"final-tree/to-secret": "/tmp/[REDACTED]/x"}
    names = [str(p) for p in kept.rglob("*")] + [(tmp_path / "run-5/links.json").read_text()]
    assert not [name for name in names if TOKEN in name]


@pytest.mark.parametrize(
    ("link_name", "folder_name"),
    [(f"d-{TOKEN}", "d-[REDACTED]"), ("sk-ant-" + "a1B2" * 10, "[REDACTED]")],
)
def test_collect_never_writes_through_a_link(box, tmp_path, link_name, folder_name):
    outside = tmp_path / "outside"
    outside.mkdir()
    (box.repo / link_name).symlink_to(outside)
    (box.repo / folder_name).mkdir()
    (box.repo / folder_name / "planted.txt").write_text("planted\n")
    sandbox.collect(box, tmp_path / "run-6")
    assert not list(outside.iterdir())
    assert (tmp_path / "run-6/final-tree" / folder_name / "planted.txt").read_text() == "planted\n"
    assert list(links(tmp_path / "run-6")) == [f"final-tree/{folder_name}"]


def test_collect_keeps_entries_whose_cleaned_names_are_equal(box, tmp_path):
    (box.repo / f"x-{TOKEN}").write_text("file x\n")
    (box.repo / "x-[REDACTED]").mkdir()
    (box.repo / "x-[REDACTED]/inner.txt").write_text("inner\n")
    for name, text in ((f"y-{TOKEN}", "first\n"), ("y-[REDACTED]", "second\n")):
        (box.repo / name).mkdir()
        (box.repo / name / "a.txt").write_text(text)
    (box.repo / f"f-{TOKEN}").symlink_to("/etc/hostname")
    (box.repo / "f-[REDACTED]").write_text("file f\n")
    sandbox.collect(box, tmp_path / "run-7")
    kept = tmp_path / "run-7/final-tree"
    assert (kept / "x-[REDACTED]/inner.txt").read_text() == "inner\n"
    assert (kept / "x-[REDACTED]~2").read_text() == "file x\n"
    assert (kept / "y-[REDACTED]/a.txt").read_text() == "second\n"
    assert (kept / "y-[REDACTED]~2/a.txt").read_text() == "first\n"
    assert (kept / "f-[REDACTED]").read_text() == "file f\n"
    assert links(tmp_path / "run-7") == {"final-tree/f-[REDACTED]": "/etc/hostname"}


def test_collect_works_when_a_run_left_nothing(box, tmp_path):
    sandbox.collect(box, tmp_path / "run-2")
    for name in ("reports", "sessions", "streams", "final-tree"):
        assert (tmp_path / "run-2" / name).is_dir()
    assert not (tmp_path / "run-2" / "standin-claude.log").exists()


def test_remove_deletes_the_job_folder(box):
    sandbox.remove(box)
    assert not box.root.exists()


@pytest.mark.parametrize("name", ["other", "job-zzzzzzzz", "job-0123456"])
def test_remove_refuses_a_folder_that_is_not_a_job_folder(box, tmp_path, name):
    other = tmp_path / name
    for part in ("repo", "home", "bin", "tmp"):
        (other / part).mkdir(parents=True)
    with pytest.raises(sandbox.SandboxError) as caught:
        sandbox.remove(dataclasses.replace(box, root=other))
    assert caught.value.code == "E-NOT-A-JOB-FOLDER"
    assert (other / "repo").is_dir() and box.root.is_dir()


def test_remove_refuses_a_job_named_folder_it_did_not_make(box, tmp_path):
    bare = tmp_path / "job-0123abcd"
    bare.mkdir()
    (bare / "keep.txt").write_text("x")
    with pytest.raises(sandbox.SandboxError):
        sandbox.remove(dataclasses.replace(box, root=bare))
    assert (bare / "keep.txt").is_file()
