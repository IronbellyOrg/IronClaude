"""Tests for the pull request description template check of sc:pr-submit (issue #1576)."""

from __future__ import annotations

import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-pr-submit-protocol"
SCRIPT = SKILL_DIR / "scripts" / "check-pr-body.sh"
TEMPLATE = REPO_ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md"
TEMPLATE_TEXT = TEMPLATE.read_text(encoding="utf-8")
HEADINGS = [ln.rstrip() for ln in TEMPLATE_TEXT.splitlines() if ln.startswith("## ")]


def _check(
    body: str | None, tmp_path: Path, template: Path = TEMPLATE
) -> subprocess.CompletedProcess[str]:
    args = ["bash", str(SCRIPT), "--template", str(template)]
    if body is not None:
        path = tmp_path / "body.md"
        path.write_bytes(body.encode("utf-8"))
        args += ["--body-file", str(path)]
    return subprocess.run(args, capture_output=True, text=True, check=False)


def test_plain_body_names_every_heading_in_template_order(tmp_path):
    result = _check("Fixes a bug.\n", tmp_path)
    assert result.returncode == 1
    assert "## Scope in one line" in HEADINGS
    assert result.stdout.splitlines() == [f"missing: {h}" for h in HEADINGS]


def test_template_text_passes_and_one_removed_heading_is_named(tmp_path):
    ok = _check(TEMPLATE_TEXT, tmp_path)
    assert (ok.returncode, ok.stdout) == (0, "pr_body_template: ok\n")
    assert _check(TEMPLATE_TEXT.replace("\n", "  \r\n"), tmp_path).returncode == 0
    gone = "## Changes"
    bad = _check(TEMPLATE_TEXT.replace(gone + "\n", ""), tmp_path)
    assert (bad.returncode, bad.stdout) == (1, f"missing: {gone}\n")


def test_heading_with_pattern_characters_is_matched_as_fixed_text(tmp_path):
    heading = "## Screenshots (if applicable)"
    # Read as a pattern, the parentheses would group and this line would match.
    body = TEMPLATE_TEXT.replace(heading, "## Screenshots if applicable")
    result = _check(body, tmp_path)
    assert (result.returncode, result.stdout) == (1, f"missing: {heading}\n")


def test_no_template_passes_and_bad_arguments_exit_2(tmp_path):
    none = _check("anything\n", tmp_path, template=tmp_path / "absent.md")
    assert (none.returncode, none.stdout) == (0, "pr_body_template: no template\n")
    assert _check(None, tmp_path).returncode == 2
    unreadable = [
        "bash",
        str(SCRIPT),
        "--template",
        str(TEMPLATE),
        "--body-file",
        str(tmp_path / "absent.md"),
    ]
    assert subprocess.run(unreadable, capture_output=True, check=False).returncode == 2
    assert (
        subprocess.run(
            ["bash", str(SCRIPT), "--bogus"], capture_output=True, check=False
        ).returncode
        == 2
    )


def _skill_and_bullet() -> tuple[str, str]:
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    bullets = [
        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 PR body template")
    ]
    assert len(bullets) == 1
    return skill, bullets[0]


def test_wave0_pr_body_template_bullet_is_in_the_skill():
    skill, bullet = _skill_and_bullet()
    assert (
        skill.index("- **Wave 0 (all ordinals):**")
        < skill.index(bullet)
        < skill.index("- **Wave 0 head binding")
    )
    for text in (
        "(every ordinal, create path only, before `gh pr create`):**",
        "`.github/PULL_REQUEST_TEMPLATE.md` of the checkout",
        "with `test -L`",
        "a repository without the template file keeps the supplied body",
        "`jq -Rse 'test(\"\\\\S\")' <that file> >/dev/null && "
        "scripts/check-pr-body.sh --template <template> --body-file <that file>`",
        "a description that lacks a template heading is refused before anything is created",
        "status `terminal_halted`, reason `pr_body_template`",
        "`gh pr create` takes `--body-file <the checked file>` in place of `--body`",
        "The check compares heading lines only, not what is written under them.",
        "`--pr <N>` and `--resume` never read, check or rewrite the description of an existing pull request",
    ):
        assert text in bullet, text
    assert "src/superclaude/" not in bullet
    rows = [
        ln
        for ln in skill.splitlines()
        if ln.startswith("| ") and "reason `pr_body_template`" in ln
    ]
    assert len(rows) == 1


def test_command_row_states_the_description_rule():
    text = (REPO_ROOT / "src/superclaude/commands/pr-submit.md").read_text(
        encoding="utf-8"
    )
    row = next(
        ln for ln in text.splitlines() if ln.startswith("| `--title` / `--body` |")
    )
    for word in (
        ".github/PULL_REQUEST_TEMPLATE.md",
        "`pr_body_template`",
        "`--pr <N>`",
        "untouched",
    ):
        assert word in row


def test_a_linked_template_or_template_folder_is_refused(tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "PULL_REQUEST_TEMPLATE.md").write_text("## Secret\n", encoding="utf-8")
    (tmp_path / "file").mkdir()
    (tmp_path / "file" / "t.md").symlink_to(outside / "PULL_REQUEST_TEMPLATE.md")
    (tmp_path / "dangling.md").symlink_to(tmp_path / "gone.md")
    (tmp_path / "folder").symlink_to(outside)
    for template in ("file/t.md", "dangling.md", "folder/PULL_REQUEST_TEMPLATE.md"):
        result = _check("x\n", tmp_path, template=tmp_path / template)
        assert result.returncode == 2
        assert "symbolic link" in result.stderr
        assert "Secret" not in result.stdout + result.stderr
