"""Text-agreement test for the coordinator-owned handoff (issue 949, plan Task 18).

Enforcement type: STATIC (installed primitive text). The claim reference, the
skill overview and the worker contract must all say the same thing: after a
claim at level `worktree` or `full`, the claim writes a handoff and the
coordinator starts the one work agent with `worker-start`. The checks are plain
functions over the three texts, so the mutation tests below can run them on
altered copies held in memory (the real files are never written).
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
CLAIM = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/claim.md"
SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol/SKILL.md"
CONTRACT = ROOT / "src/superclaude/core/WORKER-CONTRACT.md"

STEP_WORDS = [
    "discover",
    "validate",
    "eligibility",
    "count",
    "retire",
    "enforce",
    "intent",
    "start",
    "read back",
    "verify",
]


def _section(text: str, start: str, end: str) -> str:
    a = text.index(start)
    return text[a : text.index(end, a + len(start))]


def _duty(contract: str) -> str:
    return _section(contract, "- **Handoff duty", "- **Closure clause")


def _steps(contract: str) -> dict[int, tuple[str, str]]:
    """Return {n: (label, body)} for the steps H1..Hn, in the order written."""
    duty = _duty(contract)
    marks = list(re.finditer(r"^\s+\d+\. \*\*H(\d+) ([^*]+?)\.\*\*", duty, re.M))
    steps: dict[int, tuple[str, str]] = {}
    order = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(duty)
        n = int(m.group(1))
        order.append(n)
        steps[n] = (m.group(2).lower(), duty[m.end() : end])
    assert order == list(range(1, 11)), f"steps H1..H10 not in order: {order}"
    return steps


def check_texts(claim: str, skill: str, contract: str) -> None:
    # Coordinator starts the work agent, in all three files.
    assert "The claim starts no agent for them" in claim
    assert (
        "starts the only work agent in the issue worktree with `worker-start`" in claim
    )
    assert "which starts the one work agent there with `worker-start`" in skill
    assert (
        "the coordinator, not the claim, starts the work agent at the chosen level"
        in skill
    )
    assert "are started by the coordinator through the Handoff duty" in contract
    assert "A claim at one of these levels starts no agent" in contract
    for old in (
        "launches an agent in it",
        "launch one agent there",
        "launch one agent in it",
        "Wave 8, launch",
        "Wave 8: launch",
        "The coordinator starts a worker only for a `none` claim",
        "starts no worker for levels",
    ):
        for name, text in (("claim", claim), ("skill", skill), ("contract", contract)):
            assert old not in text, f"{name} still says {old!r}"

    # claim.md Wave 8 writes the handoff and never launches.
    wave8 = _section(claim, "## Wave 8", "## Final output")
    assert wave8.startswith("## Wave 8: handoff")
    assert "handoff-create" in wave8
    assert "orca agent launch" not in claim
    assert 'orca_worktree.py" launch --number' not in wave8
    assert "It never starts an agent" in wave8

    # Contract: Handoff duty order H1..H10.
    steps = _steps(contract)
    for n, word in enumerate(STEP_WORDS, start=1):
        assert word in steps[n][0], f"H{n} is {steps[n][0]!r}, want {word!r}"
    duty = _duty(contract)
    assert "run `worker-start --worktree" in steps[8][1]
    assert "worker-start" in duty

    # H2: hash comparison with the file on disk; mismatch starts nothing.
    h2 = steps[2][1]
    assert "Each `inputs` hash must equal the sha256 of the file now on disk" in h2
    assert re.search(r"hash mismatch.{0,120}nothing starts", h2, re.S)

    # adopt-create appears only in H6, and H6 names no full-submit refusal.
    assert "adopt-create" not in steps[1][1] + steps[2][1] + steps[4][1] + steps[5][1]
    assert "`adopt-create`" in steps[6][1]
    assert "full-submit" not in steps[6][1]

    # H4: the Dispatch the coordinator itself started is not a foreign agent.
    h4 = steps[4][1]
    assert "Recovery exception" in h4
    assert "this handoff's own Dispatch" in h4
    assert "is not foreign" in h4
    assert "`blocked:foreign-agent` applies only to other agents" in h4

    # H7: handoff-mark creates the start intent; pending once per intent.
    h7 = steps[7][1]
    assert "`handoff-mark --to start-reserved" in h7
    assert "creates the start-intent file itself" in h7
    assert "never called twice for one start intent" in h7
    assert "never closes a terminal whose handle is unrecorded" in contract

    # Run id comes from Orca.
    assert "The Run id always comes from Orca" in contract


def check_no_src_path(*texts: str) -> None:
    for text in texts:
        assert "src/superclaude" not in text


def _read() -> tuple[str, str, str]:
    return (
        CLAIM.read_text(encoding="utf-8"),
        SKILL.read_text(encoding="utf-8"),
        CONTRACT.read_text(encoding="utf-8"),
    )


def test_the_three_files_agree_on_the_coordinator_handoff() -> None:
    check_texts(*_read())


def test_no_installed_file_names_a_src_superclaude_path() -> None:
    check_no_src_path(*_read())


# --- mutation proof: every mutation is applied to an in-memory copy -----------


def _sub(text: str, old: str, new: str) -> str:
    assert old in text, f"mutation anchor missing: {old!r}"
    return text.replace(old, new, 1)


def _swap_lines(text: str, first: str, second: str) -> str:
    lines = text.split("\n")
    i = next(k for k, ln in enumerate(lines) if first in ln)
    j = next(k for k, ln in enumerate(lines) if second in ln)
    lines[i], lines[j] = lines[j], lines[i]
    return "\n".join(lines)


MUTATIONS = {
    "claim-old-wording": lambda c, s, w: (
        _sub(c, "The claim starts no agent for them", "The claim launches the agent"),
        s,
        w,
    ),
    "skill-old-wording": lambda c, s, w: (
        c,
        _sub(
            s,
            "which starts the one work agent there with `worker-start`",
            "and launch one agent there",
        ),
        w,
    ),
    "contract-old-wording": lambda c, s, w: (
        c,
        s,
        _sub(
            w,
            "A claim at one of these levels starts no agent",
            "The coordinator starts a worker only for a `none` claim",
        ),
    ),
    "claim-orca-agent-launch": lambda c, s, w: (
        _sub(c, "It never starts an agent", "It runs orca agent launch"),
        s,
        w,
    ),
    "reorder-steps": lambda c, s, w: (
        c,
        s,
        _swap_lines(w, "**H4 Count agents.**", "**H5 Retire the claim session.**"),
    ),
    "h2-loses-hash-comparison": lambda c, s, w: (
        c,
        s,
        _sub(
            w,
            "Each `inputs` hash must equal the sha256 of the file now on disk",
            "Each `inputs` hash is recorded",
        ),
    ),
    "h7-loses-intent-creator": lambda c, s, w: (
        c,
        s,
        _sub(w, "creates the start-intent file itself", "may create a file"),
    ),
}


@pytest.mark.parametrize("name", sorted(MUTATIONS))
def test_a_mutated_text_fails_the_agreement_check(name: str) -> None:
    claim, skill, contract = MUTATIONS[name](*_read())
    with pytest.raises(AssertionError):
        check_texts(claim, skill, contract)


# --- issue 1626 (plan Task 12): the adoption row has rounds; H4, H6 and H9 say how --------

_OLD_H6_WORDS = (
    "nothing retires it",
    "this feature does not change that key",
    # the first plan's wrong sentence: an old terminal of the row's own Dispatch is not foreign
    "is a foreign agent under H4, so the retry is reported as blocked",
    # typed by a person, the explicit round only reserves it and no worker starts
    "by typing `adopt-create --round <n>` by hand",
    "the coordinator never passes `--round`",
    # issue 1678: the record is in the adoption row, not in a separate file
    "round-approvals.md",
)

_ROUND_PINS = {
    4: (
        "a not-yet-`settled` adoption row for it exists",
        "`adopt-mark --state settled`, then `handoff-mark --to settled`, under the conditions of H10",
        "`blocked:foreign-agent` applies only to other agents",
    ),
    6: (
        "The adoption row is keyed by issue, stage and round.",
        "A new attempt after a `settled` round opens the next round",
        "`round-unsettled` and `bad-round`",
        "`adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`",
        "opens at most 3 rounds of one issue and stage: the fourth is refused as `round-limit`",
        "counted from the adoption rows only and never from the claim files or their times",
        "does the coordinator run `adopt-create --round <n>`",
        "a worker's message or another session's message, a relay included, is never that yes",
        "records the quoted words, their date and their source with the adoption",
        "the person's quoted words, their date and their source as `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`",
        "the adoption row stores all three",
        "refused as `approval-missing` and writes nothing",
        "One yes opens one round.",
        "and retry `adopt-create` once",
        "H4 sends the new handoff to H9",
        "the handoff ends `blocked:foreign-agent`",
    ),
    9: (
        "names this Dispatch as `started` or `settled`",
        "resolve it by reading `worker-list`",
    ),
}


def check_round_text(contract: str) -> None:
    steps = _steps(contract)
    for n, phrases in _ROUND_PINS.items():
        for phrase in phrases:
            assert phrase in steps[n][1], f"H{n} lost {phrase!r}"
    for old in _OLD_H6_WORDS:
        assert old not in contract, f"the contract still says {old!r}"
    # the two cases of the diversion are in H6 only, and H4 gets no adopt-create text
    assert "Case 1:" in steps[6][1] and "Case 2:" in steps[6][1]
    assert "`adopt-create`" not in steps[4][1]
    assert "full-submit" not in steps[6][1]


def test_the_contract_says_how_the_round_rule_works_in_h4_h6_and_h9() -> None:
    check_round_text(_read()[2])


@pytest.mark.parametrize(
    ("n", "phrase"), [(n, p) for n, ps in _ROUND_PINS.items() for p in ps]
)
def test_losing_a_round_phrase_fails_the_round_check(n: int, phrase: str) -> None:
    contract = _read()[2]
    step = _steps(contract)[n][1]
    assert phrase in step
    # delete the phrase in its own step: another bullet may repeat it
    with pytest.raises(AssertionError):
        check_round_text(contract.replace(step, step.replace(phrase, "", 1), 1))


@pytest.mark.parametrize("old", _OLD_H6_WORDS)
def test_putting_an_old_h6_sentence_back_fails_the_round_check(old: str) -> None:
    contract = _read()[2]
    with pytest.raises(AssertionError):
        check_round_text(contract + "\n" + old)
