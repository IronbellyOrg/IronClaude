"""The replay: the driver, offline, from `intake` to `approval-brief.md` and `status --final`, on an invented team and iteration shaped like the published Iteration 4
(design section 7.3: 129 stories in 19 themes, 5 features, 3 people, 12 tasks).

The test plays the session. A fake `gh` answers every read and records every call. The four worker jobs are played by this file: the shipped guard script runs
on a payload for each worker read and edit (so each `guard/<worker id>.log` line is real), then the job's answer (`replay_data.py`) is written into the run's own
stub, which keeps its text outside the fill markers, so the end-of-wave check passes for real. The review rounds run the real `superclaude review` engine. Everything
lives in temporary folders (the run folder, the home that holds the installed guard and agent file, the checkout folder).
"""

import json
import os
import re
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

import iterplan  # noqa: E402
from click.testing import CliRunner
from lib import gh, state, tables, workers  # noqa: E402

from superclaude.cli.review import ledger_cmd, merge_cmd

from . import replay_data as data
from .conftest import names_method
from .snapworld import World as SnapWorld
from .snapworld import install_home
from .test_intake import World as IntakeWorld
from .test_intake import team

GUARD = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "hooks"
    / "scripts"
    / "iterplan-worker-guard.sh"
)
BASH = shutil.which("bash") or "/bin/bash"
SNAP_PATHS = re.compile(
    r"^repos/[^/]+/[^/?]+/(?:(?:issues|pulls|branches)\?|issues/\d+/(?:comments\?|dependencies/blocked_by(?:\?per_page=100)?$|events\?)|(?:issues|pulls)/\d+$|"
    r"collaborators/[^/]+/permission$)"
)


class ReplayWorld:
    """One fake GitHub for the whole run: the intake reads (project, repositories, labels, approvers) and the snapshot reads (issues, board, comments), and a record of every call."""

    def __init__(self):
        self.calls = []
        self.intake = IntakeWorld()
        self.intake.answers["user"] = gh.Result(
            0, json.dumps({"login": "ceri-sample", "id": 4242, "type": "User"})
        )
        self.snap = SnapWorld()
        self.snap.issues["sample-org/web"] = data.issue_payloads()
        self.snap.board = data.board_items()

    def run(self, args):
        self.calls.append(list(args))
        text = " ".join(args)
        if "graphql" in args:
            return self.intake.run(args) if "fields(" in text else self.snap.run(args)
        path = (
            next((a for a in args[1:] if not a.startswith("-")), "")
            if args[0] == "api"
            else ""
        )
        return self.snap.run(args) if SNAP_PATHS.match(path) else self.intake.run(args)

    def write_calls(self):
        return [
            c
            for c in self.calls
            if (names_method(c) or any(f in c for f in ("-f", "-F")))
            and "graphql" not in c
            or "mutation" in " ".join(c).lower()
        ]


class Replay:
    """The session of the replay: the driver verbs, the guard, the workers' answers and the engine."""

    def __init__(self, tmp_path, monkeypatch, capsys):
        self.tmp, self.capsys, self.monkeypatch = tmp_path, capsys, monkeypatch
        self.world = ReplayWorld()
        monkeypatch.setattr(gh, "default_transport", lambda: self.world)
        # The fake board starts "Iteration 4" on 2026-12-14: the driver's clock is fixed inside Iteration 3 so the replay does not depend on the day it runs.
        frozen = datetime(2026, 12, 12, 12, 0, tzinfo=timezone.utc)
        monkeypatch.setattr(state, "utc_now", lambda: frozen)
        real = gh.Gh
        monkeypatch.setattr(
            iterplan.ghmod, "Gh", lambda cfg: real(cfg, sleep=lambda s: None)
        )
        self.home, self.root = install_home(tmp_path, monkeypatch)
        self.team = team(tmp_path, data.team_edit)
        self.run = None
        self.agents = 0

    # ---- the driver
    def drive(self, *argv, code=0):
        argv = list(argv)
        if self.run is not None and argv[0] not in ("intake",):
            argv += ["--run", str(self.run.path)]
        got = iterplan.main([*argv, "--session", "s1"])
        out = self.capsys.readouterr().out
        lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
        assert len(lines) == 1, out
        assert got == code, (
            f"{' '.join(argv)} exited {got}, wanted {code}: {out[-1500:]}"
        )
        return lines[0], out

    def intake(self):
        line, _ = self.drive("intake", "--config", str(self.team))
        self.run = state.open_run(sorted((self.tmp / "runs").iterdir())[0])
        return line

    # ---- the guard and the workers
    def pointer(self, worker_id):
        return json.loads(
            (workers.pointer_dir() / f"{self.run.id}-{worker_id}.json").read_text(
                encoding="utf-8"
            )
        )

    def guard(self, agent, tool, tool_input):
        payload = {
            "hook_event_name": "PreToolUse",
            "tool_name": tool,
            "tool_input": tool_input,
            "cwd": str(self.tmp),
            "agent_id": agent,
        }
        env = {**os.environ, "HOME": str(self.home)}
        res = subprocess.run(
            [BASH, str(GUARD)],
            input=json.dumps(payload).encode(),
            capture_output=True,
            env=env,
            timeout=30,
        )
        assert res.returncode == 0, res.stderr.decode()

    def play_workers(self, wave, fill):
        """Every started worker of the wave: the guard sees its prompt read (which binds it), its reads and its edit; the answer is written into its stub; then the
        wave-end check runs and the stubs are left quiet."""
        started = [
            r
            for r in workers._workers(self.run)
            if r["wave"] == str(wave) and r["state"] == "started"
        ]
        assert started, f"no worker is started in wave {wave}"
        for wid in sorted({r["worker_id"] for r in started}):
            ptr = self.pointer(wid)
            self.agents += 1
            agent = f"A{self.agents}"
            self.guard(agent, "Read", {"file_path": str(self.run.p(ptr["prompt"]))})
            for rel in ptr["inputs"][:3]:
                self.guard(agent, "Read", {"file_path": str(self.run.p(rel))})
            for rel in ptr["stubs"]:
                self.guard(agent, "Read", {"file_path": str(self.run.p(rel))})
                stub = self.run.p(rel)
                filled = fill(stub.read_text(encoding="utf-8"))
                self.guard(
                    agent,
                    "Edit",
                    {
                        "file_path": str(stub),
                        "old_string": "{{RF_PLACEHOLDER",
                        "new_string": "filled",
                    },
                )
                stub.write_text(filled, encoding="utf-8")
        self.drive(
            "worker", "--wave", str(wave), "--end-check", "--root", str(self.root)
        )
        for r in started:
            old = time.time() - 600
            os.utime(self.run.p(r["stub"]), (old, old))

    # ---- the review engine, run from the run folder with run-relative paths
    def engine(self, command, *args):
        self.monkeypatch.chdir(self.run.path)
        res = CliRunner().invoke(command, list(args))
        assert res.exit_code == 0, res.output
        return res.output

    def review_round(self, target, fill):
        """`prepare qa`, the reviewer's answer, `check qa`, then merge and verdict with the engine; returns the verdict text."""
        if target == "plan":
            self.drive(
                "live"
            )  # a plan round needs a live read and a write plan that are current
            self.drive("plan-writes")
        line, _ = self.drive(
            "prepare", "qa", "--target", target, "--root", str(self.root)
        )
        ledger, n = (
            re.search(r"ledger=(\S+)", line).group(1),
            int(re.search(r"round=(\d+)", line).group(1)),
        )
        self.play_workers(4 if target == "links" else 9, fill)
        self.drive("check", "qa", "--target", target)
        self.engine(
            merge_cmd.command,
            "--ledger",
            ledger,
            "--doc",
            f"qa/candidate-{target}-r{n}.md",
            "--round",
            str(n),
            "--report",
            f"qa=qa/{target}-r{n}.md",
            "--out",
            f"qa/{target}-r{n}-merged.md",
        )
        return json.loads(
            self.engine(ledger_cmd.command, "verdict", "--ledger", ledger)
        ), ledger


def test_the_replay_reaches_the_approval_brief_offline(tmp_path, monkeypatch, capsys):
    from . import replay_data as d

    rp = Replay(tmp_path, monkeypatch, capsys)
    assert " intake ok " in rp.intake()
    # wave 1
    for verb in ("pull", "carryover", "ongoing"):
        rp.drive(verb)
    # wave 2: the cards
    line, _ = rp.drive("prepare", "--root", str(rp.root))
    assert "issues=129" in line and "batches=10" in line
    rp.play_workers(2, d.fill_cards)
    rp.drive("check", "cards")
    # wave 3: the themes
    rp.drive("prepare", "merge", "--root", str(rp.root))
    rp.play_workers(3, d.fill_buckets)
    rp.drive("check", "buckets")
    # wave 4: the cross-issue analysis
    line, _ = rp.drive("pairs", "--root", str(rp.root))
    assert "pairs=1" in line
    rp.play_workers(4, d.fill_links)
    rp.drive("check", "links")
    rp.drive("apply", "links", "--dry-run")
    rp.drive("apply", "links")
    verdict, _ = rp.review_round("links", d.fill_review)
    assert verdict["verdict"] == "PASS"
    # waves 5 to 7
    rp.drive("select")
    rp.drive("assign")
    rp.drive("build", "map")
    rp.drive("check", "map")
    # waves 9 and 10
    verdict, ledger = rp.review_round("plan", d.fill_review)
    assert verdict["verdict"] == "PASS"
    code_line, out = rp.drive("brief", "--root", str(rp.root), code=5)
    assert rp.run.p("approval-brief.md").is_file() and "DECISION NEEDED:" in out
    _, final = rp.drive("status", "--final")
    run = rp.run
    assert (
        state.ENDS[13](run)
        and "iteration_plan_return:" in final
        and final.rstrip().endswith("```")
    )
    # what the replay derived: the totals of design section 7.3
    plan = json.loads(run.p("plan", "map.json").read_text(encoding="utf-8"))
    assert (
        len(plan["stories"]) == 129
        and len(plan["themes"]) == 19
        and len({s["feature"] for s in plan["stories"].values()}) == 5
        and len(plan["tasks"]) == 12
    )
    assert {
        p: sum(1 for s in plan["stories"].values() if s["owner"] == p)
        for p in ("rhea", "ceri", "wren")
    } == {"rhea": 45, "ceri": 60, "wren": 24}
    assert {
        p: sum(1 for t in plan["tasks"] if t["person"] == p)
        for p in ("rhea", "ceri", "wren")
    } == {"rhea": 4, "ceri": 5, "wren": 3}
    assert sorted(t["id"] for t in plan["tasks"]) == sorted(
        {f"{s['feature']}-{s['owner']}" for s in plan["stories"].values()}
    )
    # both ledgers hold PASS with no deferred row, and the write plan is planned only
    for target in ("links", "plan"):
        ledger_file = json.loads(
            run.p(state.load_state(run)["qa"][target]["ledger"]).read_text(
                encoding="utf-8"
            )
        )
        assert ledger_file["rounds"][-1]["verdict"] == "PASS" and not [
            r for r in ledger_file["rows"] if r["status"] == "deferred"
        ]
    rows = tables.read(run.p("apply-plan.tsv"))
    assert (
        rows
        and not run.p("apply-journal.tsv").exists()
        and rp.world.write_calls() == []
    )
    # the record, the guard logs and the folders
    record = run.p("record.md").read_text(encoding="utf-8").splitlines()
    assert record[0] == "Status: complete" and all(
        f"wave {w} not built in this version" in record for w in (8, 11, 12)
    )
    logs = sorted(run.p("guard").glob("*.log"))
    assert len(logs) >= 14 and all(
        "agent=A" in ln
        for f in logs
        for ln in f.read_text(encoding="utf-8").splitlines()
    )
    assert tmp_path in run.path.parents and tmp_path in rp.home.parents
