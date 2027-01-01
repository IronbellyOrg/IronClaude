"""`superclaude review combo-eval` (issue 920). No model, no network."""

from __future__ import annotations

import json
import os
import re
import shutil
import tempfile
from pathlib import Path

import click
import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.pipeline.process import ClaudeProcess
from superclaude.cli.review import review_group
from superclaude.cli.review.caller_eval import run as runs
from superclaude.cli.review.combo_eval import run, score
from superclaude.cli.review.combo_eval import study as studies
from superclaude.cli.review.decide.eval import proxy

SONNET, HAIKU, LUNA = "claude-sonnet-5-6", "claude-haiku-5-5", "gpt-6-luna"
JUDGE, SOL, WONDER = "claude-opus-5-6", "gpt-6.1-sol", "muse-wonder-1.0"
CHECKER = "muse-wonder-full-1.0"


def cli(*args):
    return CliRunner().invoke(main, ["review", "combo-eval", *map(str, args)])


def write(path: Path, data) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data if isinstance(data, str) else json.dumps(data))
    return path


def key_items(cid: str, n: int = 2) -> list[dict]:
    return [
        {
            "id": f"D{i:02d}",
            "blocking": i <= 1,
            "text": f"{cid}: rule {i} contradicts the limit",
            "quote": f"{cid} line {i}",
        }
        for i in range(1, n + 1)
    ]


def make_study(
    root: Path, defect=("S1", "T1"), clean=("S6",), repeats=3, arms=None, **data
) -> Path:
    arms = arms or [
        {"id": "sonnet", "seats": [SONNET]},
        {"id": "haiku", "seats": [HAIKU]},
        {"id": "luna-pair", "seats": [HAIKU, LUNA, LUNA]},
    ]
    study = {
        "schema": "combo-eval-study/1",
        "baselines": ["sonnet"],
        "primary": "luna-pair",
        "arms": arms,
        "families": {},
        "effort": "high",
        "repeats": repeats,
        "judge": JUDGE,
        "second_judges": [SOL, WONDER],
        "cases": list(defect),
        "clean": list(clean),
    }
    study.update(data)
    write(root / "study.json", study)
    for cid in (*defect, *clean):
        kind = "tasklist" if cid.startswith("T") else "spec"
        write(root / "cases" / cid / "case.json", {"kind": kind, "author": JUDGE})
        lines = "".join(f"{cid} line {i}\n" for i in range(1, 9))
        write(root / "cases" / cid / "input" / "doc.md", f"# {cid}\n{lines}")
        items = key_items(cid) if cid in defect else []
        write(root / "keys" / f"{cid}.json", {"items": items})
    return root


def preflight_record(root: Path, removed=(), extra=None) -> Path:
    models = {
        m: {"requested": m, "served": m, "removed": False, "listed": True}
        for m in (SONNET, HAIKU, LUNA, JUDGE, SOL, WONDER, CHECKER)
    }
    for model in removed:
        models[model] = {**models[model], "served": None, "removed": True}
    models.update(extra or {})
    return write(root / "preflight.json", {"models": models})


@pytest.fixture
def study(tmp_path) -> Path:
    return make_study(tmp_path / "study")


def edit(root: Path, change) -> None:
    path = root / "study.json"
    data = json.loads(path.read_text())
    change(data)
    path.write_text(json.dumps(data))


# ---------------------------------------------------------------- task 1: study and freeze


def test_group_is_registered_and_freeze_has_help():
    assert "combo-eval" in review_group.commands
    result = cli("freeze", "--help")
    assert result.exit_code == 0 and "--check" in result.output


def arm(aid, *seats):
    return lambda d: d["arms"].append({"id": aid, "seats": list(seats)})


def put(rel, data):
    return lambda root: write(root / rel, data)


@pytest.mark.parametrize(
    ("change", "named"),
    [
        (arm("x", "bad model"), "arms.x.seats: not a model id"),
        (arm("bad id", SONNET), "arms.id: not an id"),
        (lambda d: d["cases"].append("../x"), "cases: not an id"),
        (arm("x", SONNET, SONNET), "seated 2 times"),
        (arm("x", LUNA, LUNA, LUNA), "seated 3 times"),
        (lambda d: d.update(primary="nope"), "primary: no arm"),
        (lambda d: d.update(baselines=["nope"]), "baselines: no arm"),
        (lambda d: d.update(baselines=[]), "baselines: empty"),
        (lambda d: d.update(effort="huge"), "effort: not one of"),
        (lambda d: d.update(judge="who-knows"), "families: who-knows"),
        (arm("x", JUDGE), f"author: {JUDGE} is a seat model"),
    ],
)
def test_load_refuses_study_json(study, change, named):
    edit(study, change)
    result = cli("freeze", "--study", study)
    assert result.exit_code == 1 and named in result.output, result.output
    assert not (study / "freeze.json").exists()


@pytest.mark.parametrize(
    ("break_it", "named"),
    [
        (
            put(
                "keys/S1.json",
                {"items": [{**key_items("S1")[0], "quote": "not in the file"}]},
            ),
            "quote of D01: found in no input file",
        ),
        (
            put(
                "keys/S1.json",
                {"items": [{**key_items("S1")[0], "text": "S1 line 1"}]},
            ),
            "text of D01: found in an input file",
        ),
        (
            put("cases/S1/input/big.md", "x" * 60_000),
            "over 60000 together",
        ),
        (
            put("cases/S1/input/secret.md", "password = " + "a1" * 8),
            "redaction would change",
        ),
        (
            put("cases/S1/case.json", {"kind": "spec", "author": ""}),
            "author: empty",
        ),
        (
            put(
                "keys/S1.json",
                {"items": [{**key_items("S1")[0], "text": "password = " + "a1" * 8}]},
            ),
            "text of D01: holds text the redaction would change",
        ),
        (put("keys/S6.json", {"items": key_items("S6")}), "a clean case holds none"),
        (put("keys/S1.json", {"items": []}), "a defect case holds some"),
        (
            lambda root: (root / "cases/S1/input/link.md").symlink_to("/etc/hostname"),
            "a symlink or `..` is refused",
        ),
    ],
)
def test_load_refuses_cases_and_keys(study, break_it, named):
    break_it(study)
    result = cli("freeze", "--study", study, "--check")
    assert result.exit_code == 1 and named in result.output, result.output


def test_freeze_needs_every_model_in_preflight(study):
    result = cli("freeze", "--study", study)
    assert result.exit_code == 1 and "preflight.json is missing" in result.output
    preflight_record(study, removed=[WONDER])
    result = cli("freeze", "--study", study)
    assert result.exit_code == 1 and f"{WONDER} is marked removed" in result.output
    write(study / "preflight.json", {"models": {}})
    result = cli("freeze", "--study", study)
    assert result.exit_code == 1 and f"{SONNET} is not in" in result.output
    assert not (study / "freeze.json").exists()


def test_check_names_both_missing_records(study):
    result = cli("freeze", "--study", study, "--check")
    assert result.exit_code == 1
    assert "missing: freeze.json" in result.output
    assert "missing: preflight.json" in result.output


def test_check_lists_every_problem_when_validation_fails(study):
    preflight_record(study)
    assert cli("freeze", "--study", study).exit_code == 0
    (study / "keys/S1.json").unlink()
    (study / "preflight.json").unlink()
    write(study / "cases/T1/input/doc.md", "cut")
    result = cli("freeze", "--study", study, "--check")
    assert result.exit_code == 1
    for line in (
        "cannot read",
        "missing: preflight.json",
        "missing: study/keys/S1.json",
        "changed: study/cases/T1/input/doc.md",
    ):
        assert line in result.output, result.output


def damage(root: Path, how: str) -> None:
    path = root / "freeze.json"
    body = json.loads(path.read_text())
    if how == "folder":
        path.unlink()
        path.mkdir()
        return
    text = {"json": "{", "list": "[]"}.get(how)
    path.write_text(text or json.dumps({**body, "hash": "0"}))


@pytest.mark.parametrize("how", ["json", "list", "hash", "folder"])
def test_check_reports_a_damaged_freeze_beside_every_other_problem(study, how):
    preflight_record(study)
    assert cli("freeze", "--study", study).exit_code == 0
    damage(study, how)
    (study / "preflight.json").unlink()
    (study / "keys/S1.json").unlink()
    write(study / "cases/T1/input/doc.md", "cut")
    result = cli("freeze", "--study", study, "--check")
    assert result.exit_code == 1
    for line in ("is not a freeze record", "missing: preflight.json", "cannot read"):
        assert line in result.output, result.output
    listed = "changed: study/cases/T1/input/doc.md"
    if how == "hash":  # the record still lists its files, so they are still compared
        assert listed in result.output, result.output
    else:
        assert "cannot be listed" in result.output, result.output


def test_check_reports_a_damaged_preflight_record(study):
    write(study / "preflight.json", "{")
    result = cli("freeze", "--study", study, "--check")
    assert result.exit_code == 1
    for line in ("preflight.json is not valid JSON", "missing: freeze.json"):
        assert line in result.output, result.output


def test_check_names_every_bad_field_case_and_key_item(study):
    edit(study, lambda d: d.update(effort="huge", repeats=0, primary=["sonnet"]))
    edit(study, lambda d: d["baselines"].append(["haiku"]))
    write(study / "cases/S1/case.json", {"kind": "poem", "author": JUDGE})
    write(study / "cases/T1/case.json", {"kind": "tasklist", "author": ""})
    bad = [{**i, "quote": "nowhere"} for i in key_items("S6")]
    write(study / "keys/S1.json", {"items": bad})
    result = cli("freeze", "--study", study, "--check")
    assert result.exit_code == 1 and not isinstance(result.exception, TypeError)
    for line in (
        "effort: not one of",
        "repeats: not a positive whole number",
        "primary: no arm has the id ['sonnet']",
        "baselines: no arm has the id ['haiku']",
        "case S1: kind",
        "case T1: author: empty",
        "quote of D01",
        "quote of D02",
        "missing: freeze.json",
        "missing: preflight.json",
    ):
        assert line in result.output, result.output


def test_check_names_a_bad_tier_file_and_a_link_beside_the_rest(
    study, tmp_path, monkeypatch
):
    tiers = write(tmp_path / "tiers.json", {"schema": "nope"})
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_TIERS", str(tiers))
    (study / "cases/S1/input/link.md").symlink_to("/etc/hostname")
    result = cli("freeze", "--study", study, "--check")
    assert result.exit_code == 1
    for line in ("invalid tier file", "symlink or `..`", "missing: freeze.json"):
        assert line in result.output, result.output


def test_freeze_and_check(study):
    preflight_record(study)
    write(study / "cases/S1/__pycache__/x.pyc", "cache")
    write(study / "results/runs/a.jsonl", "{}")
    assert cli("freeze", "--study", study).exit_code == 0
    files = json.loads((study / "freeze.json").read_text())["files"]
    assert not [n for n in files if "__pycache__" in n or "results/" in n]
    for name in (
        "study/study.json",
        "study/preflight.json",
        "study/cases/S1/input/doc.md",
        "study/keys/S6.json",
        "code/combo_eval/study.py",
        "code/combo_eval_cmd.py",
        "code/caller_eval/judge-prompt.md",
        "code/decide/eval/proxy.py",
        "code/grader_eval/validity.py",
        "code/findings.py",
        "code/tiers",
    ):
        assert name in files
    write(study / "cases/T1/__pycache__/y.pyc", "new cache")
    cache = study / "cases/S1/input/__pycache__/z.pyc"
    cache.parent.mkdir()
    cache.write_bytes(b"\xff\x00 not text")
    assert cli("freeze", "--study", study, "--check").output.strip() == "ok"

    write(
        study / "cases/S1/input/doc.md",
        (study / "cases/S1/input/doc.md").read_text() + "\n",
    )
    write(study / "cases/T1/input/extra.md", "added")
    (study / "preflight.json").unlink()
    result = cli("freeze", "--study", study, "--check")
    assert result.exit_code == 1
    for line in (
        "missing: preflight.json",
        "missing: study/preflight.json",
        "changed: study/cases/S1/input/doc.md",
        "added: study/cases/T1/input/extra.md",
    ):
        assert line in result.output, result.output


def test_linked_and_others_writable_study_is_refused(study, tmp_path):
    link = tmp_path / "link"
    link.symlink_to(study)
    result = cli("freeze", "--study", link, "--check")
    assert result.exit_code == 1 and "symlink is refused" in result.output
    os.chmod(study, 0o777)
    result = cli("freeze", "--study", study, "--check")
    assert result.exit_code == 1 and "not private" in result.output
    assert not (study / "freeze.json").exists()


# ---------------------------------------------------------------- task 2: calls

# built at run time, so no credential-shaped literal is in the repository
TOKEN = "zq" + "w" * 24
HOST = "gateway.invalid.example"
UPSTREAM = f"https://{HOST}/base"


def stamp(text: str) -> str:
    return f"2026-12-31T10:00:00 {text}\n"


def block(*rows: dict) -> str:
    lines = "".join(json.dumps(r) + "\n" for r in rows)
    return f"## Findings block\n\n```findings-v1\n{lines}```\n"


def finding(fid: str, claim: str, blocking=True) -> dict:
    return {
        "id": fid,
        "severity": "MAJOR",
        "blocking": blocking,
        "category": "contradiction",
        "claim": claim,
        "anchor": "a line of the document",
        "refs": [],
    }


class Fake:
    """A proxy and a child process that leave the files a real call leaves."""

    def __init__(self, tmp_path: Path, behave=None):
        self.behave = behave or (lambda model, prompt: {})
        self.calls: list[dict] = []
        self.proxy_envs: list[dict] = []
        self.scratch = 0
        self.tmp = tmp_path
        self.no_slot = False
        config = tmp_path / "config"
        config.mkdir(exist_ok=True)
        self.environ = {
            "ANTHROPIC_AUTH_TOKEN": TOKEN,
            "GW_PROXY_UPSTREAM": UPSTREAM,
            "CLAUDE_CONFIG_DIR": str(config),
            "PATH": os.environ["PATH"],
        }

    def open_proxy(self, slot, *, upstream, logfile, env=None):
        if self.no_slot:
            raise proxy.ProxyError("port is taken")
        self.proxy_envs.append(env)

        class Handle:
            url = "http://127.0.0.1:1"

            def stop(self, child=None):
                pass

        return Handle()

    def process_cls(self, **kwargs):
        fake = self

        class Process:
            def start(self):
                self.code = fake.ran(kwargs)
                return self

            def wait(self):
                return self.code

            def terminate(self):
                pass

        return Process()

    def ran(self, kwargs) -> int:
        model, prompt, scratch = kwargs["model"], kwargs["prompt"], kwargs["cwd"]
        act = self.behave(model, prompt)
        self.calls.append(
            {
                "model": model,
                "prompt": prompt,
                "kwargs": kwargs,
                "files": {
                    p.relative_to(scratch).as_posix(): p.read_text(errors="replace")
                    for p in scratch.rglob("*")
                    if p.is_file()
                },
                "scratch": scratch,
            }
        )
        served = act.get("served", [model])
        log = "".join(stamp(f"RESPONSE backend served model={m}") for m in served)
        if act.get("outage"):
            log += stamp(f"TIER x: {model} -> next model (503)")
        Path(kwargs["env_vars"]["GW_PROXY_LOGFILE"]).write_text(log)
        usage = {
            "inputTokens": 100,
            "outputTokens": 20,
            "cacheReadInputTokens": 3,
            "cacheCreationInputTokens": 4,
            "costUSD": 0.5,
            "costBasis": "list",
        }
        reply = act.get("reply")
        if reply is None:
            reply = self.default_reply(model, prompt)
        event = {
            "type": "result",
            "is_error": act.get("is_error", False),
            "result": reply,
            "modelUsage": act.get("usage", {model: usage}),
        }
        if not act.get("no_result"):
            kwargs["output_file"].write_text(json.dumps(event) + "\n")
        kwargs["error_file"].write_text(act.get("stderr", ""))
        return act.get("code", 0)

    def default_reply(self, model: str, prompt: str) -> str:
        if prompt == run.PROBE:
            return "OK"
        return block(finding("F1", "D01 the rule contradicts the limit"))

    def deps(self):
        def mkdtemp():
            self.scratch += 1
            path = self.tmp / f"scratch-{self.scratch}"
            path.mkdir()
            return str(path)

        return run.make_deps(
            open_proxy=self.open_proxy,
            process_cls=self.process_cls,
            environ=self.environ,
            mkdtemp=mkdtemp,
        )


def frozen(root: Path) -> Path:
    preflight_record(root)
    studies.freeze(root)
    return root


@pytest.fixture
def small(tmp_path) -> Path:
    """One defect case, one seat per arm, one repeat: two calls."""
    arms = [{"id": "sonnet", "seats": [SONNET]}, {"id": "haiku", "seats": [HAIKU]}]
    return make_study(
        tmp_path / "study",
        defect=("S1",),
        clean=(),
        repeats=1,
        arms=arms,
        primary="haiku",
    )


def rows_of(out: Path, model: str) -> list[dict]:
    return [r for r in run.read_rows(out) if r["model"] == model]


def per_model(model_behaviour: dict):
    return lambda model, prompt: model_behaviour.get(model, {})


def test_valid_call_and_resume(small, tmp_path):
    frozen(small)
    fake = Fake(tmp_path)
    out = tmp_path / "results"
    run.run(small, out, deps=fake.deps())
    (row,) = rows_of(out, SONNET)
    assert row["valid"] and row["finished"] and row["error"] is None
    assert row["served"] == [SONNET] and row["freeze"] and row["pilot_round"] == 0
    assert row["tokens"] == {
        "input": 100,
        "cache_read": 3,
        "cache_write": 4,
        "output": 20,
    }
    assert row["usd"] == 0.5 and row["cost_basis"] == ["list"]
    assert "## Findings block" in row["reply"]
    assert len(fake.calls) == 2
    run.run(small, out, deps=fake.deps())
    assert len(fake.calls) == 2
    assert all(env == {"CCSESSION_TIERS": "0"} for env in fake.proxy_envs)
    assert not list(tmp_path.glob("scratch-*"))


def test_run_needs_the_freeze(small, tmp_path):
    fake = Fake(tmp_path)
    with pytest.raises(click.ClickException, match="nothing is frozen"):
        run.run(small, tmp_path / "results", deps=fake.deps())
    frozen(small)
    write(small / "cases/S1/input/doc.md", "changed: S1 line 1 S1 line 2")
    with pytest.raises(click.ClickException, match="differs from its freeze"):
        run.run(small, tmp_path / "results", deps=fake.deps())
    assert not fake.calls


@pytest.mark.parametrize(
    ("act", "error", "stored"),
    [
        ({"served": ["gpt-6-astra"]}, "substituted", False),
        ({"served": []}, "unserved", False),
        ({"reply": "no block at all"}, "findings", True),
        (
            {"reply": block(finding("F1", "x" * 301))},
            "findings",
            True,
        ),
        ({"reply": block() + block()}, "findings", True),
    ],
)
def test_finished_invalid_rows(small, tmp_path, act, error, stored):
    frozen(small)
    fake = Fake(tmp_path, per_model({SONNET: act}))
    out = tmp_path / "results"
    run.run(small, out, deps=fake.deps())
    (row,) = rows_of(out, SONNET)
    assert (row["valid"], row["finished"], row["error"]) == (False, True, error)
    assert (row["reply"] is not None) == stored
    run.run(small, out, deps=fake.deps())
    assert len(rows_of(out, SONNET)) == 1


@pytest.mark.parametrize(
    ("act", "error"),
    [
        ({"code": 1, "no_result": True, "served": []}, "crash"),
        ({"code": 124}, "timeout"),
        ({"outage": True}, "outage"),
        ({"is_error": True}, "outage"),
    ],
)
def test_failed_call_gets_one_retry_then_stops(small, tmp_path, act, error):
    frozen(small)
    fake = Fake(tmp_path, per_model({SONNET: act}))
    out = tmp_path / "results"
    with pytest.raises(click.ClickException, match=f"{error} on the retry too"):
        run.run(small, out, deps=fake.deps())
    rows = rows_of(out, SONNET)
    assert [r["attempt"] for r in rows] == [1, 2]
    assert [r["finished"] for r in rows] == [False, True]
    assert all(r["error"] == error and r["reply"] is None for r in rows)
    made = len([c for c in fake.calls if c["model"] == SONNET])
    run.run(small, out, deps=fake.deps())
    assert len([c for c in fake.calls if c["model"] == SONNET]) == made == 2
    assert rows_of(out, HAIKU)[-1]["valid"]


def test_a_failed_retry_starts_no_further_call(tmp_path, monkeypatch):
    root = frozen(make_study(tmp_path / "study", repeats=3))
    fake = Fake(tmp_path, per_model({SONNET: {"code": 1, "no_result": True}}))
    monkeypatch.setattr(run, "AT_ONCE", 1)
    out = tmp_path / "results"
    with pytest.raises(click.ClickException, match="no further call"):
        run.run(root, out, deps=fake.deps())
    assert [c["model"] for c in fake.calls] == [SONNET, SONNET]

    # the next run counts the failed call as finished and makes every call still missing
    fake = Fake(tmp_path)
    fake.scratch = 100
    done = run.run(root, out, deps=fake.deps())
    assert done["skipped"] == 1
    assert done["calls"] == done["planned"] - 1 == len(fake.calls)
    failed = [r for r in rows_of(out, SONNET) if (r["case"], r["rep"]) == ("S1", 1)]
    assert [(r["attempt"], r["valid"]) for r in failed] == [(1, False), (2, False)]


def test_the_proxy_log_folders_are_removed(small, tmp_path, monkeypatch):
    frozen(small)
    temp = tmp_path / "temp"
    temp.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(temp))
    run.run(small, tmp_path / "results", deps=Fake(tmp_path).deps())
    assert not list(temp.glob("combo-eval-*"))


def test_retry_that_succeeds_is_valid(small, tmp_path):
    frozen(small)
    seen = []

    def behave(model, prompt):
        if model == SONNET and not seen:
            seen.append(model)
            return {"code": 1, "no_result": True, "served": []}
        return {}

    out = tmp_path / "results"
    run.run(small, out, deps=Fake(tmp_path, behave).deps())
    assert [r["valid"] for r in rows_of(out, SONNET)] == [False, True]


def test_no_free_proxy_slot_writes_no_attempt(small, tmp_path, monkeypatch):
    frozen(small)
    fake = Fake(tmp_path)
    fake.no_slot = True
    monkeypatch.setattr(runs, "SLOT_WAIT_S", 0)
    out = tmp_path / "results"
    with pytest.raises(click.ClickException, match="no proxy slot came free"):
        run.run(small, out, deps=fake.deps())
    assert not run.read_rows(out) and not fake.calls


def test_pilot_rounds_make_their_own_calls(tmp_path):
    root = make_study(tmp_path / "study", repeats=1)
    fake = Fake(tmp_path)
    out = tmp_path / "results"
    run.run(root, out, case="S1", rep=1, pilot=1, deps=fake.deps())
    made = len(fake.calls)
    assert made == 4  # sonnet, haiku, luna twice
    run.run(root, out, case="S1", rep=1, pilot=2, deps=fake.deps())
    assert len(fake.calls) == 2 * made
    assert sorted(r["seat"] for r in rows_of(out / "pilot-2", LUNA)) == [1, 2]
    assert rows_of(out / "pilot-2", LUNA)[0]["freeze"] is None
    assert not (out / "runs").exists()


def test_cost_is_a_sum_only_of_priced_entries():
    def event(*bases):
        return {
            "modelUsage": {
                str(i): {"costUSD": 0.25, "costBasis": b} for i, b in enumerate(bases)
            }
        }

    assert run.cost(event("list", "managed")) == (0.5, ["list", "managed"])
    assert run.cost(event("list", "estimated")) == (None, ["list", "estimated"])
    assert run.cost(event(None)) == (None, [None])
    assert run.cost({}) == (None, [])


def test_child_has_no_tool_and_no_key_file(small, tmp_path):
    frozen(small)
    fake = Fake(tmp_path)
    run.run(small, tmp_path / "results", deps=fake.deps())
    for call in fake.calls:
        command = ClaudeProcess(**call["kwargs"]).build_command()
        last = max(i for i, a in enumerate(command) if a == "--tools")
        assert command[last + 1] == ""
        assert command[command.index("--effort") + 1] == "high"
        assert "--strict-mcp-config" in command
        assert "--dangerously-skip-permissions" not in command
        assert not [n for n in call["files"] if "keys" in Path(n).parts]
        for item in key_items("S1"):
            assert not any(item["text"] in text for text in call["files"].values())
            assert item["text"] not in call["prompt"]


def left_files(root: Path) -> str:
    return "".join(
        p.read_text(errors="replace") for p in root.rglob("*") if p.is_file()
    )


def test_no_credential_or_gateway_address_is_left(tmp_path):
    root = make_study(tmp_path / "study", defect=("S1",), clean=(), repeats=1)
    leak = f"{block(finding('F1', 'D01 wrong'))} {TOKEN} {UPSTREAM} {HOST}"
    fake = Fake(
        tmp_path,
        per_model(
            {
                SONNET: {"reply": leak},
                HAIKU: {"reply": f"no block {TOKEN} {HOST}"},
                LUNA: {"is_error": True, "reply": f"{TOKEN} {HOST}", "stderr": TOKEN},
            }
        ),
    )
    frozen(root)
    out = tmp_path / "results"
    with pytest.raises(click.ClickException):
        run.run(root, out, deps=fake.deps())
    left = left_files(out)
    assert "[gateway]" in left and TOKEN not in left and HOST not in left
    assert not list(tmp_path.glob("scratch-*"))


# ---------------------------------------------------------------- preflight


@pytest.fixture
def listing(monkeypatch):
    listed = {SONNET, HAIKU, LUNA, JUDGE, SOL, WONDER, CHECKER}
    monkeypatch.setattr(run, "gateway_models", lambda gate: listed)
    return listed


def test_preflight_records_each_model(study, tmp_path, listing):
    edit(study, lambda d: d.update(baselines=["sonnet", "haiku"]))
    listing.discard(SONNET)
    fake = Fake(tmp_path, per_model({HAIKU: {"served": ["gpt-6-astra"]}}))
    out = tmp_path / "preflight.json"
    run.preflight(study, out, deps=fake.deps())
    models = json.loads(out.read_text())["models"]
    assert set(models) == listing | {SONNET}
    assert models[SONNET]["removed"] and not models[SONNET]["listed"]
    assert models[SONNET]["arms"] == ["sonnet"] and models[SONNET]["baseline"]
    assert models[HAIKU]["reason"] == "served gpt-6-astra"
    assert models[HAIKU]["arms"] == ["haiku", "luna-pair"] and models[HAIKU]["baseline"]
    assert models[LUNA]["served"] == LUNA and not models[LUNA]["removed"]
    assert SONNET not in [c["model"] for c in fake.calls]
    assert all(env == {"CCSESSION_TIERS": "0"} for env in fake.proxy_envs)
    assert all(c["prompt"] == run.PROBE for c in fake.calls)


def test_preflight_stops_on_a_listed_model_that_keeps_failing(study, tmp_path, listing):
    fake = Fake(tmp_path, per_model({LUNA: {"code": 1, "no_result": True}}))
    out = tmp_path / "preflight.json"
    with pytest.raises(click.ClickException, match="removes nothing"):
        run.preflight(study, out, deps=fake.deps())
    assert not out.exists()
    assert [c["model"] for c in fake.calls].count(LUNA) == 2


@pytest.mark.parametrize("command", ["preflight", "run", "check-keys"])
def test_linked_and_others_writable_out_is_refused(study, tmp_path, listing, command):
    frozen(study)
    fake = Fake(tmp_path)
    real = tmp_path / "real"
    real.mkdir()
    (tmp_path / "link").symlink_to(real)
    open_to_all = tmp_path / "open"
    open_to_all.mkdir()
    os.chmod(open_to_all, 0o777)

    def go(folder: Path):
        if command == "preflight":
            run.preflight(study, folder / "p.json", deps=fake.deps())
        elif command == "run":
            run.run(study, folder, deps=fake.deps())
        else:
            run.check_keys(study, folder / "k.json", CHECKER, deps=fake.deps())

    linked = tmp_path / "linked.json"
    linked.symlink_to(real / "x")
    with pytest.raises(click.ClickException, match="symlink|not private"):
        go(open_to_all)
    with pytest.raises(click.ClickException, match="symlink|not private"):
        if command == "run":
            go(tmp_path / "link")
        elif command == "preflight":
            run.preflight(study, linked, deps=fake.deps())
        else:
            run.check_keys(study, linked, CHECKER, deps=fake.deps())
    assert not fake.calls and not list(real.iterdir())


# ---------------------------------------------------------------- the key check


def answer(*ids, real=True, found=False) -> str:
    return json.dumps(
        {
            "items": [{"id": i, "real": real, "why": "w"} for i in ids],
            "missed_blocking": {"found": found, "detail": ""},
        }
    )


def key_replies(replies: dict):
    """One queue of replies per case, chosen by the case's heading in the prompt."""

    def behave(model, prompt):
        cid = next(c for c in replies if f"# {c}\n" in prompt)
        queue = replies[cid]
        return queue.pop(0) if len(queue) > 1 else queue[0]

    return behave


def test_check_keys_writes_every_answer_once(tmp_path):
    root = make_study(tmp_path / "study", defect=("S1",), clean=("S6",))
    fake = Fake(
        tmp_path,
        key_replies(
            {"S1": [{"reply": answer("D01", "D02")}], "S6": [{"reply": answer()}]}
        ),
    )
    out = tmp_path / "key-check.json"
    run.check_keys(root, out, CHECKER, deps=fake.deps())
    body = json.loads(out.read_text())
    assert body["model"] == CHECKER and set(body["cases"]) == {"S1", "S6"}
    assert all(env == {"CCSESSION_TIERS": "0"} for env in fake.proxy_envs)
    with pytest.raises(click.ClickException, match="never overwrites"):
        run.check_keys(root, out, CHECKER, deps=fake.deps())
    assert len(fake.calls) == 2


def test_a_clean_case_answers_only_the_missed_defect_question(tmp_path):
    root = make_study(tmp_path / "study", defect=("S1",), clean=("S6",))
    only = json.dumps({"missed_blocking": {"found": False, "detail": ""}})
    behave = key_replies(
        {"S1": [{"reply": answer("D01", "D02")}], "S6": [{"reply": only}]}
    )
    out = tmp_path / "key-check.json"
    fake = Fake(tmp_path, behave)
    run.check_keys(root, out, CHECKER, deps=fake.deps())
    assert json.loads(out.read_text())["cases"]["S6"]["items"] == []
    assert len(fake.calls) == 2
    assert run.read_answer(only, key_items("S1")) is None


def test_unusable_key_reply_is_repeated_once_across_runs(tmp_path, monkeypatch):
    root = make_study(tmp_path / "study", defect=("S1",), clean=())
    out = tmp_path / "key-check.json"
    fake = Fake(tmp_path)

    def interrupted(model, prompt):
        fake.no_slot = True  # the run ends before the repeat can start
        return {"reply": answer("D01")}

    fake.behave = interrupted
    monkeypatch.setattr(runs, "SLOT_WAIT_S", 0)
    with pytest.raises(click.ClickException, match="no proxy slot"):
        run.check_keys(root, out, CHECKER, deps=fake.deps())
    fake = Fake(tmp_path, key_replies({"S1": [{"reply": "not json"}]}))
    with pytest.raises(click.ClickException, match="case S1: two unusable"):
        run.check_keys(root, out, CHECKER, deps=fake.deps())
    assert not out.exists() and len(fake.calls) == 1


def test_second_unusable_reply_stops_and_names_the_case(tmp_path):
    root = make_study(tmp_path / "study", defect=("S1",), clean=())
    out = tmp_path / "key-check.json"
    fake = Fake(tmp_path, key_replies({"S1": [{"reply": "not json"}]}))
    with pytest.raises(click.ClickException, match="case S1: two unusable"):
        run.check_keys(root, out, CHECKER, deps=fake.deps())
    with pytest.raises(click.ClickException, match="case S1: two unusable"):
        run.check_keys(root, out, CHECKER, deps=fake.deps())
    assert len(fake.calls) == 2 and not out.exists()


def test_a_substituted_retry_is_final_for_its_case(tmp_path):
    root = make_study(tmp_path / "study", defect=("S1",), clean=())
    out = tmp_path / "key-check.json"
    crash = {"code": 1, "no_result": True}
    swapped = {"served": ["gpt-6-astra"], "reply": answer("D01", "D02")}
    fake = Fake(tmp_path, key_replies({"S1": [crash, swapped]}))
    with pytest.raises(click.ClickException, match="not served as asked"):
        run.check_keys(root, out, CHECKER, deps=fake.deps())
    with pytest.raises(click.ClickException, match="case S1: the checker was not"):
        run.check_keys(root, out, CHECKER, deps=fake.deps())
    assert len(fake.calls) == 2 and not out.exists()


def test_failed_key_call_is_retried_once(tmp_path):
    root = make_study(tmp_path / "study", defect=("S1",), clean=())
    out = tmp_path / "key-check.json"
    fake = Fake(tmp_path, per_model({CHECKER: {"code": 1, "no_result": True}}))
    for _ in range(2):
        with pytest.raises(click.ClickException, match="case S1"):
            run.check_keys(root, out, CHECKER, deps=fake.deps())
    assert len(fake.calls) == 2 and not out.exists()


# ---------------------------------------------------------------- task 3: grading


class JudgeFake(Fake):
    """Seat calls as `Fake`; a judge matches the key ids a claim names."""

    def __init__(self, tmp_path, behave=None, grade="not real", second=None):
        super().__init__(tmp_path, behave)
        self.grade, self.second = grade, second

    def default_reply(self, model: str, prompt: str) -> str:
        if "You grade one review report" in prompt:
            listed = self.listed(prompt)
            key = prompt.split("### Answer key", 1)[1].split("### Paths", 1)[0]
            rows = [
                {
                    "id": f["id"],
                    "blocking": f["blocking"],
                    "summary": f["claim"],
                    # only the ids the case's key holds: a clean case has none
                    "matches": [
                        i for i in re.findall(r"D\d\d", f["claim"]) if f'"{i}"' in key
                    ],
                }
                for f in listed
            ]
            if self.second and model != JUDGE:
                rows = self.second(rows)
            return json.dumps({"findings": rows})
        if "You check review findings" in prompt:
            rows = [{"id": f["id"], "grade": self.grade} for f in self.listed(prompt)]
            return json.dumps({"findings": rows})
        return super().default_reply(model, prompt)

    @staticmethod
    def listed(prompt: str) -> list[dict]:
        text = prompt.split("### Findings", 1)[1]
        return json.loads(text[text.index("[") : text.index("### Reviewed")])

    def judged(self, part="You grade one review report"):
        return [c for c in self.calls if part in c["prompt"]]


def ran(root: Path, tmp_path: Path, behave=None) -> Path:
    frozen(root)
    out = tmp_path / "results"
    run.run(root, out, deps=Fake(tmp_path, behave).deps())
    return out


def one_report(tmp_path, repeats=1, **kw) -> Path:
    arms = [{"id": "sonnet", "seats": [SONNET]}]
    return make_study(
        tmp_path / "study",
        defect=("S1",),
        clean=(),
        repeats=repeats,
        arms=arms,
        primary="sonnet",
        **kw,
    )


def grades(out: Path, folder="grades") -> dict:
    return score.read_grades(out, folder)


def test_each_report_is_graded_once_by_the_first_judge(tmp_path):
    # arm ids that are no part of a model id, so their absence from a prompt means something
    arms = [
        {"id": "single-a", "seats": [SONNET]},
        {"id": "single-b", "seats": [HAIKU]},
        {"id": "pair-c", "seats": [HAIKU, LUNA, LUNA]},
    ]
    root = make_study(
        tmp_path / "study",
        repeats=2,
        arms=arms,
        primary="pair-c",
        baselines=["single-a"],
    )
    out = ran(root, tmp_path)
    fake = JudgeFake(tmp_path)
    score.score(root, out, deps=fake.deps())
    names = set(grades(out))
    assert len(names) == 3 * 2 * 4  # cases, repeats, seats
    second = grades(out, "second-grades")
    assert set(second) == score.sample_of(
        [score.report_name(*k) for k in score.planned(studies.load(root))]
    )
    assert len(second) == 6 and {r["judge"] for r in second.values()} <= {SOL, WONDER}
    made = len(fake.calls)
    score.score(root, out, deps=fake.deps())
    assert len(fake.calls) == made
    assert all(env == {"CCSESSION_TIERS": "0"} for env in fake.proxy_envs)
    row = grades(out)[score.report_name("S1", SONNET, 1, 1)]
    assert (
        row["findings"][0]["matches"] == ["D01"] and row["findings"][0]["row"] == "S1"
    )
    assert row["judge"] == JUDGE and row["prompt_sha256"]["match"] and row["replies"]
    assert row["tokens"]["match"]
    study = studies.load(root)
    for call in fake.calls:
        for name in {*study.models(), *study.arms}:
            assert name not in call["prompt"]


def test_empty_block_makes_no_judge_call_and_a_broken_one_is_not_graded(tmp_path):
    root = make_study(tmp_path / "study", defect=("S1",), clean=(), repeats=1)
    long = block(finding("F1", "D01 short"), finding("F2", "x" * 301))
    out = ran(
        root,
        tmp_path,
        per_model({SONNET: {"reply": block()}, HAIKU: {"reply": long}}),
    )
    fake = JudgeFake(tmp_path)
    score.score(root, out, deps=fake.deps())
    found = grades(out)
    assert found[score.report_name("S1", SONNET, 1, 1)]["findings"] == []
    assert score.report_name("S1", HAIKU, 1, 1) not in found
    assert not any("D01 short" in c["prompt"] for c in fake.calls)
    assert len(fake.judged()) == 3  # two luna reports and one second grade at most


def test_a_judge_of_the_seats_family_refuses_before_any_call(tmp_path):
    root = one_report(tmp_path, families={JUDGE: "sonnet"})
    out = ran(root, tmp_path)
    fake = JudgeFake(tmp_path)
    with pytest.raises(click.ClickException, match="of the family of seat"):
        score.score(root, out, deps=fake.deps())
    assert not fake.calls


def test_a_failed_second_judge_leaves_the_report_out_of_the_sample(tmp_path):
    root = one_report(tmp_path)
    out = ran(root, tmp_path)
    fake = JudgeFake(tmp_path, per_model({SOL: {"code": 1, "no_result": True}}))
    with pytest.raises(click.ClickException, match="retry too"):
        score.score(root, out, deps=fake.deps())
    fake = JudgeFake(tmp_path)
    score.score(root, out, deps=fake.deps())
    assert not fake.calls and grades(out) and not grades(out, "second-grades")


@pytest.mark.parametrize(("swapped", "passes"), [(1, True), (2, False)])
def test_the_pilot_judge_gate_allows_one_differing_report(tmp_path, swapped, passes):
    root = make_study(tmp_path / "study", repeats=1)
    out = tmp_path / "results"
    run.run(root, out, pilot=1, deps=Fake(tmp_path).deps())
    seen = []

    def second(rows):
        seen.append(1)
        return disagree(rows) if len(seen) <= swapped else rows

    fake = JudgeFake(tmp_path, second=second)
    if passes:
        score.score(root, out, pilot=1, deps=fake.deps())
    else:
        with pytest.raises(click.ClickException, match="differ on 2 of 2"):
            score.score(root, out, pilot=1, deps=fake.deps())


def test_one_unusable_reply_is_repeated_and_two_stop(tmp_path):
    root = one_report(tmp_path, repeats=2)
    out = ran(root, tmp_path)
    bad = score.report_name("S1", SONNET, 1, 1)
    fake = JudgeFake(tmp_path, per_model({JUDGE: {"served": ["gpt-6-astra"]}}))
    with pytest.raises(click.ClickException, match="two unusable"):
        score.score(root, out, deps=fake.deps())
    asked = len(fake.calls)
    assert asked == 2
    named = json.loads((out / "judge-attempts.jsonl").read_text().splitlines()[0])
    fake = JudgeFake(tmp_path)
    score.score(root, out, deps=fake.deps())
    assert named["report"] not in grades(out)
    assert set(grades(out)) == {bad, score.report_name("S1", SONNET, 1, 2)} - {
        named["report"]
    }


def test_each_judge_call_has_its_own_repeat(tmp_path):
    root = one_report(tmp_path)
    reply = block(finding("F1", "no key item"))
    out = ran(root, tmp_path, per_model({SONNET: {"reply": reply}}))
    spoiled: set[str] = set()

    def behave(model, prompt):
        part = "blind" if "You check review findings" in prompt else "match"
        if model == JUDGE and part not in spoiled:
            spoiled.add(part)
            return {"reply": "not json"}
        return {}

    fake = JudgeFake(tmp_path, behave)
    score.score(root, out, deps=fake.deps())
    assert spoiled == {"match", "blind"} and len(grades(out)) == 1
    assert len([c for c in fake.calls if c["model"] == JUDGE]) == 4


def test_score_counts_ungraded_reports_apart(tmp_path):
    root = one_report(tmp_path, repeats=2)
    out = ran(root, tmp_path)
    fake = JudgeFake(tmp_path, per_model({JUDGE: {"code": 1, "no_result": True}}))
    with pytest.raises(click.ClickException):
        score.score(root, out, deps=fake.deps())
    (tmp_path / "again").mkdir()
    score.score(root, out, deps=JudgeFake(tmp_path / "again").deps())
    result = cli("score", "--study", root, "--results", out, "--replies-only")
    assert result.exit_code == 0, result.output
    assert "1 of 2 valid report(s) graded, 1 left ungraded" in result.output


def test_a_crashed_judge_call_is_retried_once_and_never_again(tmp_path):
    root = one_report(tmp_path, repeats=2)
    out = ran(root, tmp_path)
    fake = JudgeFake(tmp_path, per_model({JUDGE: {"code": 1, "no_result": True}}))
    with pytest.raises(click.ClickException, match="retry too"):
        score.score(root, out, deps=fake.deps())
    assert len(fake.calls) == 2
    failed = json.loads((out / "judge-attempts.jsonl").read_text().splitlines()[0])
    fake = JudgeFake(tmp_path)
    reports = score.score(root, out, deps=fake.deps())
    assert failed["report"] not in grades(out)
    assert reports.ungraded(
        run.read_lines(out, out / "judge-attempts.jsonl"), failed["report"]
    )
    assert len(grades(out)) == 1


def test_no_free_proxy_slot_records_no_judge_attempt(tmp_path, monkeypatch):
    root = one_report(tmp_path)
    out = ran(root, tmp_path)
    fake = JudgeFake(tmp_path)
    fake.no_slot = True
    monkeypatch.setattr(runs, "SLOT_WAIT_S", 0)
    with pytest.raises(click.ClickException, match="no proxy slot came free"):
        score.score(root, out, deps=fake.deps())
    assert not (out / "judge-attempts.jsonl").exists() and not grades(out)


def test_a_retry_asks_only_the_failed_part(tmp_path):
    root = one_report(tmp_path)
    reply = block(finding("F1", "no key item"))
    out = ran(root, tmp_path, per_model({SONNET: {"reply": reply}}))
    failed = []

    def behave(model, prompt):
        if "You check review findings" in prompt and not failed:
            failed.append(1)
            return {"code": 1, "no_result": True}
        return {}

    fake = JudgeFake(tmp_path, behave)
    score.score(root, out, deps=fake.deps())
    first = [c for c in fake.calls if c["model"] == JUDGE]
    assert [("You grade one" in c["prompt"]) for c in first] == [True, False, False]


def disagree(rows):
    return [{**r, "matches": []} for r in rows]


def test_a_failing_sample_stops_before_the_rest(tmp_path):
    root = make_study(tmp_path / "study", repeats=2)
    out = ran(root, tmp_path)
    fake = JudgeFake(tmp_path, second=disagree)
    # a clean case has no key item to miss, so only the defect cases of the sample differ
    with pytest.raises(click.ClickException, match="judges differ on") as stopped:
        score.score(root, out, deps=fake.deps())
    listed = stopped.value.message.splitlines()[1:]
    assert listed and all(name.startswith(("S1--", "T1--")) for name in listed)
    assert len(grades(out)) == 6 == len(grades(out, "second-grades"))
    with pytest.raises(click.ClickException, match="judges differ"):
        score.score(root, out, replies_only=True)


@pytest.mark.parametrize(
    "build", [one_report, lambda tmp: make_study(tmp / "study", repeats=2)]
)
def test_an_interrupted_sample_does_not_pass(tmp_path, build):
    root = build(tmp_path)
    out = ran(root, tmp_path)
    plan = score.planned(studies.load(root))
    sampled = score.sample_of([score.report_name(*k) for k in plan])

    def interrupted(model, prompt):
        if model != JUDGE:  # the run is killed as the second judge is first asked
            raise KeyboardInterrupt
        return {}

    with pytest.raises(KeyboardInterrupt):
        score.score(root, out, deps=JudgeFake(tmp_path, interrupted).deps())
    first = grades(out)
    assert set(first) == sampled and not grades(out, "second-grades")
    assert not (out / score.ATTEMPTS).exists()
    with pytest.raises(
        click.ClickException, match="second grade is missing"
    ) as stopped:
        score.score(root, out, replies_only=True)
    assert set(stopped.value.message.splitlines()[1:]) == sampled
    fake = JudgeFake(tmp_path)
    fake.scratch = 1000
    score.score(root, out, deps=fake.deps())
    assert {r: grades(out)[r] for r in sampled} == first
    assert set(grades(out, "second-grades")) == sampled


def test_a_good_reply_is_kept_when_the_next_call_cannot_start(tmp_path, monkeypatch):
    root = one_report(tmp_path)
    reply = block(finding("F1", "no key item"))
    out = ran(root, tmp_path, per_model({SONNET: {"reply": reply}}))
    monkeypatch.setattr(runs, "SLOT_WAIT_S", 0)
    fake = JudgeFake(tmp_path)

    def take_the_slot(model, prompt):
        fake.no_slot = True
        return {}

    fake.behave = take_the_slot
    with pytest.raises(click.ClickException, match="no proxy slot came free"):
        score.score(root, out, deps=fake.deps())
    rows = run.read_lines(out, out / score.ATTEMPTS)
    assert [r["kind"] for r in rows] == ["kept"]
    fake = JudgeFake(tmp_path)
    fake.scratch = 100
    score.score(root, out, deps=fake.deps())
    asked = [c["prompt"] for c in fake.calls if c["model"] == JUDGE]
    assert len(asked) == 1 and "You check review findings" in asked[0]


def test_score_freeze_rules(tmp_path):
    root = one_report(tmp_path)
    out = ran(root, tmp_path)
    fake = JudgeFake(tmp_path)
    score.score(root, out, deps=fake.deps())
    write(
        root / "cases/S1/input/doc.md",
        (root / "cases/S1/input/doc.md").read_text() + "\n",
    )
    with pytest.raises(click.ClickException, match="differs from its freeze"):
        score.score(root, out, deps=fake.deps())
    said = []
    score.score(root, out, replies_only=True, echo=said.append)
    assert said == ["since the freeze, changed: study/cases/S1/input/doc.md"]
    studies.freeze(root)
    with pytest.raises(click.ClickException, match="another freeze"):
        score.score(root, out, replies_only=True)


def test_pilot_score_reads_only_its_round(tmp_path):
    root = make_study(tmp_path / "study", repeats=2)
    out = tmp_path / "results"
    run.run(root, out, pilot=1, deps=Fake(tmp_path).deps())
    fake = JudgeFake(tmp_path)
    reports = score.score(root, out, pilot=1, deps=fake.deps())
    assert {k[0] for k in reports.valid.values()} == {"S1", "T1"}
    assert (
        len(grades(out / "pilot-1")) == 8
        and len(grades(out / "pilot-1", "second-grades")) == 2
    )
    assert not (out / "grades").exists()

    # a study score reads no pilot folder
    frozen(root)
    reports = score.score(root, out, replies_only=True)
    assert not reports.valid


def test_linked_and_others_writable_results_is_refused(tmp_path):
    root = one_report(tmp_path)
    out = ran(root, tmp_path)
    fake = JudgeFake(tmp_path)
    (tmp_path / "link").symlink_to(out)
    with pytest.raises(click.ClickException, match="symlink"):
        score.score(root, tmp_path / "link", deps=fake.deps())
    os.chmod(out, 0o777)
    with pytest.raises(click.ClickException, match="not private"):
        score.score(root, out, deps=fake.deps())
    assert not fake.calls and not (out / "grades").exists()


# ---------------------------------------------------------------- task 4: the table

MODELS = {
    "base": ["claude-sonnet-5-6"],
    "good": ["claude-haiku-5-5"],
    "bad": ["gpt-6-luna"],
    "flat": ["gpt-6.1-terra"],
}


class Scored:
    """A frozen study with hand-written run and grade rows: no model, no judge."""

    def __init__(self, tmp_path, defect=6, clean=0, repeats=3, arms=None, keys=1, **kw):
        self.cases = [f"S{i}" for i in range(1, defect + 1)]
        self.clean = [f"C{i}" for i in range(1, clean + 1)]
        arms = arms or [{"id": k, "seats": v} for k, v in MODELS.items()]
        kw.setdefault("primary", arms[1]["id"])
        kw.setdefault("baselines", [arms[0]["id"]])
        self.root = make_study(
            tmp_path / "study",
            defect=self.cases,
            clean=self.clean,
            repeats=repeats,
            arms=arms,
            **kw,
        )
        for cid in self.cases:
            write(self.root / "keys" / f"{cid}.json", {"items": key_items(cid, keys)})
        records = {
            m: {"served": m, "removed": False} for m in studies.load(self.root).models()
        }
        write(self.root / "preflight.json", {"models": records})
        studies.freeze(self.root)
        self.hash = studies.read_freeze(self.root)["hash"]
        self.out = tmp_path / "results"
        self.out.mkdir()

    def add(
        self,
        cid,
        model,
        rep,
        found=(("D01",), True),
        seat=1,
        valid=True,
        tokens=100,
        usd=0.1,
        seconds=10.0,
        grade="not real",
        graded=True,
        error=None,
    ):
        """One call: `found` is (matched key ids, blocking) of its one finding, or None."""
        matches, blocking = found if found else ((), False)
        rows = [finding("F1", "claim", blocking)] if found else []
        row = {
            "case": cid,
            "model": model,
            "seat": seat,
            "rep": rep,
            "attempt": 1,
            "pilot_round": 0,
            "freeze": self.hash,
            "finished": True,
            "valid": valid,
            "error": error or (None if valid else "findings"),
            "seconds": seconds,
            "tokens": dict.fromkeys(run.COUNTS, tokens),
            "usd": usd,
            "reply": block(*rows),
        }
        run.append_line(self.out, self.out / "runs" / f"{cid}--{model}.jsonl", row)
        if not (valid and graded):
            return
        items = []
        if found:
            item = {
                "id": "F1",
                "blocking": blocking,
                "matches": list(matches),
                "row": cid,
            }
            if blocking and not matches:
                item["grade"] = grade
            items = [item]
        name = score.report_name(cid, model, seat, rep)
        for folder in ("grades", "second-grades"):
            (self.out / folder).mkdir(exist_ok=True)
            run.append_line(
                self.out,
                self.out / folder / f"{cid}--{model}.jsonl",
                {"report": name, "findings": items},
            )

    def fill(self, model, cases=None, reps=(1, 2, 3), **kw):
        for cid in cases or (*self.cases, *self.clean):
            for rep in reps:
                self.add(cid, model, rep, **kw)

    def table(self) -> dict:
        reports = score.score(
            self.root, self.out, replies_only=True, echo=lambda _: None
        )
        return score.table(reports, self.out, self.root)


MISS = ((), False)


def three(tmp_path) -> Scored:
    s = Scored(tmp_path, keys=2)
    s.fill(MODELS["base"][0], found=(("D01",), True))
    s.fill(MODELS["good"][0], found=(("D01", "D02"), True), tokens=50, seconds=5.0)
    s.fill(MODELS["bad"][0], found=((), True), tokens=200, seconds=20.0)
    s.fill(MODELS["flat"][0], found=(("D01",), True), tokens=100, seconds=10.0)
    return s


def test_verdicts_on_three_constructed_arms(tmp_path):
    # keys=2: D01 is blocking, D02 is not; blocking recall counts D01 only
    s = Scored(tmp_path, defect=14, keys=2)
    base, good, bad, flat = (MODELS[k][0] for k in ("base", "good", "bad", "flat"))
    for model in (base, flat):
        s.fill(model, cases=s.cases[:7], found=(("D01",), True))
        s.fill(model, cases=s.cases[7:], found=MISS)
    s.fill(good, found=(("D01",), True))
    s.fill(bad, found=MISS)
    arms = s.table()["arms"]
    verdicts = {a: arms[a]["comparisons"]["base"] for a in ("good", "bad", "flat")}
    assert verdicts["good"]["verdict"] == "better" and verdicts["good"]["p"] == 2 / 128
    assert verdicts["bad"]["verdict"] == "worse"
    assert verdicts["bad"]["p_corrected"] == 4 / 128
    assert verdicts["flat"]["verdict"] == "not resolved"
    recall = verdicts["good"]["measures"]["blocking_recall"]
    assert recall["difference"] == 0.5 and recall["interval"][0] > 0


def test_better_worse_and_holm(tmp_path):
    s = Scored(tmp_path, defect=8, keys=2)
    s.fill(MODELS["base"][0], cases=s.cases[:1], found=(("D01",), True))
    s.fill(MODELS["base"][0], cases=s.cases[1:], found=MISS)
    s.fill(MODELS["good"][0], found=(("D01",), True))
    s.fill(MODELS["bad"][0], found=MISS)
    s.fill(MODELS["flat"][0], cases=s.cases[:1], found=(("D01",), True))
    s.fill(MODELS["flat"][0], cases=s.cases[1:], found=MISS)
    result = s.table()
    good = result["arms"]["good"]["comparisons"]["base"]
    assert good["wins"] == 7 and good["losses"] == 0
    assert good["p"] == good["p_corrected"] == 2 / 128 and good["verdict"] == "better"
    assert good["first_holm_threshold"] == 0.025 and good["smallest_p"] == 2 / 256
    bad = result["arms"]["bad"]["comparisons"]["base"]
    assert (
        bad["losses"] == 1
        and bad["p_corrected"] == 1.0
        and bad["verdict"] == "not resolved"
    )
    assert result["arms"]["base"]["comparisons"] == {}

    worse = Scored(tmp_path / "w", defect=8)
    worse.fill(MODELS["base"][0])
    for model in ("good", "bad", "flat"):
        worse.fill(MODELS[model][0], found=MISS)
    arms = worse.table()["arms"]
    assert arms["good"]["comparisons"]["base"]["verdict"] == "worse"
    # two other arms share the correction: 2 * p for the first of them
    assert arms["bad"]["comparisons"]["base"]["p_corrected"] == 2 * 2 / 256


def test_joined_tokens_seconds_duplicates_and_cost(tmp_path):
    arms = [
        {"id": "base", "seats": [SONNET]},
        {"id": "pair", "seats": [HAIKU, LUNA, LUNA]},
    ]
    s = Scored(tmp_path, arms=arms)
    s.fill(SONNET)
    s.fill(HAIKU, tokens=1, seconds=3.0)
    s.fill(LUNA, tokens=10, seconds=9.0)
    s.fill(LUNA, seat=2, tokens=100, seconds=5.0, usd=None)
    result = s.table()["arms"]
    pair = result["pair"]
    assert pair["tokens"] == 4 * (1 + 10 + 100)
    assert pair["seconds"] == 9.0 and pair["seconds_summed"] == 17.0
    # three seats matching the one key item count it once
    assert pair["blocking_recall"] == 1.0 and pair["all_defect_recall"] == 1.0
    assert pair["precision"] == 1.0
    assert pair["usd"] is None and not pair["usd_known"]
    cost = pair["comparisons"]["base"]["measures"]["usd"]
    assert cost == {"difference": None, "not_recorded": True}
    assert (
        "| pair | base | cost (USD, client estimate) | - | not recorded |"
        in (s.out / "score.md").read_text()
    )
    assert result["base"]["usd"] == pytest.approx(0.1)
    text = (s.out / "score.md").read_text()
    assert "not recorded" in text


def test_invalid_and_missing_seats_and_valid_cases(tmp_path):
    arms = [
        {"id": "base", "seats": [SONNET]},
        {"id": "pair", "seats": [HAIKU, LUNA, LUNA]},
    ]
    s = Scored(tmp_path, arms=arms)
    s.fill(SONNET)
    s.fill(HAIKU)
    s.fill(LUNA)
    for cid in s.cases:
        for rep in (1, 2, 3):
            if (cid, rep) == ("S1", 1):
                s.add(cid, LUNA, rep, seat=2, valid=False, tokens=7)
            elif (cid, rep) not in (("S2", 1), ("S2", 2), ("S3", 3)):
                s.add(cid, LUNA, rep, seat=2)
    pair = s.table()["arms"]["pair"]
    assert pair["cases"]["S1"] == {
        **pair["cases"]["S1"],
        "valid_runs": 2,
        "attempted": 3,
    }
    assert not pair["cases"]["S1"].get("too_few") and pair["cases"]["S2"]["too_few"]
    assert pair["valid_runs"] == 18 - 4 and pair["attempted"] == 18
    # the invalid cells: S1 repeat 1 (three rows) and S2, S3 without the second Luna row
    assert pair["invalid_tokens"] == 4 * (100 + 100 + 7) + 3 * 4 * (100 + 100)
    # S2 has one valid repeat of three, so 5 defect cases are left: under the minimum of 6
    assert pair["comparisons"]["base"]["cases"] == 5
    assert pair["comparisons"]["base"]["verdict"] == "not resolved"


def test_a_case_with_two_of_three_repeats_counts_toward_the_six(tmp_path):
    s = Scored(tmp_path, arms=[{"id": k, "seats": MODELS[k]} for k in ("base", "good")])
    s.fill(MODELS["base"][0], found=MISS)
    s.fill(MODELS["good"][0], cases=s.cases[1:])
    s.add("S1", MODELS["good"][0], 1)
    s.add("S1", MODELS["good"][0], 2)
    good = s.table()["arms"]["good"]["comparisons"]["base"]
    assert good["cases"] == 6 and good["verdict"] == "better"


def test_an_arm_with_the_baselines_model_and_an_arm_with_no_valid_cell(tmp_path):
    arms = [
        {"id": "base", "seats": [SONNET]},
        {"id": "mixed", "seats": [SONNET, HAIKU]},
        {"id": "none", "seats": [LUNA]},
    ]
    s = Scored(tmp_path, arms=arms)
    s.fill(SONNET)
    s.fill(HAIKU)
    s.fill(LUNA, valid=False)
    result = s.table()["arms"]
    assert result["mixed"]["comparisons"]["base"] == {
        "verdict": "contains the baseline"
    }
    assert result["none"]["valid_runs"] == 0 and result["none"]["tokens"] is None
    assert result["none"]["pareto"] == "not computed"
    text = (s.out / "score.md").read_text()
    assert "| none |" in text and "contains the baseline" in text
    assert "0 of 18" in text
    # every call recorded its cost and tokens: there is just no valid case to sum
    cost = result["none"]["comparisons"]["base"]["measures"]["usd"]
    assert cost == {"difference": None, "too_few": True}
    assert "| too few valid runs | 0.0 |" not in text
    assert "| none | base | tokens | - | too few valid runs |" in text


def test_pareto_over_shared_cases(tmp_path):
    result = three(tmp_path).table()["arms"]
    assert result["good"]["pareto"] == "yes" and result["bad"]["pareto"] == "no"
    assert result["flat"]["pareto"] == "no"
    s = Scored(tmp_path / "w", defect=7)
    for name, models in MODELS.items():
        s.fill(models[0], cases=s.cases[:6])
    s.fill(MODELS["base"][0], cases=s.cases[6:])
    result = s.table()["arms"]
    assert result["base"]["pareto_cases"] == 6 and result["base"]["pareto"] == "yes"


def test_false_block_and_false_pass(tmp_path):
    arms = [{"id": "base", "seats": [SONNET]}, {"id": "other", "seats": [HAIKU]}]
    s = Scored(tmp_path, clean=2, arms=arms)
    s.fill(SONNET, cases=s.cases, found=((), True), grade="not real")
    s.fill(SONNET, cases=s.clean, found=((), True), grade="not real")
    s.fill(HAIKU, cases=s.cases, found=MISS)
    s.fill(HAIKU, cases=s.clean, found=((), True), grade="real")
    arms = s.table()["arms"]
    assert arms["base"]["false_pass"] == 0.0 and arms["base"]["false_block"] == 1.0
    assert arms["other"]["false_pass"] == 1.0 and arms["other"]["false_block"] == 0.0


def test_lone_valid_runs_change_no_figure(tmp_path):
    """`good` has one valid repeat of S7 and of C1. The third build makes the same cells valid in
    all repeats: identical repeats average to the lone value, so it shows what counting would do."""
    base, good, bad, flat = (MODELS[k][0] for k in ("base", "good", "bad", "flat"))

    def build(folder, valid_reps):
        s = Scored(folder, defect=7, clean=1)
        six = s.cases[:6]
        s.fill(base, cases=six, found=((), True), seconds=1.0)
        s.fill(base, cases=("S7",), seconds=1.0)
        s.fill(base, cases=("C1",), found=((), True), grade="real", seconds=1.0)
        s.fill(bad, found=MISS)
        s.fill(good, cases=six, seconds=1.0)
        s.fill(flat, cases=(*six, "S7"), seconds=1.0)
        s.fill(flat, cases=("C1",), found=None, seconds=1.0)
        for cid, found in (("S7", MISS), ("C1", ((), True))):
            for rep in (1, 2, 3):
                s.add(
                    cid,
                    good,
                    rep,
                    found=found,
                    valid=rep in valid_reps,
                    tokens=1000,
                    usd=None,
                    seconds=50.0,
                )
        result = s.table()
        assert (s.out / "score.json").read_text() == studies.dumps(result)
        assert (s.out / "score.md").read_text() == score.markdown(result)
        return result

    none = build(tmp_path / "none", ())
    lone = build(tmp_path / "lone", (1,))
    full = build(tmp_path / "full", (1, 2, 3))

    # the premise: counted, the two cells change every mean, the verdict word and the mark
    plain, counted = none["arms"]["good"], full["arms"]["good"]
    before, after = (a["comparisons"]["base"] for a in (plain, counted))
    for name in score.LABELS:
        assert plain[name] != counted[name], name
        old, new = (c["measures"][name]["difference"] for c in (before, after))
        assert old != new, name
    assert (before["verdict"], after["verdict"]) == ("better", "not resolved")
    assert (plain["pareto"], counted["pareto"]) == ("yes", "no")
    for name in ("blocking_recall", "all_defect_recall", "precision"):
        assert plain[name] == 1.0 and counted[name] == pytest.approx(6 / 7)
    assert plain["false_pass"] == 0.0
    assert counted["false_pass"] == pytest.approx(1 / 7)
    assert plain["false_block"] is None and counted["false_block"] == 1.0
    assert (plain["tokens"], counted["tokens"]) == (400, 1300)
    for name in ("seconds", "seconds_summed"):
        assert (plain[name], counted[name]) == (1.0, 13.25)
    assert plain["usd"] == pytest.approx(0.1) and not counted["usd_known"]

    # the rule: with one valid repeat of three, only the reliability counts move
    one = lone["arms"]["good"]
    assert one["valid_runs"] == plain["valid_runs"] + 2
    assert plain["invalid_tokens"] - one["invalid_tokens"] == 2 * 4 * 1000
    for result, runs_of in ((none, 0), (lone, 1)):
        data = result["arms"]["good"]
        data["valid_runs"] = data["invalid_tokens"] = 0
        for cid in ("S7", "C1"):
            assert data["cases"][cid]["too_few"]
            assert data["cases"][cid]["valid_runs"] == runs_of
            data["cases"][cid]["valid_runs"] = 0
    assert lone == none
    assert score.markdown(lone) == score.markdown(none)


def test_an_ungraded_report_makes_its_cell_invalid(tmp_path):
    arms = [{"id": "base", "seats": [SONNET]}, {"id": "other", "seats": [HAIKU]}]
    s = Scored(tmp_path, arms=arms)
    s.fill(SONNET)
    s.fill(HAIKU, cases=s.cases[:5])
    s.add("S6", HAIKU, 1, graded=False)
    s.add("S6", HAIKU, 2)
    s.add("S6", HAIKU, 3)
    name = score.report_name("S6", HAIKU, 1, 1)
    for _ in range(2):
        run.append_line(
            s.out,
            s.out / "judge-attempts.jsonl",
            {"report": name, "judge": JUDGE, "part": "match", "kind": "crash"},
        )
    other = s.table()["arms"]["other"]
    assert other["cases"]["S6"]["valid_runs"] == 2
    assert other["valid_runs"] == 17 and other["attempted"] == 18
    assert other["invalid_tokens"] == 400


def test_equal_averages_of_different_repeats_are_a_tie(tmp_path):
    study = studies.load(
        make_study(
            tmp_path / "study",
            arms=[{"id": "base", "seats": [SONNET]}, {"id": "arm", "seats": [HAIKU]}],
            primary="arm",
            baselines=["base"],
        )
    )

    def cases_of(values):
        blank = dict.fromkeys(score.COMPARED)
        return {
            f"S{i}": {**blank, "blocking_recall": v} for i, v in enumerate(values, 1)
        }

    def mean(*hits):
        return sum(h / 5 for h in hits) / len(hits)

    # the same three of five defects, spread over the repeats in two ways
    assert mean(0, 1, 2) != mean(0, 0, 3)
    arms = {
        "base": {"cases": cases_of([0.0] * 6 + [mean(0, 0, 3)])},
        "arm": {"cases": cases_of([1.0] * 6 + [mean(0, 1, 2)])},
    }
    score.compare(study, arms)
    result = arms["arm"]["comparisons"]["base"]
    assert (result["wins"], result["losses"]) == (6, 0)
    assert result["verdict"] == "better"


def test_first_lines_name_removed_models_and_gaps(tmp_path):
    arms = [{"id": "base", "seats": [SONNET]}, {"id": "other", "seats": [HAIKU]}]
    s = Scored(tmp_path, arms=arms)
    s.fill(SONNET)
    s.fill(HAIKU, cases=s.cases[:4])
    # one failed attempt and no retry yet: the call has no finished row
    pending = {
        "case": "S5",
        "model": HAIKU,
        "seat": 1,
        "rep": 1,
        "attempt": 1,
        "pilot_round": 0,
        "freeze": s.hash,
        "finished": False,
        "valid": False,
        "error": "crash",
        "tokens": dict.fromkeys(run.COUNTS),
    }
    run.append_line(s.out, s.out / "runs" / f"S5--{HAIKU}.jsonl", pending)
    s.add("S6", HAIKU, 1, graded=False)
    s.add("S6", HAIKU, 2, valid=False, error="timeout")
    name = score.report_name("S6", HAIKU, 1, 1)
    for _ in range(2):
        run.append_line(
            s.out,
            s.out / "judge-attempts.jsonl",
            {"report": name, "judge": JUDGE, "part": "match", "kind": "crash"},
        )
    planned = score.planned(studies.load(s.root))
    sampled = score.sample_of([score.report_name(*k) for k in planned])
    second = min(n for n in sampled if f"--{SONNET}--" in n)
    for _ in range(2):
        run.append_line(
            s.out,
            s.out / "judge-attempts.jsonl",
            {"report": second, "judge": SOL, "part": "match", "kind": "timeout"},
        )
    records = studies.read_preflight(s.root)
    records["m-served"] = {
        "removed": True,
        "listed": True,
        "served": "other-id",
        "reason": "served other-id",
        "arms": ["a1"],
        "baseline": False,
    }
    records["m-none"] = {
        "removed": True,
        "listed": True,
        "served": None,
        "reason": "no served model recorded",
        "arms": ["a2"],
        "baseline": False,
    }
    records["claude-sonnet-5-5"] = {
        "removed": True,
        "listed": False,
        "served": None,
        "reason": "not in the gateway's model list",
        "arms": ["sonnet55"],
        "baseline": True,
    }
    write(s.root / "preflight.json", {"models": records})
    result = s.table()
    first = "\n".join(result["first_lines"])
    assert "`m-served`: served id `other-id`" in first
    assert "`m-none`: no served model recorded" in first
    assert "`claude-sonnet-5-5`: not in the gateway's model list, no call made" in first
    assert (
        "`claude-sonnet-5-5` was not served; comparison with `claude-sonnet-5-5`: UNMET"
        in first
    )
    assert f"`{name}` is ungraded" in first
    assert f"`{second}` has no second grade" in first
    assert (
        f"`{score.report_name('S6', HAIKU, 1, 3)}` has no finished row: not started"
        in first
    )
    failed = score.report_name("S5", HAIKU, 1, 1)
    assert f"`{failed}` has no finished row: crash" in first
    assert JUDGE in first
    text = (s.out / "score.md").read_text()
    assert text.index("UNMET") < text.index("## Arms")
    assert "model-written" in text and "not a bill" in text and "two-Luna" not in text
    assert result["arms"]["other"]["cases"]["S6"]["too_few"]


def test_rebuild_is_byte_identical_and_names_changed_files(tmp_path):
    s = three(tmp_path)
    said = []

    def rebuild():
        result = cli("score", "--study", s.root, "--results", s.out, "--replies-only")
        assert result.exit_code == 0, result.output
        said.append(result.output)
        return (s.out / "score.json").read_bytes(), (s.out / "score.md").read_bytes()

    first = rebuild()
    assert rebuild() == first
    write(
        s.root / "cases/S1/input/doc.md",
        (s.root / "cases/S1/input/doc.md").read_text() + "\n",
    )
    assert rebuild() == first
    assert "changed: study/cases/S1/input/doc.md" in said[-1]


def test_a_new_study_folder_adds_a_model_and_the_first_still_rebuilds(tmp_path):
    s = three(tmp_path)
    s.table()
    before = (s.out / "score.json").read_bytes(), (s.out / "score.md").read_bytes()
    new = tmp_path / "new"
    shutil.copytree(s.root / "cases", new / "cases")
    shutil.copytree(s.root / "keys", new / "keys")
    shutil.copy(s.root / "study.json", new / "study.json")
    edit(new, lambda d: d["arms"].append({"id": "sol", "seats": [SOL]}))
    records = {m: {"removed": False} for m in studies.load(new).models()}
    write(new / "preflight.json", {"models": records})
    studies.freeze(new)
    out = tmp_path / "new-results"
    run.run(new, out, deps=Fake(tmp_path).deps())
    (tmp_path / "judge").mkdir()
    reports = score.score(new, out, deps=JudgeFake(tmp_path / "judge").deps())
    assert "sol" in score.table(reports, out, new)["arms"]
    assert (
        cli("score", "--study", s.root, "--results", s.out, "--replies-only").exit_code
        == 0
    )
    assert (
        (s.out / "score.json").read_bytes(),
        (s.out / "score.md").read_bytes(),
    ) == before


# ---------------------------------------------------------------- review findings


def test_detectable_change_uses_the_two_sided_value(tmp_path):
    s = Scored(tmp_path, defect=8, keys=2)
    s.fill(MODELS["base"][0], cases=s.cases[:1], found=(("D01",), True))
    s.fill(MODELS["base"][0], cases=s.cases[1:], found=MISS)
    s.fill(MODELS["good"][0], found=(("D01",), True))
    s.fill(MODELS["bad"][0], found=MISS)
    s.fill(MODELS["flat"][0], found=MISS)
    good = s.table()["arms"]["good"]["comparisons"]["base"]
    # seven differences of 1 and one of 0: sd = sqrt(1/8), so sd / sqrt(8) = 1/8
    assert good["detectable_change"] == pytest.approx((1.960 + 0.842) / 8)


def failed_attempt(s: Scored, cid, model, rep, tokens=None) -> None:
    """A timed-out attempt, written before the call's next row."""
    row = {
        "case": cid,
        "model": model,
        "seat": 1,
        "rep": rep,
        "attempt": 1,
        "pilot_round": 0,
        "freeze": s.hash,
        "finished": False,
        "valid": False,
        "error": "timeout",
        "seconds": 900.0,
        "tokens": dict.fromkeys(run.COUNTS, tokens),
        "usd": None,
        "reply": None,
    }
    run.append_line(s.out, s.out / "runs" / f"{cid}--{model}.jsonl", row)


@pytest.mark.parametrize("recorded", [None, 7])
def test_a_failed_attempt_before_the_retry_counts(tmp_path, recorded):
    arms = [{"id": "base", "seats": [SONNET]}, {"id": "slow", "seats": [HAIKU]}]
    s = Scored(tmp_path, arms=arms)
    s.fill(SONNET)
    for cid in s.cases:
        for rep in (1, 2, 3):
            failed_attempt(s, cid, HAIKU, rep, recorded)
            s.add(cid, HAIKU, rep)
    slow = s.table()["arms"]["slow"]
    assert slow["seconds"] == 910.0 and slow["seconds_summed"] == 910.0
    assert slow["usd"] is None and not slow["usd_known"]
    if recorded is None:
        assert slow["tokens"] is None and not slow["tokens_known"]
    else:
        assert slow["tokens"] == 4 * (100 + recorded)


def test_unrecorded_tokens_of_invalid_runs_are_not_zero(tmp_path):
    arms = [{"id": "base", "seats": [SONNET]}, {"id": "slow", "seats": [HAIKU]}]
    s = Scored(tmp_path, arms=arms)
    s.fill(SONNET)
    s.fill(HAIKU, cases=s.cases[1:])
    for rep in (1, 2, 3):
        failed_attempt(s, s.cases[0], HAIKU, rep)
    assert s.table()["arms"]["slow"]["invalid_tokens"] is None
    row = next(
        line
        for line in (s.out / "score.md").read_text().splitlines()
        if line.startswith("| slow |")
    )
    assert "| not recorded |" in row


def test_a_pilot_calls_only_what_it_grades(tmp_path):
    root = make_study(tmp_path / "study", defect=("S1", "S2", "T1"), repeats=2)
    fake = Fake(tmp_path)
    out = tmp_path / "results"
    run.run(root, out, pilot=1, deps=fake.deps())
    rows = run.read_rows(out / "pilot-1")
    assert len(fake.calls) == len(score.planned(studies.load(root), 1))
    assert {(r["case"], r["rep"]) for r in rows} == {("S1", 1), ("T1", 1)}
    for bad, named in (({"case": "S2"}, "--case S2"), ({"rep": 2}, "--rep 2")):
        with pytest.raises(click.ClickException, match=named):
            run.run(root, out, pilot=1, deps=fake.deps(), **bad)


@pytest.mark.parametrize("changed", ["nothing", "model", "key"])
def test_a_resumed_key_check_asks_again_after_a_change(tmp_path, changed):
    root = make_study(tmp_path / "study", defect=("S1", "T1"), clean=())
    out = tmp_path / "key-check.json"
    good = {"reply": answer("D01", "D02")}

    def interrupted(model, prompt):
        if "# T1\n" in prompt:
            raise KeyboardInterrupt
        return good

    first = Fake(tmp_path, interrupted)
    with pytest.raises(KeyboardInterrupt):
        run.check_keys(root, out, CHECKER, deps=first.deps())
    model = SOL if changed == "model" else CHECKER
    if changed == "key":
        items = key_items("S1")
        items[0]["text"] = "S1: another reading of rule 1"
        write(root / "keys" / "S1.json", {"items": items})
    second = Fake(tmp_path, key_replies({"S1": [good], "T1": [good]}))
    run.check_keys(root, out, model, deps=second.deps())
    asked = ["S1" if "# S1\n" in c["prompt"] else "T1" for c in second.calls]
    assert asked == (["T1"] if changed == "nothing" else ["S1", "T1"])
