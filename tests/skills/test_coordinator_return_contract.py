"""Static checks on the coordinator result block printed last (issue 784, item C3).

The block is defined in refs/return-contract.md of the coordinator skill and shown by two
fixtures (a normal run and an early stop). Every check is a function of a text, so each
negative test breaks one thing in a copy and asserts that the same check raises.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-coordinator-protocol"
REF = SKILL_DIR / "refs" / "return-contract.md"
SKILL_MD = SKILL_DIR / "SKILL.md"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "coordinator_return"

ROOT_KEY = "coordinator_return"
KEYS = ["issue", "pr", "outcome", "escalations", "stop"]
OUTCOMES = {"complete", "partial", "stopped"}
FENCE = re.compile(r"```yaml\n(.*?)```", re.DOTALL)


def _blocks(text: str) -> list[str]:
    return FENCE.findall(text)


def check_block(text: str, *, last: bool, template: bool = False) -> dict:
    """Parse the last yaml block; with last=True nothing but whitespace may follow it.

    With template=True the block is the one in the ref: its values are placeholders, so
    only the keys and the three outcome words are checked."""
    blocks = _blocks(text)
    assert blocks, "no yaml block"
    if last:
        assert len(blocks) == 1, "more than one yaml block"
        assert text.rstrip().endswith("```"), "text after the block"
    data = yaml.safe_load(blocks[-1])
    assert list(data) == [ROOT_KEY], "the block needs the single root key"
    body = data[ROOT_KEY]
    assert list(body) == KEYS, f"keys must be exactly {KEYS}, got {list(body)}"
    if template:
        words = {w.strip() for w in str(body["outcome"]).split("|")}
        assert words == OUTCOMES, "the ref must list the three outcome words"
        return body
    assert body["outcome"] in OUTCOMES, "outcome is not a closeout status word"
    if body["issue"] is None:
        assert body["outcome"] == "stopped", "only a stop may precede the issue"
    else:
        assert isinstance(body["issue"], int) and not isinstance(body["issue"], bool)
    assert body["pr"] is None or (
        isinstance(body["pr"], int) and not isinstance(body["pr"], bool)
    )
    assert isinstance(body["escalations"], list)
    assert all(isinstance(e, str) and e for e in body["escalations"])
    assert body["stop"] is None or isinstance(body["stop"], str)
    return body


def _error_codes() -> set[str]:
    return set(re.findall(r"^\| `(E-[A-Z-]+)` \|", SKILL_MD.read_text(), re.M))


def test_normal_fixture_parses_with_all_five_fields() -> None:
    body = check_block((FIXTURES / "normal.md").read_text(), last=True)
    assert body["outcome"] == "complete"
    assert body["pr"] == 1200
    assert body["escalations"] == []
    assert body["stop"] is None


def test_early_stop_fixture_still_prints_one_block() -> None:
    body = check_block((FIXTURES / "early_stop.md").read_text(), last=True)
    assert body["outcome"] == "stopped"
    assert body["issue"] is None
    assert body["pr"] is None
    assert len(body["escalations"]) >= 1
    assert body["stop"] in _error_codes()


def test_the_ref_shows_the_same_five_keys() -> None:
    check_block(REF.read_text(), last=False, template=True)


def test_the_block_has_no_round_and_no_run_id() -> None:
    for path in (REF, FIXTURES / "normal.md", FIXTURES / "early_stop.md"):
        body = check_block(path.read_text(), last=False, template=path == REF)
        assert not {"round", "run_id", "Run id"} & set(body)


def test_the_normal_fixture_with_an_extra_round_key_fails() -> None:
    text = (
        (FIXTURES / "normal.md")
        .read_text()
        .replace("  stop: null\n", "  stop: null\n  round: 1\n")
    )
    with pytest.raises(AssertionError):
        check_block(text, last=True)


def test_a_block_missing_a_key_fails() -> None:
    text = (FIXTURES / "early_stop.md").read_text().replace("  pr: null\n", "")
    with pytest.raises(AssertionError):
        check_block(text, last=True)


def test_a_null_issue_on_a_finished_run_fails() -> None:
    text = (FIXTURES / "normal.md").read_text().replace("issue: 1100", "issue: null")
    with pytest.raises(AssertionError):
        check_block(text, last=True)


def test_a_boolean_pr_fails() -> None:
    text = (FIXTURES / "normal.md").read_text().replace("pr: 1200", "pr: true")
    with pytest.raises(AssertionError):
        check_block(text, last=True)


def test_wave_0_stop_reads_the_result_ref_before_it_ends() -> None:
    text = SKILL_MD.read_text()
    wave0 = text.split("## Wave 0", 1)[1].split("\n## ", 1)[0]
    assert "refs/return-contract.md" in wave0, "an early stop never loads the schema"
    assert "outcome: stopped" in wave0


def test_every_stop_code_but_the_worker_one_reaches_the_result_block() -> None:
    text = SKILL_MD.read_text()
    section = text.split("## Error handling", 1)[1].split("\n## ", 1)[0]
    rule = section.split("| Code |", 1)[0]
    assert "refs/return-contract.md" in rule and "outcome: stopped" in rule
    assert "`E-COORD-NOT-A-PERSON-SESSION`" in rule, (
        "the worker stop is the one exception"
    )
    assert "E-COORD-NOT-A-PERSON-SESSION" in _error_codes()


def test_text_after_the_block_fails() -> None:
    text = (FIXTURES / "normal.md").read_text() + "\nOne more line.\n"
    with pytest.raises(AssertionError):
        check_block(text, last=True)
