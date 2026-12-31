"""`review manifest advance`: the identity record of each collected reviewer of a panel run."""

from __future__ import annotations

import json
import subprocess
import sys
import threading

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import identity as idn
from superclaude.cli.review import manifest as mf
from superclaude.cli.review import manifest_cmd

H = "a" * 64
SEATS = {
    "t5a-1": ("muse-wonder-1.0", None),
    "t5b-1": ("gpt-6.1-sol", None),
    "t5c-1": ("claude-sonnet-5-6", "sonnet"),
}


@pytest.fixture(autouse=True)
def proxy_log(tmp_path, monkeypatch):
    for name in ("SUPERCLAUDE_REVIEW_TIERS", "SUPERCLAUDE_REVIEW_ENV", "T3Model01"):
        monkeypatch.delenv(name, raising=False)
    log = tmp_path / "proxy.log"
    log.write_text("")
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(log))
    monkeypatch.setattr(idn, "LOG_WAIT_S", 0)
    return log


def answered(log, agent: str, served: str) -> None:
    with log.open("a") as handle:
        handle.write(
            f"2026-12-30T10:00:00 AGENT asked=claude-gw-x agent={agent} served={served}\n"
        )


def manifest_run(*args):
    return CliRunner().invoke(main, ["review", "manifest", *args])


def init(out, tree="tree-1", engine="panel", author=None):
    snap = out / f"{tree}.yaml"
    snap.write_text(f"input_tree_sha256: '{(tree[-1] * 64)}'\n")
    res = manifest_run(
        "init", "--out", str(out), "--run-id", "run:1", "--snapshot", str(snap),
        "--template-sha256", H, "--tiers-sha256", H, "--brief-template-sha256", H,
        "--schema-id", "review-panel/1",
        "--t2-engine-requested", engine, "--t2-engine-effective", engine,
        *(["--author-class", author] if author else []),
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    return json.loads(res.stdout)


def dispatched(out, resolution=True, engine="panel", tree="tree-1"):
    init(out, tree, engine)
    payload = out / "resolved.json"
    payload.write_text(json.dumps({"reviewers_requested": 3, "reviewers_resolved": 3}))
    for args in (["resolved", "--payload", str(payload)], ["dispatched"]):
        res = manifest_run("advance", "--out", str(out), "--stage", *args)
        assert res.exit_code == 0, res.output
    if resolution:
        (out / "panel/resolution.json").write_text(
            json.dumps(
                {
                    "template_id": "wonsol",
                    "environment": "gateway",
                    "review_kind": "first",
                    "reviewers": [
                        {
                            "reviewer_id": rid,
                            "model": model,
                            "launch": launch,
                            "strategy": "fixed",
                            "fallback_depth": 0,
                            "stand_in": False,
                        }
                        for rid, (model, launch) in SEATS.items()
                    ],
                }
            )
        )


def record(out, rid, agent=None, completion="complete", attempt="1", *extra):
    args = [
        "advance", "--out", str(out), "--stage", "collected", "--reviewer-id", rid,
        "--attempt-id", attempt, "--completion", completion,
    ]  # fmt: skip
    if agent:
        args += ["--agent-id", agent]
    return manifest_run(*args, *extra)


def close(out):
    return manifest_run("advance", "--out", str(out), "--stage", "collected")


def attempts(out) -> dict:
    manifest = json.loads((out / "panel/manifest.json").read_text())
    return {a["reviewer_id"]: a for a in manifest["attempts"]}


def rows(out) -> list[dict]:
    return idn.read_rows(out, "run:1")


def test_one_command_writes_the_record_and_its_row(tmp_path, proxy_log):
    dispatched(tmp_path)
    answered(proxy_log, "ag1", "gpt-6.1-sol")
    res = record(tmp_path, "t5b-1", "ag1")
    assert res.exit_code == 0, res.output
    identity = attempts(tmp_path)["t5b-1"]["identity"]
    assert identity["requested_model"] == identity["served_model"] == "gpt-6.1-sol"
    assert (identity["status"], identity["fallback_used"]) == ("served", "no")
    (row,) = rows(tmp_path)
    assert row["run_id"] == idn.telemetry_run_id("run:1") != "run:1"
    assert row["record_id"] == idn.row_id("run:1", "reflect-pre", 1, "t5b-1", 1)
    assert row["call_evidence"]["status"] == "served"
    assert row["model_identity"]["agent_id"] == "ag1"
    assert (
        record(tmp_path, "t5c-1", "ag2").exit_code == 0
        and rows(tmp_path)[-1]["model"]["launch"] == "sonnet"
    )


def test_without_an_agent_id_or_a_resolution_the_record_says_unknown(
    tmp_path, proxy_log
):
    dispatched(tmp_path, resolution=False)
    answered(proxy_log, "ag1", "gpt-6.1-sol")
    assert record(tmp_path, "t5a-1", "ag1").exit_code == 0
    assert record(tmp_path, "t5b-1", completion="failed").exit_code == 0
    for rid in ("t5a-1", "t5b-1"):
        identity = attempts(tmp_path)[rid]["identity"]
        assert (identity["requested_model"], identity["status"]) == ("", "unknown")


def test_a_failure_reason_is_stored_on_the_record(tmp_path):
    dispatched(tmp_path)
    res = record(
        tmp_path, "t5a-1", None, "failed", "1",
        "--failure-reason", "agent_type_not_found",
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    assert attempts(tmp_path)["t5a-1"]["identity"]["reason"] == "agent_type_not_found"
    bad = record(
        tmp_path, "t5b-1", None, "failed", "1", "--failure-reason", "two words"
    )
    assert bad.exit_code == 1
    assert "t5b-1" not in attempts(tmp_path)


def test_a_log_line_that_arrives_late_is_read_and_the_first_value_is_final(
    tmp_path, proxy_log, monkeypatch
):
    dispatched(tmp_path)
    monkeypatch.setattr(idn, "LOG_WAIT_S", 5.0)
    timer = threading.Timer(0.4, answered, (proxy_log, "ag1", "gpt-6.1-sol"))
    timer.start()
    assert record(tmp_path, "t5b-1", "ag1").exit_code == 0
    timer.join()
    first = attempts(tmp_path)["t5b-1"]["identity"]
    assert first["status"] == "served"
    answered(proxy_log, "ag1", "muse-ember-1.1")
    assert record(tmp_path, "t5b-1", "ag1").exit_code == 0
    assert attempts(tmp_path)["t5b-1"]["identity"] == first
    assert len(rows(tmp_path)) == 1


@pytest.mark.parametrize("second", ["ag2", "ag1"])
def test_another_agent_id_for_one_attempt_is_an_error(tmp_path, second):
    dispatched(tmp_path)
    assert record(tmp_path, "t5a-1", "ag1").exit_code == 0
    res = record(tmp_path, "t5a-1", second)
    assert res.exit_code == (0 if second == "ag1" else 1), res.output
    assert attempts(tmp_path)["t5a-1"]["identity"]["agent_id"] == "ag1"
    assert len(rows(tmp_path)) == 1


def test_one_agent_id_serves_one_reviewer_of_a_round(tmp_path):
    dispatched(tmp_path)
    assert record(tmp_path, "t5a-1", "ag1").exit_code == 0
    res = record(tmp_path, "t5b-1", "ag1")
    assert res.exit_code == 1 and "another reviewer" in res.output
    assert "t5b-1" not in attempts(tmp_path) and len(rows(tmp_path)) == 1


def test_a_changed_plan_under_one_run_id_gets_a_new_row(tmp_path):
    dispatched(tmp_path)
    assert record(tmp_path, "t5a-1", "ag1").exit_code == 0
    dispatched(tmp_path, tree="tree-2")
    assert record(tmp_path, "t5a-1", "ag9").exit_code == 0
    assert [r["round"] for r in rows(tmp_path)] == [1, 2]
    assert len({r["record_id"] for r in rows(tmp_path)}) == 2


def test_parallel_records_are_all_kept(tmp_path):
    dispatched(tmp_path)
    code = "from superclaude.cli.main import main; main()"
    procs = [
        subprocess.Popen(
            [
                sys.executable,
                "-c",
                code,
                "review",
                "manifest",
                "advance",
                "--out",
                str(tmp_path),
                "--stage",
                "collected",
                "--reviewer-id",
                rid,
                "--attempt-id",
                "1",
                "--completion",
                "complete",
            ]
        )  # fmt: skip
        for rid in SEATS
    ]
    assert [p.wait(timeout=120) for p in procs] == [0, 0, 0]
    assert set(attempts(tmp_path)) == set(SEATS)
    assert len(rows(tmp_path)) == 3


def test_a_stop_between_the_two_writes_is_repaired_by_the_same_command(
    tmp_path, monkeypatch
):
    dispatched(tmp_path)

    def stop(*_args):
        raise OSError("stopped")

    with monkeypatch.context() as patched:
        patched.setattr(idn, "append_row", stop)
        assert record(tmp_path, "t5a-1", "ag1").exit_code == 1
    assert "identity" in attempts(tmp_path)["t5a-1"] and rows(tmp_path) == []
    assert record(tmp_path, "t5a-1", "ag1").exit_code == 0
    assert len(rows(tmp_path)) == 1


def test_closing_collected_writes_a_missing_row_first(tmp_path):
    dispatched(tmp_path)
    for n, rid in enumerate(SEATS):
        assert record(tmp_path, rid, f"ag{n}").exit_code == 0
    for path in idn.telemetry_dir(tmp_path).rglob("*.jsonl"):
        path.unlink()
    assert rows(tmp_path) == []
    assert close(tmp_path).exit_code == 0
    assert sorted(r["reviewer_id"] for r in rows(tmp_path)) == sorted(SEATS)


def test_collected_needs_every_identity_and_unknown_counts(tmp_path):
    dispatched(tmp_path)
    assert record(tmp_path, "t5a-1").exit_code == 0
    assert record(tmp_path, "t5b-1").exit_code == 0
    # recorded through the library: the attempt is there, its identity is not
    path = tmp_path / "panel/manifest.json"
    manifest = mf.load(path)
    mf.record_attempt(manifest, "collected", "t5c-1", "1", "complete")
    mf.save(path, manifest)
    refused = close(tmp_path)
    assert refused.exit_code == 1, refused.output
    assert "missing for t5c-1" in refused.output
    assert "--reviewer-id t5c-1 --attempt-id 1" in refused.output
    assert record(tmp_path, "t5c-1").exit_code == 0
    assert attempts(tmp_path)["t5c-1"]["identity"]["status"] == "unknown"
    assert close(tmp_path).exit_code == 0
    assert record(tmp_path, "t5c-1").exit_code == 0  # a repeat after the stage closed
    assert len(rows(tmp_path)) == 3


def test_the_missing_attempt_repair_command_keeps_the_agent_id(tmp_path):
    dispatched(tmp_path)
    refused = close(tmp_path)
    assert refused.exit_code == 1, refused.output
    assert "--completion complete --agent-id <agent id>" in refused.output
    manifest = mf.load(tmp_path / "panel/manifest.json")
    with pytest.raises(mf.ManifestError) as library:
        mf.advance_stage(manifest, "collected")
    assert "--agent-id" not in str(library.value)


def test_the_library_gate_is_only_for_the_command(tmp_path):
    dispatched(tmp_path)
    manifest = mf.load(tmp_path / "panel/manifest.json")
    for rid in SEATS:
        mf.record_attempt(manifest, "collected", rid, "1", "complete")
    assert mf.advance_stage(manifest, "collected")


@pytest.mark.parametrize("engine", ["shadow", "legacy"])
def test_an_agent_id_under_another_engine_is_refused(tmp_path, engine):
    dispatched(tmp_path, engine=engine)
    res = record(tmp_path, "t5a-1", "ag1")
    assert res.exit_code == 1 and "no identity is written" in res.output
    assert attempts(tmp_path) == {}
    assert record(tmp_path, "t5a-1").exit_code == 0
    assert "identity" not in attempts(tmp_path)["t5a-1"]
    assert rows(tmp_path) == []


def test_an_agent_id_outside_a_collected_attempt_is_refused(tmp_path):
    dispatched(tmp_path)
    res = manifest_run(
        "advance", "--out", str(tmp_path), "--stage", "collected", "--agent-id", "ag1"
    )
    assert res.exit_code == 1 and "no identity is written" in res.output


def test_no_option_accepts_a_served_model():
    assert "--served-model" not in manifest_run("advance", "--help").output


def test_init_keeps_what_an_advance_writes_while_it_runs(tmp_path, monkeypatch):
    """`init` loads and saves the manifest under the lock `advance` takes."""
    dispatched(tmp_path)
    attempt = {
        "out": str(tmp_path),
        "stage": "collected",
        "reviewer_id": "t5b-1",
        "attempt_id": "1",
        "completion": "complete",
    }
    unset = dict.fromkeys(p.name for p in manifest_cmd.advance_cmd.params)
    other = threading.Thread(
        target=manifest_cmd.advance_cmd.callback, kwargs=unset | attempt
    )
    resume = mf.resume

    def resume_while_another_writes(*args, **kwargs):
        other.start()
        other.join(2)  # without the lock the record lands here, before init saves
        return resume(*args, **kwargs)

    monkeypatch.setattr(mf, "resume", resume_while_another_writes)
    init(tmp_path, author="claude")  # reuses the manifest and saves the author class
    other.join(30)
    assert list(attempts(tmp_path)) == ["t5b-1"]
