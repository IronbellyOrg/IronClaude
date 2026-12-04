"""Behavior tests for the shadow record ``result.json`` written by ``apply``.

Enforcement type: EXECUTABLE (script behavior). The fixtures (table, registry,
constants file, summary) are the helpers of ``test_issue_estimate_apply.py``, built
in ``tmp_path`` with correct hashes, so the tests do not depend on the untracked
``.dev/estimation/`` folder; one test runs ``apply`` against the shipped table and
skips when the real registry is absent.
"""

import json

import pytest

from tests.skills.test_issue_estimate_apply import (
    _REAL_REGISTRY,
    _REPO_ROOT,
    _SHIPPED_CONSTANTS,
    _SHIPPED_TABLE,
    OWNERS,
    REPO,
    SHARES,
    SUMMARY,
    _cli_args,
    _run,
    _summary_with_type,
    _write_env,
    el,
)

RECORD_KEYS = {
    "run",
    "phase",
    "headline",
    "total",
    "entries",
    "basis",
    "predicted_paths",
    "agent_run_id",
    "modes",
    "working_time",
    "overhead",
    "step_ratio",
    "allowance_state",
    "projected_hours",
    "thin",
    "level",
    "class_key",
    "check",
    "isolation",
    "agent_copy",
    "status",
}
SET_OWNERS = OWNERS | {"allowance_form": "share_per_component", "allowance": SHARES}


def _apply(env, out, phase=None, repo=REPO, **kw):
    return el.apply_estimate(
        str(env.summary),
        str(env.validated),
        str(env.classified),
        str(env.table),
        str(env.constants),
        repo,
        str(env.root),
        phase,
        out=str(out),
        **kw,
    )


def _record(out):
    return json.loads((out / "result.json").read_text(encoding="utf-8"))


def _with_pieces(env, text):
    env.validated.write_text(json.dumps(el.parse_breakdown(text)))


# --- the fields -------------------------------------------------------------------


def test_the_record_holds_exactly_the_fields_of_the_design(tmp_path):
    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
    out = tmp_path / "run"
    _apply(env, out, run="run-7")
    assert set(_record(out)) == RECORD_KEYS


def test_the_record_keeps_the_three_overhead_components_apart(tmp_path):
    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
    out = tmp_path / "run"
    result = _apply(env, out)
    record = _record(out)
    assert set(record["overhead"]) == {"human_wait", "interruption", "downtime"}
    assert record["overhead"]["human_wait"]["hours"] == {"p50": 1, "n": 5}
    assert record["overhead"]["interruption"]["hours"] == {"p50": 2, "n": 5}
    assert record["overhead"]["downtime"]["hours"] == {"p50": 3, "n": 5}
    assert record["overhead"] == result["overhead"]
    assert record["overhead"]["downtime"]["share"] == {"p50": 0.3, "n": 5}


def test_the_record_carries_the_projection_the_allowance_state_and_the_figures(
    tmp_path,
):
    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
    out = tmp_path / "run"
    result = _apply(env, out)
    record = _record(out)
    assert record["projected_hours"] == pytest.approx(11.25)
    assert record["allowance_state"]["state"] == "set"
    assert record["allowance_state"]["form"] == "share_per_component"
    assert record["allowance_state"]["added_hours"] == {
        "human_wait": 3,
        "interruption": 1.5,
        "downtime": 0.75,
    }
    assert record["working_time"]["active_hours"] == {
        "p50": 6,
        "n": 5,
        "idle_s": 900,
    }
    assert record["working_time"]["elapsed_hours"]["clock_end"] == "merge"
    assert record["step_ratio"]["ratio"] == 3.0
    assert record["thin"] is False and record["level"] == "exact"
    assert record["class_key"] == {"issue_type": "Bug", "complexity": "complex"}
    assert record["status"] == "ok" and record["basis"] == result["basis"]
    assert record["check"] is None


def test_allowance_not_set_is_recorded_as_the_active_p50(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    _apply(env, out)
    record = _record(out)
    assert record["projected_hours"] == 6
    assert record["allowance_state"]["state"] == "not set"
    assert record["allowance_state"]["added_hours"] is None
    assert record["basis"].endswith("allowance not set")


def test_isolation_is_guarded_by_default(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    _apply(env, out)
    assert _record(out)["isolation"] == "guarded"


def test_isolation_instruction_only_is_recorded_when_given(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    _apply(env, out, isolation="instruction-only")
    assert _record(out)["isolation"] == "instruction-only"


def test_an_existing_record_is_never_replaced_by_different_content(tmp_path):
    out = tmp_path / "run"
    first = {"run": "r1", "total": "6"}
    assert el.write_record(str(out), first) is None
    before = (out / "result.json").read_bytes()
    # the same bytes again are fine (a retry of the same inputs)
    assert el.write_record(str(out), dict(first)) is None
    assert (out / "result.json").read_bytes() == before
    # different content is refused and the original stays
    problem = el.write_record(str(out), {"run": "r1", "total": "9"})
    assert problem is not None and "never replaced" in problem
    assert (out / "result.json").read_bytes() == before
    assert not (out / "result.json.tmp").exists()


def test_a_second_apply_with_a_failure_fallback_keeps_the_first_record(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    _apply(env, out)
    before = (out / "result.json").read_bytes()
    summary_before = env.summary.read_bytes()
    env.validated.write_text(
        json.dumps({"valid": False, "pieces": [], "total": None, "cause": "late"})
    )
    result = _apply(env, out)
    assert "never replaced" in result["record_error"]
    assert "the summary was left as it was" in result["record_error"]
    assert (out / "result.json").read_bytes() == before
    # the visible summary still tells the story of the kept record
    assert env.summary.read_bytes() == summary_before


def test_the_agent_copy_is_recorded_and_named_in_the_basis(tmp_path):
    labels = {
        "user": "; agent copy: user-level",
        "project": "; agent copy: project, identical to a vetted copy",
    }
    for copy, suffix in labels.items():
        env = _write_env(tmp_path / f"env-{copy}")
        out = tmp_path / f"run-{copy}"
        result = _apply(env, out, agent_copy=copy)
        record = _record(out)
        assert record["agent_copy"] == copy
        assert result["basis"].endswith(suffix) and record["basis"] == result["basis"]
        assert suffix in (env.summary).read_text(encoding="utf-8")


def test_without_an_agent_copy_the_basis_and_the_record_name_none(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    result = _apply(env, out)
    assert _record(out)["agent_copy"] == ""
    assert "agent copy" not in result["basis"]


def test_the_agent_copy_is_added_to_a_failure_basis_when_an_agent_ran(tmp_path):
    env = _write_env(tmp_path / "env")
    env.validated.write_text(
        json.dumps({"valid": False, "pieces": [], "total": None, "cause": "bad file"})
    )
    out = tmp_path / "run"
    result = _apply(env, out, agent_copy="user")
    assert result["basis"].startswith("estimate job: ")
    assert result["basis"].endswith("bad file; agent copy: user-level")


def test_an_unknown_agent_copy_is_a_bad_invocation(tmp_path):
    env = _write_env(tmp_path / "env")
    done = _run(tmp_path, *_cli_args(env, "--agent-copy", "plugin"))
    assert done.returncode == 2


def test_run_agent_run_id_and_session_mode_names_are_recorded(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    _apply(env, out, run="run-7", agent_run_id="agent-9", modes=["pragmatic", "pony"])
    record = _record(out)
    assert record["run"] == "run-7"
    assert record["agent_run_id"] == "agent-9"
    assert record["modes"] == ["pragmatic", "pony"]


def test_run_agent_run_id_and_modes_default_to_empty(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    _apply(env, out)
    record = _record(out)
    assert record["run"] == "" and record["agent_run_id"] == ""
    assert record["modes"] == []


def test_total_entries_and_the_sorted_union_of_the_predicted_paths(tmp_path):
    env = _write_env(tmp_path / "env")
    _with_pieces(
        env,
        "- a | code | 1.5 hours | src/z.py, src/a.py | one\n"
        "- b | test | 2.5 hours | src/a.py, tests/t.py | two\n"
        "- c | docs | 1 hours |  | three\n"
        "- Total: 5 hours\n",
    )
    out = tmp_path / "run"
    _apply(env, out)
    record = _record(out)
    assert record["total"] == "5"
    assert record["predicted_paths"] == ["src/a.py", "src/z.py", "tests/t.py"]
    assert record["entries"] == ["a", "b"]


def test_headline_in_phase_1_is_unchanged_and_shows_the_lines_as_they_stand(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    _apply(env, out)
    assert _record(out)["headline"] == {
        "source": "unchanged",
        "type": "- Type: bug",
        "complexity": "- Complexity: medium (rubric: `refs/claim.md`)",
        "effort_estimate": "- Effort estimate: 6 hours",
    }
    assert _record(out)["phase"] == 1


def test_headline_in_phase_2_shows_the_lines_as_written(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    _apply(env, out, phase=2)
    record = _record(out)
    assert record["phase"] == 2
    assert record["headline"] == {
        "source": "total",
        "type": "- Type: bug",
        "complexity": "- Complexity: complex",
        "effort_estimate": "- Effort estimate: 7 hours",
    }


def test_a_summary_without_headline_lines_records_null_lines(tmp_path):
    env = _write_env(tmp_path / "env", summary="# Summary\n\nText.\n")
    out = tmp_path / "run"
    _apply(env, out)
    assert _record(out)["headline"] == {
        "source": "unchanged",
        "type": None,
        "complexity": None,
        "effort_estimate": None,
    }


# --- a deterministic file written once --------------------------------------------


def test_two_runs_for_the_same_inputs_write_byte_identical_records(tmp_path):
    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
    out = tmp_path / "run"
    first_result = _apply(env, out, run="r", agent_run_id="a", modes=["x"])
    first = (out / "result.json").read_bytes()
    second_result = _apply(env, out, run="r", agent_run_id="a", modes=["x"])
    assert (out / "result.json").read_bytes() == first
    assert first_result == second_result
    assert sorted(p.name for p in out.iterdir()) == ["result.json"]


def test_the_record_is_sorted_two_space_json_with_a_trailing_newline(tmp_path):
    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
    out = tmp_path / "run"
    _apply(env, out)
    text = (out / "result.json").read_text(encoding="utf-8")
    assert text.endswith("}\n") and not text.endswith("\n\n")
    assert text == json.dumps(json.loads(text), sort_keys=True, indent=2) + "\n"
    assert text.startswith('{\n  "agent_copy"')


def test_the_run_folder_is_created_when_it_is_missing(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "a" / "b" / "run"
    _apply(env, out)
    assert (out / "result.json").is_file()


def test_no_record_is_written_without_out(tmp_path):
    env = _write_env(tmp_path / "env")
    before = {p for p in tmp_path.rglob("*")}
    result = el.apply_estimate(
        str(env.summary),
        str(env.validated),
        str(env.classified),
        str(env.table),
        str(env.constants),
        REPO,
        str(env.root),
    )
    assert "record_error" not in result
    assert not list(tmp_path.rglob("result.json"))
    assert {p for p in tmp_path.rglob("*")} == before


def test_a_record_that_cannot_be_written_is_a_result_not_a_crash(tmp_path):
    env = _write_env(tmp_path / "env")
    blocker = tmp_path / "blocker"
    blocker.write_text("a file, not a folder\n")
    result = _apply(env, blocker / "run")
    assert "cannot write the record" in result["record_error"]
    assert result["status"] == "ok"
    assert el.BEGIN_MARKER in env.summary.read_text()


# --- failures still write the record ----------------------------------------------


def test_a_missing_table_still_writes_the_record_with_the_failure_basis(tmp_path):
    env = _write_env(tmp_path / "env")
    env.table.unlink()
    out = tmp_path / "run"
    result = _apply(env, out, isolation="instruction-only")
    record = _record(out)
    assert record["basis"] == "no table: missing" == result["basis"]
    assert record["status"] == "ok" and record["thin"] is None
    assert record["working_time"] is None and record["projected_hours"] is None
    assert record["total"] == "7" and record["isolation"] == "instruction-only"


def test_an_unusable_validated_file_still_writes_the_record(tmp_path):
    env = _write_env(tmp_path / "env")
    env.validated.write_text("not json")
    out = tmp_path / "run"
    result = _apply(env, out)
    record = _record(out)
    assert (
        record["basis"].startswith("estimate job: ")
        and record["basis"] == (result["basis"])
    )
    assert record["total"] is None and record["predicted_paths"] == []
    assert record["status"] == "ok"
    assert set(record) == RECORD_KEYS


def test_an_unusable_classified_file_still_writes_the_record(tmp_path):
    env = _write_env(tmp_path / "env")
    env.classified.write_text('{"word": "weird"}')
    out = tmp_path / "run"
    _apply(env, out)
    record = _record(out)
    assert record["basis"].startswith("estimate job: ")
    assert record["entries"] == [] and record["total"] == "7"


def test_a_refused_summary_still_writes_the_record_with_the_status(tmp_path):
    env = _write_env(
        tmp_path / "env", summary=SUMMARY + "\n- Effort estimate: 1 hours\n"
    )
    out = tmp_path / "run"
    result = _apply(env, out)
    record = _record(out)
    assert result["status"] == record["status"] == "refused"
    assert record["basis"] is None and record["phase"] == 1
    assert record["headline"]["source"] == "unchanged"
    assert set(record) == RECORD_KEYS


def test_an_unreadable_summary_still_writes_the_record_with_the_status(tmp_path):
    env = _write_env(tmp_path / "env")
    env.summary.unlink()
    out = tmp_path / "run"
    _apply(env, out)
    record = _record(out)
    assert record["status"] == "failed"
    assert record["basis"] == "no table: summary unreadable"
    assert record["headline"]["type"] is None


# --- the command line -------------------------------------------------------------


def test_cli_writes_the_record_with_the_flags(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    done = _run(
        tmp_path,
        *_cli_args(
            env,
            "--out", str(out),
            "--agent-run-id", "agent-3",
            "--modes", "pragmatic, ponytail,",
            "--isolation", "instruction-only",
        ),
    )  # fmt: skip
    assert done.returncode == 0, done.stderr
    assert len(done.stdout.strip().splitlines()) == 1
    record = _record(out)
    assert record["run"] == "run-1" and record["agent_run_id"] == "agent-3"
    assert record["modes"] == ["pragmatic", "ponytail"]
    assert record["isolation"] == "instruction-only"


def test_cli_defaults_are_guarded_with_no_modes_and_no_agent_run_id(tmp_path):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    done = _run(tmp_path, *_cli_args(env, "--out", str(out)))
    assert done.returncode == 0, done.stderr
    record = _record(out)
    assert record["isolation"] == "guarded"
    assert record["modes"] == [] and record["agent_run_id"] == ""


def test_cli_two_runs_give_byte_identical_records(tmp_path):
    env = _write_env(tmp_path / "env", owners=SET_OWNERS)
    out = tmp_path / "run"
    args = _cli_args(env, "--out", str(out), "--modes", "a,b")
    assert _run(tmp_path, *args).returncode == 0
    first = (out / "result.json").read_bytes()
    assert _run(tmp_path, *args).returncode == 0
    assert (out / "result.json").read_bytes() == first


@pytest.mark.parametrize("bad", ["", "guard", "Guarded", "none", "instruction_only"])
def test_cli_a_bad_isolation_value_exits_nonzero_and_writes_nothing(tmp_path, bad):
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    before = env.summary.read_text()
    done = _run(tmp_path, *_cli_args(env, "--out", str(out), "--isolation", bad))
    assert done.returncode == 2
    assert not out.exists()
    assert env.summary.read_text() == before


def test_cli_without_out_prints_the_same_keys_and_writes_no_record(tmp_path):
    env = _write_env(tmp_path / "env")
    done = _run(tmp_path, *_cli_args(env, "--isolation", "instruction-only"))
    assert done.returncode == 0
    assert "record_error" not in json.loads(done.stdout)
    assert not list(tmp_path.rglob("result.json"))


def test_the_record_has_no_overhead_for_a_thin_class(tmp_path):
    env = _write_env(
        tmp_path / "env", adopted_arm="arm-a", summary=_summary_with_type("Feature")
    )
    out = tmp_path / "run"
    result = _apply(env, out, phase=3)  # Feature, complex has n=2, below the floor
    record = _record(out)
    assert record["thin"] is True
    assert record["overhead"] is None
    assert result["overhead"] is None
    assert record["working_time"] is None


def test_cli_record_against_the_shipped_files_when_the_real_registry_exists(tmp_path):
    if not _REAL_REGISTRY.is_file():
        pytest.skip("the real registry .dev/estimation is absent")
    env = _write_env(tmp_path / "env")
    out = tmp_path / "run"
    args = _cli_args(env, "--out", str(out))
    for flag, value in (
        ("--table", str(_SHIPPED_TABLE)),
        ("--constants", str(_SHIPPED_CONSTANTS)),
        ("--repo", "IronbellyOrg/IronClaude"),
        ("--root", str(_REPO_ROOT)),
    ):
        args[args.index(flag) + 1] = value
    assert _run(tmp_path, *args).returncode == 0
    record = _record(out)
    assert (record["projected_hours"] is None) == record["thin"]
    assert (record["working_time"] is None) == record["thin"]
    assert (record["overhead"] is None) == record["thin"]
    # phase 3: a class with no level at the floor starts with the fallback words
    rest = record["basis"].removeprefix(
        "no adopted reference class: worker breakdown total; "
    )
    assert (rest != record["basis"]) == record["thin"]
    assert rest.startswith(("reference class ", "thin evidence "))
    assert "owner values not set" not in record["basis"]
    assert "allowance total_share 0" in record["basis"]
    assert record["isolation"] == "guarded" and record["phase"] == 3
