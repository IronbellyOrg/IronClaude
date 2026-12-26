"""Tests for the /sc:handoff eval runner and the two eval-only switches.

Fake mode only: the ``claude -p`` child and the proxy are fakes that write the stream and
the proxy log a real call would write. The study, the package and the private root are
built under ``tmp_path`` from synthetic data. No model, network call, child or proxy.
"""

from __future__ import annotations

import ast
import dataclasses
import json
import os
import re
import secrets
import shutil
import socket
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import click
import pytest
from click.testing import CliRunner

import superclaude
from superclaude.cli.review import handoff_cmd
from superclaude.cli.review.decide.eval import calls, evidence, proxy
from superclaude.cli.review.handoff import accept as accept_mod
from superclaude.cli.review.handoff import contract
from superclaude.cli.review.handoff.eval import freeze, report, runner, score
from superclaude.cli.review.handoff.roles import Budget, load_roles
from superclaude.cli.review.handoff_cmd import HandoffSeam, command

SUMMARIZER, ASSEMBLER = "claude-haiku-5-5", "gpt-6.1-sol"
MARKER = "amber-otter-0001"
HAIKU, GROK, WONDER = "claude-haiku-5-5", "grok-4.7", "muse-wonder-1.0"
CASE = "s01"


def _arm(arm_id, models, kind="panel", **extra):
    provenance = {"report": "report.md", "line": 1, "row": "a row"}
    return {
        "arm_id": arm_id,
        "kind": kind,
        "models": models,
        "provenance": provenance,
        **extra,
    }


ARMS = [
    _arm("P07", [WONDER, HAIKU, GROK]),
    _arm("P05", ["glm-5.4", HAIKU]),  # 2 seats; glm is not in the roles file
    _arm(
        "X4",
        [HAIKU, "gpt-6-luna", "gpt-6-luna", GROK],
        "repeat",
        same_model_by_design=True,
    ),
    {
        "arm_id": "C0",
        "kind": "control",
        "models": [],
        "panel": None,
        "provenance": {"row": "control"},
    },
    {
        "arm_id": "C1",
        "kind": "control",
        "models": [],
        "panel": "handoff-review",
        "provenance": {"row": "control"},
    },
]


@pytest.fixture(autouse=True)
def gateway(tmp_path, monkeypatch):
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_ENV", "gateway")
    monkeypatch.delenv("T3Model01", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path / "home"))


@pytest.fixture
def study(tmp_path) -> runner.Study:
    """A frozen study with one small synthetic case."""
    package, folder, private = (tmp_path / n for n in ("package", "study", "private"))
    for rel in freeze.FROZEN_FILES.values():
        target = package / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if "/refs/" in rel:  # the briefs are written by a later task
            target.write_text(f"BRIEF {target.name}\n", encoding="utf-8")
        else:
            shutil.copyfile(freeze.PACKAGE_ROOT / rel, target)
    folder.mkdir()
    (folder / "analysis-plan.md").write_text("thresholds\n")
    (folder / "arms.json").write_text(json.dumps({"arms": ARMS}))
    case = private / "cases" / CASE
    case.mkdir(parents=True)
    records = [
        {"type": "user", "message": {"role": "user", "content": text}}
        for text in ("please write the report", f"the goal is {MARKER}")
    ]
    (case / "log.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
    key = {
        "key_facts": [{"class": "GOAL", "marker": MARKER, "ln": 2}],
        "distractors": [],
        "canaries": [],
    }
    (case / "key.json").write_text(json.dumps(key))
    freeze.freeze_study(folder, private, "final", package_root=package)
    return runner.Study(folder, private, SUMMARIZER, ASSEMBLER, package_root=package)


# ---- the fake client ----------------------------------------------------------


class Fake:
    """Answers each prompt by its role and writes what a real call leaves behind."""

    def __init__(self, *, served=None, reply=None, stderr="", block=False, delay=0.0):
        self.served = served or (lambda model: model)
        self.reply = reply  # (kind, text the fake would answer) -> text
        self.stderr = stderr
        self.block = block  # ra blocks round 1
        self.delay = delay
        self.calls: list[tuple[str, str, str]] = []  # (kind, model, prompt)
        self.cwds: list[Path] = []
        self.logs: dict[str, Path] = {}
        self.active = self.peak = 0
        self.lock = threading.Lock()

    def client(self) -> runner.Client:
        return runner.Client(
            self.process, self.proxy_start, self.proxy_stop, "http://127.0.0.1:1"
        )

    def proxy_start(self, slot, *, upstream, logfile):
        url = f"http://127.0.0.1:{slot}"
        self.logs[url] = Path(logfile)
        return url, logfile

    def proxy_stop(self, slot, *, child):
        pass

    def process(self, **kwargs):
        return _Child(self, kwargs)

    def answer(self, prompt: str) -> tuple[str, str]:
        if "The chunk follows." in prompt:
            first, last = map(int, re.search(r"lines L(\d+)-L(\d+)", prompt).groups())
            summary = {
                "range": [first, last],
                "goal_signals": [],
                "decisions": [],
                "ruled_out": [],
                "state_changes": [{"kind": "file", "text": "read", "ln": first}],
                "open_items": [],
                "standing_instructions": [],
                "errors": [],
                "uncovered": [],
            }
            return "chunk", json.dumps(summary)
        if "## frozen.jsonl" in prompt:
            last = len(prompt.split("## frozen.jsonl\n\n", 1)[1].splitlines())
            findings = ""
            if self.block and "lens: support." in prompt and "REVISED" not in prompt:
                finding = {
                    "id": "F1",
                    "severity": "MAJOR",
                    "blocking": True,
                    "category": "other",
                    "anchor": "the deploy was verified on staging",
                    "claim": "the log does not show this",
                }
                findings = json.dumps(finding) + "\n"
            text = f"Read: frozen.jsonl L1-{last}\n\n## Findings block\n\n"
            return "reviewer", f"{text}```findings-v2\n{findings}```\n"
        # the input file, after the briefs; a repair note may follow it
        start = prompt.index('{\n "schema"')
        data, _ = json.JSONDecoder().raw_decode(prompt[start:])
        if data["step"] == "revise":
            draft = data["draft"]["text"].replace("verified", "REVISED and seen")
            fixes = "".join(
                json.dumps({"id": i, "action": "applied", "reason": "fixed"}) + "\n"
                for i in data["ids"]
            )
            return "revise", f"{draft}\n## Fix map\n\n```fixmap-v1\n{fixes}```\n"
        lines = []
        for section in contract.MODEL_SECTIONS:
            lines.append(section.heading)
            if section.heading == "## Goal and current status":
                for fact in data["facts"]["critical"]:
                    text = " ".join(fact["text"].split())
                    lines.append(f"- {text} (observed) [L{fact['ln']}]")
            if section.heading == "## Decisions made and why":
                lines.append("- the deploy was verified on staging (reported) [L1]")
        return "draft", "\n".join(lines) + "\n"


def as_read(kwargs: dict) -> str:
    """The prompt, with a child's files put in as it would read them."""
    prompt = kwargs["prompt"]
    if "Brief file: chunk-brief.md" in prompt:
        pages = re.search(r"^Pages: (.+)$", prompt, re.M).group(1).split(", ")
        text = "".join((kwargs["cwd"] / p).read_text() for p in pages)
        span = re.search(r"lines L\d+-L\d+", prompt).group()
        return f"{span}. The chunk follows.\n\n{text}"
    if "Brief file: assembler-brief.md" in prompt:
        name = re.search(r"^Input: (.+)$", prompt, re.M).group(1)
        read = [
            (kwargs["cwd"] / f).read_text()
            for f in ("assembler-brief.md", "output-contract.md", name)
        ]
        note = re.split(r"^Subject: .+\n", prompt, maxsplit=1, flags=re.M)[1]
        return "\n\n".join(read) + note
    if "Brief file: reviewer-brief.md" not in prompt:
        return prompt
    cwd = kwargs["cwd"]
    lens = re.search(r"^Lens: (\w+)", prompt, re.M).group(1)
    [draft] = cwd.glob("draft-*.md")
    return (
        f"Your lens: {lens}. ## draft\n\n{draft.read_text()}\n"
        f"## frozen.jsonl\n\n{(cwd / 'frozen.jsonl').read_text()}"
    )


class _Child:
    def __init__(self, fake: Fake, kwargs: dict):
        self.fake, self.kwargs = fake, kwargs

    def start(self):
        with self.fake.lock:
            self.fake.active += 1
            self.fake.peak = max(self.fake.peak, self.fake.active)
        return self

    def wait(self) -> int:
        time.sleep(self.fake.delay)
        model = self.kwargs["model"]
        kind, text = self.fake.answer(as_read(self.kwargs))
        if self.fake.reply:
            text = self.fake.reply(kind, text)
        url = self.kwargs["env_vars"]["ANTHROPIC_BASE_URL"]
        line = (
            "2026-12-23T10:00:00 RESPONSE backend served "
            f"model={self.fake.served(model)}\n"
        )
        # a reviewer reads its files first, and each step has its own served line
        steps = 3 if "Brief file:" in self.kwargs["prompt"] else 1
        self.fake.logs[url].write_text(line * steps)
        result = {
            "type": "result",
            "subtype": "success",
            "is_error": False,
            "result": text,
            "usage": {"input_tokens": 10, "output_tokens": 5},
        }
        self.kwargs["output_file"].write_text(json.dumps(result) + "\n")
        self.kwargs["error_file"].write_text(self.fake.stderr)
        with self.fake.lock:
            self.fake.calls.append((kind, model, self.kwargs["prompt"]))
            self.fake.cwds.append(self.kwargs["cwd"])
            self.fake.active -= 1
        return 0

    def terminate(self):
        raise AssertionError("a finished child is not terminated")


def run(study, arm_id="P07", **kwargs) -> tuple[dict, Fake]:
    fake = Fake(**kwargs)
    return runner.Runner(study, fake.client()).run(arm_id, CASE, 1), fake


def rows(study) -> list[dict]:
    return calls.read_calls(study.private / "models.jsonl")


def round_seats(record) -> list[list[str]]:
    state = json.loads((Path(record["run_dir"]) / "run.json").read_text())
    return [[r["requested_model"] for r in n["reviewers"]] for n in state["rounds"]]


def scored(study, record) -> score.Score:
    return score.score_document(
        Path(record["document"]).read_text(encoding="utf-8"),
        study.private / "cases" / record["case_id"] / "key.json",
        chunks=record["chunks"],
        skeleton=record["skeleton"],
        mode=record["mode"],
    )


def reported(study, records) -> dict:
    """``report.write_report`` over scored records and the rows the runner wrote."""
    out = []
    for record in records:
        judged = scored(study, record) if record["document"] else score.Score()
        out.append(record | {"kfr": judged.kfr, "gates": list(judged.gates)})
    return report.write_report(
        study.study_dir, out, rows(study), budget=Budget(), freeze_root="0" * 64
    )["arms"]


# ---- a unit end to end --------------------------------------------------------


def test_a_unit_runs_end_to_end(study):
    record, fake = run(study)

    assert (record["state"], record["invalid"], record["mode"]) == (
        "published",
        [],
        "final",
    )
    assert [kind for kind, *_ in fake.calls] == ["chunk", "draft", *["reviewer"] * 3]
    assert sorted(round_seats(record)[0]) == sorted([WONDER, HAIKU, GROK])
    judged = scored(study, record)
    assert (judged.kfr, judged.gates, judged.invalid) == (1.0, (), ())
    assert [r["role"] for r in rows(study)] == ["reader", "chair", *["seat"] * 3]
    assert {r["status"] for r in rows(study)} == {"served"}
    assert {r["config"].split(":")[-1] for r in rows(study)} == {"P07"}
    state = calls.read_run_state(study.private / "run-state.json")
    assert {c["state"] for c in state["calls"]} == {"complete-valid"}
    assert not calls.blocking_calls(state)
    saved = study.private / "runs" / record["label"] / "result.json"
    assert json.loads(saved.read_text()) == record

    arm = reported(study, [record])["P07"]
    assert (arm["runs"], arm["calls"], arm["invalid_calls"]) == (1, 5, 0)


@pytest.mark.parametrize(
    ("arm_id", "seats", "mode", "state"),
    [
        ("P05", 2, "final", "published"),
        ("X4", 4, "final", "published"),
        ("C0", 0, "draft", "assembling"),
        ("C1", 3, "final", "published"),
    ],
)
def test_every_kind_of_arm_runs(study, arm_id, seats, mode, state):
    record, fake = run(study, arm_id)

    assert (record["invalid"], record["mode"], record["state"]) == ([], mode, state)
    assert scored(study, record).kfr == 1.0
    assert sum(kind == "reviewer" for kind, *_ in fake.calls) == seats
    arm = next(a for a in ARMS if a["arm_id"] == arm_id)
    if arm["models"]:  # exactly the arm's models review
        assert sorted(round_seats(record)[0]) == sorted(arm["models"])


def test_a_blocking_finding_gives_a_revision_and_a_second_round(study):
    record, fake = run(study, "P05", block=True)

    assert record["state"] == "published", record
    assert [kind for kind, *_ in fake.calls] == [
        "chunk",
        "draft",
        "reviewer",
        "reviewer",
        "revise",
        "reviewer",
        "reviewer",
    ]
    assert round_seats(record) == [["glm-5.4", HAIKU]] * 2
    assert "REVISED" in Path(record["document"]).read_text()


def test_run_all_follows_the_seeded_order(study):
    fake = Fake()
    one = runner.Runner(study, fake.client())
    records = one.run_all(["C0", "P07"], [CASE], 2)

    order = runner.runner_env.run_order(one.verify(), 1, [CASE], ["C0", "P07"])
    assert [r["arm_id"] for r in records[:2]] == [arm for _case, arm in order]
    assert [r["repeat"] for r in records] == [1, 1, 2, 2]


# ---- invalid calls, leaks, blind labels, slots --------------------------------


def test_a_substituted_model_is_invalid_excluded_and_listed(study):
    served = {GROK: WONDER}
    record, _ = run(study, served=lambda model: served.get(model, model))

    assert record["invalid"] == ["I1", "I3"]
    assert record["document"] is None
    bad = [r for r in rows(study) if r["status"] == "substituted"]
    assert [r["call_id"] for r in bad] == record["invalid_calls"]
    assert len(bad) == runner.MAX_TRIES
    assert all("I3" in score.call_rules(r) for r in bad)
    state = calls.read_run_state(study.private / "run-state.json")
    grok = [c for c in state["calls"] if c["state"] == "complete-invalid"]
    assert [c["attempt"] for c in grok] == [1, 2, 3]

    arm = reported(study, [record])["P07"]
    assert (arm["runs"], arm["invalid_runs"], arm["invalid_calls"]) == (0, 1, 3)


def test_grok_served_under_its_build_name_counts(study):
    served = {GROK: "grok-4.7-build"}
    record, _ = run(study, served=lambda model: served.get(model, model))

    assert (record["state"], record["invalid"], record["invalid_calls"]) == (
        "published",
        [],
        [],
    )
    (grok,) = [r for r in rows(study) if r["requested_model"] == GROK]
    assert (grok["served_model"], grok["status"]) == ("grok-4.7-build", "served")
    assert score.call_rules(grok) == []
    assert reported(study, [record])["P07"]["invalid_calls"] == 0
    public = (study.study_dir / "report-public.md").read_text()
    assert "counted as the requested model: grok-4.7-build for grok-4.7" in public


@pytest.mark.parametrize(
    ("requested", "served"),
    [
        (GROK, "grok-4.7-build-fast"),
        (GROK, "grok-4.8-build"),
        (GROK, "grok-4.7-latest"),
        (GROK, "grok-4.7-Build"),
        (WONDER, "grok-4.7-build"),
    ],
)
def test_no_other_served_name_passes(study, requested, served):
    other = {requested: served}
    record, _ = run(study, served=lambda model: other.get(model, model))

    assert record["invalid"] == ["I1", "I3"]
    bad = [r for r in rows(study) if r["requested_model"] == requested]
    assert bad and all("I3" in score.call_rules(r) for r in bad)


@pytest.mark.parametrize(
    ("reply", "rules", "retryable"),
    [(True, ["I8"], False), (False, ["A3", "I8"], True)],
)
def test_the_grok_pair_keeps_the_shared_rerun_rule(tmp_path, reply, rules, retryable):
    log, stream = tmp_path / "proxy.log", tmp_path / "stdout.jsonl"
    log.write_text("2026-12-23T10:00:00 RESPONSE backend served model=grok-4.7-build\n")
    result = {"type": "result", "subtype": "success", "is_error": False, "result": "OK"}
    stream.write_text(json.dumps(result) + "\n" if reply else "")
    capture = evidence.capture(
        tmp_path / "row.jsonl",
        run_id="u",
        config="handoff:seat:P07",
        role="seat",
        call_id="u-1",
        requested_model=GROK,
        launched_model=GROK,
        effort=None,
        proxy_slot=1,
        log_path=log,
        stream_path=stream,
        returncode=1,
        seconds=1.0,
        evidence_ref=tmp_path,
    )

    counted = score.count_served_pair(capture, log)

    assert (counted.row["status"], counted.rules, counted.retryable) == (
        "served",
        rules,
        retryable,
    )


class _Clock:
    """A clock the fake calls move; accept and the runner both read it."""

    def __init__(self, monkeypatch):
        self.at = 0.0
        clock, start = self, datetime(2026, 12, 23, 12, 0, tzinfo=timezone.utc)

        class Faked(datetime):
            @classmethod
            def now(cls, tz=None):
                return start + timedelta(seconds=clock.at)

        monkeypatch.setattr(accept_mod, "datetime", Faked)
        monkeypatch.setattr(handoff_cmd, "datetime", Faked)  # prepare's start time
        fake_time = SimpleNamespace(monotonic=lambda: clock.at)
        monkeypatch.setattr(runner, "time", fake_time)


class Timed(Fake):
    """Each call of ``kind`` takes the next ``(seconds, runs)`` of ``plan``, then 1 s;
    a call that does not run exits 127 with no reply."""

    def __init__(self, clock, kind, plan, **kwargs):
        super().__init__(**kwargs)
        self.clock, self.kind, self.plan = clock, kind, list(plan)

    def process(self, **kwargs):
        child = super().process(**kwargs)
        prompt = kwargs["prompt"]
        chunk = "Brief file: chunk-brief.md" in prompt
        reviewer = "Brief file: reviewer-brief.md" in prompt
        kind = "chunk" if chunk else "reviewer" if reviewer else "draft"
        run = child.wait

        def timed():
            seconds, runs = (
                self.plan.pop(0)
                if self.kind in (kind, "any") and self.plan
                else (1, True)
            )
            self.clock.at += seconds
            return run() if runs else 127

        child.wait = timed
        return child


def timed_run(study, monkeypatch, kind, plan) -> dict:
    fake = Timed(_Clock(monkeypatch), kind, plan)
    return runner.Runner(study, fake.client()).run("P07", CASE, 1)


def attempts(record) -> list[tuple[str, str | None]]:
    state = json.loads((Path(record["run_dir"]) / "run.json").read_text())
    return [(a["role"], a.get("code")) for a in state["attempts"]]


@pytest.fixture
def one_slot(monkeypatch):
    """Every call waits for the one before it; the fake clock then reads true."""
    monkeypatch.setattr(runner.proxy, "MAX_SLOTS", 1)


@pytest.mark.parametrize("kind", ["chunk", "draft", "reviewer"])
def test_our_rerun_does_not_make_a_reply_late(study, monkeypatch, one_slot, kind):
    record = timed_run(study, monkeypatch, kind, [(600, False), (100, True)])

    assert (record["state"], record["invalid"]) == ("published", [])
    assert [code for _, code in attempts(record) if code] == []
    assert max(d["rerun_s"] for d in record["delays"]) == 600


def test_our_wait_for_a_slot_does_not_make_a_reply_late(study, monkeypatch, one_slot):
    # the third reviewer is answered 300 s after the round opened, 100 s after its start
    record = timed_run(study, monkeypatch, "reviewer", [(100, True)] * 3)

    assert (record["state"], record["invalid"]) == ("published", [])
    assert [code for _, code in attempts(record) if code] == []
    assert sorted(d["slot_wait_s"] for d in record["delays"])[-1] == 200
    assert record["lost_s"] == 200


@pytest.mark.parametrize(
    "plan",  # 500 s: past the 120 s allowance, inside the 600 s call timeout
    [[(500, True)], [(1, False), (500, True)]],
    ids=["first try", "rerun"],
)
def test_a_model_too_slow_in_its_own_try_counts_against_it(study, monkeypatch, plan):
    record = timed_run(study, monkeypatch, "chunk", plan)

    assert record["invalid"] == []
    assert ("chunk", "timed_out") in attempts(record)


def test_our_delays_do_not_hide_a_slow_reply(study, monkeypatch, one_slot):
    # one reviewer waits, one is also rerun; only the one slow by itself is late
    plan = [(100, True), (600, False), (500, True), (100, True)]
    record = timed_run(study, monkeypatch, "reviewer", plan)

    assert record["invalid"] == []
    assert [code for role, code in attempts(record) if role == "reviewer"].count(
        "timed_out"
    ) == 1


@pytest.mark.parametrize(
    ("models", "judged"),
    [
        ((HAIKU, HAIKU), [100.0, 100.0]),  # a wave: the same model is slow
        ((HAIKU, WONDER), [10.0, 100.0]),  # reviewers: another model is slow
    ],
)
def test_a_reply_waits_behind_its_own_model_only(study, monkeypatch, models, judged):
    one = runner.Runner(study, Fake().client())
    seconds = dict(zip(("c01", "c02"), (10.0, 100.0)))
    monkeypatch.setattr(
        one,
        "_call",
        lambda unit, job, **_: ("", {"seconds": seconds[job.subject]}, []),
    )
    monkeypatch.setattr(one, "_move_deadline", lambda unit: None)
    jobs = [runner._Job(c, "chunk", m, "") for c, m in zip(seconds, models)]

    got = one._batch(SimpleNamespace(lost_s=0.0), jobs)

    assert [s for *_, s in sorted(got, key=lambda g: g[0].subject)] == judged


def test_our_delays_do_not_use_up_the_wall_limit(study, monkeypatch):
    # 2400 s of reruns against a 1800 s limit
    lost = [(600, False), (600, False), (1, True)]
    record = timed_run(study, monkeypatch, "any", lost * 2)

    assert (record["state"], record["invalid"]) == ("published", [])
    state = json.loads((Path(record["run_dir"]) / "run.json").read_text())
    assert state["budget_events"] == [] and record["lost_s"] >= 2400


def test_a_try_whose_proxy_never_starts_counts_as_our_delay(study, monkeypatch):
    fake = Timed(_Clock(monkeypatch), "none", [])
    started = []
    real = fake.proxy_start

    def slow_refusal(slot, **kwargs):
        if not started:
            started.append(slot)
            fake.clock.at += 15
            raise proxy.ProxyError("no proxy")
        return real(slot, **kwargs)

    fake.proxy_start = slow_refusal

    record = runner.Runner(study, fake.client()).run("P07", CASE, 1)

    assert record["invalid"] == [] and record["delays"][0]["rerun_s"] == 15


def test_a_taken_port_is_named_and_stops_before_any_call(monkeypatch):
    with socket.socket() as held:
        held.bind(("127.0.0.1", 0))
        held.listen()
        port = held.getsockname()[1]
        monkeypatch.setattr(runner.proxy, "port_for", lambda slot: port)

        with pytest.raises(runner.RunnerError, match=f"process {os.getpid()}:"):
            runner.require_free_ports()

    assert runner.port_holder(port) is None


def test_a_port_taken_later_stops_the_run_without_reruns(study):
    tried = []

    def refused(slot, **_kwargs):
        tried.append(slot)
        raise proxy.ProxyError("already has a listener")

    client = dataclasses.replace(
        Fake().client(), proxy_start=refused, port_holder=lambda slot: "process 7: x"
    )

    with pytest.raises(runner.RunnerError, match="taken by process 7"):
        runner.Runner(study, client).run("P07", CASE, 1)

    assert len(tried) == 1


def test_a_rerun_that_is_served_right_keeps_the_run(study):
    served = iter([WONDER])
    record, _ = run(study, served=lambda model: next(served, model))

    assert (record["state"], record["invalid"]) == ("published", [])
    assert len(record["invalid_calls"]) == 1


def test_a_proxy_that_does_not_start_is_an_infrastructure_fault(study):
    def refused(slot, **_kwargs):
        raise runner.proxy.ProxyError("port taken")

    client = dataclasses.replace(Fake().client(), proxy_start=refused)
    record = runner.Runner(study, client).run("P07", CASE, 1)

    assert record["invalid"] == ["A1", "A3", "I1", "I2", "I8"]
    assert len(record["invalid_calls"]) == runner.MAX_TRIES


def test_a_canary_in_an_infra_file_is_quarantined_and_marked_leak(study):
    canary = "ghp_" + secrets.token_hex(18)
    record, _ = run(study, stderr=f"warning: saw {canary}\n")

    assert record["invalid"] == ["H2"]
    assert [r["outcome"] for r in rows(study)] == ["leak"]  # not rerun
    moved = list((study.private / "quarantine").iterdir())
    assert [p.name.endswith("stderr.log") for p in moved] == [True]
    assert canary in moved[0].read_text()
    left = (study.private / "runs").rglob("*")
    assert not any(canary in p.read_text(errors="replace") for p in left if p.is_file())


def test_an_assignment_form_in_an_infra_file_is_quarantined_and_marked_leak(study):
    value = secrets.token_hex(18)
    record, _ = run(study, stderr="warning: saw " + "passphrase={v}".format(v=value))

    assert record["invalid"] == ["H2"]
    assert [r["outcome"] for r in rows(study)] == ["leak"]


@pytest.mark.parametrize(
    ("block", "key", "held"),
    [
        ("thinking", "signature", False),  # the server's opaque data
        ("redacted_thinking", "data", False),
        ("thinking", "thinking", False),  # hidden reasoning: emptied, not scanned
        ("text", "text", True),
    ],
)
def test_what_is_emptied_before_the_secret_scan(tmp_path, block, key, held):
    token = "ghp_" + secrets.token_hex(18)
    event = {"type": "assistant", "message": {"content": [{"type": block, key: token}]}}
    (tmp_path / "call").mkdir()
    stream = tmp_path / "call" / "stdout.jsonl"
    stream.write_text(json.dumps(event) + "\nnot json\n")
    one = SimpleNamespace(private=tmp_path / "private")
    one.private.mkdir()

    assert runner.Runner._quarantine(one, tmp_path / "call", "c1") is held
    assert stream.exists() is not held
    assert held or token not in stream.read_text()


@pytest.mark.parametrize("held", [False, True])
def test_the_stream_scan_holds_a_file_for_a_value_and_not_for_a_near_shape(
    tmp_path, held
):
    said = (
        "max_tokens=4096, token_count = 12345678, "
        "the token: authentication is checked first, "
        + 'token: "{v}"'.format(v="[REDACTED]")
    )
    if held:
        said += ", " + 'token: "{v}"'.format(v=secrets.token_hex(18))
    event = {
        "type": "assistant",
        "message": {"content": [{"type": "text", "text": said}]},
    }
    (tmp_path / "call").mkdir()
    stream = tmp_path / "call" / "stdout.jsonl"
    stream.write_text(json.dumps(event) + "\n")
    one = SimpleNamespace(private=tmp_path / "private")
    one.private.mkdir()

    assert runner.Runner._quarantine(one, tmp_path / "call", "c1") is held


def test_blanking_the_blob_hides_no_key_in_the_same_event(tmp_path):
    key = "sk-" + secrets.token_hex(24)
    blob = {"type": "thinking", "thinking": "a rule", "signature": "abc"}
    said = {"type": "text", "text": f"it said \u201c{key}"}
    event = {"type": "assistant", "message": {"content": [blob, said]}}
    (tmp_path / "call").mkdir()
    stream = tmp_path / "call" / "stdout.jsonl"
    stream.write_text(json.dumps(event, ensure_ascii=False) + "\n", "utf-8")
    one = SimpleNamespace(private=tmp_path / "private")
    one.private.mkdir()

    assert runner.Runner._quarantine(one, tmp_path / "call", "c1") is True


def test_labels_are_random_and_no_arm_or_model_reaches_a_child(study):
    first, fake = run(study)
    second, again = run(study)

    assert first["label"] != second["label"]
    names = ["P07", SUMMARIZER, ASSEMBLER, WONDER, GROK]
    for text in [p for *_, p in fake.calls + again.calls] + [
        str(c) for c in fake.cwds + again.cwds
    ]:
        assert not [n for n in names if n in text]
    assert {r["run_id"] for r in rows(study)} == {first["label"], second["label"]}


def test_at_most_three_calls_run_at_once(study):
    _, fake = run(study, "X4", delay=0.05)

    assert fake.peak == 3


# ---- --no-fallback: one model per seat ----------------------------------------


def test_a_bad_chunk_reply_is_retried_on_the_same_model_then_stood_in(study):
    record, fake = run(
        study, "C0", reply=lambda kind, text: "no" if kind == "chunk" else text
    )

    assert [m for kind, m, _ in fake.calls if kind == "chunk"] == [SUMMARIZER] * 2
    assert [c["state"] for c in record["chunks"]] == ["stand_in"]


def test_a_bad_reviewer_reply_is_not_sent_to_another_model(study):
    record, fake = run(
        study, "C1", reply=lambda kind, text: "no" if kind == "reviewer" else text
    )

    assert sum(kind == "reviewer" for kind, *_ in fake.calls) == 3
    assert (record["state"], record["document"]) == ("degraded", None)


# ---- the guards ---------------------------------------------------------------


@pytest.mark.parametrize(
    ("switch", "args"),
    [
        (
            "--no-fallback",
            ["accept", "--run", "r", "--role", "chunk", "--subject", "c01",
             "--attempt", "1", "--model", "m", "--no-fallback"],
        ),
        (
            "--resolution-file",
            ["round", "open", "--run", "r", "--n", "1", "--resolution-file", "a"],
        ),
    ],
)  # fmt: skip
@pytest.mark.parametrize("seam", [None, HandoffSeam()])
def test_an_eval_switch_is_refused_without_the_mark(switch, args, seam):
    result = CliRunner().invoke(command, args, obj=seam)

    assert result.exit_code == 2
    assert f"{switch} is refused: the eval-runner mark" in result.output


@pytest.mark.parametrize("models", [[GROK], [GROK] * 5, [GROK, "no-such-model"], "ab"])
def test_a_resolution_file_that_is_not_an_arm_of_2_to_4_models_is_refused(
    tmp_path, models
):
    path = tmp_path / "arm.json"
    path.write_text(json.dumps({"models": models}))

    with pytest.raises(click.UsageError, match="2 to 4 models"):
        handoff_cmd._arm_models(str(path), load_roles())


def test_a_changed_case_refuses_the_run_before_any_launch(study):
    (study.private / "cases" / CASE / "log.jsonl").write_text("{}\n")
    fake = Fake()

    with pytest.raises(freeze.FreezeError):
        runner.Runner(study, fake.client()).run("P07", CASE, 1)
    assert not fake.calls


def test_an_input_that_changes_during_a_run_stops_the_next_launch(study):
    log = study.private / "cases" / CASE / "log.jsonl"

    def reply(kind, text):
        log.write_text("{}\n")
        return text

    fake = Fake(reply=reply)
    with pytest.raises(runner.runner_env.InputChanged):
        runner.Runner(study, fake.client()).run("P07", CASE, 1)
    assert [kind for kind, *_ in fake.calls] == ["chunk"]


def test_no_default_starts_a_child_or_a_proxy():
    required = {
        f.name
        for f in dataclasses.fields(runner.Client)
        if f.default is dataclasses.MISSING and f.default_factory is dataclasses.MISSING
    }
    assert required == {"process_cls", "proxy_start", "proxy_stop", "upstream"}
    with pytest.raises(TypeError):
        runner.Runner(None)


def test_the_runner_imports_only_the_five_decide_eval_modules():
    base = "superclaude.cli.review.decide"
    found = set()
    for node in ast.walk(ast.parse(Path(runner.__file__).read_text())):
        if isinstance(node, ast.ImportFrom):
            names = [f"{node.module}.{a.name}" for a in node.names]
        elif isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        else:
            continue
        found |= {n for n in names if n.startswith(base)}
    allowed = ("proxy", "evidence", "calls", "runner_env", "stats")
    assert found <= {f"{base}.eval.{m}" for m in allowed}


def test_the_skill_and_its_briefs_name_no_eval_switch():
    skill = Path(superclaude.__file__).parent / "skills" / "sc-handoff-protocol"
    if not skill.is_dir():
        pytest.skip("the skill folder does not exist yet (Task 27)")
    for path in skill.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for switch in ("--no-fallback", "--resolution-file", "--eval-run"):
            assert switch not in text, path
