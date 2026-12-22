"""Installed text names branch roles, not branch names (issue 1392).

Scans the installed-text roots of src/superclaude/ for a typed branch name in backticks,
as ``origin/<name>`` or ``refs/heads/<name>``, or after ``--base`` / ``--base-branch``.
Unquoted prose ("never on master or main") is not matched. ALLOWED holds exact paths.
"""

import re
from pathlib import Path

import pytest

from superclaude.cli.branch_roles import roles

from .test_github_files_and_floors import _FLOORS

_REPO = Path(__file__).resolve().parents[2]
_S = "src/superclaude/"
_ROOTS = [
    _S + d for d in "commands skills agents core hooks templates modes rules".split()
]
_ROOTS += [_S + "output-styles", _S + "cli/issue_pipeline/templates"]
ALLOWED = {
    **dict.fromkeys(_FLOORS, "safety floor: the hooks never read the roles file"),
    _S + "skills/sc-auggie-review-protocol/evals/evals.json": "fixture, old default",
    _S + "commands/validate-tests.md": "names this repository's test branches",
    _S + "skills/sc-validate-tests-protocol/SKILL.md": "same as validate-tests.md",
    _S + "skills/sc-closeout-protocol/PROVENANCE.md": "dated provenance record",
    _S + "skills/sc-release-pipeline-protocol/SKILL.md": "this repository's release",
    _S + "skills/sc-release-testing-protocol/SKILL.md": "this repository's release",
}
_END = r"(?![A-Za-z0-9_/-])(?!\.[A-Za-z0-9_/-])"


def _pattern(names):
    name = (
        "(?:"
        + "|".join(re.escape(n) for n in sorted(names, key=lambda n: (-len(n), n)))
        + ")"
    )
    return re.compile(
        rf"(?<!`)`{name}`(?!`)"
        rf"|(?<![A-Za-z0-9_.-])(?:origin/|refs/heads/){name}{_END}"
        rf"|--base(?:-branch)?(?:[ \t]+|=)(?:origin/)?{name}{_END}"
    )


def _hits(root):
    names = {
        *roles(root, "development", "staging", "release").values(),
        "main",
        "master",
    }
    pattern, found = _pattern(names), []
    for top in _ROOTS:
        for path in sorted(p for p in (Path(root) / top).rglob("*") if p.is_file()):
            rel = path.relative_to(root).as_posix()
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except UnicodeDecodeError:
                continue
            for n, text in enumerate(lines, 1):
                if rel not in ALLOWED and pattern.search(text):
                    found.append(f"{rel}:{n}: {text.strip()}")
    return found


def test_real_tree_has_no_typed_names():
    assert _hits(_REPO) == []


_POSITIVE = (
    "`integration`|`main`|origin/integration...HEAD|origin/master..HEAD|origin/master."
    "|origin/team/trunk.v2|refs/heads/master|refs/remotes/origin/master|--base master"
    "|--base=main|--base-branch staging|--base-branch=origin/staging|--base\tmaster"
    "|--base-branch origin/team/trunk.v2"
).split("|")
_NEGATIVE = (
    "origin/master/topic|origin/master.v2|origin/master-x|origin/master_x|origin/master1"
    "|origin/maintenance|origin/team/trunk.v3|origin/team/trunkXv2"
    "|origin/<development-branch>|myorigin/master|x-origin/master|`master.v2`"
    "|--base master/topic|--base=master.v2|--base <development-branch>"
    "|integration tests; main task; the staging branch"
).split("|")


@pytest.mark.parametrize(
    "text, hit", [(t, True) for t in _POSITIVE] + [(t, False) for t in _NEGATIVE]
)
def test_forms_are_matched_and_look_alikes_are_not(text, hit):
    names = ["integration", "staging", "master", "main", "team/trunk.v2"]
    assert bool(_pattern(names).search(text)) is hit


@pytest.fixture
def fake_root(tmp_path):
    (tmp_path / ".github").mkdir()
    (tmp_path / ".github/branch-roles.conf").write_text(
        "[roles]\n\tdevelopment = integration\n\tstaging = staging\n\trelease = master\n"
    )
    return tmp_path


def _put(root, rel, text):
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(text, encoding="utf-8")


@pytest.mark.parametrize(
    "text", ["a `integration` b", "origin/master..HEAD", "--base=main"]
)
def test_new_file_with_a_typed_name_is_reported_with_path_and_line(fake_root, text):
    _put(fake_root, _S + "commands/new.md", f"first line\n{text}\n")
    assert _hits(fake_root) == [f"{_S}commands/new.md:2: {text}"]


def test_allowlist_is_by_exact_path_and_roots_are_limited(fake_root):
    text = "use `master`\n"
    _put(fake_root, _FLOORS[0], text)  # allowlisted path: not reported
    _put(fake_root, _FLOORS[0] + ".bak", text)  # sibling file: reported
    for rel in ("docs/x.md", "README.md", "KNOWLEDGE.md", "CLAUDE.md"):
        _put(fake_root, rel, text)  # outside the scan roots: not scanned
    assert [h.split(":")[0] for h in _hits(fake_root)] == [_FLOORS[0] + ".bak"]
