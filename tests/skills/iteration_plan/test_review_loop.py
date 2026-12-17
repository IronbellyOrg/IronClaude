"""The review rounds of the plan and the link reports (design section 10, DV10): what `prepare qa` builds for a fresh reviewer, where the
ledger lives, when a ledger continues or a new one starts, and the cap. The ledger itself is made by the shared engine, never by
`prepare qa`. The second half runs `check qa`, the ledger gate and the strictest-member rule against the real `superclaude review` engine
(its merge and ledger commands run in process, from the run folder, with run-relative paths as the session runs them)."""

import json
import re
from pathlib import Path

import iterplan  # noqa: E402
import pytest
from click.testing import CliRunner
from lib import gh as ghmod  # noqa: E402
from lib import intake, qa, review, state, tables, workers  # noqa: E402

from superclaude.cli.review import findings as engine_findings
from superclaude.cli.review import ledger as engine_ledger
from superclaude.cli.review import ledger_cmd, merge_cmd

from .snapworld import install_home, pr  # noqa: E402
from .test_ongoing_live import live_box, world  # noqa: E402,F401
from .test_select import card_text  # noqa: E402

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
HEX12 = re.compile(r"^qa/plan-([0-9a-f]{12})\.ledger\.json$")
ASKED = "- Which currency does the total use? | scope | use the euro"


class Box:
    def __init__(self, run, root, scripted_gh):
        self.run, self.root, self.world = run, root, scripted_gh

    def drive(self, capsys, *argv):
        code = iterplan.main([*argv, "--run", str(self.run.path), "--session", "s1"])
        out = capsys.readouterr().out
        lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
        assert len(lines) == 1, out
        return code, lines[0], out

    def qa(self, capsys, target="plan", *extra):
        return self.drive(
            capsys,
            "prepare",
            "qa",
            "--target",
            target,
            "--root",
            str(self.root),
            *extra,
        )

    def refresh(self, capsys):
        """`live`, then `plan-writes`: what the session runs again before every plan round."""
        assert self.drive(capsys, "live")[0] == 0
        code, line, _ = self.drive(capsys, "plan-writes")
        assert code == 0, line

    def owner(self):
        return json.loads(self.run.p("config.lock.json").read_text())["people"][0]["id"]

    def ruling(self, rid, source, value="x"):
        tables.append(
            self.run.p("rulings.tsv"),
            {
                "id": rid,
                "time": "t",
                "kind": "note",
                "key": "WEB-12",
                "before": "",
                "value": value,
                "reason": "r",
                "source": source,
                "by": self.owner(),
                "supersedes": "",
            },
        )

    def stub(self, n=1, target="plan"):
        return self.run.p("qa", f"{target}-r{n}.md").read_text(encoding="utf-8")


def kv(line, name):
    m = re.search(rf"\b{name}=(\S+)", line)
    return m.group(1) if m else None


@pytest.fixture
def plan_box(world, live_box, tmp_path, monkeypatch, capsys):  # noqa: F811 (pytest fixtures imported from test_ongoing_live)
    """A run with a built plan (map, record, cards), a live read and `apply-plan.tsv`, and a home that holds the installed agent and guard."""
    world.pulls["sample-org/web"] = [pr(7, "Fix the form")]
    world.comments[("sample-org/web", 12)] = [
        {
            "user": {"login": "kim-sample"},
            "created_at": "2026-12-01T00:00:00Z",
            "body": "we use the euro everywhere",
        }
    ]
    _, root = install_home(tmp_path, monkeypatch)
    run = live_box
    box = Box(run, root, world)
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
    run.p("plan", "map.json").write_text(
        json.dumps(
            {
                "stories": {
                    k: {"owner": box.owner(), "rank": i}
                    for i, k in enumerate(("WEB-12", "WEB-13"))
                }
            }
        ),
        encoding="utf-8",
    )
    run.p("PLAN.md").write_text(
        "# Plan for Iteration 4\n\n## Stories\n\n- WEB-12: fix the invoice total, owner lou-sample\n- WEB-13: tidy the form, owner lou-sample\n",
        encoding="utf-8",
    )
    facts = json.loads(run.p("facts.json").read_text())
    facts["writer"] = {
        "person": json.loads(run.p("config.lock.json").read_text())["writer"]
    }
    run.p("facts.json").write_text(json.dumps(facts))
    box.refresh(capsys)
    return box


def link_box(box):
    """The link reports of one slice, complete, and the dependencies file: what `check links` and `apply links` leave."""
    box.run.p("plan", "links").mkdir(parents=True, exist_ok=True)
    box.run.p("plan", "links", "links-01.md").write_text(
        "Status: complete\n# Links, slice 01\n\nRun: x\n\n## ISSUE WEB-12\nTitle: Fix the invoice total\ntouches: invoice.py\n\n## ISSUE WEB-13\nTitle: Tidy the form\ntouches: form.py\n\n"
        "## PAIR P1\nIssues: WEB-12 and WEB-13\nSignals: card\ntype: soft\nevidence: both touch billing\nadjustment: none\nrecommended-answer: use the euro\n",
        encoding="utf-8",
    )
    tables.write(box.run.p("plan", "link-dependencies.tsv"), [])
    return box


# ---------------------------------------------------------------- what a round holds
def test_the_plan_candidate_holds_its_parts_under_their_path_headings_and_the_ledger_is_named_by_the_input_hash_and_not_created(
    plan_box, capsys
):
    code, line, _ = plan_box.qa(capsys)
    assert code == 0, line
    run = plan_box.run
    cand = run.p("qa", "candidate-plan-r1.md").read_text(encoding="utf-8")
    assert (
        cand.index("## PLAN.md")
        < cand.index("fix the invoice total")
        < cand.index("## apply-plan.tsv")
        < cand.index("action id")
    )
    assert (
        cand.split("## apply-plan.tsv")[1].strip().split("\n")[0].split("\t")[0]
        == "action id"
    )
    ledger = kv(line, "ledger")
    assert HEX12.match(ledger) and kv(line, "round") == "1"
    assert state.load_state(run)["qa"]["plan"] == {
        "ledger": ledger,
        "round": 1,
        "loop_hash": qa.loop_hash(run, "plan"),
    }
    assert (
        ledger == f"qa/plan-{qa.loop_hash(run, 'plan')[:12]}.ledger.json"
        and not run.p(ledger).exists()
        and not list(run.p("qa").glob("*.ledger.json"))
    )


def test_the_link_candidate_holds_the_reports_then_the_dependencies_and_no_apply_plan_is_needed(
    plan_box, capsys
):
    link_box(plan_box)
    run = plan_box.run
    run.p("apply-plan.tsv").unlink()
    code, line, _ = plan_box.qa(capsys, "links")
    assert code == 0, line
    cand = run.p("qa", "candidate-links-r1.md").read_text(encoding="utf-8")
    assert (
        cand.index("## plan/links/links-01.md")
        < cand.index("recommended-answer: use the euro")
        < cand.index("## plan/link-dependencies.tsv")
    )
    assert (
        re.match(r"^qa/links-[0-9a-f]{12}\.ledger\.json$", kv(line, "ledger"))
        and kv(line, "round") == "1"
    )
    assert state.load_state(run)["qa"]["links"]["round"] == 1


def test_a_link_review_needs_complete_reports(plan_box, capsys):
    link_box(plan_box)
    text = plan_box.run.p("plan", "links", "links-01.md").read_text(encoding="utf-8")
    plan_box.run.p("plan", "links", "links-01.md").write_text(
        text.replace("Status: complete", "Status: incomplete", 1), encoding="utf-8"
    )
    code, line, _ = plan_box.qa(capsys, "links")
    assert code == 1 and "check links" in line


def test_the_stub_the_prompt_and_the_reviewer_of_a_round(plan_box, capsys):
    code, line, _ = plan_box.qa(capsys)
    assert code == 0, line
    run = plan_box.run
    stub = plan_box.stub()
    assert stub.split("\n")[0] == "Status: incomplete"
    assert (
        f"Candidate hash: {state.sha256_file(run.p('qa', 'candidate-plan-r1.md'))}"
        in stub
        and f"Plan hash: {state.plan_hash(run)}" in stub
    )
    assert f"Ledger: {kv(line, 'ledger')}" in stub and "Round: 1" in stub
    assert [r for r in re.findall(r"^- (Q-plan-\d+):", stub, re.M)] == [
        cid for cid, _ in qa.check_ids("plan")
    ]
    tail = stub.split("## Findings block")[1]
    assert tail.count("```findings-v1") == 1 and stub.rstrip().split("\n")[
        -1
    ].startswith("<!-- Status: complete")
    prompt = run.p("prompts", "qa-plan-r1.md").read_text(encoding="utf-8")
    assert (
        "@@" not in prompt
        and "You did not produce the work you review" in prompt
        and "Recompute it yourself" in prompt
    )
    for word in ("safety", "data-loss", "missing-requirement", "other"):
        assert f"`{word}`" in prompt
    assert (
        "anchor" in prompt
        and "word for word" in prompt
        and "`prior` line is only a note" in prompt
        and "This is the first round" in prompt
    )
    rows = [r for r in workers._workers(run) if r["stub"] == "qa/plan-r1.md"]
    assert (
        len(rows) == 1
        and rows[0]["wave"] == "9"
        and rows[0]["state"] == "started"
        and rows[0]["worker_id"] == "qa-plan-r1"
    )
    pointer = json.loads(
        next(workers.pointer_dir().glob(f"{run.id}-qa-plan-r1.json")).read_text()
    )
    assert (
        pointer["stubs"] == ["qa/plan-r1.md"]
        and "qa/candidate-plan-r1.md" in pointer["inputs"]
        and "qa/live/plan/issues.tsv" in pointer["inputs"]
    )
    assert (
        "PLAN.md" in pointer["inputs"]
        and "apply-plan.tsv" in pointer["inputs"]
        and "plan/map.json" in pointer["inputs"]
    )


def test_the_stub_is_a_findings_block_the_engine_reads_and_a_round_merges_into_a_ledger(
    plan_box, capsys
):
    plan_box.qa(capsys)
    stub = plan_box.stub()
    anchor = "WEB-12: fix the invoice total, owner lou-sample"
    finding = json.dumps(
        {
            "id": "F1",
            "severity": "MAJOR",
            "blocking": True,
            "category": "missing-requirement",
            "anchor": anchor,
            "claim": "the total has no currency",
        }
    )
    filled = stub.replace(
        "{{RF_PLACEHOLDER:checked}}", "Read the plan and the live files."
    ).replace("{{RF_PLACEHOLDER:findings}}", finding)
    filled = re.sub(r"\{\{RF_PLACEHOLDER:result\}\}", "checked, no difference", filled)
    assert "{{RF_PLACEHOLDER" not in filled
    got = engine_findings.parse_block(filled)
    assert got["ok"] and [f["id"] for f in got["findings"]] == ["F1"]
    empty = engine_findings.parse_block(stub.replace("{{RF_PLACEHOLDER:findings}}", ""))
    assert (
        empty["ok"] and empty["findings"] == []
    )  # replacing the marker with nothing means no finding
    ledger = engine_ledger.new_ledger("doc", 3)
    doc = plan_box.run.p("qa", "candidate-plan-r1.md").read_text(encoding="utf-8")
    engine_ledger.merge_round(
        ledger,
        doc,
        1,
        [
            {
                "reviewer_id": "qa",
                "model": None,
                "report_path": "qa/plan-r1.md",
                "text": filled,
            }
        ],
    )
    assert (
        [r["lid"] for r in ledger["rows"]] == ["L1"]
        and ledger["rows"][0]["blocking"]
        and ledger["rounds"][0]["verdict"] == "FAIL"
    )


def test_the_live_reads_of_the_plan_target_are_the_four_the_data_file_lists(
    plan_box, capsys
):
    reads = qa.READS["targets"]["plan"]["live_reads"]
    assert reads == [
        "issue-state-and-assignees-of-every-planned-key",
        "comments-of-every-card-with-a-recommended-answer",
        "access-of-each-planned-owner",
        "every-pull-request-a-card-names",
    ]
    assert set(qa.READS["targets"]["plan"]["run_files"]) >= {
        "PLAN.md",
        "apply-plan.tsv",
    } and set(qa.READS["not_built_targets"]) == {"handoffs", "refresh"}
    assert all(
        slug in qa.READERS
        for t in qa.READS["targets"].values()
        for slug in t["live_reads"]
    )
    code, line, _ = plan_box.qa(capsys)
    assert code == 0 and kv(line, "live_files") == "4"
    live = plan_box.run.p("qa", "live", "plan")
    assert sorted(f.name for f in live.iterdir()) == [
        "access.tsv",
        "comments-WEB-12.md",
        "issues.tsv",
        "pulls.tsv",
    ]  # only WEB-12 carries a recommended answer
    issues = {r["key"]: r for r in tables.read(live / "issues.tsv", "qa-issues.tsv")}
    assert (
        issues["WEB-12"]["assignees"] == "lou-sample"
        and issues["WEB-13"]["state"] == "open"
    )
    assert tables.read(live / "access.tsv", "qa-access.tsv")[0]["permission"] == "write"
    pulls = tables.read(live / "pulls.tsv", "qa-pulls.tsv")
    assert [(p["pr"], p["state"], p["named_by"]) for p in pulls] == [
        ("sample-org/web PR 7", "open", "WEB-13")
    ]
    comments = (live / "comments-WEB-12.md").read_text(encoding="utf-8")
    assert (
        "<<<DATA-BEGIN comments>>>" in comments
        and "we use the euro everywhere" in comments
    )


def test_the_live_reads_of_the_links_target_hold_state_assignees_blockers_parents_and_comments(
    plan_box, capsys
):
    link_box(plan_box)
    plan_box.world.blocked[("sample-org/web", 13)] = [
        {"number": 12, "state": "open", "repository": {"full_name": "sample-org/web"}}
    ]
    plan_box.world.blocked[("sample-org/web", 12)] = (
        None  # a refused read is `unknown`, never no blocker
    )
    code, line, _ = plan_box.qa(capsys, "links")
    assert code == 0, line
    live = plan_box.run.p("qa", "live", "links")
    assert sorted(f.name for f in live.iterdir()) == [
        "comments-WEB-12.md",
        "comments-WEB-13.md",
        "issues.tsv",
    ]
    rows = {r["key"]: r for r in tables.read(live / "issues.tsv", "qa-issues.tsv")}
    assert (
        rows["WEB-13"]["blocked_by"] == "WEB-12"
        and rows["WEB-12"]["blocked_by"] == "unknown"
        and rows["WEB-12"]["parent"] == ""
    )


def test_a_blocker_that_carries_only_repository_url_is_read_in_its_own_repository(
    plan_box, capsys
):
    link_box(plan_box)
    plan_box.world.blocked[("sample-org/web", 13)] = [
        {  # another configured repository, named only by the REST url
            "number": 12,
            "state": "open",
            "repository_url": "https://api.github.com/repos/sample-org/docs",
        },
        {  # a repository outside the team file
            "number": 7,
            "state": "open",
            "repository_url": "https://api.github.com/repos/other-org/lib",
        },
        {"number": 5, "state": "open"},  # neither field: the story's own repository
        {  # the nested form still works
            "number": 3,
            "state": "open",
            "repository": {"full_name": "sample-org/docs"},
        },
    ]
    code, line, _ = plan_box.qa(capsys, "links")
    assert code == 0, line
    rows = {
        r["key"]: r
        for r in tables.read(
            plan_box.run.p("qa", "live", "links", "issues.tsv"), "qa-issues.tsv"
        )
    }
    assert set(rows["WEB-13"]["blocked_by"].split(",")) == {
        "DOCS-12",
        "other-org/lib#7",
        "WEB-5",
        "DOCS-3",
    }
    assert (
        rows["WEB-13"]["blocked_by"].split(",")[-1] == "other-org/lib#7"
    )  # external last


def test_a_blocker_repository_that_is_not_an_owner_and_name_makes_the_read_unknown(
    plan_box, capsys
):
    link_box(plan_box)
    plan_box.world.blocked[("sample-org/web", 13)] = [
        {
            "number": 9,
            "state": "open",
            "repository_url": "https://api.github.com/repos/a b/c d",
        }
    ]
    code, line, _ = plan_box.qa(capsys, "links")
    assert code == 0, line
    rows = {
        r["key"]: r
        for r in tables.read(
            plan_box.run.p("qa", "live", "links", "issues.tsv"), "qa-issues.tsv"
        )
    }
    assert rows["WEB-13"]["blocked_by"] == "unknown"  # never read as no blocker


def test_a_later_round_deletes_nothing_and_lists_only_the_files_it_wrote(plan_box):
    run = plan_box.run
    cfg = iterplan.Ctx(args=None, run=run, session="s1").config()
    first = qa.run_reads(run, cfg, ghmod.Gh(cfg), "plan")
    old = "qa/live/plan/comments-WEB-12.md"
    assert old in first and run.p("qa", "live", "plan", "comments-WEB-12.md").is_file()
    run.p("qa", "live", "plan", "issues.tsv").write_text("stale\n", encoding="utf-8")
    run.p(
        "cards", "batch-01.md"
    ).write_text(  # round 2: no card asks a question any more
        "Status: complete\n\n" + card_text("WEB-12") + card_text("WEB-13"),
        encoding="utf-8",
    )
    second = qa.run_reads(run, cfg, ghmod.Gh(cfg), "plan")
    assert old not in second and "qa/live/plan/issues.tsv" in second
    assert run.p("qa", "live", "plan", "comments-WEB-12.md").is_file()  # kept, unlisted
    assert (
        run.p("qa", "live", "plan", "issues.tsv").read_text(encoding="utf-8")
        != "stale\n"
    )  # a file the round does write holds the new bytes


def test_no_script_of_the_skill_deletes_a_file_of_the_run_folder():
    text = (SKILL / "scripts" / "lib" / "qa.py").read_text(encoding="utf-8")
    assert ".unlink(" not in text and "rmtree" not in text


def test_reads_only(plan_box, capsys):
    link_box(plan_box)
    plan_box.qa(capsys)
    plan_box.qa(capsys, "links")
    for call in plan_box.world.calls:
        assert (
            not ({"-X", "--method", "--input", "-f", "-F"} & set(call))
            or "graphql" in call
        )


# ---------------------------------------------------------------- the ledger: one per loop
def test_a_ruling_keeps_the_ledger_and_an_amended_config_starts_a_new_one(
    plan_box, capsys
):
    run = plan_box.run
    _, line1, _ = plan_box.qa(capsys)
    ledger = kv(line1, "ledger")
    finding = json.dumps(
        {
            "id": "F1",
            "severity": "MAJOR",
            "blocking": True,
            "category": "missing-requirement",
            "anchor": "WEB-12: fix the invoice total, owner lou-sample",
            "claim": "the total has no currency",
        }
    )
    filled = plan_box.stub().replace("{{RF_PLACEHOLDER:findings}}", finding)
    doc = run.p("qa", "candidate-plan-r1.md").read_text(encoding="utf-8")
    made = engine_ledger.new_ledger("qa/candidate-plan-r1.md", 3)
    engine_ledger.merge_round(
        made,
        doc,
        1,
        [
            {
                "reviewer_id": "qa",
                "model": None,
                "report_path": "qa/plan-r1.md",
                "text": filled,
            }
        ],
    )
    run.p(ledger).write_text(
        json.dumps(made), encoding="utf-8"
    )  # what the first `superclaude review merge` writes
    plan_box.ruling(
        "R9", "plan:L1", "the euro"
    )  # a ruling answers the row: the loop goes on
    assert (
        plan_box.drive(capsys, "live")[0] == 0
        and plan_box.drive(capsys, "plan-writes")[0] == 0
    )
    code, line2, _ = plan_box.qa(capsys)
    assert code == 0 and kv(line2, "ledger") == ledger and kv(line2, "round") == "2"
    fix = run.p("qa", "plan-fixmap-2.md").read_text(encoding="utf-8")
    got = engine_findings.parse_fixmap(fix)
    assert got["ok"] and got["items"] == [
        {"id": "L1", "action": "applied", "reason": "R9"}
    ]
    prompt = run.p("prompts", "qa-plan-r2.md").read_text(encoding="utf-8")
    assert (
        "- L1 (open, blocking, missing-requirement)" in prompt
        and "the total has no currency" in prompt
    )
    assert (
        run.p("qa", "candidate-plan-r1.md").is_file()
        and run.p("qa", "candidate-plan-r2.md").is_file()
    )  # `ledger revise` reads both
    assert state.load_state(run)["qa"]["plan"]["round"] == 2
    cfg = json.loads(
        run.p("config.lock.json").read_text()
    )  # a change from outside the loop
    cfg["time_zone"] = "Asia/Tokyo"
    run.p("config.lock.json").write_text(json.dumps(cfg))
    plan_box.refresh(capsys)
    code, line3, _ = plan_box.qa(capsys)
    assert (
        code == 0
        and kv(line3, "ledger") != ledger
        and HEX12.match(kv(line3, "ledger"))
        and kv(line3, "round") == "1"
    )
    assert run.p(ledger).is_file()  # the old ledger stays as it was


def test_a_fix_map_names_only_the_open_rows_a_ruling_answers(plan_box, capsys):
    run = plan_box.run
    assert qa.fix_lines(run, "plan", None) == []
    ledger = {
        "rows": [
            {"lid": "L1", "status": "open"},
            {"lid": "L2", "status": "resolved"},
            {"lid": "L3", "status": "regressed"},
        ]
    }
    plan_box.ruling("R1", "plan:L1 and plan:L2")
    plan_box.ruling("R2", "links:L3")
    plan_box.ruling("R3", "plan:L3")
    plan_box.ruling("R4", "plan:L1")
    assert qa.fix_lines(run, "plan", ledger) == [
        {"id": "L1", "action": "applied", "reason": "R4"},
        {"id": "L3", "action": "applied", "reason": "R3"},
    ]


def hand_ledger(box, rounds, decision="REVISE", blocking=True):
    rel = qa.ledger_rel("plan", qa.loop_hash(box.run, "plan"))
    rows = [
        {
            "lid": "L1",
            "status": "open",
            "blocking": blocking,
            "category": "other",
            "claim": "a decision is wrong",
        }
    ]
    box.run.p("qa").mkdir(exist_ok=True)
    box.run.p(rel).write_text(
        json.dumps(
            {
                "schema": "x",
                "cap_reviews": 3,
                "rows": rows,
                "rounds": [
                    {"n": n, "verdict": "FAIL", "decision": decision}
                    for n in range(1, rounds + 1)
                ],
            }
        ),
        encoding="utf-8",
    )
    return rel


def test_a_third_round_is_made_and_a_fourth_is_refused_with_the_cap(plan_box, capsys):
    hand_ledger(plan_box, 2)
    code, line, _ = plan_box.qa(capsys)
    assert code == 0 and kv(line, "round") == "3"
    hand_ledger(plan_box, 3, "ESCALATE")
    code, line, out = plan_box.qa(capsys)
    assert (
        code == 5
        and "E-ITER-REVIEW-CAP" in line
        and "DECISION NEEDED:" in out
        and "L1" in out
        and "accept-findings plan:<ledger id>" in out
    )
    assert not plan_box.run.p("qa", "plan-r4.md").exists()


def test_a_ledger_with_an_escalated_verdict_and_blocking_rows_is_at_the_cap_whatever_its_round_count(
    plan_box, capsys
):
    hand_ledger(plan_box, 2, "ESCALATE")
    code, line, _ = plan_box.qa(capsys)
    assert code == 5 and "E-ITER-REVIEW-CAP" in line


# ---------------------------------------------------------------- the plan target needs a current apply-plan.tsv
def resumed_reason(run, monkeypatch):
    """What `--resume` prints after `NEXT wave=9 reason=`, for a run whose waves 0 to 8 stand."""
    monkeypatch.setattr(
        state, "ENDS", {**state.ENDS, **{w: (lambda _run: True) for w in range(9)}}
    )
    monkeypatch.setattr(state, "stale_waves", lambda _run: [])
    wave, reason = state.next_wave(run)
    assert wave == 9
    return reason


def test_without_an_apply_plan_or_with_a_stale_one_the_plan_round_exits_4_naming_the_verbs(
    plan_box, capsys, monkeypatch
):
    run = plan_box.run
    assert (
        resumed_reason(run, monkeypatch) == "unfinished"
    )  # a current write plan: only the review is missing
    plan_box.qa(capsys)  # a passing case first
    plan_box.run.p("apply-plan.tsv").unlink()
    code, line, _ = plan_box.qa(capsys, "plan", "--rebuild")
    assert code == 4 and "E-ITER-LIVE-STALE" in line
    message = qa.PLAN_STALE
    assert message in line
    assert message.index("`live`") < message.index("`plan-writes`")
    assert (
        resumed_reason(run, monkeypatch) == message
    )  # a resumed run that stops at wave 9 prints the same text
    plan_box.refresh(capsys)
    assert plan_box.qa(capsys, "plan", "--rebuild")[0] == 0
    plan_box.ruling("R2", "note")  # a ruling after the write plan makes it stale again
    code, line, _ = plan_box.qa(capsys, "plan", "--rebuild")
    assert (
        code == 4
        and "E-ITER-LIVE-STALE" in line
        and resumed_reason(run, monkeypatch) == message
    )
    assert plan_box.drive(capsys, "live")[0] == 0
    assert (
        resumed_reason(run, monkeypatch) == message
    )  # a new live read is stale too until plan-writes runs
    assert (
        plan_box.drive(capsys, "plan-writes")[0] == 0
        and resumed_reason(run, monkeypatch) == "unfinished"
    )


def test_a_hand_edited_apply_plan_is_stale(plan_box, capsys):
    path = plan_box.run.p("apply-plan.tsv")
    path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    assert plan_box.qa(capsys)[0] == 4


# ---------------------------------------------------------------- targets, restarts and the worker's stub
def test_the_targets_this_version_does_not_build_are_refused(plan_box, capsys):
    for target, wave in (("handoffs", "8"), ("refresh", "R")):
        code, line, _ = plan_box.qa(capsys, target)
        assert (
            code == 2
            and "not-built" in line
            and f"wave {wave} not built in this version" in line
        )
    code, line, _ = plan_box.qa(capsys, "elsewhere")
    assert code == 2 and "E-ITER-USAGE" in line


def test_a_stub_a_worker_started_is_not_overwritten_without_rebuild_and_a_rebuilt_round_uses_a_new_worker_and_prompt(
    plan_box, capsys
):
    assert plan_box.qa(capsys)[0] == 0
    code, line, _ = plan_box.qa(capsys)
    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in line
    code, line, _ = plan_box.qa(capsys, "plan", "--rebuild")
    assert (
        code == 0
        and kv(line, "worker") == "qa-plan-r1-r1"
        and plan_box.run.p("prompts", "qa-plan-r1-r1.md").is_file()
    )
    assert [
        r["state"]
        for r in workers._workers(plan_box.run)
        if r["worker_id"] == "qa-plan-r1"
    ] == ["abandoned"]


def test_a_round_stops_when_the_worker_preflight_refuses(plan_box, capsys, monkeypatch):
    monkeypatch.setenv("HOME", str(plan_box.root / "nowhere"))
    code, line, _ = plan_box.qa(capsys)
    assert code == 4 and "E-ITER-WORKER-STALLED" in line


# ---------------------------------------------------------------- the templates and the check lists
def test_each_template_uses_only_its_class_marker():
    stub = (SKILL / "templates" / "qa-report.md").read_text(encoding="utf-8")
    prompt = (SKILL / "templates" / "prompts" / "prompt-qa.md").read_text(
        encoding="utf-8"
    )
    fixmap = (SKILL / "templates" / "build" / "fixmap.md").read_text(encoding="utf-8")
    assert (
        "@@" not in stub
        and "{{RF_PLACEHOLDER:" in stub
        and stub.split("\n")[0] == "Status: incomplete"
    )
    assert "{{" not in prompt and "@@TARGET@@" in prompt
    assert (
        "@@" not in fixmap
        and "RF_PLACEHOLDER" not in fixmap
        and "{{LINES}}" in fixmap
        and not fixmap.startswith("Status:")
    )
    assert (
        stub.index("## Findings block") > stub.index("## Check rows")
        and stub.count("```findings-v1") == 1
    )
    assert fixmap.count("## Fix map") == 1 and fixmap.count("```fixmap-v1") == 1


def test_the_prompt_template_names_every_value_prepare_qa_fills():
    prompt = (SKILL / "templates" / "prompts" / "prompt-qa.md").read_text(
        encoding="utf-8"
    )
    assert set(re.findall(r"@@([A-Z_]+)@@", prompt)) == {
        "TARGET",
        "ROUND",
        "RUN",
        "STUB",
        "CANDIDATE",
        "LIVE",
        "RUN_FILES",
        "CHECKS",
        "PRIORS",
    }


@pytest.mark.parametrize("target", ["plan", "links"])
def test_a_check_line_holds_no_key_count_or_name(target):
    sample = json.loads(
        (Path(__file__).parent / "fixtures" / "team-sample.json").read_text(
            encoding="utf-8"
        )
    )
    names = (
        {sample["organization"].lower()}
        | {p["name"].lower() for p in sample["people"]}
        | {p["login"].lower() for p in sample["people"]}
        | {r["repo"].lower() for r in sample["repositories"]}
        | {r["key"].lower() for r in sample["repositories"]}
    )
    lines = (
        (SKILL / "templates" / "prompts" / "qa-checks" / f"{target}.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    )
    assert lines and [
        m.group(1) for ln in lines if (m := re.match(rf"^(Q-{target}-\d+): ", ln))
    ] == [f"Q-{target}-{i}" for i in range(1, len(lines) + 1)]
    for ln in lines:
        text = ln.split(": ", 1)[1]
        assert not re.search(r"\d", text) and not re.search(
            r"\b[A-Z][A-Z0-9]+-\d", text
        )
        assert not any(re.search(rf"\b{re.escape(n)}\b", text.lower()) for n in names)


def test_the_plan_check_list_holds_the_sampling_line():
    text = (SKILL / "templates" / "prompts" / "qa-checks" / "plan.txt").read_text(
        encoding="utf-8"
    )
    assert (
        "For a sample of cards whose questions carry a recommended answer, read the issue's comments live and confirm the question was not already "
        "answered there; record the keys sampled."
    ) in text


def test_a_recommended_answer_is_a_question_answer_that_is_not_a_closed_word():
    assert qa.has_recommended_answer({"open-questions": ASKED})
    for answer in (
        "not-now",
        "issue-owner-decides",
        "answered https://example.invalid/c/1",
    ):
        assert not qa.has_recommended_answer(
            {"open-questions": f"- q | scope | {answer}"}
        )
    assert not qa.has_recommended_answer(
        {"open-questions": "none"}
    ) and not qa.has_recommended_answer({})


def test_pull_requests_are_named_by_repository_and_number_or_by_address():
    repos = {"sample-org/web"}
    assert qa.pr_refs(
        "see sample-org/web PR 7 (x) and github.com/sample-org/web/pull/9, sample-org/web PR 7 again, other-org/x PR 3",
        repos,
    ) == [("sample-org/web", 7), ("sample-org/web", 9)]
    assert qa.pr_refs("PR 7 alone", repos) == []


# ================================================================ check qa, the ledger gate and the rows, against the real engine (Task 24)
ANCHOR = "WEB-12: fix the invoice total, owner lou-sample"
ANCHOR2 = "WEB-13: tidy the form, owner lou-sample"


def finding(
    fid="F1", category="missing-requirement", blocking=True, anchor=ANCHOR, **more
):
    return {
        "id": fid,
        "severity": "MAJOR",
        "blocking": blocking,
        "category": category,
        "anchor": anchor,
        "claim": "the total has no currency",
        **more,
    }


def fill(stub, findings=(), priors=()):
    """The stub as a reviewer leaves it: every marker replaced, one JSON line per finding or prior."""
    text = stub.replace(
        "{{RF_PLACEHOLDER:checked}}", "Read the plan, the candidate and the live files."
    )
    text = re.sub(r"\{\{RF_PLACEHOLDER:result\}\}", "recounted, no difference", text)
    return text.replace(
        "{{RF_PLACEHOLDER:findings}}",
        "\n".join(json.dumps(x) for x in (*findings, *priors)),
    )


def check(box, capsys, target="plan"):
    return box.drive(capsys, "check", "qa", "--target", target)


def ledger_of(box, target="plan"):
    rel = qa.ledger_rel(target, qa.loop_hash(box.run, target))
    return rel, json.loads(box.run.p(rel).read_text(encoding="utf-8")) if box.run.p(
        rel
    ).is_file() else None


def merge(box, n, target="plan"):
    """`superclaude review merge`, run the way the session runs it: from the run folder, with run-relative paths."""
    return CliRunner().invoke(
        merge_cmd.command,
        [
            "--ledger",
            ledger_of(box, target)[0],
            "--doc",
            f"qa/candidate-{target}-r{n}.md",
            "--round",
            str(n),
            "--report",
            f"qa=qa/{target}-r{n}.md",
            "--out",
            f"qa/{target}-r{n}-merged.md",
            "--cap",
            "3",
        ],
    )


def engine_ledger_cmd(box, *args, target="plan"):
    return CliRunner().invoke(
        ledger_cmd.command, [args[0], "--ledger", ledger_of(box, target)[0], *args[1:]]
    )


def review_round(box, capsys, findings=(), priors=(), target="plan", rebuild=False):
    """One whole round: prepare, a reviewer fills the stub, check, merge. Returns the engine's printed result."""
    code, line, _ = box.qa(capsys, target, *(["--rebuild"] if rebuild else []))
    assert code == 0, line
    n = int(kv(line, "round"))
    box.run.p("qa", f"{target}-r{n}.md").write_text(
        fill(box.stub(n, target), findings, priors), encoding="utf-8"
    )
    code, line, _ = check(box, capsys, target)
    assert code == 0, line
    res = merge(box, n, target)
    assert res.exit_code == 0, res.output
    return json.loads(res.output)


BAD = {
    "an anchor that is not in the candidate": (
        lambda s: fill(
            s, [finding(anchor="a sentence that is nowhere in the candidate text")]
        ),
        "is not in the round's candidate",
    ),
    "an anchor2 that is not in the candidate": (
        lambda s: fill(s, [finding(anchor2="another sentence that is nowhere in it")]),
        "anchor2 is not in the round's candidate",
    ),
    "a fill marker left": (
        lambda s: fill(s, [finding()]).replace(
            "## What you checked\n", "## What you checked\n{{RF_PLACEHOLDER:checked}}\n"
        ),
        "fill marker",
    ),
    "a missing findings block": (
        lambda s: fill(s, [finding()]).replace("## Findings block", "## Another block"),
        "heading '## Findings block' is missing",
    ),
    "an unclosed findings block": (
        lambda s: fill(s, [finding()]).replace("```\n\n<!-- Status", "\n<!-- Status"),
        "not closed",
    ),
    "a category outside the four": (
        lambda s: fill(s, [finding(category="contradiction")]),
        "is not one of",
    ),
    "a non-blocking safety finding": (
        lambda s: fill(s, [finding(category="safety", blocking=False)]),
        "always blocking",
    ),
    "a non-blocking missing-requirement finding": (
        lambda s: fill(s, [finding(category="missing-requirement", blocking=False)]),
        "always blocking",
    ),
    "a prior line naming no row": (
        lambda s: fill(s, [], [{"prior": "L9", "status": "open"}]),
        "not a row of the ledger",
    ),
}
GOOD = {
    "a blocking missing-requirement finding": lambda s: fill(s, [finding()]),
    "a second anchor in the candidate": lambda s: fill(s, [finding(anchor2=ANCHOR2)]),
    "a decision finding that does not block": lambda s: fill(
        s, [finding(category="other", blocking=False, severity="MINOR")]
    ),
    "no finding at all": lambda s: fill(s, []),
}


@pytest.fixture(autouse=True)
def _in_the_run_folder(request, monkeypatch):
    if "plan_box" in request.fixturenames:
        monkeypatch.chdir(request.getfixturevalue("plan_box").run.path)


@pytest.mark.parametrize("name", sorted(GOOD))
def test_check_qa_flips_a_good_report_and_the_engine_merges_it(name, plan_box, capsys):
    plan_box.qa(capsys)
    plan_box.run.p("qa", "plan-r1.md").write_text(
        GOOD[name](plan_box.stub()), encoding="utf-8"
    )
    code, line, _ = check(plan_box, capsys)
    assert code == 0 and "round=1" in line, line
    assert plan_box.stub().startswith("Status: complete\n")
    res = merge(plan_box, 1)
    assert res.exit_code == 0 and json.loads(res.output)["verdict"] in ("PASS", "FAIL")
    assert (
        check(plan_box, capsys)[0] == 0
    )  # a flipped report passes again, byte for byte


@pytest.mark.parametrize("name", sorted(BAD))
def test_check_qa_refuses_a_report_that_is_not_fit_to_merge_and_leaves_its_first_line(
    name, plan_box, capsys
):
    plan_box.qa(capsys)
    make, why = BAD[name]
    plan_box.run.p("qa", "plan-r1.md").write_text(
        make(plan_box.stub()), encoding="utf-8"
    )
    code, line, _ = check(plan_box, capsys)
    assert code == 1 and "problems=" in line and why in line, line
    assert plan_box.stub().startswith("Status: incomplete\n")


def test_check_qa_needs_a_prepared_round_and_a_loop_that_did_not_change(
    plan_box, capsys
):
    assert check(plan_box, capsys)[0] == 1
    plan_box.qa(capsys)
    plan_box.run.p("qa", "plan-r1.md").write_text(
        fill(plan_box.stub(), [finding()]), encoding="utf-8"
    )
    cfg = json.loads(plan_box.run.p("config.lock.json").read_text())
    cfg["time_zone"] = "Asia/Tokyo"
    plan_box.run.p("config.lock.json").write_text(json.dumps(cfg))
    code, line, _ = check(plan_box, capsys)
    assert code == 1 and "prepare qa again" in line


def test_check_qa_refuses_a_stub_whose_recorded_hashes_are_not_the_current_ones(
    plan_box, capsys
):
    plan_box.qa(capsys)
    plan_box.run.p("qa", "plan-r1.md").write_text(
        fill(plan_box.stub(), [finding()]), encoding="utf-8"
    )
    plan_map = plan_box.run.p("plan", "map.json")  # a plan file the plan hash covers
    original = plan_map.read_text(encoding="utf-8")
    plan_map.write_text(original + "\n", encoding="utf-8")
    code, line, _ = check(plan_box, capsys)
    assert code == 1 and "plan hash recorded in the stub differs" in line
    plan_map.write_text(original, encoding="utf-8")
    assert (
        check(plan_box, capsys)[0] == 0
    )  # the same stub passes once the plan is back as it was
    candidate = plan_box.run.p("qa", "candidate-plan-r1.md")
    candidate.write_text(candidate.read_text(encoding="utf-8") + "x", encoding="utf-8")
    code, line, _ = check(plan_box, capsys)
    assert code == 1 and "candidate hash recorded in the stub differs" in line


def test_a_second_failed_report_after_a_replacement_stops_the_wave(plan_box, capsys):
    plan_box.qa(capsys)
    plan_box.run.p("qa", "plan-r1.md").write_text(
        BAD["a fill marker left"][0](plan_box.stub()), encoding="utf-8"
    )
    assert (
        check(plan_box, capsys)[0] == 1
    )  # the first failure: replace the reviewer once
    assert plan_box.qa(capsys, "plan", "--rebuild")[0] == 0
    plan_box.run.p("qa", "plan-r1.md").write_text(
        BAD["a fill marker left"][0](plan_box.stub()), encoding="utf-8"
    )
    code, line, _ = check(plan_box, capsys)
    assert code == 4 and "E-ITER-WORKER-STALLED" in line


def test_the_targets_this_version_does_not_build_are_refused_by_check_qa(
    plan_box, capsys
):
    code, line, _ = check(plan_box, capsys, "handoffs")
    assert (
        code == 2 and "not-built" in line and "wave 8 not built in this version" in line
    )


# ---------------------------------------------------------------- prior lines against a ledger row
def second_round(box, capsys):
    review_round(box, capsys, [finding()])
    code, line, _ = box.qa(capsys)
    assert code == 0 and kv(line, "round") == "2"


def test_a_prior_line_open_needs_a_finding_anchored_in_that_rows_text(plan_box, capsys):
    second_round(plan_box, capsys)
    stub = plan_box.stub(2)
    prior = {"prior": "L1", "status": "open"}
    plan_box.run.p("qa", "plan-r2.md").write_text(
        fill(stub, [], [prior]), encoding="utf-8"
    )
    code, line, _ = check(plan_box, capsys)
    assert code == 1 and "no finding is anchored in that row's text" in line
    plan_box.run.p("qa", "plan-r2.md").write_text(
        fill(stub, [finding(fid="F2")], [prior]), encoding="utf-8"
    )
    assert (
        check(plan_box, capsys)[0] == 0
    )  # the same prior line beside its finding passes
    plan_box.run.p("qa", "plan-r2.md").write_text(
        fill(stub, [finding(fid="F2", anchor=ANCHOR2)], [prior]), encoding="utf-8"
    )
    assert (
        check(plan_box, capsys)[0] == 1
    )  # a finding anchored elsewhere does not back it


def test_a_prior_line_resolved_needs_no_finding_and_a_status_outside_the_three_is_refused(
    plan_box, capsys
):
    second_round(plan_box, capsys)
    stub = plan_box.stub(2)
    plan_box.run.p("qa", "plan-r2.md").write_text(
        fill(stub, [], [{"prior": "L1", "status": "resolved"}]), encoding="utf-8"
    )
    assert check(plan_box, capsys)[0] == 0
    plan_box.run.p("qa", "plan-r2.md").write_text(
        fill(stub, [], [{"prior": "L1", "status": "maybe"}]), encoding="utf-8"
    )
    assert check(plan_box, capsys)[0] == 1


# ---------------------------------------------------------------- the engine: a report with no findings block is not a review
def test_the_merge_refuses_a_report_with_no_findings_block_and_creates_no_ledger(
    plan_box, capsys
):
    plan_box.qa(capsys)
    stub = plan_box.stub()
    plan_box.run.p("qa", "plan-r1.md").write_text(
        fill(stub, []).replace("## Findings block", "## Notes"), encoding="utf-8"
    )
    res = merge(plan_box, 1)
    assert (
        res.exit_code != 0
        and "no reviewer produced a valid findings block" in res.output
    )
    assert not plan_box.run.p(ledger_of(plan_box)[0]).exists()
    plan_box.run.p("qa", "plan-r1.md").write_text(
        fill(stub, []), encoding="utf-8"
    )  # beside a report that has the block
    assert (
        merge(plan_box, 1).exit_code == 0
        and plan_box.run.p(ledger_of(plan_box)[0]).is_file()
    )


# ---------------------------------------------------------------- the fix map, `ledger revise` and what the next round does with the row
def revised(box, capsys):
    """Round 1 files a finding, a ruling names its row, the plan is rebuilt, round 2 is prepared and `ledger revise` takes the fix map."""
    review_round(box, capsys, [finding()])
    box.ruling("R9", "plan:L1", "the euro")
    plan = box.run.p("PLAN.md")
    plan.write_text(
        plan.read_text(encoding="utf-8").replace(
            ANCHOR, "WEB-12: fix the invoice total in euros, owner lou-sample"
        ),
        encoding="utf-8",
    )
    box.refresh(capsys)
    code, line, _ = box.qa(capsys)
    assert code == 0 and kv(line, "round") == "2", line
    res = engine_ledger_cmd(
        box,
        "revise",
        "--old",
        "qa/candidate-plan-r1.md",
        "--new",
        "qa/candidate-plan-r2.md",
        "--fixmap",
        "qa/plan-fixmap-2.md",
    )
    assert res.exit_code == 0, res.output
    return ledger_of(box)[1]


def test_the_fix_map_moves_the_applied_row_to_resolved_check_and_a_round_that_does_not_re_find_it_clears_it(
    plan_box, capsys
):
    ledger = revised(plan_box, capsys)
    assert ledger["rows"][0]["status"] == "resolved_check"
    assert (
        review.loop_state(plan_box.run, "plan")["blocking"][0]["status"]
        == "resolved_check"
    )  # it still counts until a round clears it
    plan_box.run.p("qa", "plan-r2.md").write_text(
        fill(plan_box.stub(2), []), encoding="utf-8"
    )
    assert check(plan_box, capsys)[0] == 0
    assert merge(plan_box, 2).exit_code == 0
    ledger = ledger_of(plan_box)[1]
    assert (
        ledger["rows"][0]["status"] == "resolved"
        and ledger["rounds"][-1]["verdict"] == "PASS"
    )
    assert (
        review.loop_state(plan_box.run, "plan")["state"] == "pass"
        and state.ends_9(plan_box.run)
        and review.ledger_gate(plan_box.run, "plan")
    )
    assert review.blocking_rows(plan_box.run) == []


def test_a_round_that_does_not_re_find_the_row_clears_it_whatever_its_prior_line_says(
    plan_box, capsys
):
    revised(plan_box, capsys)
    report = fill(
        plan_box.stub(2), [], [{"prior": "L1", "status": "open"}]
    )  # `check qa` would refuse this line; the engine must not be fooled by it
    plan_box.run.p("qa", "plan-r2.md").write_text(report, encoding="utf-8")
    assert check(plan_box, capsys)[0] == 1
    assert (
        merge(plan_box, 2).exit_code == 0
        and ledger_of(plan_box)[1]["rows"][0]["status"] == "resolved"
    )


def test_a_round_that_files_the_finding_again_keeps_the_row_open(plan_box, capsys):
    revised(plan_box, capsys)
    again = finding(
        fid="F2", anchor="WEB-12: fix the invoice total in euros, owner lou-sample"
    )
    plan_box.run.p("qa", "plan-r2.md").write_text(
        fill(plan_box.stub(2), [again]), encoding="utf-8"
    )
    assert check(plan_box, capsys)[0] == 0
    assert merge(plan_box, 2).exit_code == 0
    ledger = ledger_of(plan_box)[1]
    assert [r["status"] for r in ledger["rows"]] == ["regressed"] and ledger["rounds"][
        -1
    ]["verdict"] == "FAIL"
    assert review.loop_state(plan_box.run, "plan")[
        "state"
    ] == "revise" and not state.ends_9(plan_box.run)


# ---------------------------------------------------------------- the gates: PASS, accepted at the cap, blocked and stale
def test_a_clean_pass_holds_the_gate_and_is_never_recorded_as_accepted_at_the_cap(
    plan_box, capsys
):
    assert not state.ends_9(plan_box.run)  # no round yet
    review_round(plan_box, capsys, [])
    info = review.loop_state(plan_box.run, "plan")
    assert (
        info["state"] == "pass"
        and info["deferred"] == []
        and state.ends_9(plan_box.run)
    )
    assert (
        review.status_word(plan_box.run, "plan") == "PASS"
        and review.record_acceptance(plan_box.run, "plan") is False
    )
    assert "accepted at the cap" not in state.record_text(plan_box.run)
    assert engine_ledger_cmd(plan_box, "verdict").exit_code == 0


def test_every_open_decision_row_deferred_leaves_a_stored_pass_recorded_as_accepted_at_the_cap(
    plan_box, capsys
):
    review_round(plan_box, capsys, [finding(category="other")])
    assert review.loop_state(plan_box.run, "plan")[
        "state"
    ] == "revise" and not state.ends_9(plan_box.run)
    res = engine_ledger_cmd(
        plan_box,
        "defer",
        "--lid",
        "L1",
        "--reason",
        "approved: accept-findings plan:L1",
    )
    assert res.exit_code == 0, res.output
    assert (
        engine_ledger_cmd(plan_box, "verdict").exit_code == 0
    )  # the engine now stores PASS
    assert ledger_of(plan_box)[1]["rounds"][-1]["verdict"] == "PASS"
    info = review.loop_state(plan_box.run, "plan")
    assert (
        info["state"] == "accepted-at-cap"
        and info["deferred"] == ["L1"]
        and info["blocking"] == []
    )
    assert review.status_word(
        plan_box.run, "plan"
    ) == "accepted at the cap" and state.ends_9(plan_box.run)
    assert (
        review.record_acceptance(plan_box.run, "plan") is True
        and review.record_acceptance(plan_box.run, "plan") is False
    )
    lines = [
        ln
        for ln in state.record_text(plan_box.run).split("\n")
        if ln.startswith("accepted at the cap")
    ]
    assert len(lines) == 1 and "plan-" in lines[0] and "L1" in lines[0]
    review.refuse_while_blocking(plan_box.run)  # a deferred Decision row blocks nothing


def test_a_deferred_missing_requirement_row_is_never_a_pass(plan_box, capsys):
    review_round(plan_box, capsys, [finding()])
    assert (
        engine_ledger_cmd(
            plan_box, "defer", "--lid", "L1", "--reason", "wrongly accepted"
        ).exit_code
        == 0
    )  # the engine does not refuse by category
    assert ledger_of(plan_box)[1]["rounds"][-1]["verdict"] == "PASS"
    info = review.loop_state(plan_box.run, "plan")
    assert (
        info["state"] == "blocked"
        and info["blocking"][0]["category"] == "missing-requirement"
    )
    assert not review.ledger_gate(plan_box.run, "plan") and not state.ends_9(
        plan_box.run
    )
    with pytest.raises(qa.QaRefused) as ei:
        review.refuse_while_blocking(plan_box.run)
    assert (
        ei.value.code == "E-ITER-REVIEW-CAP"
        and ei.value.exit_code == 5
        and "plan:L1" in ei.value.message
    )


def test_a_row_whose_first_member_is_other_and_whose_later_member_is_safety_blocks_at_safety(
    plan_box, capsys
):
    review_round(plan_box, capsys, [finding(category="other")])
    code, line, _ = plan_box.qa(capsys)
    assert code == 0 and kv(line, "round") == "2"
    plan_box.run.p("qa", "plan-r2.md").write_text(
        fill(plan_box.stub(2), [finding(fid="F2", category="safety")]), encoding="utf-8"
    )
    assert check(plan_box, capsys)[0] == 0 and merge(plan_box, 2).exit_code == 0
    ledger = ledger_of(plan_box)[1]
    assert (
        [r["lid"] for r in ledger["rows"]] == ["L1"]
        and ledger["rows"][0]["category"] == "other"
        and len(ledger["rows"][0]["members"]) == 2
    )
    assert review.strictest(plan_box.run, ledger, ledger["rows"][0]) == "safety"
    assert [b["category"] for b in review.blocking_rows(plan_box.run)] == ["safety"]


def test_a_pass_is_stale_once_the_plan_or_the_candidate_changes_after_it(
    plan_box, capsys
):
    review_round(plan_box, capsys, [])
    assert state.ends_9(plan_box.run)
    plan = plan_box.run.p("PLAN.md")
    original = plan.read_text(encoding="utf-8")
    plan.write_text(original + "\n- WEB-13: a late edit\n", encoding="utf-8")
    assert review.loop_state(plan_box.run, "plan")[
        "state"
    ] == "stale" and not state.ends_9(plan_box.run)
    plan.write_text(original, encoding="utf-8")
    assert state.ends_9(plan_box.run)
    plan_box.ruling(
        "R7", "note"
    )  # a ruling changes the plan hash: no change after a PASS is exempt
    assert review.loop_state(plan_box.run, "plan")["state"] == "stale"


def test_the_links_loop_holds_its_gate_on_the_link_reports_alone(plan_box, capsys):
    link_box(plan_box)
    assert review_round(plan_box, capsys, [], target="links")["verdict"] == "PASS"
    assert review.loop_state(plan_box.run, "links")[
        "state"
    ] == "pass" and review.ledger_gate(plan_box.run, "links")
    plan = plan_box.run.p("PLAN.md")
    plan.write_text(
        plan.read_text(encoding="utf-8") + "\n- a later wave wrote this\n",
        encoding="utf-8",
    )  # later waves change the plan files, not the reviewed reports
    assert review.ledger_gate(plan_box.run, "links")
    report = plan_box.run.p("plan", "links", "links-01.md")
    report.write_text(
        report.read_text(encoding="utf-8").replace(
            "both touch billing", "they touch other things"
        ),
        encoding="utf-8",
    )
    assert not review.ledger_gate(plan_box.run, "links")


def test_wave_4_needs_the_links_ledger_when_slices_exist(plan_box, capsys, monkeypatch):
    monkeypatch.setattr(state, "links_repeat_safe", None)
    link_box(plan_box)
    plan_box.run.p("plan", "links", "slices.tsv").write_text("x", encoding="utf-8")
    state.write_receipt(plan_box.run, "check links", 4, "ok")
    state.write_receipt(plan_box.run, "apply links", 4, "ok")
    assert not state.ends_4(plan_box.run)
    review_round(plan_box, capsys, [], target="links")
    assert state.ends_4(plan_box.run)


# ---------------------------------------------------------------- the engine must be there
def test_a_missing_superclaude_stops_wave_0_with_the_review_engine_code(
    tmp_path, monkeypatch
):
    monkeypatch.setenv("PATH", str(tmp_path))
    with pytest.raises(intake.IntakeError) as ei:
        intake.check_review_engine()
    assert ei.value.code == "E-ITER-NO-REVIEW-ENGINE" and ei.value.exit_code == 2
