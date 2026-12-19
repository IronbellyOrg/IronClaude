"""The base-branch decisions of /sc:post-release (issue 826), at the level of what the skill tells the run.

The skill must read the default branch live from the remote, compare the tag with the remote ref
(never a bare local branch that can be far behind), report an unverified check as unverified,
never use the offline fallback as a pull request base, and name no branch. The git steps behind
those decisions run in scripts/resolve.py and are tested against real repositories in
test_post_release_resolve.py; wording pins of the old one-paragraph check are retired. CI-safe,
no network.
"""

import re
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
_SKILL = _SRC / "skills" / "sc-post-release-protocol" / "SKILL.md"
_COMMAND = _SRC / "commands" / "post-release.md"


def _text() -> str:
    return _SKILL.read_text(encoding="utf-8")


def _line_starting(prefix: str) -> str:
    (line,) = [ln for ln in _text().splitlines() if ln.startswith(prefix)]
    return line


def _guardrails() -> str:
    text = _text()
    return text[text.index("## Guardrails") :]


def test_default_branch_is_read_live_and_the_stale_pointer_is_only_a_fallback():
    text = _text()
    assert "git ls-remote --symref origin HEAD" in text
    assert "git symbolic-ref refs/remotes/origin/HEAD" in text and "stale" in text


def test_tag_is_compared_with_the_remote_ref_never_a_bare_local_branch():
    text = _text()
    assert "refs/remotes/origin/<default-branch>" in text
    assert "never compares against a bare local branch name" in text
    assert "git merge-base --is-ancestor <tag> <default-branch>" not in text


def test_an_unverified_check_is_reported_as_unverified_never_as_passed():
    text = _text()
    assert "never report it as passed" in text
    assert "unverified" in text


def test_skill_text_names_no_literal_branch():
    # The word "mainline" is allowed; a literal branch name is not.
    assert re.search(r"\b(main|master|integration)\b", _text()) is None


def test_output_and_exit_lines_say_resolved_with_source():
    output = _line_starting("**Output:** resolved tag")
    exit_criteria = _line_starting("**Exit criteria:** tag anchored")
    assert "default branch (resolved live, with its source)" in output
    assert "default branch resolved and its source recorded" in exit_criteria


def test_warn_line_still_ends_with_the_tag():
    (line,) = [
        ln for ln in _text().splitlines() if "then continue, anchored to the tag" in ln
    ]
    assert line.rstrip().rstrip(".").endswith("then continue, anchored to the tag")


def test_guardrails_name_the_offline_fallback_and_ask_the_user():
    guardrails = _guardrails()
    assert "offline fallback" in guardrails
    assert "ask the user" in guardrails


def test_post_release_command_has_no_base_flag():
    # A static guard: the command gained flags for the anchor route and the drift route, and none of
    # them is a base-branch flag.
    assert "--base" not in _COMMAND.read_text(encoding="utf-8")
