"""The secret-name and folder lists of iterplan-worker-guard.sh are a copy of the estimator guard's (design section 8, D25).

The block that defines SECRET_GLOBS, EXCLUDED_DIRS and SECRET_DIRS (from `SECRET_GLOBS=(` to the `done` that closes the
`credentials` and `secrets` loop) is compared as text. The estimator guard and its tests stay unchanged; a copy of the new
guard with one entry removed fails the comparison.
"""

from __future__ import annotations

from pathlib import Path

HOOKS = (
    Path(__file__).resolve().parents[2] / "src" / "superclaude" / "hooks" / "scripts"
)
ESTIMATOR = HOOKS / "estimate-agent-guard.sh"
WORKER = HOOKS / "iterplan-worker-guard.sh"


def lists_block(text: str) -> str:
    start = text.find("SECRET_GLOBS=(")
    loop = text.find("for _base in credentials secrets; do", max(start, 0))
    if (
        start < 0 or loop < 0
    ):  # a copy that lost its list or its loop has no block to compare: it cannot equal the estimator's
        return "<no block>"
    end = text.index("\ndone\n", loop) + len("\ndone")
    return text[start:end]


def test_the_two_guards_carry_the_same_lists_as_text():
    est, new = lists_block(ESTIMATOR.read_text()), lists_block(WORKER.read_text())
    assert est == new
    for name in (
        "SECRET_GLOBS=(",
        "EXCLUDED_DIRS=(",
        "SECRET_DIRS=(",
        "for _base in credentials secrets",
    ):
        assert name in new


def test_a_copy_with_one_entry_removed_fails_the_comparison():
    est = lists_block(ESTIMATOR.read_text())
    original = WORKER.read_text()
    for entry in (
        "'*.pem'",
        "'.npmrc'",
        ".kube",
        ".git",
        "'auth.json'",
        "credentials secrets",
    ):
        assert entry in original, entry
        broken = original.replace(entry, "", 1)
        assert lists_block(broken) != est, entry


def test_the_block_is_not_empty_and_both_guards_use_it_in_the_name_scan():
    text = WORKER.read_text()
    assert len(lists_block(text).splitlines()) > 15
    assert (
        text.count('"${SECRET_GLOBS[@]}"') == 2
    )  # secret_name and the folder scan, as in the estimator guard
