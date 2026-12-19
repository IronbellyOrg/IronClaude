"""The team file loader."""

import json

import pytest  # noqa: F401  (used by pytest.raises below)

from .loader import FIXTURES, load_lib

team = load_lib("config")
EXAMPLE = FIXTURES / "config" / "team-example.json"


def raw():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def test_the_example_file_loads_with_the_defaults_filled():
    config = team.load(EXAMPLE)
    assert config["max_pages"] == 20 and config["approver"] == "ceri"


def test_a_bad_value_is_refused_naming_its_key_path_and_an_unknown_key_too():
    bad = raw()
    bad["people"]["rhea"]["clickup_user_id"] = 9000201  # the same user as ceri
    with pytest.raises(team.ConfigError) as err:
        team.validate(bad)
    assert err.value.key_path == "people.rhea"
    unknown = raw()
    unknown["surprise"] = 1
    with pytest.raises(team.ConfigError) as err:
        team.validate(unknown)
    assert err.value.key_path == "surprise"


def test_a_token_shaped_value_is_refused_and_never_echoed():
    bad = raw()
    bad["item_prefix"] = "pk_1234567890_SECRETSECRET"
    with pytest.raises(team.ConfigError) as err:
        team.validate(bad)
    assert err.value.key_path == "item_prefix" and "SECRET" not in str(err.value)


def test_a_missing_file_is_told_apart_from_a_bad_one(tmp_path):
    with pytest.raises(team.ConfigError) as err:
        team.load(tmp_path / "none.json")
    assert err.value.missing
