"""Issue 900, Task 10: the approvers lists and CODEOWNERS that live in this repository.

The watcher reads ``.github/issue-watch-approvers/<project>.txt`` from the trusted branch;
``.github/CODEOWNERS`` makes a change to that folder, and to CODEOWNERS itself, need the code
owner's review. The helpers below judge a text, so the tests can show that they fail on a
bad list line or a missing CODEOWNERS line as well as pass on the real files.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from superclaude.cli.issue_watch import cycle

ROOT = Path(__file__).resolve().parents[2]
LIST_DIR = ROOT / ".github" / "issue-watch-approvers"
CODEOWNERS = ROOT / ".github" / "CODEOWNERS"

EXPECTED = {
    "IronClaude.txt": frozenset({193966884, 254764696, 7361222}),
    "Coder.txt": frozenset({193966884, 7361222}),
    "GFxAI.txt": frozenset({193966884, 254764696, 7361222}),
    # no ids on purpose: only maintain and admin holders of the project approve
    "Ironeye.txt": frozenset(),
}
OWNER_LINES = (
    "/.github/issue-watch-approvers/ @ironbelly",  # the list folder
    "/.github/CODEOWNERS @ironbelly",  # CODEOWNERS itself
)


def list_problems(data: bytes, expected: frozenset[int]) -> list[str]:
    """What is wrong with the list file ``data``: bad text, or ids other than ``expected``."""
    try:
        ids = cycle.parse_approvers(data, allow_empty=not expected)
    except cycle.ConfigError as exc:
        return [f"{exc.reason}: {exc.detail}"]
    return (
        [] if ids == expected else [f"ids {sorted(ids)} differ from {sorted(expected)}"]
    )


def codeowners_problems(text: str) -> list[str]:
    """The owner lines that ``text`` lacks; comment and blank lines are ignored."""
    lines = {ln.strip() for ln in text.splitlines() if ln.strip() and ln[0] != "#"}
    return [f"missing line: {want}" for want in OWNER_LINES if want not in lines]


def test_the_folder_holds_exactly_the_expected_lists__issue900() -> None:
    assert sorted(p.name for p in LIST_DIR.iterdir()) == sorted(EXPECTED)


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_each_list_parses_to_its_expected_ids__issue900(name: str) -> None:
    data = (LIST_DIR / name).read_bytes()
    assert list_problems(data, EXPECTED[name]) == []


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_each_list_is_one_header_line_then_one_id_per_line__issue900(name: str) -> None:
    lines = (LIST_DIR / name).read_text(encoding="utf-8").splitlines()
    assert lines[0].startswith("#")
    assert all(ln.isdigit() for ln in lines[1:]) and len(lines) - 1 == len(
        EXPECTED[name]
    )


def test_the_owner_account_is_in_every_list_with_ids__issue900() -> None:
    assert all(7361222 in ids for ids in EXPECTED.values() if ids)


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_a_line_that_is_not_an_account_id_fails_the_check__issue900(name: str) -> None:
    data = (LIST_DIR / name).read_bytes()
    for bad in (b"octocat\n", b"12 34\n", b"0123\n"):
        assert list_problems(data + bad, EXPECTED[name]), bad
    assert list_problems(data + b"99\n", EXPECTED[name])  # a stray id fails too


def test_codeowners_names_the_list_folder_and_itself__issue900() -> None:
    assert codeowners_problems(CODEOWNERS.read_text(encoding="utf-8")) == []


@pytest.mark.parametrize("dropped", OWNER_LINES)
def test_removing_either_codeowners_line_fails_the_check__issue900(
    dropped: str,
) -> None:
    text = CODEOWNERS.read_text(encoding="utf-8")
    kept = "\n".join(ln for ln in text.splitlines() if ln.strip() != dropped)
    assert codeowners_problems(kept) == [f"missing line: {dropped}"]
    assert codeowners_problems("") != []
