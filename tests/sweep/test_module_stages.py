"""The stages of ``sweep run`` and of the sweep module (issue 1210, Task 9 of the Stage 1 plan).

Part 1 forces an internal error in each stage of ``superclaude sweep run`` and records the exact
stderr line and exit code. It was written and run against the code before the pipeline block moved
into ``sweep/module.py``, so it records the bytes of that code; it must keep passing after the move.
Part 2 (further down) tests the module itself.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.engine.contract import ModuleContext
from superclaude.cli.sweep import commands, probes, sweep_group
from superclaude.cli.sweep import module as sweep_module
from superclaude.cli.sweep.models import SourceCoverage, SweepInput

RUN = "run_aaaaaaaaaaaa"


@pytest.fixture
def world(sweep_root, patch_orca, patch_git, monkeypatch, fixed_now):
    """A checkout stand-in with the Orca and git seams faked: one Run, no workers, no worktree."""
    monkeypatch.setattr(probes, "read_orca_version", lambda: None)
    monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)
    patch_git.default = "## main\0"

    class _Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed_now

    monkeypatch.setattr(commands, "datetime", _Clock)
    patch_orca.respond(
        ("orchestration", "worker-list", "--run", RUN, "--json"), {"workers": []}
    )
    patch_orca.respond(
        ("orchestration", "task-list", "--ready", "--run", RUN, "--json"), {"tasks": []}
    )
    patch_orca.respond(
        ("orchestration", "task-list", "--run", RUN, "--json"), {"tasks": []}
    )
    patch_orca.respond(("worktree", "ps", "--json"), {"worktrees": []})
    root = sweep_root.root.resolve()
    return SimpleNamespace(
        sweep_root=sweep_root, root=root, sweeps=root / ".dev" / "sweeps", now=fixed_now
    )


def run_sweep(world, *args):
    return CliRunner().invoke(
        sweep_group, ["run", "--run", RUN, "--root", str(world.root), *args]
    )


def boom(*args, **kwargs):
    raise RuntimeError("boom")


# --- part 1: one internal error per stage ---------------------------------------------------


@pytest.mark.parametrize(
    ("stage", "owner", "name"),
    [
        ("collect", probes, "collect"),
        ("classify", commands, "classify_all"),
        ("render", commands, "render"),
        ("publish", commands, "_publish"),
        ("output", commands, "to_json"),
    ],
)
def test_an_internal_error_in_each_stage_prints_its_stage_and_exits_1(
    world, monkeypatch, stage, owner, name
):
    monkeypatch.setattr(owner, name, boom)

    result = run_sweep(world)

    assert (result.exit_code, result.stdout, result.stderr) == (
        1,
        "",
        f"[sweep {stage}] boom\n",
    )


def test_a_publish_error_prints_its_own_lines_and_exits_1(world, monkeypatch):
    def fail(*args, **kwargs):
        raise commands._PublishError(
            "[sweep publish] first line", "[sweep publish] second line"
        )

    monkeypatch.setattr(commands, "_publish", fail)

    result = run_sweep(world)

    assert (result.exit_code, result.stdout, result.stderr) == (
        1,
        "",
        "[sweep publish] first line\n[sweep publish] second line\n",
    )


def test_a_failed_json_pair_is_one_stderr_line_and_the_run_still_exits_0(
    world, monkeypatch
):
    real = commands._publish

    def publish(text, output_dir, now, pair_with=None):
        if pair_with is not None:
            raise commands._PublishError("[sweep publish] disk full")
        return real(text, output_dir, now, pair_with=pair_with)

    monkeypatch.setattr(commands, "_publish", publish)

    result = run_sweep(world)

    assert result.exit_code == 0
    assert result.stderr == "[sweep publish] json file not written: disk full\n"
    assert result.stdout.count("\n") == 1


def test_a_latest_file_that_is_not_written_is_one_stderr_line(world, monkeypatch):
    monkeypatch.setattr(commands, "_publish_latest", lambda text, folder: "locked")

    result = run_sweep(world)

    assert result.exit_code == 0
    assert result.stderr == "[sweep publish] latest file not written: locked\n"


def test_the_trim_lines_go_to_stderr_after_a_good_latest_write(world, monkeypatch):
    monkeypatch.setattr(
        commands,
        "_trim_history",
        lambda folder, now, retention: (
            "[sweep publish] trimmed one",
            "[sweep publish] two",
        ),
    )

    result = run_sweep(world)

    assert result.exit_code == 0
    assert result.stderr == "[sweep publish] trimmed one\n[sweep publish] two\n"


def test_an_output_folder_below_the_default_one_gets_no_latest_and_no_trim(
    world, monkeypatch
):
    monkeypatch.setattr(commands, "_publish_latest", boom)
    monkeypatch.setattr(commands, "_trim_history", boom)

    result = run_sweep(world, "--output", str(world.sweeps / "kept"))

    assert (result.exit_code, result.stderr) == (0, "")


# --- part 2: the sweep module itself --------------------------------------------------------


def module_context(world) -> ModuleContext:
    return ModuleContext(
        now=world.now,
        deadline=0.0,
        root=world.root,
        state_dir=world.root / ".dev" / "state-unused",
        params={"runs": (RUN,)},
    )


def run_module(world):
    mod = sweep_module.SweepModule()
    ctx = module_context(world)
    gathered = mod.gather(ctx)
    return mod.output(mod.process(mod.ingest(gathered, ctx), ctx), ctx)


def test_the_spec_names_the_sweep_with_the_same_policy_objects():
    spec = sweep_module.SPEC
    assert (spec.name, spec.trigger, spec.cadence_s, spec.timeout_s) == (
        "sweep",
        "engine-tick",
        300.0,
        100.0,
    )
    assert spec.allowlist.orca is probes.ALLOWED_ORCA
    assert spec.allowlist.git is probes.ALLOWED_GIT


def test_the_spec_passes_the_registry_rules():
    from superclaude.cli.engine import registry

    registry.validate([sweep_module.SPEC])


def test_a_clean_scan_gives_no_reason(world):
    out = run_module(world)

    assert (out.ok, out.reason, out.exit_code) == (True, None, 0)
    assert Path(out.payload["report_path"]).is_file()
    assert (world.sweeps / "latest.json").is_file()


def test_incomplete_coverage_gives_coverage_incomplete(world, monkeypatch):
    real = commands.to_json

    def incomplete(result, ctx, report_path):
        data = real(result, ctx, report_path)
        data["ask_coverage"] = {**data["ask_coverage"], "complete": False}
        return data

    monkeypatch.setattr(commands, "to_json", incomplete)

    out = run_module(world)

    assert (out.ok, out.reason) == (True, "coverage_incomplete")


def test_a_missing_or_non_boolean_complete_also_gives_coverage_incomplete(
    world, monkeypatch
):
    real = commands.to_json

    def not_a_bool(result, ctx, report_path):
        data = real(result, ctx, report_path)
        data["ask_coverage"] = {**data["ask_coverage"], "complete": "yes"}
        return data

    monkeypatch.setattr(commands, "to_json", not_a_bool)

    assert run_module(world).reason == "coverage_incomplete"


def test_a_latest_file_that_is_not_written_gives_latest_not_written(world, monkeypatch):
    monkeypatch.setattr(commands, "_publish_latest", lambda text, folder: "locked")

    out = run_module(world)

    assert (out.ok, out.reason) == (True, "latest_not_written")
    assert out.payload["stderr_lines"] == 1  # the line was counted, not printed


def test_incomplete_coverage_wins_over_a_latest_file_that_is_not_written(
    world, monkeypatch
):
    real = commands.to_json

    def incomplete(result, ctx, report_path):
        data = real(result, ctx, report_path)
        data["ask_coverage"] = {**data["ask_coverage"], "complete": False}
        return data

    monkeypatch.setattr(commands, "to_json", incomplete)
    monkeypatch.setattr(commands, "_publish_latest", lambda text, folder: "locked")

    assert run_module(world).reason == "coverage_incomplete"


def test_a_stage_error_in_the_module_carries_its_stage(world, monkeypatch):
    monkeypatch.setattr(commands, "render", boom)

    with pytest.raises(commands.StageError) as caught:
        run_module(world)

    assert caught.value.stage == "render"
    assert str(caught.value.cause) == "boom"


def collected_input(now):
    return SweepInput(
        orca_rows=(),
        contracts=(),
        transcripts=(),
        tab_map=(),
        worktrees=(),
        sources=(SourceCoverage("ccsession orca-tabs", "read", None, None),),
        orca_available=True,
        orca_binary="orca-ide",
        orca_version=None,
        truncated=False,
        collected_start=now,
        collected_end=now,
    )


def test_the_module_runs_from_gather_to_output_with_collect_patched(world, monkeypatch):
    calls = []

    def collect(ctx, runs, root, budget):
        calls.append((runs, root))
        return collected_input(ctx.now)

    monkeypatch.setattr(probes, "collect", collect)

    out = run_module(world)

    assert calls == [((RUN,), world.root)]  # the module scanned the given root
    assert out.ok is True
    assert Path(out.payload["report_path"]).parent == world.sweeps


def test_the_module_output_writes_nothing_to_stdout_or_stderr(
    world, monkeypatch, capsys
):
    monkeypatch.setattr(
        probes, "collect", lambda ctx, runs, root, budget: collected_input(ctx.now)
    )
    monkeypatch.setattr(commands, "_publish_latest", lambda text, folder: "locked")

    run_module(world)

    captured = capsys.readouterr()
    assert (captured.out, captured.err) == ("", "")


def test_the_module_never_reads_the_current_folder(world, monkeypatch, tmp_path):
    monkeypatch.setattr(
        probes, "collect", lambda ctx, runs, root, budget: collected_input(ctx.now)
    )
    monkeypatch.chdir(tmp_path)  # not the checkout

    out = run_module(world)

    assert Path(out.payload["report_path"]).parent == world.sweeps


def test_the_module_stage_names_match_the_run_command(world, monkeypatch):
    """The same error in the same stage gives the same words through ``run`` and the module."""
    monkeypatch.setattr(commands, "classify_all", boom)
    via_run = run_sweep(world)
    assert via_run.stderr == "[sweep classify] boom\n"

    with pytest.raises(commands.StageError) as caught:
        run_module(world)
    assert (caught.value.stage, str(caught.value.cause)) == ("classify", "boom")
