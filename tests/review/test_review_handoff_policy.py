"""Tests for the policy hash of /sc:handoff."""

from __future__ import annotations

import builtins
import dataclasses
import io
import re
from pathlib import Path

import pytest

from superclaude.cli.review.handoff import chunking, intake, policy, safety
from superclaude.cli.review.handoff.policy import RunInputs, policy_sha256
from superclaude.cli.review.handoff.roles import Budget

BRIEFS = {
    "chunk-brief": "a" * 64,
    "assembler-brief": "b" * 64,
    "reviewer-brief": "c" * 64,
    "output-contract": "d" * 64,
}


def make_inputs(**changes) -> RunInputs:
    base = RunInputs(
        tiers_sha256="1" * 64,
        roles_sha256="2" * 64,
        template_sha256="3" * 64,
        brief_sha256=dict(BRIEFS),
        schema_ids=("handoff-facts/1", "handoff-chunks/1", "handoff-waves/1"),
        assembly_rules={"order": ["summaries", "facts"], "max_lines": 120},
    )
    return dataclasses.replace(base, **changes)


def test_same_inputs_give_the_same_hash() -> None:
    first = policy_sha256(make_inputs())
    assert first == policy_sha256(make_inputs())
    assert re.fullmatch(r"[0-9a-f]{64}", first)


def test_order_of_mapping_keys_and_schema_ids_does_not_matter() -> None:
    reordered = make_inputs(
        brief_sha256=dict(reversed(list(BRIEFS.items()))),
        schema_ids=("handoff-waves/1", "handoff-facts/1", "handoff-chunks/1"),
        assembly_rules={"max_lines": 120, "order": ["summaries", "facts"]},
    )
    assert policy_sha256(reordered) == policy_sha256(make_inputs())


@pytest.mark.parametrize("name", [f.name for f in dataclasses.fields(Budget)])
def test_one_budget_value_changes_the_hash(name: str) -> None:
    budget = dataclasses.replace(Budget(), **{name: getattr(Budget(), name) + 1})
    assert policy_sha256(make_inputs(budget=budget)) != policy_sha256(make_inputs())


@pytest.mark.parametrize("name", sorted(BRIEFS))
def test_one_brief_hash_changes_the_hash(name: str) -> None:
    briefs = {**BRIEFS, name: "e" * 64}
    assert policy_sha256(make_inputs(brief_sha256=briefs)) != policy_sha256(
        make_inputs()
    )


def test_one_schema_id_changes_the_hash() -> None:
    changed = make_inputs(
        schema_ids=("handoff-facts/2", "handoff-chunks/1", "handoff-waves/1")
    )
    assert policy_sha256(changed) != policy_sha256(make_inputs())


@pytest.mark.parametrize(
    "field_name", ["roles_sha256", "tiers_sha256", "template_sha256"]
)
def test_one_file_hash_changes_the_hash(field_name: str) -> None:
    changed = make_inputs(**{field_name: "f" * 64})
    assert policy_sha256(changed) != policy_sha256(make_inputs())


def test_assembly_rules_change_the_hash() -> None:
    changed = make_inputs(assembly_rules={"order": ["facts"], "max_lines": 120})
    assert policy_sha256(changed) != policy_sha256(make_inputs())


def test_brief_count_must_be_four() -> None:
    with pytest.raises(ValueError):
        policy_sha256(make_inputs(brief_sha256={"only": "a" * 64}))


def test_one_pattern_name_changes_the_hash(monkeypatch: pytest.MonkeyPatch) -> None:
    before = policy_sha256(make_inputs())
    name, pattern, shared = safety._PATTERNS[0]
    renamed = [(f"{name}_x", pattern, shared), *safety._PATTERNS[1:]]
    monkeypatch.setattr(safety, "_PATTERNS", renamed)
    assert policy_sha256(make_inputs()) != before


def test_added_pattern_name_changes_the_hash(monkeypatch: pytest.MonkeyPatch) -> None:
    before = policy_sha256(make_inputs())
    added = [*safety._PATTERNS, ("new_pattern", re.compile("x"), False)]
    monkeypatch.setattr(safety, "_PATTERNS", added)
    assert policy_sha256(make_inputs()) != before


def test_safety_source_text_changes_the_hash(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    before = policy_sha256(make_inputs())
    copy = tmp_path / "safety_copy.py"
    copy.write_bytes(Path(safety.__file__).read_bytes() + b"\n# one more line\n")
    monkeypatch.setattr(safety, "__file__", str(copy))
    assert policy_sha256(make_inputs()) != before


def test_intake_constant_changes_the_hash(monkeypatch: pytest.MonkeyPatch) -> None:
    before = policy_sha256(make_inputs())
    monkeypatch.setattr(intake, "SNIFF_LINES", intake.SNIFF_LINES + 1)
    assert policy_sha256(make_inputs()) != before


def test_projector_name_changes_the_hash(monkeypatch: pytest.MonkeyPatch) -> None:
    before = policy_sha256(make_inputs())
    monkeypatch.setitem(intake.PROJECTORS, "new-type", lambda *a: {})
    assert policy_sha256(make_inputs()) != before


def test_chunk_constant_changes_the_hash(monkeypatch: pytest.MonkeyPatch) -> None:
    before = policy_sha256(make_inputs())
    monkeypatch.setattr(chunking, "PAIR_SPAN", chunking.PAIR_SPAN + 1)
    assert policy_sha256(make_inputs()) != before


def test_module_reads_no_file_but_the_safety_source(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Record every open() of a file during the call.

    Path.read_bytes goes through Path.open, which calls io.open; patching all
    three entry points catches a read whichever one the module uses.
    """
    opened: list[str] = []
    real_open, real_path_open = builtins.open, Path.open

    def record_open(file, *args, **kwargs):
        opened.append(str(file))
        return real_open(file, *args, **kwargs)

    def record_path_open(self, *args, **kwargs):
        opened.append(str(self))
        return real_path_open(self, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", record_open)
    monkeypatch.setattr(io, "open", record_open)
    monkeypatch.setattr(Path, "open", record_path_open)
    policy_sha256(make_inputs())
    assert opened, "the safety source must be read"
    assert {Path(p).resolve() for p in opened} == {Path(safety.__file__).resolve()}


def test_policy_source_has_one_file_read_only() -> None:
    source = Path(policy.__file__).read_text(encoding="utf-8")
    assert source.count("read_bytes(") == 1
    for word in ("open(", "read_text(", "glob(", "iterdir(", "os.environ"):
        assert word not in source.replace('"""', "").split("def _intake_rules")[1]
