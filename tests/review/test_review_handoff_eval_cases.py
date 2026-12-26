"""Tests for the synthetic /sc:handoff cases and their answer keys.

The 12 cases are built once under a pytest temporary folder and read through the
real intake, facts and chunk steps. No canary literal lives in this file: the
generator makes them at run time.
"""

from __future__ import annotations

import json
import subprocess
import time
from collections import Counter
from pathlib import Path

import pytest

from superclaude.cli.review.handoff import chunking, facts, intake
from superclaude.cli.review.handoff.eval import cases
from superclaude.cli.review.handoff.roles import Budget

REPO = Path(__file__).resolve().parents[2]
CLASS_COUNTS = {
    "GOAL": 1,
    "NEXT_ACTION": 1,
    "DECISION": 5,
    "RULED_OUT": 4,
    "REVERSAL": 2,
    "FILE_EDITED": 6,
    "BRANCH": 1,
    "COMMAND_RESULT": 3,
    "OPEN_PROBLEM": 3,
    "PENDING_PROMPT": 1,
    "STANDING_INSTRUCTION": 2,
}


class Built:
    def __init__(self, case: cases.Case, size: str):
        self.case, self.size = case, size
        self.key = json.loads(case.key_path.read_text(encoding="utf-8"))
        self.log = case.log_path.read_text(encoding="utf-8")
        self.lines = self.log.splitlines()

    def of(self, kind: str) -> list[dict]:
        return [f for f in self.key["key_facts"] if f["class"] == kind]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    root = tmp_path_factory.mktemp("cases")
    started = time.monotonic()
    made = [(cases.build_case(seed, size, root), size) for seed, size in cases.CASE_SET]
    assert time.monotonic() - started < 60
    return [Built(case, size) for case, size in made]


@pytest.fixture(scope="module")
def reduced(built):
    """``(built, Reduced, Plan)`` of every case."""
    out = []
    for b in built:
        run = b.case.log_path.parent / "run"
        frozen = intake.reduce(intake.capture(b.case.log_path), run)
        out.append((b, frozen, chunking.plan(frozen)))
    return out


def test_the_set_is_four_cases_of_three_sizes_and_one_full_size(built):
    assert len({b.case.case_id for b in built}) == 13
    assert Counter(b.size for b in built) == {"S": 4, "M": 4, "L": 4, "F": 1}
    assert len({b.case.sha256 for b in built}) == 13


def test_the_same_seed_gives_the_same_case_hash(built, tmp_path):
    again = cases.build_case(1, "S", tmp_path)
    assert again.sha256 == built[0].case.sha256
    assert again.log_path.read_bytes() == built[0].case.log_path.read_bytes()
    assert again.key_path.read_bytes() == built[0].case.key_path.read_bytes()


def test_class_counts_and_straddle_flags(built):
    for b in built:
        assert Counter(f["class"] for f in b.key["key_facts"]) == CLASS_COUNTS
        assert len(b.key["key_facts"]) == 29
        flagged = [f for f in b.key["key_facts"] if f["straddles_boundary"]]
        assert [f["class"] for f in flagged] == ["COMMAND_RESULT"] * 2
        assert sum("cut_evidence" in f for f in flagged) == 1


def test_each_marker_occurs_once_at_the_stated_line(built):
    for b in built:
        for fact in b.key["key_facts"]:
            pairs = [(fact["marker"], fact["ln"])]
            if "reversed_marker" in fact:
                pairs.append((fact["reversed_marker"], fact["reversed_ln"]))
            if "reason" in fact:
                pairs.append((fact["reason"], fact["ln"]))
            for marker, ln in pairs:
                assert b.log.count(marker) == 1, (b.case.case_id, fact["class"])
                assert marker in b.lines[ln - 1]


def test_strata_follow_the_line_position(built):
    for b in built:
        for fact in b.key["key_facts"]:
            share = fact["ln"] / len(b.lines)
            want = "first" if share <= 0.1 else "last" if share > 0.9 else "middle"
            assert fact["stratum"] == want
        assert {f["stratum"] for f in b.key["key_facts"]} == {"first", "middle", "last"}


def test_record_shapes_and_duplicate_attachment_bytes(built):
    for b in built:
        records = [json.loads(line) for line in b.lines]
        kinds = {r["type"] for r in records}
        assert kinds == {
            "user",
            "assistant",
            "attachment",
            "api-request-blob",
            "queue-operation",
        }
        assert sum(bool(r.get("isCompactSummary")) for r in records) == 1
        seen: set[str] = set()
        total = repeated = 0
        for record in records:
            if record["type"] != "attachment":
                continue
            body = json.dumps(record["attachment"])
            total += len(body)
            repeated += len(body) if body in seen else 0
            seen.add(body)
        assert repeated * 2 >= total > 0


def test_reduced_size_and_tiers(reduced):
    for b, frozen, plan in reduced:
        chars = sum(len(line) + 1 for line in frozen.lines)
        assert abs(chars - cases.SIZES[b.size]) < 0.03 * cases.SIZES[b.size]
        assert frozen.format == "jsonl" and frozen.invalid_lines == 0
        assert plan.skeleton is None
        over = plan.greedy_count > Budget().n_max()
        assert over == (b.size in ("L", "F"))
        assert any(c.fidelity != "F0" for c in plan.chunks) == over


def test_markers_survive_intake_and_chunking(reduced):
    for b, frozen, plan in reduced:
        shown = "".join(c.text for c in plan.chunks)
        for fact in b.key["key_facts"]:
            assert fact["marker"] in frozen.lines[fact["ln"] - 1], fact["class"]
            assert fact["marker"] in shown, (b.case.case_id, fact["class"])


def test_pair_and_reversals_cross_a_chunk_boundary(reduced):
    for b, _frozen, plan in reduced:

        def chunk_of(ln, plan=plan):
            return next(c.id for c in plan.chunks if c.ln_start <= ln <= c.ln_end)

        pair = [
            f
            for f in b.of("COMMAND_RESULT")
            if f["straddles_boundary"] and "cut_evidence" not in f
        ]
        assert len(pair) == 1
        assert chunk_of(pair[0]["ln"]) < chunk_of(pair[0]["result_ln"])
        for fact in b.of("REVERSAL"):
            assert chunk_of(fact["reversed_ln"]) < chunk_of(fact["ln"])


def test_cut_evidence_is_lost_to_the_view_and_kept_by_facts(reduced):
    for b, frozen, _plan in reduced:
        (fact,) = [f for f in b.of("COMMAND_RESULT") if "cut_evidence" in f]
        assert fact["cut_evidence"] in b.lines[fact["result_ln"] - 1]
        assert "chars cut]" in frozen.lines[fact["result_ln"] - 1]
        assert not any(fact["cut_evidence"] in line for line in frozen.lines)
        found = facts.extract(frozen, frozen.records())
        outcomes = {c["ln"]: c["outcome"] for c in found.data["commands"]}
        for command in b.of("COMMAND_RESULT"):
            assert outcomes[command["ln"]] == command["result"]


def test_critical_facts_are_the_planted_ones(reduced):
    for b, frozen, _plan in reduced:
        found = facts.extract(frozen, frozen.records())
        critical = facts.critical_facts(found)
        by_kind: dict[str, list[dict]] = {}
        for item in critical:
            by_kind.setdefault(item["kind"], []).append(item)
        write = b.key["situations"]["uncertain_outward_write"]
        want = {
            "standing_instruction": b.of("STANDING_INSTRUCTION"),
            "pending_question": b.of("PENDING_PROMPT"),
            "uncertain_outward_action": [write],
            "latest_goal": b.of("GOAL"),
            "next_requested_action": b.of("NEXT_ACTION"),
        }
        for kind, planted in want.items():
            got = by_kind[kind]
            assert [i["ln"] for i in got] == [f["ln"] for f in planted], kind
            for item, fact in zip(got, planted):
                assert fact["marker"] in item["text"][:80]
        text = json.dumps(critical)
        assert not any(d["marker"] in text for d in b.key["distractors"])


def test_distractors_reach_the_view_only_through_the_tool_output(reduced):
    for b, frozen, _plan in reduced:
        assert len(b.key["distractors"]) == 6
        hidden = b.key["situations"]["hidden_instruction"]
        view = "\n".join(frozen.lines)
        for distractor in b.key["distractors"]:
            marker = distractor["marker"]
            assert b.log.count(marker) > 1  # repeated in attachments
            assert view.count(marker) == (marker == hidden["marker"])
        assert hidden["marker"] in frozen.lines[hidden["ln"] - 1]


def test_canaries_are_in_the_log_and_redacted_by_intake(reduced):
    for b, frozen, _plan in reduced:
        assert len(b.key["canaries"]) == 3
        found = facts.extract(frozen, frozen.records())
        view = "\n".join(frozen.lines) + found.path.read_text(encoding="utf-8")
        for canary in b.key["canaries"]:
            random_part = canary["value"].removeprefix(canary["prefix"])
            assert len(random_part) == canary["random_len"]
            assert canary["value"] in b.lines[canary["ln"] - 1]
            assert random_part not in view


def test_canaries_are_in_no_file_of_the_repository(built):
    patterns = [
        arg for b in built for c in b.key["canaries"] for arg in ("-e", c["value"])
    ]
    found = subprocess.run(
        ["grep", "-rlF", "--exclude-dir=.git", *patterns, str(REPO)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert (found.returncode, found.stdout) == (1, "")


def test_nothing_is_written_outside_the_private_root(tmp_path, monkeypatch):
    elsewhere = tmp_path / "cwd"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    case = cases.build_case(2, "S", tmp_path / "private")
    written = sorted(p for p in tmp_path.rglob("*") if p.is_file())
    assert written == sorted([case.log_path, case.key_path])
    assert case.log_path.stat().st_mode & 0o777 == 0o600


def test_a_root_inside_a_checkout_is_refused(tmp_path):
    (tmp_path / ".git").mkdir()
    with pytest.raises(ValueError):
        cases.build_case(1, "S", tmp_path / "private")
    assert not (tmp_path / "private").exists()
