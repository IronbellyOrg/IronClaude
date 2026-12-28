"""Tests for the step scripts of the finding follow-ups experiment (issue 1674, part 7).

A made-up repository with three packages (stage 1, stage 2, trial), a made-up snapshot and made-up session records.
"""

import json
import pathlib
import re

import drafts
import issues
import pytest
import score
import steps
from test_answer import issue, new_repo
from test_collect import record, said, text, tool
from test_notes import npath, save
from test_score import HIT, call, found, full, last

HERE = pathlib.Path(__file__).resolve().parent
RULE = json.loads((HERE / "pass-rule.json").read_text(encoding="utf-8"))
# the same words on the same line of the same file: the finding of pB joins the group of the one of pA
WORDS = "src/a.py:3 the retry counter is never reset between calls"
ROLES = {"pA": "stage1", "pB": "stage2", "pC": "pilot"}


@pytest.fixture
def world(tmp_path, monkeypatch):
    repo = new_repo(tmp_path)
    notes = {npath(name): f"{'0' * 40}\nF1.1 note {WORDS if name != 'pC' else 'src/b.py:1 another thing entirely'}\n"
             for name in ROLES}
    pool = save(repo, {"src/a.py": "a = 1\nb = 2\nc = 3\n", "src/b.py": "d = 4\n", **notes})
    folder = tmp_path / "exp"
    folder.mkdir()
    (folder / "pass-rule.json").write_text(json.dumps(dict(RULE, pool_commit=pool)), encoding="utf-8")
    cases = {"packages": [{"package": name, "role": role, "kept": [f"{name}/T1:2"]} for name, role in ROLES.items()]}
    (folder / "cases.json").write_text(json.dumps(cases), encoding="utf-8")
    issues.write_snapshot([issue(1)], folder / "local" / "issues")
    monkeypatch.setattr(steps, "HERE", folder)
    monkeypatch.setattr(steps, "REPO", repo)
    monkeypatch.setattr(steps, "EXPORT", tmp_path / "export")
    return folder


def rows(folder, kind, stage="1"):
    path = folder / "local" / "rows" / f"{kind}-{stage}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


def packet(folder, name):
    return folder / "local" / "packets" / f"answer-{name}.md"


def reply(name, **more):
    item = {"finding_id": f"{name}/T1:2", "answer": "put off", "reason": "missing: a reset", "quote": WORDS,
            "problem": "the counter is never reset", "consequence": "a second call stops early", **more}
    return json.dumps({"answers": [item]})


def saved(folder, name, words=None, extra=(), model="claude-sonnet-5-6"):
    """A made-up session record of the answering call of one package: it reads its packet, then replies."""
    read = said("m1", tool("Read", file_path=str(packet(folder, name))), model=model)
    lines = [read, *extra, said("m2", text(reply(name) if words is None else words), model=model)]
    return record(folder.parent, *lines, name=f"record-{name}.jsonl")


def answered(folder, name, stage="1", **more):
    """The hand steps of one package as far as its usage row; freeze.json stands for a freeze that holds."""
    steps.answer_packets(stage)
    if stage != "trial":
        (folder / "freeze.json").write_text("{}", encoding="utf-8")
    steps.collect(stage, "answer", str(packet(folder, name)), str(saved(folder, name, **more)))


@pytest.fixture
def holds(monkeypatch):
    monkeypatch.setattr(steps.freezer, "check", lambda *args, **more: "")


def tree(folder):
    return {str(path.relative_to(folder)): path.read_bytes() for path in folder.rglob("*") if path.is_file()}


# --- Task 4: the answering half ------------------------------------------------


def test_the_answering_steps_run_one_after_the_other(world, holds):
    for stage, name in (("1", "pA"), ("2", "pB")):
        answered(world, name, stage)
        steps.check_answers(stage)
        assert [row["finding_id"] for row in rows(world, "answers", stage)] == [f"{name}/T1:2"]
        assert [row["status"] for row in rows(world, "usage", stage)] == ["valid"]
        assert rows(world, "usage", stage)[0]["call_id"] == f"answer-answer-{name}"
    [draft] = rows(world, "drafts")
    assert (world / "local" / "drafts" / "1" / f"{draft['draft_id']}.md").is_file()
    # the stage 2 finding matches the stage 1 group: that id, no second draft, and a folder of its own
    assert rows(world, "answers", "2")[0]["group_id"] == "pA/T1:2" and rows(world, "drafts", "2") == []
    assert list((world / "local" / "drafts" / "2").iterdir()) == []
    both = rows(world, "answers") + rows(world, "answers", "2")
    [group], _ = drafts.join(both, steps._findings("1") + steps._findings("2"))
    assert group["not_rated"] == ["pB/T1:2"]


def test_a_second_call_is_skipped_and_changes_no_file(world, holds, capsys):
    answered(world, "pA")
    steps.check_answers("1")
    before = tree(world)
    capsys.readouterr()
    steps.answer_packets("1")
    steps.collect("1", "answer", str(packet(world, "pA")), str(saved(world, "pA", words="other")))
    steps.check_answers("1")
    assert capsys.readouterr().out.count("skipped") == 3
    assert {**tree(world), "record": 0} == {**before, "record": 0} and len(rows(world, "usage")) == 1


def test_a_call_that_returned_nothing_or_left_no_record(world, holds):
    answered(world, "pA", words="")
    steps.collect("1", "answer", str(packet(world, "pA")), str(saved(world, "pA", words="")))
    assert [row["status"] for row in rows(world, "usage")] == ["failed:no reply"]
    steps.answer_packets("trial")
    steps.collect("trial", "answer", str(packet(world, "pC")), "none")
    [row] = rows(world, "usage", "trial")
    assert (row["status"], row["input_tokens"], row["output_tokens"], row["first_ts"], row["last_ts"]) == (
        "failed:no record", "missing", "missing", "", "")
    assert not (world / "local" / "replies" / "answer-answer-pC.json").exists()


def test_a_record_path_that_does_not_exist_stops_and_writes_nothing(world, holds):
    steps.answer_packets("trial")
    before = tree(world)
    with pytest.raises(OSError):
        steps.collect("trial", "answer", str(packet(world, "pC")), str(world / "no-record.jsonl"))
    assert tree(world) == before


def test_a_relative_packet_path_finds_no_leak(world, holds, monkeypatch):
    steps.answer_packets("trial")
    path = saved(world, "pC")
    monkeypatch.chdir(world)
    steps.collect("trial", "answer", "local/packets/answer-pC.md", str(path))
    assert rows(world, "usage", "trial")[0]["status"] == "valid"


def test_a_typed_packet_path_outside_the_packet_folder_is_a_leak(world, holds):
    steps.answer_packets("trial")
    outside = world.parent / "answer-pC.md"
    outside.write_text("x", encoding="utf-8")
    path = record(world.parent, said("m1", tool("Read", file_path=str(outside))), said("m2", text(reply("pC"))))
    steps.collect("trial", "answer", str(outside), str(path))
    assert rows(world, "usage", "trial")[0]["status"] == "failed:leak outside the export"


def fail_the_rename(monkeypatch, name):
    """The rename of the part file of `name` fails."""
    real = pathlib.Path.replace

    def replace(self, target):
        if pathlib.Path(target).name == name:
            raise OSError("injected")
        return real(self, target)

    monkeypatch.setattr(pathlib.Path, "replace", replace)


@pytest.mark.parametrize("step, last", [("answer_packets", "answer-pA.md"), ("collect", "usage-1.json"),
                                        ("collect", "answer-answer-pA.json"), ("check_answers", "answers-1.json")])
def test_an_interrupted_step_leaves_no_part_file_and_no_output(world, holds, monkeypatch, step, last):
    calls = {"answer_packets": lambda: steps.answer_packets("1"),
             "collect": lambda: steps.collect("1", "answer", str(packet(world, "pA")), str(saved(world, "pA"))),
             "check_answers": lambda: steps.check_answers("1")}
    if step == "collect":
        steps.answer_packets("1")
        (world / "freeze.json").write_text("{}", encoding="utf-8")
    if step == "check_answers":
        answered(world, "pA")
    with monkeypatch.context() as patch:
        fail_the_rename(patch, last)
        with pytest.raises(OSError, match="injected"):
            calls[step]()
    assert not list(world.rglob("*.part"))
    if step == "answer_packets":
        assert not packet(world, "pA").exists()
    elif step == "collect":
        assert rows(world, "usage") == []
    else:
        assert not rows(world, "answers") and not rows(world, "drafts") and not list(world.rglob("D-*"))
    calls[step]()  # and the step can be run again


GUARDED = {"answer_packets": ("1",), "collect": ("1", "answer", "p.md", "none"), "check_answers": ("1",),
           "reader_packets": ("1",), "check_packets": ("1",), "decide": (), "score": ()}


@pytest.mark.parametrize("step", GUARDED)
def test_a_freeze_that_no_longer_holds_stops_the_step(world, step):
    (world / "freeze.json").write_text(json.dumps({"files": {"cases.json": "0"}}), encoding="utf-8")
    before = tree(world)
    with pytest.raises(SystemExit, match="cases.json"):
        getattr(steps, step)(*GUARDED[step])
    assert tree(world) == before


@pytest.mark.parametrize("stage", ["1", "2"])
def test_a_scored_collect_needs_a_freeze(world, stage):
    with pytest.raises(SystemExit, match="freeze.json"):
        steps.collect(stage, "answer", "p.md", "none")
    assert not (world / "local" / "rows").exists()


@pytest.mark.parametrize("words, extra", [
    ("", ()), (None, (said("m0", tool("Read", file_path="/etc/hosts")),))], ids=["no reply", "rejected reply"])
def test_a_failed_call_gives_unanswered_rows_and_is_not_sent_again(world, holds, words, extra):
    answered(world, "pA", words=words, extra=extra)
    steps.check_answers("1")
    [row] = rows(world, "answers")
    assert row["answer"] == "unanswered" and row["reason"] and len(rows(world, "usage")) == 1
    assert rows(world, "usage")[0]["status"].startswith("failed:")
    assert (world / "local" / "replies" / "answer-answer-pA.json").exists() == (words is None)


def test_a_missing_or_double_usage_row_stops_the_check(world, holds):
    answered(world, "pA")
    path = world / "local" / "rows" / "usage-1.json"
    one = rows(world, "usage")
    for wrong in ([], one * 2):
        path.write_text(json.dumps(wrong), encoding="utf-8")
        with pytest.raises(SystemExit, match="pA"):
            steps.check_answers("1")
        assert not rows(world, "answers") and not (world / "local" / "drafts").exists()
    path.write_text("[]", encoding="utf-8")
    steps.collect("1", "answer", str(packet(world, "pA")), str(saved(world, "pA")))
    steps.check_answers("1")
    assert rows(world, "answers")


def test_a_changed_reply_file_or_a_lost_record_path_stops_the_check(world, holds):
    answered(world, "pA")
    path = world / "local" / "replies" / "answer-answer-pA.json"
    good = path.read_bytes()
    path.write_bytes(good + b" ")
    with pytest.raises(ValueError, match="does not hold the reply"):
        steps.check_answers("1")
    path.write_bytes(good)
    (world / "local" / "rows" / "records-1.json").write_text("{}", encoding="utf-8")
    with pytest.raises(SystemExit, match="pA"):
        steps.check_answers("1")
    assert not rows(world, "answers")


def test_after_a_void_the_packets_hold_the_changed_prompt(world, holds, monkeypatch):
    steps.answer_packets("1")
    prompt = world / "answer.md"
    prompt.write_text("CHANGED PROMPT {export}\n", encoding="utf-8")
    monkeypatch.setattr(steps.answer, "PROMPT", prompt)
    steps.void()
    steps.answer_packets("1")
    assert packet(world, "pA").read_text(encoding="utf-8").startswith("CHANGED PROMPT")


def test_cases_snapshot_and_export(world, monkeypatch, capsys):
    monkeypatch.setattr(steps.notes, "write_cases", lambda repo, pool, out: out.write_bytes(b"made up\n"))
    real = (world / "cases.json").read_bytes()
    with pytest.raises(SystemExit, match="cases.json"):
        steps.cases()
    (world / "cases.json").write_bytes(b"made up\n")
    steps.cases()
    steps.snapshot()
    assert "skipped" in capsys.readouterr().out
    (world / "cases.json").write_bytes(real)
    steps.export()
    assert (steps.EXPORT / "src/a.py").is_file() and (steps.EXPORT / "issues/index.tsv").is_file()
    capsys.readouterr()
    steps.export()
    assert "skipped" in capsys.readouterr().out


# --- Task 5: the reader half and the scoring step ------------------------------

SECRET = "the password is hunter2-made-up"  # made up; the real comment scan flags it although it is masked
QUOTE = "a = 1"
LINE = "F1.{n} note src/a.py:{line} {words}"
TOPICS = ((1, 1, WORDS.split(" ", 1)[1]), (2, 2, "cleanup forgets temporary folders after failures"),
          (3, 3, "parser accepts trailing garbage without complaint"))


@pytest.fixture
def three(world):
    """Stage 1 package pA with three findings: a blocked draft, a decision item and a clean draft."""
    repo = steps.REPO
    lines = "".join(LINE.format(n=n, line=line, words=words) + "\n" for n, line, words in TOPICS)
    pool = save(repo, {npath("pA"): f"{'0' * 40}\n{lines}"}, when=1_700_000_200)
    (world / "pass-rule.json").write_text(json.dumps(dict(RULE, pool_commit=pool)), encoding="utf-8")
    cases = json.loads((world / "cases.json").read_text(encoding="utf-8"))
    cases["packages"][0] = {"package": "pA", "role": "stage1", "kept": [f"pA/T1:{n}" for n in (2, 3, 4)],
                            "not_assessed": [], "unparsed": [], "skipped": {}}
    for package in cases["packages"][1:]:
        package.update(not_assessed=[], unparsed=[], skipped={})
    (world / "cases.json").write_text(json.dumps(cases), encoding="utf-8")
    return world


def three_answers():
    base = {"reason": "missing: a fix", "consequence": "a second call stops early", "quote_path": "src/a.py",
            "quote": "a = 1"}
    words = [finding_text(n) for n, _, _ in TOPICS]
    return json.dumps({"answers": [
        dict(base, finding_id="pA/T1:2", answer="put off", problem=SECRET, quote=words[0]),
        dict(base, finding_id="pA/T1:3", answer="needs a decision", problem="temporary folders stay"),
        dict(base, finding_id="pA/T1:4", answer="put off", problem="garbage is accepted", quote=words[2])]})


def finding_text(n):
    number, line, words = TOPICS[n - 1]
    return f"src/a.py:{line} {words}"


def packet_of(folder, name):
    return folder / "local" / "packets" / f"{name}.md"


def made(folder, call_name, packet, words, model, extra=()):
    """A made-up session record of one reader or check call."""
    read = said("m1", tool("Read", file_path=str(packet)), model=model)
    lines = [read, *extra, said("m2", text(words), model=model)]
    return record(folder.parent, *lines, name=f"record-{call_name}.jsonl")


def rating_reply(numbers, concern=None):
    one = {"real": "yes", "real_path": "src/a.py", "real_quote": QUOTE, "worth_filing": "yes", "serious": "none",
           "secret_text": "no", "minutes": "5"}
    return json.dumps({"ratings": [
        dict(one, item=n, **({"serious": "data loss", "concern": "it loses data", "trigger": "a crash",
                              "serious_quote": QUOTE} if n == concern else {})) for n in numbers]})


def to_reader_packets(folder):
    """pA answered and checked, the reader packets of stage 1 built; the item numbers of the sent items."""
    steps.answer_packets("1")
    (folder / "freeze.json").write_text("{}", encoding="utf-8")
    steps.collect("1", "answer", str(packet(folder, "pA")), str(saved(folder, "pA", words=three_answers())))
    steps.check_answers("1")
    steps.reader_packets("1")
    sections = json.loads((folder / "local/rows/sections-1.json").read_text(encoding="utf-8"))
    return sorted(each["number"] for each in sections.values())


def rate(folder, role, numbers, concern=None, extra=(), words=None):
    name = f"reader-1-{1}"
    pkt = packet_of(folder, name)
    path = made(folder, role, pkt, rating_reply(numbers, concern) if words is None else words,
                RULE["models"][role], extra)
    steps.collect("1", role, str(pkt), str(path))


def test_the_readers_the_check_and_the_score_run_end_to_end(three, holds, capsys):
    numbers = to_reader_packets(three)
    assert len(numbers) == 2  # the blocked draft is not sent
    assert [row["reader"] for row in rows(three, "ratings")] == ["scan"]
    pkt = packet_of(three, "reader-1-1").read_text(encoding="utf-8")
    ids = ["pA/T1:2", "pA/T1:3", "pA/T1:4", "notes.md", *(row["item_id"] for row in rows(three, "items"))]
    assert not [each for each in ids if each in pkt] and "put off" not in pkt and "needs a decision" not in pkt
    rate(three, "reader-1", numbers, concern=numbers[0])
    rate(three, "reader-2", numbers, concern=numbers[1])
    steps.check_packets("1")
    checks = rows(three, "checks")
    assert [each["reader"] for each in checks] == ["reader-2", "reader-1"]
    for at, each in enumerate(checks, 1):
        pkt = packet_of(three, f"check-1-{at}")
        words = json.dumps({"checks": [{"item": numbers[at - 1], "answer": "no", "reason": "it is checked first",
                                        "path": "src/a.py", "quote": QUOTE}]})
        model = RULE["models"][each["reader"]]
        steps.collect("1", "check", str(pkt), str(made(three, f"check-{at}", pkt, words, model)))
    replies = sorted(path.name for path in (three / "local/replies").iterdir())
    assert len(replies) == 5 and {"check-check-1-1.json", "reader-1-reader-1-1.json", "reader-2-reader-1-1.json"} \
        <= set(replies)
    ratings = rows(three, "ratings")
    assert len([row for row in ratings if row["kind"] == "rating" and row["reader"] != "scan"]) == 4
    assert all(row["check_answer"] for row in ratings if row["kind"] == "check") and len(ratings) == 7
    (three / "freeze.json").unlink()
    steps.score()
    result = (three / "result.md").read_text(encoding="utf-8")
    cases = json.loads((three / "cases.json").read_text(encoding="utf-8"))
    rule = steps._rule()
    both = rows(three, "answers"), rows(three, "ratings")
    assert last(result) == score.outcome(*both, cases, rule)["verdict"] == "FAIL"
    assert "1 drafts with secret text" in result and SECRET not in result
    assert SECRET not in (three / "result.json").read_text(encoding="utf-8")


@pytest.mark.parametrize("words, extra", [
    ("", ()), (None, (said("m0", tool("Read", file_path="/etc/hosts"), model="gpt-6.1-sol"),))],
    ids=["no reply", "rejected reply"])
def test_a_failed_reader_call_keeps_its_usage_row_and_no_rating_row(three, holds, words, extra):
    numbers = to_reader_packets(three)
    rate(three, "reader-1", numbers, words=words, extra=extra)
    assert rows(three, "usage")[-1]["status"].startswith("failed:")
    assert [row["reader"] for row in rows(three, "ratings")] == ["scan"]


def test_reader_and_check_packet_steps_are_skipped_the_second_time(three, holds, capsys):
    numbers = to_reader_packets(three)
    rate(three, "reader-1", numbers, concern=numbers[0])
    steps.check_packets("1")
    before = tree(three)
    capsys.readouterr()
    steps.reader_packets("1")
    steps.check_packets("1")
    assert capsys.readouterr().out.count("skipped") == 2 and tree(three) == before


def made_up(folder, monkeypatch, answers, ratings, cases, usage=()):
    """Write the rows of a made-up run below local/rows/, stage by stage, and give the steps their findings."""
    (folder / "cases.json").write_text(json.dumps(cases), encoding="utf-8")
    (folder / "local" / "rows").mkdir(parents=True, exist_ok=True)
    for kind, lines in (("answers", answers), ("ratings", ratings), ("usage", list(usage))):
        for stage in ("1", "2"):
            mine = [row for row in lines if row["stage"] == stage]
            if mine or stage == "1":
                (folder / "local" / "rows" / f"{kind}-{stage}.json").write_text(json.dumps(mine), encoding="utf-8")
    monkeypatch.setattr(steps, "_findings", lambda stage=None: [
        found(row["finding_id"]) for row in answers if stage in (None, row["stage"])])


def public(folder):
    return (folder / "result.md").read_text(encoding="utf-8"), (folder / "result.json").read_text(encoding="utf-8")


def test_two_runs_give_one_verdict_and_a_late_scan_hit_replaces_nothing(world, monkeypatch):
    made_up(world, monkeypatch, *full())
    steps.score()
    first = public(world)
    steps.score()
    assert public(world)[0] == first[0] and last(first[0]) == "PASS"
    assert sorted(path.name for path in (world / "local").glob("result-*")) == ["result-1", "result-2"]
    first = public(world)
    before = tree(world / "local" / "result-1")
    real = drafts.run_scan
    monkeypatch.setattr(drafts, "run_scan", lambda path: HIT if path.parent == world and
                        path.name == "result.json.part" else real(path))
    with pytest.raises(score.ScanHit, match="token"):
        steps.score()
    assert public(world) == first and tree(world / "local" / "result-1") == before


@pytest.mark.parametrize("voided, line", [(True, "- void-1: scored"), (False, "- voided runs: none")])
def test_the_result_lists_the_voided_runs(world, monkeypatch, voided, line):
    made_up(world, monkeypatch, *full())
    if voided:
        (world / "local" / "void-1" / "rows").mkdir(parents=True)
        (world / "local" / "void-1" / "rows" / "usage-1.json").write_text("[]", encoding="utf-8")
    steps.score()
    md, js = public(world)
    assert line in md and ("void-1" in js) == voided


def test_the_public_json_of_a_full_size_run_is_one_small_line_that_passes_the_scan(world, monkeypatch):
    answers, ratings, cases = full()
    cases["packages"] += [{"package": f"p{n:02}", "role": f"stage{1 + n % 2}", "kept": [f"p{n:02}/T1:2"],
                           "not_assessed": [], "unparsed": [], "skipped": {}} for n in range(28)]
    usage = [call(f"reader-1-reader-1-{n}") for n in range(300)]
    made_up(world, monkeypatch, answers, ratings, cases, usage)
    for n in range(300):
        folder = world / "local" / "replies"
        folder.mkdir(exist_ok=True)
        (folder / f"reader-1-reader-1-{n}.json").write_text("{}", encoding="utf-8")
    steps.score()
    body = (world / "result.json").read_bytes()
    assert body.count(b"\n") == 1 and len(body) <= 200_000
    assert drafts.run_scan(world / "result.json")[0] == 0 and b"reader-1-reader-1-299" in body


def test_score_with_stage_1_rows_only_or_without_ratings_fails_without_raising(world, monkeypatch):
    answers, ratings, cases = full()
    first = [row for row in answers if row["stage"] == "1"]
    made_up(world, monkeypatch, first, [], cases, [call("answer-answer-pA", status="failed:no record")])
    (world / "local" / "rows" / "ratings-1.json").unlink()
    steps.score()
    assert last(public(world)[0]) == "FAIL"


def test_an_incomplete_stage_1_leaves_the_stage_2_packages_out(world, monkeypatch):
    answers, ratings, cases = full()
    short = [dict(row, answer="unanswered") for row in answers if row["stage"] == "1"]
    made_up(world, monkeypatch, short, [], cases)
    steps.score()
    second = [each["package"] for each in cases["packages"] if each["role"] == "stage2"]
    md = public(world)[0]
    assert second and all(f"{name} (stage 1 incomplete)" in md for name in second) and last(md) == "FAIL"


@pytest.mark.parametrize("change, expected", [("none", 0), ("incomplete", "unanswered"), ("stop", "stop rule")])
def test_decide_says_whether_stage_2_may_start(world, monkeypatch, capsys, change, expected):
    answers, ratings, cases = full()
    if change == "incomplete":
        answers = [dict(row, answer="unanswered") for row in answers]
    if change == "stop":
        ratings = [dict(row, real="no") for row in ratings]
    made_up(world, monkeypatch, answers, ratings, cases)
    if expected == 0:
        steps.decide()
        assert "stage 2 may start" in capsys.readouterr().out
    else:
        with pytest.raises(SystemExit) as stop:
            steps.decide()
        out = capsys.readouterr().out
        assert stop.value.code == 1 and expected in out and (change != "incomplete" or "stop rule" not in out)


GATES_MET = dict.fromkeys(("starter confirmed", "lib search", "known match", "helper runs", "replies parse",
                           "served models", "no leak", "proof failures"), True)


def ready(folder, tmp_path, monkeypatch):
    """Every file a freeze needs: the plan, the prompts, the trial record and the three helper definitions."""
    for name in ("PLAN.md", "prompts/answer.md", "prompts/reader.md"):
        (folder / name).parent.mkdir(exist_ok=True)
        (folder / name).write_text("text\n", encoding="utf-8")
    trial = {"gates": GATES_MET, "calls": [], "served_models": dict(RULE["models"])}
    (folder / "trial.json").write_text(json.dumps(trial), encoding="utf-8")
    home = tmp_path / "home" / ".claude" / "agents"
    home.mkdir(parents=True)
    for name in steps.freezer.HELPERS.values():
        (home / f"{name}.md").write_text("model: x\neffort: high\n", encoding="utf-8")
    monkeypatch.setenv("HOME", str(tmp_path / "home"))


def test_a_refused_freeze_changes_nothing(world, tmp_path, monkeypatch):
    steps.export()
    with pytest.raises(ValueError, match="gate not met: starter confirmed"):
        steps.freeze()
    assert steps.EXPORT.is_dir() and not (world / "freeze.json").exists()
    with pytest.raises(SystemExit) as stop:
        steps.verify()
    assert stop.value.code == 1


def test_freeze_verify_void_and_freeze_again(world, tmp_path, monkeypatch, capsys):
    ready(world, tmp_path, monkeypatch)
    for stage in ("1", "2"):
        steps.answer_packets(stage)
    steps.freeze()
    steps.verify()
    assert "the freeze holds" in capsys.readouterr().out
    with pytest.raises(SystemExit, match="freeze.json"):
        steps.freeze()
    snapshot = world / "local" / "issues"
    for name in ("snapshot.json", "issue-1.md"):
        (snapshot / name).write_text((snapshot / name).read_text(encoding="utf-8") + " ", encoding="utf-8")
    steps.void()
    with pytest.raises(SystemExit) as stop:
        steps.verify()
    assert stop.value.code == 1
    with pytest.raises(SystemExit, match="freeze.json"):
        steps.collect("1", "answer", str(packet(world, "pA")), "none")
    for stage in ("1", "2"):
        steps.answer_packets(stage)
    steps.freeze()
    steps.verify()
    assert (steps.EXPORT / "issues" / "issue-1.md").read_text(encoding="utf-8").endswith(" ")
    (world / "PLAN.md").write_text("changed\n", encoding="utf-8")
    capsys.readouterr()
    with pytest.raises(SystemExit):
        steps.verify()
    assert "PLAN.md" in capsys.readouterr().out


def test_the_step_and_freeze_code_starts_no_model_and_calls_no_gh_or_network():
    for name in ("steps.py", "freeze.py"):
        code = (HERE / name).read_text(encoding="utf-8")
        for word in ('"gh"', "urllib", "requests", "socket", "http://", "https://", "claude -", "Agent("):
            assert word not in code, (name, word)


# --- Task 6: the plan file of the experiment -----------------------------------


def test_the_plan_file_names_only_steps_that_exist():
    plan = (HERE / "PLAN.md").read_text(encoding="utf-8")
    named = set(re.findall(r"steps\.py ([a-z_]+)", plan))
    assert named >= {"void", "decide", "freeze", "verify", "score"}
    assert all(callable(getattr(steps, name, None)) for name in named), named
    [line] = [line for line in plan.splitlines() if line.startswith("uv run python -c ")]
    compile(line.split('"')[1], "known-match", "exec")
    assert "issues.known_match(" in line
    assert plan.startswith("# ") and "## In plain words" in plan and "## Projection" in plan  # the trial fills it
    assert not re.search(r"opus|glm", plan, re.I)


def test_a_trial_record_with_no_gate_met_refuses_the_freeze_at_its_first_gate(tmp_path, monkeypatch):
    """The shape of trial.json as the freeze reads it; the gates are reset here, because the trial sets them later."""
    trial = json.loads((HERE / "trial.json").read_text(encoding="utf-8"))
    assert list(trial["gates"]) == list(steps.freezer.GATES) and set(trial) == {"gates", "calls", "served_models"}
    (tmp_path / "trial.json").write_text(json.dumps(dict(trial, gates=dict.fromkeys(trial["gates"], False))),
                                         encoding="utf-8")
    monkeypatch.setattr(steps, "HERE", tmp_path)
    monkeypatch.setattr(steps, "EXPORT", tmp_path / "export")
    with pytest.raises(ValueError, match="gate not met: starter confirmed"):
        steps.freeze()
    assert [path.name for path in tmp_path.iterdir()] == ["trial.json"]


# --- Task 8, fix round 1: a helper started with a session name is given a message tool ---

TOOLS_ONLY = "Use no tool but Read, Grep and Glob, send no message, and give your reply as your final answer."


def test_every_prompt_limits_the_helper_to_the_three_reading_tools():
    answering = (HERE / "prompts" / "answer.md").read_text(encoding="utf-8")
    rating, _, check = (HERE / "prompts" / "reader.md").read_text(encoding="utf-8").partition(steps.readers.SPLIT)
    assert all(text.count(TOOLS_ONLY) == 1 for text in (answering, rating, check))


def test_the_plan_file_says_to_start_a_helper_without_a_session_name():
    plan = (HERE / "PLAN.md").read_text(encoding="utf-8")
    assert "Start every helper without a session name" in plan


def test_a_link_at_a_part_name_is_never_written_through(tmp_path):
    victim, target = tmp_path / "victim", tmp_path / "a.json"
    victim.write_text("mine", encoding="utf-8")
    (tmp_path / "a.json.part").symlink_to(victim)
    steps._write({target: "new"})
    assert victim.read_text(encoding="utf-8") == "mine"
    assert target.read_text(encoding="utf-8") == "new" and not target.is_symlink()
