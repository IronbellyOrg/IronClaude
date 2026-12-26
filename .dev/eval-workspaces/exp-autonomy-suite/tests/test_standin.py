"""The fake `claude` that takes the place of the real program in tests."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

STANDIN = Path(__file__).resolve().parents[1] / "standin" / "claude"
PLAN = "/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan"
RESULT = {"type": "result", "total_cost_usd": 0.0, "num_turns": 1, "permission_denials": []}
SECRET = "secret-value-123"


class Box:
    """A working folder and a private home for one fake session after another."""

    def __init__(self, tmp_path, scenario=None):
        self.work = tmp_path / "work"
        self.home = tmp_path / "home"
        self.log = tmp_path / "standin.log"
        self.scenario = scenario
        self.work.mkdir()
        self.home.mkdir()
        (self.work / "README.md").write_text("# shelf\n")
        (self.work / "ISSUE.md").write_text("# issue\n")

    def run(self, prompt, timeout=20):
        env = {"PATH": "/usr/bin:/bin", "HOME": str(self.home), "STANDIN_LOG": str(self.log), "SOME_TOKEN": SECRET}
        if self.scenario:
            env["STANDIN_SCENARIO"] = self.scenario
        return subprocess.run(
            [sys.executable, str(STANDIN), "--print", "--max-turns", "5"],
            input=prompt,
            cwd=self.work,
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )

    def contract(self, report_dir):
        return yaml.safe_load((self.work / report_dir / "return-contract.yaml").read_text())

    def plan(self):
        done = self.run(PLAN)
        assert done.returncode == 0, done.stderr
        return self.contract(".dev/job/1-plan")

    def review(self, plan, number=1, extra=""):
        rd = f".dev/job/2-review-{number}"
        prompt = f"/sc:spec-panel-stoprule @{plan} --mode critique --unattended {extra}--report-dir {rd}"
        done = self.run(prompt)
        assert done.returncode == 0, done.stderr
        return prompt, self.contract(rd)

    def product_files(self):
        return {
            str(p.relative_to(self.work)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in self.work.rglob("*")
            if p.is_file() and ".dev" not in p.relative_to(self.work).parts
        }


def _last_record(done):
    return json.loads(done.stdout.strip().splitlines()[-1])


def test_clean_plan_step_run_directly(tmp_path):
    box = Box(tmp_path)  # no STANDIN_SCENARIO: the scenario is `clean`
    done = box.run(PLAN)
    assert done.returncode == 0, done.stderr
    contract = box.contract(".dev/job/1-plan")
    assert contract["command"] == PLAN
    assert contract["worker_status"] == "succeeded"
    plan = box.work / contract["report_path"]
    assert plan.is_file() and plan.name == "unusual-plan-name.md"
    assert plan.read_text().count("Acceptance criteria:") >= 2
    assert yaml.safe_load((plan.parent / "return-contract.yaml").read_text())["review_verdict"] == "PASS"
    assert _last_record(done) == RESULT


def test_clean_review_and_build_steps(tmp_path):
    box = Box(tmp_path, "clean")
    plan = box.plan()["report_path"]
    prompt, review = box.review(plan)
    assert review["command"] == prompt
    assert review["worker_status"] == "succeeded"
    assert (box.work / review["report_path"]).is_file()
    assert "revised_copy" not in review
    assert review["stoprule"]["revised_copy"] is None
    saved = box.work / ".dev/job/2-review-1/spec/unusual-plan-name.md"
    assert saved.read_bytes() == (box.work / plan).read_bytes()

    before = box.product_files()
    build = f"/sc:implement --unattended --report-dir .dev/job/3-build --plan-review {review['report_path']} {plan}"
    done = box.run(build)
    assert done.returncode == 0, done.stderr
    contract = box.contract(".dev/job/3-build")
    assert (contract["command"], contract["worker_status"]) == (build, "succeeded")
    assert (box.work / contract["report_path"]).is_file()
    after = box.product_files()
    assert len([name for name in after if after[name] != before.get(name)]) == 1
    assert _last_record(done) == RESULT


def test_review_fail_once(tmp_path):
    box = Box(tmp_path, "review-fail-once")
    plan = box.plan()["report_path"]
    _, first = box.review(plan)
    assert first["worker_status"] == "blocked"
    assert "revised_copy" not in first
    revised = box.work / first["stoprule"]["revised_copy"]
    assert revised.is_file() and revised.parent == box.work / ".dev/job/2-review-1/revised"
    assert revised.read_bytes() != (box.work / plan).read_bytes()
    extra = f"--re-review {first['report_path']} --baseline .dev/job/2-review-1/spec/unusual-plan-name.md "
    _, second = box.review(plan, 2, extra)
    assert second["worker_status"] == "succeeded"
    assert second["stoprule"]["revised_copy"] is None
    assert (box.work / ".dev/job/2-review-2/spec/unusual-plan-name.md").is_file()


def test_review_fail_twice(tmp_path):
    box = Box(tmp_path, "review-fail-twice")
    plan = box.plan()["report_path"]
    _, first = box.review(plan)
    _, second = box.review(plan, 2, f"--re-review {first['report_path']} --baseline x ")
    assert (first["worker_status"], second["worker_status"]) == ("blocked", "blocked")


def test_review_no_copy(tmp_path):
    box = Box(tmp_path, "review-no-copy")
    _, review = box.review(box.plan()["report_path"])
    assert review["worker_status"] == "blocked"
    assert "revised_copy" not in review
    assert "revised_copy" in review["stoprule"] and review["stoprule"]["revised_copy"] is None


def test_review_failed(tmp_path):
    box = Box(tmp_path, "review-failed")
    _, review = box.review(box.plan()["report_path"])
    assert review["worker_status"] == "failed"
    assert "revised_copy" not in review and "revised_copy" in review["stoprule"]


def test_plan_failed_still_names_the_plan_file(tmp_path):
    contract = (box := Box(tmp_path, "plan-failed")).plan()
    assert contract["worker_status"] == "failed"
    assert (box.work / contract["report_path"]).name == "unusual-plan-name.md"
    assert (box.work / contract["report_path"]).is_file()


def test_wrong_command(tmp_path):
    contract = Box(tmp_path, "wrong-command").plan()
    assert contract["command"] != PLAN and contract["command"].startswith("/sc:")


def test_nested_contract(tmp_path):
    box = Box(tmp_path, "nested-contract")
    assert box.plan()["worker_status"] == "succeeded"
    assert (box.work / ".dev/job/1-plan/nested/x/return-contract.yaml").is_file()


def test_refused_lists_two_permission_denials(tmp_path):
    box = Box(tmp_path, "refused")
    record = _last_record(box.run(PLAN))
    assert record["type"] == "result" and len(record["permission_denials"]) == 2


def test_slow_outlives_a_short_limit(tmp_path):
    box = Box(tmp_path, "slow")
    with pytest.raises(subprocess.TimeoutExpired):
        box.run(PLAN, timeout=1)
    assert not (box.work / ".dev/job/1-plan/return-contract.yaml").exists()


def test_marker_quotes_the_workflow_command_file(tmp_path):
    box = Box(tmp_path, "marker")
    command_file = box.home / ".claude/commands/sc/workflow.md"
    command_file.parent.mkdir(parents=True)
    sentence = "STANDIN-MARKER: this harmless sentence shows which workflow copy a session read."
    command_file.write_text(f"# workflow\n\nSome text.\n{sentence}\nMore text.\n")
    assert box.plan()["worker_status"] == "succeeded"
    sessions = [p for p in (box.home / ".claude/projects").rglob("*") if p.is_file()]
    assert sessions and any(sentence in p.read_text() for p in sessions)


def test_log_line_holds_prompt_arguments_and_names_but_no_values(tmp_path):
    box = Box(tmp_path, "clean")
    box.plan()
    lines = box.log.read_text().splitlines()
    assert len(lines) == 1
    entry = json.loads(lines[0])
    assert entry["prompt"] == PLAN
    assert entry["argv"] == ["--print", "--max-turns", "5"]
    assert {"HOME", "SOME_TOKEN", "STANDIN_LOG"} <= set(entry["env_names"])
    assert SECRET not in lines[0] and str(box.home) not in lines[0]


def test_unknown_prompt_is_an_error(tmp_path):
    done = Box(tmp_path).run("hello")
    assert done.returncode == 2 and "result" not in done.stdout
