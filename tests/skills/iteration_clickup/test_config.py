"""The team file loader ``lib/config.py`` (design section 13).

Every refusal of 13.6 that the loader owns has its own passing negative here, and none of them
may echo the offending value. Tests pass an explicit ``home`` or a temporary path and never
read the real home folder.
"""

import ast
import importlib.util
import json
import sys

import pytest

from .idrules import problems
from .loader import DATA, FIXTURES, REPO, SKILL, load_lib

config = load_lib("config")

FULL = FIXTURES / "config" / "team-full.json"
PLAN_CONFIG = (
    REPO / "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py"
)
SENTINEL = "pk_sentinel0"
BAD_TEXT = "bad\nSENTINEL"  # fails every pattern, every one-line rule and every absolute-path rule


def raw():
    return json.loads(FULL.read_text(encoding="utf-8"))


def dotted(path):
    out = ""
    for part in path:
        out += f"[{part}]" if isinstance(part, int) else (f".{part}" if out else part)
    return out


def put(cfg, path, value):
    node = cfg
    for part in path[:-1]:
        node = node[part]
    node[path[-1]] = value
    return cfg


def drop(cfg, path):
    node = cfg
    for part in path[:-1]:
        node = node[part]
    del node[path[-1]]
    return cfg


def write(tmp_path, name, value):
    path = tmp_path / name
    path.write_text(
        value if isinstance(value, str) else json.dumps(value), encoding="utf-8"
    )
    return path


def refusal(code, key_path, call, *args, **kwargs):
    with pytest.raises(config.ConfigError) as caught:
        call(*args, **kwargs)
    assert (caught.value.code, caught.value.key_path) == (code, key_path)
    assert "SENTINEL" not in str(caught.value) and "pk_" not in str(caught.value)
    return caught.value


# ---------------------------------------------------------------- the good file and the defaults
def test_the_full_file_loads_with_its_own_values(tmp_path):
    cfg = config.load(FULL)
    assert cfg == raw()
    assert (
        cfg["writes"]["reassign"] is False
        and cfg["people"]["lou"]["clickup_user_id"] == 9000202
    )


def test_leaving_out_every_default_gives_the_defaults(tmp_path):
    data = raw()
    for key in config.DEFAULTS:
        del data[key]
    cfg = config.load(write(tmp_path, "t.json", data))
    for key, value in config.DEFAULTS.items():
        assert cfg[key] == value
    assert cfg["text_worker"] == "iterplan-worker"
    assert cfg["planning_scripts"] == "sc-iteration-plan-protocol/scripts/iterplan.py"
    assert (cfg["max_pages"], cfg["min_interval_seconds"], cfg["receipt_imports"]) == (
        20,
        1.0,
        [],
    )


def test_a_part_of_writes_is_filled_and_defaults_are_never_shared(tmp_path):
    data = raw()
    data["writes"] = {"comment": False}
    cfg = config.load(write(tmp_path, "t.json", data))
    assert cfg["writes"] == {**config.DEFAULTS["writes"], "comment": False}
    cfg["writes"]["create"] = False
    cfg["receipt_imports"].append("x")
    assert (
        config.DEFAULTS["writes"]["create"] is True
        and config.DEFAULTS["receipt_imports"] == []
    )


def test_the_defaults_and_constants_are_the_design_values():
    assert config.DEFAULT_PATH == "~/.config/superclaude/iteration-clickup.json"
    assert config.DEFAULTS["writes"]["move"] is False
    assert [k for k, v in config.DEFAULTS["writes"].items() if not v] == ["move"]
    vocabulary = json.loads((DATA / "vocabulary.json").read_text(encoding="utf-8"))
    assert list(config.WRITE_KINDS) == vocabulary["write_kinds"]


def test_the_fixture_follows_the_id_rule():
    data = raw()
    assert problems(data, strict=False) == []
    # dates hold a calendar year, which the strict rule refuses; every other value stays strict
    for entry in data["receipt_imports"]:
        del entry["start"], entry["end"]
    assert problems(data) == []


def test_the_default_path_is_read_under_the_given_home(tmp_path):
    refusal(config.MISSING, "config", config.load, home=tmp_path)
    target = tmp_path / ".config/superclaude/iteration-clickup.json"
    target.parent.mkdir(parents=True)
    target.write_text(FULL.read_text(encoding="utf-8"), encoding="utf-8")
    assert config.load(home=tmp_path) == raw()
    assert (
        config.load("~/.config/superclaude/iteration-clickup.json", home=tmp_path)
        == raw()
    )


# ---------------------------------------------------------------- the file checks
def test_a_missing_file_is_missing_not_invalid(tmp_path):
    refusal(config.MISSING, "config", config.load, tmp_path / "none.json")


def test_a_directory_is_not_a_regular_file(tmp_path):
    refusal(config.INVALID, "config", config.load, tmp_path)


@pytest.mark.parametrize(
    "text",
    ["not json", "", "[1, 2]", '{"schema": NaN}', "[" * 20000, '{"a": 1}{"b": 2}'],
)
def test_text_that_is_not_a_json_object_is_refused(tmp_path, text):
    refusal(config.INVALID, "config", config.load, write(tmp_path, "t.json", text))


def test_bytes_that_are_not_utf8_are_refused(tmp_path):
    path = tmp_path / "t.json"
    path.write_bytes(b'{"schema": "\xff"}')
    refusal(config.INVALID, "config", config.load, path)


def test_the_size_cap_is_64_kilobytes_exactly(tmp_path):
    text = FULL.read_text(encoding="utf-8")
    exact = write(tmp_path, "exact.json", text + " " * (64 * 1024 - len(text.encode())))
    assert exact.stat().st_size == 64 * 1024
    assert config.load(exact) == raw()
    over = write(
        tmp_path, "over.json", text + " " * (64 * 1024 + 1 - len(text.encode()))
    )
    assert over.stat().st_size == 64 * 1024 + 1
    refusal(config.INVALID, "config", config.load, over)


# ---------------------------------------------------------------- the pointer
def pointer(target):
    return {"schema": "iteration-clickup-pointer/1", "config_path": str(target)}


def test_a_pointer_is_followed_one_level(tmp_path):
    team = write(tmp_path, "team.json", raw())
    assert config.load(write(tmp_path, "p.json", pointer(team))) == raw()


def test_a_pointer_target_may_start_with_the_home_folder(tmp_path):
    write(tmp_path, "team.json", raw())
    assert (
        config.load(write(tmp_path, "p.json", pointer("~/team.json")), home=tmp_path)
        == raw()
    )


def test_resolve_names_the_file_load_read_and_the_pointer_in_front_of_it(tmp_path):
    team = write(tmp_path, "team.json", raw())
    assert config.resolve(team) == (team, None)
    named = write(tmp_path, "p.json", pointer(team))
    assert config.resolve(named) == (team, named)
    write(tmp_path, "home-team.json", raw())
    via_home = write(tmp_path, "h.json", pointer("~/home-team.json"))
    assert config.resolve(via_home, home=tmp_path) == (
        tmp_path / "home-team.json",
        via_home,
    )
    (tmp_path / ".config/superclaude").mkdir(parents=True)
    default = write(tmp_path / ".config/superclaude", "iteration-clickup.json", raw())
    assert config.resolve(None, home=tmp_path) == (default, None)


def test_a_pointer_to_a_pointer_is_refused(tmp_path):
    inner = write(tmp_path, "inner.json", pointer(write(tmp_path, "team.json", raw())))
    refusal(
        config.INVALID,
        "config_path",
        config.load,
        write(tmp_path, "p.json", pointer(inner)),
    )


def test_a_pointer_with_another_key_is_refused(tmp_path):
    team = write(tmp_path, "team.json", raw())
    extra = {**pointer(team), "note": "x"}
    refusal(config.INVALID, "config", config.load, write(tmp_path, "p.json", extra))


@pytest.mark.parametrize(
    "target", ["team.json", "./team.json", "../team.json", "", "pk_x"]
)
def test_a_pointer_with_a_relative_path_is_refused(tmp_path, target):
    refusal(
        config.INVALID,
        "config_path",
        config.load,
        write(tmp_path, "p.json", pointer(target)),
    )


def test_a_pointer_whose_path_is_not_text_is_refused(tmp_path):
    bad = {"schema": "iteration-clickup-pointer/1", "config_path": 5}
    refusal(config.INVALID, "config_path", config.load, write(tmp_path, "p.json", bad))


def test_a_pointer_with_a_missing_target_is_missing(tmp_path):
    p = write(tmp_path, "p.json", pointer(tmp_path / "gone.json"))
    refusal(config.MISSING, "config_path", config.load, p)


def test_a_pointer_target_that_is_too_large_or_not_json_is_refused(tmp_path):
    p = write(tmp_path, "p.json", pointer(write(tmp_path, "t.json", "not json")))
    refusal(config.INVALID, "config_path", config.load, p)


# ---------------------------------------------------------------- unknown, missing and mistyped keys
UNKNOWN_KEYS = [
    ("extra",),
    ("department", "extra"),
    ("tags", "extra"),
    ("people", "kim", "extra"),
    ("receipt_imports", 0, "extra"),
    ("writes", "extra"),
]


@pytest.mark.parametrize("path", UNKNOWN_KEYS, ids=dotted)
def test_a_key_outside_the_table_is_refused_at_every_level(tmp_path, path):
    cfg = put(raw(), path, "x")
    refusal(config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg))


REQUIRED = [
    ("schema",), ("team_slug",), ("item_prefix",), ("workspace_id",), ("folder_id",), ("list_id",),
    ("department",), ("priority",), ("status_open",), ("status_closed",), ("tags",),
    ("due_local_time",), ("approver",), ("writer",), ("people",), ("state_root",),
    ("department", "field_id"), ("department", "option_id"), ("department", "name"),
    ("tags", "common"), ("tags", "feature"), ("tags", "task"),
    ("people", "kim", "clickup_user_id"), ("people", "kim", "aliases"),
    ("receipt_imports", 0, "path"), ("receipt_imports", 0, "iteration_id"),
    ("receipt_imports", 0, "title"), ("receipt_imports", 0, "start"),
    ("receipt_imports", 0, "end"), ("receipt_imports", 0, "handoff"),
]  # fmt: skip


@pytest.mark.parametrize("path", REQUIRED, ids=dotted)
def test_a_required_key_that_is_missing_is_refused(tmp_path, path):
    cfg = drop(raw(), path)
    refusal(config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg))


def test_state_root_missing_is_refused_by_name(tmp_path):  # witness INV-001
    cfg = drop(raw(), ("state_root",))
    refusal(config.INVALID, "state_root", config.load, write(tmp_path, "t.json", cfg))


def test_the_optional_keys_may_all_be_left_out_one_by_one(tmp_path):
    for key in [*config.DEFAULTS, ("receipt_imports", 0, "default_repo")]:
        cfg = drop(raw(), key if isinstance(key, tuple) else (key,))
        assert config.load(write(tmp_path, "t.json", cfg))


BAD_VALUES = [
    (("schema",), "iteration-clickup/2"),
    (("team_slug",), "Sample"), (("team_slug",), "1sample"), (("team_slug",), "a" * 33),
    (("team_slug",), "sample\n"), (("team_slug",), 5),
    (("item_prefix",), ""), (("item_prefix",), "  "), (("item_prefix",), "x" * 41),
    (("item_prefix",), "two\nlines"), (("item_prefix",), 5),
    (("workspace_id",), "12ab"), (("workspace_id",), 9000101), (("workspace_id",), ""),
    (("folder_id",), "abc"), (("list_id",), "9000103\n"),
    (("department",), "x"), (("department", "field_id"), "not-a-uuid"),
    (("department", "option_id"), 5), (("department", "name"), "a\nb"),
    (("priority",), 0), (("priority",), 5), (("priority",), True), (("priority",), "2"),
    (("priority",), 2.5),
    (("status_open",), ""), (("status_closed",), "a\nb"), (("status_closed",), 3),
    (("tags",), []), (("tags", "common"), "internal"),
    (("tags", "feature"), ""), (("tags", "task"), ["x"]),
    (("due_local_time",), "5pm"), (("due_local_time",), "24:00"), (("due_local_time",), "9:30"),
    (("due_local_time",), "10:60"), (("due_local_time",), "10:00\n"),
    (("approver",), "Kim"), (("approver",), 5),
    (("writer",), "Kim"),
    (("people",), {}), (("people",), []), (("people", "kim"), []),
    (("people", "kim", "clickup_user_id"), 0), (("people", "kim", "clickup_user_id"), -3),
    (("people", "kim", "clickup_user_id"), "9000201"), (("people", "kim", "clickup_user_id"), True),
    (("people", "kim", "aliases"), "kim"),
    (("state_root",), "relative/dir"), (("state_root",), "~/state"), (("state_root",), ""),
    (("state_root",), 5), (("state_root",), "/ok\n"),
    (("receipt_imports",), {}), (("receipt_imports", 0), "x"),
    (("receipt_imports", 0, "path"), "relative.json"), (("receipt_imports", 0, "path"), "~/r.json"),
    (("receipt_imports", 0, "handoff"), "relative/dir"),
    (("receipt_imports", 0, "iteration_id"), ""), (("receipt_imports", 0, "title"), "a\nb"),
    (("receipt_imports", 0, "start"), "2027-1-4"), (("receipt_imports", 0, "start"), "2027-02-30"),
    (("receipt_imports", 0, "end"), "next friday"), (("receipt_imports", 0, "end"), "2027-01-15\n"),
    (("receipt_imports", 0, "default_repo"), "web"), (("receipt_imports", 0, "default_repo"), "a/b/c"),
    (("receipt_imports", 0, "default_repo"), "owner/ name"),
    (("max_pages",), 0), (("max_pages",), -1), (("max_pages",), 1.5), (("max_pages",), "20"),
    (("max_pages",), True),
    (("min_interval_seconds",), 0), (("min_interval_seconds",), -0.5),
    (("min_interval_seconds",), "1.0"), (("min_interval_seconds",), True),
    (("min_interval_seconds",), None),
    (("writes",), []), (("writes", "create"), "yes"), (("writes", "close"), 1),
    (("writes", "move"), True), (("writes", "move"), "false"),
    (("text_worker",), "/agents/iterplan-worker"), (("text_worker",), "Worker"),
    (("text_worker",), "a/b"), (("text_worker",), ""), (("text_worker",), "w" * 65),
    (("text_worker",), "worker\n"), (("text_worker",), 5),
    (("planning_scripts",), "/abs/skill/scripts/driver.py"),
    (("planning_scripts",), "../skill/scripts/driver.py"),
    (("planning_scripts",), "skill/../scripts/driver.py"),
    (("planning_scripts",), "src/superclaude/skills/plan/scripts/driver.py"),
    (("planning_scripts",), "src/scripts/driver.py"),
    (("planning_scripts",), "Skill/scripts/driver.py"), (("planning_scripts",), "skill/scripts/Driver.py"),
    (("planning_scripts",), "skill/driver.py"), (("planning_scripts",), "skill/scripts/driver.sh"),
    (("planning_scripts",), "skill/scripts/driver.py\n"), (("planning_scripts",), 5),
]  # fmt: skip


@pytest.mark.parametrize(
    "path,value",
    BAD_VALUES,
    ids=lambda x: dotted(x) if isinstance(x, tuple) else repr(x),
)
def test_a_wrong_type_pattern_or_range_is_refused_with_its_key_path(
    tmp_path, path, value
):
    cfg = put(raw(), path, value)
    refusal(config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg))


BAD_ELEMENTS = [  # a bad list entry is named by its position
    (("tags", "common"), [5], "tags.common[0]"),
    (("tags", "common"), ["ok", ""], "tags.common[1]"),
    (("people", "kim", "aliases"), [5], "people.kim.aliases[0]"),
    (("people", "kim", "aliases"), [""], "people.kim.aliases[0]"),
]


@pytest.mark.parametrize("path,value,expected", BAD_ELEMENTS)
def test_a_bad_list_entry_is_refused_by_its_position(tmp_path, path, value, expected):
    cfg = put(raw(), path, value)
    refusal(config.INVALID, expected, config.load, write(tmp_path, "t.json", cfg))


STRING_PATHS = [
    ("team_slug",), ("workspace_id",), ("folder_id",), ("list_id",), ("due_local_time",),
    ("approver",), ("writer",), ("state_root",), ("text_worker",), ("planning_scripts",),
    ("department", "field_id"), ("department", "option_id"), ("department", "name"),
    ("status_open",), ("status_closed",), ("tags", "feature"), ("tags", "task"),
    ("receipt_imports", 0, "path"), ("receipt_imports", 0, "handoff"),
    ("receipt_imports", 0, "iteration_id"), ("receipt_imports", 0, "title"),
    ("receipt_imports", 0, "start"), ("receipt_imports", 0, "end"),
    ("receipt_imports", 0, "default_repo"), ("people", "kim", "aliases", 0),
]  # fmt: skip


@pytest.mark.parametrize("path", STRING_PATHS, ids=dotted)
def test_a_refusal_never_echoes_the_offending_value(tmp_path, path):
    cfg = put(raw(), path, BAD_TEXT)
    error = refusal(
        config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg)
    )
    assert "bad" not in str(error) and "bad" not in error.key_path


# ---------------------------------------------------------------- rules that join two values
def test_the_writer_must_be_a_key_of_people(tmp_path):
    cfg = put(raw(), ("writer",), "max")
    refusal(config.INVALID, "writer", config.load, write(tmp_path, "t.json", cfg))


def test_a_person_the_approver_names_need_not_be_in_people(tmp_path):
    # the check against the planning run belongs to step S0, not to the loader
    cfg = put(raw(), ("approver",), "max")
    assert config.load(write(tmp_path, "t.json", cfg))["approver"] == "max"


def test_a_user_id_on_two_people_is_refused(tmp_path):
    cfg = put(raw(), ("people", "lou", "clickup_user_id"), 9000201)
    refusal(
        config.INVALID,
        "people.lou.clickup_user_id",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


@pytest.mark.parametrize(
    "alias", ["kim-sample", "Kim Sample", "KIM SAMPLE", " kim-sample "]
)
def test_an_alias_on_two_people_is_refused(tmp_path, alias):
    cfg = put(raw(), ("people", "lou", "aliases"), ["lou-sample", alias])
    refusal(
        config.INVALID,
        "people.lou.aliases[1]",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


def test_an_alias_twice_on_one_person_is_refused(tmp_path):
    cfg = put(raw(), ("people", "kim", "aliases"), ["kim-sample", "kim-sample"])
    refusal(
        config.INVALID,
        "people.kim.aliases[1]",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


def test_a_person_id_that_breaks_its_pattern_is_refused(tmp_path):
    cfg = raw()
    cfg["people"]["Bad Id"] = cfg["people"].pop("lou")
    refusal(config.INVALID, "people.?", config.load, write(tmp_path, "t.json", cfg))


def test_a_receipt_that_starts_after_it_ends_is_refused(tmp_path):
    cfg = put(raw(), ("receipt_imports", 0, "start"), "2027-01-16")
    refusal(
        config.INVALID,
        "receipt_imports[0].start",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


def test_a_receipt_that_starts_and_ends_on_one_day_is_allowed(tmp_path):
    cfg = put(raw(), ("receipt_imports", 0, "start"), "2027-01-15")
    assert (
        config.load(write(tmp_path, "t.json", cfg))["receipt_imports"][0]["start"]
        == "2027-01-15"
    )


@pytest.mark.parametrize("second", ["/srv/team-share/receipts/sample-iteration-7-receipt.json",
                                    "/srv/team-share/receipts/../receipts/sample-iteration-7-receipt.json"])  # fmt: skip
def test_a_receipt_path_listed_twice_is_refused(tmp_path, second):
    cfg = raw()
    cfg["receipt_imports"].append(
        {**cfg["receipt_imports"][0], "path": second, "iteration_id": "b"}
    )
    refusal(
        config.INVALID,
        "receipt_imports[1].path",
        config.load,
        write(tmp_path, "t.json", cfg),
    )


def test_two_receipts_with_different_paths_load(tmp_path):
    cfg = raw()
    cfg["receipt_imports"].append(
        {**cfg["receipt_imports"][0], "path": "/srv/other.json"}
    )
    assert len(config.load(write(tmp_path, "t.json", cfg))["receipt_imports"]) == 2


# ---------------------------------------------------------------- token-shaped values
TOKEN_PLACES = [
    ("item_prefix",), ("status_open",), ("department", "name"), ("tags", "common", 0),
    ("people", "kim", "aliases", 0), ("receipt_imports", 0, "title"), ("state_root",),
    ("text_worker",), ("planning_scripts",), ("receipt_imports", 0, "default_repo"),
]  # fmt: skip


@pytest.mark.parametrize("path", TOKEN_PLACES, ids=dotted)
@pytest.mark.parametrize("value", [SENTINEL, f"  {SENTINEL}"])
def test_a_token_shaped_value_anywhere_is_refused_and_not_echoed(tmp_path, path, value):
    cfg = put(raw(), path, value)
    refusal(config.INVALID, dotted(path), config.load, write(tmp_path, "t.json", cfg))


def test_a_token_shaped_key_is_refused_and_not_echoed(tmp_path):
    cfg = raw()
    cfg[SENTINEL] = "x"
    refusal(config.INVALID, "?", config.load, write(tmp_path, "t.json", cfg))
    cfg = raw()
    cfg["people"][SENTINEL] = cfg["people"]["lou"]
    refusal(config.INVALID, "people.?", config.load, write(tmp_path, "t.json", cfg))


def test_an_unknown_key_with_an_odd_name_shows_as_a_question_mark(tmp_path):
    cfg = raw()
    cfg["a very odd key SENTINEL"] = 1
    refusal(config.INVALID, "?", config.load, write(tmp_path, "t.json", cfg))


def test_a_token_in_a_pointer_file_is_never_echoed(tmp_path):
    p = write(tmp_path, "p.json", pointer(SENTINEL))
    refusal(config.INVALID, "config_path", config.load, p)


def test_a_token_in_a_nested_list_is_refused(tmp_path):
    cfg = put(raw(), ("tags", "common"), ["internal", [SENTINEL]])
    refusal(
        config.INVALID, "tags.common[1][0]", config.load, write(tmp_path, "t.json", cfg)
    )


# ---------------------------------------------------------------- the error class
def test_config_error_holds_the_key_path_and_the_code():
    error = config.ConfigError("state_root", "E-CLK-CONFIG-INVALID")
    assert (error.key_path, error.code) == ("state_root", "E-CLK-CONFIG-INVALID")
    assert str(error) == "E-CLK-CONFIG-INVALID: state_root" and error.exit_code == 2
    assert (config.MISSING, config.INVALID) == (
        "E-CLK-CONFIG-MISSING",
        "E-CLK-CONFIG-INVALID",
    )


def test_the_two_codes_are_in_the_error_table():
    table = json.loads((DATA / "error-codes.json").read_text(encoding="utf-8"))
    codes = {
        row["code"] for row in (table["codes"] if isinstance(table, dict) else table)
    }
    assert {config.MISSING, config.INVALID} <= codes


# ---------------------------------------------------------------- the loader is pure
def test_the_loader_imports_only_pure_standard_library_modules():
    tree = ast.parse((SKILL / "scripts/lib/config.py").read_text(encoding="utf-8"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            names.add((node.module or "").split(".")[0])
    assert names <= {"copy", "json", "math", "os", "re", "datetime", "pathlib"}
    text = (SKILL / "scripts/lib/config.py").read_text(encoding="utf-8")
    assert (
        "date.today" not in text
        and "datetime.now" not in text
        and "environ" not in text
    )


# ---------------------------------------------------------------- parity with the planning loader (DV-R4)
def load_planning_config():
    spec = importlib.util.spec_from_file_location(
        "iterclick_parity_planning_config", PLAN_CONFIG
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def kind(error):
    return error.code.rsplit("-", 1)[1]


def refusal_kind(loader, path):
    """Return the kind (``INVALID`` or ``MISSING``) of the refusal a loader gives, or ``None``."""
    try:
        loader(str(path))
    except Exception as error:  # the two loaders have two error classes with a ``code``
        return kind(error)
    return None


def pointer_cases(tmp_path):
    team = write(tmp_path, "team.json", raw())
    inner = write(tmp_path, "inner.json", pointer(team))
    return {
        "chain": write(tmp_path, "chain.json", pointer(inner)),
        "extra key": write(tmp_path, "extra.json", {**pointer(team), "note": "x"}),
        "relative path": write(tmp_path, "relative.json", pointer("team.json")),
        "missing target": write(
            tmp_path, "missing.json", pointer(tmp_path / "gone.json")
        ),
    }


EXPECTED_KIND = {
    "chain": "INVALID",
    "extra key": "INVALID",
    "relative path": "INVALID",
    "missing target": "MISSING",
}


def test_the_planning_loader_is_loaded_without_touching_sys_modules():
    before = {n for n in sys.modules if n == "lib" or n.startswith("lib.")}
    planning = load_planning_config()
    assert "iterclick_parity_planning_config" not in sys.modules
    assert {n for n in sys.modules if n == "lib" or n.startswith("lib.")} == before
    assert planning.POINTER_SCHEMA == "iteration-plan-pointer/1"


@pytest.mark.parametrize("name", list(EXPECTED_KIND))
def test_the_four_pointer_cases_give_the_same_refusal_kind_from_both_loaders(
    tmp_path, name
):
    planning = load_planning_config()
    ours = pointer_cases(tmp_path)[name]
    # the planning loader follows its own pointer schema; the same four shapes with that schema
    theirs_dir = tmp_path / "planning"
    theirs_dir.mkdir()
    team_text = "{}"  # a target that is never reached by these four cases
    team = write(theirs_dir, "team.json", team_text)

    def plan_pointer(target, **extra):
        return {"schema": planning.POINTER_SCHEMA, "config_path": str(target), **extra}

    inner = write(theirs_dir, "inner.json", plan_pointer(team))
    shapes = {
        "chain": plan_pointer(inner),
        "extra key": plan_pointer(team, note="x"),
        "relative path": plan_pointer("team.json"),
        "missing target": plan_pointer(theirs_dir / "gone.json"),
    }
    theirs = write(theirs_dir, "p.json", shapes[name])
    assert refusal_kind(planning.load, theirs) == EXPECTED_KIND[name]
    assert refusal_kind(config.load, ours) == EXPECTED_KIND[name]
    assert refusal_kind(planning.load, theirs) == refusal_kind(config.load, ours)


# ---------------------------------------------------------------- the planning names live in DEFAULTS only
def test_the_planning_agent_and_driver_are_named_only_in_defaults():
    hits = {}
    for path in sorted(SKILL.rglob("*")):
        if path.suffix not in (".py", ".json", ".md") or "__pycache__" in path.parts:
            continue
        lines = [
            n for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
            if "iterplan" in line
        ]  # fmt: skip
        if lines:
            hits[path.relative_to(SKILL).as_posix()] = lines
    assert list(hits) == ["scripts/lib/config.py"], hits
    tree = ast.parse((SKILL / "scripts/lib/config.py").read_text(encoding="utf-8"))
    (span,) = [
        (n.lineno, n.end_lineno)
        for n in tree.body
        if isinstance(n, ast.Assign)
        and any(getattr(t, "id", "") == "DEFAULTS" for t in n.targets)
    ]
    assert hits["scripts/lib/config.py"] and all(
        span[0] <= n <= span[1] for n in hits["scripts/lib/config.py"]
    )


def test_the_loader_names_no_token_variable():
    # only lib/clickup_api.py may name it; the variable's name is built here from two halves
    name = "CLICKUP" + "_API_TOKEN"
    for path in [
        SKILL / "scripts/lib/config.py",
        FULL,
        FIXTURES.parent / "test_config.py",
    ]:
        assert name not in path.read_text(encoding="utf-8")


def test_the_skill_and_the_tests_hold_no_dash_characters():
    for path in [
        SKILL / "scripts/lib/config.py",
        FULL,
        FIXTURES.parent / "test_config.py",
    ]:
        text = path.read_text(encoding="utf-8")
        assert "\u2014" not in text and "\u2013" not in text, path
