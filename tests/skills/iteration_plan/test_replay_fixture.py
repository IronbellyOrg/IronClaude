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
import types
from datetime import datetime, timezone
from pathlib import Path

import iterplan  # noqa: E402
from click.testing import CliRunner
from lib import brief, closeout, gh, journal, state, tables, workers  # noqa: E402

from superclaude.cli.review import ledger_cmd, merge_cmd
from tests.skills.test_iteration_plan_return_contract import check_block

from . import replay_data as data
from .conftest import FakeGh
from .snapworld import World as SnapWorld
from .snapworld import install_home
from .test_apply import Hub, history, interrupt
from .test_intake import World as IntakeWorld
from .test_intake import team
from .test_ongoing_live import TRIGGER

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
        for node in self.snap.board:  # the item ids of a real Project hold no slash
            node["id"] = node["id"].replace("/", "-")
        self.hub = None  # the fake of the Project, label, assignee and Approved writes: attached when the run reaches wave 11

    def attach_hub(self):
        """The writes of wave 11 answer like GitHub does (the same fake as the apply tests), over this team's Project ids."""
        self.hub = Hub(self.snap)
        self.hub.project_id = "PVT_1"
        self.hub.iteration_ids = {"it3": "Iteration 3", "it4": "Iteration 4"}
        self.hub.field_options = {
            "F-status": (
                "Status",
                {
                    f"s-{w}": w
                    for w in ("Backlog", "Research", "Spec", "Plan", "Debug", "Ready")
                },
            ),
            "F-pipe": (
                "Pipeline",
                {f"p-{w}": w for w in ("None", "Worktree", "Full", "Full Submit")},
            ),
        }
        return self.hub

    def write_calls_of_wave_11(self):
        """Every call that writes to GitHub: the Project items, the labels, the assignees and the Approved values."""
        return FakeGh.write_calls(types.SimpleNamespace(calls=self.calls))

    def run(self, args):
        self.calls.append(list(args))
        if (
            args[:2] == ["api", "user"] and "--jq" in args
        ):  # the account the writer is logged in as
            return gh.Result(0, "ceri-sample\n", "")
        if self.hub is not None:
            done = self.hub.handle(args)
            if done is not None:
                return done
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
            if any(f in c for f in ("-X", "--method", "--input", "-f", "-F"))
            and "graphql" not in c
            or "mutation" in " ".join(c).lower()
        ]


class Replay:
    """The session of the replay: the driver verbs, the guard, the workers' answers and the engine."""

    def __init__(self, tmp_path, monkeypatch, capsys):
        self.tmp, self.capsys, self.monkeypatch = tmp_path, capsys, monkeypatch
        # the invented board starts Iteration 4 on 14 December 2026: the day the driver reads as `today` is fixed, so the run does not age with the calendar
        self.clock = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
        monkeypatch.setattr(state, "utc_now", lambda: self.clock)
        self.world = ReplayWorld()
        monkeypatch.setattr(gh, "default_transport", lambda: self.world)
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


def walk_to_the_brief(rp):
    """Waves 0 to 10 in working order, up to the approval brief (exit 5: the approver has to answer); returns the brief's output."""
    d = data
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
    # the first live read made the projection `live/plan-facts.tsv`, an input of waves 5 to 7: `status` says to run those verbs again, and the plan comes out the same
    plan_code = state.plan_code(rp.run)
    for verb in (("select",), ("assign",), ("build", "map"), ("check", "map")):
        rp.drive(*verb)
    assert state.plan_code(rp.run) == plan_code and state.stale_waves(rp.run) == []
    code_line, out = rp.drive("brief", "--root", str(rp.root), code=5)
    return out


def test_the_replay_reaches_the_approval_brief_offline(tmp_path, monkeypatch, capsys):
    rp = Replay(tmp_path, monkeypatch, capsys)
    out = walk_to_the_brief(rp)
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
        f"wave {w} not built in this version" in record for w in (8, 12)
    )
    logs = sorted(run.p("guard").glob("*.log"))
    assert len(logs) >= 14 and all(
        "agent=A" in ln
        for f in logs
        for ln in f.read_text(encoding="utf-8").splitlines()
    )
    assert tmp_path in run.path.parents and tmp_path in rp.home.parents


# ================================================================ waves 10 and 11: the approval, the writes, the ready check and the final block
APPROVAL_AT = "2026-12-12T06:30:00Z"  # after the first live read (06:00), before the second (07:00)
TWO_NOT_BUILT = [
    f"wave {n} is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run."
    for n in (8, 12)
]


def approve_the_plan(rp, at=APPROVAL_AT):
    """The approver answers with the exact line of the brief (the person the team file names as approver, who is also the writer)."""
    approver = next(p["id"] for p in data.SHAPE["people"] if p["role"] == "approver")
    rp.drive(
        "ruling",
        "approve",
        "--message",
        brief.approval_line(rp.run),
        "--at",
        at,
        "--by",
        approver,
        "--channel",
        "chat",
    )


def read_again(rp):
    """The passing order after an approval: a later live read, then `plan-writes`, which leaves the plan byte for byte as the approver saw it."""
    plan = rp.run.p("apply-plan.tsv")
    before, code = plan.read_bytes(), state.plan_code(rp.run)
    rp.clock = datetime(2026, 12, 12, 7, 0, tzinfo=timezone.utc)
    rp.drive("live")
    rp.drive("plan-writes")
    assert plan.read_bytes() == before and state.plan_code(rp.run) == code


def ready_to_apply(tmp_path, monkeypatch, capsys):
    """The replay at the foot of wave 11: approved, read again, and the fake of the GitHub writes attached."""
    rp = Replay(tmp_path, monkeypatch, capsys)
    walk_to_the_brief(rp)
    approve_the_plan(rp)
    read_again(rp)
    rp.world.attach_hub()
    return rp


def tally(rp):
    """The write calls the fake saw, by what they write."""
    out = {"label": 0, "approved": 0, "pipeline": 0, "status": 0, "other": 0}
    for c in rp.world.write_calls_of_wave_11():
        if c[0] == "api" and c[3].endswith("/labels"):
            out["label"] += 1
        elif c[0] == "api" and c[3].endswith("/issue-field-values"):
            out["approved"] += 1
        elif c[:2] == ["project", "item-edit"] and "F-pipe" in c:
            out["pipeline"] += 1
        elif c[:2] == ["project", "item-edit"] and "F-status" in c:
            out["status"] += 1
        else:
            out["other"] += 1
    return out


def states_by_kind(rp, key=None):
    """kind -> {last journal state: how many rows}, for the whole journal or one story."""
    last = journal.last_states(rp.run)
    plan = tables.read(rp.run.p("apply-plan.tsv"))
    out = {}
    for r in plan:
        if key is None or r["story key"] == key:
            st = last.get(r["action id"])
            out.setdefault(r["kind"], {}).setdefault(st, 0)
            out[r["kind"]][st] += 1
    return out


def owners(rp):
    plan = json.loads(rp.run.p("plan", "map.json").read_text(encoding="utf-8"))
    return {k: s["owner"] for k, s in plan["stories"].items()}


def a_watcher_story(rp):
    """A story that gets an `approved` row (the writer's own stories get none), by key."""
    rows = tables.read(rp.run.p("apply-plan.tsv"))
    return sorted(
        {r["story key"] for r in rows if r["kind"] == "approved"},
        key=lambda k: int(k.split("-")[1]),
    )[0]


def the_final_block(rp):
    _, out = rp.drive("status", "--final")
    return check_block(out[out.index("```yaml") :])


def test_the_replay_approves_writes_checks_the_watcher_and_ends_partial_with_the_two_unbuilt_waves(
    tmp_path, monkeypatch, capsys
):
    rp = Replay(tmp_path, monkeypatch, capsys)
    walk_to_the_brief(rp)
    run = rp.run
    approve_the_plan(rp)
    read_again(rp)
    rp.world.attach_hub()
    writer_stories = sorted(k for k, o in owners(rp).items() if o == "ceri")
    assert len(writer_stories) == 60 and len(owners(rp)) == 129
    # the dry run reads and writes nothing
    line, _ = rp.drive("apply")
    assert (
        "mode=dry-run" in line and "write=456" in line and "already_correct=387" in line
    )
    assert run.p("apply-dry.md").is_file() and not run.p("apply-journal.tsv").exists()
    assert rp.world.write_calls_of_wave_11() == []
    # the approved run: every row journaled, read back, and the counts add up
    line, _ = rp.drive("apply", "--approved", "A1")
    assert "written=456 unchanged=387 closed=0 restricted=0 mismatches=0" in line, line
    assert tally(rp) == {
        "label": 129,
        "approved": 69,
        "pipeline": 129,
        "status": 129,
        "other": 0,
    }
    assert states_by_kind(rp) == {
        "board-add": {"already-correct": 129},
        "iteration": {"already-correct": 129},
        "assignee-add": {"already-correct": 129},
        "trigger-label": {"verified": 129},
        "pipeline": {"verified": 129},
        "status": {"verified": 129},
        "approved": {"verified": 69},
    }
    assert not journal.open_intents(run)
    # the writer's own stories get every piece but `approved`
    assert {k for k in writer_stories if "approved" in states_by_kind(rp, k)} == set()
    # the ready check: the 69 approved stories pass, the writer's 60 are left to a person
    line, _ = rp.drive("ready-check")
    assert "checked=69 skipped=0 left_to_a_person=60" in line, line
    text = run.p("ready-check.md").read_text(encoding="utf-8")
    assert re.findall(r"^## .*$", text, re.M) == [
        "## Would be skipped by the watcher",
        "## Start left to a person",
    ]
    left = text.split("## Start left to a person")[1]
    assert sorted(re.findall(r"WEB-\d+", left), key=lambda k: int(k[4:])) == sorted(
        writer_stories, key=lambda k: int(k[4:])
    )
    assert not re.findall(r"WEB-\d+", text.split("## Start left to a person")[0])
    # the final block
    assert state.ENDS[11](run)
    body = the_final_block(rp)
    assert body["outcome"] == "partial" and body["wave"] == 13
    assert body["escalations"] == TWO_NOT_BUILT
    assert (
        body["board"]
        == closeout.board_counts(run)
        == {
            "written": 456,
            "unchanged": 387,
            "closed": 0,
            "restricted": 0,
            "mismatches": 0,
        }
    )
    assert not re.findall(
        r"WEB-\d+", json.dumps(body)
    )  # the writer's stories are in ready-check.md, not in the block
    assert run.p("result.md").is_file()


def test_apply_right_after_the_approval_with_no_second_live_read_is_refused_as_stale(
    tmp_path, monkeypatch, capsys
):
    rp = Replay(tmp_path, monkeypatch, capsys)
    walk_to_the_brief(rp)
    approve_the_plan(rp)
    rp.world.attach_hub()
    line, _ = rp.drive("apply", "--approved", "A1", code=4)
    assert "E-ITER-LIVE-STALE" in line, line
    assert (
        not rp.run.p("apply-journal.tsv").exists()
        and rp.world.write_calls_of_wave_11() == []
    )
    read_again(rp)  # the passing order
    rp.drive("apply", "--approved", "A1")
    assert tally(rp)["approved"] == 69


# ---------------------------------------------------------------- the five negative cases of the design, on the same world
def test_a_timeout_after_a_successful_add_is_read_again_and_verified_with_no_second_write(
    tmp_path, monkeypatch, capsys
):
    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
    rp.world.hub.mode["trigger-label"] = (
        "timeout"  # every label is added, then the call times out
    )
    line, _ = rp.drive("apply", "--approved", "A1")
    assert "mismatches=0" in line
    assert states_by_kind(rp)["trigger-label"] == {"verified": 129}
    assert states_by_kind(rp)["approved"] == {"verified": 69}
    assert tally(rp) == {
        "label": 129,
        "approved": 69,
        "pipeline": 129,
        "status": 129,
        "other": 0,
    }  # no add was repeated


def test_a_third_observed_value_is_drift_and_nothing_is_written_over_it(
    tmp_path, monkeypatch, capsys
):
    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
    rp.world.hub.mode["pipeline"] = (
        "third"  # the write lands, and the read-back shows another option
    )
    line, _ = rp.drive("apply", "--approved", "A1", code=1)
    assert "E-ITER-WRITE-FAILED" in line, line
    got = states_by_kind(rp)
    assert got["pipeline"] == {"drift": 129}
    assert got["trigger-label"] == {"verified": 129}
    assert got["status"] == {
        "failed": 129
    }  # a Status row requires the Pipeline row before it
    assert got["approved"] == {"failed": 69}  # and so does `approved`
    assert tally(rp) == {
        "label": 129,
        "approved": 0,
        "pipeline": 129,
        "status": 0,
        "other": 0,
    }


def test_a_closed_issue_is_skipped_closed_on_every_row_and_the_run_exits_0_with_an_escalation(
    tmp_path, monkeypatch, capsys
):
    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
    key = a_watcher_story(rp)
    number = int(key.split("-")[1])
    next(i for i in rp.world.snap.issues["sample-org/web"] if i["number"] == number)[
        "state"
    ] = "closed"
    line, _ = rp.drive("apply", "--approved", "A1")
    assert "closed=7" in line and "mismatches=0" in line, line
    assert set(states_by_kind(rp, key)) == {
        "board-add",
        "iteration",
        "assignee-add",
        "trigger-label",
        "pipeline",
        "status",
        "approved",
    }
    assert {st for by in states_by_kind(rp, key).values() for st in by} == {
        "skipped-closed"
    }
    assert tally(rp) == {
        "label": 128,
        "approved": 68,
        "pipeline": 128,
        "status": 128,
        "other": 0,
    }
    rp.drive("ready-check")
    body = the_final_block(rp)
    assert (
        body["board"]["closed"] == 7
        and body["board"]["mismatches"] == 0
        and body["outcome"] == "partial"
    )
    assert any(
        e.startswith("board counts:") and "closed 7" in e for e in body["escalations"]
    ), body["escalations"]
    log = rp.run.p("apply-log.md").read_text(encoding="utf-8")
    assert f"{key} is not counted: it has a skipped-closed row" in log


def test_a_read_only_repository_makes_the_label_rows_and_their_dependents_restricted_and_the_run_exits_0(
    tmp_path, monkeypatch, capsys
):
    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
    rp.world.hub.mode["trigger-label"] = (
        "refused"  # the writer has no write access to label issues
    )
    line, _ = rp.drive("apply", "--approved", "A1")
    assert "restricted=198" in line and "mismatches=0" in line, line
    got = states_by_kind(rp)
    assert got["trigger-label"] == {"restricted": 129}
    assert got["approved"] == {"restricted": 69}  # each requires its label row
    assert got["pipeline"] == {"verified": 129} and got["status"] == {"verified": 129}
    assert tally(rp) == {
        "label": 129,
        "approved": 0,
        "pipeline": 129,
        "status": 129,
        "other": 0,
    }
    text = rp.run.p("restricted-writes.md").read_text(encoding="utf-8")
    key = a_watcher_story(rp)
    assert key in text and "trigger-label" in text and "approved" in text
    body = the_final_block(rp) if False else None
    _, out = rp.drive("status")
    body = check_block(out[out.index("```yaml") :])
    assert body["board"]["restricted"] == 198 and any(
        "restricted" in e for e in body["escalations"]
    )


def test_an_interrupted_journal_is_resumed_without_a_second_write_of_what_reached_github(
    tmp_path, monkeypatch, capsys
):
    rp = ready_to_apply(tmp_path, monkeypatch, capsys)
    key = a_watcher_story(rp)
    number = int(key.split("-")[1])
    aid = interrupt(
        rp.run, key, "trigger-label"
    )  # the run stopped after the intent row of this label ...
    issue = next(
        i for i in rp.world.snap.issues["sample-org/web"] if i["number"] == number
    )
    issue["labels"].append(
        {"name": TRIGGER}
    )  # ... and the label had reached GitHub before it stopped
    rp.world.snap.events.setdefault(("sample-org/web", number), []).append(
        {"event": "labeled", "label": {"name": TRIGGER}, "created_at": Hub.LABELED_AT}
    )
    line, _ = rp.drive("apply", "--approved", "A1")
    assert "mismatches=0" in line
    assert history(rp.run, aid) == ["intent", "verified"]
    assert tally(rp) == {
        "label": 128,
        "approved": 69,
        "pipeline": 129,
        "status": 129,
        "other": 0,
    }
    assert not journal.open_intents(rp.run)
