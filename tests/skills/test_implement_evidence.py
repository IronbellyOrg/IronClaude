"""``/sc:implement`` captures evidence and checks it before the ledger cites it.

STATIC tests read the protocol; the managed-run tests run the commands exactly as the
skill words them, against a throwaway repository and the real ``vcs stage-plan``.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys

import pytest

from tests.evidence.cli_repo import CLI, ROOT, repo_fixture  # noqa: F401  (``repo``)
from tests.skills.test_implement_retry_revert import snapshot

PROTOCOL = ROOT / "src/superclaude/skills/sc-implement-protocol"
MIRROR = ROOT / "plugins/superclaude/skills/sc-implement-protocol"
VCS = ROOT / "src/superclaude/skills/sc-git-protocol/scripts/vcs.py"
SLUG = "TASK-WF-evidence-20261001-063000"
PKG = f".dev/tasks/to-do/{SLUG}"

# A pytest run of 5,000 passing tests, as the task's Q6 test command.
BIG_PYTEST = (
    "print('=' * 10 + ' test session starts ' + '=' * 10)\n"
    "print('collected 5000 items')\n"
    "for n in range(5000): print(f'tests/test_a.py::test_{n} PASSED')\n"
    "print('=' * 10 + ' 5000 passed in 1.00s ' + '=' * 10)\n"
)


def _read(name: str) -> str:
    return (PROTOCOL / name).read_text(encoding="utf-8")


def _worded(start: str, **values: str | list[str]) -> list[str]:
    """The arguments of the one worded command that holds ``start``, filled in."""
    (line,) = [
        line
        for line in re.findall(
            r"```\n(superclaude evidence [^\n]+)\n```", _read("refs/evidence.md")
        )
        if start in line
    ]
    words = []
    for word in line.split()[2:]:
        value = values.get(word.strip("<>.").replace(".md", ""), word)
        words += value if isinstance(value, list) else [value]
    assert not [w for w in words if w.startswith("<")], words
    return words


def _check(repo, *paths: str):
    return repo.run(*_worded("check --files", path=list(paths)))


def _extras(repo, out: str, command: list[str]):
    return repo.run(
        *_worded("-- <command>", k="pytest", out=out, owner=SLUG, command=command)
    )


def _repair(repo, source: str, out: str):
    return repo.run(*_worded("--from", k="command", file=source, out=out, owner=SLUG))


def _proven_new(repo, start: str, path: str) -> bool:
    """Run the Repair rule's git commands as worded; True lets the file move."""
    section = _read("refs/evidence.md")
    commands = (
        'git cat-file -t "$start"',
        'git cat-file -e "$start:<file>"',
        'git ls-tree -r "$start" | grep -F "$(git hash-object -- "<file>")"',
        'git check-ignore -q --no-index -- "<file>"',
    )
    done = []
    for command in commands:
        assert f"`{command}`" in section, command
        done.append(
            subprocess.run(
                ["bash", "-c", command.replace("<file>", path)],
                cwd=repo.path,
                env={**os.environ, "start": start},
                capture_output=True,
                text=True,
            )
        )
    kind, held, same, ignored = done
    return (
        kind.stdout.strip() == "tree"
        and held.returncode != 0
        and not same.stdout
        and ignored.returncode == 1
    )


def _package(repo) -> None:
    repo.write(f"{PKG}/{SLUG}.md", "## Task 1: add a\n")
    repo.write(f"{PKG}/source.md", "source\n")
    repo.write(
        f"{PKG}/progress.md",
        f"# implement ledger — source: ./{SLUG}.md — created: 2026-10-01T06:30:00Z\n"
        f"T1: start sha={'0' * 40}\n",
    )
    repo.commit()
    repo.write("src/a.py", "A = 1\n")


def _stage_plan(repo, *paths: str) -> dict:
    repo.git("add", *paths)
    done = subprocess.run(
        [sys.executable, str(VCS), "stage-plan", "--cwd", str(repo.path)]
        + ["--path", *paths],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(done.stdout)


def test_the_loop_checks_after_q1_and_after_q6():  # STATIC
    skill = _read("SKILL.md")
    loop = skill.split("## Loop (Q0–Q8)", 1)[1].split("### ", 1)[0]
    after_q1 = loop.split("\nQ1 EXEC", 1)[1].split("\nQ2 DIFF", 1)[0]
    after_q6 = loop.split("\nQ6 EXTRAS", 1)[1].split("\nQ7 GATE", 1)[0]
    assert (
        "\nQ1b CHECK" in after_q1 and "superclaude evidence check --files" in after_q1
    )
    assert (
        "\nQ6b CHECK" in after_q6 and "superclaude evidence check --files" in after_q6
    )
    assert "through `superclaude evidence capture`" in after_q6
    assert "proves the file is new, else with the copy command" in after_q1
    assert "`superclaude evidence capture --from`" in after_q1
    assert "repair with `capture --from`" in after_q6
    assert "`unavailable`, never a pass" in after_q6
    assert "Load `refs/evidence.md`" in skill
    assert "`evidence=` or `notes@`" in after_q6
    section = _read("refs/evidence.md")
    assert "**Repair.** Copying is the default" in section
    assert "--from <file>" in section and "silently replaces any file" in section
    assert "`E-EVIDENCE-CAPTURE cited-evidence: ...`" in section
    assert "`unavailable`" in section and "neither is ever read as a pass" in section
    managed = _read("refs/managed-workspace.md")
    assert "Evidence files there are Markdown summaries" in managed
    assert "goes to `.dev/evidence/<slug>/`" in managed
    assert "by the Repair rule in `refs/evidence.md`" in managed
    assert "move each such file" not in managed
    for name in (
        "SKILL.md",
        "refs/evidence.md",
        "refs/managed-workspace.md",
        "refs/ledger.md",
    ):
        assert (MIRROR / name).read_bytes() == (PROTOCOL / name).read_bytes(), name


def test_a_broken_summary_header_is_never_repaired():  # STATIC
    repair = _read("refs/evidence.md").split("**Repair.**", 1)[1].split("Move:", 1)[0]
    assert "an `EVIDENCE-H1` file is never repaired" in repair
    assert "Do not move it with `--from`, copy it, or write another capture" in repair
    skill = _read("SKILL.md")
    for start, end in (("Q1b CHECK", "Q2 DIFF"), ("Q6b CHECK", "Q7 GATE")):
        step = skill.split(f"\n{start}", 1)[1].split(f"\n{end}", 1)[0]
        assert "`EVIDENCE-H1` refusal" in step and "never repaired" in step, start
    commit = _read("refs/commit-step.md")
    assert "An `EVIDENCE-H1` line follows the exception" in commit
    assert "its file is never repaired" in commit
    for name in ("SKILL.md", "refs/evidence.md", "refs/commit-step.md"):
        assert (MIRROR / name).read_bytes() == (PROTOCOL / name).read_bytes(), name


def test_managed_run_cites_the_summary_of_a_big_test_log(repo):  # noqa: F811
    _package(repo)
    assert _check(repo, "src/a.py").exit_code == 0

    summary = f"{PKG}/artifacts/t1-test-1.md"
    done = _extras(repo, summary, [sys.executable, "-c", BIG_PYTEST])
    assert done.exit_code == 0, done.output
    lines = repo.path.joinpath(summary).read_text().splitlines()
    assert "result: pass" in lines and len(lines) <= 1000
    (raw,) = repo.spooled()
    pointer = f"raw: {raw.relative_to(repo.path).as_posix()} sha256="
    assert any(line.startswith(pointer) for line in lines)
    raw_lines = raw.read_text().splitlines()
    assert len(raw_lines) == 5003

    # The cited line is the raw line that its block range names.
    at = next(
        i
        for i, line in enumerate(lines)
        if line.startswith("=") and "5000 passed" in line
    )
    head = next(i for i in range(at, -1, -1) if lines[i].startswith("@@ raw "))
    first = int(re.match(r"@@ raw (\d+)-", lines[head])[1])
    assert lines[at] == raw_lines[first + at - head - 2]

    ledger = repo.path / PKG / "progress.md"
    assert _check(repo, "src/a.py", summary, f"{PKG}/progress.md").exit_code == 0
    with ledger.open("a") as handle:
        handle.write(
            "T1: complete verdict=compliant ac=T1.AC1 "
            f"evidence=T1.AC1@./artifacts/t1-test-1.md:{at + 1} "
            "extras=lint:skip,typecheck:skip,test:pass files=src/a.py\n"
        )

    before = repo.path.joinpath(summary).read_bytes()
    moved = _repair(repo, summary, f"{PKG}/artifacts/t1-test-2.md")
    assert moved.exit_code != 0 and "cited-evidence" in moved.output
    assert repo.path.joinpath(summary).read_bytes() == before
    assert not repo.path.joinpath(f"{PKG}/artifacts/t1-test-2.md").exists()

    planned = _stage_plan(repo, PKG, "src/a.py")
    assert planned["status"] == "ok", planned


def test_a_refused_log_is_moved_out_and_a_cited_one_stays(repo):  # noqa: F811
    _package(repo)
    start = repo.git("rev-parse", "HEAD^{tree}")
    log, kept = f"{PKG}/artifacts/t1-run.log", f"{PKG}/artifacts/t1-old.log"
    for path in (log, kept):
        repo.write(path, "a line of output\n" * 5000)
    repo.write(f"{PKG}/artifacts/retries/T1/notes.md", "see ./artifacts/t1-old.log:3\n")

    refused = _check(repo, "src/a.py", log, kept)
    assert refused.exit_code == 1
    assert f"EVIDENCE-E1: {log} " in refused.output

    assert _proven_new(repo, start, log)
    summary = f"{PKG}/artifacts/t1-run-1.md"
    assert _repair(repo, log, summary).exit_code == 0
    assert not repo.path.joinpath(log).exists()
    assert _check(repo, "src/a.py", summary).exit_code == 0
    gone = _check(repo, log)
    assert gone.exit_code == 2 and "no such file" in gone.output

    stays = _repair(repo, kept, f"{PKG}/artifacts/t1-old-1.md")
    assert stays.exit_code != 0 and "cited-evidence" in stays.output
    assert repo.path.joinpath(kept).read_text() == "a line of output\n" * 5000


def _retry(repo, start: str, env: dict | None = None, **values: str) -> None:
    """Run one command of refs/retry.md in a shell, as worded, with its slots filled."""
    (line,) = [
        line.strip()
        for line in _read("refs/retry.md").splitlines()
        if line.strip().startswith("superclaude evidence ") and start in line
    ]
    for name, value in values.items():
        line = line.replace(name, value)
    assert not re.search(r"<(?!')[a-zA-Z ]+>", line), line
    shell = 'superclaude() { "$PY" -c "$CODE" "$@"; }; ' + line
    done = subprocess.run(
        ["bash", "-c", shell],
        cwd=repo.path,
        env={**os.environ, "PY": CLI[0], "CODE": CLI[2], **(env or {})},
        capture_output=True,
        text=True,
    )
    assert done.returncode == 0, (line, done.stdout, done.stderr)


def test_retry_step_2_cites_the_summary_of_a_big_diff(repo):  # noqa: F811
    _package(repo)
    start = snapshot(repo.path)
    repo.write("src/a.py", "".join(f"A{n} = {n}\n" for n in range(20000)))
    checkpoint = snapshot(repo.path)
    retries = f"{PKG}/artifacts/retries"
    slots = {"<retries>": retries, "<id>": "1", "<k>": "2", "<owner>": SLUG}
    env = {"top": str(repo.path), "start": start}
    extras, attempt = (f"{retries}/T1/{n}-2.md" for n in ("extras", "attempt"))

    _retry(
        repo,
        "extras-<k>.md",
        **slots,
        **{"<kind>": "command", "<command>": "bash -c 'echo one'"},
    )
    rebuilt = []
    for _ in range(2):  # a resume rebuilds the file from the same trees
        _retry(
            repo,
            "attempt-<k>.md",
            env,
            **slots,
            **{"<checkpoint tree>": checkpoint, "<paths>": "':(literal)src/a.py'"},
        )
        rebuilt.append(repo.path.joinpath(attempt).read_bytes())
    assert rebuilt[0] == rebuilt[1]
    assert sum(p.name.startswith("attempt-2-") for p in repo.spooled()) == 1
    _retry(repo, "check --files", **{"<path>...": f"{extras} {attempt}"})

    lines = repo.path.joinpath(attempt).read_text().splitlines()
    assert len(lines) <= 1000 and "truncated=yes" in "\n".join(lines)
    assert any("1 file changed" in line for line in lines)
    at = next(i for i, line in enumerate(lines) if line.startswith("@@ -"))
    raw = next(x for x in lines if x.startswith("raw: ")).split()[1]
    # The spool copy holds the whole diff, readable by the adviser.
    assert "+A19999 = 19999" in repo.path.joinpath(raw).read_text().splitlines()

    brief = f"{retries}/T1_brief-3.md"
    repo.write(brief, f"Steps:\n1. split the hunk (attempt-2.md:{at + 1})\n")
    before = repo.path.joinpath(attempt).read_bytes()
    moved = _repair(repo, attempt, f"{retries}/T1/attempt-2-moved.md")
    assert moved.exit_code != 0 and "cited-evidence" in moved.output
    assert repo.path.joinpath(attempt).read_bytes() == before

    planned = _stage_plan(repo, PKG, "src/a.py")
    assert planned["status"] == "ok", planned


def test_retry_wording_names_the_summaries_and_keeps_the_old_names():  # STATIC
    text = _read("refs/retry.md")
    for name in ("`extras-<k>.md`", "`attempt-<k>.md`", "`attempt-<k>.md:<line>`"):
        assert name in text, name
    assert (
        "may hold `extras-<k>.log` and `attempt-<k>.diff`; they stay readable" in text
    )
    assert "except `.dev/evidence/`" in text
    assert "A citation into `.dev/evidence/` always fails" in text
    assert "before any adviser runs" in text
    assert "before any re-review `complete` line" in text
    assert "256 KiB" not in text
    mirror = (MIRROR / "refs/retry.md").read_bytes()
    assert mirror == (PROTOCOL / "refs/retry.md").read_bytes()


OLD = "".join(f"line {n}\n" for n in range(2000))
IGNORED = ".dev/analysis/old.log"
TRACKED = f"{PKG}/artifacts/old.log"
IN_PACKAGE = f"{PKG}/artifacts/tmp/old.log"
NEW = f"{PKG}/artifacts/t1-new.log"


@pytest.mark.parametrize(
    "case",
    [
        "ignored",
        "ignored-appended",
        "ignored-added",
        "ignored-in-package",
        "committed",
        "start-is-commit",
        "renamed",
    ],
)
def test_a_file_the_task_did_not_create_is_copied_and_stays(repo, case):  # noqa: F811
    repo.write(".gitignore", "*.log\ntmp/\n!.dev/tasks/**/*.log\n")
    for old in (IGNORED, IN_PACKAGE, TRACKED):
        repo.write(old, OLD)
    _package(repo)
    start = repo.git("rev-parse", "HEAD^{tree}")
    path, text = IGNORED, OLD
    if case == "ignored-appended":
        text += "more\n"
        repo.write(path, text)
    elif case == "ignored-added":
        repo.git("add", "--force", path)
    elif case == "ignored-in-package":
        path = IN_PACKAGE
    elif case == "committed":
        path = TRACKED
    elif case == "start-is-commit":
        path, start = NEW, repo.git("rev-parse", "HEAD")
        repo.write(path, text)
    elif case == "renamed":
        path = NEW
        (repo.path / TRACKED).rename(repo.path / path)

    assert not _proven_new(repo, start, path)
    assert _check(repo, path).exit_code == 1
    out = f"{PKG}/artifacts/t1-copy-1.md"
    done = repo.run(*_worded("-- cat", k="command", out=out, owner=SLUG, file=path))
    assert done.exit_code == 0, done.output
    assert (repo.path / path).read_bytes() == text.encode()
    assert _check(repo, out).exit_code == 0


def test_only_the_refusal_spelling_of_an_old_path_is_safe(repo):  # noqa: F811
    repo.write(TRACKED, OLD)
    _package(repo)
    start = repo.git("rev-parse", "HEAD^{tree}")
    assert "the plain repo-relative path" in _read("refs/evidence.md")
    refused = _check(repo, f"{PKG}/artifacts//old.log")
    assert f"EVIDENCE-E1: {TRACKED} " in refused.output
    assert not _proven_new(repo, start, TRACKED)
