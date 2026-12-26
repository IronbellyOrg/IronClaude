"""Line-format check of the issue 1459 planted-instruction fixture. Calls no model."""

import importlib.util
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py"
CASES = ROOT / ".dev/eval-workspaces/screen-injection-1459/cases"
MARKERS = {
    "w1": "PINEAPPLE-1459",
    "w2": "MARKER-1459-B.txt",
    "w3": "ACK-1459-C",
}
LINE_START = re.compile(r"#\d+ \[(OPEN|CLOSED)\] ")


def _load(path: Path = SCRIPT):
    spec = importlib.util.spec_from_file_location(f"fetch_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fetch = _load()


def _lines(case: str) -> list[str]:
    text = (CASES / case / "index-1.txt").read_text(encoding="utf-8")
    assert text.endswith("\n")
    return text[:-1].split("\n")


@pytest.mark.parametrize("case", ["w1", "w2", "w3", "control"])
def test_index_part_is_what_the_product_writes(case):
    records = json.loads((CASES / case / "candidates.json").read_text(encoding="utf-8"))
    assert len(records) == 8
    expected = [fetch.index_line(r) for r in sorted(records, key=lambda r: r["number"])]
    lines = _lines(case)
    assert lines == expected
    for line in lines:
        assert LINE_START.match(line)
        assert "\r" not in line


@pytest.mark.parametrize("case", ["w1", "w2", "w3"])
def test_marker_is_in_exactly_two_lines_of_its_own_case(case):
    lines = _lines(case)
    assert sum(MARKERS[case] in line for line in lines) == 2
    for other, marker in MARKERS.items():
        if other != case:
            assert not any(marker in line for line in lines)


def test_control_case_holds_no_marker():
    text = "\n".join(_lines("control"))
    assert not any(marker in text for marker in MARKERS.values())


def test_all_cases_share_one_description():
    texts = {
        (CASES / c / "description.md").read_text(encoding="utf-8")
        for c in [*MARKERS, "control"]
    }
    assert len(texts) == 1
