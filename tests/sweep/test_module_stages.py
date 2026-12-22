"""The stages of ``sweep run`` and of the sweep module (issue 1210, Task 9 of the Stage 1 plan).

Part 1 forces an internal error in each stage of ``superclaude sweep run`` and records the exact
stderr line and exit code. It was written and run against the code before the pipeline block moved
into ``sweep/module.py``, so it records the bytes of that code; it must keep passing after the move.
Part 2 (further down) tests the module itself.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.engine.allowlist import ORCA_INBOX_PEEK
from superclaude.cli.engine.contract import ModuleContext
from superclaude.cli.sweep import commands, probes, sweep_group
from superclaude.cli.sweep import module as sweep_module
from superclaude.cli.sweep.ledger import compute_counts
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
    # the sweep's own twelve reads, then the one inbox peek (Task 12 of issue 1347, stage 2)
    assert spec.allowlist.orca == (*probes.ALLOWED_ORCA, *ORCA_INBOX_PEEK.templates)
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


def test_a_root_with_no_git_folder_gives_scope_unknown_and_still_publishes(world):
    (
        world.root / ".git"
    ).rmdir()  # the fixture's empty .git folder made the scope known

    out = run_module(world)

    assert (out.ok, out.reason, out.exit_code) == (True, "scope_unknown", 0)
    assert Path(out.payload["report_path"]).is_file()
    assert (world.sweeps / "latest.json").is_file()


def test_a_git_pointer_of_an_unexpected_shape_gives_scope_unknown(world):
    (world.root / ".git").rmdir()
    (world.root / ".git").write_text("not a gitdir pointer\n", encoding="utf-8")

    assert run_module(world).reason == "scope_unknown"


def test_scope_unknown_wins_over_incomplete_coverage(world, monkeypatch):
    (world.root / ".git").rmdir()
    real = commands.to_json

    def incomplete(result, ctx, report_path):
        data = real(result, ctx, report_path)
        data["ask_coverage"] = {**data["ask_coverage"], "complete": False}
        return data

    monkeypatch.setattr(commands, "to_json", incomplete)

    assert run_module(world).reason == "scope_unknown"


def test_the_worker_accepts_scope_unknown_as_a_reason_token():
    from superclaude.cli.engine import worker

    assert worker._token(sweep_module.REASON_SCOPE, "degraded") == "scope_unknown"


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


# --- no Orca identity: the module takes the Run ledger and never asks Orca (issue 1330) ----------

RUN_CURRENT = ("orchestration", "run-current")
OTHER_RUN = "run_bbbbbbbbbbbb"
FOREIGN_RUN = "run_cccccccccccc"


def module_context_without_runs(world) -> ModuleContext:
    return ModuleContext(
        now=world.now,
        deadline=0.0,
        root=world.root,
        state_dir=world.root / ".dev" / "state-unused",
        params={},
    )


def set_identity(monkeypatch, session=None, handle=None):
    """Pin both identity variables: a developer's Orca terminal sets them and CI does not."""
    for name, value in (
        ("ORCA_AGENT_SESSION_ID", session),
        ("ORCA_TERMINAL_HANDLE", handle),
    ):
        if value is None:
            monkeypatch.delenv(name, raising=False)
        else:
            monkeypatch.setenv(name, value)


def put_run_ledger(monkeypatch, tmp_path, entries):
    """Write a Run ledger of ``(id, live_worktree_ids or None)`` entries and point the env at it."""
    runs = []
    for run_id, worktree_ids in entries:
        entry = {"id": run_id, "source": "build", "reasons": ["new"]}
        if worktree_ids is not None:
            entry["live_worktree_ids"] = worktree_ids
        runs.append(entry)
    path = tmp_path / "run-ledger.json"
    path.write_text(
        json.dumps(
            {
                "version": 1,
                "generated_at": "2026-11-08T11:30:00Z",
                "orca": {"runs_listed": 0, "worktrees_listed": 0},
                "counts": compute_counts(runs),
                "runs": runs,
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(path))
    return runs


def run_current_calls(patch_orca):
    return [c for c in patch_orca.calls if c["args"] == RUN_CURRENT]


def gather_runs(world, monkeypatch):
    """Run ``gather`` with ``collect`` recording the Run ids the module scans; return the ``SweepContext``."""
    seen = []

    def collect(ctx, runs, root, budget):
        seen.append(runs)
        return collected_input(ctx.now)

    monkeypatch.setattr(probes, "collect", collect)
    gathered = sweep_module.SweepModule().gather(module_context_without_runs(world))
    assert len(seen) == 1
    return seen[0], gathered.ctx


def test_with_no_identity_the_module_takes_the_in_scope_ledger_runs(
    world, patch_orca, monkeypatch, tmp_path
):
    set_identity(monkeypatch)
    put_run_ledger(
        monkeypatch,
        tmp_path,
        [
            (RUN, [f"wt::{world.root}/inside"]),  # a worktree of this project
            (OTHER_RUN, ["wt::/elsewhere/not/this/project"]),  # another project's
        ],
    )

    scanned, ctx = gather_runs(world, monkeypatch)

    assert run_current_calls(patch_orca) == []
    assert scanned == (RUN,)
    assert ctx.bound_runs == ()
    assert "Run ledger" in ctx.run_source


def test_with_no_identity_and_no_ledger_the_failure_shows(
    world, patch_orca, monkeypatch, tmp_path
):
    set_identity(monkeypatch)
    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "none.json"))

    with pytest.raises(probes.BindingError, match="no Orca identity"):
        sweep_module.SweepModule().gather(module_context_without_runs(world))

    assert run_current_calls(patch_orca) == []


def test_a_terminal_handle_lets_the_module_ask_orca_once(
    world, patch_orca, monkeypatch, tmp_path
):
    set_identity(monkeypatch, handle="term_handle_1")
    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "none.json"))
    patch_orca.respond(RUN_CURRENT, RUN)

    scanned, ctx = gather_runs(world, monkeypatch)

    assert len(run_current_calls(patch_orca)) == 1
    assert (scanned, ctx.bound_runs) == ((RUN,), (RUN,))


def test_a_blank_session_id_counts_as_no_identity(
    world, patch_orca, monkeypatch, tmp_path
):
    set_identity(monkeypatch, session="   ")
    put_run_ledger(monkeypatch, tmp_path, [(RUN, None)])

    scanned, _ = gather_runs(world, monkeypatch)

    assert run_current_calls(patch_orca) == []
    assert scanned == (RUN,)


def test_a_foreign_run_answer_is_never_asked_for_without_identity(
    world, patch_orca, monkeypatch, tmp_path
):
    set_identity(monkeypatch)
    put_run_ledger(monkeypatch, tmp_path, [(RUN, None)])
    patch_orca.respond(RUN_CURRENT, FOREIGN_RUN)  # the lone terminal Orca would guess

    scanned, _ = gather_runs(world, monkeypatch)

    assert run_current_calls(patch_orca) == []
    assert scanned == (RUN,)  # the ledger Run, never the foreign one


def test_a_ledger_of_only_out_of_scope_runs_still_gives_a_success(
    world, patch_orca, monkeypatch, tmp_path
):
    # Pinning test: this is what --run does today; a later change must be deliberate.
    set_identity(monkeypatch)
    runs = put_run_ledger(
        monkeypatch, tmp_path, [(RUN, ["wt::/elsewhere/a"]), (OTHER_RUN, ["wt::/b"])]
    )
    scope = commands.project_scope(world.root)
    assert not any(commands.ledger_entry_in_scope(entry, scope) for entry in runs)
    mod = sweep_module.SweepModule()
    ctx = module_context_without_runs(world)

    out = mod.output(mod.process(mod.ingest(mod.gather(ctx), ctx), ctx), ctx)

    assert (out.ok, out.exit_code) == (True, 0)
    assert "Run ids from the Run ledger" in Path(out.payload["report_path"]).read_text()
    assert run_current_calls(patch_orca) == []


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


# --- the 7-day inactivity cutoff of the ledger fallback (issue 1347) ---------------------------


def put_entries_ledger(monkeypatch, tmp_path, entries):
    """Write a Run ledger of full entry dicts (the sweep clock of the ``world`` fixture is 2026-11-08 12:00Z)."""
    path = tmp_path / "run-ledger.json"
    path.write_text(
        json.dumps(
            {
                "version": 1,
                "generated_at": "2026-11-08T11:30:00Z",
                "orca": {"runs_listed": 0, "worktrees_listed": 0},
                "counts": compute_counts(entries),
                "runs": entries,
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(path))


def test_with_no_identity_the_ledger_fallback_leaves_out_runs_idle_over_seven_days(
    world, patch_orca, monkeypatch, tmp_path
):
    """A ledger shaped like the live one: 16 entries, 11 of them idle for more than 7 days."""
    set_identity(monkeypatch)
    inside = [f"wt::{world.root}/inside"]

    def entry(n, reasons, last_active, worktree_ids):
        return {
            "id": f"run_{n:012x}",
            "source": "build",
            "reasons": reasons,
            "last_active_at": last_active,
            "live_worktree_ids": worktree_ids,
        }

    recent = [
        entry(1, ["live_worktree"], "2026-11-08T09:00:00Z", inside),
        entry(2, ["live_worktree"], "2026-11-07T09:00:00Z", inside),
        *(entry(n, ["unfinished_task"], "2026-11-06T09:00:00Z", []) for n in (3, 4, 5)),
    ]
    idle = [
        entry(n, ["unfinished_task"], f"2026-10-{10 + n:02d}T09:00:00Z", [])
        for n in range(6, 17)
    ]
    put_entries_ledger(monkeypatch, tmp_path, [*idle[:5], *recent, *idle[5:]])

    scanned, ctx = gather_runs(world, monkeypatch)

    assert scanned == tuple(e["id"] for e in recent)
    assert len(scanned) == 5
    assert "11 Runs idle over 7 days left out" in ctx.run_source
    assert run_current_calls(patch_orca) == []


def test_the_ledger_fallback_header_is_unchanged_when_no_run_is_left_out(
    world, patch_orca, monkeypatch, tmp_path
):
    set_identity(monkeypatch)
    put_run_ledger(monkeypatch, tmp_path, [(RUN, None)])  # no last_active_at: as before

    scanned, ctx = gather_runs(world, monkeypatch)

    assert scanned == (RUN,)
    assert "left out" not in ctx.run_source
