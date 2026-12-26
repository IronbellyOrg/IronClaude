"""Behavior tests for `superclaude init-lite --context-optimized`.

These pin the safety contract of the context-audit feature: deterministic
`ceil(bytes/4)` token estimates, low/medium/high thresholds, project-local
surface discovery, the dry-run no-write invariant, default report creation with
the generated marker, opt-in scaffold scope, `CLAUDE.md` byte preservation
across every mode, idempotency, help-flag exposure, and the hard invariant that
no target-project `.claude/` asset is ever created or modified.

The suite uses Click's :class:`CliRunner` to exercise the live
`superclaude.cli.main:main` Click object without spawning a subprocess, and
imports the focused helpers directly for unit-level assertions.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.init_lite import (
    GENERATED_MARKER,
    classify_weight,
    discover_surfaces,
    estimate_tokens,
)
from superclaude.cli.main import main

CLAUDE_MD_CONTENT = "# CLAUDE.md\n\nProject instructions that must never be mutated.\n"


@pytest.fixture
def runner() -> CliRunner:
    return CliRunner()


@pytest.fixture(autouse=True)
def _temporary_home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("HOME", str(tmp_path / "home"))


def _make_project(root: Path) -> None:
    """Create one of each discoverable surface plus several non-surfaces."""
    (root / "CLAUDE.md").write_text(CLAUDE_MD_CONTENT, encoding="utf-8")
    (root / ".mcp.json").write_text('{"mcpServers": {}}\n', encoding="utf-8")

    claude = root / ".claude"
    (claude / "commands" / "sc").mkdir(parents=True, exist_ok=True)
    (claude / "skills" / "foo").mkdir(parents=True, exist_ok=True)
    (claude / "agents").mkdir(parents=True, exist_ok=True)

    (claude / "settings.json").write_text('{"hooks": {}}\n', encoding="utf-8")
    (claude / "commands" / "sc" / "foo.md").write_text(
        "# foo command\n", encoding="utf-8"
    )
    (claude / "skills" / "foo" / "SKILL.md").write_text(
        "# foo skill\n", encoding="utf-8"
    )
    (claude / "agents" / "foo.md").write_text("# foo agent\n", encoding="utf-8")

    # Markdown under .claude/commands is a surface even when it is not an sc/*.md
    # command file; non-markdown command files and non-SKILL/agent files are not.
    (claude / "commands" / "README.md").write_text(
        "command markdown surface\n", encoding="utf-8"
    )
    (claude / "commands" / "sc" / "foo.txt").write_text(
        "not markdown\n", encoding="utf-8"
    )
    (claude / "skills" / "foo" / "refs.md").write_text(
        "not a SKILL.md\n", encoding="utf-8"
    )
    (claude / "agents" / "foo.txt").write_text("not markdown\n", encoding="utf-8")
    (root / "README.md").write_text("not a context surface\n", encoding="utf-8")


# --- Unit: token estimate (ceil(bytes/4)) ---------------------------------


@pytest.mark.parametrize(
    "size_bytes, expected",
    [
        (0, 0),
        (1, 1),
        (3, 1),
        (4, 1),
        (5, 2),
        (7, 2),
        (8, 2),
        (4000, 1000),
        (4001, 1001),
    ],
)
def test_estimate_tokens_is_ceil_bytes_over_4(size_bytes: int, expected: int) -> None:
    assert estimate_tokens(size_bytes) == expected


# --- Unit: weight thresholds (low <1000, medium 1000-4000, high >4000) -----


@pytest.mark.parametrize(
    "tokens, expected",
    [
        (0, "low"),
        (999, "low"),
        (1000, "medium"),
        (4000, "medium"),
        (4001, "high"),
        (9999, "high"),
    ],
)
def test_classify_weight_thresholds(tokens: int, expected: str) -> None:
    assert classify_weight(tokens) == expected


# --- Unit: surface discovery (exactly the allowed set) ---------------------


def test_discover_surfaces_returns_only_allowed_surfaces(tmp_path: Path) -> None:
    _make_project(tmp_path)
    discovered = {s.rel_path for s in discover_surfaces(tmp_path)}
    # Command surfaces are markdown (any depth under .claude/commands), so the
    # top-level README.md is included; the non-markdown foo.txt is excluded.
    assert discovered == {
        "CLAUDE.md",
        ".mcp.json",
        ".claude/settings.json",
        ".claude/commands/README.md",
        ".claude/commands/sc/foo.md",
        ".claude/skills/foo/SKILL.md",
        ".claude/agents/foo.md",
    }


def test_discover_surfaces_empty_project_is_empty(tmp_path: Path) -> None:
    assert discover_surfaces(tmp_path) == []


# --- CLI: required flag + help --------------------------------------------


def test_context_optimized_is_required(runner: CliRunner, tmp_path: Path) -> None:
    result = runner.invoke(main, ["init-lite", "--project-root", str(tmp_path)])
    assert result.exit_code == 2  # Click usage error when required flag is absent


def test_help_lists_all_flags(runner: CliRunner) -> None:
    result = runner.invoke(main, ["init-lite", "--help"])
    assert result.exit_code == 0, result.output
    for flag in (
        "--context-optimized",
        "--project-root",
        "--output",
        "--dry-run",
        "--scaffold",
        "--force",
    ):
        assert flag in result.output, flag


# --- CLI: dry-run writes nothing ------------------------------------------


def test_dry_run_writes_nothing(runner: CliRunner, tmp_path: Path) -> None:
    _make_project(tmp_path)
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--dry-run",
        ],
    )
    assert result.exit_code == 0, result.output
    assert GENERATED_MARKER in result.output  # rendered to stdout
    assert not (tmp_path / ".dev").exists()
    assert not (tmp_path / ".dev" / "superclaude").exists()


# --- CLI: default report --------------------------------------------------


def test_default_writes_marked_report_and_no_scaffold(
    runner: CliRunner, tmp_path: Path
) -> None:
    _make_project(tmp_path)
    result = runner.invoke(
        main, ["init-lite", "--context-optimized", "--project-root", str(tmp_path)]
    )
    assert result.exit_code == 0, result.output
    report = tmp_path / ".dev" / "superclaude" / "context-audit.md"
    assert report.is_file()
    assert GENERATED_MARKER in report.read_text(encoding="utf-8")
    assert not (tmp_path / ".dev" / "superclaude" / "project-guidance").exists()


def test_explicit_output_path_is_honored(runner: CliRunner, tmp_path: Path) -> None:
    _make_project(tmp_path)
    out = tmp_path / ".dev" / "superclaude" / "custom.md"
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--output",
            str(out),
        ],
    )
    assert result.exit_code == 0, result.output
    assert out.is_file()
    assert GENERATED_MARKER in out.read_text(encoding="utf-8")


# --- CLI: scaffold opt-in -------------------------------------------------


def test_scaffold_creates_only_two_files(runner: CliRunner, tmp_path: Path) -> None:
    _make_project(tmp_path)
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--scaffold",
        ],
    )
    assert result.exit_code == 0, result.output
    guidance = tmp_path / ".dev" / "superclaude" / "project-guidance"
    assert (guidance / "SKILL.md").is_file()
    assert (guidance / "refs" / "README.md").is_file()
    created = {
        p.relative_to(guidance).as_posix() for p in guidance.rglob("*") if p.is_file()
    }
    assert created == {"SKILL.md", "refs/README.md"}


def test_scaffold_partial_failure_prints_written_file(
    runner: CliRunner, tmp_path: Path
) -> None:
    # The unattended worker contract lists the `Scaffold:` lines as `artifacts`,
    # so a file written before a later scaffold write fails must still get its line.
    _make_project(tmp_path)
    guidance = tmp_path / ".dev" / "superclaude" / "project-guidance"
    guidance.mkdir(parents=True)
    (guidance / "refs").write_text("not a directory", encoding="utf-8")
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--scaffold",
        ],
    )
    assert result.exit_code != 0
    assert isinstance(result.exception, FileExistsError), result.output
    assert (guidance / "SKILL.md").is_file()
    lines = [ln for ln in result.output.splitlines() if ln.startswith("Scaffold: ")]
    assert len(lines) == 1 and lines[0].endswith("project-guidance/SKILL.md"), lines


# --- CLI: CLAUDE.md byte preservation across all modes --------------------


@pytest.mark.parametrize(
    "extra_flags", [["--dry-run"], [], ["--scaffold"], ["--force"]]
)
def test_claude_md_bytes_never_change(
    runner: CliRunner, tmp_path: Path, extra_flags: list[str]
) -> None:
    _make_project(tmp_path)
    claude_md = tmp_path / "CLAUDE.md"
    before = claude_md.read_bytes()
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            *extra_flags,
        ],
    )
    assert result.exit_code == 0, result.output
    assert claude_md.read_bytes() == before


# --- CLI: idempotency -----------------------------------------------------


def test_default_run_is_idempotent(runner: CliRunner, tmp_path: Path) -> None:
    _make_project(tmp_path)
    args = ["init-lite", "--context-optimized", "--project-root", str(tmp_path)]
    first = runner.invoke(main, args)
    second = runner.invoke(main, args)
    assert first.exit_code == 0, first.output
    assert second.exit_code == 0, second.output  # marked report overwrites cleanly


def test_scaffold_rerun_does_not_fail(runner: CliRunner, tmp_path: Path) -> None:
    _make_project(tmp_path)
    args = [
        "init-lite",
        "--context-optimized",
        "--project-root",
        str(tmp_path),
        "--scaffold",
    ]
    assert runner.invoke(main, args).exit_code == 0
    assert runner.invoke(main, args).exit_code == 0


# --- CLI: no target-project .claude/ writes -------------------------------


def test_no_claude_dir_created_when_absent(runner: CliRunner, tmp_path: Path) -> None:
    # Project with only CLAUDE.md; no .claude/ directory at all.
    (tmp_path / "CLAUDE.md").write_text(CLAUDE_MD_CONTENT, encoding="utf-8")
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--scaffold",
        ],
    )
    assert result.exit_code == 0, result.output
    assert not (tmp_path / ".claude").exists()


def test_existing_claude_dir_is_not_written(runner: CliRunner, tmp_path: Path) -> None:
    _make_project(tmp_path)
    claude = tmp_path / ".claude"
    before = {p: p.read_bytes() for p in claude.rglob("*") if p.is_file()}
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--scaffold",
            "--force",
        ],
    )
    assert result.exit_code == 0, result.output
    after = {p: p.read_bytes() for p in claude.rglob("*") if p.is_file()}
    assert after == before  # no .claude/ file created, removed, or modified


def _record(folder: Path) -> dict:
    """Every path under ``folder``: a plain file's bytes, None for anything else.

    ``os.walk`` lists a link to a folder and does not enter it.
    """
    seen = {}
    for base, dirs, files in os.walk(folder):
        for name in dirs + files:
            path = Path(base) / name
            plain = path.is_file() and not path.is_symlink()
            seen[path] = path.read_bytes() if plain else None
    return seen


@pytest.mark.parametrize(
    "case",
    [
        "project-guidance",
        "refs",
        "entry-link",
        "linked-skill",
        "linked-claude",
        "claude-md-link",
    ],
)
def test_scaffold_refuses_a_link_into_the_claude_folder(
    runner: CliRunner, tmp_path: Path, case: str
) -> None:
    _make_project(tmp_path)
    claude = tmp_path / ".claude"
    owned = tmp_path / ".dev" / "superclaude"
    guidance = owned / "project-guidance"
    recorded = claude
    shared = tmp_path / "shared-x"
    args = [
        "init-lite",
        "--context-optimized",
        "--project-root",
        str(tmp_path),
        "--scaffold",
    ]
    if case == "project-guidance":
        owned.mkdir(parents=True)
        guidance.symlink_to(claude / "skills")
    elif case == "refs":
        guidance.mkdir(parents=True)
        (guidance / "refs").symlink_to(claude / "skills")
    elif case == "entry-link":
        guidance.mkdir(parents=True)
        (claude / "skills" / "x").mkdir()
        (guidance / "refs").symlink_to(claude / "skills" / "x")
        (claude / "skills" / "x" / "README.md").symlink_to(tmp_path / "missing.md")
    elif case == "linked-skill":
        owned.mkdir(parents=True)
        guidance.symlink_to("../alias")
        (tmp_path / ".dev" / "alias").symlink_to("../.claude/skills/x")
        shared.mkdir()
        (shared / "SKILL.md").write_bytes(b"my own skill\n")
        (claude / "skills" / "x").symlink_to(shared)
        args.append("--force")
    elif case == "linked-claude":
        recorded = tmp_path / "real-claude"
        claude.rename(recorded)
        claude.symlink_to(recorded)
        guidance.mkdir(parents=True)
        (recorded / "skills" / "x").mkdir()
        (guidance / "refs").symlink_to(recorded / "skills" / "x")
        (recorded / "skills" / "x" / "README.md").symlink_to(tmp_path / "missing.md")
    else:  # claude-md-link: pins the older check, which refuses this one
        guidance.mkdir(parents=True)
        (guidance / "SKILL.md").symlink_to(tmp_path / "CLAUDE.md")
    before = _record(recorded)

    result = runner.invoke(main, args)

    assert result.exit_code == 1, result.output
    assert "Refusing to write" in result.output
    assert "are read-only" in result.output
    assert _record(recorded) == before
    assert not [
        line for line in result.output.splitlines() if line.startswith("Scaffold: ")
    ]
    assert not (owned / "context-audit.md").exists()
    if case in ("project-guidance", "refs", "entry-link", "linked-claude"):
        assert not (guidance / "SKILL.md").exists()
        assert not (guidance / "refs" / "README.md").exists()
    if case == "entry-link":
        assert (claude / "skills" / "x" / "README.md").is_symlink()
    if case == "linked-skill":
        assert [p.name for p in shared.iterdir()] == ["SKILL.md"]
        assert (shared / "SKILL.md").read_bytes() == b"my own skill\n"
    if case == "linked-claude":
        assert (recorded / "skills" / "x" / "README.md").is_symlink()
    if case == "claude-md-link":
        assert not (guidance / "refs" / "README.md").exists()
        assert (tmp_path / "CLAUDE.md").read_text(encoding="utf-8") == CLAUDE_MD_CONTENT
    if case == "project-guidance":
        # the refusal belongs to the scaffold step alone
        plain = runner.invoke(main, args[:-1])
        assert plain.exit_code == 0, plain.output
        assert (owned / "context-audit.md").exists()


@pytest.mark.parametrize("case", ["same-folder", "folder-below", "linked-file"])
def test_scaffold_refuses_a_place_that_a_link_under_claude_leads_to(
    runner: CliRunner, tmp_path: Path, case: str
) -> None:
    """The scaffold folder links straight to a place outside ``.claude/`` that a
    link held inside ``.claude/`` also leads to: never written, also with --force."""
    _make_project(tmp_path)
    claude = tmp_path / ".claude"
    owned = tmp_path / ".dev" / "superclaude"
    shared = tmp_path / "shared-x"
    (shared / "sub").mkdir(parents=True)
    (shared / "SKILL.md").write_bytes(b"my own skill\n")
    (shared / "sub" / "SKILL.md").write_bytes(b"my own skill below\n")
    owned.mkdir(parents=True)
    if case == "linked-file":
        (claude / "note.md").symlink_to(shared / "SKILL.md")
    else:
        (claude / "skills" / "x").symlink_to(shared)
    (owned / "project-guidance").symlink_to(
        shared / "sub" if case == "folder-below" else shared
    )
    before = _record(shared)

    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--scaffold",
            "--force",
        ],
    )

    assert result.exit_code == 1, result.output
    assert "Refusing to write" in result.output
    assert _record(shared) == before
    assert not (owned / "context-audit.md").exists()


def test_scaffold_still_writes_beside_an_unrelated_link_under_claude(
    runner: CliRunner, tmp_path: Path
) -> None:
    _make_project(tmp_path)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (tmp_path / ".claude" / "skills" / "x").symlink_to(elsewhere)

    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--scaffold",
        ],
    )

    assert result.exit_code == 0, result.output
    guidance = tmp_path / ".dev" / "superclaude" / "project-guidance"
    assert (guidance / "SKILL.md").exists()
    assert list(elsewhere.iterdir()) == []


@pytest.mark.skipif(os.geteuid() == 0, reason="root can read every folder")
def test_link_search_refuses_when_a_folder_under_claude_cannot_be_read(
    tmp_path: Path,
) -> None:
    """A folder the search cannot list may hold a link: refuse, never skip it."""
    from superclaude.cli.init_lite import _behind_a_claude_link

    assert _behind_a_claude_link(tmp_path, tmp_path / "x") is False  # no .claude at all
    hidden = tmp_path / ".claude" / "hidden"
    hidden.mkdir(parents=True)
    hidden.chmod(0)
    try:
        assert _behind_a_claude_link(tmp_path, tmp_path / "x") is True
    finally:
        hidden.chmod(0o700)


@pytest.mark.skipif(os.geteuid() == 0, reason="root can read every folder")
def test_link_search_refuses_when_the_claude_folder_itself_cannot_be_reached(
    tmp_path: Path,
) -> None:
    """``.claude`` is a link to a place that cannot be reached: refuse, never skip."""
    from superclaude.cli.init_lite import _behind_a_claude_link

    locked = tmp_path / "locked"
    (locked / "real-claude").mkdir(parents=True)
    project = tmp_path / "project"
    project.mkdir()
    (project / ".claude").symlink_to(locked / "real-claude")
    locked.chmod(0)
    try:
        assert _behind_a_claude_link(project, project / "x") is True
    finally:
        locked.chmod(0o700)


def test_scaffold_refuses_a_loop_of_links(runner: CliRunner, tmp_path: Path) -> None:
    """Two links that point at each other on the way to the scaffold folder."""
    from superclaude.cli.init_lite import _leads_into_claude

    _make_project(tmp_path)
    owned = tmp_path / ".dev" / "superclaude"
    owned.mkdir(parents=True)
    (owned / "project-guidance").symlink_to("loop-a")
    (owned / "loop-a").symlink_to("loop-b")
    (owned / "loop-b").symlink_to("loop-a")

    assert _leads_into_claude(tmp_path, owned / "project-guidance") is True  # hop limit
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--scaffold",
            "--force",
        ],
    )

    assert result.exit_code == 1, result.output
    assert "Refusing to write" in result.output
    assert sorted(p.name for p in owned.iterdir()) == [
        "loop-a",
        "loop-b",
        "project-guidance",
    ]


def test_link_walk_refuses_when_a_link_vanishes_while_it_is_read(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from superclaude.cli import init_lite

    (tmp_path / "real").mkdir()
    (tmp_path / "alias").symlink_to("real")

    def gone(path):
        raise FileNotFoundError(path)

    monkeypatch.setattr(init_lite.os, "readlink", gone)
    assert init_lite._leads_into_claude(tmp_path, tmp_path / "alias" / "x") is True


@pytest.mark.skipif(os.geteuid() == 0, reason="root can read every folder")
def test_link_walk_refuses_when_a_step_cannot_be_examined(tmp_path: Path) -> None:
    from superclaude.cli.init_lite import _leads_into_claude

    locked = tmp_path / "locked"
    (locked / "sub").mkdir(parents=True)
    locked.chmod(0)
    try:
        assert _leads_into_claude(tmp_path, locked / "sub" / "guidance") is True
    finally:
        locked.chmod(0o700)
    # a step that does not exist yet is a plain new folder, not a refusal
    assert _leads_into_claude(tmp_path, tmp_path / "new" / "guidance") is False


# --- CLI: --force scope + protected-path refusal --------------------------


def test_force_refuses_markerless_file_outside_owned_root(
    runner: CliRunner, tmp_path: Path
) -> None:
    _make_project(tmp_path)
    outside = tmp_path / "notes.md"
    outside.write_text("hand-written, no marker\n", encoding="utf-8")
    before = outside.read_bytes()
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--output",
            str(outside),
            "--force",
        ],
    )
    assert result.exit_code != 0  # refused: markerless file outside .dev/superclaude/
    assert outside.read_bytes() == before


@pytest.mark.parametrize(
    "protected_relpath",
    [
        "CLAUDE.md",
        ".mcp.json",
        ".claude/settings.json",
        ".claude/commands/sc/foo.md",
        ".claude/skills/foo/SKILL.md",
        ".claude/agents/foo.md",
    ],
)
def test_force_refuses_to_write_protected_context_inputs(
    runner: CliRunner, tmp_path: Path, protected_relpath: str
) -> None:
    _make_project(tmp_path)
    protected_path = tmp_path / protected_relpath
    before = protected_path.read_bytes()
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(tmp_path),
            "--output",
            str(protected_path),
            "--force",
        ],
    )
    assert result.exit_code != 0  # protected context input refused under --force
    assert protected_path.read_bytes() == before


# --- CLI: --project-root must be an existing directory (Med-A) -------------


def test_project_root_nonexistent_is_rejected(
    runner: CliRunner, tmp_path: Path
) -> None:
    # A typo'd / nonexistent --project-root must fail fast (Click exists=True),
    # never silently produce an empty audit or create dirs under the wrong root.
    missing = tmp_path / "typo-does-not-exist"
    result = runner.invoke(
        main, ["init-lite", "--context-optimized", "--project-root", str(missing)]
    )
    assert result.exit_code == 2  # Click usage error: path does not exist
    assert not missing.exists()  # nothing created under the bad root


def test_project_root_that_is_a_file_is_rejected(
    runner: CliRunner, tmp_path: Path
) -> None:
    a_file = tmp_path / "not-a-dir.txt"
    a_file.write_text("x\n", encoding="utf-8")
    result = runner.invoke(
        main, ["init-lite", "--context-optimized", "--project-root", str(a_file)]
    )
    assert result.exit_code == 2  # file_okay=False rejects a file path


def test_empty_but_existing_project_still_succeeds(
    runner: CliRunner, tmp_path: Path
) -> None:
    # Regression guard against over-rejection: an existing project with zero
    # SuperClaude surfaces must still produce an empty audit, NOT an error.
    result = runner.invoke(
        main, ["init-lite", "--context-optimized", "--project-root", str(tmp_path)]
    )
    assert result.exit_code == 0, result.output
    report = tmp_path / ".dev" / "superclaude" / "context-audit.md"
    assert report.is_file()
    assert "No project-local SuperClaude context surfaces found" in report.read_text(
        encoding="utf-8"
    )


# --- CLI: --output resolution is anchored to --project-root (Med-B) --------


def test_relative_output_resolves_against_project_root_not_cwd(
    runner: CliRunner, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    proj = tmp_path / "proj"
    proj.mkdir()
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)  # cwd != project-root
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(proj),
            "--output",
            "report.md",  # relative
        ],
    )
    assert result.exit_code == 0, result.output
    assert (proj / "report.md").is_file()  # anchored to --project-root
    assert not (elsewhere / "report.md").exists()  # NOT the current working dir


def test_absolute_output_is_unaffected_by_project_root(
    runner: CliRunner, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    proj = tmp_path / "proj"
    proj.mkdir()
    monkeypatch.chdir(tmp_path)
    out = tmp_path / "out" / "abs-report.md"  # absolute, outside proj
    result = runner.invoke(
        main,
        [
            "init-lite",
            "--context-optimized",
            "--project-root",
            str(proj),
            "--output",
            str(out),
        ],
    )
    assert result.exit_code == 0, result.output
    assert out.is_file()  # absolute --output honored exactly
    assert GENERATED_MARKER in out.read_text(encoding="utf-8")


def test_default_output_anchors_to_project_root_regardless_of_cwd(
    runner: CliRunner, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Default-path parity guard: with no --output, the report lands under
    # <project-root>/.dev/superclaude/ even when cwd is elsewhere.
    proj = tmp_path / "proj"
    proj.mkdir()
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    result = runner.invoke(
        main, ["init-lite", "--context-optimized", "--project-root", str(proj)]
    )
    assert result.exit_code == 0, result.output
    assert (proj / ".dev" / "superclaude" / "context-audit.md").is_file()
    assert not (elsewhere / ".dev").exists()
