"""One full review loop through the real `superclaude review` commands (issue 1003, RP-6).

Review 1, a revision, review 2, a second revision, review 3, a third revision and an
escalation at review 4, with a count of the reviews that were started: there is no review 5.

Scope, stated plainly: this proves the script contract. The coordinator below is
this test's own code and obeys the exit codes of `review ledger verdict` (0 stop,
10 revise, 11 escalate); it does not prove that a model coordinator obeys escalation.
The reviewer reports and the reviser are stubs written by this test (no model call).
The round 2, round 3 and round 4 blockers deliberately sit outside the changed-hunk surface
that a real reviewer is limited to (Review Loop bullet 5 of the spec-panel command):
`review merge` and `review ledger` do not read that rule, so the exit codes depend only
on the ledger decision, REVISE below the cap and ESCALATE at it.
"""

from __future__ import annotations

import json
from pathlib import Path

from click.testing import CliRunner

from superclaude.cli.main import main

FIX = Path(__file__).parent / "fixtures"
SEEDED = (FIX / "seeded.md").read_text()
# Isolate the panel resolution from any local tier file.
TIERS = (
    Path(__file__).parents[2]
    / "src/superclaude/cli/review/data/review-tiers.default.json"
)

# The four anchors are sentences of seeded.md: A_S1 and A_S3 as in test_review_cli.py,
# A_S2 as in test_review_ledger.py.
A_S1 = "The worker retries a failed delivery up to 8 times with exponential backoff"
A_S2 = "the worker deletes all of its delivery-log rows immediately to save storage"
A_S3 = "logs the full request headers and the webhook's signing secret at INFO level"
A_S4 = "Each delivery attempt waits at most 10 seconds for a response"

# round -> (anchor, requirement ref): distinct refs keep the four findings four rows.
SCRIPT = {1: (A_S1, "FR-3"), 2: (A_S3, "FR-4"), 3: (A_S2, "FR-7"), 4: (A_S4, "FR-2")}
# The stub reviser rewrites the text the round-1, the round-2 and the round-3 blocker name.
REVISIONS = (
    (
        "up to 8 times with exponential backoff, doubling the delay after each attempt, and marks it `FAILED` after the ninth failed attempt",
        "at most 5 times as FR-3 states",
    ),
    (
        "logs the full request headers and the webhook's signing secret at INFO level so that support can reproduce the signature",
        "logs the request id and the attempt number at INFO level, never the signing secret",
    ),
    (
        "the worker deletes all of its delivery-log rows immediately to save storage",
        "the worker keeps its delivery-log rows for 30 days as FR-7 states",
    ),
)


def run(*args):
    return CliRunner().invoke(main, list(args))


def report(n, finding):
    return (
        f"review: {n} of 4\n\n## Findings block\n\n```findings-v1\n"
        + json.dumps(finding)
        + "\n```\n\nverdict: FAIL\n"
    )


def finding(fid, anchor, ref):
    return {
        "id": fid,
        "severity": "CRITICAL",
        "blocking": True,
        "category": "contradiction",
        "anchor": anchor,
        "refs": [ref],
        "claim": "wrong outcome",
    }


def drive_loop(tmp_path):
    """The coordinator of the Review Loop, reduced to what the commands decide."""
    ledger = tmp_path / "review" / "ledger.json"
    started = []  # (round, reviewer id): one entry per review that was started
    exit_codes = []
    reviser_runs = []
    merged = {}
    text = SEEDED
    n = 1
    while True:
        kind = "first" if n == 1 else "re-review"
        res = run(
            "review", "panel", "resolve", "--template", "@classic",
            "--env", "anthropic-only", "--tiers", str(TIERS),
            "--run-id", "e2e", "--kind", kind,
        )  # fmt: skip
        assert res.exit_code == 0, res.output
        reviewers = [r["reviewer_id"] for r in json.loads(res.output)["reviewers"]]
        doc = tmp_path / f"spec-r{n}.md"
        doc.write_text(text)
        anchor, ref = SCRIPT[n]
        report_args = []
        for rid in reviewers:
            started.append((n, rid))
            path = tmp_path / f"round{n}-{rid}.md"
            path.write_text(report(n, finding("F1", anchor, ref)))
            report_args += ["--report", f"{rid}={path}"]
        merged[n] = tmp_path / "review" / f"merged-r{n}.md"
        res = run(
            "review", "merge", "--ledger", str(ledger), "--doc", str(doc),
            "--round", str(n), *report_args, "--out", str(merged[n]),
        )  # fmt: skip
        assert res.exit_code == 0, res.output
        verdict = run("review", "ledger", "verdict", "--ledger", str(ledger))
        exit_codes.append(verdict.exit_code)
        if verdict.exit_code != 10:  # 0 PASS or 11 ESCALATE: the caller stops
            break
        # Exit 10: run the stub reviser on the ids of the Reviser brief, then start the next round.
        old, new = REVISIONS[len(reviser_runs)]
        revised = text.replace(old, new)
        assert revised != text
        revised_doc = tmp_path / f"spec-r{n}-revised.md"
        revised_doc.write_text(revised)
        lines = [
            json.dumps(
                {
                    "id": lid,
                    "action": "applied",
                    "reason": f"rewrote the changed hunk of the sentence that finding {lid} names",
                }
            )
            for lid in json.loads(verdict.output)["brief_ids"]
        ]
        fixmap = tmp_path / f"revise{n}.md"
        fixmap.write_text("## Fix map\n\n```fixmap-v1\n" + "\n".join(lines) + "\n```\n")
        res = run(
            "review", "ledger", "revise", "--ledger", str(ledger),
            "--old", str(doc), "--new", str(revised_doc), "--fixmap", str(fixmap),
        )  # fmt: skip
        assert res.exit_code == 0, res.output
        reviser_runs.append(n)
        text = revised
        n += 1
    return ledger, started, exit_codes, reviser_runs, merged


def test_review_loop_escalates_at_review_four_and_starts_no_review_five(tmp_path):
    ledger, started, exit_codes, reviser_runs, merged = drive_loop(tmp_path)

    # Review 1, revision, review 2, second revision, review 3, third revision, review 4 escalates.
    assert exit_codes == [10, 10, 10, 11]
    assert merged[4].read_text().splitlines()[0] == "review: 4 of 4"
    assert reviser_runs == [
        1,
        2,
        3,
    ]  # the reviser ran three times and not after review 4

    # The reviews that were started: the 4 of the first review, then 1 re-review each.
    rounds = [n for n, _ in started]
    assert rounds == [1, 1, 1, 1, 2, 3, 4]
    assert 5 not in rounds

    data = json.loads(ledger.read_text())
    assert len(data["rounds"]) == 4
    last = data["rounds"][-1]
    assert (last["verdict"], last["decision"]) == ("FAIL", "ESCALATE")
    status = {row["lid"]: row["status"] for row in data["rows"]}
    assert status == {
        "L1": "resolved",
        "L2": "resolved",
        "L3": "resolved",
        "L4": "open",
    }
    assert last["brief_ids"] == ["L4"]  # the open blocking row of the fourth review

    # The same decision through the CLI, as the caller reads it.
    res = run("review", "ledger", "verdict", "--ledger", str(ledger))
    assert res.exit_code == 11
    assert json.loads(res.output)["decision"] == "ESCALATE"


REPO = Path(__file__).resolve().parents[2]
WORKFLOW_SKILL = REPO / "src/superclaude/skills/sc-workflow-protocol/SKILL.md"
REFLECT_SKILL = REPO / "src/superclaude/skills/sc-reflect-protocol/SKILL.md"
WAVE4_CALL = "`/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md`"
DEPTH_CLAUSE = "when this run's depth is `quick`, the call also passes `--depth quick`"


def documented_path_problems(workflow_text, reflect_text):
    """What differs from the path of RP-4 section 5.1: workflow reaches reflect's default engine only."""
    sentences = [line for line in workflow_text.splitlines() if WAVE4_CALL in line]
    if len(sentences) != 1:
        return [f"expected one Wave 4 sentence with the call, found {len(sentences)}"]
    sentence = sentences[0]
    problems = []
    if "--t2-engine" in sentence:
        problems.append("the Wave 4 call text names --t2-engine")
    if "defaults for every other flag, no `--remediate`" not in sentence:
        problems.append("the Wave 4 sentence lost its defaults and no --remediate")
    if DEPTH_CLAUSE not in sentence:
        problems.append("the Wave 4 sentence lost its quick-depth forwarding")
    flags = [
        line for line in reflect_text.splitlines() if line.startswith("- `--t2-engine")
    ]
    if len(flags) != 1 or "(default `panel`;" not in flags[0]:
        problems.append(
            "the reflect --t2-engine flag line no longer says default panel"
        )
    return problems


def test_workflow_reaches_reflect_through_its_default_engine_only():
    workflow = WORKFLOW_SKILL.read_text(encoding="utf-8")
    reflect = REFLECT_SKILL.read_text(encoding="utf-8")
    assert documented_path_problems(workflow, reflect) == []

    # Scratch copies of the text (the skill files are never edited): each change of the path is caught.
    end = workflow.index(WAVE4_CALL) + len(WAVE4_CALL)
    with_engine = workflow[:end] + " --t2-engine panel" + workflow[end:]
    assert documented_path_problems(with_engine, reflect) == [
        "the Wave 4 call text names --t2-engine"
    ]
    no_depth = workflow.replace(
        DEPTH_CLAUSE, "when this run's depth is `quick`, nothing changes"
    )
    assert documented_path_problems(no_depth, reflect) == [
        "the Wave 4 sentence lost its quick-depth forwarding"
    ]
    shadow = reflect.replace("(default `panel`;", "(default `shadow`;")
    assert documented_path_problems(workflow, shadow) == [
        "the reflect --t2-engine flag line no longer says default panel"
    ]
