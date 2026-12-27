"""The one review of the plan: a passing report ends wave 9, a blocking finding holds the approval, a quote that is not in the
candidate is rejected. The plan run these tests (and test_brief, test_rulings) stand on is `plan_box`."""

import json
import re

import iterplan  # noqa: E402
import pytest
from lib import gh as ghmod  # noqa: E402
from lib import qa, qareads, state, tables  # noqa: E402

from .snapworld import pr  # noqa: E402
from .test_ongoing_live import world  # noqa: E402,F401
from .test_select import card_text  # noqa: E402

ASKED = "- Which currency does the total use? | scope | use the euro"
ANCHOR = "WEB-12: fix the invoice total, owner lou-sample"


class Box:
    def __init__(self, run, root, scripted_gh):
        self.run, self.root, self.world = run, root, scripted_gh

    def drive(self, capsys, *argv):
        code = iterplan.main([*argv, "--run", str(self.run.path)])
        out = capsys.readouterr().out
        lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
        assert len(lines) == 1, out
        return code, lines[0], out

    def qa(self, capsys, *extra):
        return self.drive(capsys, "prepare", "qa", "--target", "plan", *extra)

    def refresh(self, capsys):
        """`live`, then `plan-writes`: what the session runs again before every plan review."""
        code, line, _ = self.drive(capsys, "live")
        assert code == 0, line
        code, line, _ = self.drive(capsys, "plan-writes")
        assert code == 0, line

    def owner(self):
        return json.loads(self.run.p("config.lock.json").read_text())["people"][0]["id"]

    def ruling(self, rid, source, value="x"):
        row = {
            "id": rid,
            "time": "t",
            "kind": "note",
            "key": "WEB-12",
            "before": "",
            "value": value,
        }
        row |= {"reason": "r", "source": source, "by": self.owner(), "supersedes": ""}
        tables.append(self.run.p("rulings.tsv"), row)

    def stub(self, n=1):
        return self.run.p("qa", f"plan-r{n}.md").read_text(encoding="utf-8")


def kv(line, name):
    m = re.search(rf"\b{name}=(\S+)", line)
    return m.group(1) if m else None


@pytest.fixture
def plan_box(world, live_box, tmp_path, capsys):  # noqa: F811 (fixtures imported from test_ongoing_live)
    """A run with a built plan (map, cards), a live read and `apply-plan.tsv`."""
    world.pulls["sample-org/web"] = [pr(7, "Fix the form")]
    world.comments[("sample-org/web", 12)] = [
        {
            "user": {"login": "kim-sample"},
            "created_at": "2026-12-01T00:00:00Z",
            "body": "we use the euro",
        }
    ]
    run = live_box
    box = Box(run, tmp_path / "checkout", world)
    run.p("cards").mkdir(exist_ok=True)
    run.p("cards", "batch-01.md").write_text(
        "Status: complete\n\n"
        + card_text("WEB-12", **{"open-questions": ASKED})
        + card_text(
            "WEB-13",
            **{
                "evidence-read": "the form change is sample-org/web PR 7 (Fix the form)"
            },
        ),
        encoding="utf-8",
    )
    stories = {
        k: {"owner": box.owner(), "rank": i} for i, k in enumerate(("WEB-12", "WEB-13"))
    }
    run.p("plan", "map.json").write_text(
        json.dumps({"stories": stories}), encoding="utf-8"
    )
    run.p("PLAN.md").write_text(
        f"# Plan for Iteration 4\n\n## Stories\n\n- {ANCHOR}\n- WEB-13: tidy the form, owner lou-sample\n",
        encoding="utf-8",
    )
    facts = json.loads(run.p("facts.json").read_text())
    facts["writer"] = {
        "person": json.loads(run.p("config.lock.json").read_text())["writer"]
    }
    run.p("facts.json").write_text(json.dumps(facts))
    box.refresh(capsys)
    return box


def finding(fid="F1", grade="blocking", quote=ANCHOR):
    return {
        "id": fid,
        "grade": grade,
        "quote": quote,
        "claim": "the total has no currency",
        "evidence": "the card says so",
    }


def review_round(box, capsys, findings=(), recheck=False):
    """One round: prepare, a reviewer fills the stub (FAIL when a finding is blocking), check. Returns (exit code, line)."""
    code, line, _ = box.qa(capsys, *(["--recheck"] if recheck else []))
    assert code == 0, line
    n = int(kv(line, "round"))
    hard = any(f["grade"] == "blocking" for f in findings)
    filled = (
        box.stub(n)
        .replace("{{RF_PLACEHOLDER:verdict}}", "FAIL" if hard else "PASS")
        .replace(
            "{{RF_PLACEHOLDER:checked}}",
            "Read the plan, the candidate and the live file.",
        )
        .replace(
            "{{RF_PLACEHOLDER:findings}}", "\n".join(json.dumps(f) for f in findings)
        )
    )
    box.run.p("qa", f"plan-r{n}.md").write_text(filled, encoding="utf-8")
    code, line, _ = box.drive(capsys, "check", "qa", "--target", "plan")
    return code, line


def brief(box, capsys):
    return box.drive(capsys, "brief", "--root", str(box.root))


def test_a_passing_report_ends_wave_9_and_lets_the_brief_be_built(plan_box, capsys):
    code, line = review_round(plan_box, capsys, [finding(grade="minor")])
    assert code == 0 and kv(line, "verdict") == "PASS", line
    assert state.ended(plan_box.run, 9) and plan_box.stub().startswith(
        "Status: complete\n"
    )
    code, line, _ = brief(plan_box, capsys)
    assert code == 5 and "approval-brief.md" in line  # the brief is the approval wait


def test_a_blocking_finding_holds_the_approval_and_one_recheck_is_allowed(
    plan_box, capsys
):
    code, line = review_round(plan_box, capsys, [finding()])
    assert (
        code == 1 and kv(line, "verdict") == "FAIL" and not state.ended(plan_box.run, 9)
    )
    assert (
        "E-ITER-REVIEW-STALE" in brief(plan_box, capsys)[1]
    )  # failed review: fix it, then re-check
    assert (
        "has not changed" in plan_box.qa(capsys, "--recheck")[1]
    )  # nothing was answered yet
    map_path = plan_box.run.p("plan", "map.json")  # a rebuild that changes the plan
    map_path.write_text(
        map_path.read_text(encoding="utf-8").replace('"rank": 0', '"rank": 2'),
        encoding="utf-8",
    )
    plan_box.refresh(capsys)
    code, line = review_round(plan_box, capsys, [finding()], recheck=True)
    assert code == 1 and kv(line, "round") == "2"
    code, line, out = brief(plan_box, capsys)
    assert code == 5 and "E-ITER-REVIEW-BLOCKING" in line and "DECISION NEEDED" in out
    assert not plan_box.run.p("approval-brief.md").exists()


def test_a_quote_that_is_not_in_the_candidate_is_rejected(plan_box, capsys):
    code, line = review_round(
        plan_box, capsys, [finding(quote="a sentence that is nowhere in the candidate")]
    )
    assert code == 1 and "not in the candidate" in line
    assert not state.ended(plan_box.run, 9) and plan_box.stub().startswith(
        "Status: incomplete"
    )


def test_a_fix_in_the_plan_text_alone_allows_the_recheck(plan_box, capsys):
    code, _ = review_round(plan_box, capsys, [finding()])
    assert code == 1
    assert "has not changed" in plan_box.qa(capsys, "--recheck")[1]
    plan = plan_box.run.p("PLAN.md")  # the map and the write plan stay as they are
    plan.write_text(
        plan.read_text(encoding="utf-8") + "\nThe total now names its currency.\n",
        encoding="utf-8",
    )
    code, line, _ = plan_box.qa(capsys, "--recheck")
    assert code == 0 and kv(line, "round") == "2", line


def test_a_change_in_the_plan_text_after_the_review_voids_it(plan_box, capsys):
    code, _ = review_round(plan_box, capsys, [finding(grade="minor")])
    assert code == 0
    qa.gate(plan_box.run)  # the review passed for this plan text
    plan = plan_box.run.p("PLAN.md")
    plan.write_text(
        plan.read_text(encoding="utf-8") + "\nNew text.\n", encoding="utf-8"
    )
    with pytest.raises(qa.QaRefused):
        qa.gate(plan_box.run)


def _reads(tmp_path, team_config, answer):
    class Hub:
        def run(self, args):
            number = args[-1].rsplit("/", 1)[1]
            if number == "13":
                return ghmod.Result(0, json.dumps({"state": "closed"}), "")
            return ghmod.Result(1, "", answer)

    run = state.create_run(tmp_path / "runs", "Iteration 4", state.utc_now())
    run.p("cards").mkdir(exist_ok=True)
    card = card_text("WEB-12", **{"hard-depends-on": "WEB-999, WEB-13"})
    run.p("cards", "batch-01.md").write_text(card, encoding="utf-8")
    run.p("plan").mkdir(exist_ok=True)
    run.p("plan", "map.json").write_text('{"stories": {}}', encoding="utf-8")
    g = ghmod.Gh(team_config, transport=Hub(), sleep=lambda s: None)
    qareads.run_reads(run, team_config, g)
    return run.p("qa", "live", "plan", "reads.md").read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "answer",
    ["gh: Not Found (HTTP 404)", "gh: This issue was deleted (HTTP 410)"],
)
def test_a_prerequisite_github_does_not_hold_is_not_found(
    tmp_path, team_config, answer
):
    text = _reads(tmp_path, team_config, answer)
    assert "- WEB-999 (needed by WEB-12): not-found" in text
    assert "- WEB-13 (needed by WEB-12): closed" in text


def test_another_failed_prerequisite_read_still_stops(tmp_path, team_config):
    with pytest.raises(ghmod.GhError) as caught:
        _reads(tmp_path, team_config, "gh: Server Error (HTTP 502)")
    assert caught.value.code == "E-ITER-GH-READ"
