"""Pin how /sc:post-release resolves the default branch and checks the tag lineage (issue 826).

The skill must resolve the default branch live from the remote, compare the tag with the remote
ref (never a bare local branch that can be far behind), report an unverified check as unverified,
and name no branch. CI-safe, no network.
"""

import json
import re
from pathlib import Path

import pytest

_SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
_SKILL = _SRC / "skills" / "sc-post-release-protocol" / "SKILL.md"
_COMMAND = _SRC / "commands" / "post-release.md"
_ADDITIVE = _SKILL.parent / "refs" / "additive-diff.md"
_MANIFEST = _SKILL.parent / "templates" / "post-release-manifest.json"

# Patterns that find a leftover of the deleted guide workstreams D and E. Case-sensitive on purpose
# (a case-blind "A.E" pattern matches the word "are"). The en dash and the arrow are written as
# escapes so this file stays ASCII.
_SWEEP_TIER_ONE = [
    re.compile(p)
    for p in (
        r"\bfive[ -]workstreams?\b",
        r"\bA[-\N{EN DASH}\N{RIGHTWARDS ARROW}]E\b",
        r"A/B/C/D/E",
        r"\b[DE]_(?:user|sysop)_e2e_guides\b",
        r"(?:user|sysop)-test-guide",
        r"[Ww]orkstreams? [DE]\b",
        r"\([DE]\)",
        r"\bwhile D\b",
        r"\brelease gate\b",
        r'"[DE]":\{',
    )
]
_SWEEP_TIER_TWO = [
    re.compile(p)
    for p in (
        r"[Tt]est guides?",
        r"[Ss]ysop[- ](?:guides?|surface|facing|only)",
        r"\bA/D\b",
        r"and/or E",
        r"\bupdate guide\b",
    )
]
# These two files use "test guide" and "guide" as plain words, so tier two skips them.
_SWEEP_SKIP_TIER_TWO = {"golden-rule-evidence.md", "fan-out-pattern.md"}


def _lines() -> list[str]:
    return _SKILL.read_text(encoding="utf-8").splitlines()


def _line_starting(prefix: str) -> str:
    (line,) = [ln for ln in _lines() if ln.startswith(prefix)]
    return line


def _paragraph() -> str:
    return _line_starting("**Anchor the scan to the tagged commit.**")


def _guardrails() -> str:
    text = "\n".join(_lines())
    return text[text.index("## Guardrails") :]


@pytest.mark.parametrize(
    "required",
    [
        "git ls-remote --symref origin HEAD",
        "git fetch origin '+refs/heads/<default-branch>:refs/remotes/origin/<default-branch>' --tags",
        "git merge-base --is-ancestor <tag> refs/remotes/origin/<default-branch>",
        "unverified",
        "git fetch origin --prune '+refs/heads/*:refs/remotes/origin/*'",
        "git branch -r --contains <tag>",
    ],
)
def test_paragraph_names_live_resolution_and_remote_check(required):
    assert required in _paragraph()


def test_inventory_fetch_prunes_but_never_with_tags():
    # `git fetch --prune --tags` would delete local tags the remote lacks.
    assert "--prune '+refs/heads/*:refs/remotes/origin/*' --tags" not in _paragraph()


def test_old_local_branch_comparison_is_gone():
    text = _SKILL.read_text(encoding="utf-8")
    assert "git merge-base --is-ancestor <tag> <default-branch>" not in text


def test_paragraph_names_no_branch():
    # The word "mainline" is allowed; a literal branch name is not.
    assert re.search(r"\b(main|master|integration)\b", _paragraph()) is None


def test_output_and_exit_lines_say_resolved_with_source():
    output = _line_starting("**Output:** resolved tag")
    exit_criteria = _line_starting("**Exit criteria:** tag anchored")
    assert "default branch (resolved live, with its source)" in output
    assert "default branch resolved and its source recorded" in exit_criteria


def test_warn_line_still_ends_with_the_tag():
    (line,) = [ln for ln in _lines() if "then continue, anchored to the tag" in ln]
    assert line.rstrip().rstrip(".").endswith("then continue, anchored to the tag")


def test_guardrails_name_the_offline_fallback_and_ask_the_user():
    guardrails = _guardrails()
    assert "offline fallback" in guardrails
    assert "ask the user" in guardrails


def test_post_release_command_has_no_base_flag():
    # A static guard on a file the release work never edits: the command takes no new flag.
    assert "--base" not in _COMMAND.read_text(encoding="utf-8")


def test_tag_resolution_is_exact_and_untagged_route_is_gone():
    # The tag is matched by exact name, locally and on origin; a missing tag stops the run.
    text = _SKILL.read_text(encoding="utf-8")
    for required in (
        "git check-ref-format refs/tags/<version>",
        "git tag --list -- <version>",
        "git ls-remote --tags origin refs/tags/<version>",
        "tag exists only locally",
        "origin could not be reached",
        "No tag `<version>` found locally or on origin",
        "The tag must be local after the fetch.",
    ):
        assert required in text, required
    assert "whose name contains it" not in text
    assert "pre-tag" not in text


def test_baseline_is_the_tag_of_a_prior_manifest():
    # The diff baseline is the highest tag below the version among manifests that name a tag.
    line = _line_starting("- **Detect previous release tag**")
    for required in ("name a `tag`", "version numbers", "ground-up"):
        assert required in line, required
    text = _SKILL.read_text(encoding="utf-8")
    assert "newest first" not in text
    assert "under the repo's version scheme" not in text
    assert "git show <tag>:CHANGELOG.md" in _ADDITIVE.read_text(encoding="utf-8")


def _sweep_files(tier_two: bool) -> list[Path]:
    files = sorted(p for p in _SKILL.parent.rglob("*") if p.is_file()) + [_COMMAND]
    if tier_two:
        files = [p for p in files if p.name not in _SWEEP_SKIP_TIER_TWO]
    return files


def test_guides_d_and_e_are_gone():
    # Workstreams D and E (the hand-run guides) are deleted from the skill and the command.
    templates = _SKILL.parent / "templates"
    assert not (templates / "user-test-guide.md").exists()
    assert not (templates / "sysop-test-guide.md").exists()
    hits = []
    for patterns, tier_two in ((_SWEEP_TIER_ONE, False), (_SWEEP_TIER_TWO, True)):
        for path in _sweep_files(tier_two):
            for number, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(), 1
            ):
                if path == _ADDITIVE and "D_user_e2e_guides" in line:
                    continue  # the one named exception: Step 5 names the old keys on purpose
                hits += [
                    f"{path.name}:{number}: {p.pattern}"
                    for p in patterns
                    if p.search(line)
                ]
    assert not hits, hits


def test_manifest_template_has_only_a_b_c():
    data = json.loads(_MANIFEST.read_text(encoding="utf-8"))
    assert set(data["workstreams"]) == {
        "A_user_docs",
        "B_tech_docs",
        "C_install_deploy",
    }
    for row in data["coverage_checklist"]:
        assert not [key for key in row if "guide" in key], row
