"""`review decide preflight`: asserts, exit codes, smoke calls and the preflight record (Task 6).

The resolver is faked wherever a test needs a particular resolution; one test runs the real
resolver on the packaged `standard` panel. Invented text only; no model is called.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import pytest
from click.testing import CliRunner

import superclaude
from superclaude.cli.main import main
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import preflight as pf
from superclaude.cli.review.decide.pipeline import quick
from superclaude.cli.review.decide.pipeline import resolve as rs

ROOT = Path(__file__).resolve().parents[3]
REAL_AGENTS = ROOT / "src/superclaude/agents"
STANDARD = ["glm-5.4", "qwen4-max", "gpt-6-luna", "muse-ember-1.1", "grok-4.7"]
CLASSES = {
    "glm-5.4": "glm",
    "qwen4-max": "qwen",
    "gpt-6-luna": "gpt",
    "muse-ember-1.1": "muse",
    "grok-4.7": "grok",
    "claude-haiku-5-5": "haiku",
}
SLOTS = ["judge", "verify", "advchg", "advmin", "advauth"]
FLAGS = {
    "env": "gateway",
    "strict_distinct": True,
    "kind": "first",
    "hard_exclude_class": [],
}


def make_request(tmp_path, **over):
    request = {
        "schema": "decide-request/1",
        "run_id": "20261223T100000Z-synthetic",
        "output_dir": str(tmp_path / "run"),
        "repo": "IronbellyOrg/IronClaude",
        "config": "standard",
        "decisions": [
            {
                "id": "d1",
                "title": "Synthetic choice",
                "question": "Which colour should the synthetic bike shed be?",
                "options": [{"id": "o1", "text": "Red"}, {"id": "o2", "text": "Blue"}],
                "source_refs": [],
            }
        ],
    }
    request.update(over)
    return request


def resolution(models=STANDARD, **over):
    out = {
        "schema": "review-panel-resolution/1",
        "template_id": "decide-standard",
        "template_sha256": "t" * 64,
        "tiers_sha256": "f" * 64,
        "tiers_version": "1.4.0",
        "environment": "gateway",
        "skipped_slots": [],
        "reviewers": [
            {"slot_id": slot, "model": model} for slot, model in zip(SLOTS, models)
        ],
    }
    out.update(over)
    return out


def fake_resolver(res=None, flags=None):
    res = res or resolution()
    flags = flags or dict(FLAGS)

    def resolver(config, **kwargs):
        return copy.deepcopy(res), dict(flags)

    return resolver


def never_resolver(config, **kwargs):
    raise AssertionError("the resolver must not run")


def picker_of(model):
    return "claude-gw-" + model


def install(tmp_path, models=STANDARD, constants=True, skip=()):
    """An agents folder holding the seat files of `models` and the three constant files."""
    folder = tmp_path / "agents"
    folder.mkdir(parents=True, exist_ok=True)
    files = {rs.seat_agent(m): picker_of(m) for m in models}
    if constants:
        files |= {
            "decide-collector": "haiku",
            "decide-reader": "haiku",
            "decide-grader": "claude-gw-tier1b",
        }
    for name, picker in files.items():
        if name in skip:
            continue
        (folder / f"{name}.md").write_text(
            f"---\nname: {name}\nmodel: {picker}\n---\n\nbody\n", encoding="utf-8"
        )
    return folder


def run(tmp_path, request=None, **kwargs):
    kwargs.setdefault("resolver", fake_resolver())
    if "agent_dirs" not in kwargs:
        kwargs["agent_dirs"] = [install(tmp_path)]
    kwargs.setdefault("settings_files", [])
    kwargs.setdefault("environ", {})
    kwargs.setdefault("classes", CLASSES)
    kwargs.setdefault("expected_reviewers", 5)
    return pf.run_preflight(request or make_request(tmp_path), **kwargs)


def served_for(plan, **over):
    calls = [
        {
            "picker_id": c["picker_id"],
            "served_model": c["requested_model"] or "any-model",
            "status": "served",
        }
        for c in plan
    ]
    return {"calls": calls}


# ---- the asserts, one exit code each ----


def test_a_clean_standard_run_prints_its_smoke_calls_and_exits_0(tmp_path):
    out = run(tmp_path)
    assert (out.code, out.state, out.problems) == (0, "smoke-needed", [])
    pickers = [c["picker_id"] for c in out.smoke]
    assert pickers == [picker_of(m) for m in STANDARD] + [
        "haiku",
        "claude-gw-tier1b",
    ]  # one per distinct picker id, seats then constants
    assert all(c["effort"] == "high" for c in out.smoke)
    assert out.preflight_calls == 7
    assert (tmp_path / "run" / "panel-resolution.json").is_file()


def test_the_anthropic_only_environment_exits_22(tmp_path):
    res = resolution(environment="anthropic-only")
    out = run(tmp_path, resolver=fake_resolver(res))
    assert out.code == 22 and any("anthropic-only" in p for p in out.problems)


def test_a_skipped_slot_exits_22(tmp_path):
    res = resolution(skipped_slots=[{"slot_id": "advauth", "reason": "exhausted"}])
    out = run(tmp_path, resolver=fake_resolver(res))
    assert out.code == 22 and any("skipped slots: advauth" in p for p in out.problems)


def test_a_short_panel_exits_22(tmp_path):
    out = run(tmp_path, resolver=fake_resolver(resolution(STANDARD[:4])))
    assert out.code == 22 and any("4 reviewers" in p for p in out.problems)


def test_a_model_with_no_class_exits_22(tmp_path):
    odd = [*STANDARD[:4], "mystery-9"]
    out = run(tmp_path, resolver=fake_resolver(resolution(odd)))
    assert out.code == 22 and any("mystery-9 has no class" in p for p in out.problems)


def test_a_model_of_class_haiku_exits_22(tmp_path):
    haiku = [*STANDARD[:4], "claude-haiku-5-5"]
    out = run(tmp_path, resolver=fake_resolver(resolution(haiku)))
    assert out.code == 22 and any("class haiku" in p for p in out.problems)


def test_a_resolver_error_exits_22(tmp_path):
    def broken(config, **kwargs):
        raise ValueError("no model available")

    out = run(tmp_path, resolver=broken)
    assert out.code == 22 and "no model available" in out.problems[0]


def test_a_missing_seat_file_exits_1(tmp_path):
    missing = rs.seat_agent("grok-4.7")
    out = run(tmp_path, agent_dirs=[install(tmp_path, skip=(missing,))])
    assert out.code == 1 and any(missing in p for p in out.problems)


def test_a_missing_constant_file_exits_1_for_the_full_pipeline_only(tmp_path):
    out = run(tmp_path, agent_dirs=[install(tmp_path, skip=("decide-grader",))])
    assert out.code == 1 and any("decide-grader" in p for p in out.problems)
    quick = make_request(tmp_path, config="quick-t3")
    res = resolution(["glm-5.4"])
    folder = install(tmp_path / "q", models=["glm-5.4"], constants=False)
    out = run(
        tmp_path,
        quick,
        resolver=fake_resolver(res),
        agent_dirs=[folder],
        expected_reviewers=1,
    )
    assert (out.code, out.state) == (0, "smoke-needed")


def test_claude_code_subagent_model_set_exits_1(tmp_path):
    out = run(tmp_path, environ={"CLAUDE_CODE_SUBAGENT_MODEL": "claude-gw-glm-5.4"})
    assert out.code == 1 and any(
        "CLAUDE_CODE_SUBAGENT_MODEL" in p for p in out.problems
    )


def settings_with(tmp_path, matcher, script_text, event="PreToolUse"):
    script = tmp_path / "hook.sh"
    script.write_text(script_text, encoding="utf-8")
    settings = tmp_path / "settings.json"
    settings.write_text(
        json.dumps({"hooks": {event: [{"matcher": matcher, "hooks": [{"type": "command", "command": str(script)}]}]}}),
        encoding="utf-8",
    )  # fmt: skip
    return settings


def test_a_spawn_hook_that_remaps_the_model_exits_1(tmp_path):
    remap = 'echo \'{"hookSpecificOutput": {"updatedInput": {"model": "haiku"}}}\''
    settings = settings_with(tmp_path, "Agent|Task", remap)
    out = run(tmp_path, settings_files=[settings])
    assert out.code == 1 and any("spawn hook" in p for p in out.problems)


@pytest.mark.parametrize(
    "matcher,script",
    [
        ("Bash", 'echo \'{"updatedInput": {"model": "haiku"}}\''),  # not an agent call
        ("Agent", "echo '{}'"),  # an agent hook that rewrites nothing
        ("Agent", 'echo \'{"updatedInput": {"prompt": "x"}}\''),  # rewrites no model
    ],
)
def test_other_hooks_are_not_a_remap(tmp_path, matcher, script):
    out = run(tmp_path, settings_files=[settings_with(tmp_path, matcher, script)])
    assert out.code == 0


def test_zero_decisions_exit_21_before_any_resolve_or_smoke_call(tmp_path):
    request = make_request(tmp_path, decisions=[])
    out = run(tmp_path, request, resolver=never_resolver, smoke_results={"calls": []})
    assert (out.code, out.state, out.smoke) == (21, "empty", [])
    assert not (tmp_path / "run").exists()


def test_config_and_depth_that_disagree_exit_2(tmp_path):
    out = run(tmp_path, make_request(tmp_path, config="deep", depth="quick"))
    assert out.code == 2 and any("belongs to depth" in p for p in out.problems)


def test_a_request_of_another_schema_exits_22(tmp_path):
    assert run(tmp_path, make_request(tmp_path, schema="decide-request/2")).code == 22


def test_a_configuration_with_no_panel_and_no_seat_has_no_preflight(tmp_path):
    out = run(tmp_path, make_request(tmp_path, config="v0"))
    assert out.code == 2 and "no preflight" in out.problems[0]


# ---- an eval arm's frozen values (M05) ----


def frozen_of(res=None, flags=None):
    res = res or resolution()
    return {
        "template_sha256": res["template_sha256"],
        "tiers_sha256": res["tiers_sha256"],
        "flags": flags or dict(FLAGS),
        "models": [r["model"] for r in res["reviewers"]],
    }


def test_matching_frozen_values_pass(tmp_path):
    assert run(tmp_path, frozen=frozen_of()).code == 0


@pytest.mark.parametrize(
    "key,value,needle",
    [
        ("template_sha256", "x" * 64, "template hash"),
        ("tiers_sha256", "y" * 64, "tier-file hash"),
        ("flags", {**FLAGS, "strict_distinct": False}, "flags"),
        ("models", [*STANDARD[:4], "gpt-6.1-sol"], "resolved models"),
    ],
)
def test_each_difference_from_the_frozen_values_exits_22(tmp_path, key, value, needle):
    frozen = frozen_of()
    frozen[key] = value
    out = run(tmp_path, frozen=frozen)
    assert out.code == 22 and any(needle in p for p in out.problems)


# ---- smoke results and the record ----


def test_good_smoke_results_write_the_preflight_record(tmp_path):
    first = run(tmp_path)
    out = run(tmp_path, smoke_results=served_for(first.smoke), session_group="g1")
    assert (out.code, out.state, out.preflight_calls) == (0, "ready", 7)
    record = json.loads(Path(out.record_path).read_text())
    assert record["schema"] == "preflight-record/1"
    assert record["identity"] == {
        "kind": "panel",
        "config": "standard",
        "template_sha256": "t" * 64,
        "tiers_sha256": "f" * 64,
    }
    assert record["session_group"] == "g1" and len(record["calls"]) == 7
    assert {c["picker_id"] for c in record["calls"]} >= {"claude-gw-glm-5.4"}


@pytest.mark.parametrize(
    "mutate",
    [
        lambda c: c.update(served_model="unknown"),
        lambda c: c.update(served_model="some-other-model"),
        lambda c: c.update(status="substituted"),
        lambda c: c.update(served_model=None),
    ],
    ids=["unknown", "different-model", "not-served", "no-model"],
)
def test_a_bad_smoke_result_fails_the_record_with_exit_1(tmp_path, mutate):
    first = run(tmp_path)
    results = served_for(first.smoke)
    mutate(results["calls"][0])
    out = run(tmp_path, smoke_results=results)
    assert out.code == 1 and out.record_path is None
    assert not (tmp_path / "run" / "preflight-record.json").exists()


def test_a_missing_smoke_result_fails_with_exit_1(tmp_path):
    first = run(tmp_path)
    results = served_for(first.smoke)
    results["calls"].pop()
    out = run(tmp_path, smoke_results=results)
    assert out.code == 1 and any("no smoke result" in p for p in out.problems)


def record_for(tmp_path, request=None, **kwargs):
    first = run(tmp_path, request, **kwargs)
    out = run(
        tmp_path,
        request,
        smoke_results=served_for(first.smoke),
        session_group="g1",
        **kwargs,
    )
    return out.record_path


def test_a_valid_preflight_ref_skips_the_smoke_calls(tmp_path):
    ref = record_for(tmp_path)
    request = make_request(tmp_path, preflight_ref=ref)
    out = run(tmp_path, request, session_group="g1")
    assert (out.code, out.state, out.smoke, out.preflight_calls) == (0, "ready", [], 0)


def test_a_preflight_ref_with_other_panel_hashes_is_refused_and_the_run_smoke_calls(
    tmp_path,
):
    ref = record_for(tmp_path)
    other = resolution(tiers_sha256="z" * 64)
    out = run(
        tmp_path,
        make_request(tmp_path, preflight_ref=ref),
        resolver=fake_resolver(other),
        session_group="g1",
    )
    assert (out.code, out.state) == (0, "smoke-needed") and out.preflight_calls == 7


def test_a_preflight_ref_of_another_session_group_or_none_is_refused(tmp_path):
    ref = record_for(tmp_path)
    request = make_request(tmp_path, preflight_ref=ref)
    assert run(tmp_path, request, session_group="g2").state == "smoke-needed"
    assert run(tmp_path, request, session_group=None).state == "smoke-needed"


def test_a_missing_or_foreign_preflight_ref_is_refused(tmp_path):
    for ref in (str(tmp_path / "none.json"), str(tmp_path / "request.json")):
        (tmp_path / "request.json").write_text("{}")
        out = run(
            tmp_path, make_request(tmp_path, preflight_ref=ref), session_group="g1"
        )
        assert out.state == "smoke-needed"


# ---- a direct configuration ----


def direct_dirs(tmp_path, name="decide-seat-qwen4-max", picker="claude-gw-qwen4-max"):
    folder = tmp_path / "agents-direct"
    folder.mkdir(exist_ok=True)
    (folder / f"{name}.md").write_text(
        f"---\nname: {name}\nmodel: {picker}\n---\n\nbody\n", encoding="utf-8"
    )
    return [folder]


def test_no_direct_seat_is_a_glm_seat_and_each_has_its_shipped_file():
    """The owner, 2026-12-23: "remove glm 5.4 from all testing"."""
    for config, seat in rs.DIRECT_SEATS.items():
        assert "glm" not in seat.lower(), config
        assert (REAL_AGENTS / f"{seat}.md").is_file(), seat
    assert rs.DIRECT_SEATS["direct-t3"] == "decide-seat-qwen4-max"


def test_direct_t3_resolves_nothing_and_asserts_only_the_seat_file_and_environment(
    tmp_path,
):
    request = make_request(tmp_path, config="direct-t3")
    out = run(
        tmp_path, request, resolver=never_resolver, agent_dirs=direct_dirs(tmp_path)
    )
    assert (out.code, out.state) == (0, "smoke-needed")
    assert out.smoke == [
        {"agent": "decide-seat-qwen4-max", "picker_id": "claude-gw-qwen4-max", "requested_model": "qwen4-max", "effort": "high"}
    ]  # fmt: skip
    assert not (tmp_path / "run" / "panel-resolution.json").exists()


def test_direct_t4_names_the_luna_seat_file(tmp_path):
    request = make_request(tmp_path, config="direct-t4")
    dirs = direct_dirs(tmp_path, "decide-seat-gpt-6-luna", "claude-gw-gpt-6-luna")
    out = run(tmp_path, request, resolver=never_resolver, agent_dirs=dirs)
    assert out.code == 0 and out.smoke[0]["agent"] == "decide-seat-gpt-6-luna"


def test_a_direct_run_fails_only_on_its_seat_file_and_the_environment(tmp_path):
    request = make_request(tmp_path, config="direct-t3")
    empty = tmp_path / "empty-agents"
    empty.mkdir()
    out = run(tmp_path, request, resolver=never_resolver, agent_dirs=[empty])
    assert out.code == 1 and any("decide-seat-qwen4-max" in p for p in out.problems)
    out = run(
        tmp_path, request, resolver=never_resolver, agent_dirs=direct_dirs(tmp_path),
        environ={"CLAUDE_CODE_SUBAGENT_MODEL": "x"},
    )  # fmt: skip
    assert out.code == 1


def test_a_direct_record_holds_the_configuration_and_the_seat_digest_not_panel_hashes(
    tmp_path,
):
    request = make_request(tmp_path, config="direct-t3")
    dirs = direct_dirs(tmp_path)
    kwargs = dict(resolver=never_resolver, agent_dirs=dirs)
    first = run(tmp_path, request, **kwargs)
    out = run(
        tmp_path,
        request,
        smoke_results=served_for(first.smoke),
        session_group="g1",
        **kwargs,
    )
    record = json.loads(Path(out.record_path).read_text())
    digest = hashlib.sha256(
        (dirs[0] / "decide-seat-qwen4-max.md").read_bytes()
    ).hexdigest()
    assert record["identity"] == {
        "kind": "direct",
        "config": "direct-t3",
        "seat_file_sha256": digest,
    }
    assert "template_sha256" not in json.dumps(record)
    ref = out.record_path
    again = run(
        tmp_path,
        make_request(tmp_path, config="direct-t3", preflight_ref=ref),
        session_group="g1",
        **kwargs,
    )
    assert (again.state, again.preflight_calls) == ("ready", 0)


def test_a_direct_record_is_refused_for_the_other_direct_configuration(tmp_path):
    t3 = make_request(tmp_path, config="direct-t3")
    dirs = direct_dirs(tmp_path)
    dirs = [
        *dirs,
        *direct_dirs(tmp_path, "decide-seat-gpt-6-luna", "claude-gw-gpt-6-luna"),
    ]
    kwargs = dict(resolver=never_resolver, agent_dirs=dirs)
    first = run(tmp_path, t3, **kwargs)
    ref = run(
        tmp_path,
        t3,
        smoke_results=served_for(first.smoke),
        session_group="g1",
        **kwargs,
    ).record_path
    t4 = make_request(tmp_path, config="direct-t4", preflight_ref=ref)
    out = run(tmp_path, t4, session_group="g1", **kwargs)
    assert (
        out.state == "smoke-needed"
        and out.smoke[0]["agent"] == "decide-seat-gpt-6-luna"
    )


# ---- the real resolver and the command ----


@pytest.fixture
def no_installed_copy(tmp_path_factory, monkeypatch):
    """An empty working folder and an empty HOME, so only the package can supply a panel."""
    monkeypatch.chdir(tmp_path_factory.mktemp("cwd"))
    monkeypatch.setenv("HOME", str(tmp_path_factory.mktemp("home")))
    monkeypatch.delenv("CLAUDE_CODE_SUBAGENT_MODEL", raising=False)


@pytest.mark.parametrize("config", sorted(rs.CONFIG_PANEL))
def test_every_panel_is_found_in_the_package_with_no_installed_copy(
    config, no_installed_copy
):
    packaged = Path(superclaude.__file__).resolve().parent / rs.SKILL
    name = rs.CONFIG_PANEL[config]
    assert rs.find_panel_file(name) == packaged / f"{name}.json"


def test_the_real_resolver_on_the_packaged_standard_panel_and_the_shipped_seat_files(
    tmp_path, no_installed_copy
):
    out = pf.run_preflight(
        make_request(tmp_path),
        agent_dirs=[REAL_AGENTS],
        settings_files=[],
        environ={},
    )
    assert (out.code, out.problems) == (0, [])
    resolved = json.loads(Path(out.resolution_path).read_text())
    assert resolved["environment"] == "gateway" and resolved["skipped_slots"] == []
    agents = {c["agent"] for c in out.smoke}
    seats = {rs.seat_agent(r["model"]) for r in resolved["reviewers"]}
    assert seats and seats | {"decide-grader"} <= agents  # seats and constants


def test_the_command_prints_the_smoke_calls_and_the_stub_text_is_gone(
    tmp_path, no_installed_copy, monkeypatch
):
    monkeypatch.setattr(contract, "NOT_READY", ())  # test_switched_off.py
    request = make_request(tmp_path)
    path = tmp_path / "request.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    out = CliRunner().invoke(
        main,
        ["review", "decide", "preflight", "--request", str(path), "--agents-dir", str(REAL_AGENTS), "--settings", str(tmp_path / "none.json")],
    )  # fmt: skip
    assert "not built" not in out.output
    assert out.exit_code == 0, out.output
    state = json.loads(out.output.strip().splitlines()[-1])
    assert state["state"] == "smoke-needed" and state["preflight_calls"] == len(
        state["smoke"]
    )


def test_the_command_exits_21_for_an_empty_request_and_2_for_an_unreadable_one(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(contract, "NOT_READY", ())  # test_switched_off.py
    path = tmp_path / "request.json"
    path.write_text(json.dumps(make_request(tmp_path, decisions=[])), encoding="utf-8")
    runner = CliRunner()
    empty = runner.invoke(
        main, ["review", "decide", "preflight", "--request", str(path)]
    )
    assert empty.exit_code == 21
    bad = runner.invoke(
        main, ["review", "decide", "preflight", "--request", str(tmp_path / "x.json")]
    )
    assert bad.exit_code == 2


# ---- one row per model id, files that follow no link, and the run folder only ----


@pytest.mark.parametrize(
    "served",
    [("unknown", None), (None, "unknown"), (None, None)],
    ids=["unknown-then-good", "good-then-unknown", "two-good"],
)
def test_two_rows_for_one_model_id_fail_and_write_no_record(tmp_path, served):
    first = run(tmp_path)
    results = served_for(first.smoke)
    good = dict(results["calls"][0])
    pair = [{**good, "served_model": s} if s else dict(good) for s in served]
    results["calls"][0:1] = pair
    out = run(tmp_path, smoke_results=results, session_group="g1")
    assert out.code == 1 and any("2 smoke results" in p for p in out.problems)
    assert not (tmp_path / "run" / "preflight-record.json").exists()


@pytest.mark.parametrize(
    "results", [[], {"calls": None}, {"calls": ["x"]}, "text"], ids=str
)
def test_a_smoke_file_of_the_wrong_shape_fails_with_exit_1(tmp_path, results):
    out = run(tmp_path, smoke_results=results)
    assert out.code == 1 and any("calls" in p for p in out.problems)


@pytest.mark.parametrize("name", ["panel-resolution.json", "preflight-record.json"])
def test_a_link_planted_at_an_output_name_is_replaced_and_not_followed(tmp_path, name):
    outside = tmp_path / "outside.txt"
    outside.write_text("untouched", encoding="utf-8")
    run_dir = tmp_path / "run"
    run_dir.mkdir()
    (run_dir / name).symlink_to(outside)
    first = run(tmp_path)
    out = run(tmp_path, smoke_results=served_for(first.smoke), session_group="g1")
    assert out.code == 0
    assert outside.read_text(encoding="utf-8") == "untouched"
    assert (run_dir / name).is_file() and not (run_dir / name).is_symlink()


def command(path, *extra):
    return CliRunner().invoke(
        main, ["review", "decide", "preflight", "--request", str(path), *extra]
    )


def test_there_is_no_option_that_moves_the_output(tmp_path):
    path = tmp_path / "request.json"
    path.write_text(json.dumps(make_request(tmp_path)), encoding="utf-8")
    elsewhere = tmp_path / "elsewhere"
    out = command(path, "--output-dir", str(elsewhere))
    assert out.exit_code == 2 and not elsewhere.exists()


def test_the_command_refuses_a_linked_output_folder(tmp_path):
    (tmp_path / "real").mkdir()
    (tmp_path / "run").symlink_to(tmp_path / "real")
    path = tmp_path / "request.json"
    path.write_text(json.dumps(make_request(tmp_path)), encoding="utf-8")
    out = command(path)
    assert out.exit_code == 2 and list((tmp_path / "real").iterdir()) == []


def test_a_repeated_key_in_an_input_file_exits_2(tmp_path):
    path = tmp_path / "request.json"
    path.write_text(json.dumps(make_request(tmp_path)), encoding="utf-8")
    smoke = tmp_path / "smoke.json"
    smoke.write_text('{"calls": [], "calls": []}', encoding="utf-8")
    assert command(path, "--smoke-results", str(smoke)).exit_code == 2


# ---- the served model of a test call, read by agent id ----


def session_rows(plan, tmp_path, monkeypatch, served=None):
    """What the session writes after its test calls, and the proxy log those calls left."""
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "home"))
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(tmp_path / "proxy.log"))
    rows, log = [], ""
    for n, call in enumerate(plan):
        model = (served or {}).get(call["picker_id"]) or call["requested_model"]
        log += (
            f"2026-12-23T10:00:0{n} AGENT asked={call['picker_id']} agent=a{n} "
            f"served={model or 'claude-haiku-5-5'}\n"
        )
        rows.append({"picker_id": call["picker_id"], "agent_id": f"a{n}"})
    (tmp_path / "proxy.log").write_text(log, encoding="utf-8")
    return {"calls": rows}


def test_a_standard_check_with_a_haiku_seat_passes_on_matching_agent_lines(
    tmp_path, monkeypatch
):
    plan = run(tmp_path).smoke
    assert "haiku" in [c["picker_id"] for c in plan]
    results = pf._served_rows(session_rows(plan, tmp_path, monkeypatch))
    out = run(tmp_path, smoke_results=results, session_group="g1")
    assert (out.code, out.state, out.problems) == (0, "ready", [])
    record = json.loads(Path(out.record_path).read_text(encoding="utf-8"))
    served = {c["picker_id"]: c["served_model"] for c in record["calls"]}
    assert served["haiku"] == "claude-haiku-5-5"


def test_another_served_model_for_a_named_seat_still_fails_the_check(
    tmp_path, monkeypatch
):
    plan = run(tmp_path).smoke
    other = {picker_of("qwen4-max"): "kimi-k3"}
    results = pf._served_rows(session_rows(plan, tmp_path, monkeypatch, other))
    out = run(tmp_path, smoke_results=results)
    assert out.code == 1
    assert any("asked for qwen4-max, served kimi-k3" in p for p in out.problems)


def test_a_test_call_with_no_agent_line_or_no_agent_id_is_not_served(
    tmp_path, monkeypatch
):
    plan = run(tmp_path).smoke
    rows = session_rows(plan, tmp_path, monkeypatch)
    rows["calls"][0]["agent_id"] = "never-seen"
    del rows["calls"][1]["agent_id"]
    rows["calls"][2]["served_model"] = plan[2]["requested_model"]  # the session's word
    rows["calls"][2]["agent_id"] = "also-never-seen"
    out = run(tmp_path, smoke_results=pf._served_rows(rows))
    assert out.code == 1 and len(out.problems) == 3
    assert all("served model is 'unknown'" in p for p in out.problems)


def test_a_text_that_is_no_agent_id_exits_2(tmp_path, monkeypatch):
    monkeypatch.setattr(contract, "NOT_READY", ())
    path = tmp_path / "request.json"
    path.write_text(json.dumps(make_request(tmp_path)), encoding="utf-8")
    smoke = tmp_path / "smoke.json"
    smoke.write_text(
        json.dumps({"calls": [{"picker_id": "haiku", "agent_id": "../x"}]}),
        encoding="utf-8",
    )
    out = command(path, "--smoke-results", str(smoke))
    assert out.exit_code == 2 and not (tmp_path / "run").exists()


@pytest.mark.parametrize("fault", ["transcript", "log"])
def test_a_transcript_or_log_that_cannot_be_read_exits_2(tmp_path, monkeypatch, fault):
    monkeypatch.setattr(contract, "NOT_READY", ())
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "home"))
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(tmp_path / "proxy.log"))
    if fault == "transcript":  # a time stamp that is no time
        folder = tmp_path / "home/projects/p/s/subagents"
        folder.mkdir(parents=True)
        line = {"type": "user", "timestamp": "not a time"}
        (folder / "agent-a1.jsonl").write_text(json.dumps(line) + "\n")
    else:

        def unreadable(agent_id, lines):
            raise PermissionError("proxy.log")

        monkeypatch.setattr(quick, "_proxy_slice", unreadable)
    path = tmp_path / "request.json"
    path.write_text(json.dumps(make_request(tmp_path)), encoding="utf-8")
    smoke = tmp_path / "smoke.json"
    smoke.write_text(
        json.dumps({"calls": [{"picker_id": "haiku", "agent_id": "a1"}]}),
        encoding="utf-8",
    )
    out = command(path, "--smoke-results", str(smoke))
    assert out.exit_code == 2 and "bad smoke results" in out.output
    assert out.exception.code == 2 and not (tmp_path / "run").exists()


def test_help_documents_both_modes():
    out = CliRunner().invoke(main, ["review", "decide", "preflight", "--help"])
    assert out.exit_code == 0
    text = " ".join(out.output.split())
    assert "Panel mode" in text and "Direct mode" in text


def test_hook_settings_of_the_wrong_shape_are_skipped_and_a_bad_matcher_counts(
    tmp_path,
):
    hook = {"command": "echo updatedInput model"}
    shapes = [
        {"hooks": None},
        {"hooks": {"PreToolUse": None, "SubagentStart": 5}},
        {"hooks": {"PreToolUse": [None, "x", {"matcher": 5}, {"hooks": None}]}},
        {"hooks": {"PreToolUse": [{"hooks": [None, {"command": None}]}]}},
        [],
    ]
    files = []
    for i, shape in enumerate(shapes):
        files.append(tmp_path / f"s{i}.json")
        files[-1].write_text(json.dumps(shape))
    assert pf.find_remap_hooks(files) == []
    bad = tmp_path / "bad.json"
    for matcher in ("(", 5, "a{4294967296}"):
        entry = {"matcher": matcher, "hooks": [hook]}
        bad.write_text(json.dumps({"hooks": {"PreToolUse": [entry]}}))
        assert len(pf.find_remap_hooks([bad])) == 1, matcher
