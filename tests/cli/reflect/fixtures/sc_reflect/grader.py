"""Test-owned YAML-count assertion, extracted from the sc-reflect eval grader.

Only the function exercised by test_grader_yaml_root.py is retained. See README.md
for provenance. This is a fixture, not the shipped reflect reviewer or scorer.
"""

from pathlib import Path

import yaml


def check_yaml_list_len_eq(assertion: dict, base_dir: Path) -> tuple[bool, str]:
    target = base_dir / assertion["target"]
    if not target.exists():
        return False, f"YAML file missing: {assertion['target']}"
    data = yaml.safe_load(target.read_text(encoding="utf-8"))
    if data is not None and not isinstance(data, dict):
        return False, (
            f"YAML root at {assertion['target']} is not a mapping "
            f"(got {type(data).__name__})"
        )
    data = data or {}
    list_field = assertion["list_field"]
    count_field = assertion["count_field"]
    items = data.get(list_field)
    if not isinstance(items, list):
        return False, f"{list_field!r} is not a list (got {type(items).__name__})"
    try:
        expected = int(data[count_field])
    except KeyError:
        return False, f"count field {count_field!r} missing"
    except (TypeError, ValueError):
        return (
            False,
            f"count field {count_field!r} not an integer: {data.get(count_field)!r}",
        )
    actual = len(items)
    if actual == expected:
        return True, f"len({list_field}) == {count_field} == {actual}"
    return False, f"len({list_field})={actual}, {count_field}={expected}"
