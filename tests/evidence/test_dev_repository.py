"""The guard and the templates of the separate ``.dev`` repository (issue 1442)."""

from __future__ import annotations

import os
import re
import shlex
import shutil
import subprocess

import pytest
import yaml

from .cli_repo import CLI, POLICY, ROOT, SCRIPTS

TEMPLATES = ROOT / "docs/developer-guide/dev-repository"
BULKY = "tasks/to-do/pkg/artifacts/t1.log"
LINES = "line\n" * 1001


@pytest.mark.parametrize(
    "content", [LINES, "x" * 200_001], ids=["lines-limit", "bytes-limit"]
)
def test_dev_root_refuses_bulky_output_only_with_the_option(repo, content):
    repo.write(BULKY, content)
    repo.write("tasks/to-do/pkg/progress.md", LINES)  # a planning document
    repo.git("add", "-A")
    assert repo.run("check", "--staged").exit_code == 0
    found = repo.run("check", "--staged", "--dev-root")
    assert found.exit_code == 1, found.output
    assert BULKY in found.output and "progress.md" not in found.output


def test_dev_root_judges_files_and_ranges_alike(repo):
    repo.commit("base")
    repo.git("branch", "base")
    repo.write(BULKY, LINES)
    repo.commit("bulky")
    assert repo.run("check", "--dev-root", "--range", "base...HEAD").exit_code == 1
    assert repo.run("check", "--dev-root", "--files", BULKY).exit_code == 1


def test_dev_root_allows_a_package_moved_unchanged(repo):
    repo.write(BULKY, LINES)
    repo.commit("old")
    (repo.path / "tasks/done").mkdir()
    repo.git("mv", "tasks/to-do/pkg", "tasks/done/pkg")
    assert repo.run("check", "--staged", "--dev-root").exit_code == 0


def test_the_workflow_step_alone_provides_the_rules_file(repo):
    """A fresh runner: no installed copy, no project copy, no source checkout."""
    shutil.rmtree(repo.home / ".claude")
    repo.write("notes.md", "n\n")
    repo.git("add", "-A")
    without = repo.run("check", "--staged", "--dev-root")
    assert without.exit_code == 2
    assert "E-EVIDENCE-POLICY-MISSING" in without.stderr

    workflow = yaml.safe_load((TEMPLATES / "evidence-guard.yml").read_text())
    steps = workflow["jobs"]["evidence-guard"]["steps"]
    step = next(s for s in steps if s.get("name") == "Make the rules file available")
    # what the step's checkout of the code repository would hold
    repo.write(
        f"_ironclaude/src/superclaude/{SCRIPTS}/vcs_evidence.py", POLICY.read_bytes()
    )
    subprocess.run(["bash", "-ec", step["run"]], cwd=repo.path, check=True)
    after = repo.run("check", "--staged", "--dev-root")
    assert after.exit_code == 0, after.stderr
    assert "--dev-root" in steps[-1]["run"]


@pytest.mark.parametrize("bulky", [False, True], ids=["clean", "bulky"])
def test_a_new_branch_is_checked_only_for_what_it_adds(repo, tmp_path, bulky):
    repo.write(BULKY, LINES)  # an old file, already on the default branch
    repo.commit("imported")
    repo.git("update-ref", "refs/remotes/origin/main", "HEAD")
    repo.write("tasks/to-do/new/artifacts/t2.log" if bulky else "notes.md", LINES)
    repo.commit("branch work")
    workflow = yaml.safe_load((TEMPLATES / "evidence-guard.yml").read_text())
    script = workflow["jobs"]["evidence-guard"]["steps"][-1]["run"]
    shim = tmp_path / "bin/superclaude"
    shim.parent.mkdir()
    shim.write_text(f'#!/bin/sh\nexec {shlex.join(CLI)} "$@"\n')
    shim.chmod(0o755)
    env = {
        **os.environ,
        "PATH": f"{shim.parent}{os.pathsep}{os.environ['PATH']}",
        "BASE_REF": "",
        "BEFORE": "0" * 40,
        "DEFAULT_BRANCH": "main",
    }
    done = subprocess.run(["bash", "-ec", script], cwd=repo.path, env=env)
    assert done.returncode == (1 if bulky else 0)


def test_the_template_ignore_rules(repo):
    shutil.copy(TEMPLATES / "gitignore", repo.path / ".gitignore")

    def ignored(path: str) -> bool:
        done = subprocess.run(
            ["git", "-C", str(repo.path), "check-ignore", "-q", "--no-index", path]
        )
        assert done.returncode in (0, 1)
        return done.returncode == 0

    for path in (
        ".env",
        "evidence/o/x.log",
        "sweeps/r.md",
        "run-contracts/c.yaml",
        "pr-monitor/run.md",
        "issues/1/secrets/x",
        "issues/1/private/x",
    ):
        assert ignored(path), path
    for path in (
        "tasks/done-archive/2026-W01.zip",
        "tasks/done-archive/INDEX.tsv",
        "tasks/done/pkg/logs/run.log",
        "tasks/done/pkg/artifacts/evidence/x.md",
        "launch-level-observations/evidence/x.json",
    ):
        assert not ignored(path), path


def test_the_template_secret_hook_refuses_a_fake_key_and_allows_a_clean_file(repo):
    config = yaml.safe_load((TEMPLATES / "pre-commit-config.yaml").read_text())
    hooks = {h["id"]: h for r in config["repos"] for h in r["hooks"]}
    # detect-secrets is left out: the code repository's baseline skips .dev/
    assert set(hooks) == {"detect-private-key", "hardcoded-secrets"}
    command = shlex.split(hooks["hardcoded-secrets"]["entry"])

    repo.write("clean.md", "nothing secret\n")
    repo.write("leak.md", "key " + "sk_live_" + "a" * 30 + "\n")
    repo.git("add", "-A")

    def run(name: str) -> int:  # as pre-commit runs a hook: entry, then the file names
        return subprocess.run([*command, name], cwd=repo.path).returncode

    assert run("leak.md") == 1
    assert run("clean.md") == 0


def test_the_workflow_pins_every_outside_code_to_a_commit():
    """It runs next to the private records, so no branch or tag may move under it."""
    workflow = yaml.safe_load((TEMPLATES / "evidence-guard.yml").read_text())
    refs = []
    for step in workflow["jobs"]["evidence-guard"]["steps"]:
        if "uses" in step:
            refs.append(step["uses"].partition("@")[2])
        if step.get("with", {}).get("repository"):
            refs.append(step["with"].get("ref", ""))
    assert len(refs) == 4
    assert all(re.fullmatch(r"[0-9a-f]{40}", ref) for ref in refs), refs
