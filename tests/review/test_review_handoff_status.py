"""Tests for the /sc:handoff header, fallback document, status rules and result line.

Every run is synthetic and lives under tmp_path. No complete secret literal lives in
this file: the canary token is built at run time from a prefix and a random suffix.
Nothing here calls a model or the network.
"""

from __future__ import annotations

import secrets
import string
from pathlib import Path

import pytest

from superclaude.cli.review.handoff.chunking import plan
from superclaude.cli.review.handoff.contract import check
from superclaude.cli.review.handoff.facts import NO_PROMPT_TEXT, Facts
from superclaude.cli.review.handoff.publish import (
    GIT_COMMANDS,
    REASONS,
    Result,
    Run,
    build_header,
    degraded_reasons,
    fallback_document,
    gaps,
    result_line,
    resume_checks,
    status,
)
from superclaude.cli.review.handoff.roles import Budget
from superclaude.cli.review.handoff.runstate import RunState

ALNUM = string.ascii_letters + string.digits
FROZEN = 200


def canary() -> str:
    return "ghs_" + "".join(secrets.choice(ALNUM) for _ in range(40))


def chunk_rows(states: list[str]) -> list[dict]:
    return [
        {
            "id": f"c{i:02d}",
            "ln_start": i * 100 - 99,
            "ln_end": i * 100,
            "fidelity": "F0",
            "state": state,
        }
        for i, state in enumerate(states, 1)
    ]


def reviewers(*rows: tuple[str, str]) -> list[dict]:
    return [
        {
            "reviewer_id": f"r{i}",
            "requested_model": f"m{i}",
            "lens": lens,
            "completion": c,
        }
        for i, (lens, c) in enumerate(rows, 1)
    ]


GOOD_REVIEWERS = reviewers(
    ("support", "complete"), ("coverage", "complete"), ("operations", "complete")
)


def rounds_of(rows: list[dict], blocking: list[str] | None = None) -> list[dict]:
    verdict = {"decision": "accept", "blocking_ids": blocking or []}
    return [
        {"n": 1, "reviewers": GOOD_REVIEWERS, "verdict": {"decision": "revise"}},
        {"n": 2, "reviewers": rows, "verdict": verdict},
    ]


def facts_of(tmp_path: Path, critical=(), **data) -> Facts:
    body = {
        "human_prompts": [],
        "branches": [{"name": "feature/x", "first_ln": 1, "last_ln": 150}],
        "cwds": [{"name": "/work/tree", "first_ln": 1, "last_ln": 150}],
        "files_edited": [{"path": "/work/tree/a.py", "last_ln": 40}],
        "commands": [
            {
                "cmd": "uv run pytest",
                "ln": 90,
                "is_error": False,
                "test": True,
                "outcome": "passed",
            }
        ],  # fmt: skip
        "critical": list(critical),
        **data,
    }
    return Facts(
        data=body, path=tmp_path / "facts.json", redactions={"github_token": 2}
    )


def make_run(tmp_path: Path, **over) -> Run:
    """A run that is COMPLETE unless a key word argument says otherwise."""
    state = RunState(
        run_id="hf-20261223T000000Z-abcd1234-42",
        out=str(tmp_path / "out.md"),
        source={
            "path": str(tmp_path / "log.jsonl"),
            "frozen_lines": FROZEN,
            "covered_sha256": "ab" * 32,
            "captured_size": 5000,
            "pending_tail_bytes": 0,
            "invalid_lines": 1,
            "type_histogram": {"assistant": 60, "user": 40},
        },
        chunks=over.pop("chunks", chunk_rows(["accepted"] * 16)),
        rounds=over.pop("rounds", rounds_of(GOOD_REVIEWERS)),
        assembler=over.pop("assembler", {"repair_used": False, "fallback_used": False}),
        skeleton=over.pop("skeleton", None),
        attempts=[
            {"role": "reader", "requested_model": "sum-a"},
            {"role": "chair", "requested_model": "asm-b"},
        ],
        size_at_finish=5000,
    )
    facts = over.pop("facts", None) or facts_of(tmp_path)
    return Run(state=state, facts=facts, generated="2026-12-23T00:00:00Z", **over)


def item(kind: str, ln: int, text: str) -> dict:
    return {"kind": kind, "ln": ln, "text": text}


FULL_CRITICAL = [
    item("standing_instruction", 5, "always run the tests first"),
    item("pending_question", 120, "May I push the branch?"),
    item("uncertain_outward_action", 130, "git push origin main (no result)"),
    item("latest_goal", 150, "finish the report"),
    item("latest_status", 190, "the report is half written"),
    item("next_requested_action", 150, "finish the report"),
]


# ---- status rules ------------------------------------------------------------


def test_everything_in_order_is_complete(tmp_path):
    run = make_run(tmp_path)
    assert degraded_reasons(run) == []
    assert status(run) == "COMPLETE"


def test_four_of_sixteen_stand_ins_is_partial(tmp_path):
    states = ["stand_in"] * 4 + ["accepted"] * 12
    assert status(make_run(tmp_path, chunks=chunk_rows(states))) == "PARTIAL"


def test_five_of_sixteen_stand_ins_is_degraded(tmp_path):
    run = make_run(tmp_path, chunks=chunk_rows(["stand_in"] * 5 + ["accepted"] * 11))
    assert status(run) == "DEGRADED"
    assert degraded_reasons(run) == ["facts_only_share"]


def test_31_greedy_chunks_with_a_skeleton_and_no_stand_in_is_partial(tmp_path):
    lines = ["x" * 49] * 62  # 50 characters a line, 2 lines a chunk of 100
    cut = plan(lines, Budget(chunk_chars=100))
    assert cut.greedy_count == 31 and cut.skeleton is not None
    rows = [
        {"id": c.id, "ln_start": c.ln_start, "ln_end": c.ln_end,
         "fidelity": c.fidelity, "state": "accepted"}
        for c in cut.chunks
    ]  # fmt: skip
    skeleton = {"ln_start": cut.skeleton.ln_start, "ln_end": cut.skeleton.ln_end}
    run = make_run(tmp_path, chunks=rows, skeleton=skeleton)
    assert degraded_reasons(run) == []
    assert status(run) == "PARTIAL"
    assert f"- skeleton: L1-{cut.skeleton.ln_end}" in gaps(run)


def test_newest_chunk_unread_is_degraded(tmp_path):
    run = make_run(tmp_path, chunks=chunk_rows(["accepted"] * 15 + ["stand_in"]))
    assert degraded_reasons(run) == ["newest_chunk_unread"]
    assert status(run) == "DEGRADED"


def test_a_plan_with_no_model_planned_chunk_is_degraded(tmp_path):
    budget = Budget(wall_s=0)
    assert budget.n_max() == 0
    cut = plan(["x" * 49] * 4, budget)
    assert cut.chunks == ()
    run = make_run(
        tmp_path, chunks=[{"id": c.id, "state": "accepted"} for c in cut.chunks]
    )
    assert degraded_reasons(run) == ["no_planned_chunk"]
    assert status(run) == "DEGRADED"


def test_fewer_than_two_reviewers_completed_is_degraded(tmp_path):
    rows = reviewers(
        ("support", "complete"), ("coverage", "failed"), ("operations", "failed")
    )
    run = make_run(tmp_path, rounds=rounds_of(rows))
    assert "too_few_reviewers" in degraded_reasons(run)
    assert status(run) == "DEGRADED"


def test_a_lens_that_was_not_completed_is_degraded(tmp_path):
    rows = reviewers(
        ("support", "complete"), ("coverage", "complete"), ("operations", "failed")
    )
    run = make_run(tmp_path, rounds=rounds_of(rows))
    assert degraded_reasons(run) == ["lens_not_completed"]
    assert status(run) == "DEGRADED"


def test_a_blocking_finding_open_after_round_two_is_degraded(tmp_path):
    run = make_run(tmp_path, rounds=rounds_of(GOOD_REVIEWERS, blocking=["F3"]))
    assert degraded_reasons(run) == ["blocking_open"]
    assert status(run) == "DEGRADED"
    assert "open blocking: F3" in gaps(run)


def test_a_critical_fact_that_does_not_fit_is_degraded(tmp_path):
    run = make_run(tmp_path, unfit_critical=("latest_goal L150",))
    assert degraded_reasons(run) == ["critical_unfit"]
    assert status(run) == "DEGRADED"


def test_assembler_and_repair_turn_both_failed_is_degraded(tmp_path):
    run = make_run(tmp_path, assembler={"repair_used": True, "fallback_used": True})
    assert degraded_reasons(run) == ["assembler_failed"]
    assert status(run) == "DEGRADED"


def test_a_failed_reviewer_whose_lens_was_redispatched_is_partial(tmp_path):
    rows = reviewers(
        ("support", "complete"),
        ("coverage", "failed"),
        ("coverage", "complete"),  # the re-dispatch
        ("operations", "complete"),
    )
    run = make_run(tmp_path, rounds=rounds_of(rows))
    assert degraded_reasons(run) == []
    assert status(run) == "PARTIAL"


# ---- header, resume checks, gaps ---------------------------------------------


def test_header_has_14_lines_and_starts_with_status(tmp_path):
    header = build_header(make_run(tmp_path)).splitlines()
    assert len(header) == 14
    assert header[0] == "status: COMPLETE"
    assert not any(line.startswith("#") for line in header)
    assert "models: requested only, served not verified" in header[10]
    assert "reader=sum-a" in header[10] and "chair=asm-b" in header[10]
    assert "reviewer independence: not verified" in header
    assert "handoff-version: 2" in header
    assert "run: hf-20261223T000000Z-abcd1234-42" in header
    assert "generated: 2026-12-23T00:00:00Z" in header
    assert "review: rounds=2 verdict=accept" in header
    assert Path(header[2].removeprefix("log: ")).is_absolute()


def test_header_reports_the_redaction_counts_it_is_given(tmp_path):
    facts = facts_of(tmp_path)
    facts.redactions.update({"key_deny_list": 7})
    header = build_header(make_run(tmp_path, facts=facts)).splitlines()
    assert "redactions: github_token=2, key_deny_list=7" in header


def test_header_of_a_partial_run_says_partial(tmp_path):
    run = make_run(tmp_path, chunks=chunk_rows(["stand_in"] + ["accepted"] * 15))
    assert build_header(run).splitlines()[0] == "status: PARTIAL"


def test_resume_checks_holds_the_three_git_commands_and_no_dash_c(tmp_path):
    text = resume_checks(facts_of(tmp_path))
    assert text.startswith("## Resume checks")
    assert all(command in text for command in GIT_COMMANDS)
    assert "-C" not in text
    assert "feature/x" in text and "/work/tree" in text
    assert len(text.splitlines()) <= 6


def test_gaps_lists_stand_in_and_skeleton_ranges_and_the_type_histogram(tmp_path):
    states = ["accepted"] * 3 + ["stand_in", "accepted", "stand_in"]
    run = make_run(
        tmp_path, chunks=chunk_rows(states), skeleton={"ln_start": 1, "ln_end": 40}
    )
    text = gaps(run)
    assert text.startswith("## Gaps")
    assert "c04 L301-400" in text and "c06 L501-600" in text
    assert "c01 L1-100" not in text
    assert "- skeleton: L1-40" in text
    assert "record types: assistant=60, user=40" in text
    assert len([line for line in text.splitlines() if line.strip()]) <= 10


# ---- fallback document -------------------------------------------------------


def test_fallback_document_passes_check_final(tmp_path):
    facts = facts_of(tmp_path, FULL_CRITICAL)
    summary = {
        "source": "model",
        "decisions": [{"text": "use a flat layout", "why": "tests collide", "ln": 60}],
        "ruled_out": [{"text": "a shared base class", "why": "too coupled", "ln": 70}],
        "open_items": [
            {"text": "docs not written", "ln": 80, "unresolved_at_chunk_end": True}
        ],
    }
    run = make_run(tmp_path, facts=facts, summaries=(summary,))
    text = fallback_document(run)
    assert check(text, facts.data, FROZEN, FULL_CRITICAL, "final") == []
    assert text.splitlines()[0].startswith("status:")
    assert "use a flat layout because tests collide (reported) [L60]" in text
    assert "models: requested only, served not verified" in text
    assert "reviewer independence: not verified" in text
    assert text.count("## Resume checks") == 1 and "-C" not in text


def test_fallback_document_for_a_log_with_no_human_prompt_passes(tmp_path):
    critical = [item("no_human_prompt", 0, NO_PROMPT_TEXT)]
    facts = facts_of(
        tmp_path, critical, branches=[], cwds=[], files_edited=[], commands=[]
    )
    text = fallback_document(make_run(tmp_path, facts=facts))
    assert check(text, facts.data, FROZEN, critical, "final") == []
    assert NO_PROMPT_TEXT in text


def test_fallback_document_keeps_every_critical_fact_when_a_section_overflows(tmp_path):
    critical = [
        item("standing_instruction", n, f"rule number {n} stands") for n in range(1, 11)
    ]
    critical.append(item("no_human_prompt", 0, NO_PROMPT_TEXT))
    facts = facts_of(tmp_path, critical)
    text = fallback_document(make_run(tmp_path, facts=facts))
    assert check(text, facts.data, FROZEN, critical, "final") == []


def test_fallback_document_of_a_very_large_log_still_passes_check_final(tmp_path):
    """16 chunk summaries full of long items must not push the document over a cap."""
    facts = facts_of(tmp_path, FULL_CRITICAL)
    long = "x" * 130

    def entries(tag: str, n: int) -> list[dict]:
        return [
            {
                "text": f"{tag} {i} {long}",
                "why": long,
                "ln": 10 + i,
                "unresolved_at_chunk_end": True,
            }
            for i in range(n)
        ]

    summaries = tuple(
        {
            "source": "model",
            "decisions": entries(f"decision c{c}", 3),
            "ruled_out": entries(f"ruled c{c}", 3),
            "open_items": entries(f"open c{c}", 3),
            "standing_instructions": entries(f"standing c{c}", 3),
        }
        for c in range(16)
    )
    run = make_run(tmp_path, facts=facts, summaries=summaries)
    text = fallback_document(run)
    assert check(text, facts.data, FROZEN, FULL_CRITICAL, "final") == []
    assert len(text) <= 12_000
    for fact in FULL_CRITICAL:  # no critical fact was dropped to make room
        assert fact["text"] in text


def test_fallback_document_is_deterministic(tmp_path):
    run = make_run(tmp_path, facts=facts_of(tmp_path, FULL_CRITICAL))
    assert fallback_document(run) == fallback_document(run)


def test_a_command_without_a_result_is_never_observed(tmp_path):
    commands = [{"cmd": "make deploy", "ln": 12, "is_error": None, "test": False,
                 "outcome": "none"}]  # fmt: skip
    facts = facts_of(tmp_path, commands=commands)
    text = fallback_document(make_run(tmp_path, facts=facts))
    assert "command make deploy -> none (unknown) [L12]" in text


def test_a_canary_in_a_prompt_a_command_and_a_chunk_file_never_reaches_the_text(
    tmp_path,
):
    in_prompt, in_command, in_chunk, in_type = canary(), canary(), canary(), canary()
    critical = [
        item("latest_goal", 150, f"deploy with {in_prompt}"),
        item("uncertain_outward_action", 130, f"curl -H {in_command} (error)"),
    ]
    facts = facts_of(
        tmp_path,
        critical,
        human_prompts=[{"ln": 150, "ts": None, "text": f"deploy with {in_prompt}"}],
        commands=[
            {
                "cmd": f"curl -H {in_command}",
                "ln": 130,
                "is_error": True,
                "test": False,
                "outcome": "error",
            }
        ],  # fmt: skip
    )
    summary = {
        "decisions": [{"text": f"used {in_chunk}", "why": "it worked", "ln": 20}]
    }
    run = make_run(tmp_path, facts=facts, summaries=(summary,))
    run.state.source["type_histogram"] = {in_type: 1}
    for text in (fallback_document(run), build_header(run), gaps(run)):
        for token in (in_prompt, in_command, in_chunk, in_type):
            assert token not in text
    assert "[REDACTED" in fallback_document(run)


# ---- result line -------------------------------------------------------------


def test_success_prints_the_absolute_path_as_the_last_line(tmp_path):
    out = tmp_path / "handoff.md"
    result = Result(code=0, status="PARTIAL", reused=True, run_id="hf-1", out=out)
    lines = result_line(result).splitlines()
    assert lines[0] == "handoff: success status=PARTIAL reused=true run=hf-1"
    assert Path(lines[-1]).is_absolute()
    assert lines[-1] == str(out)


def test_success_needs_a_complete_or_partial_status_and_an_absolute_path(tmp_path):
    with pytest.raises(ValueError):
        result_line(
            Result(code=0, status="DEGRADED", run_id="hf-1", out=tmp_path / "o.md")
        )
    with pytest.raises(ValueError):
        result_line(
            Result(code=0, status="COMPLETE", run_id="hf-1", out="relative/o.md")
        )


@pytest.mark.parametrize("reason", REASONS)
def test_a_failure_line_always_carries_output_unchanged(tmp_path, reason):
    result = Result(code=3, reason=reason, run_id="hf-1")
    line = result_line(result)
    assert "\n" not in line
    assert line.startswith("handoff: failed code=3 ")
    assert "output_unchanged=unknown" in line
    assert line.endswith("diagnostic=none")
    assert line != str(tmp_path / "x")


def test_a_failure_line_names_the_run_the_diagnostic_and_the_state_of_out(tmp_path):
    diagnostic = tmp_path / "run" / "degraded-handoff.md"
    result = Result(
        code=5,
        reason="degraded",
        output_unchanged=True,
        run_id="hf-9",
        diagnostic=diagnostic,
    )
    assert result_line(result) == (
        "handoff: failed code=5 reason=degraded output_unchanged=true "
        f"run=hf-9 diagnostic={diagnostic}"
    )
    no_run = result_line(
        Result(code=6, reason="route_unproven", output_unchanged=False)
    )
    assert "output_unchanged=false run=none diagnostic=none" in no_run


def test_a_failure_line_refuses_a_reason_outside_the_closed_list():
    with pytest.raises(ValueError):
        result_line(Result(code=2, reason="something_else"))
    with pytest.raises(ValueError):
        result_line(Result(code=1, reason="degraded"))
