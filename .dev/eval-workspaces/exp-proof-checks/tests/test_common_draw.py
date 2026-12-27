import json
from pathlib import Path

import common
import pytest

from superclaude.cli.review.decide.eval.runner_env import seeded

SHARED = Path(common.__file__).parent / "rules" / "shared.json"
IDS = [f"case-{i}" for i in range(20)]
RULE = {"scored": 5, "pilot": 3}


def test_draw_is_the_seeded_order_whatever_the_input_order():
    first = common.draw("weaker_tests", IDS, RULE)
    assert first == common.draw("weaker_tests", IDS[::-1], RULE)
    assert [len(first[k]) for k in ("scored", "pilot", "reserve")] == [5, 3, 12]
    joined = first["scored"] + first["pilot"] + first["reserve"]
    assert joined == seeded("1672-weaker_tests", IDS)
    assert len(set(joined)) == len(IDS)


@pytest.mark.parametrize("ids, rule", [([], RULE), (IDS, {"pilot": 1}), (IDS, {"scored": 1})])
def test_draw_refuses_bad_input(ids, rule):
    with pytest.raises(ValueError):
        common.draw("weaker_tests", ids, rule)


def test_shared_rule_values():
    assert json.loads(SHARED.read_text()) == {
        "base_commit": "a4953a948d", "seed": "1672", "problems_min": 3,
        "false_alarm_max_percent": 10, "unread_max_percent": 10, "left_out_max_percent": 10,
        "readers": {
            "first": "claude-sonnet-5-6", "second": "gpt-6-luna", "third": "muse-ember-1.1",
            "stand_in": "claude-haiku-5-5", "flags_per_packet": 6, "controls_per_packet": 2,
            "calls_max": 40, "usd_max": 10,
        },
    }


def _value_names():
    data = json.loads(SHARED.read_text())
    return [k for k in data if k != "readers"] + [f"readers.{k}" for k in data["readers"]]


@pytest.mark.parametrize("name", _value_names())
def test_each_missing_shared_value_is_named(tmp_path, name):
    data = json.loads(SHARED.read_text())
    *head, last = name.split(".")
    del (data[head[0]] if head else data)[last]
    path = tmp_path / "shared.json"
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match=name):
        common.load_rule(path)
