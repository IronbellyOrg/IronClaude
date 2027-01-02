"""A bound plan-writing worker can ask and be released (Plan B Task 14, design G2).

The worker is bound the way the guard binds any session: a first prompt that
holds ``[sc-launch:v1:<32 hex>]`` and a matching ``pending/<nonce>`` record the
test writes, never a ``sessions/<id>`` file written by hand. The release is the
coordinator-side ``release`` helper, which creates the session's ``.ok`` file.
"""

from __future__ import annotations

import re
import time

import pytest

from superclaude.cli.issue_pipeline import approval_record, brief, release
from tests.hooks.test_launch_level_guard import (
    LEVEL_FILES,
    NONCE,
    ORCA_IDE_NAMES,
    SID,
    _assert_bound,
    _assert_decision,
    _bash,
    _bind,
    _marker,
    _pending,
    _prompt,
    _run,
    _second_name_rows,
    _skill,
    _store,
)

HEARTBEAT = (
    "orca orchestration send --from term_1d62 --type heartbeat --subject alive"
    " --task-id task_9b94 --dispatch-id ctx_e194 --phase implementing"
)
ASK = (
    "orca orchestration ask --from term_1d62 --question plan-ready --timeout-ms 600000"
)


def _bind_worker(tmp_path) -> None:
    _pending(tmp_path, "worktree", NONCE)
    result = _run(_prompt(_marker() + " write the plan for issue 9"), tmp_path)
    assert (result.returncode, result.stdout, result.stderr) == (0, b"", b"")
    _assert_bound(tmp_path, SID, "worktree")


def _allowed(result) -> bool:
    return (result.returncode, result.stdout, result.stderr) == (0, b"", b"")


def test_a_prompt_with_the_marker_binds_the_worker_and_one_without_does_not(tmp_path):
    _bind_worker(tmp_path)
    other = tmp_path / "other"
    other.mkdir()
    assert _allowed(_run(_prompt("write the plan for issue 9"), other))
    assert not (_store(other / "home") / "sessions" / SID).exists()


@pytest.mark.parametrize(
    "command",
    [
        HEARTBEAT,
        ASK,
        HEARTBEAT + ' --body "the plan is ready for approval"',
        HEARTBEAT + ' --phase "<short: investigating|implementing|reviewing|waiting>"',
        "orca orchestration ask --from term_1d62 --question 'may I proceed? (yes or no)'",
        "orca orchestration send --type worker_done --subject done --outcome succeeded",
        HEARTBEAT + ' --body "ready; please approve (issue 9) & reply"',
        HEARTBEAT + " --body 'do not use --to dispatch:x'",
        HEARTBEAT + " --json",
        "/usr/local/bin/" + HEARTBEAT,
    ],
)
def test_a_bound_worker_may_send_and_ask_its_coordinator(tmp_path, command):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(command), tmp_path))


def test_the_address_check_ends_well_inside_the_hook_time_limit(tmp_path):
    _bind_worker(tmp_path)
    command = "orca orchestration send " + "--a b " * 1300
    started = time.monotonic()
    result = _run(_bash(command), tmp_path)
    assert time.monotonic() - started < 5
    _assert_decision(result, tmp_path, "LL-ESCAPE", "W", text=True)


@pytest.mark.parametrize(
    "command",
    [
        "git push origin x; " + "orca " * 12000,
        "git push origin x; " + "orca -x " * 4000,
        "git push origin x; " + "orca status " * 5000,
        "git push origin x; " + "orca worktree list " * 3000,
        # issue 1853: the second program name, under the guard's 65,536-byte cutoff
        "git push origin x; " + "orca-ide status " * 3000,
    ],
)
def test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit(
    tmp_path, command
):
    _bind_worker(tmp_path)
    started = time.monotonic()
    result = _run(_bash(command), tmp_path)
    assert time.monotonic() - started < 3
    assert result.returncode == 2


@pytest.mark.parametrize(
    "command",
    [
        # a bound worker passes no --to at all: the Orca default is its own coordinator
        HEARTBEAT + " --to run:run_93bf",
        ASK + " --to run:run_93bf",
        HEARTBEAT + ' --to "run:run_93bf"',
        ASK + " --to=run:run_93bf",
        HEARTBEAT + " --to=run:run_93bf",
        ASK + ' --to "run:run_93bf"',
        HEARTBEAT + " --To run:r1",
        ASK + " --To run:r1",
        HEARTBEAT + " --TO=run:r1",
        ASK + " --TO=run:r1",
        HEARTBEAT + " --to dispatch:ctx_other",
        HEARTBEAT + ' --to "@all"',
        HEARTBEAT + " --to @idle",
        HEARTBEAT + " --to @worktree:abc",
        HEARTBEAT + " --to term_other",
        HEARTBEAT + " --to=dispatch:ctx_other",
        HEARTBEAT + " --to run:run_93bf --to dispatch:ctx_other",
        HEARTBEAT + " --to",
        HEARTBEAT + " --run run_other",
        ASK + " --to dispatch:ctx_other",
        ASK + " --run=run_other",
        # a shell expansion that puts a --to on the real command line unseen
        HEARTBEAT + " --{to=dispatch:ctx_o,}",
        HEARTBEAT + " --t{o=dispatch:ctx_o,}",
        HEARTBEAT + " -{-to=dispatch:ctx_o,}",
        "X=to; " + HEARTBEAT + " --$X dispatch:ctx_o",
        "X=to; " + HEARTBEAT + " --${X} dispatch:ctx_o",
        HEARTBEAT + " --to run:r1 `echo --to dispatch:x`",
        HEARTBEAT + " --to run:r1 $(echo --to dispatch:x)",
        ASK + " --{to=dispatch:ctx_o,}",
        # a line continuation or a glob hides the --to from the word view
        HEARTBEAT + " \\\n--to dispatch:ctx_o",
        "orca orchestration send \\\n--to dispatch:ctx_o --type heartbeat",
        HEARTBEAT + " --t*",
        HEARTBEAT + " --t[o]",
        HEARTBEAT + " --t?",
        HEARTBEAT + " *",
        HEARTBEAT + ' --body "$HOME"',
        HEARTBEAT + " --body hi\n--to dispatch:ctx_o",
        "echo hi; " + HEARTBEAT,
        HEARTBEAT + " | cat",
        HEARTBEAT + " --body 'it'\"'\"'s' --to=@all",
        # a quoted ; | ( starts a new segment in the word view; the raw command does not
        HEARTBEAT + ' --phase "a|b" --to dispatch:ctx_o',
        ASK + " --question '(x)' --to dispatch:ctx_o",
        HEARTBEAT + ' --body "x; y" --to @all',
        HEARTBEAT + ' --to "run:r1,dispatch:ctx_o"',
        HEARTBEAT + ' "--to" "@all"',
        HEARTBEAT + " --body 'two\nlines'",
        # spellings Orca might read as --to or --run, bare words and other shapes
        HEARTBEAT + " --t dispatch:ctx_o",
        HEARTBEAT + " --=dispatch:ctx_o",
        HEARTBEAT + " -t dispatch:ctx_o",
        HEARTBEAT + " -- --to dispatch:ctx_o",
        ASK + " --ru run_other",
        HEARTBEAT + " --json dispatch:ctx_o",
        "orca orchestration send x",
        "X=1 " + HEARTBEAT,
        "env " + HEARTBEAT,
        HEARTBEAT + " --body " + "a" * 9000,
        # an option name in another case
        HEARTBEAT + " --To dispatch:ctx_o",
        HEARTBEAT + " --TO=dispatch:ctx_o",
        ASK + " --RUN run_other",
        # another Orca server is not the worker's own coordinator
        HEARTBEAT + " --environment other",
        ASK + " --pairing-code abc123",
        # an option before the verb words may take the next word as its value
        "orca --foo status orchestration send --to dispatch:ctx_o",
        "orca --foo status orchestration send --to @all",
        "orca --json orchestration send --to dispatch:ctx_o",
        "orca --version orchestration send --to dispatch:ctx_o",
        "orca *status orchestration send --to dispatch:ctx_o",
        "orca ?tatus orchestration ask --to @all",
    ],
)
def test_a_bound_worker_cannot_address_another_worker_or_a_group(tmp_path, command):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
    )


# --- issue 1446: the completion call a governed worker sends -----------------------

WORKER_DONE = (
    "orca orchestration send --from term_1d62 --type worker_done"
    ' --subject "plan done" --body "{body}"'
    " --task-id task_b5dfd99e2619 --dispatch-id ctx_edef53ea30df"
    " --outcome succeeded --report-path .dev/issues/9/result.md"
)
PLAIN_BODY = "I wrote the plan. I found one blocker. Nothing else is left."


def _done(body: str = PLAIN_BODY) -> str:
    return WORKER_DONE.format(body=body)


def test_a_bound_worker_may_send_worker_done_with_task_and_dispatch_ids(tmp_path):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(_done()), tmp_path))


@pytest.mark.parametrize(
    ("body", "msg_id"),
    [
        ("see `result.md` for the report", "LL-ESCAPE"),
        ("the cost was $5", "LL-ESCAPE"),
        ("the bare claude command is refused now", "LL-ESCAPE"),
        ("first line\nsecond line", "LL-ESCAPE"),
        ("word " * 1700, "LL-ESCAPE"),
        ("I ran git commit then git push of my branch", "LL-PUSH"),
        ("issue-pipeline complete is the coordinator job", "LL-TAMPER"),
    ],
    ids=[
        "backtick",
        "dollar",
        "claude-word",
        "line-break",
        "over-8192-bytes",
        "git-push",
        "complete",
    ],
)
def test_a_worker_done_body_the_guard_refuses_keeps_its_reason(tmp_path, body, msg_id):
    _bind_worker(tmp_path)
    result = _run(_bash(_done(body)), tmp_path)
    _assert_decision(result, tmp_path, msg_id, "W", text=True)


def test_worker_done_with_an_address_is_still_refused(tmp_path):
    _bind_worker(tmp_path)
    result = _run(_bash(_done() + " --to run:run_93bf"), tmp_path)
    _assert_decision(result, tmp_path, "LL-ESCAPE", "W", text=True)


COMPLETION_SPAN = re.compile(r"`(orca orchestration send --from [^`\n]*)`")
PLACEHOLDERS = {
    "<handle>": "term_1d62",
    "<task_id>": "task_b5dfd99e2619",
    "<dispatch_id>": "ctx_edef53ea30df",
    "<subject>": "plan done",
    "<body>": PLAIN_BODY,
}
GOVERNED = {"W": "worktree", "F": "full", "FS": "full-submit"}


def completion_span(text: str) -> str:
    """The one documented completion call on the ``Report:`` line of a brief."""
    lines = [line for line in text.splitlines() if line.startswith("Report:")]
    assert len(lines) == 1, "the brief has no single Report: line"
    spans = COMPLETION_SPAN.findall(lines[0])
    assert len(spans) == 1, (
        "the brief holds no documented completion call: expected one inline code "
        "span that starts with 'orca orchestration send --from' on the Report: line"
    )
    return spans[0]


@pytest.mark.parametrize("level", list(GOVERNED))
def test_the_brief_documents_a_worker_done_call_the_guard_accepts(tmp_path, level):
    span = completion_span(brief.build(9, "plan", None, NONCE, GOVERNED[level]))
    for part in (
        "--type worker_done",
        "--task-id",
        "--dispatch-id",
        "--report-path .dev/issues/9/result.md",
    ):
        assert part in span, part
    for option in ("--to", "--run", "--environment", "--pairing-code"):
        assert option not in span.split(), option
    call = span
    for placeholder, value in PLACEHOLDERS.items():
        call = call.replace(placeholder, value)
    assert "<" not in call and "\n" not in call
    _bind(tmp_path, *LEVEL_FILES[level])
    assert _allowed(_run(_bash(call), tmp_path))


@pytest.mark.parametrize(
    "command",
    [
        "orca orchestration dispatch x",
        "orca orchestration reply --id msg_x --body hi",
        "orca terminal send --text approved",
        "orca worktree create --name x",
        "orca agent launch --name w",
        # the same verbs behind an option, a flag value or a glob
        "orca --foo status orchestration dispatch x",
        "orca --foo status worktree create --name x",
        "orca --foo worktree list worktree create",
        "orca orchestration dispatch x --note --help",
        "orca * --help",
        "orca worktree list *",
        "orca * status orchestration send --to dispatch:ctx_o",
        "orca agent launch --name w --help",
        "orca skills install x",
        "orca skills update x",
        "orca skills share x",
        "orca skills installed foo",
        "orca skills get *",
        "orca --json skills get x",
    ],
)
def test_every_other_orca_word_stays_blocked_for_a_bound_worker(tmp_path, command):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
    )


@pytest.mark.parametrize(
    "command",
    [
        "orca status",
        "orca --version",
        "orca worktree list",
        "orca list --help",
        "orca agent launch -h",
        "orca skills get orchestration",
        "orca skills list",
        "orca skills list --json",
        "orca skills get orchestration --reference recovery-and-cleanup",
        "/usr/local/bin/orca skills get orchestration",
    ],
)
def test_the_read_only_orca_forms_stay_allowed_for_a_bound_worker(tmp_path, command):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(command), tmp_path))


@pytest.mark.parametrize(
    ("command", "msg_id"),
    [
        ("git push -u origin feature", "LL-PUSH"),
        ("gh pr create --repo IronbellyOrg/IronClaude --title x", "LL-SUBMIT"),
        ("git commit -m x", "LL-COMMIT"),
    ],
)
def test_a_bound_worker_is_still_blocked_from_publishing(tmp_path, command, msg_id):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(HEARTBEAT), tmp_path))
    _assert_decision(_run(_bash(command), tmp_path), tmp_path, msg_id, "W", text=True)


APPROVED_ISSUE = 9
APPROVED_HASH = "c" * 64
APPROVED_AT = "2026-11-29T12:00:00Z"


def _approvals_without_row(tmp_path):
    """An approvals directory with the adoption row, and no approval row yet."""
    d = tmp_path / "approvals"
    approval_record.init_dir(d)
    approval_record.adopt_create(
        d, APPROVED_ISSUE, "plan", APPROVED_AT, repo="IronbellyOrg/IronClaude"
    )
    return d


def test_bound_send_ask_implement_blocked_release_implement_allowed(tmp_path):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(HEARTBEAT), tmp_path))
    assert _allowed(_run(_bash(ASK), tmp_path))
    _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, "LL-IMPL", "W")
    store = _store(tmp_path / "home")
    approvals = _approvals_without_row(tmp_path)
    kw = {
        "approvals_dir": approvals,
        "issue": APPROVED_ISSUE,
        "plan_hash": APPROVED_HASH,
    }
    # No approval row: the release refuses, writes no .ok file, implement stays blocked.
    with pytest.raises(release.ReleaseError) as err:
        release.release(SID, store, **kw)
    assert err.value.reason == "no-approval"
    assert not (store / "sessions" / f"{SID}.ok").exists()
    _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, "LL-IMPL", "W")
    # The approval is recorded: the release succeeds and implement is allowed.
    approval_record.record_create(
        approvals,
        APPROVED_ISSUE,
        "plan",
        APPROVED_HASH,
        "comment",
        "c-1",
        "u_1",
        APPROVED_AT,
    )
    assert release.release(SID, store, **kw) == "released"
    assert _allowed(_run(_skill("sc:implement"), tmp_path))
    assert _allowed(_run(_bash(HEARTBEAT), tmp_path))


def test_a_forged_release_from_the_workers_own_session_is_blocked_as_tampering(
    tmp_path,
):
    _bind_worker(tmp_path)
    forged = f"touch ~/.claude/state/launch-level/sessions/{SID}.ok"
    _assert_decision(
        _run(_bash(forged), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
    )
    _assert_decision(_run(_skill("sc:implement"), tmp_path), tmp_path, "LL-IMPL", "W")


@pytest.mark.parametrize(
    "command",
    [
        f"superclaude issue-pipeline release-worker {SID}",
        f"uv run superclaude issue-pipeline release-worker {SID}",
        "superclaude issue-pipeline adopt-create 12",
        "superclaude issue-pipeline record-create x",
        "superclaude issue-pipeline record-mark x",
        'python -c "from superclaude.cli.issue_pipeline import release"',
    ],
)
def test_a_bound_worker_cannot_run_the_coordinator_side_pipeline_verbs(
    tmp_path, command
):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
    )


@pytest.mark.parametrize(
    "command",
    [
        "superclaude issue-pipeline plan-hash plan.md",
        "superclaude issue-pipeline check-approval 12",
    ],
)
def test_a_bound_worker_may_still_run_plan_hash_and_check_approval(tmp_path, command):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(command), tmp_path))


def test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not(
    tmp_path,
):
    import json
    import os
    import subprocess
    import sys

    from superclaude.cli.issue_pipeline import brief
    from tests.skills.test_issue_orca_worktree import SCRIPT

    home = tmp_path / "home"
    home.mkdir()
    env = dict(os.environ, HOME=str(home))
    out = subprocess.run(
        [sys.executable, str(SCRIPT), "pending", "--level", "worktree"],
        capture_output=True,
        text=True,
        env=env,
        check=True,
    ).stdout
    nonce = json.loads(out)["nonce"]
    governed = brief.build(9, "plan", None, nonce)
    assert _allowed(_run(_prompt(governed), tmp_path))
    _assert_bound(tmp_path, SID, "worktree")
    other = tmp_path / "other"
    other.mkdir()
    assert _allowed(_run(_prompt(brief.build(9, "plan")), other))
    assert not (_store(other / "home") / "sessions" / SID).exists()


@pytest.mark.parametrize("level", ["full", "full-submit"])
def test_a_governed_implement_brief_binds_the_worker_at_the_pending_level(
    tmp_path, level
):
    import json
    import os
    import subprocess
    import sys

    from superclaude.cli.issue_pipeline import brief
    from tests.skills.test_issue_orca_worktree import SCRIPT

    home = tmp_path / "home"
    home.mkdir()
    env = dict(os.environ, HOME=str(home))
    args = ["--level", level]
    record = level
    wt = None
    if level == "full-submit":
        # The script reads the branch from the issue worktree itself (issue 1143).
        wt = tmp_path / "issue-9"
        subprocess.run(
            ["git", "init", "-q", "-b", "ironbelly/issue-9", str(wt)], check=True
        )
        args += [
            "--number",
            "9",
            "--worktree",
            str(wt),
            "--handoff-branch",
            "ironbelly/issue-9",
        ]
        record = "full-submit\nironbelly/issue-9\n"
    out = subprocess.run(
        [sys.executable, str(SCRIPT), "pending", *args],
        capture_output=True,
        text=True,
        env=env,
        cwd=wt,
        check=True,
    ).stdout
    nonce = json.loads(out)["nonce"]
    governed = brief.build(9, "implement", None, nonce, level)
    assert _allowed(_run(_prompt(governed), tmp_path))
    bound = (_store(home) / "sessions" / SID).read_text()
    assert bound == record
    _assert_bound(tmp_path, SID, record)
    if level == "full-submit":
        # Bound at the recorded branch: its own branch pushes, any other does not.
        assert _allowed(_run(_bash("git push origin ironbelly/issue-9"), tmp_path))
        other = _run(_bash("git push origin attacker"), tmp_path)
        _assert_decision(other, tmp_path, "LL-OFF-BRANCH", "FS", text=True)


# --- plan Task 13: `issue-pipeline complete` is the coordinator's alone ----------

COMPLETE_PY = "src/superclaude/cli/issue_pipeline/complete.py"


@pytest.mark.parametrize(
    "command",
    [
        "superclaude issue-pipeline complete --repo o/r --issue 5",
        "uv run superclaude issue-pipeline complete --repo o/r --issue 5",
        "python -m superclaude.cli.issue_pipeline.complete",
        'python -c "from superclaude.cli.issue_pipeline import complete"',
        'python -c "from superclaude.cli.issue_pipeline.complete import run"',
        'python -c "from superclaude.cli import issue_pipeline as p; p.complete.run()"',
        "superclaude issue-pipeline complete",  # at the very end of the command text
        "cd /tmp && superclaude issue-pipeline complete",
    ],
)
def test_a_governed_session_cannot_run_the_complete_verb_or_module(tmp_path, command):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
    )


@pytest.mark.parametrize(
    "command",
    [
        f"sed -n 1,5p {COMPLETE_PY}",
        f"git diff {COMPLETE_PY}",
        f"uv run ruff check {COMPLETE_PY}",
    ],
)
def test_accepted_over_match_a_command_naming_complete_py_is_refused(tmp_path, command):
    # The pattern is best effort and over-matches on purpose; the grant-row rule is the control.
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
    )


@pytest.mark.parametrize(
    "command",
    [
        "superclaude issue-pipeline plan-hash plan.md",
        "superclaude issue-pipeline check-approval 12",
        "superclaude issue-pipeline plan-hash docs/completed/plan.md",
        "superclaude issue-pipeline plan-hash notes/complete-the-plan.md",
        "uv run pytest tests/issue_pipeline/test_complete.py",
        "uv run pytest tests/issue_pipeline/test_complete_cli.py",
    ],
)
def test_the_verbs_and_tests_that_only_mention_complete_stay_allowed(tmp_path, command):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(command), tmp_path))


def test_a_commit_message_with_the_word_complete_is_not_a_tamper(tmp_path):
    _bind_worker(tmp_path)
    result = _run(_bash('git commit -m "docs: complete the fu1 design"'), tmp_path)
    # a worktree-level session may not commit, but the reason is LL-COMMIT, not LL-TAMPER
    _assert_decision(result, tmp_path, "LL-COMMIT", "W", text=True)


ADVANCE = (
    "superclaude issue-pipeline advance --repo IronbellyOrg/IronClaude --issue 9 "
    "--project-id PVT_x --from Plan --to Implement"
)


@pytest.mark.parametrize(
    "command",
    [ADVANCE, "uv run " + ADVANCE, "cd /tmp && superclaude issue-pipeline advance"],
)
def test_a_governed_session_cannot_run_the_advance_verb(tmp_path, command):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
    )


def test_an_ungoverned_session_may_run_the_advance_verb(tmp_path):
    assert _allowed(_run(_bash(ADVANCE), tmp_path))


def test_claim_status_stays_unclassified_for_a_bound_worker(tmp_path):
    _bind_worker(tmp_path)
    assert _allowed(
        _run(
            _bash("superclaude issue-pipeline claim-status 12 --repo o/r --json"),
            tmp_path,
        )
    )


def test_stage_status_stays_unclassified_for_a_bound_worker(tmp_path):
    """`stage-status` is a read; the guard does not classify it (plan Task 13)."""
    _bind_worker(tmp_path)
    assert _allowed(
        _run(
            _bash("superclaude issue-pipeline stage-status 12 --repo o/r --json"),
            tmp_path,
        )
    )


@pytest.mark.parametrize(
    "command",
    [
        "superclaude issue-pipeline handoff-create .dev/issues/12/handoff",
        "uv run superclaude issue-pipeline handoff-create .dev/issues/12/handoff",
        "superclaude issue-pipeline handoff-mark .dev/issues/12/handoff --state settled",
        "cd /tmp && superclaude issue-pipeline handoff-mark x",
    ],
)
def test_a_bound_worker_cannot_run_the_handoff_write_verbs(tmp_path, command):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
    )


def test_a_bound_worker_may_still_run_handoff_show(tmp_path):
    _bind_worker(tmp_path)
    assert _allowed(
        _run(
            _bash("superclaude issue-pipeline handoff-show .dev/issues/12/handoff"),
            tmp_path,
        )
    )


def test_an_unbound_session_may_run_handoff_create(tmp_path):
    command = "superclaude issue-pipeline handoff-create .dev/issues/12/handoff"
    assert _allowed(_run(_bash(command), tmp_path))


# --- issue 985: the start mark write verbs are not a worker's ----------------------

START_MARK_WRITES = (
    "superclaude issue-pipeline start-mark reserve .dev/issues/12 --issue=12",
    "superclaude issue-pipeline start-mark confirm .dev/issues/12 --issue=12",
    "superclaude issue-pipeline start-mark register /tmp/approvals --repo o/r",
)
START_MARK_SHOW = "superclaude issue-pipeline start-mark show --repo o/r --issue 12"


@pytest.mark.parametrize("prefix", ["", "uv run ", "cd /tmp && "])
@pytest.mark.parametrize("command", START_MARK_WRITES)
def test_a_bound_worker_cannot_run_the_start_mark_write_verbs(
    tmp_path, command, prefix
):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(prefix + command), tmp_path),
        tmp_path,
        "LL-TAMPER",
        "W",
        text=True,
    )


@pytest.mark.parametrize(
    "command",
    [
        START_MARK_SHOW,
        "uv run " + START_MARK_SHOW,
        "uv run pytest tests/issue_pipeline/test_start_mark.py",
        "uv run pytest tests/issue_pipeline/test_hand_start.py -k confirm",
    ],
)
def test_a_bound_worker_may_read_a_start_mark_and_run_its_tests(tmp_path, command):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(command), tmp_path))


@pytest.mark.parametrize("command", [*START_MARK_WRITES, START_MARK_SHOW])
def test_an_unbound_session_may_run_every_start_mark_verb(tmp_path, command):
    assert _allowed(_run(_bash(command), tmp_path))


# --- issue 1089: `project-setup apply` writes to GitHub ----------------------------


@pytest.mark.parametrize(
    "command",
    [
        "superclaude project-setup apply --confirm abc",
        "uv run superclaude project-setup apply --files --development main",
        "cd /tmp && superclaude project-setup apply",
        "superclaude project-setup  apply --confirm abc",
        "superclaude project-setup\t\tapply --confirm abc",
        "superclaude project-setup \\\napply --confirm abc",
        "superclaude project-setup -- apply --confirm abc",
        "superclaude project-setup >log apply --confirm abc",
        "superclaude project-setup 2>&1 apply --confirm abc",
        "superclaude project-setup " + "3>/dev/null " * 7 + "apply --confirm abc",
        "superclaude project-setup apply;true",
        "superclaude project-setup apply|tee log",
        "superclaude project-setup apply&&true",
        "superclaude project-setup apply>log",
        "(superclaude project-setup apply)",
        'superclaude project-setup  "apply" --confirm abc',
        "superclaude project-setup $'apply' --confirm abc",
        "python -m superclaude.cli.main project-setup  apply",
    ],
)
def test_a_bound_worker_cannot_run_project_setup_apply(tmp_path, command):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
    )


@pytest.mark.parametrize(
    "command",
    [
        "superclaude project-setup check",
        "superclaude project-setup  check|tee log",
        "superclaude project-setup check --json >apply",
    ],
)
def test_a_bound_worker_may_run_project_setup_check(tmp_path, command):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(command), tmp_path))


# --- issue 1147: `issue-pipeline publish-ok` is the coordinator's alone ------------
PUBLISH_OK = (
    "superclaude issue-pipeline publish-ok --issue 9 --head "
    + "0123456789abcdef0123456789abcdef01234567"
    + " --package TASK-WF-demo-20261204-000001 --evidence-id chat-1 --actor owner"
)


@pytest.mark.parametrize(
    "command",
    [
        PUBLISH_OK,
        "uv run " + PUBLISH_OK,
        "cd /tmp && " + PUBLISH_OK,
        "superclaude issue-pipeline publish-ok --issue 9 --revoke",
    ],
)
def test_a_bound_worker_cannot_run_publish_ok(tmp_path, command):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-TAMPER", "W", text=True
    )


def test_an_unbound_session_may_run_publish_ok(tmp_path):
    assert _allowed(_run(_bash(PUBLISH_OK), tmp_path))


def test_a_bound_worker_may_still_run_the_read_only_plan_gate(tmp_path):
    _bind_worker(tmp_path)
    gate = (
        "uv run --no-project ~/.claude/skills/sc-workflow-protocol/scripts/"
        "remediate.py gate --root . --issue 9"
    )
    assert _allowed(_run(_bash(gate), tmp_path))


# --- the second program name orca-ide (issue 1853) ------------------------------
# The guard refuses under ``orca-ide`` (bare or at the end of a path) what it
# refuses under ``orca``. A send or ask under ``orca-ide`` whose quoted message
# holds the words of a send or ask under ``orca`` stays refused.

IDE_PATH = ORCA_IDE_NAMES[1]
IDE_SEND = "orca-ide orchestration send --from term_1 --type heartbeat --subject alive"
ORCA_SEND = "orca orchestration send --from term_1 --type heartbeat --subject alive"


def _rows_of(test) -> list[str]:
    """The parametrised commands of an existing test, read from its marks."""
    marks = [m for m in test.pytestmark if m.name == "parametrize"]
    return [row for mark in marks for row in mark.args[1]]


@pytest.mark.parametrize(
    "command",
    _second_name_rows(
        _rows_of(test_every_other_orca_word_stays_blocked_for_a_bound_worker)
        + _rows_of(test_a_bound_worker_cannot_address_another_worker_or_a_group)
    ),
)
def test_second_name_rows_of_the_refuse_lists_are_refused(tmp_path, command):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
    )


@pytest.mark.parametrize(
    "command",
    [
        "orca-ide agent launch",
        IDE_PATH + " agent launch",
        "orca-ide terminal send --text hi",
        "orca-ide orchestration worker-start --spec x",
        IDE_SEND + " --to dispatch:x",
    ],
)
def test_second_name_launch_and_address_forms_are_refused(tmp_path, command):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
    )


@pytest.mark.parametrize(
    "command",
    [
        'orca-ide orchestration send --body "orca orchestration send"',
        "orca-ide orchestration send --body 'orca orchestration ask'",
        'orca-ide orchestration ask --question "orca orchestration ask"',
        'orca-ide orchestration send --body "orca orchestration send"'
        ' --subject "orca-ide orchestration send"',
        ORCA_SEND + "; " + IDE_SEND,
        IDE_SEND + "; " + ORCA_SEND,
    ],
)
def test_second_name_forms_refused_before_the_name_was_seen_stay_refused(
    tmp_path, command
):
    _bind_worker(tmp_path)
    _assert_decision(
        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
    )


@pytest.mark.parametrize(
    "command",
    [
        IDE_SEND,
        "orca-ide orchestration ask --from term_1 --question plan-ready",
        ORCA_SEND + ' --body "use orca-ide orchestration send"',
        IDE_SEND + ' --body "use orca-ide orchestration send"',
        'orca orchestration send --body "orca orchestration send"',
        "orca-ide status",
        # not the Orca program
        "orca-idex agent launch",
        "cat notes/orca-ide.md",
    ],
)
def test_second_name_allowed_forms_and_lookalikes_stay_allowed(tmp_path, command):
    _bind_worker(tmp_path)
    assert _allowed(_run(_bash(command), tmp_path))


def test_a_send_whose_quoted_text_holds_the_first_names_send_words(tmp_path):
    """Under ``orca`` the send is allowed; under ``orca-ide`` it is refused.

    Both commands are written out, because the name helper would also rewrite the
    quoted text.
    """
    _bind_worker(tmp_path)
    assert _allowed(
        _run(
            _bash('orca orchestration send --body "orca orchestration send"'), tmp_path
        )
    )
    _assert_decision(
        _run(
            _bash('orca-ide orchestration send --body "orca orchestration send"'),
            tmp_path,
        ),
        tmp_path,
        "LL-ESCAPE",
        "W",
        text=True,
    )
