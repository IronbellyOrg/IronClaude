"""Drift guard: primitives that look up another installed primitive must accept BOTH surfaces.

A skill or agent can live at ``~/.claude/...`` (``superclaude install``) or at the project's
``.claude/...`` (``make sync-dev`` in a dev checkout). PR #278 first rewrote ``src/superclaude/...``
paths to a home-only path, which broke dev checkouts. Skills and agents resolve in opposite
orders (personal skill beats project skill; project agent beats user agent), so an agent lookup
must name the project copy first. CI-safe, no network.
"""

import re
from pathlib import Path

_SKILLS = Path(__file__).resolve().parents[2] / "src" / "superclaude" / "skills"
_ADV_HOME = "~/.claude/skills/sc-adversarial-protocol/SKILL.md"
_ADV_PROJECT = re.compile(r"(?<!~/)\.claude/skills/sc-adversarial-protocol/SKILL\.md")
_ADV_SITES = [
    "sc-brainstorm-protocol/SKILL.md",
    "sc-release-split-protocol/SKILL.md",
]


def _lines(rel: str) -> list[str]:
    return (_SKILLS / rel).read_text(encoding="utf-8").splitlines()


def test_adversarial_prerequisite_checks_accept_both_surfaces():
    for rel in _ADV_SITES:
        hits = [ln for ln in _lines(rel) if _ADV_HOME in ln]
        assert hits, f"{rel}: expected the adversarial prerequisite check"
        for ln in hits:
            assert _ADV_PROJECT.search(ln), (
                f"{rel}: home-only check: {ln.strip()[:120]}"
            )


def test_persona_check_accepts_both_surfaces():
    (line,) = [
        ln
        for ln in _lines("sc-brainstorm-protocol/refs/agent-spec-builder.md")
        if ln.startswith("**Persona availability**")
    ]
    assert (
        re.search(r"(?<!~/)\.claude/agents/<persona>\.md", line)
        and "~/.claude/agents/<persona>.md" in line
    )


_HOME_SKILL = re.compile(r"~/\.claude/skills/([a-z0-9-]+)/")
_COORDINATOR_SITES = [
    _SKILLS / "sc-coordinator-protocol" / "SKILL.md",
    _SKILLS.parent / "commands" / "coordinator.md",
]


def _home_only_skill_lines(text: str) -> list[str]:
    """Lines that name an installed skill path without its project `.claude/skills/<name>/` twin."""
    bad = []
    for line in text.splitlines():
        # The Wave 0 loader runs from the installed copy only: a checkout copy is controlled by a contributor.
        if "scripts/load-guide.sh" in line:
            continue
        for name in _HOME_SKILL.findall(line):
            if not re.search(rf"(?<!~/)\.claude/skills/{re.escape(name)}/", line):
                bad.append(line.strip())
    return bad


def test_coordinator_skill_and_command_name_both_surfaces_of_every_skill_path():
    for path in _COORDINATOR_SITES:
        text = path.read_text(encoding="utf-8")
        assert _HOME_SKILL.search(text), (
            f"{path.name}: expected an installed skill path"
        )
        assert _home_only_skill_lines(text) == [], f"{path.name}: home-only skill path"


def test_a_home_only_skill_path_is_caught():
    line = "Read `~/.claude/skills/sc-coordinator-protocol/SKILL.md` first."
    assert _home_only_skill_lines(line) == [line]
    both = (
        line
        + " The project `.claude/skills/sc-coordinator-protocol/SKILL.md` copy serves a dev checkout."
    )
    assert _home_only_skill_lines(both) == []
    loader = "bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh"
    assert _home_only_skill_lines(loader) == []
