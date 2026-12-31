"""Task 5: the handoff-create, handoff-show and handoff-mark verbs."""

from __future__ import annotations

import fcntl
import hashlib
import json
import socket
import subprocess
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
from tests.issue_pipeline.fake_watcher import put_watcher, watcher_entry
from tests.issue_pipeline.test_route_floor import (
    PLACEHOLDER,
    ROWS,
    STAGE_PROMPT,
    summary,
)

ISSUE = 949
REPO = "IronbellyOrg/IronClaude"


@pytest.fixture(autouse=True)
def watcher(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A fake watcher store that says the watcher launched this claim (issue 985)."""
    home = tmp_path / "watcher-home"
    monkeypatch.setenv("HOME", str(home))
    put_watcher(home, REPO, watcher_entry(ISSUE))


@pytest.fixture
def folder(tmp_path: Path) -> Path:
    path = tmp_path / str(ISSUE)
    path.mkdir()
    return path


# The route floor check of handoff-create reads these three files: a bug of simple
# complexity with one valid step is not judged against the floor (issue 1083). The launch
# prompt is a plain file with no rendered Stage block.
INPUT_TEXT = {
    "launch-prompt.md": "text of launch-prompt.md\n",
    "next-steps.md": "1. `/sc:troubleshoot the symptom`\n",
    "issue-summary.md": "- Type: bug\n- Complexity: simple (rubric: `refs/claim.md`)\n",
}


@pytest.fixture
def inputs(tmp_path: Path) -> dict[str, Path]:
    files = {}
    for name, text in INPUT_TEXT.items():
        path = tmp_path / name
        path.write_text(text)
        files[name] = path
    return files


def _run(*args: str):
    return CliRunner().invoke(issue_pipeline_group, list(args))


def _create_args(folder: Path, inputs: dict[str, Path], **over: object) -> list[str]:
    opts: dict[str, object] = {
        "--repo": REPO,
        "--level": "worktree",
        "--outcome": "ready",
        "--path": "/wt/issue-949",
        "--branch": "me/issue-949",
        "--match-key": "path:/wt/issue-949",
        "--claim-started-at": "2026-12-01T00:00:00Z",
        "--launch-prompt": inputs["launch-prompt.md"],
        "--next-steps": inputs["next-steps.md"],
        "--issue-summary": inputs["issue-summary.md"],
    }
    opts.update(over)
    args = ["handoff-create", str(folder), "--issue", str(ISSUE)]
    for key, value in opts.items():
        if value is not None:
            args += [key, str(value)]
    return args


def _show(folder: Path) -> list[dict]:
    res = _run("handoff-show", str(folder), "--issue", str(ISSUE))
    assert res.exit_code == 0, res.output
    return json.loads(res.output)["handoffs"]


def test_the_three_verbs_are_in_help() -> None:
    out = _run("--help").output
    for verb in ("handoff-create", "handoff-show", "handoff-mark"):
        assert verb in out


def test_create_then_show_carries_the_input_hashes(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs))
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["status"] == "written"
    (rec,) = _show(folder)
    assert rec["state"] == "handed-off"
    assert rec["outcome"] == "ready"
    assert rec["level"] == "worktree"
    for name, path in inputs.items():
        entry = rec["inputs"][name]
        assert entry["path"] == str(path)
        assert entry["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()


def test_blocked_and_already(folder, inputs) -> None:
    _run(*_create_args(folder, inputs))
    same = _run(*_create_args(folder, inputs))
    assert same.exit_code == 0
    assert json.loads(same.output)["status"] == "already"
    other = _run(
        *_create_args(folder, inputs, **{"--claim-started-at": "2026-12-01T00:00:01Z"})
    )
    assert other.exit_code == 1  # blocked: nothing was written
    result = json.loads(other.output)
    assert result["status"] == "blocked"
    assert result["reason"] == "handoff-open"
    assert len(_show(folder)) == 1


def test_failed_outcome_needs_no_worktree_fields(folder) -> None:
    res = _run(
        "handoff-create", str(folder), "--issue", str(ISSUE), "--repo", REPO,
        "--level", "full", "--outcome", "failed", "--reason", "worktree-failed",
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["status"] == "written"
    (rec,) = _show(folder)
    assert rec["outcome"] == "failed"
    assert rec["worktree_path"] is None and rec["branch"] is None


def test_ready_without_path_is_refused(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs, **{"--path": None}))
    assert res.exit_code == 1
    assert res.output.startswith("refused:")
    assert _show(folder) == []


def test_ready_without_match_key_stores_null_key(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs, **{"--match-key": None}))
    assert res.exit_code == 0, res.output
    (rec,) = _show(folder)
    assert rec["worktree_key"] is None


def test_first_tab_status_and_warning_round_trip(folder, inputs) -> None:
    args = _create_args(
        folder,
        inputs,
        **{"--first-tab": "left", "--worktree-status": "created"},
    ) + ["--warning", "W-FIRST-TAB-LEFT"]
    res = _run(*args)
    assert res.exit_code == 0, res.output
    (rec,) = _show(folder)
    assert rec["worktree"] == {
        "status": "created",
        "first_tab": "left",
        "warnings": ["W-FIRST-TAB-LEFT"],
    }


def test_submit_flag_makes_level_full_submit(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs, **{"--level": "full"}), "--submit")
    assert res.exit_code == 0, res.output
    assert _show(folder)[0]["level"] == "full-submit"


def test_submit_flag_with_worktree_level_is_refused(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs), "--submit")
    assert res.exit_code == 1
    assert res.output.strip() == "refused:bad-level"


def test_folder_name_mismatch_is_refused(tmp_path, inputs) -> None:
    wrong = tmp_path / "123"
    wrong.mkdir()
    for args in (
        _create_args(wrong, inputs),
        ["handoff-show", str(wrong), "--issue", str(ISSUE)],
        ["handoff-mark", str(wrong), "--issue", str(ISSUE), "--handoff-id", "0" * 32,
         "--expect-revision", "1"],
    ):  # fmt: skip
        res = _run(*args)
        assert res.exit_code == 1
        assert res.output.strip() == "refused:issue-dir-mismatch"


def test_unknown_level_is_refused(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs, **{"--level": "everything"}))
    assert res.exit_code == 1
    assert res.output.strip() == "refused:bad-level"


def _mark(folder: Path, hid: str, rev: int, *extra: str):
    return _run(
        "handoff-mark", str(folder), "--issue", str(ISSUE),
        "--handoff-id", hid, "--expect-revision", str(rev), *extra,
    )  # fmt: skip


def test_mark_round_trip_and_refusals(folder, inputs) -> None:
    _run(*_create_args(folder, inputs))
    rec = _show(folder)[0]
    hid = rec["handoff_id"]
    res = _mark(folder, hid, 1, "--set", "coordinator_id=coord-1")
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["revision"] == 2
    stale = _mark(folder, hid, 1, "--set", "coordinator_id=coord-2")
    assert json.loads(stale.output)["status"] == "conflict"
    unknown = _mark(folder, hid, 2, "--set", "branch=x")
    assert unknown.exit_code == 1
    assert unknown.output.strip() == "refused:bad-set-key"
    malformed = _mark(folder, hid, 2, "--set", "coordinator_id")
    assert malformed.exit_code == 1
    assert malformed.output.strip() == "refused:bad-set"
    backup = _mark(folder, hid, 2, "--set", "cleanup.backup=pending")
    assert backup.exit_code == 0, backup.output
    assert _show(folder)[0]["cleanup"]["backup"] == "pending"
    go = _mark(
        folder, hid, 3, "--to", "start-reserved",
        "--set", "cleanup.claim=blocked", "--set", "cleanup.reason=claim-handle-unknown",
        "--set", f"execution.nonce={'a' * 32}", "--set", "execution.start_intent_id=i-1",
    )  # fmt: skip
    assert go.exit_code == 0, go.output
    assert json.loads(go.output)["state"] == "start-reserved"
    assert _show(folder)[0]["state"] == "start-reserved"


def test_held_lock_prints_retry_and_exits_75(folder, inputs) -> None:
    _run(*_create_args(folder, inputs))
    hid = _show(folder)[0]["handoff_id"]
    with open(folder / "handoff" / "lock", "rb") as held:
        fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        res = _mark(folder, hid, 1, "--set", "coordinator_id=coord-1")
        assert res.exit_code == 75
        assert res.output.strip() == "lock-held, retry"
        create = _run(
            *_create_args(
                folder, inputs, **{"--claim-started-at": "2026-12-01T00:00:09Z"}
            )
        )
        assert create.exit_code == 75


def _reserve_full_submit(folder, inputs) -> dict:
    res = _run(*_create_args(folder, inputs, **{"--level": "full"}), "--submit")
    assert res.exit_code == 0, res.output
    rec = _show(folder)[0]
    assert rec["level"] == "full-submit"
    go = _mark(
        folder, rec["handoff_id"], 1, "--to", "start-reserved",
        "--set", "cleanup.claim=blocked", "--set", "cleanup.reason=claim-handle-unknown",
        "--set", f"execution.nonce={'a' * 32}", "--set", "execution.start_intent_id=i-1",
    )  # fmt: skip
    return json.loads(go.output)


def test_full_submit_is_created_listed_and_its_reservation_goes_through(
    folder, inputs
) -> None:
    out = _reserve_full_submit(folder, inputs)
    assert out["status"] == "written" and out["state"] == "start-reserved"
    assert out["revision"] == 2
    assert list((folder / "handoff").glob("*.start-intent"))
    assert _show(folder)[0]["revision"] == 2


def test_full_submit_reservation_is_refused_when_the_switch_is_patched_false(
    folder, inputs, monkeypatch
) -> None:
    from superclaude.cli.issue_pipeline import handoff

    monkeypatch.setattr(handoff, "SUBMIT_AUTHORIZED", False)
    out = _reserve_full_submit(folder, inputs)
    assert out["status"] == "blocked" and out["reason"] == "submit-not-authorized"
    assert out["revision"] == 1
    assert not list((folder / "handoff").glob("*.start-intent"))
    assert _show(folder)[0]["revision"] == 1


# --- the route floor check of handoff-create (issue 1083) ---

FEATURE_COMPLEX = summary("feature", "complex")
FEATURE_MEDIUM = summary("feature", "medium")
# the issue 963 shape: a plan and a build step with no brainstorm and no design step
NO_BRAINSTORM = (
    "1. `/sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none`\n"
    "2. `/sc:implement <plan path>`\n"
)
HELD = ROWS["Feature, complex"]


def _floor_inputs(
    tmp_path: Path, summary_text: str, steps_text: str, prompt: str | None = None
) -> dict[str, Path]:
    texts = {
        "launch-prompt.md": prompt or "text of launch-prompt.md\n",
        "next-steps.md": steps_text,
        "issue-summary.md": summary_text,
    }
    files = {}
    for name, text in texts.items():
        path = tmp_path / name
        path.write_text(text)
        files[name] = path
    return files


def _verb(files: dict[str, Path], *, with_prompt: bool = True):
    args = [
        "route-floor", "check",
        "--summary", str(files["issue-summary.md"]),
        "--next-steps", str(files["next-steps.md"]),
    ]  # fmt: skip
    if with_prompt:
        args += ["--launch-prompt", str(files["launch-prompt.md"])]
    return _run(*args)


def test_issue_963_shape_for_a_feature_complex_is_refused_and_writes_no_record(
    folder, tmp_path
) -> None:
    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
    res = _run(*_create_args(folder, files))
    assert res.exit_code == 1
    assert res.output.strip() == "refused:route-floor"
    assert "launch" not in res.output  # a reason word only, no advice
    assert _show(folder) == []


def test_a_held_chain_is_written(folder, tmp_path) -> None:
    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, HELD)
    res = _run(*_create_args(folder, files))
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["status"] == "written"
    assert len(_show(folder)) == 1


def test_a_stage_option_with_an_ordinary_prompt_does_not_exempt(
    folder, tmp_path
) -> None:
    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
    res = _run(*_create_args(folder, files, **{"--stage": "plan"}))
    assert res.exit_code == 1
    assert res.output.strip() == "refused:route-floor"
    assert _show(folder) == []


def test_a_rendered_stage_block_in_the_launch_prompt_exempts(folder, tmp_path) -> None:
    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM, prompt=STAGE_PROMPT)
    res = _run(*_create_args(folder, files, **{"--stage": "spec"}))
    assert res.exit_code == 0, res.output
    assert len(_show(folder)) == 1
    verb = _verb(files)
    assert verb.exit_code == 0
    assert verb.output.splitlines()[0] == "route floor: not applicable (stage)"


@pytest.mark.parametrize(
    "summary_text,steps_text,prompt",
    [
        (FEATURE_COMPLEX, NO_BRAINSTORM, None),
        (FEATURE_COMPLEX, HELD, None),
        (FEATURE_COMPLEX, NO_BRAINSTORM, STAGE_PROMPT),
        (summary("bug", "complex"), NO_BRAINSTORM, None),
        (summary("feature", "simple"), NO_BRAINSTORM, None),
        (FEATURE_COMPLEX, "1. `/sc:workflow x`\n", None),
    ],
    ids=["violated", "held", "stage", "bug", "simple-feature", "one-step"],
)
def test_the_verb_and_handoff_create_give_the_same_decision(
    folder, tmp_path, summary_text, steps_text, prompt
) -> None:
    files = _floor_inputs(tmp_path, summary_text, steps_text, prompt)
    verb = _verb(files)
    create = _run(*_create_args(folder, files))
    # exit 1 of the verb is the refusal route-floor; exit 0 is a written record
    assert verb.exit_code == create.exit_code
    assert (create.output.strip() == "refused:route-floor") == (verb.exit_code == 1)
    assert len(_show(folder)) == (0 if verb.exit_code == 1 else 1)


def test_a_failed_or_blocked_outcome_is_not_checked(folder, tmp_path) -> None:
    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
    res = _run(
        *_create_args(
            folder,
            files,
            **{"--outcome": "failed", "--reason": "worktree-failed", "--path": None},
        )
    )
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["status"] == "written"
    (rec,) = _show(folder)
    assert rec["outcome"] == "failed"


def test_an_unknown_level_with_a_violating_chain_is_bad_level(folder, tmp_path) -> None:
    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
    res = _run(*_create_args(folder, files, **{"--level": "everything"}))
    assert res.exit_code == 1
    assert res.output.strip() == "refused:bad-level"
    assert _show(folder) == []


def test_the_floor_check_comes_before_the_setup_refusals_of_handoff_create(
    folder, tmp_path
) -> None:
    # a repo name that handoff.create refuses (bad-repo), on a chain that breaks the floor
    bad = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
    res = _run(*_create_args(folder, bad, **{"--repo": "not-a-repo"}))
    assert res.exit_code == 1
    assert res.output.strip() == "refused:route-floor"
    assert _show(folder) == []
    # the same repo name on a held chain gets past the floor and is refused by handoff.create
    other = tmp_path / "second"
    other.mkdir()
    held = _floor_inputs(other, FEATURE_COMPLEX, HELD)
    res = _run(*_create_args(folder, held, **{"--repo": "not-a-repo"}))
    assert res.exit_code == 1
    assert res.output.strip() == "refused:bad-repo"
    assert _show(folder) == []


def _no_output(text: str) -> str:
    return text.replace(f" --output {PLACEHOLDER}", "")


def _no_append(text: str) -> str:
    return "\n".join(line for line in text.split("\n") if not line.startswith("3. "))


@pytest.mark.parametrize(
    "change,word",
    [(_no_output, "design-output-missing"), (_no_append, "design-append-missing")],
)
def test_a_design_step_without_output_or_append_is_refused_unless_a_stage_claim(
    folder, tmp_path, change, word
) -> None:
    broken = change(ROWS["Feature, medium"])
    assert broken != ROWS["Feature, medium"]
    files = _floor_inputs(tmp_path, FEATURE_MEDIUM, broken)
    res = _run(*_create_args(folder, files))
    assert res.exit_code == 1
    assert res.output.strip() == "refused:route-floor"
    assert _show(folder) == []
    # the verb names the word, as step 2a calls it (no --launch-prompt)
    verb = _verb(files, with_prompt=False)
    assert verb.exit_code == 1
    assert verb.output.splitlines()[0] == f"route floor: violated: {word}"
    # a claim made with --stage (a rendered stage block) is not judged
    staged = _floor_inputs(tmp_path, FEATURE_MEDIUM, broken, prompt=STAGE_PROMPT)
    res = _run(*_create_args(folder, staged, **{"--stage": "spec"}))
    assert res.exit_code == 0, res.output


@pytest.mark.parametrize("name", sorted(ROWS))
def test_the_default_rows_pass_the_verb_without_a_launch_prompt(tmp_path, name) -> None:
    kind, complexity = (part.lower() for part in name.split(", "))
    files = _floor_inputs(tmp_path, summary(kind, complexity), ROWS[name])
    res = _verb(files, with_prompt=False)
    assert res.exit_code == 0, (name, res.output)


def test_handoff_create_makes_no_network_call(folder, tmp_path, monkeypatch) -> None:
    def refuse(*args, **kwargs):
        raise AssertionError("handoff-create reached for the network or a process")

    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket, "create_connection", refuse)
    monkeypatch.setattr(subprocess, "Popen", refuse)
    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, HELD)
    assert _run(*_create_args(folder, files)).exit_code == 0
    other = tmp_path / "second"
    other.mkdir()
    bad = _floor_inputs(other, FEATURE_COMPLEX, NO_BRAINSTORM)
    res = _run(*_create_args(folder, bad))
    # an AssertionError from refuse() also gives exit 1 but prints no refusal text
    assert res.exit_code == 1
    assert res.output.strip() == "refused:route-floor"


def _failed_args(folder: Path, reason: str = "w-failed") -> list[str]:
    return [
        "handoff-create",
        str(folder),
        "--issue",
        str(ISSUE),
        "--repo",
        REPO,
        "--level",
        "worktree",
        "--outcome",
        "failed",
        "--reason",
        reason,
        "--worktree-status",
        "none",
    ]


def test_a_retried_failed_handoff_keeps_one_id_until_it_is_settled(
    folder, monkeypatch
) -> None:
    from superclaude.cli.issue_pipeline import approval_record

    ticks = iter(f"2026-12-01T00:00:0{n}Z" for n in range(10))
    monkeypatch.setattr(approval_record, "utc_now", lambda: next(ticks))
    first = json.loads(_run(*_failed_args(folder)).output)
    again = _run(*_failed_args(folder))
    assert again.exit_code == 0
    retry = json.loads(again.output)
    assert (retry["status"], retry["handoff_id"]) == ("already", first["handoff_id"])
    settled = _run(
        "handoff-mark",
        str(folder),
        "--issue",
        str(ISSUE),
        "--handoff-id",
        first["handoff_id"],
        "--expect-revision",
        "1",
        "--to",
        "settled",
    )
    assert settled.exit_code == 0, settled.output
    later = json.loads(_run(*_failed_args(folder)).output)
    assert later["status"] == "written" and later["handoff_id"] != first["handoff_id"]
    stale = _run(
        "handoff-mark",
        str(folder),
        "--issue",
        str(ISSUE),
        "--handoff-id",
        later["handoff_id"],
        "--expect-revision",
        "9",
        "--to",
        "settled",
    )
    assert stale.exit_code == 1 and json.loads(stale.output)["status"] == "conflict"
