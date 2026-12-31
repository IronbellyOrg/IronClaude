"""`adopt-create` honours the start mark; `start-mark register` and `show` (issue 985)."""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import approval_record as ar
from superclaude.cli.issue_pipeline import start_mark as sm
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group

REPO = "IronbellyOrg/IronClaude"
T = "2026-12-30T00:00:00Z"
ISSUE = 985


@pytest.fixture
def adir(tmp_path: Path) -> Path:
    d = tmp_path / "approvals"
    ar.init_dir(d)
    return d


def _reason(call) -> str:
    with pytest.raises(ar.ApprovalError) as exc:
        call()
    return exc.value.reason


def _adopt(d: Path, issue: int = ISSUE, **kwargs: object) -> dict:
    return ar.adopt_create(d, issue, "plan", T, repo=REPO, **kwargs)


def _rows(d: Path) -> list[str]:
    return sorted(p.name for p in d.glob("adoption-*.json"))


def _settle(d: Path, issue: int = ISSUE) -> None:
    ar.adopt_mark(d, issue, "plan", "started", "ctx_1", T)
    ar.adopt_mark(d, issue, "plan", "settled", "ctx_1", T)


def test_no_mark_creates_this_folders_coordinator_mark(adir: Path) -> None:
    assert _adopt(adir)["result"] == "created"
    assert sm.read(REPO, ISSUE) == {
        "schema": "sc-start-mark/v1",
        "repo": REPO.lower(),
        "issue": ISSUE,
        "owner": "coordinator",
        "created_at": T,
        "approvals_dir": os.path.realpath(adir),
    }


def test_the_same_folder_continues_to_a_later_round(adir: Path) -> None:
    _adopt(adir)
    _settle(adir)
    assert _adopt(adir)["round"] == 2


def test_another_folder_is_refused_and_writes_no_row(
    adir: Path, tmp_path: Path
) -> None:
    _adopt(adir)
    other = tmp_path / "other"
    ar.init_dir(other)
    assert _reason(lambda: _adopt(other)) == "start-mark-mismatch"
    assert _rows(other) == []


def test_a_hand_mark_is_refused_hand_started(adir: Path) -> None:
    sm.create(sm.hand_mark(REPO, ISSUE, "a" * 32, "/wt", T))
    assert _reason(lambda: _adopt(adir)) == "hand-started"
    assert _rows(adir) == []


def test_an_invalid_mark_is_refused(adir: Path) -> None:
    path = sm.mark_path(REPO, ISSUE)
    path.parent.mkdir(parents=True)
    path.write_text("{")
    assert _reason(lambda: _adopt(adir)) == "start-mark-invalid"
    assert _rows(adir) == []


@pytest.mark.parametrize("winner", ["hand", "same-folder"])
def test_a_lost_create_reads_the_mark_again_and_applies_the_same_table(
    adir: Path, monkeypatch: pytest.MonkeyPatch, winner: str
) -> None:
    real_create = sm.create

    def lose(mark: dict) -> bool:
        other = (
            sm.hand_mark(REPO, ISSUE, "a" * 32, "/wt", T) if winner == "hand" else mark
        )
        real_create(other)
        return False

    monkeypatch.setattr(sm, "create", lose)
    if winner == "hand":
        assert _reason(lambda: _adopt(adir)) == "hand-started"
        assert _rows(adir) == []
    else:
        assert _adopt(adir)["result"] == "created"


def test_a_bad_repository_is_refused_and_writes_nothing(adir: Path) -> None:
    call = lambda: ar.adopt_create(adir, ISSUE, "plan", T, repo="owner/..")  # noqa: E731
    assert _reason(call) == "bad-repo"
    assert _rows(adir) == []


@pytest.mark.parametrize(
    ("prepare", "kwargs", "word"),
    [
        (lambda d: _raw_row(d, "uncertain"), {}, "uncertain-launch"),
        (lambda d: _raw_row(d, "reserved"), {}, "uncertain-launch"),
        (lambda d: _raw_row(d, "started"), {}, "already-started"),
        (lambda d: _history(d, 3), {}, "round-limit"),
        (lambda d: None, {"round": 2}, "bad-round"),
        (lambda d: _raw_row(d, "started"), {"round": 2}, "round-unsettled"),
        (lambda d: _history(d, 3), {"round": 4}, "approval-missing"),
        (
            lambda d: _history(d, 3),
            {
                "round": 4,
                "approval_words": "yes",
                "approval_date": "never",
                "approval_source": "chat",
            },
            "bad-approval",
        ),
        (lambda d: None, {"now": "yesterday"}, "bad-time"),
    ],
)
def test_no_mark_is_created_when_an_existing_refusal_applies(
    adir: Path, prepare, kwargs: dict, word: str
) -> None:
    prepare(adir)
    kwargs = dict(kwargs)
    now = kwargs.pop("now", T)
    call = lambda: ar.adopt_create(adir, ISSUE, "plan", now, repo=REPO, **kwargs)  # noqa: E731
    assert _reason(call) == word
    assert sm.read(REPO, ISSUE) is None


def _raw_row(d: Path, state: str, rnd: int = 1) -> None:
    """A row written straight to its file, as one made before the start marks."""
    row = {
        "kind": "adoption",
        "issue": ISSUE,
        "stage": "plan",
        "state": state,
        "dispatch_id": "ctx_1" if state in ("started", "settled") else None,
        "created_at": T,
        "updated_at": T,
    }
    suffix = "" if rnd == 1 else f".r{rnd}"
    if rnd > 1:
        row["round"] = rnd
    ar._write_row(d / f"adoption-{ISSUE}-plan{suffix}.json", row)


def _history(d: Path, rounds: int) -> None:
    for n in range(1, rounds + 1):
        _raw_row(d, "settled", n)


def test_register_marks_every_adopted_issue_and_is_safe_to_repeat(adir: Path) -> None:
    _raw_row(adir, "settled", 1)
    _raw_row(adir, "settled", 2)
    for issue in (7, 8):
        row = json.loads((adir / f"adoption-{ISSUE}-plan.json").read_text())
        row["issue"] = issue
        ar._write_row(adir / f"adoption-{issue}-research.json", row)
    sm.create(sm.hand_mark(REPO, 7, "a" * 32, "/wt", T))
    done = ar.register_start_marks(adir, REPO)
    assert done == {"status": "registered", "marked": 2, "kept": 1}
    assert sm.read(REPO, 7)["owner"] == "hand"
    for issue in (8, ISSUE):
        assert sm.read(REPO, issue)["approvals_dir"] == os.path.realpath(adir)
    assert sm.registered(REPO)
    before = {p: p.read_bytes() for p in sm.mark_path(REPO, 1).parent.iterdir()}
    again = ar.register_start_marks(adir, REPO)
    assert again == {"status": "registered", "marked": 0, "kept": 3}
    assert {p: p.read_bytes() for p in before} == before


def test_register_refuses_a_missing_folder_and_a_bad_repository(
    adir: Path, tmp_path: Path
) -> None:
    assert (
        _reason(lambda: ar.register_start_marks(tmp_path / "none", REPO))
        == "not-initialized"
    )
    assert _reason(lambda: ar.register_start_marks(adir, "nope")) == "bad-repo"
    assert not sm.registered(REPO)


def _cli(*args: str):
    return CliRunner().invoke(issue_pipeline_group, list(args))


def test_the_verbs_print_closed_results(adir: Path) -> None:
    missing = _cli("adopt-create", str(adir), "--issue", str(ISSUE))
    assert missing.exit_code == 2 and "--repo" in missing.output
    show = ["start-mark", "show", "--repo", REPO, "--issue", str(ISSUE)]
    assert json.loads(_cli(*show).output) == {"mark": None}
    assert not sm.mark_path(REPO, ISSUE).parent.exists()  # show only reads
    made = _cli("adopt-create", str(adir), "--issue", str(ISSUE), "--repo", REPO)
    assert made.exit_code == 0, made.output
    assert json.loads(_cli(*show).output) == sm.read(REPO, ISSUE)
    registered = _cli("start-mark", "register", str(adir), "--repo", REPO)
    assert json.loads(registered.output) == {
        "status": "registered",
        "marked": 0,
        "kept": 1,
    }
    sm.mark_path(REPO, ISSUE).chmod(0o644)
    bad = _cli(*show)
    assert (bad.exit_code, bad.output.strip()) == (1, "refused:start-mark-invalid")
