"""`review decide quick-run`: the quick and direct path with canned seat replies (Task 8).

No model is called: the test writes the replies the Agent tool would have produced, and for the
cost fields a canned agent transcript and proxy log. Invented text only.
"""

from __future__ import annotations

import json
import shutil
from datetime import datetime, timedelta
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import models, quick
from superclaude.cli.review.decide.pipeline import preflight as pf
from superclaude.cli.review.decide.pipeline import resolve as rs

ROOT = Path(__file__).resolve().parents[3]
AGENTS = ROOT / "src/superclaude/agents"
REFS = ROOT / "src/superclaude/skills/sc-decide-protocol/refs"
TIME = "%Y-%m-%dT%H:%M:%SZ"


@pytest.fixture(autouse=True)
def every_depth(monkeypatch):
    """The deeper paths are switched off as shipped (test_switched_off.py); test them here."""
    monkeypatch.setattr(contract, "NOT_READY", ())


@pytest.fixture
def repo(tmp_path, monkeypatch) -> Path:
    """A fake checkout holding the seat files, with an empty home and no real log."""
    repo, home = tmp_path / "repo", tmp_path / "home"
    (repo / ".claude" / "agents").mkdir(parents=True)
    home.mkdir()
    for seat in AGENTS.glob("decide-seat-*.md"):
        shutil.copy(seat, repo / ".claude" / "agents" / seat.name)
    monkeypatch.chdir(repo)
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(home / ".claude"))
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(tmp_path / "proxy.log"))
    monkeypatch.delenv("CLAUDE_CODE_SUBAGENT_MODEL", raising=False)
    return repo


def decision(n: int) -> dict:
    return {
        "id": f"d{n}",
        "title": f"Synthetic choice {n}",
        "question": f"Which colour should synthetic shed {n} be?",
        "options": [{"id": "o1", "text": "Red"}, {"id": "o2", "text": "Blue"}],
        "source_refs": [],
    }


def make_request(repo: Path, count: int = 1, **over) -> Path:
    request = {
        "schema": "decide-request/1",
        "run_id": "20261223T100000Z-synthetic",
        "output_dir": str(repo / ".dev" / "decide" / "run"),
        "repo": "IronbellyOrg/IronClaude",
        "config": "quick-t3",
        "decisions": [decision(n) for n in range(1, count + 1)],
    }
    request.update(over)
    path = repo.parent / "request.json"
    path.write_text(json.dumps(request))
    return path


def out_of(path: Path) -> Path:
    return Path(json.loads(path.read_text())["output_dir"])


def cli(*args: str):
    return CliRunner().invoke(main, ["review", "decide", *args])


def intake(path: Path) -> None:
    out = cli("intake", "--request", str(path))
    assert out.exit_code == 0, out.output


def prepare(path: Path) -> list[dict]:
    out = cli("quick-run", "--prepare", "--request", str(path))
    assert out.exit_code == 0, out.output
    return json.loads(out.stdout.splitlines()[-1])["calls"]


def finish(path: Path, reconciled: bool = False):
    out = out_of(path)
    args = ["quick-run", "--finish", str(out / "seat-outputs")]
    if reconciled:
        args += ["--reconciled", str(out / "reconciled")]
    return cli(*args, "--request", str(path))


def reply(decision_id: str, pick: str = "o1") -> str:
    row = {
        "id": decision_id,
        "pick_option_id": pick,
        "pick_text": f"Option {pick}.",
        "confidence_level": "high",
        "rationale": "Invented reason.",
    }
    return json.dumps({"decisions": [row]})


def decision_of(call: dict) -> str:
    brief = Path(call["brief_path"]).read_text()
    return json.loads(brief.split("\nREQUEST:\n")[1])["decisions"][0]["id"]


def answer(calls: list[dict], picks: dict[str, str] | None = None) -> None:
    """Write one reply per call; `picks` maps a seat agent to the option it picks."""
    for call in calls:
        pick = (picks or {}).get(call["agent"], "o1")
        Path(call["output_path"]).write_text(reply(decision_of(call), pick))


def read(path: Path, name: str):
    return json.loads((out_of(path) / name).read_text())


def lines(path: Path, name: str) -> list[dict]:
    return [json.loads(x) for x in (out_of(path) / name).read_text().splitlines()]


def panel_model(path: Path, slot: str = "quick") -> str:
    """The model the tier file gives a slot of the request's panel today."""
    request = json.loads(path.read_text())
    resolution, _ = rs.resolve_panel(request["config"], run_id=request["run_id"])
    return {r["slot_id"]: r["model"] for r in resolution["reviewers"]}[slot]


def panel_seat(path: Path, slot: str = "quick") -> str:
    return rs.seat_agent(panel_model(path, slot))


# ---- the calls --prepare builds and reserves (AC1) ----


def test_one_call_per_decision_on_one_seat_and_each_brief_holds_one_decision(repo):
    path = make_request(repo, 5)
    calls = prepare(path)
    assert len(calls) == 5 and len(lines(path, "reservations.jsonl")) == 5
    assert {c["agent"] for c in calls} == {panel_seat(path)}
    assert [decision_of(c) for c in calls] == ["d1", "d2", "d3", "d4", "d5"]
    prompt = (REFS / "v0-prompt.md").read_text().rstrip("\n")
    for call in calls:
        brief = Path(call["brief_path"]).read_text()
        assert prompt in brief and (REFS / "roles" / "decider.md").read_text() in brief
        sent = json.loads(brief.split("\nREQUEST:\n")[1])
        assert len(sent["decisions"]) == 1 and "output_dir" not in sent


@pytest.mark.parametrize("config,seats", [("quick-duo", 2), ("quick-trio", 3)])
def test_a_panel_makes_one_call_per_seat_and_one_reconciliation_at_most(
    repo, config, seats
):
    path = make_request(repo, 3, config=config)
    calls = prepare(path)
    assert len(calls) == 3 * seats and len({c["agent"] for c in calls}) == seats
    answer(calls, {calls[1]["agent"]: "o2"})
    assert finish(path).exit_code == 3
    assert len(read(path, "reconcile-needed.json")["decisions"]) == 3
    assert len(lines(path, "reservations.jsonl")) == 3 * seats + 3


def test_the_call_cap_blocks_the_rest_and_ends_partial(repo):
    path = make_request(repo, 2, call_cap=1)
    calls = prepare(path)
    assert len(calls) == 1
    answer(calls)
    assert finish(path).exit_code == 20
    result = read(path, "result.json")
    assert result["blocked_ids"] == ["d2"] and "cap reached" in result["reason"]
    assert result["decisions"][1]["pick_option_id"] is None


# ---- grading, the result and the pack (AC2, AC3, AC6) ----


def test_a_ready_run_writes_the_rows_the_result_and_the_pack(repo):
    path = make_request(repo, 2)
    intake(path)
    calls = prepare(path)
    answer(calls)
    done = finish(path)
    assert done.exit_code == 0, done.output
    result = read(path, "result.json")
    assert (result["state"], result["exit_code"]) == ("READY", 0)
    assert result["verified"] is False and result["checks_run"] == []
    assert result["calls"]["used"] == 2 and result["invalid_calls"]
    assert [r["pick_option_id"] for r in result["decisions"]] == ["o1", "o1"]
    pack = Path(result["pack_path"]).read_text()
    assert pack.startswith("# quick: unverified recommendation, no evidence checks run")
    assert result["panel"]["seats"][0]["seat_agent"] == panel_seat(path)
    assert result["panel"]["flags"] == {
        "env": "gateway",
        "strict_distinct": True,
        "kind": "first",
        "hard_exclude_class": [],
    }
    assert Path(result["panel_resolution_path"]).is_file()
    rows = lines(path, "models.jsonl")
    assert [r["outcome"] for r in rows] == ["ok", "ok"]
    assert all({"tokens_in", "tokens_out", "wall_s"} <= set(r) for r in rows)


def test_an_unknown_option_id_is_a_failed_row_with_no_invented_pick(repo):
    path = make_request(repo)
    calls = prepare(path)
    Path(calls[0]["output_path"]).write_text(reply("d1", "o9"))
    assert finish(path).exit_code == 20
    row = read(path, "result.json")["decisions"][0]
    assert (
        row["status"] == "failed" and "option id not in the request" in row["rationale"]
    )
    assert row["pick_option_id"] is None and row["pick_text"] == ""


def test_a_decision_without_options_keeps_its_pick_in_the_pack(repo):
    open_question = {**decision(1), "options": []}
    path = make_request(repo, decisions=[open_question])
    calls = prepare(path)
    row = {
        "id": "d1",
        "pick_option_id": None,
        "pick_text": "Paint it green.",
        "rationale": "Invented reason.",
    }
    Path(calls[0]["output_path"]).write_text(json.dumps({"decisions": [row]}))
    assert finish(path).exit_code == 0
    pack = (out_of(path) / "pack.md").read_text()
    assert "- Pick: Paint it green." in pack and "no pick" not in pack


def test_an_extra_row_in_a_reply_ends_partial_like_finalize(repo):
    path = make_request(repo, 2)
    calls = prepare(path)
    answer(calls)
    both = json.loads(reply("d1"))
    both["decisions"] += json.loads(reply("d2", "o2"))["decisions"]
    Path(calls[0]["output_path"]).write_text(json.dumps(both))
    assert finish(path).exit_code == 20
    result = read(path, "result.json")
    assert "extra decision id: d2 (in the reply for d1)" in result["reason"]
    assert [r["pick_option_id"] for r in result["decisions"]] == ["o1", "o1"]


@pytest.mark.parametrize("count", [1, 2])
def test_a_reply_that_is_not_json_is_named_as_such(repo, count):
    path = make_request(repo, count)
    calls = prepare(path)
    answer(calls)
    Path(calls[0]["output_path"]).write_text("not json")
    assert finish(path).exit_code == 20
    result = read(path, "result.json")
    assert result["decisions"][0]["rationale"] == contract.BAD_REPLY
    assert f"d1: {contract.BAD_REPLY}" in result["reason"]
    assert contract.BAD_REPLY in (out_of(path) / "pack.md").read_text()


@pytest.mark.parametrize("key", ["answer", "owner_answer", "human_answer"])
def test_a_request_that_carries_an_answer_is_refused(repo, key):
    path = make_request(repo, **{key: "Red"})
    assert cli("intake", "--request", str(path)).exit_code == 2
    assert cli("quick-run", "--prepare", "--request", str(path)).exit_code == 2
    assert not (out_of(path) / "reservations.jsonl").exists()


# ---- nothing outside output_dir (AC4) ----


def tree(folder: Path) -> set[str]:
    return {str(p.relative_to(folder)) for p in folder.rglob("*")}


@pytest.mark.parametrize("count,pick,code", [(1, "o1", 0), (1, "o9", 20), (0, "", 21)])
def test_a_run_writes_nothing_outside_its_output_dir(repo, count, pick, code):
    path = make_request(repo, count)
    before = tree(repo)
    intake(path)
    calls = prepare(path)
    for call in calls:
        Path(call["output_path"]).write_text(reply("d1", pick))
    done = finish(path)
    assert done.exit_code == code, done.output
    new = tree(repo) - before
    assert new and all(
        p in (".dev", ".dev/decide", ".dev/decide/run")
        or p.startswith(".dev/decide/run/")
        for p in new
    )
    if not count:
        result = read(path, "result.json")
        assert result["state"] == "EMPTY" and result["pack_path"] is None
        assert Path(result["models_path"]).read_text() == ""


def test_the_decider_brief_names_three_tools_and_claims_no_authority():
    text = (REFS / "roles" / "decider.md").read_text()
    assert "`Read`, `Grep` and `Glob`" in text
    assert "owner" not in text.lower()


# ---- the direct route (AC5) ----


def test_a_direct_run_resolves_nothing_and_calls_its_seat_file(repo):
    seat = rs.DIRECT_SEATS["direct-t3"]
    for config in ("quick-t3", "direct-t3"):
        path = make_request(repo, config=config, output_dir=str(repo / config))
        out = cli("preflight", "--request", str(path))
        assert out.exit_code == 0, out.output
        (call,) = json.loads(out.stdout.splitlines()[-1])["smoke"]
        agent = seat if config == "direct-t3" else panel_seat(path)
        assert call["agent"] == agent
        assert rs.seat_agent(call["requested_model"]) == agent
        # the call a panel run makes for this seat, which passes the model by name
        assert [call] == pf.smoke_plan(
            [(agent, call["requested_model"])], pf.default_agent_dirs()
        )
    path = make_request(repo, config="direct-t3", output_dir=str(repo / "d"))
    intake(path)
    calls = prepare(path)
    assert [c["agent"] for c in calls] == [seat]
    brief = Path(calls[0]["brief_path"]).read_text()
    assert (REFS / "roles" / "decider.md").read_text() in brief
    assert seat in brief.splitlines()[0]
    answer(calls)
    assert finish(path).exit_code == 0
    assert not (out_of(path) / "panel-resolution.json").exists()
    result = read(path, "result.json")
    assert result["panel_resolution_path"] is None and "panel" not in result
    assert result["timings"]["panel_s"] >= 0


# ---- the two sub-steps and reconciliation (AC6, AC7) ----


def test_disagreeing_picks_ask_for_one_reconciliation_then_finish(repo):
    path = make_request(repo, config="quick-duo")
    calls = prepare(path)
    answer(calls, {panel_seat(path, "peer1"): "o2"})
    first = finish(path)
    assert first.exit_code == 3, first.output
    assert not (out_of(path) / "result.json").exists()
    (entry,) = read(path, "reconcile-needed.json")["decisions"]
    assert entry["id"] == "d1" and entry["agent"] == panel_seat(path)
    assert (
        "Never count" in entry["brief"] and '"pick_option_id": "o2"' in entry["brief"]
    )
    assert "decide-seat" not in entry["brief"] and "peer1" not in entry["brief"]
    assert finish(path).exit_code == 3  # asked once, reserved once
    assert len(lines(path, "reservations.jsonl")) == 3
    folder = out_of(path) / "reconciled"
    folder.mkdir()
    (folder / "1.json").write_text(reply("d1", "o2"))
    second = finish(path, reconciled=True)
    assert second.exit_code == 0, second.output
    result = read(path, "result.json")
    assert result["decisions"][0]["pick_option_id"] == "o2"
    assert result["calls"]["used"] == 3
    assert result["calls"]["by_stage"] == {"quick": 2, "reconcile": 1}
    assert [r["stage"] for r in lines(path, "models.jsonl")] == [
        "quick",
        "quick",
        "reconcile",
    ]


def test_agreeing_picks_need_no_second_run(repo):
    path = make_request(repo, config="quick-duo")
    calls = prepare(path)
    answer(calls)
    assert finish(path).exit_code == 0
    assert not (out_of(path) / "reconcile-needed.json").exists()
    assert len(lines(path, "models.jsonl")) == 2


# ---- panel seconds (AC8, AC9) ----


@pytest.mark.parametrize("config", ["quick-t3", "direct-t3"])
def test_panel_seconds_run_from_intake_to_the_first_reserved_call(
    repo, config, monkeypatch
):
    path = make_request(repo, config=config)
    intake(path)
    clock_file = out_of(path) / "run-clock.json"
    begun = datetime.strptime(json.loads(clock_file.read_text())["intake_start"], TIME)
    later = (begun + timedelta(seconds=90)).strftime(TIME)
    monkeypatch.setattr(quick, "_now", lambda: later)
    calls = prepare(path)
    assert json.loads(clock_file.read_text())["first_call_reserved"] == later
    answer(calls)
    assert finish(path).exit_code == 0
    assert read(path, "result.json")["timings"] == {"panel_s": 90}


def test_without_a_run_clock_panel_seconds_are_null_never_zero(repo):
    path = make_request(repo)
    calls = prepare(path)
    answer(calls)
    assert finish(path).exit_code == 0
    assert read(path, "result.json")["timings"] == {
        "panel_s": None,
        "panel_s_reason": "no run clock",
    }
    assert not (out_of(path) / contract.RUN_CLOCK).exists()


# ---- what each call cost ----


def test_a_rows_tokens_time_and_served_model_come_from_the_transcript_and_log(
    repo, tmp_path
):
    path = make_request(repo)
    calls = prepare(path)
    answer(calls)
    folder = tmp_path / "home/.claude/projects/p/s/subagents"
    folder.mkdir(parents=True)
    usage = {
        "input_tokens": 10,
        "cache_read_input_tokens": 20,
        "cache_creation_input_tokens": 30,
        "output_tokens": 40,
    }
    said = {
        "type": "assistant",
        "timestamp": "2026-12-23T10:00:07.500Z",
        "message": {"id": "m1", "usage": usage},
    }
    asked = {
        "type": "user",
        "timestamp": "2026-12-23T10:00:00.000Z",
        "message": {"content": "rule\n" + Path(calls[0]["brief_path"]).read_text()},
    }
    (folder / "agent-1.jsonl").write_text(
        "".join(json.dumps(x) + "\n" for x in (asked, said, said))
    )
    sent, got = (  # the proxy log is stamped in local time
        datetime.fromisoformat(f"2026-12-23T10:00:{s}+00:00")
        .astimezone()
        .strftime("%Y-%m-%dT%H:%M:%S")
        for s in ("01", "07")
    )
    model = panel_model(path)
    picker = pf.picker_of(AGENTS / f"{panel_seat(path)}.md")
    (tmp_path / "proxy.log").write_text(
        f"{sent} REQUEST alias={picker} -> real={model}\n"
        f"{got} AGENT asked={picker} agent=1 served={model}\n"
        f"{got} RESPONSE backend served model={model}\n"
    )
    assert finish(path).exit_code == 0
    (row,) = lines(path, "models.jsonl")
    assert " AGENT asked=" in Path(row["log_slice"]).read_text()
    assert (row["tokens_in"], row["tokens_cache_read"]) == (10, 20)
    assert (row["tokens_cache_write"], row["tokens_out"]) == (30, 40)
    assert row["wall_s"] == 7.5
    assert row["call_evidence"] == {
        "served_model": model,
        "proof": "gateway",
        "status": "served",
    }
    assert read(path, "result.json")["invalid_calls"] == []


def agent_line(agent: str, model: str) -> str:
    return f"2026-12-23T10:00:05 AGENT asked=claude-gw-x agent={agent} served={model}\n"


def test_two_seats_with_mixed_lines_are_each_served_by_their_own(repo, tmp_path):
    path = make_request(repo, config="quick-duo")
    calls = prepare(path)
    answer(calls)
    folder = tmp_path / "home/.claude/projects/p/s/subagents"
    folder.mkdir(parents=True)
    mixed = []
    for agent, slot in (("a1", "quick"), ("b2", "peer1")):
        (call,) = [c for c in calls if c["agent"] == panel_seat(path, slot)]
        asked = {"message": {"content": Path(call["brief_path"]).read_text()}}
        (folder / f"agent-{agent}.jsonl").write_text(json.dumps(asked) + "\n")
        mixed.append(agent_line(agent, panel_model(path, slot)))
    (tmp_path / "proxy.log").write_text("".join(mixed * 2))
    assert finish(path).exit_code == 0
    rows = lines(path, "models.jsonl")
    assert [r["call_evidence"]["status"] for r in rows] == ["served", "served"]
    assert read(path, "result.json")["invalid_calls"] == []


def test_without_a_transcript_the_log_alone_decides_and_no_cost_is_claimed(
    repo, tmp_path, monkeypatch
):
    # the default log place, and a rotated copy that holds two of the three lines
    monkeypatch.delenv("GW_PROXY_LOGFILE")
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    folder = tmp_path / "cache" / "ccsession"
    folder.mkdir(parents=True)
    (folder / "proxy.log.1").write_text(agent_line("a1", "glm-5.4") * 2)
    (folder / "proxy.log").write_text(
        agent_line("a1", "glm-5.4") + agent_line("a10", "kimi-k3")
    )
    got = quick.measure_agent("a1", "claude-gw-glm-5.4", "glm-5.4")
    assert got["call_evidence"]["status"] == "served"
    assert got["log_slice"] == agent_line("a1", "glm-5.4") * 3
    assert "tokens" not in got and "wall_s" not in got
    with pytest.raises(models.LedgerError):
        quick.measure_agent("*", "claude-gw-glm-5.4", "glm-5.4")


# ---- links are refused ----


def test_a_linked_stored_reply_is_refused_on_the_second_finish(repo, tmp_path):
    path = make_request(repo, config="quick-duo")
    calls = prepare(path)
    answer(calls, {panel_seat(path, "peer1"): "o2"})
    assert finish(path).exit_code == 3
    first = lines(path, "reservations.jsonl")[0]["attempt_id"]
    stored = out_of(path) / "outputs" / f"{first}.json"
    outside = tmp_path / "outside.json"
    outside.write_text(reply("d1"))
    stored.unlink()
    stored.symlink_to(outside)
    folder = out_of(path) / "reconciled"
    folder.mkdir()
    (folder / "1.json").write_text(reply("d1"))
    assert finish(path, reconciled=True).exit_code == 2
    assert not (out_of(path) / "result.json").exists()


def test_a_linked_reply_folder_or_reply_file_is_refused(repo, tmp_path):
    path = make_request(repo)
    calls = prepare(path)
    outside = tmp_path / "outside.json"
    outside.write_text(reply("d1"))
    Path(calls[0]["output_path"]).symlink_to(outside)
    assert finish(path).exit_code == 2
    Path(calls[0]["output_path"]).unlink()
    folder = out_of(path) / "seat-outputs"
    folder.rmdir()
    folder.symlink_to(tmp_path)
    assert finish(path).exit_code == 2
    assert not (out_of(path) / "result.json").exists()


def test_the_transcripts_and_the_log_are_read_once_for_two_calls(repo, monkeypatch):
    path = make_request(repo, 2)
    intake(path)
    answer(prepare(path))
    reads = {"heads": 0, "log": 0}
    for key, name in (("heads", "_transcript_heads"), ("log", "_log_lines")):
        real = getattr(quick, name)

        def counted(key=key, real=real):
            reads[key] += 1
            return real()

        monkeypatch.setattr(quick, name, counted)
    finish(path)
    assert reads == {"heads": 1, "log": 1}


def test_a_wrongly_shaped_saved_file_exits_1_with_one_line(repo, capsys):
    path = make_request(repo)
    intake(path)
    answer(prepare(path))
    calls = out_of(path) / quick.CALLS
    state = json.loads(calls.read_text())
    del state["seats"]
    calls.write_text(json.dumps(state))
    capsys.readouterr()
    with pytest.raises(SystemExit) as done:
        quick.quick_run_main(
            ["--request", str(path), "--finish", str(out_of(path) / quick.SEATS)]
        )
    said = capsys.readouterr().err.strip()
    assert done.value.code == 1 and "KeyError" in said and "\n" not in said
