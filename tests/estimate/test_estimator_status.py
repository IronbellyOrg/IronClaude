"""Task 18: the status document of the claim estimator stays true.

``.dev/estimation/evidence/estimator-status.md`` says what phase 3 (adoption)
delivers, the owner decisions behind the switch and the adoption and the owner
values Clay set. These tests keep it
consistent with the files it describes:

* every key of the constants block of ``refs/estimate.md`` is named in it;
* for every owner key (every key but ``phase``, ``registry_path`` and
  ``table_path``) it states the value in a line of the form
  ``- `<key>`: `<JSON value>` `` and that stated value equals the value the block
  holds now. Requirement R2-2 lets Clay change a value without a code change: when
  he does, the test fails until he updates the document, so the document cannot go
  stale unnoticed;
* every owner value of the shipped block is set (Clay set them on 3 Dec 2026) and
  ``phase`` is 3;
* every decimal number or percentage of the paragraph under
  ``## What the evidence shows about growth with complexity`` is found in
  ``table-report.md`` of the snapshot ``941292874988`` (``TABLE_REPORT``);
* issue 772 and Clay's approval of the route table behind the switch, the
  prospective shadow records adoption does not wait for, the ``backtest`` command
  that is not built and the unverified guard are named;
* each of the seven subcommands of ``superclaude estimate`` is mentioned.

Every test skips when ``.dev/estimation/evidence/`` is absent.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = REPO_ROOT / ".dev" / "estimation" / "evidence"
STATUS = EVIDENCE / "estimator-status.md"
TABLE_REPORT = (
    REPO_ROOT / ".dev" / "estimation" / "dataset" / "941292874988" / "table-report.md"
)
ESTIMATE_MD = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-issue-protocol"
    / "refs"
    / "estimate.md"
)
FIXED_KEYS = {"phase", "registry_path", "table_path"}
SUBCOMMANDS = [
    "survey",
    "acquire",
    "build-dataset",
    "rebuild",
    "table",
    "build-table",
    "collect",
]
GROWTH_HEADING = "## What the evidence shows about growth with complexity"

pytestmark = pytest.mark.skipif(
    not EVIDENCE.is_dir(),
    reason="the evidence folder .dev/estimation/evidence/ is absent",
)


def _status() -> str:
    if not STATUS.is_file():
        pytest.fail(f"{STATUS} does not exist")
    return STATUS.read_text(encoding="utf-8")


def _constants() -> dict:
    """The dict of the one fenced block of refs/estimate.md that holds the constants."""
    lines = ESTIMATE_MD.read_text(encoding="utf-8").splitlines()
    blocks, opened = [], None
    for i, line in enumerate(lines):
        if not line.lstrip().startswith("```"):
            continue
        if opened is None:
            opened = i
        else:
            blocks.append(lines[opened + 1 : i])
            opened = None
    hits = [b for b in blocks if any("estimate_constants" in ln for ln in b)]
    assert len(hits) == 1, f"{len(hits)} fenced blocks hold estimate_constants"
    return json.loads("\n".join(hits[0]))["estimate_constants"]


def _stated_values(text: str) -> dict[str, set[str]]:
    """Every ``- `key`: `value` `` line of the status file, key to the stated values."""
    found: dict[str, set[str]] = {}
    for m in re.finditer(r"^- `(\w+)`: `([^`]*)`", text, re.M):
        found.setdefault(m.group(1), set()).add(m.group(2))
    return found


def _growth_paragraph(text: str) -> str:
    start = text.index(GROWTH_HEADING) + len(GROWTH_HEADING)
    rest = text[start:]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def test_every_key_of_the_constants_block_is_named():
    text = _status()
    missing = [k for k in _constants() if f"`{k}`" not in text]
    assert not missing, (
        f"keys of the constants block not named in the status: {missing}"
    )


def test_every_owner_value_is_stated_and_equals_the_block():
    text = _status()
    stated = _stated_values(text)
    problems = []
    for key, value in _constants().items():
        if key in FIXED_KEYS:
            continue
        shown = json.dumps(value)
        got = stated.get(key)
        if not got:
            problems.append(f"{key}: no line of the form - `{key}`: `{shown}`")
        elif got != {shown}:
            problems.append(
                f"{key}: the status states {sorted(got)}, the block holds {shown}"
            )
    assert not problems, "; ".join(problems)


def test_owner_values_are_set_in_the_shipped_block():
    """Clay set every owner value on 3 Dec 2026 and the adoption commit set phase 3."""
    constants = _constants()
    unset = [k for k, v in constants.items() if k not in FIXED_KEYS and v is None]
    assert not unset, f"owner values still null in the shipped block: {unset}"
    assert constants["phase"] == 3


def test_growth_paragraph_figures_are_found_in_table_report():
    if not TABLE_REPORT.is_file():
        pytest.skip(f"{TABLE_REPORT} is absent")
    paragraph = _growth_paragraph(_status())
    figures = re.findall(r"\d+\.\d+|\d+(?:\.\d+)?%", paragraph)
    assert figures, "the growth paragraph holds no figure to check"
    report = TABLE_REPORT.read_text(encoding="utf-8")
    missing = [f for f in figures if f not in report]
    assert not missing, f"figures not found in table-report.md: {missing}"
    assert "table-report.md" in paragraph


def test_growth_paragraph_does_not_claim_growth_for_every_type():
    paragraph = _growth_paragraph(_status())
    assert "does not show projected time growing with complexity" in paragraph
    assert "Bug" in paragraph and "0.669" in paragraph


def test_blockers_deferred_command_and_unverified_guard_are_named():
    text = _status()
    assert re.search(r"issue 772", text)
    assert re.search(r"route table", text) and re.search(r"Clay's approval", text)
    assert re.search(r"prospective shadow records", text)
    assert "superclaude estimate backtest" in text
    assert re.search(r"guard[^\n]*not verified", text, re.I)


def test_every_cli_subcommand_is_mentioned():
    text = _status()
    missing = [c for c in SUBCOMMANDS if f"`{c}`" not in text]
    assert not missing, f"subcommands not mentioned: {missing}"


def test_status_uses_no_em_dash():
    assert "—" not in _status()
