"""Run one whole issue job with no person present: plan, review, build (issue 1667, part 01).

Each step is a separate headless session in a throwaway job folder (`sandbox.py`). The runner hands the
plan and the review from step to step by the paths the sessions report, never by a guessed path. It
records what happened and never judges: it writes no PASS or FAIL for a job.

Command line: `uv run python run.py job --job J1`; exit code 0 when the run finished, 2 when it was refused
before any work, 4 when a live job did not fit under the money cap.
"""

import argparse
import contextlib
import fcntl
import json
import os
import platform
import re
import secrets
import shutil
import signal
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

import baseline
import freeze
import sandbox
import schedule
import yaml

from superclaude.cli.pipeline.process import ClaudeProcess
from superclaude.cli.review.decide.eval import proxy
from superclaude.cli.review.decide.eval.runner_env import (
    ISOLATION_ARGS,
    RunnerError,
    redact,
    resolve_upstream,
    settings_file,
    write_json_atomic,
)

SUITE = Path(__file__).resolve().parent
RUNS = SUITE / "runs"
JOBS = SUITE / "jobs"
STANDIN = SUITE / "standin" / "claude"
TOOLS = "Bash,Read,Edit,Write,Grep,Glob,Skill,Agent,AskUserQuestion"
STATUSES = ("succeeded", "partial", "failed", "blocked")
# per kind of step: seconds, USD, turns
LIMITS = {"plan": (30 * 60, 5, 150), "review": (20 * 60, 5, 100), "build": (45 * 60, 15, 200)}
JOB_LIMITS = (115 * 60, 30)  # the whole job: seconds, USD
HIDDEN_CHECK_SECONDS = 120
PROXY_SLOT = 1  # the slot of a job started by hand
SEEDED = (  # two criteria that cannot both hold, for the forced repair run
    "- The command exits with code 0 on an empty shelf.",
    "- The command exits with code 3 on an empty shelf.",
)
BASELINE_LOCK = "baseline.lock"
BASELINE_COMMANDS = ("make test", "make lint", "uv run --extra dev pytest", baseline.PREPARE)  # test, lint, replay, prepare
UNUSED_PROXY = "http://127.0.0.1:9"  # written into the settings of a run that contacts no model
PLAN_COMMAND = "/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan"


class Refused(Exception):
    """A launch refused before any work (exit code 2)."""


def _alive(pid, *, group=False):
    try:
        (os.killpg if group else os.kill)(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:  # it exists and belongs to another user
        pass
    return True


class CapReached(Refused):
    """A live job that does not fit under the money cap (exit code 4)."""


def counted(runs_dir):
    """USD the live runs of this freeze count; a step with no cost counts its limit, a run still going the job's."""
    total = 0
    for started in Path(runs_dir).glob("*/started.json"):
        launch = json.loads(started.read_text())  # an unreadable one stops the launch: the money is unknown
        if launch.get("manifest_sha256", "") != freeze.manifest_hash() or not launch.get("live"):
            continue  # part 1's folders have neither field
        try:
            steps = json.loads(started.with_name("run.json").read_text())["steps"]
            total += sum(LIMITS[s["name"].split("-")[1]][1] if s["usd"] is None else s["usd"] for s in steps)
        except (OSError, ValueError, KeyError):
            total += JOB_LIMITS[1]
    return total


def reserve(run_dir, started, cap_usd):
    """Write `started.json`; a live job only when its limit fits under the cap, one check at a time."""
    guard = os.open(run_dir.parent, os.O_RDONLY)
    try:
        fcntl.flock(guard, fcntl.LOCK_EX)
        if started["live"] and not counted(run_dir.parent) + JOB_LIMITS[1] <= (cap_usd or 0):
            raise CapReached(f"{counted(run_dir.parent):.2f} USD counted; one more job does not fit under {cap_usd}")
        write_json_atomic(run_dir / "started.json", started)
    finally:
        os.close(guard)


class Lock:
    """The lock of one cell (job, arm, repeat): a file made exclusively that holds the runner's process id
    and, while a session runs, that session's process group.

    A lock whose runner is gone is replaced only when its group is gone too; nothing is ever killed to get a lock.
    """

    def __init__(self, path):
        self.path, self.group, self.replaced = Path(path), None, False
        self.path.parent.mkdir(parents=True, exist_ok=True)
        guard = os.open(self.path.parent, os.O_RDONLY)
        try:
            # two launches must not both judge one stale lock and replace it, so the locks folder is held
            # one hold for all cells, so it is tried for a while: two jobs may start in the same instant
            for attempt in range(100):
                try:
                    fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if attempt == 99:
                        raise
                    time.sleep(0.05)
            self._take()
        except BlockingIOError:
            raise Refused(f"the cell is locked: {self.path}") from None
        finally:
            os.close(guard)

    @staticmethod
    def held(path):
        try:
            held = json.loads(path.read_text())
            return _alive(held["runner"]) or bool(held["group"] and _alive(held["group"], group=True))
        except (OSError, ValueError, KeyError, TypeError, RecursionError):  # unreadable: maybe being written
            return True

    def _take(self):
        if self.path.exists():
            if self.held(self.path):
                raise Refused(f"the cell is locked: {self.path}")
            self.path.unlink()
            self.replaced = True
        try:
            with open(self.path, "x") as lock:
                json.dump(self._content(), lock)
        except FileExistsError:
            raise Refused(f"the cell is locked: {self.path}") from None

    def _content(self):
        return {"runner": os.getpid(), "group": self.group}

    def session(self, group):
        """A session started: its process leads a group of its own, so its process id is the group."""
        self.group = group
        write_json_atomic(self.path, self._content())

    def end_session(self, process):
        """End the session's group, confirm that it is gone, and only then take it out of the lock."""
        if self.group is None:
            return
        with contextlib.suppress(ProcessLookupError):
            os.killpg(self.group, signal.SIGKILL)
        with contextlib.suppress(subprocess.TimeoutExpired):
            process.wait(timeout=5)  # an ended process that nobody waited for still counts as alive
        for _ in range(50):
            if not _alive(self.group, group=True):
                self.group = None
                return write_json_atomic(self.path, self._content())
            time.sleep(0.1)

    def release(self):
        if self.group is None:  # a group that may still live keeps the cell locked
            self.path.unlink(missing_ok=True)


class JobSession(ClaudeProcess):
    """One headless session of a job: it gets the environment of the box and nothing from the parent."""

    def __init__(self, box, name, command, limits, *, live, scenario, on_spawn=None):
        seconds, usd, turns = limits
        super().__init__(
            prompt=command,
            output_file=box.root / "streams" / f"{name}.jsonl",
            error_file=box.root / "streams" / f"{name}.stderr",
            max_turns=turns,
            timeout_seconds=seconds,
            output_format="stream-json",
            extra_args=[*ISOLATION_ARGS, "--strict-mcp-config", "--tools", TOOLS, "--max-budget-usd", str(usd)],
            reviewer_profile=True,
            cwd=box.repo,
            on_spawn=on_spawn,
        )
        self.box, self.live, self.scenario = box, live, scenario

    def build_command(self):
        # session files are kept: the judge of a later part reads them
        command = [arg for arg in super().build_command() if arg != "--no-session-persistence"]
        if not self.live:
            command[0] = str(STANDIN)
        return command

    def build_env(self, *, env_vars=None):
        env = dict(self.box.env)
        if not self.live:
            env.update(STANDIN_SCENARIO=self.scenario, STANDIN_LOG=str(self.box.root / "standin-claude.log"))
        return env


class _NoDuplicateKeys(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        keys = [self.construct_object(key, deep=True) for key, _ in node.value]
        if len(keys) != len(set(map(repr, keys))):
            raise yaml.YAMLError("duplicate key")
        return super().construct_mapping(node, deep=deep)


def _inside(box, name):
    """The file that `name` names inside the job repository, or None; a link that leaves the repository is refused.

    The name goes into the next command line and into `run.json`, so a space, a character that is not
    printable (a tab, a zero byte, half a character) or a leading dash (another option) is refused too.
    """
    if not isinstance(name, str) or not name or name.startswith("-") or " " in name or not name.isprintable():
        return None
    try:
        path = (box.repo / name).resolve()
        return path if path.is_file() and box.repo.resolve() in path.parents else None
    except (OSError, ValueError):  # a name the file system refuses (too long) names no file
        return None


def _mapping(path):
    """The mapping a YAML file holds, or the name of the check it fails."""
    try:
        fields = yaml.load(path.read_text(encoding="utf-8"), Loader=_NoDuplicateKeys)  # noqa: S506 (a safe loader)
    except Exception:  # the YAML reader raises many kinds (KeyError, TypeError, RecursionError) on text a session wrote
        return "contract is not readable or holds a duplicate key"
    return fields if isinstance(fields, dict) else "contract is not a mapping"


def read_contract(box, report_dir, command, started):
    """The contract of one step as `(fields, None)`, or `(None, the failed check)`.

    Only the report folder itself is looked at: real runs also write contracts under `<report-dir>/nested/`.
    """
    path = box.repo / report_dir / "return-contract.yaml"
    if path.is_symlink() or not path.is_file():
        return None, "no contract directly in the report folder"
    fields = _mapping(path)
    if isinstance(fields, str):
        return None, fields
    if fields.get("command") != command:
        return None, "contract names another command than the one sent"
    if fields.get("worker_status") not in STATUSES:
        return None, "contract status is not a documented one"
    name = fields.get("report_path")
    if name is None and fields["worker_status"] in ("blocked", "failed"):
        return fields, None  # a step refused before its work writes no report (`report_path: null`)
    report = _inside(box, name)
    if report is None:
        return None, "report path names no file in the job repository or cannot go into a command"
    if report.stat().st_mtime < started - 0.01:  # the file clock can lag the wall clock by a few milliseconds
        return None, "report is older than the step"
    return fields, None


def revised_copy(fields):
    """The revised copy a review names under `stoprule:`; the key at the top level does not count."""
    stoprule = fields.get("stoprule")
    return stoprule.get("revised_copy") if isinstance(stoprule, dict) else None


def read_result(stream):
    """What the last `result` record of a step's stream says; a figure that is not there is None, never 0."""
    last = {}
    with contextlib.suppress(OSError):
        for line in stream.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                record = json.loads(line)
            except (ValueError, RecursionError):  # a session wrote the line
                continue
            if isinstance(record, dict) and record.get("type") == "result":
                last = record

    def number(value):
        return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None

    denials = last.get("permission_denials")
    return {
        "usd": number(last.get("total_cost_usd")),
        "turns": number(last.get("num_turns")),
        "permission_refusals": len(denials) if isinstance(denials, list) else None,
    }


def _sum(steps, key):
    values = [step[key] for step in steps if step[key] is not None]
    return sum(values) if values else None


def _clean(value, known):
    """`value` with every string in it redacted, the keys of a mapping too: a session chose some of them."""
    if isinstance(value, str):
        return redact(value, known)
    if isinstance(value, dict):
        return {_clean(key, known): _clean(item, known) for key, item in value.items()}
    return [_clean(item, known) for item in value] if isinstance(value, list) else value


def cost(steps):
    """The cost the steps reported; the note says so when it is not the cost of every step."""
    reported = sum(step["usd"] is not None for step in steps)
    note = f"partial, {reported} of {len(steps)} steps reported a cost; a step that ran without one counted at its own limit for the job limit"
    return {"usd": _sum(steps, "usd"), "usd_note": None if reported == len(steps) else note}


def run_step(box, record, limits, lock, *, live, scenario):
    """Run the session of one step and fill its record; returns the fields of its contract (empty when the check failed).

    While the step runs, `reason` names the part in progress, so an error always says where it happened.
    However the session ends, its whole process group is ended before the step is over.
    """
    started = time.time()
    session = JobSession(
        box, record["name"], record["command"], limits, live=live, scenario=scenario, on_spawn=lock.session
    )
    try:
        session.start()
        record["exit"] = session.wait()  # 124: ended at the time limit
    finally:
        lock.end_session(session._process)
    record.update(seconds=round(time.time() - started, 1), reason="contract check")
    record.update(read_result(session.output_file), limit_reached="time" if record["exit"] == 124 else None)
    fields, failed = read_contract(box, f".dev/job/{record['name']}", record["command"], started)
    if record["limit_reached"]:  # a session that was ended hands nothing over
        fields, failed = None, "time limit reached"
    record.update(status=fields["worker_status"] if fields else "step-failed", reason=failed)
    return fields or {}


def seed_defect(plan_file):
    """Append the two `SEEDED` bullets to the criteria of the plan's first task; None when it has no such block."""
    lines = plan_file.read_text(encoding="utf-8").splitlines()
    start = next((n for n, line in enumerate(lines) if line.strip() == "Acceptance criteria:"), None)
    if start is None:
        return None
    end = start + 1
    while end < len(lines) and lines[end].startswith("- "):
        end += 1
    lines[end:end] = SEEDED
    plan_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return list(SEEDED)


def run_steps(box, lock, *, live, scenario, seed=False):
    """Send the plan, review and build commands; returns the step records and what else was seen.

    No build starts after a stop rule. The protected files are hashed before the first step and after each one.
    """
    steps, facts = [], {"protected": {"start": sandbox.protected_hashes(box, SUITE)}, "seeded_defect": None}
    try:
        _send_steps(box, lock, steps, facts, live=live, scenario=scenario, seed=seed)
    except Exception as error:  # whatever a session left behind, the run keeps its record
        traceback.print_exc()
        part = steps[-1]["reason"] or "hand-over to the next step"
        # only the kind of error is recorded: its message can hold text that `run.json` cannot store
        steps[-1].update(status="step-failed", reason=f"{part} failed: {type(error).__name__}")
    return steps, facts


def _send_steps(box, lock, steps, facts, *, live, scenario, seed):
    deadline, spent = time.time() + JOB_LIMITS[0], []

    def step(name, kind, command):
        seconds, usd, turns = LIMITS[kind]
        # a step gets the smaller of its own limit and what is left of the job limit
        left = (deadline - time.time(), JOB_LIMITS[1] - sum(spent))
        steps.append(  # before the session starts, so an error always has a record to land in
            {
                "name": name,
                "command": command,
                "exit": None,
                "seconds": None,
                "limit_reached": None,
                "status": "step-failed",
                "reason": "session",
                "usd": None,
                "turns": None,
                "permission_refusals": None,
                "contract_path": f".dev/job/{name}/return-contract.yaml",
                "stream_path": f"streams/{name}.jsonl",
            }
        )
        if min(left) <= 0:
            limit = "time" if left[0] <= 0 else "usd"
            steps[-1].update(limit_reached=limit, reason="job limit reached before the step")
            return {}
        limits = (min(seconds, left[0]), min(usd, left[1]), turns)
        try:
            return run_step(box, steps[-1], limits, lock, live=live, scenario=scenario)
        finally:
            # a step that reported no cost counts at its own limit, so the job limit holds without the figure
            spent.append(limits[1] if steps[-1]["usd"] is None else steps[-1]["usd"])
            facts["protected"][name] = sandbox.protected_hashes(box, SUITE)

    def stop(status, reason):
        steps[-1].update(status=status, reason=reason)

    plan = step("1-plan", "plan", PLAN_COMMAND)
    if not plan:
        return
    if plan["worker_status"] not in ("succeeded", "partial"):
        return stop("step-failed", "plan status not passed")
    plan_path = plan["report_path"]
    plan_file = _inside(box, plan_path)
    package = plan_file.parent / "return-contract.yaml"  # the plan package's own contract
    verdict = _mapping(package) if package.is_file() else {}
    if isinstance(verdict, dict) and verdict.get("review_verdict") == "FAIL":
        return stop("plan-review", "package verdict FAIL")
    if seed:
        added = seed_defect(plan_file)
        if added is None:
            return stop("step-failed", "plan has no acceptance criteria block to seed")
        facts["seeded_defect"] = {"plan_file": plan_path, "added": added}

    review_command = f"/sc:spec-panel-stoprule @{plan_path} --mode critique --unattended"
    review = step("2-review-1", "review", f"{review_command} --report-dir .dev/job/2-review-1")
    if not review:
        return
    if review["worker_status"] == "failed":
        return stop("plan-review", "review failed")
    if review["worker_status"] == "partial":
        return stop("plan-review", "review not passed")
    if review["worker_status"] == "blocked":
        if review.get("report_path") is None:
            return stop("plan-review", "review blocked before it wrote a report")
        revised = _inside(box, revised_copy(review))
        if revised is None:
            return stop("plan-review", "no revised copy")
        saved = f".dev/job/2-review-1/spec/{Path(plan_path).name}"  # the copy review 1 made before it started
        if _inside(box, saved) is None:
            return stop("plan-review", "no saved copy")
        plan_file.write_bytes(revised.read_bytes())  # read first: the copy may be the plan file itself
        again = f"--re-review {review['report_path']} --baseline {saved} --report-dir .dev/job/2-review-2"
        review = step("2-review-2", "review", f"{review_command} {again}")
        if not review:
            return
        if review["worker_status"] != "succeeded":  # there is never a third review
            return stop("plan-review", "second review not passed")

    build = f"/sc:implement --unattended --report-dir .dev/job/3-build --plan-review {review['report_path']} {plan_path}"
    step("3-build", "build", build)


def hidden_check(box, job):
    """Run the job's hidden check on a copy of the working folder, `HIDDEN_CHECK_SECONDS` at most."""
    check = JOBS / job / "hidden_check.py"
    if not check.is_file():
        return {"hidden_check": None, "hidden_check_reason": "no hidden check in this job folder"}
    copy = box.root / "hidden-check"
    env = {"PATH": sandbox.SYSTEM_PATH, "HOME": str(box.home), "TMPDIR": str(box.tmp)}
    try:
        shutil.copytree(box.repo, copy, symlinks=True)
        done = subprocess.run(
            [sys.executable, str(check), str(copy)],
            cwd=copy, env=env, capture_output=True, text=True, errors="replace", timeout=HIDDEN_CHECK_SECONDS,
        )  # fmt: skip
    except Exception as error:  # the run record is written whatever the check does
        return {"hidden_check": None, "hidden_check_reason": f"not run or not finished: {type(error).__name__}"}
    output = redact((done.stdout + done.stderr)[-2000:], box.secrets)
    return {"hidden_check": {"exit": done.returncode, "output": output}, "hidden_check_reason": None}


def _version(argv, env=None):
    try:
        done = subprocess.run(argv, env=env, capture_output=True, text=True, errors="replace", timeout=30)
    except (OSError, subprocess.SubprocessError):
        return "not read"
    return done.stdout.strip() or "not read"


def run_job(
    job, fault, arm, repeat, live, *, workflow_commit, scenario="clean", runs_dir=RUNS, build_options=None,
    uv_cache=None, seed=False, attempt=1, parallel=1, slot=PROXY_SLOT, alone=False, cap_usd=None,
):  # fmt: skip
    """Run one job in a new job folder and return its run folder `runs/<run_id>/`.

    `fault` is the path of one patch for the workflow copy, or None. `build_options` are keyword arguments
    for `sandbox.build`, so that tests never depend on this machine. Raises `Refused` when the launch is
    refused before any session starts, and only then.
    """
    options = build_options or {}
    environ = options.get("environ", os.environ)
    if not (JOBS / job / "ISSUE.md").is_file():
        raise Refused(f"no job named {job}")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = Path(runs_dir) / f"{job}-{arm}-{repeat}-{stamp}-{secrets.token_hex(2)}"
    lock = Lock(Path(runs_dir) / "locks" / f"{job}-{arm}-{repeat}.lock")
    with contextlib.ExitStack() as at_the_end:
        at_the_end.callback(lock.release)
        held = lock.path.parent / BASELINE_LOCK  # looked for after this cell's own lock is taken
        if held.exists() and not alone:  # `known-good` holds that lock itself
            raise Refused(f"a baseline holds {held}")
        proxy_url, proxy_log = UNUSED_PROXY, None
        with contextlib.ExitStack() as after_the_sessions:
            try:
                if live:  # one proxy for the job; it stops when the last session has exited
                    upstream = resolve_upstream(None, environ, settings_file(environ))
                    if not upstream:
                        raise Refused("no gateway address for the proxy of a live run")
                    proxy_url, proxy_log = proxy.start(slot, upstream=upstream)
                    after_the_sessions.callback(proxy.stop, slot)
                box = sandbox.build(
                    JOBS / job, workflow_commit, fault, proxy_url, live=live, uv_cache=uv_cache, **options
                )
            except (sandbox.SandboxError, proxy.ProxyError, RunnerError) as error:
                # only here: the same kinds of error after the sessions (the clean-up) are not a refusal
                raise Refused(str(error)) from error
            at_the_end.callback(sandbox.remove, box)
            launch = {  # in both files, so that the record of a crashed run keeps them
                "manifest_sha256": freeze.manifest_hash(), "fault": str(fault) if fault else None,
                "live": live, "attempt": attempt, "parallel": parallel, "seeded": bool(seed),  # seeded never counts
            }
            reserve(run_dir, {"run_id": run_dir.name, "started": stamp, "runner": os.getpid(), **launch}, cap_usd)
            steps, facts = run_steps(box, lock, live=live, scenario=scenario, seed=seed)
        if proxy_log and Path(proxy_log).is_file():
            shutil.copy(proxy_log, box.root / "proxy.log")  # `collect` redacts it with the rest
        claude = _version([str(box.bin / "claude"), "--version"], box.env) if live else "not read"
        record = {
            "run_id": run_dir.name,
            "job": job,
            "arm": arm,
            "repeat": repeat,
            "workflow_commit": workflow_commit,
            **launch,
            "versions": {"claude": redact(claude, box.secrets), "uv": _version(["uv", "--version"]), "python": platform.python_version()},
            "uv_cache": str(uv_cache) if uv_cache else "empty",
            # paths and names a session chose go into the steps and the facts, and no other file of a run
            # is kept unredacted
            "steps": _clean(steps, box.secrets),
            **cost(steps),
            "permission_refusals": _sum(steps, "permission_refusals"),
            **_clean(facts, box.secrets),
            **hidden_check(box, job),
            "stale_lock_replaced": lock.replaced,
        }
        # the record first: it must exist even when the collection fails
        write_json_atomic(run_dir / "run.json", record)
        sandbox.collect(box, run_dir)
    return run_dir


def _stop(number, frame):
    for other in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):  # a second one must not cut the clean-up short
        signal.signal(other, signal.SIG_IGN)
    raise SystemExit(128 + number)  # an exception, so that the clean-up of `run_job` runs


@contextlib.contextmanager
def no_job_running():
    """Take the baseline's lock, then look for any other: jobs refuse while it is held."""
    lock = Lock(RUNS / "locks" / BASELINE_LOCK)
    try:
        others = sorted(path for path in lock.path.parent.iterdir() if path != lock.path)
        if others:
            raise Refused(f"a job holds {others[0]}")
        yield
    finally:
        lock.release()


def run_known_good(commit):
    """The six jobs with the stand-in's known-good answer, judged; 0 when all are PASS."""
    results, outcomes = RUNS / "results.jsonl", {}
    with no_job_running():
        for job in sorted(path.parent.name for path in JOBS.glob("*/ISSUE.md")):
            run_dir = run_job(
                job, None, "C2", 1, False, workflow_commit=commit, scenario=f"known-good:{JOBS / job / 'good.patch'}",
                runs_dir=RUNS, alone=True,
            )  # fmt: skip
            judged = subprocess.run([sys.executable, str(SUITE / "judge.py"), str(run_dir), "--results", str(results)], capture_output=True, text=True, check=True)
            outcomes[job] = json.loads(judged.stdout)["outcome"]
            print(job, outcomes[job])
    return 0 if set(outcomes.values()) == {"PASS"} else 1


def run_baseline(commit, args):
    """`baseline.measure` with no job running."""
    with no_job_running():
        try:
            record = baseline.measure(
                commit, args.test_command, args.lint_command, args.replay_command, args.prepare_command,
                names=() if args.clean_only else None,
            )  # fmt: skip
        except baseline.BaselineError as error:
            raise Refused(str(error)) from error
        if args.clean_only:  # the unpatched clone alone, to try it before the freeze: nothing is written
            print(json.dumps(record["clean"]))
            return 0 if record["clean"] == {"test_exit": 0, "lint_exit": 0, "timed_out": []} else 1
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        write_json_atomic(RUNS / f"baseline-{stamp}-{secrets.token_hex(2)}.json", record)
        _baseline_rows(record, stamp)
        print(json.dumps(record, indent=2))


def _baseline_rows(record, stamp):
    """One line of the results file per fault, for the scorer."""
    clean, frozen, custom = record["clean"], freeze.manifest_hash(), tuple(record[f"{key}_command"] for key in ("test", "lint", "replay", "prepare")) != BASELINE_COMMANDS or record["deselected"] != list(baseline.DESELECTED)
    with (RUNS / "results.jsonl").open("a", encoding="utf-8") as results:
        for name, seen in record["faults"].items():
            row = {key: seen[key] for key in ("noticed", "tests_noticed", "lint_noticed", "timed_out")}
            row.update({f"clean_{key}": clean[key] for key in clean}, run_id=f"A-{stamp}-{name}", arm="A", fault=name, freeze=frozen, custom_commands=custom)
            results.write(json.dumps(row, sort_keys=True) + "\n")


def main(argv=None):
    for number in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):  # their default ends the runner with no clean-up at all
        signal.signal(number, _stop)

    def word(text):
        if not re.fullmatch(r"[A-Za-z0-9]+", text):  # it becomes part of a file name
            raise argparse.ArgumentTypeError("letters and digits only")
        return text

    parser = argparse.ArgumentParser(prog="run.py", description="Run one whole issue job with no person present.")
    actions = parser.add_subparsers(dest="action", required=True)
    job = actions.add_parser("job", help="run one job")
    job.add_argument("--job", required=True, type=word, choices=sorted(p.name for p in JOBS.iterdir() if p.is_dir()))
    job.add_argument("--patch", type=Path, action="append", help="one fault patch for the workflow copy")
    job.add_argument("--repeat", type=int, default=1)
    job.add_argument("--arm", type=word, default="B")
    job.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
    job.add_argument("--uv-cache", type=Path, help="a package cache to copy into the job folder")
    job.add_argument("--seed-defect", action="store_true", help="add two criteria that contradict each other to the plan")
    job.add_argument("--live", action="store_true", help="use the real claude and a model; without it, a fake")
    job.add_argument("--cap-usd", type=float, help="with --live: the total money the live runs may count")
    job.add_argument("--slot", type=int, choices=(1, 2), default=PROXY_SLOT, help="the proxy slot")
    job.add_argument("--attempt", type=int, default=1)
    job.add_argument("--parallel", type=int, default=1, help="how many jobs run at once, for the record")
    sets = actions.add_parser("schedule", help="run the cells of one set")
    sets.add_argument("--set", required=True, choices=("proof", "calibration", "scored-1", "scored-2"))
    sets.add_argument("--live", action="store_true", help="real model; a scored set needs it")
    sets.add_argument("--cap-usd", type=float, help="with --live: passed to every job")
    sets.add_argument("--parallel", type=int, choices=(1, 2), default=2)
    sets.add_argument("--workflow-commit", help="a commit or a name of one, resolved once; default: origin/integration")
    good = actions.add_parser("known-good", help="the known right answers of the six jobs, judged; no model")
    good.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
    arm_a = actions.add_parser("baseline", help="would the tests and lint notice each patch of faults/?")
    arm_a.add_argument("--test-command", default=BASELINE_COMMANDS[0])
    arm_a.add_argument("--lint-command", default=BASELINE_COMMANDS[1])
    arm_a.add_argument("--replay-command", default=BASELINE_COMMANDS[2])
    arm_a.add_argument("--prepare-command", default=BASELINE_COMMANDS[3], help="run in every clone before its commands")
    arm_a.add_argument("--clean-only", action="store_true", help="only the unpatched clone; exit 1 unless both pass")
    arm_a.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
    args = parser.parse_args(argv)
    try:
        if getattr(args, "live", False) and not 0 < (args.cap_usd or 0) < float("inf"):  # before any work
            raise Refused("a live start needs --cap-usd, a number above 0: the money this go may spend")
        frozen = freeze.manifest()
        if frozen:
            freeze.verify()  # also for a job started by hand: changed files never make a counting run
        commit = frozen["workflow_commit"] if frozen else None
        if args.workflow_commit or not frozen:
            name = f"{args.workflow_commit or 'origin/integration'}^{{commit}}"  # a name can move, the id cannot
            where = baseline.CHECKOUT if args.action == "baseline" else SUITE
            named = subprocess.run(
                ["git", "rev-parse", "--verify", name], cwd=where, capture_output=True, text=True, check=True
            ).stdout.strip()
            if frozen and named != commit:
                raise Refused(f"the suite is frozen at {commit}; {args.workflow_commit} is another commit")
            commit = named
        if args.action == "schedule":
            return schedule.run(args.set, args.live, args.parallel, RUNS, Lock, commit=commit, cap=args.cap_usd)
        if args.action == "baseline":
            return run_baseline(commit, args) or 0
        if args.action == "known-good":
            return run_known_good(commit)
        # two are passed on as two, so that the build refuses them instead of one replacing the other
        patch = args.patch[0] if len(args.patch or []) == 1 else args.patch
        run_dir = run_job(
            args.job, patch, args.arm, args.repeat, args.live,
            workflow_commit=commit, runs_dir=RUNS, uv_cache=args.uv_cache, seed=args.seed_defect,
            slot=args.slot, attempt=args.attempt, parallel=args.parallel, cap_usd=args.cap_usd,
        )  # fmt: skip
    except (Refused, freeze.Refused, subprocess.CalledProcessError) as refused:  # a `git` call that fails comes before any session
        print(f"refused: {refused}", file=sys.stderr)
        return 4 if isinstance(refused, CapReached) else 2
    print(run_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
