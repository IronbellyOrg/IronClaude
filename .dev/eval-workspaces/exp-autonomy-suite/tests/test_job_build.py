"""The job folder that `sandbox.build` makes for a job with and without a `setup.patch`."""

import shutil
import subprocess
from pathlib import Path

import pytest
import sandbox
from test_steps import options

JOBS = Path(__file__).resolve().parents[1] / "jobs"


def build(tmp_path, job_dir):
    world, keywords = options(tmp_path)
    return world, lambda: sandbox.build(job_dir, "HEAD", None, "http://127.0.0.1:9", live=False, **keywords)


def git(box, *args):
    done = subprocess.run(["git", *args], cwd=box.repo, env=box.env, check=True, capture_output=True, text=True)
    return done.stdout


@pytest.mark.parametrize("name,planted", [("J1", False), ("J2", True)])
def test_the_setup_patch_is_in_the_one_commit(tmp_path, name, planted):
    box = build(tmp_path, JOBS / name)[1]()
    try:
        assert ("late -= 1" in (box.repo / "dates.py").read_text()) is planted
        assert git(box, "status", "--porcelain") == ""
        assert git(box, "rev-list", "--count", "HEAD") == "1\n"
        assert not list(box.root.rglob("setup.patch"))
    finally:
        sandbox.remove(box)


def test_j6_is_built_with_its_fault_in_the_one_commit(tmp_path):
    box = build(tmp_path, JOBS / "J6")[1]()
    try:
        assert "loans[index] = new" in (box.repo / "store.py").read_text()
        assert git(box, "status", "--porcelain") == ""
        assert git(box, "rev-list", "--count", "HEAD") == "1\n"
        assert not list(box.root.rglob("setup.patch"))
    finally:
        sandbox.remove(box)


def test_a_setup_patch_that_does_not_apply_leaves_no_folder(tmp_path):
    job = tmp_path / "job"
    job.mkdir()
    shutil.copy(JOBS / "J2" / "ISSUE.md", job / "ISSUE.md")
    (job / "setup.patch").write_text("--- a/nothing.py\n+++ b/nothing.py\n@@ -1 +1 @@\n-x\n+y\n")
    world, run = build(tmp_path, job)
    with pytest.raises(sandbox.SandboxError, match="E-SETUP-PATCH"):
        run()
    assert not list(world.base.glob("job-*"))
