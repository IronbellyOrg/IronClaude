1c70bbad58b4a6d6776ac563c267d45142e46067
Review one task for spec compliance.

Task brief: ## Task 4: Write the three-round loop test that drives the real review commands and counts reviews

Create `tests/review/test_review_loop_end_to_end.py`. Reuse, by copying the few lines needed and not importing across test modules: `run`, `report` and `finding` and the anchors `A_S1` and `A_S3` from `tests/review/test_review_cli.py`, the anchor `A_S2` from `tests/review/test_review_ledger.py` (line 18; `test_review_cli.py` does not define it), and the fixture `tests/review/fixtures/seeded.md`. No live model, no network. The test runs in `tmp_path`.

The test holds a small coordinator function that does what the Review Loop says a coordinator does, and nothing else:
- Resolve the reviewers of each round with `review panel resolve --template @classic --env anthropic-only --run-id e2e` (add `--kind re-review` for rounds 2 and 3), and count one started review per resolved reviewer in a list named for that purpose. A scripted stub supplies each reviewer's report text.
- Merge the round with `review merge --ledger <ledger> --doc <doc> --round <n> --report <id>=<path> --out <merged>`, then run `review ledger verdict --ledger <ledger>` and obey its exit code: 0 stop, 10 run the stub reviser and `review ledger revise --ledger --old --new --fixmap`, then start the next round, 11 stop and never start another review or revision.
- The stub reviser edits the document with `str.replace` and writes a `fixmap-v1` block whose applied line names the changed hunk.

Script: round 1 reports one blocking finding on `A_S1`; revision 1 rewrites that text; round 2 reports one new blocking finding on `A_S3`; revision 2 rewrites that text; round 3 reports one new blocking finding on `A_S2` (text neither revision touched), so the loop ends at the cap. The stub reports are fixtures, not realistic reviewer output: the round 2 and round 3 blockers deliberately sit outside the changed-hunk surface that a real reviewer is limited to (Review Loop bullet 5 of `src/superclaude/commands/spec-panel.md`: a finding outside the surface is never blocking). `review merge` and `review ledger` do not read that surface rule (a Grep of `src/superclaude/cli/review` for it finds no match), so the exit codes depend only on the ledger decision: REVISE below the cap, ESCALATE at it (`_decision` in `src/superclaude/cli/review/ledger.py`). The test therefore proves the script contract, not that a model coordinator obeys escalation; say so in a one-line comment at the top of the test file.

Acceptance criteria:
- The sequence of `review ledger verdict` exit codes is exactly 10, 10, 11, and the merged report written for round 3 starts with `review: 3 of 3`.
- The list of started reviews holds the 4 reviewers of round 1, 1 of round 2 and 1 of round 3, and no entry for a round 4; the ledger file holds exactly 3 rounds; the stub reviser ran exactly twice, and not after round 3.
- After the loop the ledger decision is `ESCALATE`, the `brief_ids` of round 3 name the open blocking row, and the status of the row for the first finding is `resolved` (cleared by the round that no longer reports it).
- `uv run pytest tests/review/test_review_loop_end_to_end.py -q` exits 0 in under 10 seconds, the file contains no call to a model or to `subprocess`, and it does not import `superclaude` internals other than `superclaude.cli.main`.
- If a count above cannot be proved without editing `src/superclaude/cli/review/` or another file outside the allowed list, the task stops, no production file is edited, and the need is passed to Task 6.

AC ids:
T4.AC1: The sequence of `review ledger verdict` exit codes is exactly 10, 10, 11, and the merged report written for round 3 starts with `review: 3 of 3`.
T4.AC2: The list of started reviews holds the 4 reviewers of round 1, 1 of round 2 and 1 of round 3, and no entry for a round 4; the ledger file holds exactly 3 rounds; the stub reviser ran exactly twice, and not after round 3.
T4.AC3: After the loop the ledger decision is `ESCALATE`, the `brief_ids` of round 3 name the open blocking row, and the status of the row for the first finding is `resolved` (cleared by the round that no longer reports it).
T4.AC4: `uv run pytest tests/review/test_review_loop_end_to_end.py -q` exits 0 in under 10 seconds, the file contains no call to a model or to `subprocess`, and it does not import `superclaude` internals other than `superclaude.cli.main`.
T4.AC5: If a count above cannot be proved without editing `src/superclaude/cli/review/` or another file outside the allowed list, the task stops, no production file is edited, and the need is passed to Task 6.
Global constraints: ## Constraints

- Do exactly what the accuracy check in `.dev/issues/1003/accuracy-check.md` says remains: the shared prompt file and the one loop test. Do not redo the command-file fold of pull request 1048: leave `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` unchanged.
- Allowed files: `src/superclaude/rules/prompts/document_review_loop_prompts.md`, its tracked byte copy `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`, the new `tests/review/test_review_loop_end_to_end.py`, the existing `tests/skills/test_spec_panel_review_loop.py`, and this package. The plugin prompt copy is not on the issue's allowed list; it is included because `tests/skills/test_review_brief_placement.py` (`test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it`) requires it to be byte-equal to the source copy, so editing only the source copy breaks that test. Record this addition in the evidence file of Task 6.
- Prose only for the prompt file: keep the cap (2 fix cycles, 3 reviews), the grading rules, the findings-v1 and fixmap-v1 formats and the review-panel paragraph as they are. Port nothing from stoprule or the archived diffgate program.
- Do not change the review engine (`src/superclaude/cli/review/`), the reflect contract 1.9.0 stable fields, the tier file or the panel templates. If the no-fourth-review proof needs a production edit outside the allowed files, stop that task, write the need into the evidence file of Task 6 for the pull request body, and do not widen the scope.
- A brief inside the prompt file is a single quoted line that may hold no double quote character (`tests/skills/test_review_prompt_overrides.py` matches it with the pattern `- <label>: "([^"]+)"`), and it may not use quota, any-severity-FAIL, assume-defects or apply-all wording.
- The prompt file may not contain the text `src/superclaude` (`tests/review/test_review_rules_text.py`).
- Never stage anything under `.claude/`; `make sync-dev` output there is not a deliverable.
- Run Python through `uv run`. Changed-line budget for the whole change: under 400 lines (an estimate to check in Task 6, not a verified size).
Start sha: 1c70bbad58b4a6d6776ac563c267d45142e46067
Diff against the start snapshot: 

--- new untracked file .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/artifacts/t4-checks.log (full contents) ---
# T4 acceptance checks (task-owned evidence)
$ uv run pytest tests/review/test_review_loop_end_to_end.py -q   (with timing)
============================== 1 passed in 0.35s ===============================
real	0m0.715s
exit-code assertion: 148  round-3 header assertion: 149  started-review assertion: 154  no-round-4 assertion: 155
reviser-ran-twice assertion line: 150  ledger-rounds assertion line: 158  ESCALATE assertion line: 160  row-status assertion line: 162  brief_ids assertion line: 163
occurrences of 'subprocess' in the test file: 0
occurrences of a model call word (anthropic, openai, claude -p) in the test file: 0
import lines of the test file:
16:from __future__ import annotations
18:import json
19:from pathlib import Path
21:from click.testing import CliRunner
23:from superclaude.cli.main import main
$ uv run ruff check and ruff format --check on the test file
All checks passed!
1 file already formatted
# negative control by hand: a coordinator that ignores exit 11 (stops only on exit 0) must start a fourth review and break the test
1
E   IndexError: tuple index out of range
FAILED tests/review/test_review_loop_end_to_end.py::test_review_loop_escalates_at_review_three_and_starts_no_review_four
============================== 1 failed in 0.41s ===============================
restored: test file byte-equal to the backup
============================== 1 passed in 0.38s ===============================
$ git diff --stat HEAD -- src/superclaude/cli/review   (empty output means the review engine is unchanged)
(end of the review engine diff output)
$ git status --short -- src plugins tests
?? tests/review/test_review_loop_end_to_end.py

--- new untracked file tests/review/test_review_loop_end_to_end.py (full contents) ---
"""One full review loop through the real `superclaude review` commands (issue 1003, RP-6).

Review 1, a revision, review 2, a second revision and an escalation at review 3,
with a count of the reviews that were started: there is no review 4.

Scope, stated plainly: this proves the script contract. The coordinator below is
this test's own code and obeys the exit codes of `review ledger verdict` (0 stop,
10 revise, 11 escalate); it does not prove that a model coordinator obeys escalation.
The reviewer reports and the reviser are stubs written by this test (no model call).
The round 2 and round 3 blockers deliberately sit outside the changed-hunk surface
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

# The three anchors are sentences of seeded.md: A_S1 and A_S3 as in test_review_cli.py,
# A_S2 as in test_review_ledger.py.
A_S1 = "The worker retries a failed delivery up to 8 times with exponential backoff"
A_S2 = "the worker deletes all of its delivery-log rows immediately to save storage"
A_S3 = "logs the full request headers and the webhook's signing secret at INFO level"

# round -> (anchor, requirement ref): distinct refs keep the three findings three rows.
SCRIPT = {1: (A_S1, "FR-3"), 2: (A_S3, "FR-4"), 3: (A_S2, "FR-7")}
# The stub reviser rewrites the text the round-1 and the round-2 blocker name.
REVISIONS = (
    (
        "up to 8 times with exponential backoff, doubling the delay after each attempt, and marks it `FAILED` after the ninth failed attempt",
        "at most 5 times as FR-3 states",
    ),
    (
        "logs the full request headers and the webhook's signing secret at INFO level so that support can reproduce the signature",
        "logs the request id and the attempt number at INFO level, never the signing secret",
    ),
)


def run(*args):
    return CliRunner().invoke(main, list(args))


def report(n, finding):
    return (
        f"review: {n} of 3\n\n## Findings block\n\n```findings-v1\n"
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


def test_review_loop_escalates_at_review_three_and_starts_no_review_four(tmp_path):
    ledger, started, exit_codes, reviser_runs, merged = drive_loop(tmp_path)

    # Review 1, revision, review 2, second revision, review 3 escalates.
    assert exit_codes == [10, 10, 11]
    assert merged[3].read_text().splitlines()[0] == "review: 3 of 3"
    assert reviser_runs == [1, 2]  # the reviser ran twice and not after review 3

    # The reviews that were started: the 4 of the first review, 1 re-review, 1 re-review.
    rounds = [n for n, _ in started]
    assert rounds == [1, 1, 1, 1, 2, 3]
    assert 4 not in rounds

    data = json.loads(ledger.read_text())
    assert len(data["rounds"]) == 3
    last = data["rounds"][-1]
    assert (last["verdict"], last["decision"]) == ("FAIL", "ESCALATE")
    status = {row["lid"]: row["status"] for row in data["rows"]}
    assert status == {"L1": "resolved", "L2": "resolved", "L3": "open"}
    assert last["brief_ids"] == ["L3"]  # the open blocking row of the third review

    # The same decision through the CLI, as the caller reads it.
    res = run("review", "ledger", "verdict", "--ledger", str(ledger))
    assert res.exit_code == 11
    assert json.loads(res.output)["decision"] == "ESCALATE"


Codegraph context
index_state: stale
checked_at: 2026-12-02T13:10:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1003
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1003
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep and Read floor: no dependent outside the touched set was found that the diff leaves unreached (documentation and test-pin files only; the pin tests tests/review/test_review_rules_text.py, tests/skills/test_review_prompt_overrides.py, tests/skills/test_review_brief_placement.py read the prompt file).

Evidence index (where each AC outcome shows in the task-owned evidence log; a location aid for citations, not a claim; check it against the log itself):
T4.AC1: exit-code and header assertions at tests/review/test_review_loop_end_to_end.py:148-149; the run at ./artifacts/t4-checks.log:3,5
T4.AC2: started-review, reviser and ledger-round assertions at ./artifacts/t4-checks.log:5-6
T4.AC3: ESCALATE, row status and brief_ids assertions at ./artifacts/t4-checks.log:5-6
T4.AC4: timing, subprocess and model-call counts and imports at ./artifacts/t4-checks.log:3-4,7-17
T4.AC5: review engine unchanged at ./artifacts/t4-checks.log:25-26; negative control at ./artifacts/t4-checks.log:18-24

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
