"""The narrow exception that lets the ``unstick`` job type, in the rules and in the code (issue 1264)."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from superclaude.cli.unstick import act, proof
from superclaude.cli.unstick.policy import RESUME_LINE
from tests.unstick.test_act import IDLE, KEYS
from tests.unstick.test_module import Lab, outcome

SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
CONTRACT = (SRC / "core" / "WORKER-CONTRACT.md").read_text(encoding="utf-8")
TITLE = "Request-loop recovery"


def block(start: str, stop: str) -> str:
    begin = CONTRACT.index(start)
    return CONTRACT[begin : CONTRACT.index(stop, begin + len(start))]


SECTION = block(f"**{TITLE} (issue 1264).**", "**Not covered.**")


def line_with(words: str) -> str:
    (line,) = [text for text in CONTRACT.splitlines() if words in text]
    return line


def test_the_section_states_every_clause_the_limits_the_reach_and_the_line():
    assert re.findall(r"^- \*\*(P\d) ", SECTION, re.M) == [
        f"P{n}" for n in range(1, 10)
    ]
    for words in (
        f"at least {proof.RUN_MIN_AGE_S} s old",
        f"at most {proof.NEWEST_REQUEST_MAX_AGE_S} s old",
        f"less than {act.HELPER_OPEN_CALL_MAX_AGE_S} s ago",
        "At most 2 Escapes, 1 clearing of the input box and 1 resume line per incident",
        "A send with an unknown result is spent.",
        "One attempt per session until it has had a reply.",
        "exactly one recorded terminal, whatever its kind",
        "is reported and never typed into",
        "A `helper_hung` row is never touched.",
        "only from the project's main checkout",
        "`SUPERCLAUDE_UNSTICK_SEND`",
        'verbatim: "B1 - yes.  For all sessions, engine job"',
    ):
        assert words in SECTION, words
    assert f"```text\n{RESUME_LINE}\n```" in SECTION


@pytest.mark.parametrize(
    "rule",
    [
        "A person-started session is never messaged (WC-16)",
        "- Input veto: never interrupt; never type into a busy",
        "The read-only observer and model-free sweep never type",
        "- **Protected sessions and waits.**",
    ],
)
def test_each_rule_that_forbids_it_points_at_the_section(rule):
    assert re.search(rf"\*\*{TITLE}\*\* (above|below)", line_with(rule))


def test_the_section_stands_outside_the_api_error_rule():
    assert CONTRACT.index(f"**{TITLE} (issue 1264).**") < CONTRACT.index(
        "**API-error continuation.**"
    )


def test_the_section_claims_no_more_than_the_code_does():
    for words in (
        "before the first key means the session is not touched",
        "can then be left interrupted and not resumed",
        "a row built from a session log alone has no attempt to check",
        "(`expect_silence_min`) is not read and is covered only by the age in P2",
        "a retry wait shown on the screen whose whole length is over 60 seconds stops the job",
        "45 minutes is the longest silence a worker may declare",
        "a message with no single coordinator Run to go to is dropped",
    ):
        assert words in SECTION, words


# Sentences as they read before this change (commit 2e8e3d343e).
BEFORE = (
    "| S12 API-error halt | Terminal API error in the latest completed worker turn AND every S3 "
    "idle-at-prompt condition, with retry/failover completion positively established | L1, then "
    "**API-error continuation** (the same L2 allowance) or L5; no generic L3 text or L4 restart "
    "on this error |",
    "**API-error continuation.** This is the single contract-owned errored-state response for the "
    "in-session coordinator; a playbook points here rather than copying its rule. The read-only "
    "observer and model-free sweep never type, detect this state themselves or acquire a send "
    "verb.",
    "Never send this message to a busy, unknown or person/permission-prompt session, a worker "
    "with a pending ask, a sleeping worker, a person-started session, a settled/replaced attempt "
    "or a blocked/frozen plan.",
    "A timer never proves failover completion.",
)


@pytest.mark.parametrize(
    "sentence", BEFORE, ids=["s12", "intro", "protected", "timing"]
)
def test_the_api_error_rules_keep_their_sentences(sentence):
    assert sentence in CONTRACT


def test_the_two_cases_are_kept_apart():
    assert "neither widens the other" in line_with("**API-error continuation.**")


@pytest.mark.parametrize(
    "path",
    ["commands/coordinator.md", "skills/sc-coordinator-protocol/SKILL.md"],
)
def test_the_coordinator_itself_still_never_interrupts(path):
    text = (SRC / path).read_text(encoding="utf-8")
    (line,) = [t for t in text.splitlines() if "Interrupt a worker" in t]
    assert "The coordinator session itself never interrupts" in line
    assert "`unstick` job" in line and "`~/.claude/WORKER-CONTRACT.md`" in line
    assert "does not repeat the attempt" in line


@pytest.fixture
def lab(tmp_path, monkeypatch):
    built = Lab(tmp_path, monkeypatch)
    built.switch()
    built.tick()  # the first scan only marks
    return built


def test_a_busy_session_that_meets_every_clause_is_acted_on(lab):
    assert outcome(lab.tick()) == "resumed"
    assert lab.term.sent == KEYS


def test_a_session_idle_at_a_prompt_after_an_api_error_is_left_alone(lab):
    """P5 fails: the screen shows no busy status line. That case stays with S12."""
    lab.term.screen = IDLE
    got = lab.tick()
    assert (outcome(got), got.payload["clause"]) == ("not_sent", "screen_not_busy")
    assert lab.term.sent == []
