"""CI actions are pinned to commits and every workflow states its token permissions (issue 1788)."""

import os
import re
import subprocess
from pathlib import Path

import pytest
import yaml

WORKFLOWS = sorted(
    (Path(__file__).resolve().parents[2] / ".github" / "workflows").glob("*.yml")
)


@pytest.mark.parametrize("path", WORKFLOWS, ids=lambda p: p.name)
def test_every_external_action_is_pinned_to_a_commit_with_its_tag(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"\s*(?:- )?uses:\s*(\S+)(.*)", line)
        if match is None or match.group(1).startswith("./"):
            continue
        assert re.search(r"@[0-9a-f]{40}$", match.group(1)), line
        assert re.match(r"\s+# v\d", match.group(2)), line


@pytest.mark.parametrize("path", WORKFLOWS, ids=lambda p: p.name)
def test_workflow_grants_read_only_token_by_default(path):
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert doc.get("permissions") == {"contents": "read"}


def _step_script(name):
    path = next(p for p in WORKFLOWS if p.name == "test.yml")
    jobs = yaml.safe_load(path.read_text(encoding="utf-8"))["jobs"]
    return next(s["run"] for s in jobs["lint"]["steps"] if s.get("name") == name)


def _run_with_fake_pytest(tmp_path, step, output, code=0):
    fake = tmp_path / "pytest"
    (tmp_path / "out.txt").write_text(output, encoding="utf-8")
    fake.write_text(f'#!/bin/sh\ncat "{tmp_path}/out.txt"\nexit {code}\n')
    fake.chmod(0o755)
    env = {**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}"}
    return subprocess.run(
        ["bash", "-e", "-c", _step_script(step)], env=env, capture_output=True
    ).returncode


PLUGINS = "registered third-party plugins:\n{}active plugins:\n  x : superclaude\n"


@pytest.mark.parametrize(
    "listed, code, ok",
    [
        ("  anyio-4 at a\n  superclaude-6 at b\n", 0, True),
        ("  anyio-4 at /x/superclaude\n", 0, False),
        ("  superclaude-6 at b\n", 1, False),
    ],
)
def test_plugin_step_needs_the_plugin_in_the_list(tmp_path, listed, code, ok):
    status = _run_with_fake_pytest(
        tmp_path, "Verify pytest plugin loaded", PLUGINS.format(listed), code
    )
    assert (status == 0) is ok


FIXTURES = (
    "confidence_checker",
    "self_check_protocol",
    "reflexion_pattern",
    "token_budget",
    "pm_context",
)


@pytest.mark.parametrize("missing", [None, *FIXTURES])
def test_fixture_step_needs_every_fixture(tmp_path, missing):
    listing = "".join(f"{n} -- x.py:1\n" for n in FIXTURES if n != missing)
    status = _run_with_fake_pytest(tmp_path, "Check available fixtures", listing)
    assert (status == 0) is (missing is None)


def test_summary_step_and_comments_do_not_mislead():
    text = (WORKFLOWS[0].parent / "test.yml").read_text(encoding="utf-8")
    assert "'${{ toJSON(needs) }}'" not in text
    assert "uv.lock-resolved" not in text


def test_fixture_step_fails_when_pytest_fails(tmp_path):
    listing = "".join(f"{n} -- x.py:1\n" for n in FIXTURES)
    status = _run_with_fake_pytest(
        tmp_path, "Check available fixtures", listing, code=1
    )
    assert status != 0
