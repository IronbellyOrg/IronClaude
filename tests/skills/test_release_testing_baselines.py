"""Baseline tests of the release-testing skill: rows P1 and A6 (design D5.6).

P1 (plugin copy): `plugins/superclaude/` is already stale against its twins under
`src/superclaude/`, so the test does not demand equality. It compares the live drift
and the four counts of the plugin copy with `docs/testing/release/plugin-drift.md`.

A6 (fork-only targeting): every `gh` call in a shipped script, command or skill names
the repo. The scan reuses the helpers of `tests/pr_submit/test_static_grep.py` and
compares what it finds with `docs/testing/release/a6-baseline.md`.

Every check is a function of a repository root, so the tests below can run the same
check on a temporary copy with one fault injected and assert that it fails.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

import pytest

from tests.pr_submit.test_static_grep import (
    _GH_CMD as _BASE_GH_CMD,
)
from tests.pr_submit.test_static_grep import (
    _command_lines,
)
from tests.pr_submit.test_static_grep import (
    _repo_scoped as _base_repo_scoped,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
PLUGIN_BASELINE = REPO_ROOT / "docs" / "testing" / "release" / "plugin-drift.md"
A6_BASELINE = REPO_ROOT / "docs" / "testing" / "release" / "a6-baseline.md"

# --- P1: plugin drift ---------------------------------------------------------

PLUGIN_PREFIX = "plugins/superclaude/"
_COUNTS_LINE = re.compile(
    r"^commands=(\d+) skills=(\d+) agents=(\d+) hook_scripts=(\d+)$"
)


def plugin_state(root: Path) -> tuple[set[str], str]:
    """Return (drifted plugin paths, the four counts line) of the plugin copy.

    A twin is a plugin file whose path under `plugins/superclaude/` also exists as a
    file under `src/superclaude/`. A twin drifts when its bytes differ. A plugin file
    with no twin is never listed. `__pycache__` is ignored everywhere.
    """
    plug = root / "plugins" / "superclaude"
    src = root / "src" / "superclaude"
    drift: set[str] = set()
    for p in plug.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        rel = p.relative_to(plug)
        twin = src / rel
        if twin.is_file() and p.read_bytes() != twin.read_bytes():
            drift.add(PLUGIN_PREFIX + rel.as_posix())
    commands = [f for f in (plug / "commands").glob("*.md") if "README" not in f.name]
    skills = [
        d for d in (plug / "skills").iterdir() if d.is_dir() and d.name != "__pycache__"
    ]
    agents = list((plug / "agents").glob("*.md"))
    hooks = [
        f for f in (plug / "hooks" / "scripts").iterdir() if f.name != "__pycache__"
    ]
    counts = (
        f"commands={len(commands)} skills={len(skills)} agents={len(agents)} "
        f"hook_scripts={len(hooks)}"
    )
    return drift, counts


def read_plugin_baseline(path: Path) -> tuple[set[str], str]:
    """Parse the baseline: one path per line, plus exactly one counts line."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines()]
    paths = {ln for ln in lines if re.fullmatch(r"plugins/superclaude/\S+", ln)}
    counts = [ln for ln in lines if _COUNTS_LINE.match(ln)]
    assert len(counts) == 1, f"{path} must hold exactly one counts line: {counts}"
    return paths, counts[0]


def plugin_problems(
    root: Path, baseline: tuple[set[str], str] | None = None
) -> list[str]:
    drift, counts = plugin_state(root)
    listed, listed_counts = baseline or read_plugin_baseline(PLUGIN_BASELINE)
    out = [f"newly drifted, not in the baseline: {p}" for p in sorted(drift - listed)]
    out += [
        f"in the baseline but no longer drifts (or the file or its twin is gone): {p}"
        for p in sorted(listed - drift)
    ]
    if counts != listed_counts:
        out.append(f"counts changed: baseline '{listed_counts}', found '{counts}'")
    return out


@pytest.fixture
def plugin_copy(tmp_path: Path) -> Path:
    """A temporary root: a copy of the plugin and a link to the real source twins."""
    shutil.copytree(
        REPO_ROOT / "plugins" / "superclaude", tmp_path / "plugins" / "superclaude"
    )
    (tmp_path / "src").symlink_to(REPO_ROOT / "src")
    return tmp_path


def test_plugin_copy_matches_the_baseline():
    problems = plugin_problems(REPO_ROOT)
    assert not problems, "\n".join(problems)


def test_plugin_baseline_lists_only_existing_twins():
    listed, _ = read_plugin_baseline(PLUGIN_BASELINE)
    assert listed, "the baseline lists no drifted file"
    for entry in listed:
        rel = entry[len(PLUGIN_PREFIX) :]
        assert (REPO_ROOT / entry).is_file(), f"no plugin file: {entry}"
        assert (REPO_ROOT / "src" / "superclaude" / rel).is_file(), f"no twin: {entry}"


def test_plugin_copy_is_clean_before_injection(plugin_copy: Path):
    assert plugin_problems(plugin_copy) == []


def test_plugin_test_fails_on_a_newly_drifted_twin(plugin_copy: Path):
    listed, _ = read_plugin_baseline(PLUGIN_BASELINE)
    plug = plugin_copy / "plugins" / "superclaude"
    victim = next(
        p
        for p in sorted(plug.rglob("*.md"))
        if (REPO_ROOT / "src" / "superclaude" / p.relative_to(plug)).is_file()
        and p.relative_to(plugin_copy).as_posix() not in listed
    )
    victim.write_text(victim.read_text(encoding="utf-8") + "\ndrift\n")
    entry = victim.relative_to(plugin_copy).as_posix()
    assert plugin_problems(plugin_copy) == [
        f"newly drifted, not in the baseline: {entry}"
    ]


def test_plugin_test_fails_on_a_baseline_entry_that_no_longer_drifts(
    plugin_copy: Path,
):
    listed, _ = read_plugin_baseline(PLUGIN_BASELINE)
    entry = sorted(listed)[0]
    shutil.copyfile(
        REPO_ROOT / "src" / "superclaude" / entry[len(PLUGIN_PREFIX) :],
        plugin_copy / entry,
    )
    problems = plugin_problems(plugin_copy)
    assert len(problems) == 1 and problems[0].endswith(entry), problems
    assert "no longer drifts" in problems[0]


@pytest.mark.parametrize(
    "extra",
    [
        "commands/zz-extra.md",
        "skills/zz-extra/SKILL.md",
        "agents/zz-extra.md",
        "hooks/scripts/zz-extra.sh",
    ],
)
def test_plugin_test_fails_on_a_changed_count(plugin_copy: Path, extra: str):
    new = plugin_copy / "plugins" / "superclaude" / extra
    new.parent.mkdir(parents=True, exist_ok=True)
    new.write_text("x\n", encoding="utf-8")  # no twin, so the drift list is unchanged
    problems = plugin_problems(plugin_copy)
    assert len(problems) == 1 and problems[0].startswith("counts changed"), problems


def test_plugin_counts_ignore_readme_and_pycache(plugin_copy: Path):
    plug = plugin_copy / "plugins" / "superclaude"
    (plug / "commands" / "README-zz.md").write_text("x\n", encoding="utf-8")
    (plug / "skills" / "__pycache__").mkdir()
    (plug / "hooks" / "scripts" / "__pycache__").mkdir()
    assert plugin_problems(plugin_copy) == []


# --- A6: fork-only targeting --------------------------------------------------

# The helper regex plus the two `gh` verbs the release-testing scripts use.
_GH_CMD = re.compile(_BASE_GH_CMD.pattern.replace("workflow)", "workflow|issue|label)"))
# `gh api user` (the whole token `user`, not `user/emails` or `.user`) reads the
# caller's own account and has no repository to misroute. Only the options `gh api
# --help` lists are skipped (a value flag takes its value, so `--jq user` is not the
# endpoint); the first token left over must be exactly `user`.
_GH_API_VALUE_FLAG = (
    r"(?:-X|--method|-H|--header|-f|--raw-field|-F|--field|-q|--jq|-t|--template"
    r"|--hostname|--input|--cache|-p|--preview)(?:\s+|=)\S+\s+"
)
_GH_API_BOOL_FLAG = r"(?:-i|--include|--paginate|--silent|--slurp|--verbose|--allow-escape-sequences)\s+"
_GH_API_USER = re.compile(
    rf"\bgh\s+api\s+(?:{_GH_API_VALUE_FLAG}|{_GH_API_BOOL_FLAG})*[\"']?user[\"']?(?=\s|$|[);|])"
)


def _repo_scoped(line: str) -> bool:
    code = re.sub(r"\s+#.*$", "", line)
    return _base_repo_scoped(line) or _GH_API_USER.search(code) is not None


def unscoped_gh_lines(root: Path) -> dict[str, str]:
    """Return {'path:line': text} of every unscoped gh command line under src.

    Scope: every `.sh` and `.md` file under `src/superclaude/`. A `.sh` file is read as
    logical command lines (comments skipped, backslash continuations joined, numbered
    by the first physical line); a `.md` file only inside fenced code blocks. Prose is
    not scanned. A line counts when it matches `_GH_CMD` and is not `_repo_scoped`.
    """
    found: dict[str, str] = {}
    base = root / "src" / "superclaude"
    for path in sorted(base.rglob("*")):
        if path.suffix not in (".sh", ".md") or not path.is_file():
            continue
        for lineno, line in _command_lines(path):
            if _GH_CMD.search(line) and not _repo_scoped(line):
                key = f"{path.relative_to(root).as_posix()}:{lineno}"
                found[key] = line.strip()
    return found


def read_a6_baseline(path: Path) -> set[str]:
    """Parse the baseline: every line that is exactly `src/...:<line number>`."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines()]
    return {ln for ln in lines if re.fullmatch(r"src/\S+:\d+", ln)}


def a6_problems(root: Path) -> list[str]:
    found = unscoped_gh_lines(root)
    listed = read_a6_baseline(A6_BASELINE)
    out = [
        f"new unscoped gh line, not in the baseline: {k}  {found[k]}"
        for k in sorted(set(found) - listed)
    ]
    out += [
        f"in the baseline but not an unscoped gh line any more: {k}"
        for k in sorted(listed - set(found))
    ]
    return out


def _keep_shell_and_markdown(directory: str, names: list[str]) -> list[str]:
    return [
        n
        for n in names
        if not (Path(directory) / n).is_dir() and Path(n).suffix not in (".sh", ".md")
    ]


@pytest.fixture
def src_copy(tmp_path: Path) -> Path:
    """A temporary root holding a copy of the `.sh` and `.md` files of src."""
    shutil.copytree(
        REPO_ROOT / "src" / "superclaude",
        tmp_path / "src" / "superclaude",
        ignore=_keep_shell_and_markdown,
    )
    return tmp_path


def test_every_gh_line_is_repo_scoped_or_in_the_baseline():
    problems = a6_problems(REPO_ROOT)
    assert not problems, "\n".join(problems)


def test_a6_baseline_lists_only_existing_files_and_lines():
    listed = read_a6_baseline(A6_BASELINE)
    assert listed, "the baseline lists no line"
    for entry in listed:
        rel, _, lineno = entry.rpartition(":")
        path = REPO_ROOT / rel
        assert path.is_file(), f"no file: {entry}"
        assert int(lineno) <= len(path.read_text(encoding="utf-8").splitlines()), entry


@pytest.mark.parametrize(
    "line, scoped",
    [
        ('gh issue list --repo "$R" --state open', True),
        ('gh label create x --repo "$R"', True),
        ('gh api "repos/$R/issues"', True),
        ("gh api user", True),
        ("gh api user -q .login </dev/null", True),
        ("gh api --jq .login user", True),
        ("gh api --paginate -X GET user", True),
        ("gh api --jq user orgs/o/members", False),
        ("gh api --jq=user orgs/o/members", False),
        ("gh issue list --state open", False),
        ("gh issue create --title t --body b", False),
        ("gh label list", False),
        ("gh api user/emails", False),
        ("gh api orgs/o/members --jq .user", False),
        ("gh api users/someone", False),
        ("gh pr create --title t  # gh api user", False),
    ],
)
def test_a6_predicate_knows_issue_label_and_the_user_path(line: str, scoped: bool):
    assert _GH_CMD.search(line), line
    assert _repo_scoped(line) is scoped, line


def test_a6_copy_is_clean_before_injection(src_copy: Path):
    assert a6_problems(src_copy) == a6_problems(REPO_ROOT)


def test_a6_fails_on_a_new_unscoped_script_line(src_copy: Path):
    script = src_copy / "src/superclaude/skills/zz-extra/scripts/extra.sh"
    script.parent.mkdir(parents=True)
    script.write_text(
        '#!/usr/bin/env bash\n# gh issue list is only a comment\ngh issue list --repo "$R"\n'
        "gh issue list --state open\n",
        encoding="utf-8",
    )
    new = set(a6_problems(src_copy)) - set(a6_problems(REPO_ROOT))
    assert len(new) == 1, new
    assert next(iter(new)).startswith(
        "new unscoped gh line, not in the baseline: "
        "src/superclaude/skills/zz-extra/scripts/extra.sh:4"
    )


def test_a6_fails_on_a_new_unscoped_fenced_line(src_copy: Path):
    doc = src_copy / "src/superclaude/commands/zz-extra.md"
    doc.write_text(
        "Prose may say gh pr create freely.\n\n```bash\ngh label list\n```\n",
        encoding="utf-8",
    )
    new = set(a6_problems(src_copy)) - set(a6_problems(REPO_ROOT))
    assert len(new) == 1, new
    assert "src/superclaude/commands/zz-extra.md:4" in next(iter(new))


def test_a6_fails_when_a_baseline_line_is_fixed(src_copy: Path):
    entry = sorted(read_a6_baseline(A6_BASELINE))[0]
    rel, _, lineno = entry.rpartition(":")
    path = src_copy / rel
    lines = path.read_text(encoding="utf-8").splitlines()
    lines[int(lineno) - 1] = "true"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    new = set(a6_problems(src_copy)) - set(a6_problems(REPO_ROOT))
    assert any(p.endswith(entry) and "any more" in p for p in new), new
