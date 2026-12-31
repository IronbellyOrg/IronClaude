"""The /sc:implement rule "Stage evidence last, then check it" (issue 1049, item 4).

Enforcement type: the shipped check command is EXECUTABLE (it is read out of the rule
and run with bash in throwaway repositories); the rest of the rule is prose, so the
wording tests only prove the words are there. No network, no model.
"""

import os
import re
import subprocess
from pathlib import Path

import pytest

from tests.skills.test_workflow_archive import (
    ID,
    Pkg,
    _kernel_supports_noreplace,
    aw,
)

_SKILL_DIR = (
    Path(__file__).resolve().parents[2] / "src/superclaude/skills/sc-implement-protocol"
)
_RULE_START = "- **Stage evidence last, then check it**"


def _rule() -> str:
    """The rule's lead bullet and its sub-bullets, as shipped."""
    lines = (_SKILL_DIR / "refs/managed-workspace.md").read_text().splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith(_RULE_START)]
    assert len(starts) == 1
    end = starts[0] + 1
    while end < len(lines) and lines[end].startswith("  - "):
        end += 1
    return "\n".join(lines[starts[0] : end])


def _command(prefix: str) -> str:
    spans = [s for s in re.findall(r"`([^`]+)`", _rule()) if s.startswith(prefix)]
    assert len(spans) == 1, spans
    return spans[0]


@pytest.fixture
def env(tmp_path):
    """No host git settings: no global or system config and no user ignore file."""
    clean = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    home = tmp_path / "home"
    home.mkdir()
    clean.update(
        HOME=str(home),
        XDG_CONFIG_HOME=str(home),
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_CONFIG_NOSYSTEM="1",
        GIT_AUTHOR_NAME="test",
        GIT_AUTHOR_EMAIL="test@example.invalid",
        GIT_COMMITTER_NAME="test",
        GIT_COMMITTER_EMAIL="test@example.invalid",
    )
    return clean


class Repo:
    def __init__(self, root: Path, env: dict):
        self.root, self.env = root, env

    def sh(self, script: str) -> int:
        return subprocess.run(
            ["bash", "-c", script], cwd=self.root, env=self.env, capture_output=True
        ).returncode

    def git(self, *args: str, cwd: Path | None = None):
        subprocess.run(
            ["git", *args],
            cwd=cwd or self.root,
            env=self.env,
            check=True,
            capture_output=True,
        )

    def stage(self):
        self.git("-C", ".dev", "add", "tasks")

    def write(self, path: str, text: str = "line\n"):
        """Write a file named as the rule names it: a path from `.dev`."""
        target = self.root / ".dev" / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def check(self, path: str) -> bool:
        return self.sh(_command("f='<f>';").replace("<f>", path)) == 0


@pytest.fixture(params=["plain", "submodule"])
def layout(request, tmp_path, env):
    repo = Repo(tmp_path / "repo", env)
    repo.root.mkdir()
    repo.git("init", "-q")
    if request.param == "submodule":
        origin = tmp_path / "dev-origin"
        origin.mkdir()
        repo.git("init", "-q", cwd=origin)
        repo.git("commit", "-q", "--allow-empty", "-m", "start", cwd=origin)
        repo.git(
            "-c",
            "protocol.file.allow=always",
            "submodule",
            "add",
            "-q",
            str(origin),
            ".dev",
        )
        assert (repo.root / ".dev/.git").is_file()
    (repo.root / ".dev/tasks/pkg/artifacts").mkdir(parents=True)
    return repo


def test_growing_log_fails_until_closed_and_restaged(layout):
    log = "tasks/pkg/artifacts/run.log"
    # The writer is still running when the log is staged.
    assert (
        layout.sh(f"{{ echo one; git -C .dev add tasks; echo two; }} > .dev/{log}") == 0
    )
    assert not layout.check(log)
    layout.stage()
    assert layout.check(log)


def test_ledger_append_fails_until_restaged(layout):
    ledger = "tasks/pkg/progress.md"
    layout.write(ledger)
    layout.stage()
    assert layout.check(ledger)
    with open(layout.root / ".dev" / ledger, "a") as f:
        f.write("T1: start sha=nogit\n")
    assert not layout.check(ledger)
    layout.stage()
    assert layout.check(ledger)


def test_bad_paths_fail(layout):
    layout.write(".gitignore", "*.raw\n")
    layout.write("tasks/pkg/artifacts/out.raw")
    layout.write("tasks/pkg/artifacts/ok.md")
    layout.stage()
    assert layout.check("tasks/pkg/artifacts/ok.md")

    assert not layout.check("tasks/pkg/artifacts/missing.md")
    assert not layout.check("tasks/pkg/artifacts/out.raw")
    assert not layout.check(".dev/tasks/pkg/artifacts/ok.md")
    nowhere = "tasks/no-such-package/progress.md"
    assert layout.sh(f'git -C .dev rev-parse -q --verify ":./{nowhere}"') != 0
    assert layout.sh(f'git -C .dev hash-object -- "{nowhere}"') != 0
    assert not layout.check(nowhere)


def test_late_and_deleted_files_fail(layout):
    cited = "tasks/pkg/artifacts/cited.md"
    layout.write(cited)
    layout.stage()
    late = "tasks/pkg/artifacts/late.md"
    layout.write(late)
    assert not layout.check(late)
    (layout.root / ".dev" / cited).unlink()
    assert not layout.check(cited)


def test_whole_list_passes_when_closed_and_staged(tmp_path, env):
    repo = Repo(tmp_path / "repo", env)
    repo.root.mkdir()
    repo.git("init", "-q")
    files = [
        "tasks/pkg/progress.md",
        "tasks/pkg/artifacts/t1-tests.md",
        "tasks/pkg/artifacts/retries/T1/prompt-1-1.md",
    ]
    for path in files:
        repo.write(path, f"{path}\n")
    repo.stage()
    assert [repo.check(path) for path in files] == [True, True, True]


@pytest.mark.parametrize(
    "ignored, tracked, expected",
    [(True, False, 0), (True, True, 0), (False, False, 1)],
    ids=["ignored", "ignored-with-tracked-file", "not-ignored"],
)
def test_ignored_task_folder_is_detected(tmp_path, env, ignored, tracked, expected):
    repo = Repo(tmp_path / "repo", env)
    repo.root.mkdir()
    repo.git("init", "-q")
    repo.write("tasks/pkg/progress.md")
    if ignored:
        (repo.root / ".gitignore").write_text(".dev/\n")
    if tracked:
        repo.git("add", "-f", ".dev/tasks/pkg/progress.md")
    assert repo.sh(_command("git -C .dev check-ignore")) == expected


def _staged_package(tmp_path, env, verdict: str):
    """A real-repository package whose every evidence file passes the check."""
    pkg = Pkg(tmp_path / "repo")
    repo = Repo(pkg.root, env)
    (pkg.root / ".git").rmdir()  # the fixture's empty stand-in
    repo.git("init", "-q")
    state = pkg.state()
    ledger = pkg.pkg / "progress.md"
    ledger.write_text(
        ledger.read_text().replace(
            "T2: complete verdict=compliant", f"T2: complete verdict={verdict}"
        )
    )
    pkg.final(state=state)
    repo.stage()
    files = [p for p in pkg.pkg.rglob("*") if p.is_file()]
    assert len(files) >= 5
    for path in files:
        assert repo.check(path.relative_to(pkg.root / ".dev").as_posix()), path
    return pkg


def test_staged_evidence_does_not_clear_a_real_blocker(tmp_path, env):
    pkg = _staged_package(tmp_path, env, "missing")  # non-compliant, no Ruling
    with pytest.raises(aw.ArchiveError) as refused:
        pkg.run()
    assert refused.value.code == "E-ARCHIVE-TASKS"
    assert pkg.pkg.is_dir() and not pkg.done.exists()


def test_control_compliant_package_is_archived(tmp_path, env):
    if not _kernel_supports_noreplace(tmp_path):
        pytest.skip("renameat2 RENAME_NOREPLACE unsupported here")
    pkg = _staged_package(tmp_path, env, "compliant")
    assert pkg.run()["status"] == "archived"
    assert pkg.done.name == ID and pkg.done.is_dir()


_ORDER = (
    "Finish and close every evidence file and join its writers, then stage with the "
    "command in the bullet above, then check."
)
_NO_WAIVER = "A passing check accepts no task and clears no blocker."
_RULE_PHRASES = (
    _ORDER,
    # file list
    "Rebuild the list from disk at each check: the managed ledger; every file under "
    "`.dev/tasks/` that any ledger line cites",
    # citation forms
    "drop a leading `T<i>.AC<k>@` or `notes@` and a trailing `:<line>` or "
    "`:<start>-<end>`, read `./x` and `artifacts/x` as files in the package folder",
    # permission condition
    "Staging and checking apply only where the run may stage `.dev/tasks/` now",
    # recheck, no done report, archive-blocked
    "Stage again and check again.",
    "give no report that the run or package is done or complete",
    "`archive-blocked: evidence not staged`",
    # no staging authority, no waiver
    "such a run stages nothing for this rule",
    _NO_WAIVER,
)
_POINTER = (
    "**Staging `.dev/tasks/` (every run).**",
    'follow "Stage evidence last, then check it" in `refs/managed-workspace.md`',
)


def _assert_wording(rule: str, skill: str):
    assert [p for p in _RULE_PHRASES if p not in rule] == []
    assert [p for p in _POINTER if p not in skill] == []


def test_rule_wording():
    _assert_wording(_rule(), (_SKILL_DIR / "SKILL.md").read_text())


@pytest.mark.parametrize("phrase", [_ORDER, _NO_WAIVER], ids=["order", "no-waiver"])
def test_weakened_wording_is_rejected(phrase):
    skill = (_SKILL_DIR / "SKILL.md").read_text()
    with pytest.raises(AssertionError):
        _assert_wording(_rule().replace(phrase, ""), skill)
