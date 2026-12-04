"""R2-F4 (PR#199 round-2): the sc-reflect eval grader's YAML-root guard.

``check_yaml_list_len_eq`` must check the raw YAML root before coalescing a
missing document to ``{}``. Otherwise an empty list becomes ``{}`` and misses the
"not a mapping" diagnostic. Both empty and nonempty lists are covered.

The test-owned fixture retains the exercised assertion from the standalone
development grader. Loading this small fixture by path requires no historical
eval workspace and makes no claim about live reviewer scoring.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest

# The exercised grader subset is test-owned, not an archived eval workspace.
_GRADER_PATH = Path(__file__).parent / "fixtures" / "sc_reflect" / "grader.py"


def _load_grader() -> ModuleType:
    """Load the standalone grader.py by path (it is not an importable package)."""
    spec = importlib.util.spec_from_file_location("sc_reflect_grader", _GRADER_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("document", ["- a\n- b\n", "[]\n"])
def test_r2f4_check_yaml_list_len_eq_rejects_list_root(
    tmp_path: Path, document: str
) -> None:
    """A list-rooted YAML document is reported as a non-mapping root, not 'field missing'."""
    grader = _load_grader()

    target_name = "list_root.yaml"
    (tmp_path / target_name).write_text(document, encoding="utf-8")

    result = grader.check_yaml_list_len_eq(
        {"target": target_name, "list_field": "items", "count_field": "count"},
        tmp_path,
    )

    # Real (False, "...") contract: a 2-tuple whose first element is False and whose
    # message names the non-mapping root and the offending type.
    assert isinstance(result, tuple) and len(result) == 2
    ok, message = result
    assert ok is False
    assert "is not a mapping" in message
    assert "got list" in message
