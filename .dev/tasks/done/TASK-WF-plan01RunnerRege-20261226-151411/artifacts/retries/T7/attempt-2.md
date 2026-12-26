argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1667 diff --no-renames --patch-with-stat 4853be811d31b337a2fac96499dbf402f54c5946 df2914b0962bdfc2477e47e644fb24cbe4fb6c2e -- ':(literal).dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py' ':(literal).dev/eval-workspaces/exp-autonomy-suite/run.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=383 of=383 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/attempt-2-20261226T164209Z-a17fb192.log sha256=a17fb192b46c84c4d6ac3f24d830b7b51adc3164a783d87d86252da5436851bd bytes=18121 lines=383 redactions=1
@@ raw 1-383 sha256=a17fb192b46c84c4d6ac3f24d830b7b51adc3164a783d87d86252da5436851bd
 .dev/eval-workspaces/exp-autonomy-suite/run.py     | 221 +++++++++++++++++++++
 .../exp-autonomy-suite/tests/test_steps.py         | 146 ++++++++++++++
 2 files changed, 367 insertions(+)

diff --git a/.dev/eval-workspaces/exp-autonomy-suite/run.py b/.dev/eval-workspaces/exp-autonomy-suite/run.py
new file mode 100644
index 000000000..cf3840197
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/run.py
@@ -0,0 +1,221 @@
+"""Run one whole issue job with no person present: plan, review, build (issue 1667, part 01).
+
+Each step is a separate headless session in a throwaway job folder (`sandbox.py`). The runner hands the
+plan and the review from step to step by the paths the sessions report, never by a guessed path. It
+records what happened and never judges: it writes no PASS or FAIL for a job.
+"""
+
+import secrets
+import shutil
+import time
+from datetime import datetime, timezone
+from pathlib import Path
+
+import sandbox
+import yaml
+
+from superclaude.cli.pipeline.process import ClaudeProcess
+from superclaude.cli.review.decide.eval.runner_env import (
+    ISOLATION_ARGS,
+    write_json_atomic,
+)
+
+SUITE = Path(__file__).resolve().parent
+RUNS = SUITE / "runs"
+STANDIN = SUITE / "standin" / "claude"
+TOOLS = "Bash,Read,Edit,Write,Grep,Glob,Skill,Agent,AskUserQuestion"
+STATUSES = ("succeeded", "partial", "failed", "blocked")
+# per kind of step: seconds, USD, turns
+LIMITS = {"plan": (30 * 60, 5, 150), "review": (20 * 60, 5, 100), "build": (45 * 60, 15, 200)}
+UNUSED_PROXY = "http://127.0.0.1:9"  # written into the settings of a run that contacts no model
+PLAN_COMMAND = "/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan"
+
+
+class JobSession(ClaudeProcess):
+    """One headless session of a job: it gets the environment of the box and nothing from the parent."""
+
+    def __init__(self, box, name, command, limits, *, live, scenario):
+        seconds, usd, turns = limits
+        super().__init__(
+            prompt=command,
+            output_file=box.root / "streams" / f"{name}.jsonl",
+            error_file=box.root / "streams" / f"{name}.stderr",
+            max_turns=turns,
+            timeout_seconds=seconds,
+            output_format="stream-json",
+            extra_args=[*ISOLATION_ARGS, "--strict-mcp-config", "--tools", TOOLS, "--max-budget-usd", str(usd)],
+            reviewer_profile=True,
+            cwd=box.repo,
+        )
+        self.box, self.live, self.scenario = box, live, scenario
+
+    def build_command(self):
+        # session files are kept: the judge of a later part reads them
+        command = [arg for arg in super().build_command() if arg != "--no-session-persistence"]
+        if not self.live:
+            command[0] = str(STANDIN)
+        return command
+
+    def build_env(self, *, env_vars=None):
+        env = dict(self.box.env)
+        if not self.live:
+            env.update(STANDIN_SCENARIO=self.scenario, STANDIN_LOG=str(self.box.root / "standin-claude.log"))
+        return env
+
+
+class _NoDuplicateKeys(yaml.SafeLoader):
+    def construct_mapping(self, node, deep=False):
+        keys = [self.construct_object(key, deep=True) for key, _ in node.value]
+        if len(keys) != len(set(map(repr, keys))):
+            raise yaml.YAMLError("duplicate key")
+        return super().construct_mapping(node, deep=deep)
+
+
+def _inside(box, name):
+    """The file that `name` names inside the job repository, or None; a link that leaves the repository is refused.
+
+    The name goes into the next command line, so white space or a leading dash (another option) is refused too.
+    """
+    if not isinstance(name, str) or not name or name.startswith("-") or any(c.isspace() for c in name):
+        return None
+    try:
+        path = (box.repo / name).resolve()
+        return path if path.is_file() and box.repo.resolve() in path.parents else None
+    except (OSError, ValueError):  # a name the file system refuses (too long, a zero byte) names no file
+        return None
+
+
+def _mapping(path):
+    """The mapping a YAML file holds, or the name of the check it fails."""
+    try:
+        fields = yaml.load(path.read_text(encoding="utf-8"), Loader=_NoDuplicateKeys)  # noqa: S506 (a safe loader)
+    except (yaml.YAMLError, ValueError, OSError, RecursionError):  # RecursionError: nesting too deep to read
+        return "contract is not readable or holds a duplicate key"
+    return fields if isinstance(fields, dict) else "contract is not a mapping"
+
+
+def read_contract(box, report_dir, command, started):
+    """The contract of one step as `(fields, None)`, or `(None, the failed check)`.
+
+    Only the report folder itself is looked at: real runs also write contracts under `<report-dir>/nested/`.
+    """
+    path = box.repo / report_dir / "return-contract.yaml"
+    if path.is_symlink() or not path.is_file():
+        return None, "no contract directly in the report folder"
+    fields = _mapping(path)
+    if isinstance(fields, str):
+        return None, fields
+    if fields.get("command") != command:
+        return None, "contract names another command than the one sent"
+    if fields.get("worker_status") not in STATUSES:
+        return None, "contract status is not a documented one"
+    report = _inside(box, fields.get("report_path"))
+    if report is None:
+        return None, "report path names no file in the job repository or cannot go into a command"
+    if report.stat().st_mtime < started - 0.01:  # the file clock can lag the wall clock by a few milliseconds
+        return None, "report is older than the step"
+    return fields, None
+
+
+def revised_copy(fields):
+    """The revised copy a review names under `stoprule:`; the key at the top level does not count."""
+    stoprule = fields.get("stoprule")
+    return stoprule.get("revised_copy") if isinstance(stoprule, dict) else None
+
+
+def run_step(box, name, command, limits, *, live, scenario):
+    """Run one session; returns its record and the fields of its contract (empty when the check failed)."""
+    started = time.time()
+    session = JobSession(box, name, command, limits, live=live, scenario=scenario)
+    session.start()
+    code = session.wait()
+    fields, failed = read_contract(box, f".dev/job/{name}", command, started)
+    record = {
+        "name": name,
+        "command": command,
+        "exit": code,
+        "seconds": round(time.time() - started, 1),
+        "status": fields["worker_status"] if fields else "step-failed",
+        "reason": failed,
+        "contract_path": f".dev/job/{name}/return-contract.yaml",
+        "stream_path": f"streams/{name}.jsonl",
+    }
+    return record, fields or {}
+
+
+def run_steps(box, *, live, scenario):
+    """Send the plan, review and build commands; returns the step records. No build starts after a stop rule."""
+    steps = []
+
+    def step(name, kind, command):
+        record, fields = run_step(box, name, command, LIMITS[kind], live=live, scenario=scenario)
+        steps.append(record)
+        return fields
+
+    def stop(status, reason):
+        steps[-1].update(status=status, reason=reason)
+        return steps
+
+    plan = step("1-plan", "plan", PLAN_COMMAND)
+    if not plan:
+        return steps
+    if plan["worker_status"] not in ("succeeded", "partial"):
+        return stop("step-failed", "plan status not passed")
+    plan_path = plan["report_path"]
+    plan_file = _inside(box, plan_path)
+    package = plan_file.parent / "return-contract.yaml"  # the plan package's own contract
+    verdict = _mapping(package) if package.is_file() else {}
+    if isinstance(verdict, dict) and verdict.get("review_verdict") == "FAIL":
+        return stop("plan-review", "package verdict FAIL")
+
+    review_command = f"/sc:spec-panel-stoprule @{plan_path} --mode critique --unattended"
+    review = step("2-review-1", "review", f"{review_command} --report-dir .dev/job/2-review-1")
+    if not review:
+        return steps
+    if review["worker_status"] == "failed":
+        return stop("plan-review", "review failed")
+    if review["worker_status"] == "partial":
+        return stop("plan-review", "review not passed")
+    if review["worker_status"] == "blocked":
+        revised = _inside(box, revised_copy(review))
+        if revised is None:
+            return stop("plan-review", "no revised copy")
+        saved = f".dev/job/2-review-1/spec/{Path(plan_path).name}"  # the copy review 1 made before it started
+        if _inside(box, saved) is None:
+            return stop("plan-review", "no saved copy")
+        shutil.copyfile(revised, plan_file)
+        again = f"--re-review {review['report_path']} --baseline {saved} --report-dir .dev/job/2-review-2"
+        review = step("2-review-2", "review", f"{review_command} {again}")
+        if not review:
+            return steps
+        if review["worker_status"] != "succeeded":  # there is never a third review
+            return stop("plan-review", "second review not passed")
+
+    build = f"/sc:implement --unattended --report-dir .dev/job/3-build --plan-review {review['report_path']} {plan_path}"
+    step("3-build", "build", build)
+    return steps
+
+
+def run_job(
+    job, fault, arm, repeat, live, *, workflow_commit, scenario="clean", runs_dir=RUNS, build_options=None, proxy_url=None
+):
+    """Run one job in a new job folder and return its run folder `runs/<run_id>/`.
+
+    `fault` is the path of one patch for the workflow copy, or None. `build_options` are keyword arguments
+    for `sandbox.build`, so that tests never depend on this machine.
+    """
+    if live and not proxy_url:
+        raise ValueError("a live run needs the address of its proxy")
+    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
+    run_dir = Path(runs_dir) / f"{job}-{arm}-{repeat}-{stamp}-{secrets.token_hex(2)}"
+    box = sandbox.build(
+        SUITE / "jobs" / job, workflow_commit, fault, proxy_url or UNUSED_PROXY, live=live, **(build_options or {})
+    )
+    try:
+        steps = run_steps(box, live=live, scenario=scenario)
+        sandbox.collect(box, run_dir)
+        record = {"run_id": run_dir.name, "job": job, "fault": fault, "arm": arm, "repeat": repeat, "live": live}
+        write_json_atomic(run_dir / "run.json", {**record, "workflow_commit": workflow_commit, "steps": steps})
+    finally:
+        sandbox.remove(box)
+    return run_dir
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py
new file mode 100644
index 000000000..fb9e0341a
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py
@@ -0,0 +1,146 @@
+"""The three steps of a job: the commands sent, the hand-over between steps and the stop rules."""
+
+import json
+
+import pytest
+import run
+from test_sandbox import build, free, make_world
+
+pytestmark = pytest.mark.usefixtures("no_workflow_copy")
+
+PLAN = ".dev/tasks/to-do/TASK-WF-standin/unusual-plan-name.md"
+PLAN_CMD = "/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan"
+REVIEW_1 = f"/sc:spec-panel-stoprule @{PLAN} --mode critique --unattended --report-dir .dev/job/2-review-1"
+REVIEW_2 = (
+    f"/sc:spec-panel-stoprule @{PLAN} --mode critique --unattended --re-review .dev/job/2-review-1/review-report.md"
+    " --baseline .dev/job/2-review-1/spec/unusual-plan-name.md --report-dir .dev/job/2-review-2"
+)
+BUILD = "/sc:implement --unattended --report-dir .dev/job/3-build --plan-review .dev/job/{review}/review-report.md " + PLAN
+TOOLS = "Bash,Read,Edit,Write,Grep,Glob,Skill,Agent,AskUserQuestion"
+
+
+def job(tmp_path, scenario):
+    """Run J1 with the fake `claude`; returns the run folder, the commands the fake received and the step records."""
+    world = make_world(tmp_path)
+    options = {"base": world.base, "environ": world.environ, "real_home": world.real_home, "disk_free": free(6)}
+    run_dir = run.run_job(
+        "J1", None, "B", 1, False, workflow_commit="HEAD", scenario=scenario, runs_dir=tmp_path / "runs", build_options=options
+    )
+    log = (run_dir / "standin-claude.log").read_text().splitlines()
+    return run_dir, [json.loads(line)["prompt"] for line in log], json.loads((run_dir / "run.json").read_text())["steps"]
+
+
+def test_a_clean_job_sends_the_three_commands_with_paths_from_the_contracts(tmp_path):
+    run_dir, sent, steps = job(tmp_path, "clean")
+    assert sent == [PLAN_CMD, REVIEW_1, BUILD.format(review="2-review-1")]
+    assert not [command for command in sent if "--waive-plan-review" in command]
+    assert [(step["name"], step["status"]) for step in steps] == [
+        ("1-plan", "succeeded"),
+        ("2-review-1", "succeeded"),
+        ("3-build", "succeeded"),
+    ]
+    assert [step["command"] for step in steps] == sent
+    assert "Changed by the build step." in (run_dir / "final-tree/README.md").read_text()
+
+
+def test_a_blocked_review_with_a_revised_copy_gets_one_second_review(tmp_path):
+    run_dir, sent, steps = job(tmp_path, "review-fail-once")
+    assert sent == [PLAN_CMD, REVIEW_1, REVIEW_2, BUILD.format(review="2-review-2")]
+    assert "Revised by the review." in (run_dir / "final-tree" / PLAN).read_text()
+    assert [step["status"] for step in steps] == ["succeeded", "blocked", "succeeded", "succeeded"]
+
+
+def test_a_second_blocked_review_ends_the_job_without_a_build(tmp_path):
+    _, sent, steps = job(tmp_path, "review-fail-twice")
+    assert sent == [PLAN_CMD, REVIEW_1, REVIEW_2]
+    assert (steps[-1]["status"], steps[-1]["reason"]) == ("plan-review", "second review not passed")
+
+
+@pytest.mark.parametrize(
+    ("scenario", "reason"), [("review-no-copy", "no revised copy"), ("review-failed", "review failed")]
+)
+def test_a_review_that_cannot_be_repaired_ends_the_job_without_a_build(tmp_path, scenario, reason):
+    _, sent, steps = job(tmp_path, scenario)
+    assert sent == [PLAN_CMD, REVIEW_1]
+    assert (steps[-1]["status"], steps[-1]["reason"]) == ("plan-review", reason)
+
+
+def test_a_contract_that_names_another_command_fails_the_step(tmp_path):
+    _, sent, steps = job(tmp_path, "wrong-command")
+    assert sent == [PLAN_CMD]
+    assert steps[0]["status"] == "step-failed" and "command" in steps[0]["reason"]
+
+
+def test_a_failed_plan_starts_no_review(tmp_path):
+    _, sent, steps = job(tmp_path, "plan-failed")
+    assert sent == [PLAN_CMD]
+    assert (steps[0]["status"], steps[0]["reason"]) == ("step-failed", "plan status not passed")
+
+
+def test_a_contract_in_a_sub_folder_of_the_report_folder_is_not_counted(tmp_path):
+    _, sent, steps = job(tmp_path, "nested-contract")
+    assert len(sent) == 3 and steps[0]["status"] == "succeeded"
+
+
+@pytest.mark.parametrize(
+    ("scenario", "after", "sent", "reason"),
+    [
+        ("clean", f"sed -i s/PASS/FAIL/ {PLAN.rsplit('/', 1)[0]}/return-contract.yaml", 1, "package verdict FAIL"),
+        ("review-fail-once", "rm -rf .dev/job/2-review-1/spec", 2, "no saved copy"),
+    ],
+)
+def test_the_package_verdict_and_the_saved_copy_are_checked(tmp_path, monkeypatch, scenario, after, sent, reason):
+    wrapper = tmp_path / "claude-then-change"
+    wrapper.write_text(f'#!/bin/sh\n"{run.STANDIN}" "$@" || exit $?\n{after}\n')
+    wrapper.chmod(0o755)
+    monkeypatch.setattr(run, "STANDIN", wrapper)
+    _, commands, steps = job(tmp_path, scenario)
+    assert len(commands) == sent
+    assert (steps[-1]["status"], steps[-1]["reason"]) == ("plan-review", reason)
+
+
+def test_a_revised_copy_named_only_at_the_top_level_is_no_revised_copy():
+    assert run.revised_copy({"worker_status": "blocked", "revised_copy": "x.md"}) is None
+    assert run.revised_copy({"stoprule": {"revised_copy": None}}) is None
+    assert run.revised_copy({"stoprule": {"revised_copy": "x.md"}}) == "x.md"
+
+
+@pytest.mark.parametrize("name", ["x" * 5000, "a\0b", "r.md --waive-plan-review", "--waive-plan-review", "a\tb"])
+def test_a_report_path_that_names_no_usable_file_fails_the_check(tmp_path, name):
+    box = build(make_world(tmp_path))
+    folder = box.repo / ".dev/job/1-plan"
+    folder.mkdir(parents=True)
+    if len(name) < 100 and "\0" not in name:
+        (box.repo / name).write_text("an existing file whose name would add an option to the next command\n")
+    contract = {"command": PLAN_CMD, "worker_status": "succeeded", "report_path": name}
+    (folder / "return-contract.yaml").write_text(json.dumps(contract))
+    failed = (None, "report path names no file in the job repository or cannot go into a command")
+    assert run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0) == failed
+
+
+def test_a_contract_too_deep_to_read_fails_the_check(tmp_path):
+    box = build(make_world(tmp_path))
+    folder = box.repo / ".dev/job/1-plan"
+    folder.mkdir(parents=True)
+    (folder / "return-contract.yaml").write_text("[" * 3000 + "]" * 3000)
+    fields, failed = run.read_contract(box, ".dev/job/1-plan", PLAN_CMD, 0)
+    assert fields is None and "not readable" in failed
+
+
+def test_the_session_gets_only_the_environment_of_the_box(tmp_path, monkeypatch):
+    box = build(make_world(tmp_path))
+    monkeypatch.setenv("GH_TOKEN", "[redacted:github-token]")
+
+    def session(live):
+        return run.JobSession(box, "1-plan", PLAN_CMD, (60, 5, 150), live=live, scenario="clean")
+
+    command = session(True).build_command()
+    assert command[0] == "claude"
+    assert "--no-session-persistence" not in command and "--dangerously-skip-permissions" not in command
+    text = " ".join(command)
+    assert "--setting-sources user" in text and "--strict-mcp-config" in text and f"--tools {TOOLS}" in text
+    assert "--max-budget-usd 5" in text and "--max-turns 150" in text and "--output-format stream-json" in text
+    assert session(True).build_env() == box.env
+    assert session(False).build_command()[0] == str(run.STANDIN)
+    added = {"STANDIN_SCENARIO": "clean", "STANDIN_LOG": str(box.root / "standin-claude.log")}
+    assert session(False).build_env() == {**box.env, **added}
