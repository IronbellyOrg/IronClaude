"""The `decide` arm kind of the eval (Task 9): freeze, the launch profile, a run and its score.

Fake process and proxy only: no model is called and nothing is launched. The fake session does
what the pipeline would leave behind (a `decide-models/1` ledger and `result.json`). The study,
cases and replies are invented.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

FIX = Path(__file__).resolve().parent / "eval" / "fixtures"
sys.path.insert(0, str(FIX))
sys.path.insert(0, str(FIX.parent))  # the freeze tests' study builder

import runner_fakes as fk  # noqa: E402
import synthetic_study as syn  # noqa: E402
import test_freeze as tf  # noqa: E402
from click.testing import CliRunner  # noqa: E402

from superclaude.cli.main import main  # noqa: E402
from superclaude.cli.review.decide import contract  # noqa: E402
from superclaude.cli.review.decide.eval import (  # noqa: E402
    calls,
    cases,
    decide_arm,
    freeze,
    proxy,
    runner,
    score,
)
from superclaude.cli.review.decide.pipeline import models  # noqa: E402

PACKAGE = freeze.PACKAGE_ROOT


@pytest.fixture(autouse=True)
def _sample_models_may_sit(monkeypatch):
    """These runs stand in every session and call no model, so the real panels, GLM included,
    are sample data here; a real eval run refuses them (test_runner.py)."""
    monkeypatch.setattr(runner, "OUT_OF_TESTING", ())


def arm(arm_id: str, config: str) -> dict[str, Any]:
    return {"arm_id": arm_id, "kind": "decide", "config": config, "effort": "high"}


class Session:
    """Stands in for `ClaudeProcess`: a smoke call writes its proxy lines; a decide session
    writes the ledger and `result.json` that the pipeline would."""

    served: dict[str, str] = {}  # picker id -> served model override
    started: list[dict[str, Any]] = []
    listings: list[dict[str, Any]] = []
    status = "served"
    drift = False
    probe: Any = None  # run inside a decide session, with its environment

    def __init__(self, **kw: Any) -> None:
        self.kw = kw

    def build_command(self) -> list[str]:
        return ["claude", "--print", "--no-session-persistence"]

    def start(self) -> fk.FakePopen:
        kw, env = self.kw, self.kw["env_vars"]
        Session.started.append({**kw, "command": self.build_command()})
        log = Path(env.get("GW_PROXY_LOGFILE"))
        if kw["model"] != decide_arm.ORCHESTRATOR:  # a smoke call of one picker id
            picker = kw["model"]
            model = Session.served.get(picker, picker.split("-", 2)[-1])
            log.write_text(
                f"{fk.STAMP} REQUEST alias={picker} -> real={model}\n"
                f"{fk.STAMP} RESPONSE backend served model={model}\n"
            )
            return fk.FakePopen(0)
        home = Path(env["HOME"])
        Session.listings.append(
            {
                "home": sorted(
                    p.relative_to(home).as_posix()
                    for p in home.rglob("*")
                    if p.is_file()
                ),
                "cwd": sorted(p.name for p in Path(kw["cwd"]).iterdir()),
                "settings": json.loads((home / ".claude/settings.json").read_text()),
                "env": dict(env),
                "root": home.parent,
            }
        )
        path = Path(kw["prompt"].split("--request ", 1)[1])
        request = json.loads(path.read_text())
        Session.listings[-1]["request"] = request
        if Session.probe:
            Session.probe(env, Path(kw["cwd"]), path)
        self.pipeline(request)
        kw["output_file"].write_text(
            fk.stream(decide_arm.ORCHESTRATOR, fk.Reply("done"))
        )
        kw["error_file"].write_text("")
        return fk.FakePopen(0)

    def pipeline(self, request: dict[str, Any]) -> None:
        out = Path(request["output_dir"])
        config, depth = contract.resolve_config_depth(request)
        slots = {"quick-duo": ["quick", "peer1"]}.get(config, ["quick"])
        if not decide_arm.rs.is_direct(config):
            env = self.kw["env_vars"]
            panels = Path(env["HOME"]) / ".claude/skills/sc-decide-protocol/panels"
            resolution, _ = decide_arm.rs.resolve_panel(
                config,
                run_id=request["run_id"],
                panel_dir=panels,
                tiers_path=env["SUPERCLAUDE_REVIEW_TIERS"],
            )
            if Session.drift:
                resolution["reviewers"][0]["model"] = "another-model"
            decide_arm.rs.write_resolution(out, resolution)
        for i, slot in enumerate(slots):
            record = models.reserve(
                out,
                run_id=request["run_id"],
                config=config,
                depth=depth,
                stage="quick",
                panel_role=slot,
                card_ids=["d1"],
                input_digest=f"digest-{i}",
                requested_model=f"seat-model-{i}",
                picker_id=f"picker-{i}",
                call_cap=9,
            )
            models.finish(
                out,
                record["attempt_id"],
                outcome="ok",
                tokens={"tokens_in": 100 + i, "tokens_out": 10 + i},
                wall_s=2.0 + i,
                call_evidence={
                    "served_model": f"seat-model-{i}",
                    "proof": "gateway",
                    "status": Session.status,
                },
            )
        row = json.loads(fk.arm_reply("o1", request["decisions"][0]["id"]))
        contract.write_result(
            out / "result.json",
            request,
            row["decisions"],
            out / "models.jsonl",
            "2026-12-18T10:00:00Z",
            "2026-12-18T10:00:05Z",
            pack_path=str(out / "pack.md"),
            extra={"verified": False, "checks_run": []},
        )

    def wait(self) -> int:
        return 0

    def terminate(self) -> None:
        pass


@pytest.fixture
def world(tmp_path, monkeypatch):
    """A study folder outside any checkout, the fakes and an empty home."""
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("CLAUDE_CODE_SUBAGENT_MODEL", raising=False)
    monkeypatch.delenv("SUPERCLAUDE_REVIEW_TIERS", raising=False)
    fakes = fk.Fakes()
    deps = fakes.deps(tmp_path, environ={"HOME": str(home), "PATH": "/usr/bin"})
    deps.process_cls = Session
    fake_start = deps.proxy_start

    def new_log_only(slot: int, *, logfile: Path, **kw: Any):
        if Path(logfile).exists():  # as the real proxy does
            raise proxy.ProxyError(f"proxy log must be a new file: {logfile}")
        return fake_start(slot, logfile=logfile, **kw)

    deps.proxy_start = new_log_only
    monkeypatch.setattr(runner, "make_deps", lambda: deps)
    Session.served, Session.started, Session.listings = {}, [], []
    Session.status, Session.drift, Session.probe = "served", False, None
    return tmp_path / "study", fakes, deps


def build(root: Path, arms: list[dict[str, Any]], n_cases: int = 1) -> Path:
    """A study whose decide arms are resolved and copied as `freeze` does it."""
    fk.write_study(root, arms=arms, n_cases=n_cases, repeats=1, frozen=False)
    freeze.write_frozen(root, PACKAGE, {})
    decide_arm.write_frozen(root / freeze.FROZEN, PACKAGE)
    for a in arms:
        resolved = root / "resolved" / f"{a['arm_id']}.json"
        resolved.unlink()
        if not decide_arm.rs.is_direct(a["config"]):
            syn.write_json(
                resolved,
                decide_arm.resolve(a["config"], "synthetic-s1", root / freeze.FROZEN),
            )
    for cid in [f"c{i:02d}" for i in range(1, n_cases + 1)]:
        public = cases.load_public(root / "cases" / f"{cid}.public.json")
        cases.write_json(
            root / "requests" / f"{cid}.json",
            cases.build_request(public, config="v0", output_dir=root / "out" / cid),
        )
    return root


def run(root: Path) -> int:
    return fk.invoke(
        runner.run_main,
        ["--study", str(root), "--private", str(root), "--upstream", fk.UPSTREAM],
    )


def states(root: Path) -> dict[str, str]:
    state = calls.read_run_state(root / calls.RUN_STATE_FILE)
    cell = calls.effective_units(state)[
        (list({c["arm_id"] for c in state["calls"]})[0], "c01", 1)
    ]
    return {unit: entry["state"] for unit, entry in cell.items()}


# ---- freeze (AC1, AC2) ----


def freeze_items(root: Path, a: dict[str, Any]) -> dict[str, str]:
    items = freeze.collect_arm_items(root, root, {"repeats": 1}, [a])
    return {i["path_or_opaque_id"]: i["digest"] for i in items}


def test_an_arm_hash_holds_the_resolution_the_seat_files_and_the_tier_copy(world):
    root = build(world[0], [arm("quick", "quick-t3")])
    held = freeze_items(root, arm("quick", "quick-t3"))
    assert "resolved/quick.json" in held
    assert "frozen/decide/tiers.json" in held
    seats = [k for k in held if k.startswith("frozen/decide/agents/decide-seat-")]
    assert seats and "arms.json#quick.python" in held
    target = root / seats[0]
    target.write_bytes(target.read_bytes() + b"x")  # one byte of a frozen seat file
    assert freeze_items(root, arm("quick", "quick-t3"))[seats[0]] != held[seats[0]]


@pytest.mark.parametrize("config", ["direct-t3", "direct-t4"])
def test_a_direct_arm_writes_no_resolution_and_holds_its_seat_file(world, config):
    root = build(world[0], [arm("direct", config)])
    assert not (root / "resolved" / "direct.json").exists()
    held = freeze_items(root, arm("direct", config))
    seat = decide_arm.rs.DIRECT_SEATS[config]
    assert f"frozen/decide/agents/{seat}.md" in held
    assert not any(k.startswith("resolved/") for k in held)


@pytest.fixture(name="proc")
def proc_fixture(monkeypatch):
    """The freeze tests' stand-in for `panel resolve`, `claude --version` and git."""
    fake = tf.Proc()
    monkeypatch.setattr(freeze._proc, "run_readonly", fake)
    return fake


def frozen_study(tmp_path: Path) -> tuple[Any, dict[str, Any]]:
    """A real `freeze` of a study with a panel arm and a direct arm."""
    env = tf.make_env(tmp_path)
    shutil.copytree(
        PACKAGE / "skills" / "sc-decide-protocol",
        env.pkg / "skills" / "sc-decide-protocol",
        ignore=shutil.ignore_patterns("v0-prompt.md", "__pycache__"),
        dirs_exist_ok=True,
    )
    seats = sorted((PACKAGE / "agents").glob("decide-*.md"))
    for src in [PACKAGE / "commands" / "decide.md", *seats]:
        tf.put(env.pkg / src.relative_to(PACKAGE), src.read_text(encoding="utf-8"))
    tiers = Path("cli/review/data/review-tiers.default.json")
    tf.put(env.pkg / tiers, (PACKAGE / tiers).read_text(encoding="utf-8"))
    arms = [tf.ARMS["arms"][0], arm("quick", "quick-t3"), arm("direct", "direct-t3")]
    tf.put(env.study / "arms.json", json.dumps({**tf.ARMS, "arms": arms}))
    return env, tf.do_freeze(env)


@pytest.mark.parametrize("command", ["verify", "run", "judge", "score"])
def test_a_changed_frozen_seat_file_makes_every_command_refuse(
    tmp_path, proc, capsys, command
):
    env, manifest = frozen_study(tmp_path)
    assert (env.study / "resolved" / "quick.json").is_file()
    assert not (env.study / "resolved" / "direct.json").exists()
    assert {"quick", "direct"} <= set(manifest["arm_hashes"])
    seat = decide_arm.rs.DIRECT_SEATS["direct-t3"]
    target = env.private / "frozen" / "decide" / "agents" / f"{seat}.md"
    target.write_bytes(target.read_bytes() + b"x")
    where = ["--study", str(env.study), "--private", str(env.private)]
    if command == "verify":
        out = CliRunner().invoke(main, ["review", "decide", "eval", "verify", *where])
        assert out.exit_code == 1, out.output
        said = out.output
    else:
        assert fk.invoke(getattr(runner, f"{command}_main"), where) == 1
        said = capsys.readouterr().err
    assert "E-FREEZE-MISMATCH" in said and f"{seat}.md" in said


@pytest.mark.parametrize("config", ["v0", "quick-worker-tier2", "made-up"])
def test_a_configuration_without_a_panel_file_is_refused(config):
    with pytest.raises(ValueError, match="not defined in the skill's panels"):
        decide_arm.check_config(config)


# ---- the launch profile and one run (AC3, AC4, AC5) ----


@pytest.mark.parametrize(
    "config,units", [("direct-t3", ["seat-1"]), ("quick-duo", ["seat-1", "seat-2"])]
)
def test_a_run_plans_units_from_the_configuration_and_scores_the_cell(
    world, config, units
):
    root = build(world[0], [arm("x", config)])
    assert run(root) == 0
    assert states(root) == dict.fromkeys(units, "complete-valid")
    base = root / "runs" / "x" / "c01" / "run-1"
    pipeline = calls.read_calls(base / "out" / "models.jsonl")
    assert [r["form"] for r in pipeline] == ["decide-models/1"] * len(units)
    assert pipeline[0]["seconds"] == 2.0 and pipeline[0]["role"] == "seat"
    state = calls.read_run_state(root / calls.RUN_STATE_FILE)
    cell = score.read_cell(
        root, "x", "c01", 1, calls.effective_units(state)[("x", "c01", 1)]
    )
    assert cell["valid"] and cell["pick"]["pick_option_id"] == "o1"
    # the unit rows carry every pipeline call; the scorer adds input and output tokens only
    assert cell["seconds"] == sum(r["seconds"] for r in pipeline)
    assert cell["tokens"] == sum(r["tokens_in"] + r["tokens_out"] for r in pipeline)


def test_the_profile_keeps_keys_out_and_sets_its_environment_by_override(world):
    root = build(world[0], [arm("x", "quick-t3")])
    assert run(root) == 0
    (seen,) = Session.listings
    env, scratch = seen["env"], seen["root"]
    assert env["HOME"] == str(scratch / "home")
    assert env["CLAUDE_CONFIG_DIR"] == str(scratch / "home" / ".claude")
    assert env["CLAUDE_CODE_SUBAGENT_MODEL"] == ""
    assert env["ANTHROPIC_MODEL"] == decide_arm.ORCHESTRATOR
    # only `haiku` is named, so a session never reaches the pool the workspace maps it to
    assert [n for n in env if n.startswith("ANTHROPIC_DEFAULT_")] == [
        "ANTHROPIC_DEFAULT_HAIKU_MODEL"
    ]
    assert env["ANTHROPIC_DEFAULT_HAIKU_MODEL"] == "claude-haiku-5-5"
    assert not scratch.is_relative_to(root) and seen["cwd"] == []
    assert not any("key" in p for p in seen["home"])
    assert ".claude/commands/sc/decide.md" in seen["home"]
    assert ".claude/skills/sc-decide-protocol/SKILL.md" in seen["home"]
    rules = seen["settings"]["permissions"]
    assert f"Read(//{str(root).lstrip('/')}/**)" in rules["deny"]
    assert "Bash" not in rules["allow"] and "Write" not in rules["allow"]
    assert [r for r in rules["allow"] if r.startswith("Bash(")] == list(
        decide_arm.bash_allow("quick-t3")
    )
    assert not any(" models-ledger " in r or "decide *" in r for r in rules["allow"])
    # a quoted or reordered `eval` must not slip past: no rule allows it either
    assert "Bash(superclaude review decide eval *)" in rules["deny"]
    request = seen["request"]
    ids = json.loads((root / "frozen/decide/tiers.json").read_text())["classes"]
    written = json.dumps(request) + (root / "arms.json").read_text()
    assert not any(model in written for model in ids)
    assert all(s.startswith(str(scratch)) for s in request["sources"])
    assert request["origin"]["session"] == "synthetic-s1-x-r1"
    session = Session.started[-1]
    assert "--no-session-persistence" not in session["command"]
    assert session["reviewer_profile"] is True
    assert Path(request["preflight_ref"]).parent == scratch
    saved = root / "preflight/x/run-1/preflight-record.json"
    record = json.loads(saved.read_text())
    assert record["session_group"] == "synthetic-s1-x-r1"


def test_a_failed_smoke_call_makes_the_cell_invalid_and_starts_no_session(world):
    root = build(world[0], [arm("x", "direct-t3")])
    picker = decide_arm.pf.picker_of(
        PACKAGE / "agents" / f"{decide_arm.rs.DIRECT_SEATS['direct-t3']}.md"
    )
    Session.served = {picker: "another-model"}
    assert run(root) == 1  # the arm is stopped INVALID
    assert states(root) == {"seat-1": "complete-invalid"}
    assert not Session.listings


def test_a_seat_not_proven_served_makes_its_cell_invalid(world):
    root = build(world[0], [arm("x", "quick-t3")])
    Session.status = "unknown"
    assert run(root) == 1  # the arm is stopped INVALID
    assert states(root) == {"seat-1": "complete-invalid"}
    record = json.loads((root / "runs/x/c01/run-1/eval/complete.json").read_text())
    assert record["valid"] is False and "not proven served" in record["reason"]
    # an unknown served model is an infrastructure fault: two retries
    assert world[1].sleeps == [60, 300] and len(Session.listings) == 3


def test_a_session_that_ran_another_panel_makes_its_cell_invalid(world):
    root = build(world[0], [arm("x", "quick-t3")])
    Session.drift = True
    assert run(root) == 1
    assert states(root) == {"seat-1": "complete-invalid"}
    record = json.loads((root / "runs/x/c01/run-1/eval/complete.json").read_text())
    assert "differs from the frozen resolution" in record["reason"]
    assert len(Session.listings) == 1  # not an infrastructure fault: no retry


def test_a_standard_arm_gets_its_preflight_record_with_the_constant_agents(world):
    root = build(world[0], [arm("x", "standard")])
    run(root)  # the fake session writes one seat only, so the cell itself is invalid
    saved = root / "preflight/x/run-1/preflight-record.json"
    record = json.loads(saved.read_text())
    agents = {c["agent"] for c in record["calls"]}
    assert agents & set(decide_arm.rs.CONSTANT_AGENTS) and Session.listings


def test_a_generated_seat_file_names_its_own_model(world, tmp_path):
    root = build(world[0], [arm("x", "deep-opus")])
    reviewers = json.loads((root / "resolved" / "x.json").read_text())["reviewers"]
    agents = tmp_path / "agents"
    agents.mkdir()
    for path in (PACKAGE / "agents").glob("decide-seat-*.md"):
        shutil.copy(path, agents / path.name)
    before = {p.name for p in agents.iterdir()}
    tiers_file = root / freeze.FROZEN / "decide" / "tiers.json"
    decide_arm._generate_seats(agents, reviewers, tiers_file)
    tiers = json.loads(tiers_file.read_text())
    (made,) = {p.name for p in agents.iterdir()} - before
    (model,) = [
        r["model"]
        for r in reviewers
        if f"{decide_arm.rs.seat_agent(r['model'])}.md" == made
    ]
    head = (agents / made).read_text().split("---")[1]
    assert f"served by {tiers['names'][model]}." in head
    (tier,) = [r["tier"] for r in reviewers if r["model"] == model]
    assert f"model: {tiers['aliases'][tier]['alias']}" in head


def test_a_finished_cell_is_not_run_again(world):
    root = build(world[0], [arm("x", "quick-t3")])
    assert run(root) == 0 and run(root) == 0
    assert len(Session.listings) == 1


# ---- the session's `superclaude` ----

MARKER = "KEYMARKER-9d2e61"


def test_the_sessions_superclaude_runs_the_pipeline_and_copies_no_key(world):
    root = build(world[0], [arm("x", "direct-t3")])
    home = Path(world[2].environ["HOME"])
    keys = [root / "planted.key.json", home / "planted.json"]
    for key in keys:
        key.write_text(json.dumps({"owner_words": MARKER}))
    allowed: dict[str, subprocess.CompletedProcess[str]] = {}
    refused: dict[str, subprocess.CompletedProcess[str]] = {}
    left: list[str] = []

    def probe(env: dict[str, str], cwd: Path, path: Path) -> None:
        request = json.loads(path.read_text())
        out = Path(request["output_dir"])
        launcher = shutil.which("superclaude", path=env["PATH"])
        assert launcher == str(out.parent / "bin" / "superclaude")

        def cli(*args: str) -> subprocess.CompletedProcess[str]:
            return subprocess.run(
                [launcher, "review", "decide", *args],
                cwd=cwd,
                env={**os.environ, **env},
                capture_output=True,
                text=True,
                timeout=120,
            )

        def reserve(folder: Path) -> subprocess.CompletedProcess[str]:
            names = (
                "run-id config depth stage role input-digest requested-model picker-id"
            )
            options = [part for n in names.split() for part in (f"--{n}", "quick")]
            options[options.index("--config") + 1] = "direct-t3"
            options[options.index("--stage") + 1] = "quick"
            return cli(
                "models-ledger", "reserve", "--dir", str(folder), *options,
                "--call-cap", "99",
            )  # fmt: skip

        ref = ["--request", str(path)]
        allowed["intake"] = cli("intake", *ref, "--expect-version", "1")
        group = request["origin"]["session"]
        allowed["preflight"] = cli("preflight", *ref, "--session-group", group)
        allowed["prepare"] = cli("quick-run", "--prepare", *ref)
        allowed["finish"] = cli("quick-run", "--finish", str(out / "replies"), *ref)
        allowed["reserve"] = reserve(out)
        attempt = json.loads(allowed["reserve"].stdout.splitlines()[-1])["attempt_id"]
        near = os.path.relpath(keys[0], cwd)
        for target in [*map(str, keys), near]:
            refused[target] = cli(
                "models-ledger", "finish", "--dir", str(out), "--attempt-id", attempt,
                "--outcome", "ok", "--output", target,
            )  # fmt: skip
        refused["elsewhere"] = reserve(out.parent / "elsewhere")
        assert not (out.parent / "elsewhere").exists()
        left.extend(
            str(p)
            for p in out.parent.rglob("*")
            if p.is_file() and MARKER in p.read_text(errors="replace")
        )

    Session.probe = probe
    run(root)
    for name, got in allowed.items():
        assert "outside this session" not in got.stderr, (name, got.stderr)
        codes = (0, 3, 20, 21) if name == "finish" else (0,)
        assert got.returncode in codes, (name, got.returncode, got.stderr[-600:])
    assert len(refused) == 4
    for name, got in refused.items():
        assert got.returncode != 0, name
        assert "outside this session" in got.stderr, (name, got.stderr[-600:])
        assert MARKER not in got.stdout + got.stderr
    assert not left


def test_the_launcher_loads_when_its_code_sits_under_the_real_home(tmp_path):
    home = str(Path(sys.prefix).parent)
    decide_arm._write_cli(tmp_path, tmp_path / "proxy.log", [], home)
    got = subprocess.run(
        [str(tmp_path / "bin" / "superclaude"), "review", "decide", "--help"],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert got.returncode == 0, got.stderr[-600:]


@pytest.mark.parametrize("config,code", [("v0", 0), ("quick-t3", 0), ("standard", 2)])
def test_the_launcher_runs_quick_and_refuses_the_full_pipeline(tmp_path, config, code):
    """An arm measures the quick paths; the full pipeline stays switched off there too."""
    decide_arm._write_cli(tmp_path, tmp_path / "proxy.log", [], str(tmp_path / "home"))
    request = {
        "schema": "decide-request/1",
        "run_id": "r",
        "output_dir": str(tmp_path / "run"),
        "repo": "IronbellyOrg/IronClaude",
        "config": config,
        "decisions": [],
    }
    (tmp_path / "request.json").write_text(json.dumps(request), encoding="utf-8")
    ref = ["intake", "--request", str(tmp_path / "request.json")]
    got = subprocess.run(
        [str(tmp_path / "bin" / "superclaude"), "review", "decide", *ref],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert got.returncode == code, got.stderr[-600:]


def test_a_refused_smoke_call_does_not_crash_the_next_case(world):
    root = build(world[0], [arm("x", "direct-t3")], n_cases=2)
    picker = decide_arm.pf.picker_of(
        PACKAGE / "agents" / f"{decide_arm.rs.DIRECT_SEATS['direct-t3']}.md"
    )
    Session.served = {picker: "another-model"}
    assert run(root) == 1
    for cid in ("c01", "c02"):
        record = json.loads(
            (root / f"runs/x/{cid}/run-1/eval/complete.json").read_text()
        )
        assert record["valid"] is False and "preflight refused" in record["reason"]
    assert len(list((root / "preflight/x/run-1").glob("try-*/smoke-1/proxy.log"))) == 2
    assert not Session.listings


def test_a_log_left_by_a_stopped_run_does_not_block_the_next_one(world):
    root = build(world[0], [arm("x", "direct-t3")])
    left = root / "preflight/x/run-1/try-1/smoke-1/proxy.log"
    left.parent.mkdir(parents=True)
    left.write_text("")
    assert run(root) == 0
