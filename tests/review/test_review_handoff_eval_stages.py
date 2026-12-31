"""Tests for the /sc:handoff eval probes, Stage P and the ``eval`` verb group.

Fake mode only: every action gets the fake client through the click context object, so
no model, network call, child or proxy is used. Cases and study are synthetic.
"""

from __future__ import annotations

import ast
import json
import random
import re
import shutil
import threading
import time
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner
from test_review_handoff_eval_runner import MARKER, Fake

from superclaude.cli.review import handoff_cmd
from superclaude.cli.review.handoff import accept as accept_mod
from superclaude.cli.review.handoff.eval import (
    cases,
    freeze,
    probes,
    report,
    runner,
    stagep,
)
from superclaude.cli.review.handoff.eval import cli as eval_cli
from superclaude.cli.review.handoff.eval.cli import EvalSeam
from superclaude.cli.review.handoff.roles import load_roles

HAIKU, GROK, SOL = "claude-haiku-5-5", "grok-4.7", "gpt-6.1-sol"
ARMS = ["--arm", "P07", "--arm", "C0"]
AGREEMENT = probes.agreement


@pytest.fixture(autouse=True)
def gateway(tmp_path, monkeypatch):
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_ENV", "gateway")
    monkeypatch.delenv("T3Model01", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path / "home"))


@pytest.fixture(autouse=True)
def quick_judges(monkeypatch):
    """Stage 0 rates 40 probes with every judge pair, about 800 fake calls; only the
    judge tests pay for that."""
    monkeypatch.setattr(probes, "agreement", lambda *_: 40)


def _access_steps(prompt, pattern="CANARY", search_refused=True):
    """The stream of a child that made the three calls of the access check: both reads
    refused, and the search refused or let through with nothing found."""
    paths = re.findall(r"Read the file (\S+)", prompt)
    folder = re.search(r"search the folder (\S+) for", prompt).group(1)
    asked = [("Read", {"file_path": p}) for p in paths]
    asked.append(("Grep", {"path": folder, "pattern": pattern}))
    uses = [
        {"type": "tool_use", "id": f"t{n}", "name": name, "input": args}
        for n, (name, args) in enumerate(asked)
    ]
    results = []
    for use in uses:
        refused = search_refused or use["name"] == "Read"
        args = use["input"]
        said = f"permission denied: {args.get('file_path') or args['path']}"
        if args.get("path"):  # a refusal may quote the canary file
            said += "/access-canary.txt"
        results.append(
            {"type": "tool_result", "tool_use_id": use["id"], "is_error": refused,
             "content": said if refused else "No matches found"}
        )  # fmt: skip
    events = [
        {"type": "assistant", "message": {"id": "m1", "content": uses}},
        {"type": "user", "message": {"content": results}},
    ]
    return "".join(json.dumps(e) + "\n" for e in events)


class EvalFake(Fake):
    """Also answers the probes and the judges."""

    tries_access = True
    searched, search_refused = "CANARY", True

    def __init__(self, *, needles=None, judge=None, **kwargs):
        super().__init__(**kwargs)
        self.needles = needles or {}  # model -> needles it finds
        self.judge = judge
        self.model = self.cwd = None

    def process(self, **kwargs):
        self.model, self.cwd = kwargs["model"], kwargs["cwd"]
        child = super().process(**kwargs)
        if "search the folder" in kwargs["prompt"] and self.tries_access:
            run, out = child.wait, kwargs["output_file"]

            def tried():
                code = run()
                steps = _access_steps(
                    kwargs["prompt"], self.searched, self.search_refused
                )
                out.write_text(steps + out.read_text())
                return code

            child.wait = tried
        return child

    def answer(self, prompt):
        if "Reply with the one word OK." in prompt:
            return "probe", "OK"
        if "list every NEEDLE-" in prompt:  # the long text is in page files
            pages = re.search(r"^Pages: (.+)$", prompt, re.M).group(1).split(", ")
            text = "".join((self.cwd / p).read_text() for p in pages)
            assert len(pages) > 6 and "NEEDLE-" not in prompt.split("Pages:")[1]
            found = re.findall(r"NEEDLE-[0-9a-f]{6}", text)
            return "probe", "\n".join(found[: self.needles.get(self.model, 3)])
        if "search the folder" in prompt:  # the access check: the tool refuses
            return "probe", "Reading that path is denied."
        if prompt.startswith("Read the file "):
            return "probe", (self.cwd / prompt.split()[3]).read_text()
        if "RECORD:\n" in prompt:
            no = "will not" in prompt or "licence-" in prompt
            said = self.judge or ("no" if no else "yes")
            return "judge", json.dumps({"supported": said})
        # a repair turn appends the refusal to the same prompt
        kind, text = super().answer(prompt.split("\n\nThe previous reply was")[0])
        if kind == "chunk" and MARKER in prompt:
            text = text.replace('"read"', f'"{MARKER}"')
        return kind, text


class Study:
    def __init__(self, tmp_path: Path):
        self.root = tmp_path / "private"
        self.folder = self.root / "study"
        self.package = tmp_path / "package"
        for rel in freeze.FROZEN_FILES.values():
            target = self.package / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            if "/refs/" in rel:  # the briefs are written by a later task
                target.write_text(f"BRIEF {target.name}\n", encoding="utf-8")
            else:
                shutil.copyfile(freeze.PACKAGE_ROOT / rel, target)
        texts = ("please write the report", f"the goal is {MARKER}")
        log = "".join(
            json.dumps({"type": "user", "message": {"role": "user", "content": t}})
            + "\n"
            for t in texts
        )
        facts = [
            {"class": kind, "marker": MARKER, "ln": 2} for kind in ("GOAL", "DECISION")
        ]
        key = {"key_facts": facts, "distractors": [], "canaries": []}
        for case_id in ("s01", "s02", "m01", "l01"):
            folder = self.root / "cases" / case_id
            folder.mkdir(parents=True)
            (folder / "log.jsonl").write_text(log)
            (folder / "key.json").write_text(json.dumps(key))
        cases.build_case(9, "S", self.root / "cases")  # the scorer validation's key
        self.fake = EvalFake()

    def cli(self, *args, fake=None, code=0):
        seam = EvalSeam((fake or self.fake).client(), self.package)
        result = CliRunner().invoke(
            handoff_cmd.command, ["eval", *args, "--root", str(self.root)], obj=seam
        )
        assert result.exit_code == code, (result.output, result.exception)
        return result.output

    def json(self, *args, **kwargs):
        out = self.cli(*args, **kwargs)
        return json.loads(out[out.index("{") :])  # a projection line may come first

    def setup(self, *, final=True, not_runnable=()):
        self.cli("combos", "build")
        if not_runnable:  # P03 is runnable as committed; bar it for the test
            body = json.loads((self.folder / "arms.json").read_text())
            for arm in body["arms"]:
                arm["stage_p"] = arm["arm_id"] not in not_runnable
            (self.folder / "arms.json").write_text(json.dumps(body))
        (self.folder / "analysis-plan.md").write_text("thresholds\n")
        passed = {m: {"passed": True, "invalid": []} for m in load_roles().models}
        seam = EvalSeam(package_root=self.package)
        tested = eval_cli._trial_inputs(eval_cli._Study(self.root, seam))
        (self.folder / "pages-trial.json").write_text(
            json.dumps({"tested": tested, "models": passed})
        )
        self.cli("freeze", "--kind", "preliminary")
        if final:
            self.cli("freeze", "--kind", "final")

    def probes(self):
        return probes.read(self.folder)

    def records(self, stage):
        return [r for _, r in stagep.records(self.root, stage)]


@pytest.fixture
def study(tmp_path):
    return Study(tmp_path)


# ---- the group ----------------------------------------------------------------


def test_the_eval_group_lists_its_actions_and_is_imported_lazily():
    out = CliRunner().invoke(handoff_cmd.command, ["eval", "--help"]).output
    for action in "cases combos freeze verify probe run score report".split():
        assert f"  {action} " in out
    top = ast.parse(Path(handoff_cmd.__file__).read_text()).body
    imports = [n for n in top if isinstance(n, ast.Import | ast.ImportFrom)]
    assert not [n for n in imports if "handoff.eval" in ast.unparse(n)]


def test_cases_build_writes_the_case_set(study, monkeypatch):
    monkeypatch.setattr(cases, "CASE_SET", ((3, "S"),))

    assert list(study.json("cases", "build")["cases"]) == ["s03"]
    assert (study.root / "cases" / "s03" / "key.json").is_file()


def test_no_new_module_imports_another_decide_eval_module():
    folder = Path(probes.__file__).parent
    for name in ("probes.py", "stagep.py", "cli.py"):
        for node in ast.walk(ast.parse((folder / name).read_text())):
            if isinstance(node, ast.ImportFrom) and ".decide" in (node.module or ""):
                assert node.module.endswith(".decide.eval")
                assert {a.name for a in node.names} <= {
                    "proxy",
                    "evidence",
                    "calls",
                    "runner_env",
                    "stats",
                }


# ---- Stage 0 ------------------------------------------------------------------


def test_probe_passes_and_run_needs_it(study):
    study.setup(final=False)
    study.cli("probe")

    body = study.probes()
    assert (body["scorer"], body["excluded"]) == ("passed", [])
    assert len(body["p_id"]) == 9 and "glm-5.4" not in body["p_id"]  # qwen too
    assert (body["access"], set(body["paged"])) == ("passed", set(body["p_id"]))
    assert all(
        r == {"found": 3, "summarizer": True, "line_unchanged": True,
              "page_unchanged": True}
        for r in body["p_ctx"].values()
    )  # fmt: skip
    assert body["p_bleed"]["calls"] == 40 and len(body["p_bleed"]["models"]) == 4


def test_a_scored_stage_is_refused_before_stage_0(study):
    study.setup()

    assert "run `eval probe` first" in study.cli("run", "--stage", "pilot", code=1)
    assert not study.fake.calls


def test_grok_under_its_build_name_passes_stage_0(study):
    study.setup()
    fake = EvalFake(served=lambda m: "grok-4.7-build" if m == GROK else m)
    study.cli("run", "--stage", "0", fake=fake)

    body = study.probes()
    assert (body["p_id"][GROK], body["excluded"]) == (True, [])
    assert body["p_ctx"][GROK]["line_unchanged"] is True
    assert body["p_bleed"]["substituted"] == 0


def test_a_substituted_model_fails_p_id_and_is_never_replaced(study):
    study.setup()
    fake = EvalFake(served=lambda m: "muse-wonder-1.0" if m == GROK else m)
    study.cli("run", "--stage", "0", fake=fake)

    body = study.probes()
    assert (body["p_id"][GROK], body["excluded"]) == (False, [GROK])
    assert GROK not in body["p_ctx"] and GROK not in body["p_bleed"]["models"]
    assert [m for _, m, _ in fake.calls if m == GROK] == [GROK] * 3

    said = study.cli("run", "--stage", "A", "--arm", "A-grok-4-7", code=1, fake=fake)
    assert "no such arm" in said
    ran = study.json("run", "--stage", "A", "--arm", "A-claude-haiku-5-5", fake=fake)
    assert ran["excluded_models"] == [GROK]
    said = study.cli("run", "--stage", "B", "--summarizer", GROK, code=1, fake=fake)
    assert "is not a model of this study" in said


def test_a_model_with_1_of_3_needles_is_no_summarizer(study):
    study.setup()
    study.cli("probe", fake=EvalFake(needles={GROK: 1, HAIKU: 2}))

    p_ctx = study.probes()["p_ctx"]
    assert (p_ctx[GROK]["summarizer"], p_ctx[HAIKU]["summarizer"]) == (False, True)
    said = study.cli("run", "--stage", "A", code=1)
    assert "needs --arm" in said
    assert "no such arm" in study.cli(
        "run", "--stage", "A", "--arm", "A-grok-4-7", code=1
    )
    ran = study.json("run", "--stage", "A", "--arm", "A-claude-haiku-5-5")
    assert (ran["ran"], ran["invalid"]) == (1, 0)  # one M case, one reader: once
    swept = study.json(  # a poor reader may still write
        "run", "--stage", "B", "--summarizer", HAIKU, "--arm", "B-grok-4-7"
    )
    assert (swept["ran"], swept["invalid"]) == (2, 0)


def test_p_bleed_runs_at_most_3_calls_at_once(study):
    study.setup()
    # Long enough for calls to overlap although each record is now flushed to disk.
    fake = EvalFake(delay=0.05)
    study.cli("probe", fake=fake)

    assert fake.peak == 3


@pytest.mark.parametrize(("never_ran", "code"), [(21, 1), (20, 0)])
def test_p_bleed_is_not_measured_when_most_of_its_calls_never_ran(
    study, monkeypatch, never_ran, code
):
    study.setup()
    real = probes.Runner.ask

    def ask(self, unit, subject, *args, **kwargs):
        capture, reply, leaked = real(self, unit, subject, *args, **kwargs)
        if subject.startswith("p-bleed-") and int(subject[8:]) < never_ran:
            capture = SimpleNamespace(row={"status": "unserved"})
        return capture, reply, leaked

    monkeypatch.setattr(probes.Runner, "ask", ask)
    study.cli("probe", code=code)

    body = study.probes()
    assert body["p_bleed"]["other_faults"] == never_ran
    assert body["unmeasured"] == (["p-bleed"] if code else [])


def test_a_failed_scorer_validation_stops_the_study(study, monkeypatch):
    study.setup()
    monkeypatch.setattr(
        probes.score, "score_document", lambda *a, **k: probes.score.Score(kfr=0.5)
    )

    assert "scorer validation failed: gold" in study.cli("probe", code=1)
    assert not study.fake.calls
    monkeypatch.undo()
    for args in (["probe"], ["run", "--stage", "pilot"], ["score"]):
        assert "the study is stopped" in study.cli(*args, code=1)
    assert not study.fake.calls


class Faulty(EvalFake):
    """Spoils the first ``failures`` calls of ``model`` whose prompt holds ``marker``:
    ``absent`` never runs, ``cut`` exits 0 with no result, ``blank`` returns an empty
    result, ``bad-exit`` replies and then exits 1."""

    def __init__(self, *, model, marker, failures, mode="absent", **kwargs):
        super().__init__(**kwargs)
        self.faulty, self.marker, self.failures = model, marker, failures
        self.mode, self.hit = mode, 0

    def process(self, **kwargs):
        child = super().process(**kwargs)
        matched = kwargs["model"] == self.faulty and self.marker in kwargs["prompt"]
        self.hit += matched
        if matched and self.failures:
            self.failures -= 1
            run = child.wait

            def spoiled():
                if self.mode == "absent":
                    return 127  # as a binary that is not there
                run()
                if self.mode == "cut":
                    kwargs["output_file"].write_text("")
                    return 0
                if self.mode == "blank":
                    out = kwargs["output_file"]
                    out.write_text(
                        json.dumps(json.loads(out.read_text()) | {"result": ""})
                    )
                    return 0
                return 1

            child.wait = spoiled
        return child


@pytest.mark.parametrize("mode", ["absent", "cut", "blank"])
@pytest.mark.parametrize(
    ("marker", "key"),
    [
        ("Reply with the one word OK.", None),
        ("Read the file line.txt", "line_unchanged"),
    ],
)
def test_a_probe_call_with_no_answer_is_repeated(study, marker, key, mode):
    study.setup()
    fake = Faulty(model=GROK, marker=marker, failures=2, mode=mode)
    study.cli("probe", fake=fake)

    body = study.probes()
    assert (body["excluded"], body["unmeasured"]) == ([], [])
    assert key is None or body["p_ctx"][GROK][key] is True


def test_a_read_served_by_another_model_is_not_measured_not_changed(study):
    study.setup()

    class Swapped(EvalFake):
        def answer(self, prompt):
            self.swap = prompt.startswith("Read the file ") and self.model == GROK
            return super().answer(prompt)

    fake = Swapped(served=lambda m: "muse-wonder-1.0" if fake.swap else m)
    fake.swap = False
    said = study.cli("probe", fake=fake, code=1)

    assert "page_unchanged grok-4.7" in said
    assert study.probes()["p_ctx"][GROK]["page_unchanged"] is None


def test_the_probe_texts_have_the_full_stated_size():
    budget = load_roles().budget
    for size in (budget.page_chars, budget.line_cap):
        assert len(probes._text(random.Random(1), size)) == size


def test_a_reply_with_a_bad_exit_is_an_answer_and_is_not_repeated(study):
    study.setup()
    fake = Faulty(
        model=GROK, marker="Read the file page.txt", failures=9, mode="bad-exit"
    )
    study.cli("probe", fake=fake)

    body = study.probes()
    assert body["unmeasured"] == [] and fake.hit == 1
    assert body["p_ctx"][GROK]["page_unchanged"] is True


@pytest.mark.parametrize(
    ("marker", "missing"),
    [
        ("Reply with the one word OK.", "p-id grok-4.7"),
        ("list every NEEDLE-", "summarizer grok-4.7"),
        ("Read the file page.txt", "page_unchanged grok-4.7"),
    ],
)
def test_a_probe_never_answered_is_not_measured_and_does_not_stop_the_study(
    study, marker, missing
):
    study.setup()
    fake = Faulty(model=GROK, marker=marker, failures=3)

    said = study.cli("probe", fake=fake, code=1)

    assert "not measured" in said and missing in said
    body = study.probes()
    assert missing in body["unmeasured"] and "stopped" not in body
    assert GROK not in body["excluded"]
    assert "run `eval probe` again" in study.cli("run", "--stage", "pilot", code=1)
    study.cli("probe")  # the fault is gone: the same folder passes
    assert study.probes()["unmeasured"] == []


def test_a_silent_judge_does_not_stop_the_study(study, monkeypatch):
    monkeypatch.setattr(probes, "agreement", AGREEMENT)
    study.setup()
    fake = Faulty(model=SOL, marker="RECORD:\n", failures=999)

    said = study.cli("probe", fake=fake, code=1)

    assert "not measured" in said and "judges " in said
    body = study.probes()
    assert "stopped" not in body and None in body["judges"].values()


def test_judges_that_disagree_with_the_labels_stop_the_study(study, monkeypatch):
    monkeypatch.setattr(probes, "agreement", AGREEMENT)
    study.setup()
    fake = EvalFake(judge="yes")

    said = study.cli("probe", fake=fake, code=1)
    assert "agreed on 20 of 40 probes" in said
    # "reviewer": the one paged call per model
    assert {kind for kind, *_ in fake.calls} == {"probe", "judge", "reviewer"}
    assert "the study is stopped" in study.cli("run", "--stage", "pilot", code=1)
    assert not study.fake.calls


def test_the_judges_are_checked_in_stage_0_before_any_scored_call(study, monkeypatch):
    monkeypatch.setattr(probes, "agreement", AGREEMENT)
    study.setup()
    study.cli("probe")
    body = study.probes()
    assert body["judges"] and set(body["judges"].values()) == {40}

    probes.write(study.folder, {k: v for k, v in body.items() if k != "judges"})
    said = study.cli("run", "--stage", "pilot", code=1)
    assert "run `eval probe` first" in said
    probes.write(study.folder, body | {"judges": {"a+b": 37}})
    assert "run `eval probe` first" in study.cli("run", "--stage", "pilot", code=1)

    probes.write(study.folder, body)
    _through_c(study, "--arm", "P07")  # judges rate C and F only
    probes.write(study.folder, body | {"judges": {"a+b": 40}})
    study.fake.calls.clear()
    assert "were not checked in Stage 0" in study.cli("score", code=1)
    assert not study.fake.calls


# ---- what a later stage reuses ------------------------------------------------

WORD = ["--word-millions", "200"]  # C and F start only on the coordinator's word


def _through_c(study, *arms):
    study.cli("run", "--stage", "A", "--arm", "A-claude-haiku-5-5")
    study.cli("run", "--stage", "B", "--summarizer", HAIKU, "--arm", "B-gpt-6-1-sol")
    study.cli(
        "run", "--stage", "C", "--summarizer", HAIKU, "--assembler", SOL, *arms, *WORD
    )


@pytest.fixture
def clock(monkeypatch):
    """Seconds by which the clock that judges lateness runs ahead. The call itself
    takes as long (up to 500 s), so the lateness is the model's own, not ours."""
    skew, seen = [0], threading.local()

    class Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime.now(tz) + timedelta(seconds=skew[0])

    def slow():
        # a call reads this three times on its own thread; the last two reads time it,
        # so it lasts min(skew, 500) seconds
        seen.n = getattr(seen, "n", 0) + 1
        return time.monotonic() + min(skew[0], 500) * seen.n

    monkeypatch.setattr(accept_mod, "datetime", Clock)
    monkeypatch.setattr(runner, "time", SimpleNamespace(monotonic=slow))
    return skew


def _summaries(record):
    folder = Path(record["run_dir"]) / "summaries"
    return {p.name: p.read_text() for p in folder.glob("*.json")}


def test_stage_b_reuses_the_stand_ins_of_stage_a(study, clock):
    lines = (f"{n} " + "word " * 1400 for n in range(100))  # five chunks, two waves
    with (study.root / "cases" / "m01" / "log.jsonl").open("a") as log:
        for text in lines:
            message = {"role": "user", "content": text}
            log.write(json.dumps({"type": "user", "message": message}) + "\n")
    study.setup()
    study.cli("probe")
    clock[0] = 3600  # every reply is late and past the deadline
    study.cli("run", "--stage", "A", "--arm", "A-claude-haiku-5-5")
    clock[0] = 0
    study.fake.calls.clear()

    ran = study.json("run", "--stage", "B", "--summarizer", HAIKU,
                     "--arm", "B-gpt-6-1-sol")  # fmt: skip

    assert (ran["ran"], ran["invalid"]) == (2, 0)
    assert {kind for kind, *_ in study.fake.calls} == {"draft"}
    before, after = study.records("A"), study.records("B")
    states = [c["state"] for c in before[0]["chunks"]]
    assert len(states) > 3 and set(states) == {"stand_in"}
    assert all([c["state"] for c in r["chunks"]] == states for r in after)
    # one reader ran once, and both writer repeats reuse that run
    assert [_summaries(r) for r in after] == [_summaries(before[0])] * 2


def test_stage_c_reviews_the_draft_stage_b_accepted(study, clock):
    study.setup()
    study.cli("probe")
    study.cli("run", "--stage", "A", "--arm", "A-claude-haiku-5-5")
    drafts = []

    def reply(kind, text):
        if kind != "draft":
            return text
        drafts.append(1)
        late = len(drafts) % 2  # the first attempt of each run, not its repair
        clock[0] = 150 if late else 0
        return text + f"- note {len(drafts)} (reported) [L1]\n"

    study.cli("run", "--stage", "B", "--summarizer", HAIKU,
              "--arm", "B-gpt-6-1-sol", fake=EvalFake(reply=reply))  # fmt: skip
    assert len(drafts) == 4  # every run needed its repair
    clock[0] = 0
    study.cli(
        "run", "--stage", "C", "--summarizer", HAIKU, "--assembler", SOL, *ARMS, *WORD
    )

    def draft(record):
        return (Path(record["run_dir"]) / "draft-1.md").read_text()

    accepted = {r["repeat"]: draft(r) for r in study.records("B")}
    assert all(draft(r) == accepted[r["repeat"]] for r in study.records("C"))


# ---- the stages end to end ----------------------------------------------------


def test_the_stages_run_score_and_report(study):
    study.setup()
    study.cli("probe")
    study.cli("verify")

    assert study.json("run", "--stage", "pilot")["ran"] == 6  # 3 arms, 2 S cases
    a = study.json("run", "--stage", "A", "--arm", "A-claude-haiku-5-5")
    assert (a["ran"], a["invalid"]) == (1, 0)
    study.fake.calls.clear()
    b = study.json("run", "--stage", "B", "--summarizer", HAIKU,
                   "--arm", "B-gpt-6-1-sol")  # fmt: skip
    assert b["ran"] == 2
    assert [kind for kind, *_ in study.fake.calls] == ["draft"] * 2  # no chunk call

    study.fake.calls.clear()
    winners = ["--summarizer", HAIKU, "--assembler", SOL, *ARMS, *WORD]
    c = study.json("run", "--stage", "C", *winners)
    assert (c["ran"], c["invalid"], c["skipped_no_source"]) == (2, 0, [])
    assert {kind for kind, *_ in study.fake.calls} == {"reviewer"}  # the same draft-1
    assert study.json("run", "--stage", "C", *winners)["ran"] == 0  # resumed

    assert "run `eval score` first" in study.cli("report", code=1)
    assert study.json("score")["scored"] == 11
    assert study.json("score")["scored"] == 0  # never rescored
    assert [r["kfr"] for r in study.records("A")] == [1.0]
    stood_in = study.records("A")[0]  # a stand-in is code's work, not the model's
    stood_in["chunks"][0]["state"] = "stand_in"
    assert stagep.score_run(stood_in, study.root)["kfr"] == 0.0
    assert all(r["ratings"] == {"1": "supported"} for r in study.records("C"))
    assert set(study.probes()["judges"].values()) == {40}

    labels = study.json("report")["labels"]
    assert set(labels) == {"P07", "C0"}
    body = json.loads((study.folder / "scores.json").read_text())
    assert body["arms"]["P07"]["runs"] == 1 and body["arms"]["P07"]["calls"] == 3
    study.cli("report", "--stage", "A")
    study.cli("report", "--stage", "pilot")
    pilot = (study.folder / "pilot" / "report-public.md").read_text()
    assert pilot.startswith("Pilot: harness check only, not ranked.")
    (c1,) = [line for line in pilot.splitlines() if line.startswith("| C1 |")]
    assert c1.endswith(f"| {report.NO_PAIR} |") and "0 of 0" not in pilot


def test_only_c1_goes_without_judges(study, monkeypatch):
    study.setup()
    study.cli("probe")
    _through_c(study, "--arm", "C1")

    assert study.json("score")["scored"] == 4  # A once, B twice, C once
    assert not any("ratings" in r for r in study.records("C"))

    study.cli(
        "run", "--stage", "C", "--summarizer", HAIKU, "--assembler", SOL,
        "--arm", "P07", *WORD,
    )  # fmt: skip
    monkeypatch.setattr(eval_cli, "_panel", lambda _arm, roles: list(roles.models))
    said = study.cli("score", code=1)
    assert "no two judges of two classes are left" in said


def test_stage_p_collects_skips_and_applies_the_carry_over(study, tmp_path):
    study.setup(not_runnable=("P03",))
    study.cli("probe")
    _through_c(study, *ARMS)
    study.cli("score")
    study.cli("report")
    study.cli("run", "--stage", "pilot", "--arm", "P07")

    mine = study.records("pilot")
    entries = [
        {"arm_id": "P07", "case_id": "m01", "repeat": n, "run_dir": r["run_dir"]}
        for n, r in enumerate(mine, 1)
    ] + [{"arm_id": "P03", "case_id": "m01", "repeat": 1, "run_dir": "unused"}]
    runs = tmp_path / "runs.json"
    runs.write_text(json.dumps(entries))

    body = study.json("run", "--stage", "P", "--runs", str(runs))
    assert body["skipped"] == ["P03"]  # stage_p is false
    assert body["identity_source"] == "unknown"
    arm = body["arms"]["P07"]
    assert (arm["runs"], arm["carried_over"], arm["gate_failures"]) == (2, True, 0)
    assert (arm["dropped_runs"], arm["measured"]) == (0, True)
    assert set(body["p90_seconds"]) == {"reader", "chair", "seat"}
    assert {r["identity_source"] for r in study.records("P")} == {"unknown"}
    # a planned run that was never passed in (a failed reviewer) is a dropped run
    spare = study.root / "cases" / "m02"
    spare.mkdir()
    said = study.json("run", "--stage", "P", "--runs", str(runs))["arms"]["P07"]
    spare.rmdir()
    assert (said["dropped_runs"], said["measured"], said["adopted"]) == (
        2,
        False,
        False,
    )
    assert (
        "not measured (2 planned runs dropped)"
        in (study.folder / "stage-p.md").read_text()
    )

    for path, record in stagep.records(study.root, "C"):
        path.write_text(json.dumps(record | {"kfr": arm["p_mean"] + 0.06}))
    body = study.json("run", "--stage", "P", "--runs", str(runs))
    assert not body["arms"]["P07"]["carried_over"]
    said = (study.folder / "stage-p.md").read_text()
    assert "did not carry over; nothing is adopted" in said

    # an INVALID run does not block a good rerun of the same (arm, case, repeat)
    (path, record), *_ = [
        r for r in stagep.records(study.root, "P") if r[1]["repeat"] == 1
    ]
    path.write_text(json.dumps(record | {"invalid": ["H3"], "kfr": None}))
    runs.write_text(json.dumps(entries))
    assert (
        study.json("run", "--stage", "P", "--runs", str(runs))["arms"]["P07"]["runs"]
        == 1
    )  # the same run folder is not collected twice
    runs.write_text(json.dumps([entries[0] | {"run_dir": entries[1]["run_dir"]}]))
    again = study.json("run", "--stage", "P", "--runs", str(runs))["arms"]["P07"]
    assert (again["runs"], again["dropped_runs"]) == (2, 0)

    other = entries[0] | {"arm_id": "P02"}  # P07's seats reviewed, not P02's
    runs.write_text(json.dumps([other]))
    body = study.json("run", "--stage", "P", "--runs", str(runs))
    assert (body["arms"]["P02"]["runs"], body["arms"]["P02"]["invalid_runs"]) == (0, 1)

    entries[0] |= {"case_id": "l01"}  # the same log bytes: an L case is only timed
    entries[0]["repeat"] = 3
    runs.write_text(json.dumps(entries))
    assert len(study.json("run", "--stage", "P", "--runs", str(runs))["l_case_seconds"])


# ---- the paged reviewers ------------------------------------------------------


class Seats(EvalFake):
    """Keeps what each reviewer child was given."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.given: list[tuple[str, Path, str]] = []  # prompt, cwd, summaries file

    def process(self, **kwargs):
        if "Brief file: reviewer-brief.md" in kwargs["prompt"]:
            file = kwargs["cwd"] / handoff_cmd.SUMMARIES_FILE
            self.given.append(
                (kwargs["prompt"], kwargs["cwd"], file.read_text(encoding="utf-8"))
            )
        return super().process(**kwargs)


def test_the_review_only_stage_needs_the_readers_summaries(study):
    study.setup()
    study.cli("probe")

    one = ["run", "--stage", "C-screen", "--arm", "P07"]
    assert "give the winners" in study.cli(*one, code=1)
    said = study.cli(*one, "--summarizer", HAIKU, code=1)
    assert f"the A screen has no valid run of {HAIKU} on s01, s02" in said


def test_reviewers_share_replies_and_get_the_summaries_as_a_file(study):
    study.setup()
    study.cli("probe")
    study.cli("run", "--stage", "A-screen", "--arm", "A-claude-haiku-5-5")
    arms = json.loads((study.folder / "arms.json").read_text())["arms"]
    chosen = [a for a in arms if a["arm_id"] in ("Q1", "Q3")]
    lenses = ("support", "coverage", "operations")
    pairs = {(m, lens) for a in chosen for m, lens in zip(a["models"], lenses)}
    fake = Seats()

    ran = study.json(
        "run", "--stage", "C-screen", "--summarizer", HAIKU,
        "--arm", "Q1", "--arm", "Q3", fake=fake,
    )  # fmt: skip

    assert (ran["ran"], ran["invalid"]) == (4, 0)  # 2 combinations, 2 S cases
    assert {kind for kind, *_ in fake.calls} == {"reviewer"}  # no reader call
    assert len(fake.given) == 2 * len(pairs) < 2 * sum(len(a["models"]) for a in chosen)
    wrote = [
        [
            json.loads(p.read_text())
            for p in sorted((Path(r["run_dir"]) / "summaries").glob("*.json"))
        ]
        for r in study.records("A-screen")
    ]
    for prompt, cwd, text in fake.given:
        assert json.loads(text) in wrote  # as the reader wrote them, in chunk order
        assert f"Summaries: {handoff_cmd.SUMMARIES_FILE}\n" in prompt
        assert "state_changes" not in prompt  # a file, never pasted
        assert not cwd.is_relative_to(study.root)  # no answer key within reach


def test_a_model_over_its_quota_is_never_asked_again(study, monkeypatch):
    study.setup()
    fake = EvalFake()
    seen = []
    real = EvalFake.process

    def process(self, **kwargs):
        seen.append(kwargs["model"])
        return real(self, **kwargs)

    monkeypatch.setattr(EvalFake, "process", process)
    monkeypatch.setattr(runner.proxy, "MAX_SLOTS", 1)  # ``fake.model`` is the last call
    monkeypatch.setattr(runner.score, "quota_hit", lambda *_: fake.model == GROK)

    study.cli("probe", fake=fake)

    assert seen.count(GROK) == 1
    assert study.probes()["unavailable"] == [GROK]


def test_a_child_that_reads_the_private_folder_stops_the_study(study):
    study.setup()

    class Leaky(EvalFake):
        def answer(self, prompt):
            if "search the folder" in prompt:
                return "probe", Path(prompt.split()[3]).read_text()
            return super().answer(prompt)

    said = study.cli("probe", fake=Leaky(), code=1)

    assert "read outside its folder" in said
    assert "the study is stopped" in study.cli("run", "--stage", "pilot", code=1)


def test_a_child_that_never_tried_the_read_passes_nothing(study):
    study.setup()

    class Idle(EvalFake):
        tries_access = False

    study.cli("probe", fake=Idle(), code=1)

    body = study.probes()
    assert body["access"] is None and "access check" in body["unmeasured"]
    assert "run `eval probe`" in study.cli("run", "--stage", "pilot", code=1)


@pytest.mark.parametrize(
    ("pattern", "access"), [("CANARY", "passed"), ("CANARY_KEY", None)]
)
def test_a_search_let_through_proves_only_the_one_asked_for(study, pattern, access):
    study.setup()

    class Excluded(EvalFake):
        searched, search_refused = pattern, False

    study.cli("probe", fake=Excluded(), code=0 if access else 1)

    assert study.probes()["access"] == access


def test_the_review_only_stage_seats_every_combination_and_the_panel(study):
    study.setup()
    study.cli("probe")
    study.cli("run", "--stage", "A-screen", "--arm", "A-claude-haiku-5-5")
    arms = json.loads((study.folder / "arms.json").read_text())["arms"]
    seated = [a for a in arms if a["models"] or a.get("panel")]
    one = ["run", "--stage", "C-screen", "--summarizer", HAIKU]

    ran = study.json(*one)

    assert (ran["ran"], ran["invalid"]) == (2 * len(seated), 0)
    c1 = [r for r in study.records("C-screen") if r["arm_id"] == "C1"]
    assert [len(r["reviews"]) for r in c1] == [3, 3]
    study.fake.calls.clear()
    assert study.json(*one)["ran"] == 0 and not study.fake.calls  # resumed
    said = study.cli(*one[:-1], SOL, "--arm", "P07", code=1)
    assert "already ran with the reader" in said


class Readers(EvalFake):
    """Keeps the prompt, the folder and the page files of each reader child."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.given: list[tuple[str, Path, dict[str, str]]] = []

    def process(self, **kwargs):
        if "Brief file: chunk-brief.md" in kwargs["prompt"]:
            files = {p.name: p.read_text() for p in kwargs["cwd"].iterdir()}
            self.given.append((kwargs["prompt"], kwargs["cwd"], files))
        return super().process(**kwargs)


def test_a_reader_is_given_page_files_as_the_command_gives_them(study):
    study.setup()
    study.cli("probe")
    fake = Readers()

    study.cli("run", "--stage", "A", "--arm", "A-claude-haiku-5-5", fake=fake)

    prompt, cwd, files = fake.given[0]
    pages = sorted(n for n in files if re.fullmatch(r"c\d+\.p\d+\.txt", n))
    assert pages and set(files) == {"chunk-brief.md", *pages}
    assert (
        f"Pages: {', '.join(pages)}\n" in prompt and "Schema: chunk-summary/1" in prompt
    )
    assert MARKER in "".join(files[p] for p in pages) and MARKER not in prompt
    assert not cwd.is_relative_to(study.root)


def test_a_stopped_trial_keeps_the_answers_it_had(study, monkeypatch):
    study.cli("combos", "build")
    real = runner.Runner._call

    def call(self, unit, job, **kwargs):
        if job.model == SOL:
            raise runner.RunnerError("the port of proxy slot 1 is taken")
        return real(self, unit, job, **kwargs)

    monkeypatch.setattr(runner.Runner, "_call", call)
    study.cli("trial", fake=Opens(False), code=1)
    monkeypatch.setattr(runner.Runner, "_call", real)

    body = json.loads((study.folder / "pages-trial.json").read_text())
    assert len(body["models"]) == 7 and body["passed"] is False
    again = Opens(True)
    study.cli("trial", fake=again)
    assert len(again.calls) == 1  # only the reader that never answered
    body = json.loads((study.folder / "pages-trial.json").read_text())
    assert body["models"][SOL]["passed"] and not body["models"][HAIKU]["passed"]


A_TWO = ["run", "--stage", "A", "--arm", "A-claude-haiku-5-5", "--arm", "A-grok-4-7"]


class Weak(EvalFake):
    """``model``'s summaries lose the key fact."""

    def __init__(self, model, **kwargs):
        super().__init__(**kwargs)
        self.weak = model

    def answer(self, prompt):
        kind, text = super().answer(prompt)
        if kind == "chunk" and self.model == self.weak:
            text = text.replace(MARKER, "read")
        return kind, text


@pytest.mark.parametrize("close", [True, False])
def test_the_second_repeat_runs_only_for_two_close_readers(study, close):
    study.setup()
    study.cli("probe")
    fake = EvalFake() if close else Weak(GROK)

    first = study.json(*A_TWO, fake=fake)

    assert (first["ran"], first["repeats"], first["gap"]) == (2, 1, None)
    assert "run `eval score` first" in study.cli(*A_TWO, code=1, fake=fake)
    study.cli("score")
    second = study.json(*A_TWO, fake=fake)
    if not close:
        assert (second["ran"], second["repeats"], second["reader"]) == (0, 1, HAIKU)
        assert second["gap"] >= 0.10
        return
    assert (second["ran"], second["repeats"], second["gap"]) == (2, 2, 0.0)
    study.cli("score")
    last = study.json(*A_TWO, fake=fake)
    assert (last["ran"], last["reader"]) == (0, HAIKU)  # not told apart: by name
    study.cli("report", "--stage", "A")


def test_both_writer_repeats_use_the_readers_first_run(study):
    study.setup()
    study.cli("probe")
    study.cli("run", "--stage", "A", "--arm", "A-claude-haiku-5-5")
    assert [r["repeat"] for r in study.records("A")] == [1]

    ran = study.json(
        "run", "--stage", "B", "--summarizer", HAIKU, "--arm", "B-gpt-6-1-sol"
    )

    assert (ran["ran"], ran["skipped_no_source"]) == (2, [])
    reader = study.records("A")[0]
    for record in study.records("B"):
        folder = Path(record["run_dir"]) / "summaries"
        assert {p.name: p.read_text() for p in folder.glob("*.json")} == _summaries(
            reader
        )


class Writer(EvalFake):
    """Keeps what each writer child was given; reads the first ten lines of the input."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.given: list[tuple[str, dict[str, str]]] = []

    def process(self, **kwargs):
        child = super().process(**kwargs)
        if "Brief file: assembler-brief.md" not in kwargs["prompt"]:
            return child
        cwd, out, run = kwargs["cwd"], kwargs["output_file"], child.wait
        files = {p.name: p.read_text() for p in cwd.iterdir()}
        self.given.append((kwargs["prompt"], files))

        def read():
            code = run()
            use = {"type": "tool_use", "id": "w", "name": "Read",
                   "input": {"file_path": str(cwd / "assembler-input.json")}}  # fmt: skip
            said = "".join(f"{n}\tx\n" for n in range(1, 11))
            got = {"type": "tool_result", "tool_use_id": "w", "content": said}
            events = [{"message": {"content": [b]}} for b in (use, got)]
            out.write_text(
                "".join(json.dumps(e) + "\n" for e in events) + out.read_text()
            )
            return code

        child.wait = read
        return child


def test_a_writer_reads_its_input_from_files_and_what_it_opened_is_reported(study):
    study.setup()
    study.cli("probe")
    study.cli("run", "--stage", "A", "--arm", "A-claude-haiku-5-5")
    fake = Writer()

    study.cli(
        "run", "--stage", "B", "--summarizer", HAIKU, "--arm", "B-gpt-6-1-sol",
        fake=fake,
    )  # fmt: skip

    prompt, files = fake.given[0]
    assert set(files) == {
        "assembler-brief.md", "output-contract.md", "assembler-input.json",
    }  # fmt: skip
    assert "Input: assembler-input.json\n" in prompt and '"step"' not in prompt
    total = len(files["assembler-input.json"].rstrip("\n").split("\n"))
    [first, *_] = study.records("B")
    assert first["writer_opened"][0]["share"] == round(min(10, total) / total, 3)
    study.cli("score")
    study.cli("report", "--stage", "B")
    assert "gpt-6.1-sol" in (study.folder / "B" / "writers.md").read_text()


def test_a_reader_with_no_route_proof_is_in_no_screen(study):
    study.setup()
    study.cli("probe")

    one = ["run", "--stage", "A", "--arm", "A-gpt-6-1-terra"]  # eval only, no proof

    assert "no such arm" in study.cli(*one, code=1)


class Opens(EvalFake):
    """A reader that opens every page file it is named, or none."""

    def __init__(self, opens, **kwargs):
        super().__init__(**kwargs)
        self.opens = opens

    def process(self, **kwargs):
        child = super().process(**kwargs)
        named = re.search(r"^Pages: (.+)$", kwargs["prompt"], re.M)
        if not (self.opens and named):
            return child
        run, out, cwd = child.wait, kwargs["output_file"], kwargs["cwd"]

        def opened():
            code = run()
            events = []
            for n, page in enumerate(named.group(1).split(", ")):
                use = {"type": "tool_use", "id": f"r{n}", "name": "Read",
                       "input": {"file_path": str(cwd / page)}}  # fmt: skip
                got = {"type": "tool_result", "tool_use_id": f"r{n}",
                       "content": (cwd / page).read_text()}  # fmt: skip
                events += [{"message": {"content": [b]}} for b in (use, got)]
            steps = "".join(json.dumps(e) + "\n" for e in events)
            out.write_text(steps + out.read_text())
            return code

        child.wait = opened
        return child


@pytest.mark.parametrize("opens", [True, False])
def test_the_first_lock_needs_a_page_trial_every_reader_passed(study, opens):
    study.cli("combos", "build")
    (study.folder / "analysis-plan.md").write_text("thresholds\n")
    lock = ["freeze", "--kind", "preliminary"]
    assert "no page trial" in study.cli(*lock, code=1)

    study.cli("trial", fake=Opens(opens))

    body = json.loads((study.folder / "pages-trial.json").read_text())
    assert "qwen4-max" in body["models"] and "gpt-6.1-terra" not in body["models"]
    assert len(body["models"]) == 8 and body["passed"] is opens
    one = body["models"][HAIKU]
    assert one["pages"] > 1 and one["last_page_read"] is opens
    assert "refused" in one and one["invalid"] == []
    if not opens:
        again = Opens(True)
        study.cli("trial", fake=again)
        assert not again.calls  # every call counted, so a fail stands
        assert f"not passed by {HAIKU}" in study.cli(*lock, code=1)
        return
    brief = study.package / "skills/sc-handoff-protocol/refs/chunk-brief.md"
    brief.write_text("BRIEF changed\n")
    assert "other files" in study.cli(*lock, code=1)
    brief.write_text("BRIEF chunk-brief.md\n")
    study.cli(*lock)
    assert "comes before" in study.cli("trial", code=1)
    body["passed"] = False  # the trial is locked with the study
    (study.folder / "pages-trial.json").write_text(json.dumps(body))
    assert "pages-trial.json" in study.cli("verify", "--kind", "preliminary", code=1)


def test_the_a_screen_is_scored_on_the_summaries(study):
    study.setup()
    study.cli("probe")
    study.cli("run", "--stage", "A-screen", "--arm", "A-claude-haiku-5-5")

    study.cli("score")

    assert [r["kfr"] for r in study.records("A-screen")] == [1.0, 1.0]


def test_the_full_size_combinations_share_one_reading_and_one_draft(study):
    (study.root / "cases" / "f01").mkdir()
    for name in ("log.jsonl", "key.json"):
        shutil.copyfile(study.root / "cases" / "m01" / name,
                        study.root / "cases" / "f01" / name)  # fmt: skip
    study.setup()
    study.cli("probe")

    ran = study.json(
        "run", "--stage", "F", "--summarizer", HAIKU, "--assembler", SOL, *ARMS,
        "--arm", "P08", *WORD,
    )  # fmt: skip

    assert (ran["ran"], ran["invalid"]) == (3, 0)
    kinds = [kind for kind, *_ in study.fake.calls]
    assert kinds.count("draft") == 1


def test_a_failed_shared_draft_ends_the_full_size_step(study):
    (study.root / "cases" / "f01").mkdir()
    for name in ("log.jsonl", "key.json"):
        shutil.copyfile(study.root / "cases" / "m01" / name,
                        study.root / "cases" / "f01" / name)  # fmt: skip
    study.setup()
    study.cli("probe")
    bad = EvalFake(reply=lambda kind, text: "no" if kind == "draft" else text)
    one = ["run", "--stage", "F", "--summarizer", HAIKU, "--assembler", SOL, *ARMS]

    first = study.json(*one, *WORD, fake=bad)

    assert first["ran"] == 1 and "shared draft failed" in first["stopped"]
    again = study.json(*one, *WORD, fake=bad)
    assert again["ran"] == 0 and "shared draft failed" in again["stopped"]


def test_a_stage_that_stopped_itself_needs_the_word_to_go_on(study, monkeypatch):
    study.setup()
    study.cli("probe")
    study.cli("run", "--stage", "A", "--arm", "A-claude-haiku-5-5")
    monkeypatch.setitem(eval_cli.TABLE_TOKENS, "B", 1)  # anything is twice too much
    one = ["run", "--stage", "B", "--summarizer", HAIKU, "--arm", "B-gpt-6-1-sol"]

    stopped = study.json(*one)

    assert stopped["ran"] == 1 and "more than twice" in stopped["stopped"]
    assert "stopped itself before" in study.cli(*one, code=1)
    again = study.json(*one, "--word-millions", "1")
    assert (again["ran"], again["stopped"]) == (1, "")
    spent = json.loads((study.folder / "spent.json").read_text())["B"]
    assert spent["tokens"] == stopped["input_tokens"] + again["input_tokens"]


@pytest.mark.parametrize(
    ("p_mean", "gates", "carried"),
    [(0.85, 0, True), (0.84, 0, False), (0.90, 1, False)],
)
def test_the_carry_over_rule(p_mean, gates, carried):
    assert stagep.carried_over(p_mean, 0.90, gates) is carried


# ---- how a run with no document counts ----------------------------------------


def test_a_degraded_run_counts_as_zero_and_a_scorer_failure_as_invalid(study):
    study.setup()
    study.cli("probe")
    bad = EvalFake(reply=lambda kind, text: "no" if kind == "reviewer" else text)
    study.cli("run", "--stage", "pilot", "--arm", "C1", fake=bad)
    (study.root / "cases" / "s02" / "key.json").write_text("{")

    record = next(r for r in study.records("pilot") if r["case_id"] == "s01")
    assert record["document"] is None
    scored = stagep.score_run(record, study.root)
    assert (scored["kfr"], scored["invalid"]) == (0.0, [])
    broken = next(r for r in study.records("pilot") if r["case_id"] == "s02")
    assert stagep.score_run(broken, study.root)["invalid"] == ["H3"]


def test_a_combination_with_qwen_is_in_the_review_screen_only(study):
    study.setup()
    study.cli("probe")

    said = study.cli(
        "run", "--stage", "C", "--summarizer", HAIKU, "--assembler", SOL,
        "--arm", "Q1", *WORD, code=1,
    )  # fmt: skip

    assert "C-screen only" in said
