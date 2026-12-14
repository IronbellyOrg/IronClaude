"""Config loader tests (design section 6): one refusal case beside a passing case for every rule."""

import copy
import json
import re
import sys
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import config  # noqa: E402

SAMPLE = json.loads(
    (Path(__file__).parent / "fixtures" / "team-sample.json").read_text()
)


def sample():
    return copy.deepcopy(SAMPLE)


def refused(mut, path_part, code="E-ITER-CONFIG-INVALID"):
    cfg = sample()
    mut(cfg)
    with pytest.raises(config.ConfigError) as ei:
        config.validate(cfg)
    assert ei.value.code == code
    assert path_part in ei.value.key_path, (ei.value.key_path, ei.value.message)
    return ei.value


def passes(mut):
    cfg = sample()
    mut(cfg)
    return config.validate(cfg)


def write(tmp_path, obj, name="team.json"):
    p = tmp_path / name
    p.write_text(json.dumps(obj))
    return str(p)


# ---------------------------------------------------------------- the sample and the shipped example
def test_sample_is_valid_and_defaults_are_filled():
    cfg = config.validate(sample())
    assert cfg["clickup_skill"] == config.DEFAULT_CLICKUP_SKILL
    assert cfg["publish_skill"] == config.DEFAULT_PUBLISH_SKILL
    assert cfg["publish_monitor"] == 3
    assert cfg["run_root"] == config.DEFAULT_RUN_ROOT
    assert cfg["writes"]["blocked-by"] is False and cfg["writes"]["board-add"] is True
    assert cfg["tasks"] == {"min_stories": 0}
    assert cfg["people"][0]["share"] == 1 and cfg["people"][0]["launch"] == "watcher"


def test_example_is_refused_as_shipped():
    path = SKILL / "templates" / "team.example.json"
    json.loads(path.read_text())  # valid JSON
    with pytest.raises(config.ConfigError) as ei:
        config.load(str(path))
    assert (
        ei.value.code == "E-ITER-CONFIG-INVALID" and "placeholder" in ei.value.message
    )


def test_no_real_names_in_module_or_example():
    for f in (
        SKILL / "scripts" / "lib" / "config.py",
        SKILL / "templates" / "team.example.json",
    ):
        text = f.read_text().lower()
        for banned in (
            "ironbelly",
            "ironclaude",
            "superclaude-org",
            "clayphi",
            "ryan",
            "william",
        ):
            assert banned not in text.replace("superclaude", ""), (f.name, banned)


# ---------------------------------------------------------------- file rules
def test_missing_file_is_config_missing(tmp_path):
    with pytest.raises(config.ConfigError) as ei:
        config.load(str(tmp_path / "nope.json"))
    assert ei.value.code == "E-ITER-CONFIG-MISSING"


def test_file_rules(tmp_path):
    ok = config.load(write(tmp_path, sample()))
    assert (
        ok["config"]["organization"] == "sample-org"
        and len(ok["sha256"]) == 64
        and ok["pointer"] is None
    )
    big = sample()
    big["areas"][0]["meaning"] = "x" * (config.MAX_BYTES + 10)
    with pytest.raises(config.ConfigError) as ei:
        config.load(write(tmp_path, big, "big.json"))
    assert ei.value.code == "E-ITER-CONFIG-INVALID" and "larger" in ei.value.message
    (tmp_path / "dir.json").mkdir()
    with pytest.raises(config.ConfigError) as ei:
        config.load(str(tmp_path / "dir.json"))
    assert ei.value.code == "E-ITER-CONFIG-INVALID"


# ---------------------------------------------------------------- pointer file (DV8)
def test_pointer_followed_one_level(tmp_path, monkeypatch):
    target = write(tmp_path, sample(), "team.json")
    ptr = write(
        tmp_path, {"schema": config.POINTER_SCHEMA, "config_path": target}, "ptr.json"
    )
    got = config.load(ptr)
    assert got["path"] == target and got["pointer"] == ptr
    monkeypatch.setenv("HOME", str(tmp_path))
    ptr2 = write(
        tmp_path,
        {"schema": config.POINTER_SCHEMA, "config_path": "~/team.json"},
        "ptr2.json",
    )
    assert config.load(ptr2)["path"] == str(tmp_path / "team.json")


@pytest.mark.parametrize(
    "body,what",
    [
        ({"schema": config.POINTER_SCHEMA, "config_path": "team.json"}, "relative"),
        (
            {"schema": config.POINTER_SCHEMA, "config_path": "/x", "extra": 1},
            "extra key",
        ),
    ],
)
def test_pointer_refusals(tmp_path, body, what):
    with pytest.raises(config.ConfigError) as ei:
        config.load(write(tmp_path, body, "ptr.json"))
    assert ei.value.code == "E-ITER-CONFIG-INVALID", what


def test_pointer_chain_and_missing_and_not_a_team_file(tmp_path):
    inner = write(
        tmp_path,
        {"schema": config.POINTER_SCHEMA, "config_path": str(tmp_path / "x.json")},
        "inner.json",
    )
    outer = write(
        tmp_path, {"schema": config.POINTER_SCHEMA, "config_path": inner}, "outer.json"
    )
    with pytest.raises(config.ConfigError) as ei:
        config.load(outer)
    assert ei.value.code == "E-ITER-CONFIG-INVALID" and "pointer" in ei.value.message
    gone = write(
        tmp_path,
        {"schema": config.POINTER_SCHEMA, "config_path": str(tmp_path / "gone.json")},
        "ptr.json",
    )
    with pytest.raises(config.ConfigError) as ei:
        config.load(gone)
    assert ei.value.code == "E-ITER-CONFIG-MISSING"
    other = write(tmp_path, {"schema": "something/1"}, "other.json")
    notteam = write(
        tmp_path, {"schema": config.POINTER_SCHEMA, "config_path": other}, "ptr3.json"
    )
    with pytest.raises(config.ConfigError) as ei:
        config.load(notteam)
    assert ei.value.code == "E-ITER-CONFIG-INVALID"


# ---------------------------------------------------------------- structural rules, each beside a passing case
def test_unknown_key_and_wrong_type_name_the_key_path():
    refused(lambda c: c.update(surprise=1), "surprise")
    refused(lambda c: c["people"][0].update(extra=1), "people[0].extra")
    refused(lambda c: c.update(project_number="3"), "project_number")
    passes(lambda c: c.update(project_number=4))


def test_schema_and_required_keys():
    refused(lambda c: c.update(schema="iteration-plan/2"), "schema")
    refused(lambda c: c.pop("organization"), "organization")


def test_repository_rules():
    refused(lambda c: c["repositories"][1].update(key="WEB"), "repositories[1].key")
    refused(
        lambda c: c["repositories"][0].update(repo="other-org/web"),
        "repositories[0].repo",
    )
    # one repository under two keys (also when only the case differs) would fail on the first pull
    refused(
        lambda c: c["repositories"][1].update(repo=c["repositories"][0]["repo"]),
        "repositories[1].repo",
    )
    refused(
        lambda c: c["repositories"][1].update(
            repo=c["repositories"][0]["repo"].upper()
        ),
        "repositories[1].repo",
    )
    refused(lambda c: c["repositories"][1].update(handoff_home=True), "repositories")
    refused(
        lambda c: c["repositories"][0].update(in_scope=False),
        "repositories[0].handoff_home",
    )
    refused(
        lambda c: c["repositories"][0]["branches"].update(side="x"), "branches.side"
    )
    passes(lambda c: c["repositories"][1].update(watched=False))


def test_people_rules():
    refused(lambda c: c["people"][1].update(role="approver"), "people")
    refused(lambda c: c["people"][1].update(id="kim"), "people[1].id")
    refused(lambda c: c["people"][1].update(login="KIM-SAMPLE"), "people[1].login")
    refused(lambda c: c["people"][1].update(status="left"), "people[1].since")
    refused(lambda c: c["people"][1].update(share=11), "people[1].share")
    refused(lambda c: c["people"][1]["access"].pop("DOCS"), "people[1].access.DOCS")
    refused(
        lambda c: c["people"][1]["access"].update(WEB="admin"), "people[1].access.WEB"
    )
    refused(
        lambda c: c["people"][1].update(capabilities=["nope"]),
        "people[1].capabilities[0]",
    )
    refused(lambda c: c["people"][1].update(launch="auto"), "people[1].launch")
    passes(lambda c: c["people"][1].update(status="leaving", since="2026-12-01"))


def test_writer_must_be_the_approver():
    refused(lambda c: c.update(writer="lou"), "writer")
    refused(lambda c: c.update(writer="nobody"), "writer")
    passes(lambda c: c.update(writer="kim"))


def test_areas_and_capabilities_name_active_people():
    refused(
        lambda c: (
            c["areas"][0].update(
                owner="lou",
            )
            or c["people"][1].update(status="left", since="2026-12-01")
        ),
        "areas[0].owner",
    )
    refused(lambda c: c["people"][0].update(capabilities=[]), "capability_tags[0].tag")
    passes(lambda c: c["areas"][0].update(owner="lou"))


def test_token_shaped_value_refused_and_never_echoed():
    secret = "ghp_" + "a1B2c3D4e5F6g7H8i9J0k1L2"
    err = refused(lambda c: c["areas"][0].update(meaning=secret), "areas[0].meaning")
    assert secret not in str(err)
    passes(lambda c: c["areas"][0].update(meaning="ordinary words"))


def test_release_rules():
    refused(lambda c: c.pop("release"), "release")
    refused(
        lambda c: c["release"].update(status_word="implement"), "release.status_word"
    )
    refused(lambda c: c["release"].update(status_word="done"), "release.status_word")
    refused(lambda c: c["release"].pop("approved_field"), "release.approved_field")
    cfg = passes(lambda c: c["release"].update(status_word="backlog"))
    assert cfg["release"]["status_word"] == "backlog"
    cfg = passes(lambda c: c["release"].pop("status_word"))
    assert cfg["release"]["status_word"] == "ready"
    passes(lambda c: (c.pop("release"), c["repositories"][0].update(watched=False)))


def test_features_and_tasks_rules():
    refused(lambda c: c["features"][0].update(id="other"), "features[0].id")
    refused(
        lambda c: c["features"].append(
            {"id": "second", "name": "S", "meaning": "m", "themes": ["Invoice fixes"]}
        ),
        "features[1].themes[0]",
    )
    refused(
        lambda c: (
            c["tasks"].update(min_stories=-1)
            if "tasks" in c
            else c.update(tasks={"min_stories": -1})
        ),
        "tasks.min_stories",
    )
    passes(
        lambda c: c["features"].append(
            {"id": "second", "name": "S", "meaning": "m", "themes": ["Other theme"]}
        )
    )
    passes(lambda c: c.update(tasks={"min_stories": 2}))


def test_colliding_task_ids_are_refused():
    def collide(c):
        c["features"] = [
            {"id": "a-b", "name": "AB", "meaning": "m", "themes": []},
            {"id": "a", "name": "A", "meaning": "m", "themes": []},
        ]
        c["people"][1]["id"] = "b-c"
        c["people"].append(
            {
                "id": "c",
                "name": "C",
                "login": "c-sample",
                "role": "member",
                "status": "active",
                "access": {"WEB": "write", "DOCS": "none"},
                "capabilities": [],
            }
        )

    refused(collide, "features")

    def collide_with_fixed_other(c):
        # the fixed Other feature takes part: feature other-b with person c and Other with person b-c both give other-b-c
        c["features"] = [{"id": "other-b", "name": "OB", "meaning": "m", "themes": []}]
        c["people"][1]["id"] = "b-c"
        c["people"].append(
            {
                "id": "c",
                "name": "C",
                "login": "c-sample",
                "role": "member",
                "status": "active",
                "access": {"WEB": "write", "DOCS": "none"},
                "capabilities": [],
            }
        )

    err = refused(collide_with_fixed_other, "features")
    assert "other-b-c" in err.message

    def fine_with_other(c):
        c["features"] = [{"id": "other-b", "name": "OB", "meaning": "m", "themes": []}]
        c["people"][1]["id"] = "bb"

    passes(fine_with_other)

    def fine(c):
        c["features"] = [
            {"id": "a-b", "name": "AB", "meaning": "m", "themes": []},
            {"id": "a", "name": "A", "meaning": "m", "themes": []},
        ]

    passes(fine)


def test_skill_names_and_publish_monitor():
    for key in ("clickup_skill", "publish_skill"):
        refused(lambda c, k=key: c.update({k: "Not A Skill"}), key)
        refused(lambda c, k=key: c.update({k: "/sc:x"}), key)
        assert passes(lambda c, k=key: c.update({k: "none"}))[key] == "none"
        assert passes(lambda c, k=key: c.update({k: "my-skill"}))[key] == "my-skill"
    for bad in (4, -1, "3", True, 2.5):
        refused(lambda c, b=bad: c.update(publish_monitor=b), "publish_monitor")
    for good in (0, 3):
        assert (
            passes(lambda c, g=good: c.update(publish_monitor=g))["publish_monitor"]
            == good
        )


def test_link_write_kinds_refused_until_increment_i3():
    refused(lambda c: c["writes"].update({"blocked-by": True}), "writes.blocked-by")
    refused(
        lambda c: c["writes"].update({"blocked-by-remove": True}),
        "writes.blocked-by-remove",
    )
    refused(lambda c: c["writes"].update({"nonsense": True}), "writes.nonsense")
    cfg = passes(lambda c: c["writes"].update({"board-add": False}))
    assert cfg["writes"]["board-add"] is False and cfg["writes"]["blocked-by"] is False
    assert passes(lambda c: c.pop("writes"))["writes"]["approved"] is True


def test_other_fields():
    refused(lambda c: c.update(time_zone="Mars/Olympus"), "time_zone")
    refused(lambda c: c.update(branch_issue_pattern="issue-"), "branch_issue_pattern")
    assert (
        passes(lambda c: c.update(branch_issue_pattern="issue-{number}"))[
            "branch_issue_pattern"
        ]
        == "issue-{number}"
    )
    refused(lambda c: c["handoff"].update(folder="plans/"), "handoff.folder")
    refused(lambda c: c["handoff"].update(pr_role="main"), "handoff.pr_role")
    refused(lambda c: c.pop("light_profile"), "light_profile")
    refused(
        lambda c: c["light_profile"].update(sizes=["HUGE"]), "light_profile.sizes[0]"
    )
    passes(lambda c: (c.pop("light_profile"), c["people"][1].update(load="normal")))


def test_token_regex_does_not_swallow_ordinary_words():
    assert not config.RE_TOKEN.search("sk-learn is a library")
    assert re.search(config.RE_PLACEHOLDER, "<name>") and not re.search(
        config.RE_PLACEHOLDER, "plans/{iteration}/"
    )
