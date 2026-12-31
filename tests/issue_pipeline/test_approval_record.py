"""Task 3: the approval record helper, rows and verbs."""

from __future__ import annotations

import json
import os
import stat
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import approval_record as ar
from superclaude.cli.issue_pipeline import cli as pipeline_cli
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group

H1 = "0123456789abcdef" * 4
H2 = "fedcba9876543210" * 4
T = "2026-11-16T10:00:00Z"
# issue 1678: a person's yes to a round above the limit, as given and as the row stores it
_YES = {
    "approval_words": "yes, open round 4 of issue 5",
    "approval_date": "2026-12-26",
    "approval_source": "chat with the coordinator",
}
_STORED = {
    "words": _YES["approval_words"],
    "date": _YES["approval_date"],
    "source": _YES["approval_source"],
}
_OPTIONS = ("--approval-words", "--approval-date", "--approval-source")
_YES_ARGS = [part for pair in zip(_OPTIONS, _YES.values()) for part in pair]
_LEGACY_KEYS = {
    "kind",
    "issue",
    "stage",
    "state",
    "dispatch_id",
    "created_at",
    "updated_at",
}


@pytest.fixture
def adir(tmp_path: Path) -> Path:
    d = tmp_path / "approvals"
    ar.init_dir(d)
    return d


def _adopt_started(d: Path, issue: int = 9) -> None:
    ar.adopt_create(d, issue, "plan", T, repo="IronbellyOrg/IronClaude")
    ar.adopt_mark(d, issue, "plan", "started", "ctx_abc123", T)


def _create(d: Path, channel: str, ev: str, h: str = H1, issue: int = 9) -> dict:
    return ar.record_create(d, issue, "plan", h, channel, ev, "u_1", T)


def test_init_makes_a_private_directory_and_lock(tmp_path: Path) -> None:
    d = tmp_path / "x"
    ar.init_dir(d)
    ar.init_dir(d)  # safe to repeat
    assert stat.S_IMODE(d.stat().st_mode) == 0o700
    assert stat.S_IMODE((d / "lock").stat().st_mode) == 0o600


def test_record_create_before_init_fails_with_a_closed_reason(tmp_path: Path) -> None:
    d = tmp_path / "no-init"
    d.mkdir()
    result = CliRunner().invoke(
        issue_pipeline_group,
        [
            "record-create",
            str(d),
            "--issue",
            "9",
            "--plan-hash",
            H1,
            "--channel",
            "label",
            "--evidence-id",
            "e1",
            "--actor",
            "u1",
        ],
    )
    assert result.exit_code == 1 and result.output.strip() == "refused:not-initialized"
    assert "Traceback" not in result.output
    missing = CliRunner().invoke(
        issue_pipeline_group,
        ["record-show", str(tmp_path / "absent"), "--issue", "9", "--plan-hash", H1],
    )
    assert missing.output.strip() == "refused:no-row"


def test_after_init_the_first_call_succeeds(adir: Path) -> None:
    _adopt_started(adir)
    assert _create(adir, "label", "e1")["result"] == "created"


def test_label_then_comment_leave_one_row_with_two_evidence_entries(adir: Path) -> None:
    _adopt_started(adir)
    first = _create(adir, "label", "evt-1")
    second = _create(adir, "comment", "cmt-2")
    assert (first["result"], second["result"]) == ("created", "exists")
    row = ar.record_show(adir, 9, "plan", H1)
    assert [e["channel"] for e in row["evidence"]] == ["label", "comment"]
    assert len(list(adir.glob("approval-*.json"))) == 1
    assert row["record_id"] == "ap-9-plan-" + H1[:12]


def test_the_same_evidence_twice_is_not_appended_twice(adir: Path) -> None:
    _adopt_started(adir)
    _create(adir, "label", "evt-1")
    _create(adir, "label", "evt-1")
    assert len(ar.record_show(adir, 9, "plan", H1)["evidence"]) == 1


def test_a_different_plan_hash_makes_a_different_row(adir: Path) -> None:
    _adopt_started(adir)
    _create(adir, "label", "evt-1", H1)
    _create(adir, "label", "evt-1", H2)
    assert len(list(adir.glob("approval-*.json"))) == 2


def test_record_create_needs_an_adoption_row(adir: Path) -> None:
    with pytest.raises(ar.ApprovalError) as err:
        _create(adir, "label", "e1")
    assert err.value.reason == "no-adoption"


def test_record_mark_allows_only_forward_moves_and_revoke(adir: Path) -> None:
    _adopt_started(adir)
    _create(adir, "label", "e1")

    def mark(state: str) -> str:
        return ar.record_mark(adir, 9, "plan", H1, state, T)["row"]["state"]

    for bad in ("acked", "recorded", "bogus"):
        with pytest.raises(ar.ApprovalError) as err:
            mark(bad)
        assert err.value.reason == "bad-move"
    assert mark("instructed") == "instructed"
    with pytest.raises(ar.ApprovalError):
        mark("instructed")  # a second continuation instruction is refused
    assert mark("acked") == "acked"
    with pytest.raises(ar.ApprovalError):
        mark("instructed")  # no way back
    assert mark("revoked") == "revoked"
    with pytest.raises(ar.ApprovalError):
        mark("revoked")


@pytest.mark.parametrize("prefix", [[], ["instructed"], ["instructed", "acked"]])
def test_revoke_from_every_state_and_re_approval_reopens_the_same_row(
    adir: Path, prefix: list[str]
) -> None:
    _adopt_started(adir)
    _create(adir, "label", "e1")
    for state in prefix:
        ar.record_mark(adir, 9, "plan", H1, state, T)
    assert (
        ar.record_mark(adir, 9, "plan", H1, "revoked", T)["row"]["state"] == "revoked"
    )
    again = _create(adir, "comment", "c9")
    assert again["result"] == "exists" and again["row"]["state"] == "recorded"
    assert len(list(adir.glob("approval-*.json"))) == 1


def test_adoption_reserve_start_and_uncertain_paths(adir: Path) -> None:
    assert (
        ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")["row"][
            "state"
        ]
        == "reserved"
    )
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert err.value.reason == "uncertain-launch"
    ar.adopt_mark(adir, 5, "plan", "uncertain", None, T)
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert err.value.reason == "uncertain-launch"
    # a person settles an uncertain row after reading worker-list
    assert (
        ar.adopt_mark(adir, 5, "plan", "started", "ctx_1", T)["row"]["dispatch_id"]
        == "ctx_1"
    )
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert err.value.reason == "already-started"
    with pytest.raises(ar.ApprovalError):
        ar.adopt_mark(adir, 5, "plan", "uncertain", None, T)


def test_started_needs_a_valid_dispatch_id(adir: Path) -> None:
    ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    for bad in (None, "", "has space", "x" * 81):
        with pytest.raises(ar.ApprovalError) as err:
            ar.adopt_mark(adir, 5, "plan", "started", bad, T)
        assert err.value.reason == "bad-dispatch-id"


@pytest.mark.parametrize(
    "kwargs",
    [
        {"channel": "email"},
        {"evidence_id": "has space"},
        {"evidence_id": "x" * 81},
        {"actor": "<b>"},
        {"plan_hash": "ABC"},
        {"stage": "Plan"},
        {"issue": 0},
    ],
)
def test_stored_values_must_match_fixed_patterns(adir: Path, kwargs: dict) -> None:
    _adopt_started(adir)
    args = {
        "issue": 9,
        "stage": "plan",
        "plan_hash": H1,
        "channel": "label",
        "evidence_id": "e1",
        "actor": "u1",
        "now": T,
    }
    args.update(kwargs)
    with pytest.raises(ar.ApprovalError):
        ar.record_create(adir, **args)


def test_a_corrupt_row_is_a_closed_refusal_and_files_are_private(adir: Path) -> None:
    _adopt_started(adir)
    _create(adir, "label", "e1")
    row_file = next(adir.glob("approval-*.json"))
    assert stat.S_IMODE(row_file.stat().st_mode) == 0o600
    row_file.write_text("{not json")
    with pytest.raises(ar.ApprovalError) as err:
        ar.record_show(adir, 9, "plan", H1)
    assert err.value.reason == "row-invalid"


def test_a_symlinked_row_is_refused(adir: Path, tmp_path: Path) -> None:
    target = tmp_path / "elsewhere.json"
    target.write_text(json.dumps({"state": "recorded"}))
    (adir / "adoption-9-plan.json").symlink_to(target)
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_create(adir, 9, "plan", T, repo="IronbellyOrg/IronClaude")
    assert err.value.reason == "row-invalid"


def test_cli_round_trip_prints_closed_json(adir: Path) -> None:
    run = CliRunner()
    base = [str(adir), "--issue", "9"]
    named = ["adopt-create", *base, "--repo", "IronbellyOrg/IronClaude"]
    assert (
        json.loads(run.invoke(issue_pipeline_group, named).output)["result"]
        == "created"
    )
    run.invoke(
        issue_pipeline_group,
        ["adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_1"],
    )
    made = run.invoke(
        issue_pipeline_group,
        [
            "record-create",
            *base,
            "--plan-hash",
            H1,
            "--channel",
            "label",
            "--evidence-id",
            "e1",
            "--actor",
            "u1",
        ],
    )
    assert json.loads(made.output)["row"]["state"] == "recorded"
    marked = run.invoke(
        issue_pipeline_group,
        ["record-mark", *base, "--plan-hash", H1, "--state", "instructed"],
    )
    assert json.loads(marked.output)["row"]["state"] == "instructed"
    shown = run.invoke(issue_pipeline_group, ["record-show", *base, "--plan-hash", H1])
    assert json.loads(shown.output)["row"]["state"] == "instructed"
    again = run.invoke(
        issue_pipeline_group,
        ["record-mark", *base, "--plan-hash", H1, "--state", "instructed"],
    )
    assert (again.exit_code, again.output.strip()) == (1, "refused:bad-move")


def test_lock_held_reports_retry_with_exit_75(adir: Path) -> None:
    import fcntl

    _adopt_started(adir)
    fd = os.open(adir / "lock", os.O_RDWR)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        result = CliRunner().invoke(
            issue_pipeline_group,
            [
                "record-create",
                str(adir),
                "--issue",
                "9",
                "--plan-hash",
                H1,
                "--channel",
                "label",
                "--evidence-id",
                "e1",
                "--actor",
                "u1",
            ],
        )
    finally:
        os.close(fd)
    assert (result.exit_code, result.output.strip()) == (75, "lock-held, retry")
    # the retry appends the evidence
    assert _create(adir, "label", "e1")["result"] == "created"


def test_the_watcher_record_module_is_not_edited() -> None:
    import subprocess

    out = subprocess.run(
        [
            "git",
            "diff",
            "--stat",
            "HEAD",
            "--",
            "src/superclaude/cli/issue_watch/record.py",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    assert out.strip() == ""


# --- review findings of PR 584: stable evidence identity, revoke, row shape -----


def test_the_same_evidence_at_a_later_time_is_not_appended_again(adir: Path) -> None:
    _adopt_started(adir)
    ar.record_create(
        adir, 9, "plan", H1, "label", "evt-1", "u_1", "2026-11-16T10:00:01Z"
    )
    again = ar.record_create(
        adir, 9, "plan", H1, "label", "evt-1", "u_1", "2026-11-16T10:09:59Z"
    )
    row = ar.record_show(adir, 9, "plan", H1)
    assert again["result"] == "exists" and len(row["evidence"]) == 1
    assert (
        row["evidence"][0]["time"] == "2026-11-16T10:00:01Z"
    )  # the first recording stands


def test_replaying_old_evidence_does_not_reopen_a_revoked_row(adir: Path) -> None:
    _adopt_started(adir)
    _create(adir, "label", "evt-1")
    ar.record_mark(adir, 9, "plan", H1, "revoked", T)
    replay = ar.record_create(
        adir, 9, "plan", H1, "label", "evt-1", "u_1", "2026-11-16T11:00:00Z"
    )
    assert replay["row"]["state"] == "revoked"
    with pytest.raises(ar.ApprovalError) as err:
        ar.record_mark(
            adir, 9, "plan", H1, "instructed", T
        )  # still no continuation without fresh evidence
    assert err.value.reason == "bad-move"
    fresh = ar.record_create(adir, 9, "plan", H1, "comment", "c-new", "u_1", T)
    assert fresh["row"]["state"] == "recorded"  # genuinely new evidence reopens it


def _row_path(adir: Path, kind: str) -> Path:
    return next(adir.glob(f"{kind}-*.json"))


@pytest.mark.parametrize(
    "damage",
    [
        lambda r: r.pop("evidence"),
        lambda r: r.update(junk="x"),
        lambda r: r.update(evidence=[]),
        lambda r: r.update(evidence="nope"),
        lambda r: r.update(evidence=[{"channel": "label", "id": "e1"}]),
        lambda r: r.update(kind="adoption"),
        lambda r: r.update(issue=10),
        lambda r: r.update(plan_hash="b" * 64),
        lambda r: r.update(record_id="ap-9-plan-ffffffffffff"),
        lambda r: r.update(state="bogus"),
        lambda r: r.update(updated_at="yesterday"),
        lambda r: r.update(evidence=r["evidence"] * 2),  # the same evidence twice
    ],
)
def test_a_structurally_damaged_approval_row_is_a_closed_refusal(
    adir: Path, damage
) -> None:
    _adopt_started(adir)
    _create(adir, "label", "e1")
    path = _row_path(adir, "approval")
    row = json.loads(path.read_text())
    damage(row)
    path.write_text(json.dumps(row))
    for call in (
        lambda: ar.record_show(adir, 9, "plan", H1),
        lambda: _create(adir, "comment", "c1"),
        lambda: ar.record_mark(adir, 9, "plan", H1, "instructed", T),
    ):
        with pytest.raises(ar.ApprovalError) as err:
            call()
        assert err.value.reason == "row-invalid"
    shown = CliRunner().invoke(
        issue_pipeline_group,
        ["record-show", str(adir), "--issue", "9", "--plan-hash", H1],
    )
    assert (shown.exit_code, shown.output.strip()) == (1, "refused:row-invalid")


@pytest.mark.parametrize(
    "damage",
    [
        lambda r: r.pop("dispatch_id"),
        lambda r: r.update(extra=1),
        lambda r: r.update(state="started", dispatch_id=None),
        lambda r: r.update(state="reserved", dispatch_id="ctx_1"),
        lambda r: r.update(stage="other"),
        lambda r: r.update(kind="approval"),
    ],
)
def test_a_structurally_damaged_adoption_row_is_a_closed_refusal(
    adir: Path, damage
) -> None:
    ar.adopt_create(adir, 9, "plan", T, repo="IronbellyOrg/IronClaude")
    path = _row_path(adir, "adoption")
    row = json.loads(path.read_text())
    damage(row)
    path.write_text(json.dumps(row))
    for call in (
        lambda: ar.adopt_show(adir, 9, "plan"),
        lambda: ar.adopt_create(adir, 9, "plan", T, repo="IronbellyOrg/IronClaude"),
        lambda: ar.adopt_mark(adir, 9, "plan", "started", "ctx_2", T),
    ):
        with pytest.raises(ar.ApprovalError) as err:
            call()
        assert err.value.reason == "row-invalid"


# --- the plan-hash row is never made from claim-time fields (plan Task 11, R29) ------


@pytest.mark.parametrize("bad_hash", ["", None, "a" * 63, "A" * 64, "z" * 64, H1 + "0"])
def test_record_create_refuses_a_missing_or_malformed_plan_hash(
    adir: Path, bad_hash: object
) -> None:
    _adopt_started(adir)
    with pytest.raises(ar.ApprovalError):
        ar.record_create(adir, 9, "plan", bad_hash, "label", "e1", "u1", T)  # type: ignore[arg-type]


def test_record_create_without_the_adoption_row_refuses_even_with_a_valid_hash(
    adir: Path,
) -> None:
    with pytest.raises(ar.ApprovalError) as err:
        _create(adir, "label", "e1", H1)
    assert err.value.reason == "no-adoption"


def test_the_record_create_verb_requires_plan_hash(adir: Path) -> None:
    _adopt_started(adir)
    result = CliRunner().invoke(
        issue_pipeline_group,
        [
            "record-create",
            str(adir),
            "--issue",
            "9",
            "--stage",
            "plan",
            "--channel",
            "label",
            "--evidence-id",
            "e1",
            "--actor",
            "u1",
        ],
    )
    assert result.exit_code != 0 and "--plan-hash" in result.output


# --- issue 1626 Task 1: the settled state and the round-aware row check ------------


def _put_adoption_row(
    d: Path,
    issue: int,
    stage: str,
    state: str,
    rnd: int = 1,
    dispatch_id: str | None = None,
    **changes: object,
) -> Path:
    """Write an adoption row of any state and round straight to its file with ``_write_row``.

    For the tests that need a ``settled`` row or a round file before the public
    ``adopt_mark`` / ``adopt_create`` can make one. Round ``rnd`` 1 uses the legacy file
    name and the seven legacy keys; round N (2 or more) uses ``.r<N>.json`` and also a
    ``round`` key. ``changes`` overwrites or adds keys afterwards, for damaged rows
    (so ``round=...`` there is a key of the row, not the round to write).
    """
    row: dict = {
        "kind": "adoption",
        "issue": issue,
        "stage": stage,
        "state": state,
        "dispatch_id": dispatch_id,
        "created_at": T,
        "updated_at": T,
    }
    suffix = ""
    if rnd > 1:
        row["round"] = rnd
        suffix = f".r{rnd}"
    row.update(changes)
    path = d / f"adoption-{issue}-{stage}{suffix}.json"
    ar._write_row(path, row)
    return path


def test_a_settled_row_with_a_dispatch_id_is_accepted_and_without_one_is_not(
    adir: Path,
) -> None:
    assert ar.ADOPTION_STATES == ("reserved", "started", "uncertain", "settled")
    _put_adoption_row(adir, 5, "plan", "settled", dispatch_id="ctx_1")
    assert ar.adopt_show(adir, 5, "plan")["state"] == "settled"
    _put_adoption_row(adir, 6, "plan", "settled", dispatch_id=None)
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_show(adir, 6, "plan")
    assert err.value.reason == "row-invalid"


@pytest.mark.parametrize(
    "extra", [{"round": 1}, {"round": 2}, {"round": True}, {"round": None}]
)
def test_a_round_1_file_with_a_round_key_is_row_invalid(
    adir: Path, extra: dict
) -> None:
    path = _put_adoption_row(adir, 5, "plan", "reserved", **extra)
    with pytest.raises(ar.ApprovalError) as err:
        ar._read_row(path, "adoption", 5, "plan")
    assert err.value.reason == "row-invalid"
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_show(adir, 5, "plan")
    assert err.value.reason == "row-invalid"


def test_a_round_2_file_with_round_equal_to_2_is_valid(adir: Path) -> None:
    path = _put_adoption_row(adir, 5, "plan", "reserved", rnd=2)
    row = ar._read_row(path, "adoption", 5, "plan", round=2)
    assert row is not None and row["round"] == 2 and row["state"] == "reserved"
    assert ar._row_is_valid(row, "adoption", 5, "plan", None, round=2)
    # the same row read as a round-1 file has an extra key and is not valid
    assert not ar._row_is_valid(row, "adoption", 5, "plan", None)


@pytest.mark.parametrize("bad", [1, 3, True, "2", None, 2.0])
def test_a_round_2_file_with_a_wrong_round_value_is_row_invalid(
    adir: Path, bad: object
) -> None:
    path = _put_adoption_row(adir, 5, "plan", "reserved", rnd=2)
    row = json.loads(path.read_text())
    row["round"] = bad
    path.write_text(json.dumps(row))
    with pytest.raises(ar.ApprovalError) as err:
        ar._read_row(path, "adoption", 5, "plan", round=2)
    assert err.value.reason == "row-invalid"


def test_a_round_2_file_with_the_round_key_missing_is_row_invalid(adir: Path) -> None:
    path = _put_adoption_row(adir, 5, "plan", "reserved", rnd=2)
    row = json.loads(path.read_text())
    del row["round"]
    path.write_text(json.dumps(row))
    with pytest.raises(ar.ApprovalError) as err:
        ar._read_row(path, "adoption", 5, "plan", round=2)
    assert err.value.reason == "row-invalid"


def test_the_round_argument_is_keyword_only_and_ignored_for_approval_rows(
    adir: Path,
) -> None:
    _adopt_started(adir)
    _create(adir, "label", "e1")
    path = _row_path(adir, "approval")
    # approval callers pass plan_hash positionally; a round has no meaning for them
    assert ar._read_row(path, "approval", 9, "plan", H1)["state"] == "recorded"
    assert ar._read_row(path, "approval", 9, "plan", H1, round=2)["state"] == "recorded"
    row = json.loads(path.read_text())
    assert ar._row_is_valid(row, "approval", 9, "plan", H1)
    with pytest.raises(TypeError):
        ar._read_row(path, "approval", 9, "plan", H1, 2)  # type: ignore[misc]


def test_record_create_still_works_when_the_latest_adoption_row_is_settled(
    adir: Path,
) -> None:
    _put_adoption_row(adir, 9, "plan", "settled", dispatch_id="ctx_abc123")
    made = _create(adir, "label", "e1")
    assert made["result"] == "created"
    assert ar.record_show(adir, 9, "plan", H1)["state"] == "recorded"


# --- issue 1626 Task 2: the round lookup helper _rounds, read through adopt_show ------------


def _listing(d: Path) -> list[str]:
    return sorted(os.listdir(d))


def _history(d: Path, issue: int, stage: str, last: int) -> None:
    """Round 1 up to round ``last``: every earlier round ``settled``, the last ``reserved``."""
    for n in range(1, last + 1):
        _put_adoption_row(
            d,
            issue,
            stage,
            "settled" if n < last else "reserved",
            rnd=n,
            dispatch_id=f"ctx_{n}" if n < last else None,
        )


def test_adopt_show_returns_the_latest_round_row(adir: Path) -> None:
    _history(adir, 5, "plan", 3)
    row = ar.adopt_show(adir, 5, "plan")
    assert (row["round"], row["state"]) == (3, "reserved")
    # a round-1-only folder reads exactly as before: no round key, round 1's row
    _put_adoption_row(adir, 6, "plan", "reserved")
    assert "round" not in ar.adopt_show(adir, 6, "plan")


def test_the_latest_of_rounds_2_to_10_is_10_by_number_not_by_name(adir: Path) -> None:
    _history(adir, 5, "plan", 10)
    assert ar.adopt_show(adir, 5, "plan")["round"] == 10
    assert "adoption-5-plan.r10.json" in _listing(adir)


def test_a_round_10_file_with_no_round_9_is_row_invalid_and_writes_nothing(
    adir: Path,
) -> None:
    _history(adir, 5, "plan", 8)
    _put_adoption_row(adir, 5, "plan", "reserved", rnd=10)
    before = _listing(adir)
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_show(adir, 5, "plan")
    assert err.value.reason == "row-invalid"
    assert _listing(adir) == before


def _gap(d: Path, tmp: Path) -> None:
    _history(d, 5, "plan", 3)
    (d / "adoption-5-plan.r2.json").unlink()


def _orphan_r3(d: Path, tmp: Path) -> None:
    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
    _put_adoption_row(d, 5, "plan", "reserved", rnd=3)


def _r2_without_round_1(d: Path, tmp: Path) -> None:
    _put_adoption_row(d, 5, "plan", "reserved", rnd=2)


def _directory_named_like_a_round_file(d: Path, tmp: Path) -> None:
    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
    (d / "adoption-5-plan.r2.json").mkdir()


def _dangling_symlink(d: Path, tmp: Path) -> None:
    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
    os.symlink(tmp / "nowhere.json", d / "adoption-5-plan.r2.json")


def _symlink_to_a_real_file(d: Path, tmp: Path) -> None:
    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
    real = _put_adoption_row(tmp, 5, "plan", "reserved", rnd=2)
    os.symlink(real, d / "adoption-5-plan.r2.json")


def _damaged_round_file(d: Path, tmp: Path) -> None:
    _put_adoption_row(d, 5, "plan", "settled", dispatch_id="ctx_1")
    (d / "adoption-5-plan.r2.json").write_text("{not json")


@pytest.mark.parametrize(
    "build",
    [
        _gap,
        _orphan_r3,
        _r2_without_round_1,
        _directory_named_like_a_round_file,
        _dangling_symlink,
        _symlink_to_a_real_file,
        _damaged_round_file,
    ],
)
def test_a_damaged_round_history_is_row_invalid_and_writes_nothing(
    adir: Path, tmp_path: Path, build
) -> None:
    other = tmp_path / "elsewhere"
    other.mkdir()
    build(adir, other)
    before = _listing(adir)
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_show(adir, 5, "plan")
    assert err.value.reason == "row-invalid"
    assert _listing(adir) == before  # no next-round file and no stray file


def test_leftover_tmp_and_look_alike_names_are_ignored(adir: Path) -> None:
    _put_adoption_row(adir, 5, "plan", "settled", dispatch_id="ctx_1")
    for name in (
        "adoption-5-plan.r2.json.tmp",
        "adoption-5-plan.json.abc123.tmp",
        "adoption-5-plan.r1.json",
        "adoption-5-plan.r02.json",
        "adoption-5-plan.r2.json.bak",
        "adoption-5-plan.r0.json",
    ):
        (adir / name).write_text("junk")
    before = _listing(adir)
    row = ar.adopt_show(adir, 5, "plan")
    assert row["state"] == "settled" and "round" not in row
    assert _listing(adir) == before


def test_an_oserror_from_the_scan_is_row_invalid_not_a_traceback(
    adir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _put_adoption_row(adir, 5, "plan", "reserved")

    def boom(path: object) -> object:
        raise PermissionError("denied")

    with monkeypatch.context() as m:
        m.setattr(ar.os, "scandir", boom)
        with pytest.raises(ar.ApprovalError) as err:
            ar.adopt_show(adir, 5, "plan")
    assert err.value.reason == "row-invalid"


@pytest.mark.parametrize("suffix", ["plan.json", "plan.r2.json"])
@pytest.mark.parametrize("error", [PermissionError, NotADirectoryError])
def test_an_oserror_from_an_lstat_of_a_row_file_is_row_invalid(
    adir: Path, monkeypatch: pytest.MonkeyPatch, suffix: str, error: type
) -> None:
    _history(adir, 5, "plan", 2)
    real = os.lstat

    def refuse(path: object, *args: object, **kwargs: object):
        if str(path).endswith(suffix):
            raise error("refused")
        return real(path, *args, **kwargs)

    before = _listing(adir)
    with monkeypatch.context() as m:
        m.setattr(ar.os, "lstat", refuse)
        with pytest.raises(ar.ApprovalError) as err:
            ar.adopt_show(adir, 5, "plan")
    assert err.value.reason == "row-invalid"
    assert _listing(adir) == before


def test_a_round_file_that_vanishes_after_the_scan_is_row_invalid(
    adir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _history(adir, 5, "plan", 2)
    real = ar._read_row

    def vanished(path: Path, *args: object, **kwargs: object):
        if path.name.endswith(".r2.json"):
            return None  # what _read_row returns for a file that is gone
        return real(path, *args, **kwargs)

    with monkeypatch.context() as m:
        m.setattr(ar, "_read_row", vanished)
        with pytest.raises(ar.ApprovalError) as err:
            ar.adopt_show(adir, 5, "plan")
    assert err.value.reason == "row-invalid"


def test_a_missing_approvals_folder_is_still_no_row(tmp_path: Path) -> None:
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_show(tmp_path / "nope", 5, "plan")
    assert err.value.reason == "no-row"
    empty = tmp_path / "empty"
    ar.init_dir(empty)
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_show(empty, 5, "plan")
    assert err.value.reason == "no-row"


def test_a_stage_with_a_dot_is_refused_and_stage_names_do_not_collide(
    adir: Path,
) -> None:
    # a pin, not a red case: _STAGE already rejects a dot, so `plan.r2` is no stage
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_show(adir, 5, "plan.r2")
    assert err.value.reason == "bad-stage"
    # round 1 of stage `plan-r2` is independent of round 2 of stage `plan`
    _put_adoption_row(adir, 5, "plan-r2", "reserved")
    _history(adir, 5, "plan", 2)
    assert ar.adopt_show(adir, 5, "plan-r2")["state"] == "reserved"
    assert "round" not in ar.adopt_show(adir, 5, "plan-r2")
    assert ar.adopt_show(adir, 5, "plan")["round"] == 2
    # and a round file of issue 5 is not a round file of issue 50
    with pytest.raises(ar.ApprovalError) as err:
        ar.adopt_show(adir, 50, "plan")
    assert err.value.reason == "no-row"


# --- issue 1626 Task 3: the settle transition and the round argument of adopt_mark -----------


def _reason(call) -> str:
    with pytest.raises(ar.ApprovalError) as err:
        call()
    return err.value.reason


def test_a_level_none_settle_path_works_with_no_handoff(adir: Path) -> None:
    ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_1", T)
    done = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", "2026-11-16T11:00:00Z")
    assert done["result"] == "marked"
    assert done["row"]["state"] == "settled" and done["row"]["dispatch_id"] == "ctx_1"
    assert ar.adopt_show(adir, 5, "plan")["state"] == "settled"


def test_a_settle_with_a_wrong_id_is_bad_dispatch_id(adir: Path) -> None:
    _adopt_started(adir, 5)
    assert _reason(
        lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_other", T)
    ) == ("bad-dispatch-id")
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T)
    assert _reason(
        lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_other", T)
    ) == ("bad-dispatch-id")


def test_a_settle_checks_the_id_shape_before_it_reads_any_row(adir: Path) -> None:
    ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")  # reserved
    for bad in (None, "", "has space", "x" * 81):
        assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", bad, T)) == (
            "bad-dispatch-id"
        )
    # with a valid id the reserved row cannot move to settled
    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T)) == (
        "bad-move"
    )
    ar.adopt_mark(adir, 5, "plan", "uncertain", None, T)
    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T)) == (
        "bad-move"
    )


def test_a_settle_with_no_row_is_no_row(adir: Path) -> None:
    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T)) == (
        "no-row"
    )


def test_a_started_or_uncertain_mark_on_a_settled_latest_row_is_bad_move(
    adir: Path,
) -> None:
    _put_adoption_row(adir, 5, "plan", "settled", dispatch_id="ctx_1")
    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)) == (
        "bad-move"
    )
    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "uncertain", None, T)) == (
        "bad-move"
    )


@pytest.mark.parametrize("bad", [0, -1, True, "2", 2.0])
def test_an_explicit_round_that_is_not_a_positive_int_is_bad_round(
    adir: Path, bad: object
) -> None:
    _adopt_started(adir, 5)
    assert (
        _reason(
            lambda: ar.adopt_mark(
                adir, 5, "plan", "settled", "ctx_abc123", T, round=bad
            )
        )
        == "bad-round"
    )
    # on an empty folder the type check still comes first
    assert (
        _reason(
            lambda: ar.adopt_mark(adir, 6, "plan", "settled", "ctx_1", T, round=bad)
        )
        == "bad-round"
    )


def test_an_explicit_round_beyond_the_latest_is_bad_round_and_a_valid_one_on_an_empty_folder_is_no_row(
    adir: Path,
) -> None:
    _adopt_started(adir, 5)
    assert (
        _reason(
            lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T, round=3)
        )
        == "bad-round"
    )
    assert (
        _reason(
            lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T, round=2)
        )
        == "bad-round"
    )
    assert (
        _reason(lambda: ar.adopt_mark(adir, 6, "plan", "settled", "ctx_1", T, round=1))
        == "no-row"
    )


def test_a_settle_repeat_gives_already_and_writes_nothing(adir: Path) -> None:
    _adopt_started(adir, 5)
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T)
    path = adir / "adoption-5-plan.json"
    before = (os.stat(path), path.read_bytes(), sorted(os.listdir(adir)))
    again = ar.adopt_mark(
        adir, 5, "plan", "settled", "ctx_abc123", "2026-11-16T12:00:00Z"
    )
    after = (os.stat(path), path.read_bytes(), sorted(os.listdir(adir)))
    assert again["result"] == "already"
    assert (
        again["row"]["updated_at"] == T
    )  # the repeat's later clock value was not written
    assert before[0].st_ino == after[0].st_ino  # a rewrite always makes a new inode
    assert before[0].st_mtime_ns == after[0].st_mtime_ns
    assert before[1:] == after[1:]


def test_an_explicit_round_1_targets_the_settled_round_and_the_default_the_latest(
    adir: Path,
) -> None:
    _put_adoption_row(adir, 5, "plan", "settled", dispatch_id="ctx_1")
    _put_adoption_row(adir, 5, "plan", "started", rnd=2, dispatch_id="ctx_2")
    again = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T, round=1)
    assert (again["result"], again["row"]["dispatch_id"]) == ("already", "ctx_1")
    # the default targets round 2, whose id is ctx_2
    assert _reason(lambda: ar.adopt_mark(adir, 5, "plan", "settled", "ctx_1", T)) == (
        "bad-dispatch-id"
    )
    done = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
    assert (done["result"], done["row"]["round"], done["row"]["state"]) == (
        "marked",
        2,
        "settled",
    )
    assert (
        json.loads((adir / "adoption-5-plan.r2.json").read_text())["state"] == "settled"
    )
    assert json.loads((adir / "adoption-5-plan.json").read_text())["state"] == "settled"


def test_the_result_of_adopt_mark_carries_the_round_it_changed(adir: Path) -> None:
    # round 1 settled with no other file: 1
    _adopt_started(adir, 5)
    assert ar.adopt_mark(adir, 5, "plan", "settled", "ctx_abc123", T)["round"] == 1
    # round 2 started and then settled by default: 2 (and 2 again on the repeat)
    _put_adoption_row(adir, 5, "plan", "reserved", rnd=2)
    assert ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)["round"] == 2
    marked = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
    assert (marked["result"], marked["round"]) == ("marked", 2)
    repeat = ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
    assert (repeat["result"], repeat["round"]) == ("already", 2)
    # an explicit round=1 while round 2 exists: 1 (a marked case needs round 1 still started)
    _put_adoption_row(adir, 7, "plan", "started", dispatch_id="ctx_7")
    _put_adoption_row(adir, 7, "plan", "reserved", rnd=2)
    first = ar.adopt_mark(adir, 7, "plan", "settled", "ctx_7", T, round=1)
    assert (first["result"], first["round"]) == ("marked", 1)
    again = ar.adopt_mark(adir, 7, "plan", "settled", "ctx_7", T, round=1)
    assert (again["result"], again["round"]) == ("already", 1)


def test_record_create_works_against_a_settled_latest_row_made_by_adopt_mark(
    adir: Path,
) -> None:
    _adopt_started(adir)
    ar.adopt_mark(adir, 9, "plan", "settled", "ctx_abc123", T)
    assert _create(adir, "label", "e1")["result"] == "created"


# --- issue 1626 Task 4: adopt_create opens the next round; adopt_show reads the latest -------


def _settle_round_1(d: Path, issue: int = 5) -> None:
    ar.adopt_create(d, issue, "plan", T, repo="IronbellyOrg/IronClaude")
    ar.adopt_mark(d, issue, "plan", "started", "ctx_1", T)
    ar.adopt_mark(d, issue, "plan", "settled", "ctx_1", T)


def test_round_2_is_created_after_round_1_is_started_then_settled(adir: Path) -> None:
    _settle_round_1(adir)
    made = ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert made["result"] == "created" and made["round"] == 2
    assert made["row"]["round"] == 2 and made["row"]["state"] == "reserved"
    assert made["row"]["dispatch_id"] is None
    assert (adir / "adoption-5-plan.r2.json").exists()
    assert ar.adopt_show(adir, 5, "plan")["round"] == 2
    # round 1 keeps its legacy file name and its seven keys
    round_1 = json.loads((adir / "adoption-5-plan.json").read_text())
    assert "round" not in round_1 and round_1["state"] == "settled"


def test_the_first_create_is_round_1_with_the_legacy_row(adir: Path) -> None:
    made = ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert made["round"] == 1 and "round" not in made["row"]
    assert sorted(os.listdir(adir)) == ["adoption-5-plan.json", "lock"]


def test_the_same_round_twice_is_refused_by_its_state(adir: Path) -> None:
    _settle_round_1(adir)
    ar.adopt_create(
        adir, 5, "plan", T, repo="IronbellyOrg/IronClaude"
    )  # round 2, reserved
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "uncertain-launch"
    )
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)  # by default round 2
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "already-started"
    )
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=2, repo="IronbellyOrg/IronClaude"
        )
    ) == ("already-started")
    assert sorted(os.listdir(adir)) == [
        "adoption-5-plan.json",
        "adoption-5-plan.r2.json",
        "lock",
    ]


@pytest.mark.parametrize("state", ["reserved", "uncertain", "started"])
def test_an_explicit_round_2_while_round_1_is_not_settled_is_round_unsettled(
    adir: Path, state: str
) -> None:
    _put_adoption_row(
        adir, 5, "plan", state, dispatch_id="ctx_1" if state == "started" else None
    )
    before = sorted(os.listdir(adir))
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=2, repo="IronbellyOrg/IronClaude"
        )
    ) == ("round-unsettled")
    assert sorted(os.listdir(adir)) == before


def test_a_default_create_while_the_latest_round_is_not_settled_keeps_todays_words(
    adir: Path,
) -> None:
    ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "uncertain-launch"
    )
    ar.adopt_mark(adir, 5, "plan", "uncertain", None, T)
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "uncertain-launch"
    )
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_1", T)
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "already-started"
    )


@pytest.mark.parametrize("bad", [0, -1, True, "2", 2.0])
def test_create_with_an_explicit_round_that_is_not_a_positive_int_is_bad_round(
    adir: Path, bad: object
) -> None:
    _settle_round_1(adir)
    before = sorted(os.listdir(adir))
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=bad, repo="IronbellyOrg/IronClaude"
        )
    ) == ("bad-round")
    assert sorted(os.listdir(adir)) == before


def test_an_explicit_round_with_a_gap_or_with_no_row_is_bad_round(adir: Path) -> None:
    assert (
        _reason(
            lambda: ar.adopt_create(
                adir, 5, "plan", T, round=2, repo="IronbellyOrg/IronClaude"
            )
        )
        == "bad-round"
    )
    assert sorted(os.listdir(adir)) == ["lock"]
    _settle_round_1(adir)
    before = sorted(os.listdir(adir))
    assert (
        _reason(
            lambda: ar.adopt_create(
                adir, 5, "plan", T, round=3, repo="IronbellyOrg/IronClaude"
            )
        )
        == "bad-round"
    )
    assert sorted(os.listdir(adir)) == before
    # round 1 on an empty folder is the first create
    made = ar.adopt_create(adir, 6, "plan", T, round=1, repo="IronbellyOrg/IronClaude")
    assert made["round"] == 1 and made["result"] == "created"


def test_an_explicit_round_naming_a_settled_round_is_already_started_and_writes_nothing(
    adir: Path,
) -> None:
    _settle_round_1(adir)
    before = sorted(os.listdir(adir))
    # explicit round=1 on a settled round 1, round 2 absent: refused, no round-2 file
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=1, repo="IronbellyOrg/IronClaude"
        )
    ) == ("already-started")
    assert sorted(os.listdir(adir)) == before
    # while the default call on the same pair creates round 2
    assert (
        ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")["round"]
        == 2
    )
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
    before = sorted(os.listdir(adir))
    # with round 2 present and settled, an explicit round=2 is refused, no round-3 file
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=2, repo="IronbellyOrg/IronClaude"
        )
    ) == ("already-started")
    assert sorted(os.listdir(adir)) == before
    assert "adoption-5-plan.r3.json" not in before


def test_an_explicit_round_2_on_a_settled_round_1_creates_round_2(adir: Path) -> None:
    _settle_round_1(adir)
    made = ar.adopt_create(adir, 5, "plan", T, round=2, repo="IronbellyOrg/IronClaude")
    assert (made["result"], made["round"], made["row"]["round"]) == ("created", 2, 2)


def test_repeated_default_creates_on_a_settled_pair_open_the_next_round(
    adir: Path,
) -> None:
    _settle_round_1(adir)
    assert (
        ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")["round"]
        == 2
    )
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_2", T)
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_2", T)
    third = ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert third["round"] == 3 and third["row"]["round"] == 3
    assert ar.adopt_show(adir, 5, "plan")["round"] == 3


@pytest.mark.parametrize(
    "build",
    [_gap, _orphan_r3, _r2_without_round_1, _damaged_round_file],
)
def test_create_over_a_damaged_history_is_row_invalid_and_writes_nothing(
    adir: Path, tmp_path: Path, build
) -> None:
    other = tmp_path / "elsewhere"
    other.mkdir()
    build(adir, other)
    before = sorted(os.listdir(adir))
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "row-invalid"
    )
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=4, repo="IronbellyOrg/IronClaude"
        )
    ) == ("row-invalid")
    assert sorted(os.listdir(adir)) == before  # no round-3 file and no stray file


def test_a_round_1_only_folder_creates_and_shows_as_today(adir: Path) -> None:
    ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "uncertain-launch"
    )
    assert ar.adopt_show(adir, 5, "plan")["state"] == "reserved"


# --- issue 1626: the round limit of a default adopt-create ------------------------------------


def _settled_rounds(d: Path, issue: int, stage: str, count: int) -> None:
    """Rounds 1 to ``count`` of (issue, stage), all of them ``settled``."""
    for n in range(1, count + 1):
        _put_adoption_row(d, issue, stage, "settled", rnd=n, dispatch_id=f"ctx_{n}")


def test_the_round_limit_is_one_named_constant_of_three() -> None:
    assert ar.MAX_ROUNDS == 3


def test_round_3_is_created_after_two_settled_rounds_and_round_4_is_refused(
    adir: Path,
) -> None:
    _settled_rounds(adir, 5, "plan", 2)
    made = ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert (made["result"], made["round"]) == ("created", ar.MAX_ROUNDS)
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_3", T)
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_3", T)
    before = sorted(os.listdir(adir))
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "round-limit"
    )
    assert sorted(os.listdir(adir)) == before  # nothing is written by the refusal
    assert not (adir / "adoption-5-plan.r4.json").exists()
    assert ar.adopt_show(adir, 5, "plan")["round"] == 3


def test_a_round_that_is_not_settled_is_refused_by_its_state_not_by_the_limit(
    adir: Path,
) -> None:
    _history(adir, 5, "plan", 3)  # round 3 reserved
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "uncertain-launch"
    )
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_3", T)
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "already-started"
    )


def test_the_count_comes_from_the_adoption_records_only(adir: Path) -> None:
    # nothing but the records decides: with 3 settled rounds the next default call is
    # refused however often it is asked, and with 2 it is allowed, whatever else changes
    _settled_rounds(adir, 5, "plan", 3)
    for _ in range(3):
        assert (
            _reason(
                lambda: ar.adopt_create(
                    adir, 5, "plan", T, repo="IronbellyOrg/IronClaude"
                )
            )
            == "round-limit"
        )
    other = adir.parent / "other-approvals"
    ar.init_dir(other)
    _settled_rounds(other, 5, "plan", 2)
    assert (
        ar.adopt_create(other, 5, "plan", T, repo="IronbellyOrg/IronClaude")["round"]
        == 3
    )


def test_another_stage_and_another_issue_are_not_affected_by_the_limit(
    adir: Path,
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    assert (
        _reason(
            lambda: ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
        )
        == "round-limit"
    )
    assert (
        ar.adopt_create(adir, 5, "spec", T, repo="IronbellyOrg/IronClaude")["round"]
        == 1
    )
    assert (
        ar.adopt_create(adir, 6, "plan", T, repo="IronbellyOrg/IronClaude")["round"]
        == 1
    )


def test_round_5_is_refused_again_after_an_approved_round_4(
    adir: Path,
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    made = ar.adopt_create(
        adir,
        5,
        "plan",
        T,
        round=ar.MAX_ROUNDS + 1,
        **_YES,
        repo="IronbellyOrg/IronClaude",
    )
    assert (made["result"], made["round"]) == ("created", ar.MAX_ROUNDS + 1)
    # one approved round opens one round: the next default call is refused again
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_4", T)
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_4", T)
    before = sorted(os.listdir(adir))
    with pytest.raises(ar.ApprovalError) as refused:
        ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert (refused.value.reason, refused.value.next_round) == ("round-limit", 5)
    assert sorted(os.listdir(adir)) == before
    # and an explicit round still obeys the other rules
    assert (
        _reason(
            lambda: ar.adopt_create(
                adir, 5, "plan", T, round=9, repo="IronbellyOrg/IronClaude"
            )
        )
        == "bad-round"
    )


def test_the_cli_refuses_round_4_and_says_a_person_decides(adir: Path) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    refused = _cli("adopt-create", str(adir), "--issue", "5")
    assert refused.exit_code != 0
    lines = refused.output.splitlines()
    assert lines[0] == "refused:round-limit"
    assert "a person must decide: 3 rounds of this issue" in refused.output
    assert "says yes to the coordinator" in refused.output
    assert "--round 4" in refused.output
    for needed in (*_OPTIONS, "(YYYY-MM-DD)", pipeline_cli.ROUND_APPROVAL_PHRASE):
        assert needed in refused.output
    # the route it names works, once, and prints the round
    opened = _cli_json(
        "adopt-create", str(adir), "--issue", "5", "--round", "4", *_YES_ARGS
    )
    assert (opened["result"], opened["round"]) == ("created", 4)
    # after round 4 is settled too, the text names the next round (5), not always 4
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_4", T)
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_4", T)
    again = _cli("adopt-create", str(adir), "--issue", "5")
    assert again.output.splitlines()[0] == "refused:round-limit"
    assert "--round 5" in again.output and "--round 4" not in again.output
    assert "4 rounds of this issue" in again.output  # the real number, not the limit


# --- issue 1678: a round above the limit needs the person's words, their date and source -------


@pytest.mark.parametrize(
    "changes",
    [dict.fromkeys(_YES)]
    + [{key: bad} for key in _YES for bad in (None, "", " \t\n", 5)],
)
def test_a_round_above_the_limit_without_all_three_values_is_approval_missing(
    adir: Path, changes: dict
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    before = _listing(adir)
    given = {**_YES, **changes}
    assert _reason(
        lambda: ar.adopt_create(
            adir,
            5,
            "plan",
            T,
            round=ar.MAX_ROUNDS + 1,
            **given,
            repo="IronbellyOrg/IronClaude",
        )
    ) == ("approval-missing")
    assert _listing(adir) == before  # refused and writes nothing: no .r4.json, no stray


def test_a_round_above_the_limit_with_no_approval_argument_is_approval_missing(
    adir: Path,
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    before = _listing(adir)
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=4, repo="IronbellyOrg/IronClaude"
        )
    ) == ("approval-missing")
    assert _listing(adir) == before


@pytest.mark.parametrize(
    "changes",
    [
        {"approval_date": "2026-1-5"},
        {"approval_date": "yesterday"},
        {"approval_date": "2026-99-99"},  # shaped like a date, not a calendar date
        {"approval_date": "2026-02-30"},
        {"approval_date": "0000-00-00"},
        {"approval_date": "9999-12-31"},  # a day that has not begun anywhere
        {"approval_words": "\u200b"},
        {"approval_source": "\u200b"},
    ],
)
def test_a_malformed_approval_value_is_bad_approval_and_writes_nothing(
    adir: Path, changes: dict
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    before = _listing(adir)
    given = {**_YES, **changes}
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=4, **given, repo="IronbellyOrg/IronClaude"
        )
    ) == ("bad-approval")
    assert _listing(adir) == before


def test_round_4_with_all_three_values_stores_them_and_they_survive_the_marks(
    adir: Path,
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    made = ar.adopt_create(
        adir, 5, "plan", T, round=4, **_YES, repo="IronbellyOrg/IronClaude"
    )
    assert (made["result"], made["round"]) == ("created", 4)
    assert ar.adopt_show(adir, 5, "plan")["round_approval"] == _STORED
    on_disk = json.loads((adir / "adoption-5-plan.r4.json").read_text())
    assert on_disk["round_approval"] == _STORED
    assert set(on_disk) == _LEGACY_KEYS | {"round", "round_approval"}
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_4", T)
    assert ar.adopt_show(adir, 5, "plan")["round_approval"] == _STORED
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_4", T)
    assert ar.adopt_show(adir, 5, "plan")["round_approval"] == _STORED


def test_free_text_words_are_stored_and_read_back_unchanged_and_the_ends_are_stripped(
    adir: Path,
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    # a line break, a non-breaking space and a joined emoji inside the text
    words = "yes,\nopen one more\u00a0round \U0001f469\u200d\U0001f469\u200d\U0001f467"
    ar.adopt_create(
        adir,
        5,
        "plan",
        T,
        round=4,
        approval_words=words,
        approval_date=" 2026-12-26 ",
        approval_source="  chat  ",
        repo="IronbellyOrg/IronClaude",
    )
    assert ar.adopt_show(adir, 5, "plan")["round_approval"] == {
        "words": words,
        "date": "2026-12-26",
        "source": "chat",
    }


def test_after_an_approved_round_4_round_5_needs_its_own_values(adir: Path) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    ar.adopt_create(adir, 5, "plan", T, round=4, **_YES, repo="IronbellyOrg/IronClaude")
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_4", T)
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_4", T)
    before = _listing(adir)
    with pytest.raises(ar.ApprovalError) as refused:
        ar.adopt_create(adir, 5, "plan", T, repo="IronbellyOrg/IronClaude")
    assert (refused.value.reason, refused.value.next_round) == ("round-limit", 5)
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=5, repo="IronbellyOrg/IronClaude"
        )
    ) == ("approval-missing")
    assert _listing(adir) == before
    made = ar.adopt_create(
        adir, 5, "plan", T, round=5, **_YES, repo="IronbellyOrg/IronClaude"
    )
    assert (made["result"], made["round"]) == ("created", 5)


@pytest.mark.parametrize("given", [{}, _YES])
@pytest.mark.parametrize("explicit", [False, True])
def test_rounds_1_to_3_write_the_legacy_rows_with_or_without_the_values(
    adir: Path, given: dict, explicit: bool
) -> None:
    for n in (1, 2, 3):
        made = ar.adopt_create(
            adir,
            5,
            "plan",
            T,
            round=n if explicit else None,
            **given,
            repo="IronbellyOrg/IronClaude",
        )
        assert (made["result"], made["round"]) == ("created", n)
        expected = _LEGACY_KEYS if n == 1 else _LEGACY_KEYS | {"round"}
        assert set(made["row"]) == expected
        assert set(ar.adopt_show(adir, 5, "plan")) == expected
        ar.adopt_mark(adir, 5, "plan", "started", f"ctx_{n}", T)
        ar.adopt_mark(adir, 5, "plan", "settled", f"ctx_{n}", T)


def test_an_older_round_4_row_without_the_approval_stays_readable(adir: Path) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    _put_adoption_row(adir, 5, "plan", "reserved", rnd=4)
    shown = ar.adopt_show(adir, 5, "plan")
    assert shown["round"] == 4 and "round_approval" not in shown
    ar.adopt_mark(adir, 5, "plan", "started", "ctx_4", T)
    ar.adopt_mark(adir, 5, "plan", "settled", "ctx_4", T)
    assert (
        ar.adopt_create(
            adir, 5, "plan", T, round=5, **_YES, repo="IronbellyOrg/IronClaude"
        )["round"]
        == 5
    )


@pytest.mark.parametrize(
    "value",
    [
        "yes",
        ["yes", "2026-12-26", "chat"],
        None,
        {"words": "yes", "date": "2026-12-26"},
        {**_STORED, "actor": "someone"},
        {**_STORED, "words": " "},
        {**_STORED, "source": ""},
        {**_STORED, "words": 5},
        {**_STORED, "date": "2026-1-5"},
        {**_STORED, "source": "\u200b"},
    ],
)
def test_a_round_4_row_with_a_malformed_round_approval_is_row_invalid(
    adir: Path, value: object
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    _put_adoption_row(adir, 5, "plan", "reserved", rnd=4, round_approval=value)
    assert _reason(lambda: ar.adopt_show(adir, 5, "plan")) == "row-invalid"


@pytest.mark.parametrize("n", [1, 2, 3])
def test_a_row_of_round_1_to_3_that_carries_round_approval_is_row_invalid(
    adir: Path, n: int
) -> None:
    _settled_rounds(adir, 5, "plan", n - 1)
    _put_adoption_row(adir, 5, "plan", "reserved", rnd=n, round_approval=_STORED)
    assert _reason(lambda: ar.adopt_show(adir, 5, "plan")) == "row-invalid"


def test_todays_refusals_come_before_the_approval_check(adir: Path) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    assert (
        _reason(
            lambda: ar.adopt_create(
                adir, 5, "plan", T, round=9, repo="IronbellyOrg/IronClaude"
            )
        )
        == "bad-round"
    )
    assert _reason(
        lambda: ar.adopt_create(
            adir, 5, "plan", T, round=3, repo="IronbellyOrg/IronClaude"
        )
    ) == ("already-started")
    _history(adir, 6, "plan", 3)
    ar.adopt_mark(adir, 6, "plan", "started", "ctx_3", T)
    before = _listing(adir)
    assert _reason(
        lambda: ar.adopt_create(
            adir, 6, "plan", T, round=4, repo="IronbellyOrg/IronClaude"
        )
    ) == ("round-unsettled")
    assert _listing(adir) == before


# --- issue 1678: the adopt-create verb takes the three values and says so ---------------------


@pytest.mark.parametrize(
    "given",
    [
        [],
        _YES_ARGS[0:2],
        _YES_ARGS[2:4],
        _YES_ARGS[4:6],
        _YES_ARGS[0:4],
        _YES_ARGS[2:6],
        _YES_ARGS[0:2] + _YES_ARGS[4:6],
        [*_YES_ARGS[0:4], "--approval-source", "  "],
    ],
)
def test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing(
    adir: Path, given: list
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    before = _listing(adir)
    refused = _cli("adopt-create", str(adir), "--issue", "5", "--round", "4", *given)
    assert refused.exit_code == 1
    lines = refused.output.splitlines()
    assert lines[0] == "refused:approval-missing" and len(lines) == 2
    for needed in (
        *_OPTIONS,
        pipeline_cli.ROUND_APPROVAL_PHRASE,
        "YYYY-MM-DD",
        "nothing was written",
    ):
        assert needed in lines[1]
    assert _listing(adir) == before


def test_the_cli_refuses_a_bad_approval_date_and_writes_nothing(adir: Path) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    before = _listing(adir)
    refused = _cli(
        "adopt-create",
        str(adir),
        "--issue",
        "5",
        "--round",
        "4",
        *_YES_ARGS[0:2],
        "--approval-date",
        "26 December",
        *_YES_ARGS[4:6],
    )
    assert refused.exit_code == 1
    lines = refused.output.splitlines()
    assert lines[0] == "refused:bad-approval"
    assert pipeline_cli.ROUND_APPROVAL_PHRASE in lines[1] and "YYYY-MM-DD" in lines[1]
    assert _listing(adir) == before


def test_the_cli_opens_round_4_with_all_three_options_and_the_row_holds_them(
    adir: Path,
) -> None:
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    opened = _cli_json(
        "adopt-create", str(adir), "--issue", "5", "--round", "4", *_YES_ARGS
    )
    assert (opened["result"], opened["round"]) == ("created", 4)
    assert opened["row"]["round_approval"] == _STORED
    on_disk = json.loads((adir / "adoption-5-plan.r4.json").read_text())
    assert on_disk["round_approval"] == _STORED


def test_the_adopt_create_help_names_the_three_options_and_adopt_mark_none() -> None:
    helped = _cli("adopt-create", "--help")
    assert helped.exit_code == 0
    text = " ".join(helped.output.split())
    for needed in (
        *_OPTIONS,
        pipeline_cli.ROUND_APPROVAL_PHRASE,
        "approval-missing",
    ):
        assert needed in text
    mark = _cli("adopt-mark", "--help")
    assert mark.exit_code == 0 and "--round" in mark.output
    for option in _OPTIONS:
        assert option not in mark.output


def test_the_help_and_the_refusal_texts_use_the_same_words(adir: Path) -> None:
    assert pipeline_cli.ROUND_APPROVAL_PHRASE == (
        "the person's quoted words, their date and their source"
    )
    params = {p.name: p for p in pipeline_cli.adopt_create_command.params}
    round_help = params["round_number"].help
    _settled_rounds(adir, 5, "plan", ar.MAX_ROUNDS)
    limit = _cli("adopt-create", str(adir), "--issue", "5").output
    missing = _cli("adopt-create", str(adir), "--issue", "5", "--round", "4").output
    for text in (round_help, limit, missing):
        for needed in (*_OPTIONS, pipeline_cli.ROUND_APPROVAL_PHRASE):
            assert needed in text
    assert "approval-missing" in round_help and "cannot check" in round_help
    for name in ("approval_words", "approval_date", "approval_source"):
        assert pipeline_cli.ROUND_APPROVAL_PHRASE in params[name].help
    # adopt-mark keeps the shared --round help, with no approval words in it
    mark_help = {p.name: p for p in pipeline_cli.adopt_mark_command.params}[
        "round_number"
    ].help
    assert "--approval-words" not in mark_help


@pytest.mark.parametrize("given", [[], _YES_ARGS])
@pytest.mark.parametrize("explicit", [False, True])
def test_the_cli_prints_no_round_approval_for_rounds_1_to_3(
    adir: Path, given: list, explicit: bool
) -> None:
    base = [str(adir), "--issue", "5"]
    for n in (1, 2, 3):
        named = ["--round", str(n)] if explicit else []
        made = _cli_json("adopt-create", *base, *named, *given)
        assert (made["result"], made["round"]) == ("created", n)
        expected = _LEGACY_KEYS if n == 1 else _LEGACY_KEYS | {"round"}
        assert set(made["row"]) == expected
        _cli_json(
            "adopt-mark", *base, "--state", "started", "--dispatch-id", f"ctx_{n}"
        )
        _cli_json(
            "adopt-mark", *base, "--state", "settled", "--dispatch-id", f"ctx_{n}"
        )


# --- issue 1626 Task 5: --round and the settled choice on the adopt verbs ----------------------


def _cli(*args: str):
    if args[0] == "adopt-create":
        args = (*args, "--repo", "IronbellyOrg/IronClaude")
    return CliRunner().invoke(issue_pipeline_group, list(args))


def _cli_json(*args: str) -> dict:
    result = _cli(*args)
    assert result.exit_code == 0, result.output
    return json.loads(result.output)


def test_the_cli_walks_round_1_then_round_2_and_prints_the_round(adir: Path) -> None:
    base = [str(adir), "--issue", "5"]
    first = _cli_json("adopt-create", *base)
    assert (first["result"], first["round"]) == ("created", 1)
    started = _cli_json(
        "adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_1"
    )
    assert (started["result"], started["round"]) == ("marked", 1)
    settled = _cli_json(
        "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_1"
    )
    assert (settled["result"], settled["round"], settled["row"]["state"]) == (
        "marked",
        1,
        "settled",
    )
    repeat = _cli_json(
        "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_1"
    )
    assert (repeat["result"], repeat["round"]) == ("already", 1)
    second = _cli_json("adopt-create", *base)
    assert (second["result"], second["round"]) == ("created", 2)
    started_2 = _cli_json(
        "adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_2"
    )
    assert (started_2["result"], started_2["round"]) == ("marked", 2)
    settled_2 = _cli_json(
        "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_2"
    )
    assert (settled_2["result"], settled_2["round"]) == ("marked", 2)
    repeat_2 = _cli_json(
        "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_2"
    )
    assert (repeat_2["result"], repeat_2["round"]) == ("already", 2)
    # an explicit --round reaches the helper on both verbs
    one = _cli_json(
        "adopt-mark",
        *base,
        "--state",
        "settled",
        "--dispatch-id",
        "ctx_1",
        "--round",
        "1",
    )
    assert (one["result"], one["round"]) == ("already", 1)
    third = _cli_json("adopt-create", *base, "--round", "3")
    assert (third["result"], third["round"]) == ("created", 3)


def test_round_0_is_a_usage_error_on_both_verbs(adir: Path) -> None:
    base = [str(adir), "--issue", "5"]
    for verb, extra in (
        ("adopt-create", []),
        ("adopt-mark", ["--state", "uncertain"]),
    ):
        result = _cli(verb, *base, *extra, "--round", "0")
        assert result.exit_code == 2 and "round" in result.output


def test_a_round_beyond_the_latest_exits_with_the_closed_word_bad_round(
    adir: Path,
) -> None:
    base = [str(adir), "--issue", "5"]
    _cli_json("adopt-create", *base)
    _cli_json("adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_1")
    _cli_json("adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_1")
    created = _cli("adopt-create", *base, "--round", "3")
    assert (created.exit_code, created.output.strip()) == (1, "refused:bad-round")
    marked = _cli(
        "adopt-mark",
        *base,
        "--state",
        "settled",
        "--dispatch-id",
        "ctx_1",
        "--round",
        "3",
    )
    assert (marked.exit_code, marked.output.strip()) == (1, "refused:bad-round")
    # an explicit --round 1 on the settled round 1 is the closed already-started
    again = _cli("adopt-create", *base, "--round", "1")
    assert (again.exit_code, again.output.strip()) == (1, "refused:already-started")
    assert sorted(os.listdir(adir)) == ["adoption-5-plan.json", "lock"]


def test_the_state_choice_offers_settled_and_the_help_names_it(adir: Path) -> None:
    helped = _cli("adopt-mark", "--help")
    assert helped.exit_code == 0
    assert "settled" in helped.output
    assert "--round" in helped.output
    assert "--round" in _cli("adopt-create", "--help").output
    bad = _cli("adopt-mark", str(adir), "--issue", "5", "--state", "bogus")
    assert bad.exit_code == 2
