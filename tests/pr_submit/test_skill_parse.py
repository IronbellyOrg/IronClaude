"""Skill flag/parse tests (spec FR-1.1/FR-1.2/FR-1.6/FR-1.7).

T-101 `--monitor` choices {0,1,2,3} (argparse); T-102 `--max-rounds` default=4,
hard cap=6, reject >6; T-103 no `--monitor` → armed at default L3; T-111 `--poll-interval 10`
→ reject "minimum is 30 seconds"; T-112 `--timeout 60` honored; T-113 `--resume`
captured (full JSONL state rebuild is exercised by test_crash_recovery).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from superclaude.pr_submit.fsm import (
    DEFAULT_CONFLICT_MAX_TIER,
    DEFAULT_MAX_ROUNDS,
    DEFAULT_MERGE_GUARD,
    DEFAULT_MONITOR,
    DEFAULT_TIMEOUT,
    POLL_INTERVAL_ERROR,
    SkillArgs,
    parse_args,
)


@pytest.mark.parametrize("ordinal", [0, 1, 2, 3])
def test_t101_monitor_choices_valid(ordinal):
    """T-101: `--monitor` accepts each of {0,1,2,3}."""
    args = parse_args(["--monitor", str(ordinal)])
    assert args.monitor == ordinal


def test_t101_monitor_choice_invalid_rejected():
    """T-101: `--monitor 4` is rejected by argparse (choices validation)."""
    with pytest.raises(SystemExit):
        parse_args(["--monitor", "4"])


def test_t102_max_rounds_default_and_cap():
    """T-102: `--max-rounds` default=4, cap=6 accepted, >6 rejected (issue 1102)."""
    assert parse_args([]).max_rounds == DEFAULT_MAX_ROUNDS == 4
    assert parse_args(["--max-rounds", "5"]).max_rounds == 5
    assert parse_args(["--max-rounds", "6"]).max_rounds == 6
    with pytest.raises(ValueError, match=r"^--max-rounds hard cap is 6$"):
        parse_args(["--max-rounds", "7"])


def test_t_max_rounds_zero_allowed():
    """EC-8: `--max-rounds 0` is a VALID 'monitor but never remediate' config via the CLI.

    The core (`run_skill` with `RunConfig(max_rounds=0)`) already honors EC-8 (gate
    `0 >= 0` True → HALT before any fix, zero rounds; see
    test_ec8_max_rounds_zero_never_remediates). This guards that the documented CLI
    surface ALSO accepts 0 — only NEGATIVE values are rejected.
    """
    assert parse_args(["--max-rounds", "0"]).max_rounds == 0
    # A negative value is still rejected.
    with pytest.raises(ValueError):
        parse_args(["--max-rounds", "-1"])


def test_t103_default_monitor_three_armed():
    """T-103: with no `--monitor`, the default is 3 and the monitor IS armed."""
    args = parse_args([])
    assert args.monitor == DEFAULT_MONITOR == 3
    assert args.armed is True


def test_explicit_monitor_zero_not_armed():
    """Explicit `--monitor 0` still preserves the open-only, not-armed path."""
    args = parse_args(["--monitor", "0"])
    assert args.monitor == 0
    assert args.armed is False


def test_t111_poll_interval_below_30_rejected():
    """T-111: `--poll-interval 10` is rejected with the exact 'minimum is 30 seconds' message."""
    with pytest.raises(ValueError) as exc:
        parse_args(["--poll-interval", "10"])
    assert POLL_INTERVAL_ERROR in str(exc.value)
    assert "minimum is 30 seconds" in str(exc.value)
    # The boundary value 30 is accepted.
    assert parse_args(["--poll-interval", "30"]).poll_interval == 30


def test_t112_timeout_honored():
    """T-112: `--timeout 60` is honored; the default is 600s."""
    assert parse_args(["--timeout", "60"]).timeout == 60
    assert parse_args([]).timeout == DEFAULT_TIMEOUT == 600


def test_t113_resume_path_captured():
    """T-113: `--resume <path>` is captured (state rebuild covered by test_crash_recovery)."""
    args = parse_args(["--resume", "/abs/monitor-run-42.jsonl"])
    assert args.resume == "/abs/monitor-run-42.jsonl"
    assert parse_args([]).resume is None


def test_pr_attaches_to_existing_pr():
    """`--pr <N>` attaches to an existing PR (the form `reflect contract-status` prints)."""
    assert parse_args(["--monitor", "3", "--pr", "42"]).pr == 42
    assert parse_args([]).pr is None
    with pytest.raises(ValueError):
        parse_args(["--pr", "0"])


def test_yes_flag_removed():
    """`--yes` never did anything and is no longer accepted."""
    with pytest.raises(SystemExit):
        parse_args(["--yes"])


def test_conflict_max_tier_default_and_bounds():
    """Issue #305: `--conflict-max-tier` defaults to 0 (Tier 1 is opt-in, PR #378
    finding C5), accepts 0-2, rejects 3 and non-ints."""
    assert parse_args([]).conflict_max_tier == DEFAULT_CONFLICT_MAX_TIER == 0
    assert SkillArgs().conflict_max_tier == 0
    for tier in (0, 1, 2):
        assert parse_args(["--conflict-max-tier", str(tier)]).conflict_max_tier == tier
    for bad in ("3", "x"):
        with pytest.raises(SystemExit):
            parse_args(["--conflict-max-tier", bad])


def test_merge_guard_default_and_choices():
    """Issue #375: `--merge-guard` defaults to `draft`, accepts `draft` and `off`
    at any `--monitor` ordinal, and rejects every other value."""
    assert parse_args([]).merge_guard == DEFAULT_MERGE_GUARD == "draft"
    assert SkillArgs().merge_guard == "draft"
    assert parse_args(["--merge-guard", "off"]).merge_guard == "off"
    assert parse_args(["--merge-guard", "draft"]).merge_guard == "draft"
    for ordinal in (0, 1, 2, 3):
        args = parse_args(["--monitor", str(ordinal), "--merge-guard", "off"])
        assert (args.monitor, args.merge_guard) == (ordinal, "off")
    for bad in ("label", "on", "", "OFF"):
        with pytest.raises(SystemExit):
            parse_args(["--merge-guard", bad])
    with pytest.raises(SystemExit):
        parse_args(["--merge-guard"])


def test_frozen_head_default_off():
    """Issue 1276: `--frozen-head` is off by default and leaves every other default
    (monitor 3, conflict tier 0) alone."""
    assert parse_args([]).frozen_head is False
    assert SkillArgs().frozen_head is False
    args = parse_args([])
    assert (args.monitor, args.conflict_max_tier) == (DEFAULT_MONITOR, 0)


@pytest.mark.parametrize(("requested", "effective"), [(3, 1), (2, 1), (1, 1), (0, 0)])
def test_frozen_head_clamps_monitor_to_one(requested, effective):
    """Issue 1276: a requested level 3, 2 or 1 becomes 1 and level 0 stays 0; the
    returned arguments keep `frozen_head` True."""
    args = parse_args(["--monitor", str(requested), "--frozen-head"])
    assert (args.monitor, args.frozen_head) == (effective, True)
    # no --monitor means the default level 3, which the flag also clamps to 1
    assert parse_args(["--frozen-head"]).monitor == 1


@pytest.mark.parametrize("tier", [0, 1, 2])
def test_frozen_head_forces_conflict_tier_zero(tier):
    """Issue 1276: a requested conflict tier is forced to 0 when frozen, and left
    alone when the flag is absent."""
    frozen = parse_args(["--frozen-head", "--conflict-max-tier", str(tier)])
    assert frozen.conflict_max_tier == 0
    assert parse_args(["--conflict-max-tier", str(tier)]).conflict_max_tier == tier


def test_frozen_head_takes_no_value():
    """Issue 1276: the flag is a switch. Plain `--frozen-head` must parse and give True
    (this part fails when the flag does not exist); a value is rejected."""
    assert parse_args(["--frozen-head"]).frozen_head is True
    for bad in (["--frozen-head", "x"], ["--frozen-head=1"], ["--frozen-head=true"]):
        with pytest.raises(SystemExit):
            parse_args(bad)


def test_wave_7_states_the_final_medium_fix():
    """Issue 2103: the Wave 7 final-fix bullet names its helpers and restart rules."""
    skill = (
        Path(__file__).resolve().parents[2]
        / "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md"
    ).read_text(encoding="utf-8")
    bullet = next(
        line
        for line in skill.splitlines()
        if line.startswith("- **Wave 7 final Medium fix")
    )
    for phrase in (
        "final_fix_findings",
        "final_fix_report",
        "Never post a re-trigger",
        "Replies and resolves wait for `final_fix_landed`",
        "First collect every unresolved finding of the run (this round's, earlier ones "
        "and any a cut deferred), then run Waves 2 and 3",
        "when one round is left",
        "no question to the user",
    ):
        assert phrase in bullet, phrase
