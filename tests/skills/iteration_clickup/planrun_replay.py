"""Replay the planning skill's first increment offline, in one child process, up to its approval brief and the plan approval.

Not a test module and not imported by one: ``planrun.build_real_i1_run`` starts it with
``python planrun_replay.py <dest> <repo root>``. It runs in its own process because the planning skill's
package ``lib`` has the same name as this skill's, so the two must never share ``sys.modules``.

It plays the same session as ``tests/skills/iteration_plan/test_replay_fixture.py`` (it imports that file's
``Replay`` class and the data of ``replay_data.py``, and edits no planning file) with two differences:
the planning clock is fixed to the date the planning test data was written for (the replay's iteration
starts on a day that has passed, so intake would refuse it against the real clock), and the run stops at the
brief, where the approver's exact line is recorded with the planning skill's own verb ``ruling approve``, and then
goes on through the board write of wave 11 and the final status, as the planning skill's own replay test does.

Prints one JSON line: the run folder, the approver's id, the approval line and the clock used.
"""

import io
import json
import sys
import types
from datetime import datetime, timezone
from pathlib import Path

NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
APPROVED_AT = "2026-12-12T06:30:00Z"


class Capture:
    """The part of pytest's ``capsys`` that the planning ``Replay`` uses."""

    def __init__(self):
        self.buf = io.StringIO()
        sys.stdout = self.buf

    def readouterr(self):
        out = self.buf.getvalue()
        self.buf.seek(0)
        self.buf.truncate()
        return types.SimpleNamespace(out=out, err="")


def main(dest: Path, repo: Path) -> dict:
    skill = repo / "src/superclaude/skills/sc-iteration-plan-protocol"
    sys.path[:0] = [str(skill / "scripts"), str(repo)]
    from _pytest.monkeypatch import MonkeyPatch
    from lib import gh, state

    from tests.skills.iteration_plan import replay_data as d
    from tests.skills.iteration_plan.test_replay_fixture import Replay

    mp = MonkeyPatch()
    mp.setattr(state, "utc_now", lambda: NOW)
    mp.setattr(
        gh.SubprocessTransport,
        "run",
        lambda self, args: (_ for _ in ()).throw(AssertionError("real gh reached")),
    )
    cap = Capture()
    rp = Replay(dest, mp, cap)
    assert " intake ok " in rp.intake()
    for verb in ("pull", "carryover", "ongoing"):
        rp.drive(verb)
    rp.drive("prepare", "--root", str(rp.root))
    rp.play_workers(2, d.fill_cards)
    rp.drive("check", "cards")
    rp.drive("prepare", "merge", "--root", str(rp.root))
    rp.play_workers(3, d.fill_buckets)
    rp.drive("check", "buckets")
    rp.drive("pairs", "--root", str(rp.root))
    rp.play_workers(4, d.fill_links)
    rp.drive("check", "links")
    rp.drive("apply", "links", "--dry-run")
    rp.drive("apply", "links")
    verdict, _ = rp.review_round("links", d.fill_review)
    assert verdict["verdict"] == "PASS"
    for verb in ("select", "assign"):
        rp.drive(verb)
    rp.drive("build", "map")
    rp.drive("check", "map")
    verdict, _ = rp.review_round("plan", d.fill_review)
    assert verdict["verdict"] == "PASS"
    _, out = rp.drive("brief", "--root", str(rp.root), code=5)
    line = out.split("answers with exactly `", 1)[1].split("`", 1)[0]
    approver = next(p["id"] for p in d.SHAPE["people"] if p["role"] == "approver")
    rp.drive(
        "ruling",
        "approve",
        "--message",
        line,
        "--at",
        APPROVED_AT,
        "--by",
        approver,
        "--channel",
        "chat",
    )
    # The planning skill's second increment builds wave 11 (the board write), so a run that has waves 0 to 12 ended
    # is one that went on past the approval: read again, apply the approved rows to the fake GitHub, then the final
    # status (waves 8 and 12 are still not built there and are recorded as such).
    from tests.skills.iteration_plan.test_replay_fixture import read_again

    read_again(rp)
    rp.world.attach_hub()
    rp.drive("apply", "--approved", "A1")
    rp.drive("ready-check")
    rp.drive("status", "--final")
    sys.stdout = sys.__stdout__
    return {
        "run": str(rp.run.path),
        "approver": approver,
        "line": line,
        "clock": NOW.isoformat(),
        "team": str(rp.team),
    }


if __name__ == "__main__":
    result = main(Path(sys.argv[1]), Path(sys.argv[2]))
    print("PLANRUN " + json.dumps(result))
