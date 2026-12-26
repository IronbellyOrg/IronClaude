"""Tests for the supervisor, the arm calls and the command gates (Task 13).

A fake `ClaudeProcess`, a fake proxy and a fake clock only: no model is called, no process is
launched, no network is used. The study, its cases, keys and replies are invented.
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

FIX = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(FIX))

import runner_fakes as fk  # noqa: E402
import synthetic_study as syn  # noqa: E402

from superclaude.cli.pipeline.process import ClaudeProcess  # noqa: E402
from superclaude.cli.review.decide.eval import (  # noqa: E402
    _proc,
    calls,
    cases,
    evidence,
    freeze,
    leak,
    runner,
    runner_env,
    runner_supervisor,
    score,
)

T1B, T3, PANEL = fk.arm("v0-t1b"), fk.arm("v0-t3"), fk.arm("panel-small2", "v0-panel")


@dataclass
class Env:
    tmp: Path
    fakes: fk.Fakes
    root: Path
    deps: runner_env.Deps

    def build(self, **kw: Any) -> Path:
        return fk.write_study(self.root, **kw)

    def args(self, *extra: str, upstream: bool = True) -> list[str]:
        base = ["--study", str(self.root), "--private", str(self.root)]
        return [*base, *(["--upstream", fk.UPSTREAM] if upstream else []), *extra]

    def run(self, *extra: str) -> int:
        return fk.invoke(runner.run_main, self.args(*extra))

    def state(self) -> dict[str, Any]:
        return calls.read_run_state(self.root / calls.RUN_STATE_FILE)


@pytest.fixture
def env(tmp_path, monkeypatch):
    fakes = fk.Fakes()
    e = Env(tmp_path, fakes, tmp_path / "study", fakes.deps(tmp_path))
    monkeypatch.setattr(runner, "make_deps", lambda: e.deps)
    return e


def entries(env: Env) -> list[dict[str, Any]]:
    return env.state()["calls"]


def latest(env: Env, arm_id: str, case_id: str, repeat: int = 1) -> dict[str, str]:
    cell = calls.effective_units(env.state())[(arm_id, case_id, repeat)]
    return {unit: entry["state"] for unit, entry in cell.items()}


def v0_text() -> str:
    return (freeze.PACKAGE_ROOT / freeze.V0_REL).read_text(encoding="utf-8")


def open_run(env: Env):
    ns = argparse.Namespace(
        study=str(env.root), private=str(env.root), probes_dir=None, require_committed=False,
        upstream=fk.UPSTREAM, isolation="home", arm=[], repeat=[],
    )  # fmt: skip
    study = runner.open_study(ns, env.deps, check_kinds=True)
    return study, runner._supervisor(study, env.deps, ns)


def a_unit(run: runner.Run, arm: dict[str, Any] = T1B, model: str = "model-a"):
    return run.arm_unit(
        arm, "c01", 1, "v0", role="v0", model=model, base=run.run_dir(arm["arm_id"], "c01", 1),
        builder=lambda req: runner.build_v0_prompt(run.v0_text, req),
    )  # fmt: skip


# ---------------------------------------------------------------- per-call mechanics


def test_a_call_gets_exactly_the_documented_arguments_and_environment(env):
    """FR-A-051, FR-A-059: arguments, explicit call env, private HOME, CLAUDE_CONFIG_DIR (M05, L3)."""
    env.deps.environ = {"CLAUDE_CONFIG_DIR": "/parent/config", "HOME": "/parent/home"}
    env.build(arms=[T1B], n_cases=1)
    assert env.run("--repeat", "1") == 0
    (call,) = env.fakes.calls
    kw = call.kw
    assert kw["model"] == "model-a" and kw["reviewer_profile"] is True
    assert (
        kw["max_turns"] == 1
        and kw["output_format"] == "stream-json"
        and kw["timeout_seconds"] == 600
    )
    assert kw["extra_args"] == [
        "--setting-sources", "user", "--tools", "", "--effort", "high",
    ]  # fmt: skip
    assert (
        call.cwd_listing == [] and Path(kw["cwd"]).name == "cwd"
    )  # a new, empty working folder
    assert call.output_name == "stdout.jsonl.part"  # written under a temporary name
    assert set(call.env) == {
        "ANTHROPIC_BASE_URL", "ANTHROPIC_MODEL", "ANTHROPIC_DEFAULT_OPUS_MODEL",
        "ANTHROPIC_DEFAULT_SONNET_MODEL", "ANTHROPIC_DEFAULT_HAIKU_MODEL", "HOME",
        "XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_CACHE_HOME", "XDG_STATE_HOME", "CLAUDE_CONFIG_DIR",
        "CLAUDE_CODE_PLUGIN_DIRS",
    }  # fmt: skip
    assert (
        call.env["CLAUDE_CODE_PLUGIN_DIRS"] == ""
    )  # no inline plugin of the parent loads
    assert call.env["ANTHROPIC_BASE_URL"] == f"http://127.0.0.1:{fk.port_for(1)}"
    for name in runner_env.MODEL_ENV:
        assert call.env[name] == "model-a"
    home = Path(call.env["HOME"])
    assert home != Path("/parent/home") and "scratch" in home.parts
    for name in (
        "XDG_CONFIG_HOME",
        "XDG_DATA_HOME",
        "XDG_CACHE_HOME",
        "XDG_STATE_HOME",
    ):
        assert Path(call.env[name]).is_relative_to(home)
    assert (
        Path(call.env["CLAUDE_CONFIG_DIR"])
        == home / ".claude"
        != Path("/parent/config")
    )
    assert call.prompt.startswith(v0_text())  # the frozen v0 prompt, then the request
    assert not (
        env.root / "scratch"
    ).exists()  # the private HOME is removed after the call


def test_the_real_process_class_turns_tools_off_and_keeps_the_config_dir_inside_the_home(
    monkeypatch, tmp_path
):
    """`ClaudeProcess` copies the whole parent environment: the explicit env must still win."""
    assert runner_env.Deps().process_cls is ClaudeProcess
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", "/parent/config")
    monkeypatch.setenv("CLAUDE_CODE_PLUGIN_DIRS", "/parent/plugin")
    scratch = tmp_path / "scratch"
    call_env = runner_env.build_call_env(scratch, "http://127.0.0.1:41101", "model-a")
    process = ClaudeProcess(
        prompt="p", output_file=tmp_path / "o", error_file=tmp_path / "e", max_turns=1, model="model-a",
        timeout_seconds=600, output_format="stream-json",
        extra_args=[*runner_env.ISOLATION_ARGS, "--tools", "", "--effort", "high"],
        env_vars=call_env, reviewer_profile=True, cwd=tmp_path,
    )  # fmt: skip
    cmd = process.build_command()  # builds a command line only; nothing is started
    assert cmd[cmd.index("--tools") : cmd.index("--tools") + 2] == ["--tools", ""]
    # project folders (`.claude/` and `CLAUDE.md` of every ancestor of the working folder) stay unread
    i = cmd.index("--setting-sources")
    assert cmd[i : i + 2] == ["--setting-sources", "user"]
    assert "--dangerously-skip-permissions" not in cmd and "default" not in cmd
    child = process.build_env(env_vars=call_env)
    assert child["CLAUDE_CONFIG_DIR"] == str(scratch / "home" / ".claude")
    assert (
        child["CLAUDE_CODE_PLUGIN_DIRS"] == ""
    )  # the parent's inline plugin is overridden
    assert child["HOME"] == str(scratch / "home")
    # the minimal HOME holds only the gateway settings: the proxy URL, no credential
    settings = json.loads((scratch / "home/.claude/settings.json").read_text())
    assert settings == {"env": {"ANTHROPIC_BASE_URL": "http://127.0.0.1:41101"}}


def test_bare_isolation_keeps_the_home_empty_and_adds_the_flag(env):
    env.build(arms=[T1B], n_cases=1)
    assert env.run("--repeat", "1", "--isolation", "bare") == 0
    (call,) = env.fakes.calls
    assert call.kw["extra_args"] == [
        "--bare", "--setting-sources", "user", "--tools", "", "--effort", "high",
    ]  # fmt: skip


def test_a_preflight_smoke_call_carries_the_same_isolation_settings(env):
    """LR-0 finding: the smoke launch (one `Unit` through `run_unit`, as `smoke.py` builds it) is
    the same `_launch` as an arm or judge call, so it gets the setting-sources limit and the empty
    plugin variable, whatever the parent environment holds."""
    env.deps.environ = {"CLAUDE_CODE_PLUGIN_DIRS": "/parent/plugin"}
    env.build(arms=[T1B], n_cases=1)
    study, sup = open_run(env)
    base = env.root / "preflight" / "smoke-model-a"
    unit = runner_supervisor.Unit(
        key=runner_supervisor.UnitKey("preflight", "smoke-model-a", 1, "smoke"),
        role="reader", config="preflight", arm_kind="decide", model="model-a",
        launch="model-a", effort="high", prompt="a synthetic smoke prompt",
        run_id="preflight-smoke-model-a", base=base, eval_dir=base,
        models_path=base / "models.jsonl", completion=base / "verdict.json",
        inputs={"input.txt": "a synthetic smoke prompt"},
        finish=lambda s, u, reply, valid: {}, layout="judge",
    )  # fmt: skip
    with sup:
        sup.run_unit(unit)
    (call,) = env.fakes.calls
    extra = call.kw["extra_args"]
    assert extra[:2] == ["--setting-sources", "user"] and extra[2:4] == ["--tools", ""]
    assert call.env["CLAUDE_CODE_PLUGIN_DIRS"] == ""
    assert (
        Path(call.env["HOME"]).parts[-1] == "home"
        and "scratch" in Path(call.env["HOME"]).parts
    )


def test_resolve_upstream_order_ends_with_the_ccsession_gateway_variable(tmp_path):
    """`CCSESSION_GATEWAY_URL` is the last source; every earlier source still wins; a value that
    is not an http(s) address is skipped."""
    none = tmp_path / "none.json"  # no settings file
    with_url = tmp_path / "s.json"
    with_url.write_text(
        json.dumps({"env": {"ANTHROPIC_BASE_URL": "https://settings.test/cli"}})
    )
    env_all = {
        "GW_PROXY_UPSTREAM": "https://gw.test/cli",
        "CCSESSION_GATEWAY_URL": "https://ccsession.test/cli",
        "ANTHROPIC_BASE_URL": "https://session.test",
    }
    resolve = runner_env.resolve_upstream
    assert (
        resolve("https://explicit.test/cli", env_all, with_url)
        == "https://explicit.test/cli"
    )
    assert resolve(None, env_all, with_url) == "https://gw.test/cli"
    del env_all["GW_PROXY_UPSTREAM"]
    assert resolve(None, env_all, with_url) == "https://settings.test/cli"
    assert (
        resolve(None, env_all, none) == "https://ccsession.test/cli"
    )  # the new last source
    assert resolve(None, {"CCSESSION_GATEWAY_URL": "not-a-url"}, none) is None
    # the launching session's own ANTHROPIC_BASE_URL is never used
    assert resolve(None, {"ANTHROPIC_BASE_URL": "https://session.test"}, none) is None


@pytest.mark.parametrize(
    "url",
    [
        "http://gw.test/cli",
        "http://8.8.8.8:8080",
        "http://172.32.0.1/cli",
        "http://100.128.0.1/cli",
        "http://[2001:db8::1]/x",
        "http://127.0.0.1.evil.test/",
        "http://10.0.0.5.evil.test/",
    ],
)
def test_resolve_upstream_refuses_cleartext_remote_addresses_without_echoing_them(
    tmp_path, url
):
    """Credentials and prompts never cross a public network unencrypted."""
    with pytest.raises(runner_env.RunnerError) as caught:
        runner_env.resolve_upstream(url, {}, tmp_path / "none.json")
    assert caught.value.code == "E-UPSTREAM-CLEARTEXT" and url not in str(caught.value)
    with pytest.raises(
        runner_env.RunnerError
    ):  # every source goes through the same check
        runner_env.resolve_upstream(
            None, {"GW_PROXY_UPSTREAM": url}, tmp_path / "none.json"
        )


@pytest.mark.parametrize(
    "url",
    [
        "http://127.0.0.1:9000",
        "http://localhost/x",
        "http://[::1]:80/",
        "http://10.0.0.5:8080",
        "http://172.16.0.9/cli",
        "http://192.168.1.2/cli",
        "http://100.100.1.2:4000/cli",
        "http://[fd7a:115c:a1e0::1]/cli",
        "https://gw.test/cli",
    ],
)
def test_resolve_upstream_accepts_http_to_our_own_networks_and_any_https(tmp_path, url):
    assert runner_env.resolve_upstream(url, {}, tmp_path / "none.json") == url


def test_credentials_are_never_written_and_logs_redact_them(env, tmp_path):
    secret, parent_secret = "tok-SECRETVALUE-0123456789", "key-PARENTSECRET-987654"
    settings = tmp_path / "gateway-settings.json"
    settings.write_text(
        json.dumps(
            {"env": {"ANTHROPIC_AUTH_TOKEN": secret, "ANTHROPIC_BASE_URL": fk.UPSTREAM}}
        ),
        encoding="utf-8",
    )
    env.deps = env.fakes.deps(
        tmp_path, environ={"OTHER_API_KEY": parent_secret}, settings=settings
    )
    env.fakes.script = lambda c: fk.Reply(
        fk.arm_reply(), stderr=f"warn: Bearer {secret} and {parent_secret}"
    )
    env.build(arms=[T1B], n_cases=1)
    assert (
        fk.invoke(runner.run_main, env.args("--repeat", "1", upstream=False)) == 0
    )  # upstream: settings file
    (call,) = env.fakes.calls
    assert call.env["ANTHROPIC_AUTH_TOKEN"] == secret  # in memory, to the child only
    assert env.fakes.proxy_starts[0][1] == fk.UPSTREAM
    tree = fk.Tree(env.root)
    for name, text in tree.files.items():
        assert secret not in text and "PARENTSECRET" not in text, name
    assert "[REDACTED]" in tree.files["runs/v0-t1b/c01/run-1/eval/attempt-1/stderr.log"]
    assert "abcdefgh" not in runner_env.redact(
        "Authorization: Bearer abcdefgh12345 sk-abcdefgh1234"
    )
    assert "mysecretvalue" not in runner_env.redact(
        "x mysecretvalue y", ["mysecretvalue"]
    )


def test_a_missing_upstream_is_a_named_refusal(env, capsys):
    env.build(arms=[T1B], n_cases=1)
    assert fk.invoke(runner.run_main, env.args(upstream=False)) == 1
    assert "E-NO-UPSTREAM" in capsys.readouterr().err
    assert env.fakes.calls == []


def test_per_call_scope_and_one_served_line(env):
    """Each call has its own proxy, its own log and exactly one served line; no case text crosses."""
    env.build(arms=[T1B, T3], n_cases=2)
    assert env.run("--repeat", "1") == 0
    assert len(env.fakes.calls) == 4 and len(env.fakes.proxy_starts) == 4
    for call in env.fakes.calls:
        other = "c02" if call.case == "c01" else "c01"
        assert (
            call.case in ("c01", "c02")
            and f"Synthetic fact for {other}:" not in call.prompt
        )
    for arm_id, model in (("v0-t1b", "model-a"), ("v0-t3", "model-d")):
        for cid in ("c01", "c02"):
            base = env.root / "runs" / arm_id / cid / "run-1"
            served, aliases = evidence.read_log(base / "eval/attempt-1/proxy.log")
            assert served == [model] and aliases == 0
            (row,) = calls.read_calls(base / "out/models.jsonl")
            assert (
                row["proof"] == "gateway"
                and row["status"] == "served"
                and row["role"] == "v0"
            )
            assert (
                row["call_id"] == f"{arm_id}-{cid}-r1-v0-a1" and row["effort"] == "high"
            )
            assert row["requested_model"] == row["launched_model"] == model
    assert sorted(env.fakes.proxy_stops) == sorted(s[0] for s in env.fakes.proxy_starts)


def test_files_are_written_under_a_temporary_name_and_renamed(env):
    env.build(arms=[T1B], n_cases=1)
    assert env.run("--repeat", "1") == 0
    names = [p.name for p in env.root.rglob("*") if p.is_file()]
    assert not [n for n in names if n.endswith((".tmp", ".part"))]
    base = env.root / "runs/v0-t1b/c01/run-1"
    for rel in ("out/request.json", "out/result.json", "out/models.jsonl", "eval/prompt.sha256",
                "eval/timing.json", "eval/complete.json", "eval/attempt-1/stdout.jsonl",
                "eval/attempt-1/raw-reply.txt", "eval/attempt-1/proxy.log", "eval/attempt-1/complete.json"):  # fmt: skip
        assert (base / rel).is_file(), rel
    # the full prompt is saved where the six-word audit looks (`runs/**/prompt.txt`), beside its hash
    prompt = base / "eval/prompt.txt"
    assert prompt.is_file() and prompt in leak.prompt_files(env.root)
    digest = hashlib.sha256(
        prompt.read_text(encoding="utf-8").encode("utf-8")
    ).hexdigest()
    assert (base / "eval/prompt.sha256").read_text().strip() == digest
    assert sorted(p.name for p in (base / "out").iterdir()) == [
        "models.jsonl",
        "request.json",
        "result.json",
    ]
    request = json.loads((base / "out/request.json").read_text())
    assert (
        request["origin"] == {"kind": "eval", "requested_by": "decide-eval"}
        and request["config"] == "v0"
    )
    assert request["output_dir"] == str(base / "out") and request["run_id"].endswith(
        "-v0-t1b-c01-r1"
    )
    assert request["sources"] and all(Path(s).is_absolute() for s in request["sources"])
    timing = json.loads((base / "eval/timing.json").read_text())
    assert cases.is_utc(timing["started_at"]) and cases.is_utc(timing["ended_at"])


# ---------------------------------------------------------------- retries and INVALID rules


def test_an_infrastructure_fault_is_retried_after_60_and_300_seconds_with_identical_inputs(
    env,
):
    # a substituted model on the first two launches of the same inputs, a good call on the third
    env.fakes.script = lambda call: fk.Reply(
        fk.arm_reply(), served=["model-z"] if call.nth < 3 else None
    )
    env.build(arms=[T1B], n_cases=1)
    assert env.run("--repeat", "1") == 0
    assert env.fakes.sleeps == [60, 300]
    assert len(env.fakes.calls) == 3 and len({c.prompt for c in env.fakes.calls}) == 1
    base = env.root / "runs/v0-t1b/c01/run-1"
    assert sorted(p.name for p in (base / "eval").glob("attempt-*")) == [
        "attempt-1",
        "attempt-2",
        "attempt-3",
    ]
    rows = calls.read_calls(base / "out/models.jsonl")  # every attempt is kept
    assert [r["call_id"] for r in rows] == [f"v0-t1b-c01-r1-v0-a{n}" for n in (1, 2, 3)]
    assert [r["status"] for r in rows] == ["substituted", "substituted", "served"]
    assert {e["attempt"]: e["state"] for e in entries(env)} == {
        1: "complete-invalid",
        2: "complete-invalid",
        3: "complete-valid",
    }
    assert (base / "out/result.json").is_file()
    assert "retry in 60 s" in (env.root / "departures.md").read_text()


def test_a_call_still_invalid_after_two_retries_is_invalid(env):
    env.fakes.script = lambda c: fk.Reply(None, rc=1)  # exits non-zero before any reply
    env.build(arms=[T1B], n_cases=1)
    assert (
        env.run("--repeat", "1") == 0
    )  # an INVALID repeat is a result; the arm is not yet stopped
    assert env.fakes.sleeps == [60, 300] and len(env.fakes.calls) == 3
    base = env.root / "runs/v0-t1b/c01/run-1"
    assert not (base / "out/result.json").exists()
    assert entries(env)[-1]["state"] == "complete-invalid"
    record = json.loads((base / "eval/complete.json").read_text())
    assert (
        record["valid"] is False
        and "I8" in record["rules"]
        and record["freeze_root"] == fk.ROOT
    )


def test_a_timeout_is_retried_and_a_failed_row_never_is(env):
    env.fakes.script = lambda c: (
        fk.Reply(None, rc=124) if c.nth == 1 else fk.Reply(fk.arm_reply())
    )
    env.build(arms=[T1B], n_cases=1)
    assert env.run("--repeat", "1") == 0
    assert env.fakes.sleeps == [60]
    rows = calls.read_calls(env.root / "runs/v0-t1b/c01/run-1/out/models.jsonl")
    assert rows[0]["outcome"] == "timeout" and rows[1]["outcome"] == "ok"


def test_a_failed_row_is_valid_and_never_retried(env):
    env.fakes.script = lambda c: fk.Reply("this is not JSON")
    env.build(arms=[T1B], n_cases=1)
    assert env.run("--repeat", "1") == 0
    assert env.fakes.sleeps == [] and len(env.fakes.calls) == 1
    base = env.root / "runs/v0-t1b/c01/run-1"
    assert (
        json.loads((base / "out/result.json").read_text())["decisions"][0]["status"]
        == "failed"
    )
    assert entries(env)[0]["state"] == "complete-valid"
    assert json.loads((base / "eval/complete.json").read_text())["failed"] is True


def test_a_null_pick_is_a_failed_row(env):
    env.fakes.script = lambda c: fk.Reply(fk.arm_reply(pick=None))
    env.build(arms=[T1B], n_cases=1)
    assert env.run("--repeat", "1") == 0
    row = json.loads((env.root / "runs/v0-t1b/c01/run-1/out/result.json").read_text())[
        "decisions"
    ][0]
    assert row["status"] == "failed" and row["rationale"] == "null pick"


# ---------------------------------------------------------------- panel seats and the chair


def panel_script(seat_replies: dict[str, fk.Reply] | None = None):
    def script(call):
        if "Seat A:" not in call.prompt and seat_replies and call.model in seat_replies:
            return seat_replies[call.model]
        return fk.Reply(fk.arm_reply("o2" if "Seat A:" in call.prompt else "o1"))

    return script


def test_the_chair_waits_for_its_seats_and_sees_their_replies_in_a_seeded_order(env):
    env.fakes.script = panel_script()
    env.build(arms=[PANEL], n_cases=1)
    assert env.run("--repeat", "1") == 0
    seats = [c for c in env.fakes.calls if "Seat A:" not in c.prompt]
    (chair,) = [c for c in env.fakes.calls if "Seat A:" in c.prompt]
    assert (
        sorted(c.model for c in seats) == ["model-b", "model-c"]
        and chair.model == "model-b"
    )
    chair_start = env.fakes.events.index(("start", env.fakes.calls.index(chair)))
    assert chair_start > max(
        env.fakes.events.index(("end", env.fakes.calls.index(s))) for s in seats
    )
    paragraph = (
        freeze.PACKAGE_ROOT / "cli/review/decide/eval/data/chair-prompt.md"
    ).read_text()
    assert (
        chair.prompt.startswith(v0_text().rstrip("\n"))
        and paragraph.strip() in chair.prompt
    )
    assert (
        "Seat A:" in chair.prompt
        and "Seat B:" in chair.prompt
        and "Seat C:" not in chair.prompt
    )
    assert (
        "model-b" not in chair.prompt and "model-c" not in chair.prompt
    )  # no model name
    assert (
        chair.prompt.count("Synthetic rationale.") == 2
    )  # both seats' own replies, unedited
    base = env.root / "runs/panel-small2/c01/run-1"
    assert sorted(p.name for p in (base / "seats").iterdir()) == ["seat-1", "seat-2"]
    assert latest(env, "panel-small2", "c01") == dict.fromkeys(
        ("seat-1", "seat-2", "chair"), "complete-valid"
    )
    assert [r["role"] for r in calls.read_calls(base / "out/models.jsonl")] == ["chair"]
    assert calls.read_calls(base / "seats/seat-1/out/models.jsonl")[0]["role"] == "seat"
    # the chair's full prompt, with both raw seat replies, is saved where the six-word audit looks
    saved = base / "eval/prompt.txt"
    assert saved in leak.prompt_files(env.root)
    assert saved.read_text(encoding="utf-8") == chair.prompt
    assert saved.read_text(encoding="utf-8").count("Synthetic rationale.") == 2


def test_an_invalid_seat_makes_the_repeat_invalid_and_the_chair_never_runs(env):
    env.fakes.script = panel_script(
        {"model-c": fk.Reply(fk.arm_reply(), served=["model-z"])}
    )
    env.build(arms=[PANEL], n_cases=1)
    assert env.run("--repeat", "1") == 0
    assert not [c for c in env.fakes.calls if "Seat A:" in c.prompt]
    assert latest(env, "panel-small2", "c01") == {
        "seat-1": "complete-valid",
        "seat-2": "complete-invalid",
        "chair": "complete-invalid",
    }
    base = env.root / "runs/panel-small2/c01/run-1"
    assert not (base / "out/result.json").exists()
    assert json.loads((base / "eval/complete.json").read_text())["valid"] is False


def test_a_seat_whose_row_failed_makes_the_repeat_failed_and_names_the_seat(env):
    env.fakes.script = panel_script({"model-c": fk.Reply("not JSON at all")})
    env.build(arms=[PANEL], n_cases=1)
    assert env.run("--repeat", "1") == 0
    assert not [
        c for c in env.fakes.calls if "Seat A:" in c.prompt
    ]  # never on fewer drafts
    assert env.fakes.sleeps == []  # a failed row is never retried
    base = env.root / "runs/panel-small2/c01/run-1"
    row = json.loads((base / "out/result.json").read_text())["decisions"][0]
    assert row["status"] == "failed" and "seat-2" in row["rationale"]
    assert {e["unit"] for e in entries(env)} == {"seat-1", "seat-2"}  # no chair entry
    assert not (base / "eval/scratch-result").exists()
    assert json.loads((base / "eval/complete.json").read_text())["failed"] is True


def test_a_stop_before_the_chair_is_dropped_leaves_the_result_and_blocks_scoring(
    env, monkeypatch
):
    """The failed-seat result row and the cell record are saved first; until the chair's pending
    entry is dropped, scoring stays blocked, and the rerun drops it without a new call."""
    env.fakes.script = panel_script({"model-c": fk.Reply("not JSON at all")})
    env.build(arms=[PANEL], n_cases=1)

    def stop(self, key):
        raise RuntimeError("the machine stopped before the chair was dropped")

    real = runner_supervisor.Supervisor.drop
    monkeypatch.setattr(runner_supervisor.Supervisor, "drop", stop)
    try:
        env.run("--repeat", "1")
    except RuntimeError:
        pass
    base = env.root / "runs/panel-small2/c01/run-1"
    row = json.loads((base / "out/result.json").read_text())["decisions"][0]
    assert (
        row["status"] == "failed"
    )  # an answered repeat is never left without a result row
    assert json.loads((base / "eval/complete.json").read_text())["failed"] is True
    assert [e["state"] for e in entries(env) if e["unit"] == "chair"] == ["pending"]
    with pytest.raises(SystemExit):  # E-CALLS-OPEN
        score.assert_no_open_calls(env.root, fk.ROOT)
    launched = len(env.fakes.calls)
    monkeypatch.setattr(runner_supervisor.Supervisor, "drop", real)
    assert env.run("--repeat", "1") == 0 and len(env.fakes.calls) == launched
    assert {e["unit"] for e in entries(env)} == {"seat-1", "seat-2"}
    score.assert_no_open_calls(env.root, fk.ROOT)


def test_resuming_a_failed_seat_cell_adds_no_chair_entry_and_scoring_is_not_blocked(
    env,
):
    env.fakes.script = panel_script({"model-c": fk.Reply("not JSON at all")})
    env.build(arms=[PANEL], n_cases=1)
    for _ in range(
        2
    ):  # the second run is a resume of a cell that has a completion record
        assert env.run("--repeat", "1") == 0
        assert {e["unit"] for e in entries(env)} == {"seat-1", "seat-2"}
        assert calls.blocking_calls(env.state()) == []
        score.assert_no_open_calls(env.root, fk.ROOT)  # exits 1 on an open call
    assert len(env.fakes.calls) == 2  # the resume launched nothing


def test_resuming_an_invalid_seat_cell_keeps_its_invalid_chair_and_does_not_block(env):
    env.fakes.script = panel_script(
        {"model-c": fk.Reply(fk.arm_reply(), served=["model-z"])}
    )
    env.build(arms=[PANEL], n_cases=1)
    launched = None
    for _ in range(2):
        assert env.run("--repeat", "1") == 0
        launched = len(env.fakes.calls) if launched is None else launched
        assert latest(env, "panel-small2", "c01")["chair"] == "complete-invalid"
        assert calls.blocking_calls(env.state()) == []
        score.assert_no_open_calls(env.root, fk.ROOT)
    assert len(env.fakes.calls) == launched  # the resume launched nothing


def test_two_seats_served_by_one_model_make_the_repeat_invalid(env):
    env.fakes.script = panel_script()
    env.build(arms=[PANEL], n_cases=1, models={"panel-small2": ["model-b", "model-b"]})
    assert env.run("--repeat", "1") == 0
    assert not [c for c in env.fakes.calls if "Seat A:" in c.prompt]
    base = env.root / "runs/panel-small2/c01/run-1"
    assert "I4" in json.loads((base / "eval/complete.json").read_text())["reason"]
    assert latest(env, "panel-small2", "c01")["chair"] == "complete-invalid"


# ---------------------------------------------------------------- the lock


def test_a_second_supervisor_exits_1(env, capsys):
    env.build(arms=[T1B], n_cases=1)
    first = runner_supervisor.Supervisor(
        env.root,
        study_id="synthetic-s1",
        freeze_root=fk.ROOT,
        deps=env.deps,
        upstream=fk.UPSTREAM,
        echo=False,
    )
    with first:
        assert env.run("--repeat", "1") == 1
    assert "E-LOCKED" in capsys.readouterr().err and env.fakes.calls == []
    assert env.run("--repeat", "1") == 0  # the lock was released


def test_a_killed_supervisor_leaves_no_stale_lock(env):
    env.build(arms=[T1B], n_cases=1)
    lock = env.root / runner_supervisor.LOCK_FILE
    code = (
        "import fcntl, os, sys, time\n"
        "fd = os.open(sys.argv[1], os.O_RDWR | os.O_CREAT)\n"
        "fcntl.flock(fd, fcntl.LOCK_EX)\n"
        "print('locked', flush=True)\n"
        "time.sleep(120)\n"
    )
    holder = subprocess.Popen(
        [sys.executable, "-c", code, str(lock)], stdout=subprocess.PIPE, text=True
    )

    def supervisor() -> runner_supervisor.Supervisor:
        return runner_supervisor.Supervisor(
            env.root,
            study_id="synthetic-s1",
            freeze_root=fk.ROOT,
            deps=env.deps,
            upstream=fk.UPSTREAM,
            echo=False,
        )

    try:
        assert holder.stdout.readline().strip() == "locked"
        with pytest.raises(runner_env.SupervisorLocked):
            supervisor().acquire()
    finally:
        holder.kill()
        holder.wait()
    assert lock.exists()  # the file stays; the lock does not
    with supervisor():
        pass
    fd = os.open(lock, os.O_RDWR)
    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)  # free again
    os.close(fd)


def _fake_proxy(tmp: Path, log: Path) -> subprocess.Popen[bytes]:
    """A process that looks like a proxy left by a killed supervisor: own session, the proxy
    script's name in its command line, `GW_PROXY_LOGFILE` in its environment."""
    script = tmp / runner_supervisor.PROXY_SCRIPT_NAME
    script.write_text("import time\ntime.sleep(120)\n", encoding="utf-8")
    return subprocess.Popen(
        [sys.executable, str(script)],
        env={**os.environ, "GW_PROXY_LOGFILE": str(log)},
        start_new_session=True,
    )


def _supervisor(env: Env) -> runner_supervisor.Supervisor:
    return runner_supervisor.Supervisor(
        env.root, study_id="synthetic-s1", freeze_root=fk.ROOT, deps=env.deps,
        upstream=fk.UPSTREAM, echo=False,
    )  # fmt: skip


def test_a_killed_supervisors_proxy_is_stopped_when_the_next_supervisor_starts(env):
    env.build(arms=[T1B], n_cases=1)
    orphan = _fake_proxy(
        env.tmp, env.root / "runs/a/c01/run-1/eval/attempt-1/proxy.log"
    )
    elsewhere = _fake_proxy(env.tmp, env.tmp / "another-study/proxy.log")
    try:
        with _supervisor(env):
            assert orphan.wait(timeout=10) == -15  # SIGTERM from the new supervisor
            assert elsewhere.poll() is None  # another study's proxy is left alone
        assert "1 proxy process(es) left by an earlier supervisor" in (
            env.root / "departures.md"
        ).read_text(encoding="utf-8")
    finally:
        for proc in (orphan, elsewhere):
            proc.kill()
            proc.wait()


def test_a_supervisor_refused_by_the_lock_stops_no_proxy(env):
    env.build(arms=[T1B], n_cases=1)
    live = None
    try:
        with _supervisor(env):
            live = _fake_proxy(
                env.tmp, env.root / "runs/a/c01/run-1/eval/attempt-1/proxy.log"
            )
            with pytest.raises(runner_env.SupervisorLocked):
                _supervisor(env).acquire()
            assert live.poll() is None  # the lock holder's own proxy stays up
    finally:
        if live is not None:
            live.kill()
            live.wait()


# ---------------------------------------------------------------- crash, duplicate, resume


class Crash(Exception):
    pass


def test_a_reply_without_a_completion_record_is_listed_blocks_scoring_and_never_reruns(
    env, monkeypatch, capsys
):
    env.build(arms=[T1B], n_cases=3, repeats=1, proxy_slots=1)
    real_commit = runner_supervisor.Supervisor._commit
    boom = {
        "left": 1
    }  # only the first call dies between its reply and its completion record

    def commit(self, *a, **k):
        if boom["left"]:
            boom["left"] -= 1
            raise Crash("killed between the reply and its completion record")
        return real_commit(self, *a, **k)

    monkeypatch.setattr(runner_supervisor.Supervisor, "_commit", commit)
    with pytest.raises(Crash):
        env.run()
    crashed = env.fakes.calls[0]
    attempt = env.root / "runs/v0-t1b" / crashed.case / "run-1/eval/attempt-1"
    assert (attempt / "stdout.jsonl").is_file() and not (
        attempt / "complete.json"
    ).exists()
    assert [e["state"] for e in entries(env) if e["case_id"] == crashed.case] == [
        "running"
    ]
    assert calls.blocking_calls(env.state())
    launched = len(env.fakes.calls)
    assert env.run() == 1  # resumed: the crashed call is listed, the other cases run
    assert "E-CALLS-OPEN" in capsys.readouterr().err
    assert len(env.fakes.calls) <= 3 and crashed.case not in [
        c.case for c in env.fakes.calls[launched:]
    ]
    done = {c.case for c in env.fakes.calls} - {crashed.case}
    assert (
        len(done) == 2
    )  # every other case ran once; the crashed one was not launched again
    assert [c.case for c in env.fakes.calls].count(crashed.case) == 1
    blocked = [
        e for e in calls.blocking_calls(env.state()) if e["case_id"] == crashed.case
    ]
    assert [e["state"] for e in blocked] == ["interrupted"]
    assert (
        "reply arrived without a completion record"
        in (env.root / "departures.md").read_text()
    )
    with pytest.raises(SystemExit) as stopped:  # score refuses while a call is open
        score.assert_no_open_calls(env.root, fk.ROOT)
    assert stopped.value.code == 1
    total = len(env.fakes.calls)
    assert (
        env.run() == 1 and len(env.fakes.calls) == total
    )  # and again: still never re-run


def test_a_reply_left_in_the_partial_stream_of_a_killed_supervisor_is_not_relaunched(
    env, monkeypatch, capsys
):
    """SIGKILL never renames `stdout.jsonl.part`: a non-empty partial stream is an arrived reply."""
    env.build(arms=[T1B], n_cases=2, repeats=1, proxy_slots=1)
    real_commit = runner_supervisor.Supervisor._commit
    boom = {"left": 1}

    def commit(self, *a, **k):
        if boom["left"]:
            boom["left"] -= 1
            raise Crash("killed between the reply and its completion record")
        return real_commit(self, *a, **k)

    monkeypatch.setattr(runner_supervisor.Supervisor, "_commit", commit)
    with pytest.raises(Crash):
        env.run()
    crashed = env.fakes.calls[0]
    attempt = env.root / "runs/v0-t1b" / crashed.case / "run-1/eval/attempt-1"
    (attempt / "stdout.jsonl").rename(
        attempt / "stdout.jsonl.part"
    )  # as if killed mid-launch
    assert env.run() == 1 and "E-CALLS-OPEN" in capsys.readouterr().err
    assert [c.case for c in env.fakes.calls].count(
        crashed.case
    ) == 1  # never launched again
    blocked = [
        e for e in calls.blocking_calls(env.state()) if e["case_id"] == crashed.case
    ]
    assert [e["state"] for e in blocked] == ["interrupted"]


def test_a_call_folder_is_created_exclusively_and_a_unit_runs_once_at_a_time(env):
    env.build(arms=[T1B], n_cases=1)
    study, sup = open_run(env)
    with sup:
        unit = a_unit(runner.Run(study, sup, study.arms))
        sup.plan([unit.key])
        gate, release = threading.Event(), threading.Event()
        env.fakes.on_start = lambda c: (gate.set(), release.wait(5))
        worker = threading.Thread(target=sup.run_unit, args=(unit,))
        worker.start()
        assert gate.wait(5)
        with pytest.raises(runner_env.DuplicateDispatch):
            sup.run_unit(unit)  # the same call dispatched twice
        release.set()
        worker.join(10)
        assert len(env.fakes.calls) == 1
        with pytest.raises(runner_env.DuplicateDispatch):
            sup._launch(unit, 1, 1)  # its folder exists: never created twice


def test_resume_skips_only_cells_whose_record_and_hashes_match(env, capsys):
    env.build(arms=[T1B], n_cases=2, repeats=1)
    assert env.run() == 0
    launched = len(env.fakes.calls)
    assert launched == 2
    assert env.run() == 0 and len(env.fakes.calls) == launched  # everything is skipped
    target = env.root / "runs/v0-t1b/c01/run-1/eval/attempt-1/raw-reply.txt"
    original = target.read_text()
    target.write_text(original + " ")  # a changed output
    assert env.run() == 1 and "E-RESUME-MISMATCH" in capsys.readouterr().err
    assert (
        len(env.fakes.calls) == launched
    )  # it is not run again, silently or otherwise
    target.write_text(original)
    record = env.root / "runs/v0-t1b/c02/run-1/eval/complete.json"
    obj = json.loads(record.read_text())
    record.write_text(json.dumps({**obj, "freeze_root": "another-root"}))
    assert env.run() == 1 and "E-RESUME-MISMATCH" in capsys.readouterr().err
    assert len(env.fakes.calls) == launched
    record.write_text(json.dumps(obj))
    assert env.run() == 0 and len(env.fakes.calls) == launched


def test_resume_refuses_a_run_state_of_another_freeze_root(env, capsys):
    env.build(arms=[T1B], n_cases=1, repeats=1)
    assert env.run() == 0
    env.fakes.root = "another-root"
    assert env.run() == 1 and "E-FREEZE-ROOT" in capsys.readouterr().err


def test_a_call_that_died_before_any_reply_is_launched_again_as_a_new_attempt(env):
    env.build(arms=[T1B], n_cases=1, repeats=1)
    study, sup = open_run(env)
    with sup:
        unit = a_unit(runner.Run(study, sup, study.arms))
        (unit.eval_dir / "attempt-1").mkdir(
            parents=True
        )  # a started call with no reply
        sup.set_state(unit.key, 1, "running")
        outcome = sup.run_unit(unit)
    assert outcome.valid and (unit.eval_dir / "attempt-2/complete.json").is_file()
    assert {e["attempt"]: e["state"] for e in entries(env)} == {
        1: "interrupted",
        2: "complete-valid",
    }
    assert (
        calls.blocking_calls(env.state()) == []
    )  # the later attempt supersedes the first


def test_a_stopped_call_does_not_hide_the_error_that_stopped_the_run(env):
    from concurrent.futures import ThreadPoolExecutor

    sup = _supervisor(env)
    ran = threading.Event()

    def stopped() -> None:
        ran.wait(10)  # the real error is already under way when this one is seen first
        raise runner_env.RunnerError("the run stopped after an error", "E-STOPPED")

    def broken() -> None:
        ran.set()
        raise runner_env.InputChanged("a prompt changed")

    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(stopped), pool.submit(broken)]  # stopped comes first
        with pytest.raises(runner_env.InputChanged):
            sup.gather(futures)
    assert sup.abort.is_set()


def test_a_resumed_call_rebuilds_the_same_prompt_from_its_saved_request(env):
    """A call killed after its inputs were written (no reply) is run again by a new process.
    The new process reads the saved request, so the saved file must give back the first prompt
    byte for byte (the key order of the request is part of the prompt)."""
    env.build(arms=[T1B], n_cases=1, repeats=1)
    study, sup = open_run(env)
    with sup:
        first = a_unit(runner.Run(study, sup, study.arms))
        sup._write_inputs(first)  # what the killed launch had done
        (first.eval_dir / "attempt-1").mkdir(parents=True)
        sup.set_state(first.key, 1, "running")
        again = a_unit(runner.Run(study, sup, study.arms))  # the new process
        assert again.prompt == first.prompt
        outcome = sup.run_unit(again)
    assert outcome.valid and (first.eval_dir / "attempt-2/complete.json").is_file()


# ---------------------------------------------------------------- order, concurrency, verify


def test_the_seed_order_is_reproducible_and_the_run_follows_it(env):
    env.fakes.delay = 0
    env.build(arms=[T1B, T3], n_cases=6, proxy_slots=1)
    ids, arms = [f"c{n:02d}" for n in range(1, 7)], ["v0-t1b", "v0-t3"]
    first = runner_env.run_order(fk.ROOT, 1, ids, arms)
    assert first == runner_env.run_order(fk.ROOT, 1, ids, arms)
    assert first != runner_env.run_order(fk.ROOT, 2, ids, arms)
    assert first != runner_env.run_order("another-root", 1, ids, arms)
    assert sorted(first) == sorted((c, a) for c in ids for a in arms)
    assert runner_env.repeat_seed(fk.ROOT, 1) != runner_env.repeat_seed(fk.ROOT, 2)
    assert env.run("--repeat", "1") == 0
    model_arm = {"model-a": "v0-t1b", "model-d": "v0-t3"}
    assert [(c.case, model_arm[c.model]) for c in env.fakes.calls] == first
    assert env.run("--repeat", "2") == 0  # the second repeat has its own seeded order
    second = [(c.case, model_arm[c.model]) for c in env.fakes.calls[len(first) :]]
    assert second == runner_env.run_order(fk.ROOT, 2, ids, arms)


def test_at_most_three_calls_run_at_once_each_with_its_own_proxy_slot(env):
    env.fakes.delay = 0.05
    env.build(arms=[T1B, T3], n_cases=6, repeats=1)
    assert env.run() == 0
    assert 2 <= env.fakes.max_active <= 3
    assert {s for s, _, _ in env.fakes.proxy_starts} <= {1, 2, 3}
    assert len(env.fakes.proxy_starts) == len(env.fakes.proxy_stops) == 12


def test_verify_runs_before_each_repeat(env):
    env.build(arms=[T1B], n_cases=2, repeats=3, proxy_slots=1)
    assert env.run() == 0
    assert env.fakes.verify_calls == 1 + 3  # the prelude, then before each repeat


def test_loaded_inputs_are_rehashed_before_each_launch(env, capsys):
    env.build(arms=[T1B], n_cases=2, repeats=1, proxy_slots=1)
    prompt_file = env.root / "frozen/v0-prompt.md"
    env.fakes.on_start = lambda c: prompt_file.write_bytes(
        prompt_file.read_bytes() + b" "
    )
    assert env.run() == 1 and "E-INPUT-CHANGED" in capsys.readouterr().err
    assert len(env.fakes.calls) == 1  # the second launch never happened


def test_an_arm_with_too_many_invalid_cases_is_stopped_and_reported(env, capsys):
    env.fakes.script = lambda c: fk.Reply(
        fk.arm_reply(), served=["model-z"] if c.model == "model-a" else None
    )
    env.fakes.delay = 0
    env.build(arms=[T1B, T3], n_cases=4)
    assert env.run() == 1
    assert "E-ARM-INVALID" in capsys.readouterr().err
    status = json.loads((env.root / "arm-status.json").read_text())
    assert (
        status["freeze_root"] == fk.ROOT
        and status["arms"]["v0-t1b"]["status"] == "INVALID"
    )
    assert "v0-t3" not in status["arms"]
    assert (
        len([c for c in env.fakes.calls if c.model == "model-a"]) == 4 * 2 * 3
    )  # repeat 3 never ran
    assert (
        len([c for c in env.fakes.calls if c.model == "model-d"]) == 4 * 3
    )  # the other arm went on
    assert not [
        e for e in entries(env) if e["state"] in calls.OPEN_STATES
    ]  # nothing left open
    assert "stopped" in (env.root / "departures.md").read_text()


def test_a_stopped_arm_stays_stopped_when_a_later_repeat_is_run_by_itself(env, capsys):
    """The stop rule survives separate invocations: `--repeat 3` after the arm stopped launches
    nothing for that arm."""
    env.fakes.script = lambda c: fk.Reply(
        fk.arm_reply(), served=["model-z"] if c.model == "model-a" else None
    )
    env.fakes.delay = 0
    env.build(arms=[T1B, T3], n_cases=4)
    assert env.run() == 1
    capsys.readouterr()
    stopped_arm_calls = len([c for c in env.fakes.calls if c.model == "model-a"])
    assert stopped_arm_calls == 4 * 2 * 3
    assert env.run("--repeat", "3") == 1
    assert "E-ARM-INVALID" in capsys.readouterr().err
    assert (
        len([c for c in env.fakes.calls if c.model == "model-a"]) == stopped_arm_calls
    )
    assert not [e for e in entries(env) if e["state"] in calls.OPEN_STATES]


def test_a_finished_call_is_not_accepted_for_inputs_it_never_saw(env, capsys):
    """Resume skips a finished call only when its saved inputs equal the current ones."""
    env.build(arms=[T1B], n_cases=1, repeats=1, proxy_slots=1)
    assert env.run() == 0
    launched = len(env.fakes.calls)
    capsys.readouterr()
    saved = env.root / "runs/v0-t1b/c01/run-1/eval/prompt.txt"
    saved.write_text(saved.read_text(encoding="utf-8") + " (the case was edited)")
    assert env.run() == 1 and "E-INPUT-CHANGED" in capsys.readouterr().err
    assert (
        len(env.fakes.calls) == launched
    )  # a finished call is never relaunched either


def test_a_call_stays_open_until_its_unit_is_finalized(env, monkeypatch):
    """A stop between the attempt's `complete.json` and the unit's completion record must not
    look like a closed call: scoring stays blocked, and the rerun closes it without a call."""
    env.build(arms=[T1B], n_cases=1, repeats=1, proxy_slots=1)

    def stop(self, unit, rec):
        raise RuntimeError("the machine stopped at the start of finalization")

    real = runner_supervisor.Supervisor._finalize
    monkeypatch.setattr(runner_supervisor.Supervisor, "_finalize", stop)
    try:
        env.run()
    except RuntimeError:
        pass
    launched = len(env.fakes.calls)
    assert [e["state"] for e in entries(env)] == ["running"]
    with pytest.raises(SystemExit) as stopped:  # E-CALLS-OPEN
        score.assert_no_open_calls(env.root, env.state()["freeze_root"])
    assert stopped.value.code == 1
    monkeypatch.setattr(runner_supervisor.Supervisor, "_finalize", real)
    assert env.run() == 0 and len(env.fakes.calls) == launched
    assert [e["state"] for e in entries(env)] == ["complete-valid"]


def test_a_recovered_attempt_is_finalized_only_for_the_inputs_it_saw(env, capsys):
    """A run stopped after an attempt's `complete.json` but before the unit's own completion
    record is finished from the attempt, and only when the saved inputs still match."""
    env.build(arms=[T1B], n_cases=1, repeats=1, proxy_slots=1)
    assert env.run() == 0
    launched = len(env.fakes.calls)
    eval_dir = env.root / "runs/v0-t1b/c01/run-1/eval"
    (
        eval_dir / "complete.json"
    ).unlink()  # the stop: the attempt is committed, the unit is not
    assert (
        env.run() == 0 and len(env.fakes.calls) == launched
    )  # finished without a new call
    assert (eval_dir / "complete.json").is_file()
    (eval_dir / "complete.json").unlink()
    saved = eval_dir / "prompt.txt"
    saved.write_text(saved.read_text(encoding="utf-8") + " (the case was edited)")
    capsys.readouterr()
    assert env.run() == 1 and "E-INPUT-CHANGED" in capsys.readouterr().err
    assert len(env.fakes.calls) == launched
    assert not (eval_dir / "complete.json").exists()


def test_ten_percent_exactly_does_not_stop_an_arm(env):
    env.fakes.script = lambda c: fk.Reply(
        fk.arm_reply(), served=["model-z"] if c.case == "c01" else None
    )
    env.fakes.delay = 0
    env.build(arms=[T1B], n_cases=10)
    assert (
        env.run() == 0
    )  # one invalid case of ten is exactly 10 percent, not more than 10 percent
    assert not (env.root / "arm-status.json").exists()


def test_every_output_file_records_the_freeze_root(env):
    env.fakes.script = panel_script()
    env.build(arms=[T1B, PANEL], n_cases=1)
    assert env.run() == 0
    tree = fk.Tree(env.root)
    found = [n for n in tree.files if n.endswith(("/complete.json", "/timing.json"))]
    assert len(found) > 16
    for rel in found:
        assert json.loads(tree.files[rel])["freeze_root"] == fk.ROOT, rel
    assert json.loads(tree.files["run-state.json"])["freeze_root"] == fk.ROOT


# ---------------------------------------------------------------- dispatch, pilot and calibration gates


def test_a_decide_arm_with_an_unknown_configuration_is_refused(env, capsys):
    decide = fk.arm("quick-decide", "decide", config="quick")
    decide.pop("panel_template")
    env.build(arms=[T1B, decide], n_cases=1)
    assert env.run() == 1
    err = capsys.readouterr().err
    assert "not defined in the skill's panels" in err and "quick-decide" in err
    assert env.fakes.calls == [] and not (env.root / "runs").exists()
    assert env.run("--arm", "v0-t1b", "--repeat", "1") == 0  # the other arms still run


def test_a_pilot_runs_without_calibration_and_a_scored_study_is_refused(env, capsys):
    env.build(arms=[T1B], n_cases=1, pilot=True)
    assert env.run("--repeat", "1") == 0 and len(env.fakes.calls) == 1
    scored = Env(env.tmp, env.fakes, env.tmp / "scored", env.deps)
    scored.build(arms=[T1B], n_cases=1, pilot=False)
    before = len(env.fakes.calls)
    assert scored.run("--repeat", "1") == 1
    assert "E-CALIBRATION-REQUIRED" in capsys.readouterr().err
    assert len(env.fakes.calls) == before and not (scored.root / "runs").exists()


def test_a_failed_calibration_blocks_a_scored_run(env, capsys):
    env.build(arms=[T1B], n_cases=1, pilot=False)
    note = {"schema": "decide-eval-calibration/1"}
    syn.write_json(
        env.root / "calibration.json", {**note, "freeze_root": fk.ROOT, "passed": False}
    )
    assert (
        env.run("--repeat", "1") == 1
        and "E-CALIBRATION-FAILED" in capsys.readouterr().err
    )
    syn.write_json(
        env.root / "calibration.json", {**note, "freeze_root": "stale", "passed": True}
    )
    assert (
        env.run("--repeat", "1") == 1
        and "E-CALIBRATION-REQUIRED" in capsys.readouterr().err
    )
    assert env.fakes.calls == []
    syn.write_json(
        env.root / "calibration.json", {**note, "freeze_root": fk.ROOT, "passed": True}
    )
    assert (
        env.run("--repeat", "1") == 0 and env.fakes.calls
    )  # only now did a call launch


def test_usage_errors_exit_2(env):
    env.build(arms=[T1B], n_cases=1)
    assert env.run("--arm", "no-such-arm") == 2
    assert env.run("--repeat", "9") == 2
    assert fk.invoke(runner.run_main, []) == 2


def test_the_frozen_entry_must_load_its_modules_from_frozen(env, capsys):
    env.build(arms=[T1B], n_cases=1)
    env.fakes.entry_hook = lambda argv, cwd: (
        0,
        json.dumps({"modules": ["/elsewhere/score.py"]}),
        "",
    )
    assert env.run() == 1 and "E-FROZEN-ENTRY" in capsys.readouterr().err
    env.fakes.entry_hook = None
    assert env.run("--repeat", "1") == 0
    argv = env.fakes.entry_calls[-1]
    assert argv[:4] == ["uv", "run", "--no-project", "python"]
    assert argv[-2:] == [str(env.root / "frozen" / freeze.ENTRY_FILE), "modules"]


def test_an_installed_module_that_differs_from_its_frozen_copy_is_refused(env, capsys):
    env.build(arms=[T1B], n_cases=1)
    frozen_stats = env.root / "frozen/superclaude/cli/review/decide/eval/stats.py"
    assert runner.frozen_differs(env.root / "frozen") == []
    frozen_stats.write_bytes(frozen_stats.read_bytes() + b"\n# changed\n")
    assert runner.frozen_differs(env.root / "frozen") == [
        "cli/review/decide/eval/stats.py"
    ]
    assert env.run() == 1 and "E-FROZEN-DIFFERS" in capsys.readouterr().err
    assert env.fakes.calls == []


# ---------------------------------------------------------------- a changed byte after the freeze (M04)

NOW = "2026-03-01T00:00:00Z"


class ResolveProc:
    """A stand-in for `_proc.run_readonly`: panel resolve, `claude --version`, git HEAD."""

    def __call__(self, argv, *, cwd=None, timeout=60):
        done = subprocess.CompletedProcess
        if argv[:4] == ["superclaude", "review", "panel", "resolve"]:
            name = argv[argv.index("--template") + 1].rsplit("decide-eval-", 1)[1]
            body = {"environment": "gateway", "reviewers": [{"model": f"model-{name}"}]}
            return done(argv, 0, json.dumps(body), "")
        if argv == ["claude", "--version"]:
            return done(argv, 0, "2.1.351 (Claude Code)\n", "")
        if argv[:3] == ["git", "rev-parse", "HEAD"]:
            return done(argv, 0, "a" * 40 + "\n", "")
        raise AssertionError(f"unexpected command {argv}")


def frozen_study(tmp_path: Path, monkeypatch) -> Path:
    """A pilot study frozen with the real `freeze_study` (fake `panel resolve` and `claude`)."""
    monkeypatch.setattr(_proc, "run_readonly", ResolveProc())
    study = tmp_path / "study"
    fk.write_study(study, arms=[fk.arm("solo-t1b")], n_cases=2, frozen=False)
    audit = {"synthetic": "audit", "complete": True}
    audit["inputs_digest"] = freeze.case_inputs_digest(study)
    (study / "leak-audit.json").write_text(json.dumps(audit), encoding="utf-8")
    (study / "study.key").write_bytes(bytes(range(32)))
    repo = tmp_path / "repo"
    project_copy = repo / ".claude" / freeze.V0_REL
    project_copy.parent.mkdir(parents=True)
    project_copy.write_bytes((freeze.PACKAGE_ROOT / freeze.V0_REL).read_bytes())
    freeze.freeze_study(
        study,
        study,
        package_root=freeze.PACKAGE_ROOT,
        repo_root=repo,
        home=tmp_path / "home",
        now=NOW,
    )
    return study


def change_byte(path: Path) -> bytes:
    original = path.read_bytes()
    path.write_bytes(original[:-1] + bytes([original[-1] ^ 1]))
    return original


@pytest.mark.parametrize(
    "rel",
    [
        "frozen/superclaude/cli/review/decide/eval/stats.py",  # a frozen scorer
        "excerpts/c01/x01.txt",  # a case file
        "frozen/v0-prompt.md",  # a prompt
        "frozen/superclaude/cli/review/decide/eval/data/judge-prompt.md",  # a judge prompt
    ],
)
def test_one_changed_byte_after_freeze_makes_run_judge_and_score_refuse(
    tmp_path, monkeypatch, capsys, rel
):
    study = frozen_study(tmp_path, monkeypatch)
    fakes = fk.Fakes()
    deps = fakes.deps(tmp_path)
    deps.verify = runner_env._verify  # the real verify
    monkeypatch.setattr(runner, "make_deps", lambda: deps)
    # this fixture has no keys, and the audit that gates scoring needs some (tested below)
    monkeypatch.setattr(runner.leak, "audit_study", lambda study: ([], [], 1))
    where = ["--study", str(study), "--private", str(study)]
    # a positive control: the untouched study passes the prelude and reaches the frozen entry
    assert fk.invoke(runner.score_main, where) == 0 and len(fakes.entry_calls) == 1
    capsys.readouterr()
    original = change_byte(study / rel)
    try:
        for command in (runner.run_main, runner.judge_main, runner.score_main):
            args = (
                where
                if command is runner.score_main
                else [*where, "--upstream", fk.UPSTREAM]
            )
            assert fk.invoke(command, args) == 1, command.__name__
            assert "E-FREEZE-MISMATCH" in capsys.readouterr().err, command.__name__
        assert (
            fakes.calls == [] and len(fakes.entry_calls) == 1
        )  # nothing launched, nothing scored
    finally:
        (study / rel).write_bytes(original)


def test_score_refuses_on_an_audit_hit_and_on_an_audit_that_searched_nothing(
    tmp_path, monkeypatch, capsys
):
    """Scoring runs the six-word audit itself: a hit, or an audit with nothing to search, scores nothing."""
    study = frozen_study(tmp_path, monkeypatch)
    fakes = fk.Fakes()
    deps = fakes.deps(tmp_path)
    deps.verify = runner_env._verify
    monkeypatch.setattr(runner, "make_deps", lambda: deps)
    where = ["--study", str(study), "--private", str(study)]
    monkeypatch.setattr(
        runner.leak, "audit_study", lambda s: ([("c01", "runs/x/prompt.txt")], [], 3)
    )
    assert fk.invoke(runner.score_main, where) == 1
    assert "E-AUDIT-HIT" in capsys.readouterr().err and fakes.entry_calls == []
    # the fixture has no keys: the real audit searches nothing and never passes
    monkeypatch.undo()
    monkeypatch.setattr(runner, "make_deps", lambda: deps)
    assert fk.invoke(runner.score_main, where) == 1
    assert "E-NOTHING-AUDITED" in capsys.readouterr().err and fakes.entry_calls == []


# ---------------------------------------------------------------- process.py is reused, never edited


def test_process_py_is_unchanged():
    repo = Path(__file__).resolve().parents[4]
    if not (repo / ".git").exists():
        pytest.skip("not a git checkout")
    done = subprocess.run(
        ["git", "diff", "--stat", "--", "src/superclaude/cli/pipeline/process.py"],
        cwd=repo, capture_output=True, text=True, check=False,
    )  # fmt: skip
    assert done.returncode == 0 and done.stdout.strip() == ""


@pytest.mark.parametrize("how", ["resolved-panel", "direct-seat", "launch-override"])
def test_an_arm_that_seats_glm_is_refused_before_any_call(
    env, capsys, monkeypatch, how
):
    """The owner, 2026-12-23: "remove glm 5.4 from all testing"."""
    if how == "resolved-panel":
        env.build(arms=[T1B], n_cases=1, models={"v0-t1b": ["glm-5.4"]})
    elif how == "launch-override":
        other = {"launch_models": {"model-a": "claude-gw-glm-5-4"}}
        env.build(arms=[{**T1B, **other}], n_cases=1)
    else:
        seats = runner.decide_arm.rs.DIRECT_SEATS
        monkeypatch.setitem(seats, "direct-t3", "decide-seat-glm-5-4")
        direct = fk.arm("one-seat", "decide", config="direct-t3")
        direct.pop("panel_template")
        env.build(arms=[direct], n_cases=1)
    assert env.run() == 1
    assert "which is out of all testing" in capsys.readouterr().err
    assert env.fakes.calls == [] and not (env.root / "runs").exists()
