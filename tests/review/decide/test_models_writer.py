"""The `decide-models/1` call ledger: reservation, rows, resume and attribution (Task 5).

Invented text and canned proxy-log slices only; no process is started.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import telemetry
from superclaude.cli.review.decide.pipeline import models as ledger

MODELS_SOURCE = Path(ledger.__file__)
GLM = dict(requested_model="glm-5.4", picker_id="claude-gw-glm-5.4")
SOL = dict(requested_model="gpt-6.1-sol", picker_id="claude-gw-gpt-6.1-sol")


def base(**over):
    args = dict(
        run_id="20261223T100000Z-synthetic",
        config="standard",
        depth="standard",
        stage="debate",
        panel_role="judge",
        card_ids=["d1"],
        input_digest="sha256:aaa",
        call_cap=5,
        agent="decide-seat-glm-5-4",
        **GLM,
    )
    args.update(over)
    return args


def log(*lines: str) -> str:
    return "\n".join(lines) + "\n"


REQ = "2026-12-23T10:00:01 REQUEST alias=claude-gw-glm-5.4 -> real=glm-5.4"
RESP = "2026-12-23T10:00:03 RESPONSE backend served model=glm-5.4"


class FakeDispatcher:
    """Stands in for the real call: reserve, dispatch (never repeated by the ledger), finish."""

    def __init__(self, run_dir, crash_after_dispatch=False):
        self.run_dir = run_dir
        self.crash = crash_after_dispatch
        self.dispatched = []

    def call(self, **over):
        record = ledger.reserve(self.run_dir, **base(**over))
        self.dispatched.append(record["attempt_id"])
        if self.crash:
            raise RuntimeError("the run died after dispatch")
        return ledger.finish(
            self.run_dir,
            record["attempt_id"],
            outcome="ok",
            tokens={
                "tokens_in": 10,
                "tokens_cache_read": 20,
                "tokens_cache_write": 30,
                "tokens_out": 40,
            },
            wall_s=2.5,
            call_evidence=ledger.read_served(
                log(REQ, RESP),
                **{"picker_id": GLM["picker_id"], "requested_model": "glm-5.4"},
            ),
            log_slice=log(REQ, RESP),
            output=b'{"decisions": []}',
        )


# ---- the row ----


def test_a_finished_call_is_one_row_in_the_telemetry_names(tmp_path):
    row = FakeDispatcher(tmp_path).call()
    assert ledger.rows(tmp_path) == [row]
    assert row["schema"] == "decide-models/1" == ledger.SCHEMA
    assert "role" not in row and row["panel_role"] == "judge"
    assert row["call_evidence"] == {
        "served_model": "glm-5.4",
        "proof": "gateway",
        "status": "served",
    }
    assert row["call_evidence"]["proof"] in telemetry.EVIDENCE_PROOFS
    assert row["call_evidence"]["status"] in telemetry.EVIDENCE_STATUSES
    assert [row[k] for k in telemetry.TOKEN_COUNTERS] == [10, 20, 30, 40]
    assert row["wall_s"] == 2.5 and row["outcome"] == "ok"
    assert row["launched"] == {
        "agent": "decide-seat-glm-5-4",
        "picker_id": "claude-gw-glm-5.4",
    }
    assert row["effort"] == "high" and row["input_digest"] == "sha256:aaa"
    assert Path(row["output"]).read_bytes() == b'{"decisions": []}'
    assert Path(row["log_slice"]).read_text() == log(REQ, RESP)


def test_the_row_keeps_the_workspace_slot_values(tmp_path):
    env = {
        "T3Model01": "glm-5.3",
        "T2bModel04": "muse-wonder-1.0",
        "HOME": "/x",
        "T9": "no",
    }
    record = ledger.reserve(tmp_path, environ=env, **base())
    assert record["workspace"] == {
        "T2bModel04": "muse-wonder-1.0",
        "T3Model01": "glm-5.3",
    }


SERVED = {"served_model": "glm-5.4", "proof": "gateway", "status": "served"}


def test_usd_is_null_with_a_reason_when_no_price_is_known(tmp_path):
    row = FakeDispatcher(tmp_path).call()
    assert row["usd"] is None and "no price" in row["usd_reason"]
    record = ledger.reserve(tmp_path, **base(stage="classify"))
    prices = {"glm-5.4": {k: 1.0 for k in telemetry.TOKEN_COUNTERS}}
    priced = ledger.finish(
        tmp_path, record["attempt_id"], outcome="ok",
        tokens={k: 1_000_000 for k in telemetry.TOKEN_COUNTERS}, prices=prices,
        call_evidence=SERVED,
    )  # fmt: skip
    assert priced["usd"] == 4.0 and priced["usd_reason"] is None
    record = ledger.reserve(tmp_path, **base(stage="repair"))
    partial = ledger.finish(
        tmp_path,
        record["attempt_id"],
        outcome="ok",
        tokens={"tokens_in": 5},
        prices=prices,
        call_evidence=SERVED,
    )
    assert partial["usd"] is None and "token count missing" in partial["usd_reason"]


def test_a_bad_token_count_or_enum_is_refused(tmp_path):
    record = ledger.reserve(tmp_path, **base())
    for bad in (
        dict(tokens={"tokens_in": -1}),
        dict(tokens={"tokens_out": True}),
        dict(wall_s=-1),
        dict(outcome="maybe"),
        dict(call_evidence={"proof": "guess"}),
        dict(call_evidence={"status": "fine"}),
    ):
        args = {"outcome": "ok", **bad}
        with pytest.raises(ledger.LedgerError):
            ledger.finish(tmp_path, record["attempt_id"], **args)
    assert ledger.rows(tmp_path) == []


def test_a_second_finish_of_one_attempt_is_refused(tmp_path):
    record = ledger.reserve(tmp_path, **base())
    ledger.finish(tmp_path, record["attempt_id"], outcome="ok")
    with pytest.raises(ledger.LedgerError) as exc:
        ledger.finish(tmp_path, record["attempt_id"], outcome="ok")
    assert exc.value.token == "already_finished"


# ---- reservation, the cap and smoke calls ----


def test_the_cap_counts_reserved_calls_and_never_smoke_calls(tmp_path):
    for i in range(10):  # ten smoke calls never touch a cap of 2
        ledger.reserve(tmp_path, **base(kind="smoke", call_cap=2, card_ids=[f"s{i}"]))
    ledger.reserve(tmp_path, **base(call_cap=2, card_ids=["a"]))
    ledger.reserve(tmp_path, **base(call_cap=2, card_ids=["b"]))
    with pytest.raises(ledger.CapReached):
        ledger.reserve(tmp_path, **base(call_cap=2, card_ids=["c"]))
    assert ledger.counts(tmp_path) == {"calls": 2, "preflight_calls": 10}


def test_a_reserved_call_counts_before_it_finishes(tmp_path):
    ledger.reserve(tmp_path, **base(call_cap=1))
    assert ledger.rows(tmp_path) == []  # nothing finished
    with pytest.raises(ledger.CapReached):
        ledger.reserve(tmp_path, **base(call_cap=1, card_ids=["other"]))


def test_attempt_ids_are_unique_per_attempt(tmp_path):
    ids = [
        ledger.reserve(tmp_path, **base(card_ids=[f"c{i}"]))["attempt_id"]
        for i in range(4)
    ]
    assert len(set(ids)) == 4


# ---- crash, resume and retry ----


def test_a_call_that_crashed_after_dispatch_is_unknown_and_not_repeated(tmp_path):
    crashed = FakeDispatcher(tmp_path, crash_after_dispatch=True)
    with pytest.raises(RuntimeError):
        crashed.call()
    assert ledger.rows(tmp_path) == []  # the run died before finish
    assert ledger.recover(tmp_path) == ["a0001"]
    (row,) = ledger.rows(tmp_path)
    assert row["outcome"] == "unknown" and row["call_evidence"]["status"] == "unknown"
    assert ledger.recover(tmp_path) == []  # idempotent
    # a resume asks for the same call again: refused, never silently repeated
    with pytest.raises(ledger.LedgerError) as exc:
        ledger.reserve(tmp_path, **base())
    assert exc.value.token == "not_repeated"
    assert (
        ledger.completed_output(
            tmp_path,
            stage="debate",
            panel_role="judge",
            card_ids=["d1"],
            input_digest="sha256:aaa",
        )
        is None
    )


def test_a_retry_is_a_new_attempt_that_names_the_old_one_and_counts_against_the_cap(
    tmp_path,
):
    ledger.reserve(tmp_path, **base(call_cap=2))
    ledger.recover(tmp_path)
    retry = ledger.reserve(tmp_path, **base(call_cap=2, retry_of="a0001"))
    assert retry["attempt_id"] == "a0002" and retry["retry_of"] == "a0001"
    assert ledger.counts(tmp_path)["calls"] == 2
    with pytest.raises(ledger.CapReached):
        ledger.reserve(tmp_path, **base(call_cap=2, card_ids=["x"]))


def test_a_retry_that_names_no_attempt_is_refused(tmp_path):
    with pytest.raises(ledger.LedgerError) as exc:
        ledger.reserve(tmp_path, **base(retry_of="a0099"))
    assert exc.value.token == "unknown_attempt"


def test_a_call_that_finished_ok_is_reused_not_called_again(tmp_path):
    FakeDispatcher(tmp_path).call()
    with pytest.raises(ledger.LedgerError) as exc:
        ledger.reserve(tmp_path, **base())
    assert exc.value.token == "already_completed"
    key = dict(
        stage="debate", panel_role="judge", card_ids=["d1"], input_digest="sha256:aaa"
    )
    path = ledger.completed_output(tmp_path, **key)
    assert path is not None and path.read_bytes() == b'{"decisions": []}'


def test_a_resume_reuses_only_outputs_whose_input_digest_matches(tmp_path):
    FakeDispatcher(tmp_path).call()
    same = dict(stage="debate", panel_role="judge", card_ids=["d1"])
    assert ledger.completed_output(tmp_path, input_digest="sha256:bbb", **same) is None
    assert (
        ledger.completed_output(tmp_path, input_digest="sha256:aaa", **same) is not None
    )
    # a changed input is a new call: it is allowed
    assert (
        ledger.reserve(tmp_path, **base(input_digest="sha256:bbb"))["attempt_id"]
        == "a0002"
    )


def test_a_truncated_output_is_not_reused(tmp_path):
    row = FakeDispatcher(tmp_path).call()
    Path(row["output"]).write_bytes(b'{"decisi')
    key = dict(
        stage="debate", panel_role="judge", card_ids=["d1"], input_digest="sha256:aaa"
    )
    assert ledger.completed_output(tmp_path, **key) is None


def test_outputs_are_published_whole_with_no_temporary_file_left(tmp_path):
    FakeDispatcher(tmp_path).call()
    names = [p.name for p in (tmp_path / "outputs").iterdir()]
    assert names == ["a0001.json"]


def test_a_symlinked_ledger_file_is_refused(tmp_path):
    target = tmp_path / "elsewhere.jsonl"
    target.write_text("")
    (tmp_path / "run").mkdir()
    (tmp_path / "run" / "reservations.jsonl").symlink_to(target)
    with pytest.raises(ledger.LedgerError) as exc:
        ledger.reserve(tmp_path / "run", **base())
    assert exc.value.token == "cannot_write"
    assert target.read_text() == ""


# ---- which model answered ----


def test_a_single_request_and_response_give_a_served_gateway_row():
    got = ledger.read_served(log(REQ, RESP), "claude-gw-glm-5.4", "glm-5.4")
    assert (got["served_model"], got["proof"], got["status"]) == (
        "glm-5.4",
        "gateway",
        "served",
    )


def test_a_served_model_that_differs_from_the_requested_one_is_substituted(tmp_path):
    other = "2026-12-23T10:00:03 RESPONSE backend served model=claude-haiku-5-5"
    got = ledger.read_served(log(REQ, other), "claude-gw-glm-5.4", "glm-5.4")
    assert got["status"] == "substituted" and got["served_model"] == "claude-haiku-5-5"
    record = ledger.reserve(tmp_path, **base())
    row = ledger.finish(tmp_path, record["attempt_id"], outcome="ok", call_evidence=got)
    assert row["call_evidence"]["status"] == "substituted"
    assert ledger.invalid_calls(ledger.rows(tmp_path)) == [record["attempt_id"]]


def test_two_concurrent_calls_to_one_picker_id_give_unknown_and_never_a_guess():
    two = log(
        REQ,
        "2026-12-23T10:00:01 REQUEST alias=claude-gw-glm-5.4 -> real=glm-5.4",
        "2026-12-23T10:00:03 RESPONSE backend served model=glm-5.4",
        "2026-12-23T10:00:04 RESPONSE backend served model=glm-5.4",
    )
    got = ledger.read_served(two, "claude-gw-glm-5.4", "glm-5.4")
    assert (
        got["status"] == "unknown"
        and got["served_model"] is None
        and got["proof"] == "none"
    )


def test_a_request_for_another_picker_id_in_the_slice_is_not_this_calls():
    other = (
        "2026-12-23T10:00:02 REQUEST alias=claude-gw-gpt-6.1-sol -> real=gpt-6.1-sol"
    )
    got = ledger.read_served(log(REQ, other, RESP), "claude-gw-glm-5.4", "glm-5.4")
    assert got["status"] == "served"


@pytest.mark.parametrize(
    "text",
    ["", log(RESP), log(REQ), log(REQ, RESP, RESP)],
    ids=["empty", "no-request", "no-response", "two-responses"],
)
def test_a_slice_that_cannot_attribute_the_call_is_unknown(text):
    assert (
        ledger.read_served(text, "claude-gw-glm-5.4", "glm-5.4")["status"] == "unknown"
    )


def test_a_tier_id_seat_gets_label_only_proof():
    resp = "2026-12-23T10:00:03 RESPONSE backend served model=claude-sonnet-5-5"
    got = ledger.read_served(log(resp), "claude-gw-tier1b", "claude-sonnet-5-5")
    assert (got["proof"], got["status"]) == ("label-only", "served")
    two = log(resp, resp)
    assert (
        ledger.read_served(two, "claude-gw-tier1b", "claude-sonnet-5-5")["status"]
        == "unknown"
    )


# ---- which model answered, by agent id ----


def said(agent: str, model: str) -> str:
    return f"2026-12-23T10:00:02 AGENT asked=claude-gw-glm-5.4 agent={agent} served={model}"


def by_agent(*lines: str, agent: str = "a1", requested: str = "glm-5.4"):
    got = ledger.served(log(*lines), agent, requested, "claude-gw-glm-5.4")
    return got["served_model"], got["proof"], got["status"]


def test_no_line_for_the_agent_id_is_unknown_with_no_fall_back_to_the_old_rule():
    # REQ and RESP alone satisfy `read_served`; another agent's line is not this one's
    for lines in ((), (REQ, RESP), (said("a10", "glm-5.4"), said("xa1", "glm-5.4"))):
        assert by_agent(*lines) == (None, "none", "unknown")


@pytest.mark.parametrize(
    "models_said",
    [
        ["kimi-k3"],
        ["glm-5.4", "kimi-k3"],
        ["unknown", "kimi-k3"],
        ["kimi-k3", "unknown"],
    ],
)
def test_any_known_model_that_is_not_expected_is_substituted(models_said):
    got = by_agent(*(said("a1", m) for m in models_said))
    assert got == ("kimi-k3", "gateway", "substituted")


def test_an_unnamed_reply_among_expected_ones_is_unknown():
    got = by_agent(said("a1", "glm-5.4"), said("a1", "unknown"))
    assert got == (None, "none", "unknown")


def test_three_expected_requests_and_another_agents_lines_between_are_served():
    lines = [said("a1", "glm-5.4"), said("b2", "kimi-k3")] * 3
    assert by_agent(*lines) == ("glm-5.4", "gateway", "served")
    assert by_agent(*lines, agent="b2", requested="kimi-k3") == (
        "kimi-k3",
        "gateway",
        "served",
    )


@pytest.mark.parametrize(
    "models_said,status",
    [
        (["claude-haiku-5-5", "claude-haiku-5-5"], "served"),
        (["claude-haiku-5-5", "glm-5.4"], "substituted"),
        (["unknown"], "unknown"),
    ],
)
def test_a_call_that_asked_for_no_single_model_expects_the_first_one_named(
    models_said, status
):
    text = log(*(said("a1", m) for m in models_said))
    assert ledger.served(text, "a1", "haiku", "haiku")["status"] == status


@pytest.mark.parametrize("agent", ["", "a 1", "../a", "a*", "a" * 65])
def test_a_text_that_is_no_agent_id_is_refused(agent):
    with pytest.raises(ledger.LedgerError) as exc:
        ledger.served("", agent, "glm-5.4", "claude-gw-glm-5.4")
    assert exc.value.token == "bad_value"


def test_a_row_with_status_unknown_or_unserved_is_an_invalid_call(tmp_path):
    a = ledger.reserve(tmp_path, **base(card_ids=["a"]))
    b = ledger.reserve(tmp_path, **base(card_ids=["b"]))
    c = ledger.reserve(tmp_path, **base(card_ids=["c"], kind="smoke"))
    ledger.finish(
        tmp_path,
        a["attempt_id"],
        outcome="ok",
        call_evidence={
            "status": "served",
            "proof": "gateway",
            "served_model": "glm-5.4",
        },
    )
    ledger.finish(
        tmp_path,
        b["attempt_id"],
        outcome="ok",
        call_evidence={"status": "unserved", "proof": "gateway", "served_model": None},
    )
    ledger.finish(
        tmp_path, c["attempt_id"], outcome="ok"
    )  # a smoke call is not a run call
    assert ledger.invalid_calls(ledger.rows(tmp_path)) == [b["attempt_id"]]


# ---- the command ----


def run(*args):
    return CliRunner().invoke(main, ["review", "decide", "models-ledger", *args])


def test_the_command_reserves_a_call_finishes_it_and_writes_one_row(
    tmp_path, monkeypatch
):
    home = tmp_path / "home"
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(home))
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(tmp_path / "proxy.log"))
    (tmp_path / "proxy.log").write_text(log(said("ab12", "glm-5.4"), said("zz", "x")))
    folder = home / "projects/p/s/subagents"
    folder.mkdir(parents=True)
    usage = {"input_tokens": 7, "output_tokens": 9}
    lines = [
        {"type": "user", "timestamp": "2026-12-23T10:00:00.000Z"},
        {
            "type": "assistant",
            "timestamp": "2026-12-23T10:00:01.500Z",
            "message": {"id": "m1", "usage": usage},
        },
    ]
    (folder / "agent-ab12.jsonl").write_text(
        "".join(json.dumps(x) + "\n" for x in lines)
    )
    out = run(
        "reserve", "--dir", str(tmp_path), "--run-id", "r1", "--config", "quick-t3", "--depth", "quick",
        "--stage", "quick", "--role", "decider", "--card-ids", "d1,d2", "--input-digest", "sha256:ccc",
        "--requested-model", "glm-5.4", "--picker-id", "claude-gw-glm-5.4", "--agent", "decide-seat-glm-5-4",
        "--call-cap", "5",
    )  # fmt: skip
    assert out.exit_code == 0, out.output
    assert json.loads(out.output)["attempt_id"] == "a0001"
    answer = tmp_path / "answer.json"
    answer.write_text('{"decisions": []}')
    out = run(
        "finish", "--dir", str(tmp_path), "--attempt-id", "a0001", "--outcome", "ok",
        "--agent-id", "ab12", "--output", str(answer),
    )  # fmt: skip
    assert out.exit_code == 0, out.output
    assert "not built" not in out.output
    (row,) = ledger.rows(tmp_path)
    assert row["attempt_id"] == "a0001"
    assert row["call_evidence"] == {
        "served_model": "glm-5.4",
        "proof": "gateway",
        "status": "served",
    }
    assert Path(row["log_slice"]).read_text() == log(said("ab12", "glm-5.4"))
    assert (row["tokens_in"], row["tokens_out"], row["tokens_cache_read"]) == (7, 9, 0)
    assert row["card_ids"] == ["d1", "d2"] and row["wall_s"] == 1.5
    assert json.loads(run("counts", "--dir", str(tmp_path)).output) == {
        "calls": 1,
        "preflight_calls": 0,
    }


def test_a_finish_without_an_agent_id_says_unknown_and_a_bad_id_exits_2(
    tmp_path, monkeypatch
):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "home"))
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(tmp_path / "proxy.log"))
    for card in ("x", "y"):
        ledger.reserve(tmp_path, **base(card_ids=[card]))
    close = ["finish", "--dir", str(tmp_path), "--outcome", "ok", "--attempt-id"]
    assert run(*close, "a0001").exit_code == 0
    (row,) = ledger.rows(tmp_path)
    assert row["call_evidence"] == {
        "served_model": None,
        "proof": "none",
        "status": "unknown",
    }
    assert (row["tokens_in"], row["wall_s"], row["log_slice"]) == (None, None, None)
    bad = run(*close, "a0002", "--agent-id", "../x")
    assert bad.exit_code == 2 and len(ledger.rows(tmp_path)) == 1


def test_the_command_refuses_a_call_past_the_cap_with_exit_1(tmp_path):
    args = ["reserve", "--dir", str(tmp_path), "--run-id", "r", "--config", "standard", "--depth", "standard",
            "--stage", "s", "--role", "judge", "--input-digest", "d", "--requested-model", "glm-5.4",
            "--picker-id", "claude-gw-glm-5.4", "--call-cap", "1"]  # fmt: skip
    assert run(*args).exit_code == 0
    refused = run(*args[:-2], "--call-cap", "1", "--card-ids", "x")
    assert refused.exit_code == 1 and "cap_reached" in refused.output


def test_the_command_recovers_and_a_bad_value_exits_2(tmp_path):
    base_args = ["--dir", str(tmp_path)]
    assert json.loads(run("recover", *base_args).output) == {"closed": []}
    bad = run("finish", *base_args, "--attempt-id", "a0001", "--outcome", "ok")
    assert bad.exit_code == 1 and "unknown_attempt" in bad.output


# ---- layering ----


def test_the_writer_imports_no_eval_module_and_no_subprocess():
    tree = ast.parse(MODELS_SOURCE.read_text(encoding="utf-8"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            names.add(node.module or "")
    assert "subprocess" not in names
    assert not [n for n in names if n.startswith("superclaude.cli.review.decide.eval")]
    assert "superclaude.cli.review.telemetry" in names


def test_a_substituted_call_is_priced_by_the_model_that_answered(tmp_path):
    prices = {"cheap": {k: 1.0 for k in telemetry.TOKEN_COUNTERS}}
    counted = {k: 1_000_000 for k in telemetry.TOKEN_COUNTERS}
    other = {"served_model": "cheap", "proof": "gateway", "status": "substituted"}
    unknown = {"served_model": None, "proof": "none", "status": "unknown"}
    for stage, evidence, usd in (("classify", other, 4.0), ("repair", unknown, None)):
        record = ledger.reserve(tmp_path, **base(stage=stage))
        row = ledger.finish(
            tmp_path, record["attempt_id"], outcome="ok", tokens=counted,
            prices=prices, call_evidence=evidence,
        )  # fmt: skip
        assert row["usd"] == usd
    assert "served model is unknown" in row["usd_reason"]


def test_grok_is_also_accepted_under_its_build_name_and_under_no_other():
    assert ledger.same_model("grok-4.7", "grok-4.7-build")
    for served_name in ("grok-4.7-build-2", "grok-4.7-fast", "grok-4.6-build"):
        assert not ledger.same_model("grok-4.7", served_name)
    assert not ledger.same_model("grok-4.7-build", "grok-4.7")
    assert not ledger.same_model("qwen4-max", "qwen4-max-build")
