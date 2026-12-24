"""The ``evidence-guard`` job of ``test.yml``, and its check step run as a clean runner runs it."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from superclaude.cli.branch_roles import roles

from .cli_repo import POLICY, ROOT, SCRIPTS, repo_fixture  # noqa: F401

TEXT = (ROOT / ".github/workflows/test.yml").read_text(encoding="utf-8")
JOB = yaml.safe_load(TEXT)["jobs"]["evidence-guard"]
CHECK = JOB["steps"][-1]


def test_the_job_checks_out_the_whole_history_and_uses_no_secret():
    checkout = JOB["steps"][0]
    assert checkout["uses"].startswith("actions/checkout@")
    assert checkout["with"] == {"fetch-depth": 0, "persist-credentials": False}
    assert JOB["permissions"] == {"contents": "read"}
    assert "secrets." not in yaml.safe_dump(JOB)
    assert "if" not in JOB and "continue-on-error" not in yaml.safe_dump(JOB)


def test_the_job_reports_on_every_pull_request_into_the_development_branch():
    development = roles(ROOT)["development"]
    trigger = yaml.safe_load(TEXT)[True]["pull_request"]  # the key `on` parses as True
    assert set(trigger) == {"branches"}  # a path or type filter would drop some runs
    assert development in trigger["branches"]
    # A job skipped because another job failed counts as passing a required check.
    assert "needs" not in JOB
    path = ROOT / f".github/rulesets/protect-{development}.json"
    rules = json.loads(path.read_text(encoding="utf-8"))["rules"]
    required = next(r for r in rules if r["type"] == "required_status_checks")
    checks = required["parameters"]["required_status_checks"]
    assert [c["context"] for c in checks] == [JOB["name"]]


def test_the_check_runs_on_pull_requests_and_takes_every_name_from_env():
    assert CHECK["if"] == "${{ github.event_name == 'pull_request' }}"
    assert CHECK["env"] == {
        "BASE_REF": "${{ github.base_ref }}",
        "HEAD_REF": "${{ github.head_ref }}",
        "HEAD_REPO": "${{ github.event.pull_request.head.repo.full_name }}",
        "THIS_REPO": "${{ github.repository }}",
    }
    assert "${{" not in CHECK["run"]
    assert (
        CHECK["run"]
        .rstrip()
        .endswith('superclaude evidence check --range "origin/$BASE_REF...HEAD"')
    )


ROLES = (
    "[roles]\n\tdevelopment = integration\n\tstaging = staging\n\trelease = master\n"
)
BULKY = ".dev/tasks/to-do/pkg/artifacts/t1.log"


def _merged(repo, base: str, head: str) -> None:
    """Check out what CI checks out: the merge of ``head`` into ``base``."""
    repo.git("checkout", "-q", "--detach", f"origin/{base}")
    repo.git("merge", "-q", "--no-ff", "-m", "merge", head)


@pytest.fixture
def runner(repo, tmp_path: Path):
    """No installed skill and no project copy: only the checkout's own source."""
    shutil.rmtree(repo.home / ".claude")
    command = tmp_path / "bin/superclaude"
    command.parent.mkdir()
    command.write_text(
        f"#!{sys.executable}\nfrom superclaude.cli.main import main\nmain()\n"
    )
    command.chmod(0o755)
    repo.write(f"src/superclaude/{SCRIPTS}/vcs_evidence.py", POLICY.read_bytes())
    repo.write(".github/branch-roles.conf", ROLES)
    start = repo.commit()
    for name in ("integration", "staging", "master"):
        repo.git("update-ref", f"refs/remotes/origin/{name}", start)

    def run(
        base: str = "integration",
        head: str = "feature/x",
        head_repo: str = "owner/repo",
        path: str | None = None,
    ):
        env = os.environ | {
            "BASE_REF": base,
            "HEAD_REF": head,
            "HEAD_REPO": head_repo,
            "THIS_REPO": "owner/repo",
            "PATH": path or f"{command.parent}{os.pathsep}{os.environ['PATH']}",
        }
        # The shell options GitHub Actions uses for a `run` step.
        return subprocess.run(
            ["/bin/bash", "-e", "-c", CHECK["run"]],
            capture_output=True,
            text=True,
            env=env,
        )

    return repo, run


def test_the_step_passes_a_clean_range_and_refuses_a_bulky_log(runner):
    repo, run = runner
    done = run()
    assert done.returncode == 0, done.stderr
    repo.write(".dev/tasks/to-do/pkg/artifacts/t1.log", "x\n" * 1001)
    repo.commit()
    done = run()
    assert done.returncode == 1, done.stderr
    assert done.stdout.startswith("EVIDENCE-E1: ")


def test_the_step_fails_when_the_check_cannot_run(runner):
    repo, run = runner
    assert run('x"; exit 0; "').returncode == 2  # the base name stays one word
    assert run(path="/nonexistent").returncode == 127
    (repo.path / f"src/superclaude/{SCRIPTS}/vcs_evidence.py").unlink()
    done = run()
    assert done.returncode == 2 and "E-EVIDENCE-POLICY-MISSING" in done.stderr


@pytest.mark.parametrize(
    ("head", "base", "head_repo", "code"),
    [
        ("staging", "master", "owner/repo", 0),  # a release
        ("master", "integration", "owner/repo", 0),  # the merge-back
        ("feature/x", "integration", "owner/repo", 1),
        ("fix/x", "master", "owner/repo", 1),
        ("integration", "integration", "someone/fork", 1),
        ("integration", "master", "", 1),  # the head repository is gone
    ],
)
def test_only_a_protected_branch_of_this_repository_is_skipped(
    runner, head, base, head_repo, code
):
    repo, run = runner
    repo.write(BULKY, "x\n" * 1001)
    _merged(repo, base, repo.commit())
    done = run(base=base, head=head, head_repo=head_repo)
    assert done.returncode == code, done.stdout + done.stderr
    if code:
        assert done.stdout.startswith("EVIDENCE-E1: ")
    else:
        assert done.stdout == (
            f"Evidence guard skipped: the head branch {head} of this repository "
            "is a protected branch in .github/branch-roles.conf.\n"
        )


def test_the_names_come_from_the_target_branch(runner):
    repo, run = runner
    repo.write(".github/branch-roles.conf", ROLES + "\textra = feature/x\n")
    repo.write(BULKY, "x\n" * 1001)
    _merged(repo, "integration", repo.commit())
    assert run().returncode == 1  # the pull request cannot add its own branch
    # a target with no roles file skips nothing
    repo.git("checkout", "-q", "--detach", "origin/integration")
    repo.git("rm", "-q", ".github/branch-roles.conf")
    repo.git("update-ref", "refs/remotes/origin/integration", repo.commit())
    repo.write(BULKY, "x\n" * 1001)
    repo.commit()
    assert run(head="staging").returncode == 1


def test_the_merge_commit_of_a_release_adds_nothing_of_its_own(runner):
    repo, run = runner
    repo.write(BULKY, "x\n" * 1001)  # already on the development branch
    repo.git("update-ref", "refs/remotes/origin/integration", repo.commit())
    _merged(repo, "master", "origin/integration")
    repo.git("update-ref", "refs/remotes/origin/master", "HEAD")
    done = run(head="master")  # the merge-back
    assert done.returncode == 0 and "skipped" in done.stdout
    repo.write("fix", "x\n")  # a branch cut after the release carries that merge
    repo.commit()
    done = run(head="fix/x")
    assert done.returncode == 0, done.stdout + done.stderr
    assert "skipped" not in done.stdout
