"""repo-inventory.sh: target-relative listing, domain classification and batch numbering."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh"
)


def _env() -> dict[str, str]:
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def _git(root: Path) -> None:
    for args in (["init", "-q"], ["add", "-A"]):
        subprocess.run(["git", *args], cwd=root, env=_env(), check=True)


def _write(root: Path, *names: str) -> None:
    for name in names:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x\n")


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["sh", str(SCRIPT), *args],
        cwd=cwd,
        env=_env(),
        capture_output=True,
        text=True,
        check=False,
    )


def _listed(stdout: str) -> list[tuple[int, str]]:
    found = re.findall(r"^  \[batch-(\d+)\] (.+)$", stdout, re.M)
    return [(int(number), path) for number, path in found]


def _domain(stdout: str, name: str) -> list[str]:
    block = re.search(
        rf"^## Domain: {name} \(\d+ files\)\n((?:  \[.*\n)+)", stdout, re.M
    )
    return re.findall(r"\] (.+)$", block.group(1), re.M) if block else []


def test_batches_are_numbered_once_across_domains(tmp_path: Path) -> None:
    _write(tmp_path, *(f"src/m{i}.py" for i in range(40)))
    _write(tmp_path, *(f"docs/d{i}.md" for i in range(40)))
    _write(tmp_path, *(f"conf/c{i}.json" for i in range(40)))
    _git(tmp_path)

    result = _run(tmp_path, ".", "50")

    assert result.returncode == 0, result.stderr
    batches = [number for number, _ in _listed(result.stdout)]
    assert sorted(set(batches)) == [1, 2, 3]
    assert [batches.count(number) for number in (1, 2, 3)] == [50, 50, 20]


def test_target_outside_the_current_repository(tmp_path: Path) -> None:
    here, there = tmp_path / "here", tmp_path / "there"
    _write(here, "own.py")
    _write(there, "a.py", "sub/b.py")
    _git(here)

    result = _run(here, str(there))

    assert result.returncode == 0, result.stderr
    assert {p for _, p in _listed(result.stdout)} == {
        f"{there}/a.py",
        f"{there}/sub/b.py",
    }


def test_target_under_a_dot_folder_in_git(tmp_path: Path) -> None:
    _write(tmp_path, ".work/proj/a.py")
    _git(tmp_path)

    result = _run(tmp_path, ".work/proj")

    assert [p for _, p in _listed(result.stdout)] == [".work/proj/a.py"], result.stdout


def test_target_under_a_dot_folder_outside_git(tmp_path: Path) -> None:
    _write(tmp_path, ".local/proj/a.py", ".local/proj/.secret")

    result = _run(tmp_path, str(tmp_path / ".local/proj"))

    assert [p for _, p in _listed(result.stdout)] == [f"{tmp_path}/.local/proj/a.py"]


def test_test_files_and_top_level_folders_are_classified(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "tests/test_x.py",
        "web/a.spec.tsx",
        "components/x.js",
        "src/latest.py",
    )
    _git(tmp_path)

    out = _run(tmp_path, ".").stdout

    assert sorted(_domain(out, "tests")) == ["tests/test_x.py", "web/a.spec.tsx"], out
    assert _domain(out, "frontend") == ["components/x.js"], out
    assert _domain(out, "backend") == ["src/latest.py"], out


def test_blank_exclude_line_does_not_empty_the_list(tmp_path: Path) -> None:
    _write(tmp_path, "keep.py", "drop.log", ".claude-audit/SCOPE.md")
    (tmp_path / ".claude-audit/SCOPE.md").write_text(
        "EXCLUDE: \\.log$\nEXCLUDE:    \n"
    )

    result = _run(tmp_path, ".")

    assert [p for _, p in _listed(result.stdout)] == ["keep.py"], result.stdout


def test_non_ascii_names_are_printed_unquoted(tmp_path: Path) -> None:
    _write(tmp_path, "caf\u00e9.py")
    _git(tmp_path)

    out = _run(tmp_path, ".").stdout

    assert _domain(out, "backend") == ["caf\u00e9.py"], out


def test_failing_ls_files_is_an_error(tmp_path: Path) -> None:
    _write(tmp_path, "a.py")
    _git(tmp_path)
    (tmp_path / ".git/index").write_text("not an index")

    result = _run(tmp_path, ".")

    assert result.returncode != 0
    assert "git ls-files failed" in result.stderr
