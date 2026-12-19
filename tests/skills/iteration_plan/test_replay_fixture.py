"""The replay: the driver, offline, from `intake` to `approval-brief.md` and `status --final`, on an invented team and iteration shaped like the published Iteration 4
(129 stories in 19 themes, 5 features, 3 people, 12 tasks).

The test plays the session. A fake `gh` answers every read and records every call. The worker jobs are played by this file: the job's answer (`replay_data.py`) is
written into the run's own stub, which keeps its text outside the fill markers, so the checker verb of the wave passes for real. The one plan review is played the same way.
Everything lives in temporary folders.
"""

import json
import re
import types
from datetime import datetime, timezone

import iterplan  # noqa: E402
from lib import apply as applymod  # noqa: E402
from lib import brief, gh, state, tables  # noqa: E402

from tests.skills.test_iteration_plan_return_contract import check_block

from . import replay_data as data
from .conftest import FakeGh
from .snapworld import World as SnapWorld
from .test_apply import Hub
from .test_intake import World as IntakeWorld
from .test_intake import team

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
        self.team = team(tmp_path, data.team_edit)
        self.run = None

    # ---- the driver
    def drive(self, *argv, code=0):
        argv = list(argv)
        if self.run is not None and argv[0] not in ("intake",):
            argv += ["--run", str(self.run.path)]
        got = iterplan.main([*argv])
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

    # ---- the workers
    def play_workers(self, stubs, fill):
        """The job of each stub: its answer is written into the stub (the checker verb of the wave then checks it once)."""
        assert stubs, "no stub to fill"
        for rel in stubs:
            stub = self.run.p(rel)
            stub.write_text(fill(stub.read_text(encoding="utf-8")), encoding="utf-8")

    def stubs(self, pattern):
        return sorted(
            p.relative_to(self.run.path).as_posix() for p in self.run.path.glob(pattern)
        )

    # ---- the one review of the plan
    def review_plan(self, fill):
        """`live` and `plan-writes` (the reviewed text holds the write plan), `prepare qa`, the reviewer's report, `check qa`."""
        self.drive("live")
        self.drive("plan-writes")
        self.drive("prepare", "qa", "--target", "plan")
        self.play_workers(["qa/plan-r1.md"], fill)
        line, _ = self.drive("check", "qa", "--target", "plan")
        return line


def walk_to_the_brief(rp):
    """Waves 0 to 10 in working order, up to the approval brief (exit 5: the approver has to answer); returns the brief's output."""
    d = data
    assert " intake ok " in rp.intake()
    # wave 1
    for verb in ("pull", "carryover", "ongoing"):
        rp.drive(verb)
    # wave 2: the cards
    line, _ = rp.drive("prepare")
    assert "issues=129" in line and "batches=10" in line
    rp.play_workers(rp.stubs("cards/batch-*.md"), d.fill_cards)
    rp.drive("check", "cards")
    # wave 3: the themes
    rp.drive("prepare", "merge")
    rp.play_workers(["plan/buckets.md"], d.fill_buckets)
    rp.drive("check", "buckets")
    # wave 4: the cross-issue analysis
    line, _ = rp.drive("pairs")
    assert "pairs=1" in line
    rp.play_workers(rp.stubs("plan/links/links-*.md"), d.fill_links)
    rp.drive("check", "links")
    rp.drive("apply", "links", "--dry-run")
    rp.drive("apply", "links")
    # waves 5 to 7
    rp.drive("select")
    rp.drive("assign")
    rp.drive("build", "map")
    rp.drive("check", "map")
    # wave 8: the owner, feature and story files
    line, _ = rp.drive("build", "handoffs")
    assert "owners=3" in line and "features=5" in line and "stories=129" in line
    rp.drive("check", "handoffs")
    assert state.ended(rp.run, 8)
    # waves 9 and 10: the one review of the plan, then the brief
    assert "verdict=PASS" in rp.review_plan(d.fill_review)
    assert state.ended(rp.run, 9)
    code_line, out = rp.drive("brief", code=5)
    return out


def test_the_replay_reaches_the_approval_brief_offline(tmp_path, monkeypatch, capsys):
    rp = Replay(tmp_path, monkeypatch, capsys)
    out = walk_to_the_brief(rp)
    assert rp.run.p("approval-brief.md").is_file() and "DECISION NEEDED:" in out
    _, final = rp.drive("status", "--final")
    run = rp.run
    assert (
        state.ended(run, 13)
        and "iteration_plan_return:" in final
        and final.rstrip().endswith("```")
    )
    # what the replay derived: the totals of the recorded Iteration 4 shape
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
    # the review report passed, and the write plan is planned only
    assert (
        run.p("qa", "plan-r1.md")
        .read_text(encoding="utf-8")
        .startswith("Status: complete")
    )
    rows = tables.read(run.p("apply-plan.tsv"))
    assert rows and not run.p("apply-log.tsv").exists() and rp.world.write_calls() == []
    # the record
    assert (
        run.p("record.md").read_text(encoding="utf-8").splitlines()[0]
        == "Status: complete"
    )
    assert tmp_path in run.path.parents


# ---------------------------------------------------------------- waves 10 and 11: the approval, the writes and the final block
APPROVAL_AT = "2026-12-12T06:30:00Z"  # after the first live read (06:00), before the second (07:00)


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
    """kind -> {last outcome in apply-log.tsv: how many rows}, for the whole log or one story."""
    last = applymod.outcomes(rp.run)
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


def the_final_block(rp):
    _, out = rp.drive("status", "--final")
    return check_block(out[out.index("```yaml") :])


def test_the_replay_approves_writes_and_closes_the_run(tmp_path, monkeypatch, capsys):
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
    assert run.p("apply-dry.md").is_file() and not run.p("apply-log.tsv").exists()
    assert rp.world.write_calls_of_wave_11() == []
    # the approved run: every row logged, read back, and the counts add up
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
        "trigger-label": {"written": 129},
        "pipeline": {"written": 129},
        "status": {"written": 129},
        "approved": {"written": 69},
    }
    # a repeat run skips every row already written or already correct: no write, no new log line
    log_before = run.p("apply-log.tsv").read_bytes()
    rp.drive("apply", "--approved", "A1")
    assert run.p("apply-log.tsv").read_bytes() == log_before
    assert tally(rp)["label"] == 129
    # the writer's own stories get every piece but `approved`
    assert {k for k in writer_stories if "approved" in states_by_kind(rp, k)} == set()
    # the final block
    assert state.ended(run, 11)
    body = the_final_block(rp)
    assert body["outcome"] == "complete" and body["wave"] == 13
    assert body["escalations"] == []
    assert body["next"].startswith("/sc:iteration-clickup --plan-run ")
    assert (
        body["board"]
        == applymod.board_counts(run)
        == {
            "written": 456,
            "unchanged": 387,
            "closed": 0,
            "restricted": 0,
            "mismatches": 0,
        }
    )
    assert not re.findall(r"WEB-\d+", json.dumps(body))
    assert run.p("result.md").is_file()
