"""The same security checks run at every scoring step (issue 612).

These are checks on the text of the skill and its diagnosability reference. No test
can show that the model follows them.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "src/superclaude/skills/sc-troubleshoot-protocol"
SKILL = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
AUDIT = (SKILL_DIR / "refs/diagnosability-audit.md").read_text(encoding="utf-8")

SECURITY_TYPE = (
    "flags_context=<wave 0 parsed flags, except that `--type` is `security` when "
    "`security` is in check types, else the run's type>"
)


def _section(start: str, end: str) -> str:
    begin = SKILL.index(start)
    return SKILL[begin : SKILL.index(end, begin)]


def test_wave0_defines_check_types() -> None:
    wave = _section("### Wave 0:", "### Wave 1:")
    assert (
        "**Check types** are the run's type and, when the preflight status was "
        "`answered` or `abstained`, `list_type` too."
    ) in wave
    assert "Every existing rule that tests the type fires when either one" in wave
    assert "`--type X` in any check means X is in check types." in wave


def test_both_calibration_calls_pass_the_security_type() -> None:
    calls = re.findall(r"flags_context=<[^>]*>", SKILL)
    assert calls == [SECURITY_TYPE, SECURITY_TYPE]
    tier1 = _section("2. **Calibrate confidence (independently)**", "- **Fallback**")
    tier2 = _section("3.5. **Calibrate each card independently**", "4. **Distill")
    assert SECURITY_TYPE in tier1
    assert SECURITY_TYPE in tier2


def test_the_fallback_and_the_retry_use_the_same_inputs() -> None:
    assert "with the same inputs the spawn would have received" in SKILL
    assert "`Task` once with the same inputs" in SKILL


def test_the_diagnosability_rules_read_check_types() -> None:
    assert (
        "| `performance` is in check types OR (`test` is in check types with "
        "intermittent/flaky keyword) | Wave 0 parse | +1 (once) |"
    ) in AUDIT
    assert (
        "| `security` is in check types | Wave 0 parse | "
        "**Always non-trivial (override)** |"
    ) in AUDIT
    assert "- Score 2+ OR `security` is in check types: `non-trivial`" in AUDIT
    assert "any run where `security` is in check types (override)" in AUDIT
    assert "--type security" not in AUDIT


def test_security_in_check_types_always_starts_the_specialist() -> None:
    wave = _section("**Lens selection**", "**Steps**:")
    assert (
        "When `security` is in check types, `security-engineer` is always started, "
        "whatever Jev answered or if it abstained: add it as a fourth specialist "
        "when the run type's row does not hold it."
    ) in wave


def test_security_words_use_the_union_of_the_two_rows() -> None:
    wave = _section("**Lens selection**", "**Steps**:")
    assert (
        "When `security_words` is `yes` and `security` is not in check types (an "
        "unclear report, such as a leak), draw the specialists from the union of "
        "the run type's row and the `security` row, as for an unset type"
    ) in wave
    assert "The cap stays four." in wave
