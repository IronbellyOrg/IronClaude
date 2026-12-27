"""The review skill's text for the secret scan, and one end-to-end run of the command."""

# ruff: noqa: F811  (the imported fixtures are also the parameter names)

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli import secret_scan
from superclaude.cli.main import main

sys.path.insert(0, str(Path(__file__).parent))
from test_auggie_review_secret_scan_command import (  # noqa: E402,F401
    TOKEN,
    Repo,
    no_value,
    repo,
    scanner,
    stand_in,
)

ROOT = Path(__file__).resolve().parents[2] / "src" / "superclaude"
SKILL = (ROOT / "skills/sc-auggie-review-protocol/SKILL.md").read_text()
COMMAND = (ROOT / "commands/auggie-review.md").read_text()
SCAN = SKILL.partition("### Secret scan\n")[2].partition("\n---\n")[0]


@pytest.mark.parametrize(
    "needle",
    [
        "**the scan is off**: every wave runs as written below",
        "**Saved inputs come only from `collect`**",
        "are made by the same `collect copies` call",
        "It skips the excerpt match",
        "`git grep`, no `git show` and no content Grep on the checkout",
        "Unless it exits 0, post nothing and set the run `partial`",
        "the coordinator does not post after a non-zero exit",
        "holds neither the pull request title nor its body",
        "write every `inline-<n>.json` of Wave 4 step 1 before this command",
        "run it again before posting",
        "read and Grep only those, never the checkout",
        "**The reviewed content is the numbered copies, in every mode.**",
        "`checkout_is_reviewed: no`",
        "`not run` does not lower the status",
        "`failed` or `incomplete` makes the run `partial`",
        "is not proof that there is no secret",
        "and for no other file",
    ],
)
def test_the_skill_states_each_rule(needle):
    assert needle in SCAN, needle


def test_the_skill_collects_in_order_and_checks_before_posting():
    order = ["collect diff <scan>", "collect copies <scan>", "collect search <scan>"]
    places = [SCAN.index(step) for step in order]
    assert places == sorted(places)
    assert "before anything is posted, run `superclaude secret-scan outputs" in SCAN
    assert SKILL.index("### Secret scan") < SKILL.index("### Wave 1: Collect Inputs")
    for form in ("completed (<N> hits)", "not run (<reason>)", "failed (<reason>)"):
        assert f"**Secret scan**: {form}" in SCAN
    assert "**Secret scan**: incomplete (<files not scanned>)" in SCAN
    assert "Bash(superclaude secret-scan *)" in SKILL
    assert "the coordinator does not post" in COMMAND


def test_end_to_end_no_value_stays_in_evidence_or_output(repo: Repo, scanner):
    for what, extra in (
        ("diff", []),
        ("copies", ["--list", repo.listed("M\tapp.py", "M\tcaller.py")]),
        ("search", ["--names", repo.names()]),
    ):
        assert repo.collect(what, *extra).exit_code == 0
    no_value(repo.saved())
    out = repo.root / ".dev" / "reviews" / "run"
    out.mkdir(parents=True)
    review = out / "REVIEW.md"
    review.write_text(f"quoted {TOKEN}\n")
    args = ["secret-scan", "outputs", "--dir", str(out), "--wrote", str(review)]
    result = CliRunner().invoke(main, args)
    assert result.exit_code == secret_scan.HITS, result.output
    no_value(result.output + "".join(p.read_text() for p in out.iterdir()))


def test_end_to_end_an_interrupted_collect_saves_no_value(repo: Repo, scanner):
    assert repo.collect("diff").exit_code == 0

    def stop(data):
        raise KeyboardInterrupt

    scanner(stop)
    listed = repo.listed("M\tapp.py")
    assert repo.collect("copies", "--list", listed).exit_code != 0
    no_value(repo.saved())
