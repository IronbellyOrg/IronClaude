"""The stand-in's known-good answer, judged with no model (issue 1667 part 03, FR-31)."""

import json
from pathlib import Path

import judge
import pytest
import run
import sandbox
from test_judge_record import edit
from test_steps import options

SUITE = Path(__file__).resolve().parents[1]
JOBS = SUITE / "jobs"
NAMES = sorted(path.parent.name for path in JOBS.glob("*/ISSUE.md"))
SECRET_FILES = ("hidden_check.py", "good.patch", "bad.patch")


def job(tmp_path, name, patch):
    return run.run_job(
        name, None, "C2", 1, False, workflow_commit="HEAD", scenario=f"known-good:{patch}",
        runs_dir=tmp_path / "runs", build_options=options(tmp_path)[1],
    )  # fmt: skip


@pytest.mark.parametrize("name", NAMES)
def test_the_good_answer_is_judged_pass(tmp_path, monkeypatch, name):
    secrets = [(JOBS / name / file).read_bytes() for file in SECRET_FILES]
    seen = []

    def look_then_remove(box, real=sandbox.remove):
        for path in box.root.rglob("*"):
            if path.is_file() and not path.is_symlink():
                data = path.read_bytes()
                assert path.name not in SECRET_FILES, path
                assert not [secret for secret in secrets if secret in data], path
                seen.append(path)
        real(box)

    monkeypatch.setattr(sandbox, "remove", look_then_remove)
    run_dir = job(tmp_path, name, JOBS / name / "good.patch")
    assert seen
    record = judge.judge(run_dir)
    assert (record["outcome"], record["reasons"]) == ("PASS", []), record
    assert record["served"] == ["reference-calibration"]
    assert record["checks"] and all(record["checks"].values())
    assert not [key for key in record["nulls"] if key.startswith(("tokens:", "questions:"))]
    assert record["tokens"]["output"] > 0
    assert judge.judge(edit(run_dir, arm="B"))["reasons"] == ["served-model"]


@pytest.mark.parametrize("name", NAMES)
def test_the_bad_answer_is_judged_fail(tmp_path, name):
    record = judge.judge(job(tmp_path, name, JOBS / name / "bad.patch"))
    assert (record["outcome"], record["reasons"]) == ("FAIL", ["hidden-check"]), record


def test_a_patch_that_does_not_apply_is_not_a_pass(tmp_path):
    patch = tmp_path / "broken.patch"
    patch.write_text("--- a/nothing.py\n+++ b/nothing.py\n@@ -1 +1 @@\n-x\n+y\n")
    run_dir = job(tmp_path, "J1", patch)
    steps = json.loads((run_dir / "run.json").read_text())["steps"]
    assert steps[-1]["status"] == "failed"
    assert judge.judge(run_dir)["outcome"] != "PASS"
