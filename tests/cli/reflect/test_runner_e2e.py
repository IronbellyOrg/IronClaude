"""Mocked end-to-end tests for ``ReflectRunner.run`` (launch->parse->verdict->writeback).

Drives the real runner with ``ClaudeProcess`` patched to the Idiom-B factory (it
writes a chosen fixture contract into the output dir from ``.wait()`` and returns
the rc). Covers the §6 verdict matrix end-to-end plus the G1 max_turns threading
and the G2 resume short-circuit.
"""

from __future__ import annotations

import re
import subprocess
from unittest.mock import patch

import pytest
import yaml

from superclaude.cli.reflect.config import resolve_config
from superclaude.cli.reflect.models import Verdict
from superclaude.cli.reflect.runner import ReflectRunner, _tasklist_digest

from .conftest import _FAKE_HEAD

_PATCH_TARGET = "superclaude.cli.reflect.runner.ClaudeProcess"

# These drive the stubbed single-process launch.
pytestmark = pytest.mark.usefixtures("single_process_route")
_FM_RE = re.compile(r"^---[ \t]*\n(.*?)\n---[ \t]*$", re.MULTILINE | re.DOTALL)


def _read_reflect_post(path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    fm = yaml.safe_load(_FM_RE.search(text).group(1))
    block = fm.get("reflect_post")
    return block if isinstance(block, dict) else None


def _config(tasklist, **overrides):
    params = dict(depth="standard", model="test-model")
    params.update(overrides)
    return resolve_config(str(tasklist), **params)


def test_e2e_pass(
    temp_tasklist, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    config = _config(temp_tasklist)
    factory = make_claude_process_stub("pass.yaml", rc=0)
    with patch(_PATCH_TARGET, side_effect=factory) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0
    mock_cls.assert_called_once()
    # G1: max_turns threaded explicitly (default 250, never the primitive's 100).
    assert mock_cls.call_args.kwargs["max_turns"] == config.max_turns == 250
    assert _read_reflect_post(temp_tasklist)["verdict"] == "pass"


def test_e2e_halted(
    temp_tasklist, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    config = _config(temp_tasklist)
    factory = make_claude_process_stub("halted_regression.yaml", rc=0)
    with patch(_PATCH_TARGET, side_effect=factory) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.HALTED
    assert result.verdict.exit_code == 10
    mock_cls.assert_called_once()
    assert _read_reflect_post(temp_tasklist)["verdict"] == "halted"


def test_e2e_degraded(
    temp_tasklist, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    config = _config(temp_tasklist)
    factory = make_claude_process_stub("degraded_tier1.yaml", rc=0)
    with patch(_PATCH_TARGET, side_effect=factory) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.DEGRADED
    assert result.verdict.exit_code == 11
    mock_cls.assert_called_once()
    assert _read_reflect_post(temp_tasklist)["verdict"] == "degraded"


def test_e2e_blocked_no_contract(
    temp_tasklist, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    config = _config(temp_tasklist)
    factory = make_claude_process_stub(None, rc=0, write_contract=False)
    with patch(_PATCH_TARGET, side_effect=factory) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2
    mock_cls.assert_called_once()


def test_e2e_blocked_timeout(
    temp_tasklist, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    config = _config(temp_tasklist)
    factory = make_claude_process_stub(None, rc=124, write_contract=False)
    with patch(_PATCH_TARGET, side_effect=factory) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2
    assert result.reason == "timeout"
    mock_cls.assert_called_once()


def test_e2e_blocked_child_crash(
    temp_tasklist, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    config = _config(temp_tasklist)
    factory = make_claude_process_stub(None, rc=1, write_contract=False)
    with patch(_PATCH_TARGET, side_effect=factory) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2
    mock_cls.assert_called_once()


_RESUME_TASKLIST = """\
---
id: "TASK-RESUME-0001"
title: "Resume test"
status: "🟠 Doing"
start_commit: "1111111111111111111111111111111111111111"
spec_path: ""
reflect_post:
  verdict: pass
  status: success
  tier_reached: 2
  head: "{head}"
  deviations:
    authorized: 0
    necessary: 0
    drift: 0
    regression: 0
---

# Resume test

Body.
"""


def _record_digest(path) -> None:
    """Give the hand-written prior pass the digest a real write-back stores."""
    line = f'  task_sha256: "{_tasklist_digest(path)}"\n'
    path.write_text(
        path.read_text(encoding="utf-8").replace("  head:", line + "  head:"),
        encoding="utf-8",
    )


def test_e2e_resume_clean_head_skips_launch(
    tmp_path, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    """G2: prior reflect_post pass on the current HEAD -> skip launch, exit 0."""
    path = tmp_path / "TASK-RESUME-0001.md"
    path.write_text(_RESUME_TASKLIST.format(head=_FAKE_HEAD), encoding="utf-8")
    _record_digest(path)
    config = _config(path, resume=True)
    factory = make_claude_process_stub("pass.yaml", rc=0)
    with patch(_PATCH_TARGET, side_effect=factory) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0
    assert result.reason == "resume-clean-head"
    mock_cls.assert_not_called()


def test_e2e_resume_stale_head_launches(
    tmp_path, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    """G2: prior reflect_post head != current HEAD -> normal launch runs."""
    path = tmp_path / "TASK-RESUME-0002.md"
    path.write_text(
        _RESUME_TASKLIST.format(head="0000000000000000000000000000000000000000"),
        encoding="utf-8",
    )
    config = _config(path, resume=True)
    factory = make_claude_process_stub("pass.yaml", rc=0)
    with patch(_PATCH_TARGET, side_effect=factory) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.PASS
    mock_cls.assert_called_once()


def test_e2e_frontmatter_stale_downgrades_pass_to_blocked(
    temp_tasklist, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    """FR-6 fail-closed: a clean PASS contract whose write-back hits a concurrent
    edit (frontmatter-stale) MUST downgrade to BLOCKED / exit 2 -- the
    load-bearing race-safe write-back defense (runner.py downgrade branch). A
    pass audit that could not be durably recorded must NOT leak as a green gate.
    """
    config = _config(temp_tasklist)
    factory = make_claude_process_stub("pass.yaml", rc=0)
    with (
        patch(_PATCH_TARGET, side_effect=factory) as mock_cls,
        patch(
            "superclaude.cli.reflect.runner.write_reflect_post",
            return_value="frontmatter-stale",
        ),
    ):
        result = ReflectRunner(config).run()
    mock_cls.assert_called_once()
    # The contract itself derived PASS, but the unwritable frontmatter forces
    # a fail-closed downgrade so the gate never greens on an unrecorded audit.
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2
    assert result.reason == "frontmatter-stale"
    assert result.write_status == "frontmatter-stale"


def test_e2e_frontmatter_missing_downgrades_pass_to_blocked(
    temp_tasklist, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    """FR-6 fail-closed: a PASS contract whose tasklist has no parseable
    frontmatter block downgrades to BLOCKED / exit 2 (no silent green gate)."""
    config = _config(temp_tasklist)
    factory = make_claude_process_stub("pass.yaml", rc=0)
    with (
        patch(_PATCH_TARGET, side_effect=factory) as mock_cls,
        patch(
            "superclaude.cli.reflect.runner.write_reflect_post",
            return_value="frontmatter-missing",
        ),
    ):
        result = ReflectRunner(config).run()
    mock_cls.assert_called_once()
    assert result.verdict is Verdict.BLOCKED
    assert result.verdict.exit_code == 2
    assert result.reason == "frontmatter-missing"


def _repo(root, *tracked) -> None:
    """Commit ``tracked`` files in a fresh real repository."""

    def git(*args):
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)

    for name, text in tracked:
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")
    git("init", "-q")
    # A user setting that narrows ``diff`` to the current folder.
    git("config", "diff.relative", "true")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "c")


_REPO_TASK = '---\nid: T\nreflect_post: ""\n---\n\nBody.\n'


@pytest.mark.parametrize("change", ["tracked", "untracked", "task-body", "none"])
def test_resume_audits_again_after_any_change(
    tmp_path, patch_runner_env, make_claude_process_stub, change
) -> None:
    """Real repository: only the written-back task file and the output may differ."""
    repo = tmp_path / "repo"
    path = repo / "task" / "TASK.md"
    _repo(repo, ("src.py", "x = 1\n"), ("task/TASK.md", _REPO_TASK))

    def config(**kwargs):
        return resolve_config(
            path, depth="standard", model="m", base_override="HEAD", **kwargs
        )

    with patch(_PATCH_TARGET, side_effect=make_claude_process_stub("pass.yaml", rc=0)):
        assert ReflectRunner(config()).run().verdict is Verdict.PASS
    if change == "tracked":
        (repo / "src.py").write_text("x = 2\n", encoding="utf-8")
    elif change == "untracked":
        (repo / "new.py").write_text("y = 1\n", encoding="utf-8")
    elif change == "task-body":
        path.write_text(path.read_text(encoding="utf-8") + "More.\n", encoding="utf-8")
    again = make_claude_process_stub("pass.yaml", rc=0)
    with patch(_PATCH_TARGET, side_effect=again) as launched:
        result = ReflectRunner(config(resume=True)).run()

    assert (result.reason == "resume-clean-head") is (change == "none")
    assert launched.called is (change != "none")


def test_resume_skips_with_the_output_folder_outside_the_repository(
    tmp_path, patch_runner_env, make_claude_process_stub
) -> None:
    repo = tmp_path / "repo"
    path = repo / "TASK.md"
    _repo(repo, ("TASK.md", _REPO_TASK))

    def config(**kwargs):
        return resolve_config(
            path,
            depth="standard",
            model="m",
            base_override="HEAD",
            output_dir=tmp_path / "out",
            **kwargs,
        )

    with patch(_PATCH_TARGET, side_effect=make_claude_process_stub("pass.yaml", rc=0)):
        assert ReflectRunner(config()).run().verdict is Verdict.PASS
    with patch(_PATCH_TARGET) as launched:
        result = ReflectRunner(config(resume=True)).run()

    assert result.reason == "resume-clean-head"
    launched.assert_not_called()


def test_edit_during_the_audit_is_audited_again(
    temp_tasklist, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    inner = make_claude_process_stub("pass.yaml", rc=0)

    def editing(**kwargs):
        temp_tasklist.write_text(
            temp_tasklist.read_text(encoding="utf-8") + "Edited mid-run.\n",
            encoding="utf-8",
        )
        return inner(**kwargs)

    with patch(_PATCH_TARGET, side_effect=editing):
        assert ReflectRunner(_config(temp_tasklist)).run().verdict is Verdict.PASS
    with patch(_PATCH_TARGET, side_effect=inner) as launched:
        ReflectRunner(_config(temp_tasklist, resume=True)).run()

    launched.assert_called_once()
