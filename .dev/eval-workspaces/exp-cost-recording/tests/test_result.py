"""The result file built from the two frozen studies (issue 1666, part 10)."""

import json

import builders as b
import pytest
import test_eligibility as made
from expcost import eligibility, result, verdict

TODO = f".dev/tasks/to-do/{result.WALK}/artifacts"
RULE_TODO = f".dev/tasks/to-do/{result.RULE}/artifacts"
QUOTES = ["issue-body.md:52", "parts/05-cut1-state-file.md:7"]


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))


def pass_rules(keys):
    blocks = "".join(f"> rule text {n}\n> (`.dev/issues/1666/{key}`)\n\n" for n, key in enumerate(keys))
    owner = 'Owner answer to that question, word for word: "{}". So.\n\n'
    return "# rules\n\n" + blocks + owner.format("A8 - part 06 -list price decides") + owner.format("Part 09 - baseline")


def study(tmp_path, monkeypatch, keys=QUOTES):
    """A made-up walked, frozen and scored study, laid out as the real one is after both packages were archived."""
    root, private = tmp_path / "repo", tmp_path / "private"
    done = root / ".dev/tasks/done"
    build = tmp_path / "build"
    for number in range(1, 12):
        made.make(build, number)
    made.make(build, 12, total=(4, 100, 0, 4))  # 25% short of the client's new input, no cached read recorded
    made.make(build, 0, sid="left-session")  # oldest, never reached
    made.make(build, 13, record=False)  # rejected: no-record
    left = made.make(build, 14)  # left out by name
    done.parent.mkdir(parents=True)
    (build / "done").rename(done)
    monkeypatch.chdir(root)
    eligibility.walk(done, build / "projects", private, leave_out_names=[left, "TASK-WF-not-there-1"],
                     leave_out_ids=["left-session"])
    issue = root / ".dev/issues/1666"
    issue.mkdir(parents=True)
    criteria = "".join(f"- [ ] criterion {n}\n" for n in range(1, 6))
    (issue / "issue-body.md").write_text("- Recorder: within 1% of the session total.\n\n" + criteria)
    for folder in (TODO, RULE_TODO):
        (root / folder).mkdir(parents=True)
    (root / TODO / "pass-rules.md").write_text(pass_rules(keys))
    (root / RULE_TODO / "pass-rule.md").write_text("## The rule\n\nEach session is checked.\n\n## Limits\n\n- A small loss passes.\n")
    verdict.freeze(private, f"{TODO}/freeze.md", [f"{TODO}/pass-rules.md", ".dev/issues/1666/issue-body.md"])
    verdict.score(private, f"{TODO}/freeze.md", f"{TODO}/verdict.md")
    rule_file = f"{RULE_TODO}/pass-rule.md"
    (root / RULE_TODO / "freeze.md").write_text(f"| File | sha256 |\n|---|---|\n| `{rule_file}` | {eligibility.sha256(rule_file)} |\n")
    for package in (result.WALK, result.RULE):
        (root / ".dev/tasks/to-do" / package).rename(done / package)
    (tmp_path / "tests.md").write_text("result: pass\n")
    return root, private


def build(tmp_path, root, private):
    out = tmp_path / "result.md"
    code = result.main([str(root), str(private), str(tmp_path / "tests.md"), str(out)])
    return code, out


def walked_file(root, name):
    return root / ".dev/tasks/done" / result.WALK / "artifacts" / name


def test_the_made_up_study_reports_fail_five_not_run_the_spread_and_both_1_percent_figures(tmp_path, monkeypatch):
    root, private = study(tmp_path, monkeypatch)
    code, out = build(tmp_path, root, private)
    assert code == 0 and "- No saved log of the two studies is over 1000 lines." in out.read_text()
    out.unlink()
    log = root / ".dev/evidence" / result.WALK / "long.log"
    log.parent.mkdir(parents=True)
    log.write_text("line\n" * 1001)
    code, out = build(tmp_path, root, private)
    text = out.read_text()
    assert code == 0
    assert "| new input | 3 | 3 | 4 | 25.00 |" in text  # summed over models, two decimals
    assert "| owner answer | A8 - part 06 -list price decides | not run |" in text
    assert "| owner answer | Part 09 - baseline | not run |" in text
    assert "`.dev/issues/1666/issue-body.md`, sha256 " in text
    assert f"- log `.dev/evidence/{result.WALK}/long.log`, sha256 " in text
    assert "| criterion 5 | met |" in text and "| Each session is checked. | applied |" in text
    assert "- A small loss passes." in text and "0 packages were rejected as `recent`" in text
    assert f"| {made.name(12)} | 10 | " in text  # elapsed seconds of the task rows
    assert "| Recorder | FAIL |" in text
    assert "## In plain words" in text and "the recorder is FAIL (1 of 12 sessions failed)" in text
    assert f"| issue-body.md:52 | rule text 0 | applied | {result.OUTCOMES['issue-body.md:52'][1]} |" in text
    assert f"| parts/05-cut1-state-file.md:7 | rule text 1 | not run | {result.CUT} |" in text
    assert "| TASK-WF-not-there-1 | left out on purpose: work of issue 1666; never a candidate, " in text
    assert "2 named files" not in text and "3 named files, `walk.json` and 12 copies" in text
    assert ("\n- Why the saved files fall short of the client's total was looked into on three earlier sessions "
            "only (exploration.md of `TASK-WF-exploreRecorderG-20261227-070122`): every gap found there stayed "
            "unexplained. It was not examined on these 12 packages.\n") in text
    for saving in result.SAVINGS:
        assert f"| {saving} | not run | {result.CUT} |" in text
    assert "| new input, T | 3 | 3 | 4 |" in text  # lowest, middle, highest over the 12
    assert "| new input, shortfall % | 0.00 | 0.00 | 25.00 |" in text
    assert "| elapsed seconds | 10 | 10 | 10 |" in text and "| working seconds | 0 | 0 | 0 |" in text
    record_hash = eligibility.sha256(root / ".dev/tasks/done" / made.name(12) / "progress.md")
    assert f"| {made.name(12)} | 10 | 0 | no | {record_hash} |" in text
    assert ("| Recorder | FAIL | 1 of 12 sessions short of the client's total by more than 3%, judged per model and "
            "token kind |") in text
    assert "What each answer does: No answer needed." in text and "Background: the recorder adds up" in text
    assert "Built by `expcost/result.py` from the frozen studies. Token figures are those of the verdict file." in text
    verdict_hash = eligibility.sha256(root / ".dev/tasks/done" / result.WALK / "artifacts/verdict.md")
    assert f"sha256 of the verdict file, which was written after the freeze: {verdict_hash}." in text
    assert "had been written in the last hour." in text and "before the 12th was accepted" in text
    assert f"| {made.name(12)} | s12 | fail | model-a | T | 4 | 100 | 0 | 4 |" in text  # copied per-model row
    failed = text.split("## Failed runs")[1].split("## Every line")[0]
    assert f"| {made.name(12)} | s12 | model-a tokens_in: " in failed
    assert text.index("## Left-out runs") < text.index("## Failed runs")
    assert all(f"- {line}" in text for line in result.NAMED_LIMITS)
    assert "- 0 of the 12 packages are issue summaries" in text
    artifacts = root / ".dev/tasks/done" / result.WALK / "artifacts"
    assert f"`walk.json`, sha256 {eligibility.sha256(private / 'walk.json')}." in text
    assert "- 12 copied session files;" in text and eligibility.sha256(artifacts / "freeze.md") in text
    assert eligibility.sha256(root / ".dev/tasks/done" / made.name(12) / "progress.md") in text
    assert "task rows only" in text and "decide nothing" in text
    for n, mark in enumerate(("not met", "met", "met", "not met", "met"), 1):
        assert f"| criterion {n} | {mark} |" in text
    assert "| criterion 1 | not met | the plan files, the recorder rule, code and inputs were hashed" in text
    assert ("### The issue's 1% line for the recorder (issue-body.md:1), replaced by the 3% rule\n\n"
            "> Recorder: within 1% of the session total.\n\n"
            "Measured, two ways: package total within 1% in 11 of 12 (cached reads are 57% of all tokens and "
            "dominate that sum); worst single model and token kind within 1% in 11 of 12, the largest such "
            "shortfall being 100.00%.\n") in text
    assert f"| {made.name(14)} | left out on purpose" in text and "| left-session | left out on purpose" in text
    assert "no-record" in text and "every saved hash still matches" in text
    assert b.MARKER not in text


def test_seconds_are_those_of_task_rows_only():
    rows = [
        {"kind": "task", "wall_s": 10.0, "work_s": 4.0},
        {"kind": "round", "wall_s": 10.0, "work_s": 4.0},
        {"kind": "review", "wall_s": 7.0, "work_s": 7.0},
        {"kind": "outside", "wall_s": 3.0, "work_s": 3.0, "incomplete": True},
    ]
    assert result.seconds(rows) == (10.0, 4.0, True)


def refused(tmp_path, root, private, capsys, word):
    code, out = build(tmp_path, root, private)
    assert code == 1 and not out.exists()
    assert word in capsys.readouterr().out


def test_a_missing_verdict_file_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    walked_file(root, "verdict.md").unlink()
    refused(tmp_path, root, private, capsys, "verdict")


def test_a_session_absent_from_the_verdict_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    path = walked_file(root, "verdict.md")
    path.write_text("\n".join(line for line in path.read_text().splitlines() if "| s5 |" not in line))
    refused(tmp_path, root, private, capsys, "sessions")


def test_a_session_without_token_figures_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    path = walked_file(root, "verdict.md")
    lines = [line for line in path.read_text().splitlines() if "| s5 |" not in line or not line.startswith("| ")]
    at = next(n for n, line in enumerate(lines) if "| s4 |" in line)
    lines.insert(at, f"| {made.name(5)} | s5 | fail | - | - | - | - | - | - |")
    path.write_text("\n".join(lines))
    refused(tmp_path, root, private, capsys, "no token figures")


def test_a_quote_left_open_at_the_end_of_the_rules_is_refused():
    with pytest.raises(result.Refused):
        result._quoted("text\n> a rule with no source\n")


def test_the_recent_limit_states_how_many_were_never_checked():
    assert "the other 38 were never checked" in result._recent_limit(41)
    assert "checked" not in result._recent_limit(0)


def test_a_quoted_line_without_an_outcome_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch, keys=[*QUOTES, "parts/99-new.md:1"])
    refused(tmp_path, root, private, capsys, "no outcome")


def test_a_not_run_outcome_without_a_reason_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    monkeypatch.setitem(result.OUTCOMES, "parts/05-cut1-state-file.md:7", ("not run", ""))
    refused(tmp_path, root, private, capsys, "no reason")


@pytest.mark.parametrize("change", ["frozen", "extra", "missing", "walk"])
def test_a_difference_from_a_freeze_is_refused(tmp_path, monkeypatch, capsys, change):
    root, private = study(tmp_path, monkeypatch)
    copy = sorted((private / "copies").rglob("*.jsonl"))[0]
    if change == "frozen":
        walked_file(root, "pass-rules.md").write_text(pass_rules(QUOTES) + "more\n")
    elif change == "extra":
        (copy.parent / "extra.jsonl").write_text("{}\n")
    elif change == "missing":
        copy.unlink()
    else:
        walk = json.loads((private / "walk.json").read_text())
        (private / "walk.json").write_text(json.dumps(walk, indent=3))
    refused(tmp_path, root, private, capsys, "differs from a freeze")


def test_a_failing_test_summary_is_refused(tmp_path, monkeypatch, capsys):
    root, private = study(tmp_path, monkeypatch)
    (tmp_path / "tests.md").write_text("result: fail\n")
    refused(tmp_path, root, private, capsys, "test summary")
