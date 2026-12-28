"""Pin the load-bearing rule sections of the project CLAUDE.md (issue 769).

Every session in this repo reads CLAUDE.md, so a trim of it (issue 769 stages 1 and 2)
must leave the five ABSOLUTE RULE sections and the worktree section byte-identical.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

import pytest

CLAUDE_MD = Path(__file__).resolve().parents[2] / "CLAUDE.md"
ARCHIVE_MD = (
    Path(__file__).resolve().parents[2]
    / "docs/developer-guide/technical-architecture.md"
)
_OWNER_YES = "the change needs the issue 769 owner's yes before the pin is refreshed"

_SKILL_RULE = "## ABSOLUTE RULE: Custom Command Skill Invocation"
_CLAUDE_DIR_RULE = "## ABSOLUTE RULE: Never Stage or Commit `.claude/` Contents"
_DEV_TASKS_RULE = "## ABSOLUTE RULE: `.dev/tasks/` Is Always Staged"
_PR_RULE = (
    "## ABSOLUTE RULE: PR Target = Fork (`IronbellyOrg/IronClaude`), NEVER Upstream"
)
_HARDCODE_RULE = (
    "## ABSOLUTE RULE: Never Hardcode `src/superclaude/` Paths in Installed Primitives"
)
_WORKTREE = "### Parallel Development with Git Worktrees"

# sha256 of each section: its heading line up to the next `## ` heading.
_SECTION_SHA256 = {
    _SKILL_RULE: "986f9f4bb83cdfdaec4355046cfb06528c51dc846c84bb553078eec655ac3e2e",
    # Issue 1689: two sentences corrected (tracked files, and which hook enforces the ban).
    # Owner's yes to rewording them and refreshing this pin: "1689 - yes", chat, 2026-12-24,
    # relayed by the coordinator.
    _CLAUDE_DIR_RULE: "67a2a2ea35222243b953e567858abec800b231f29501d134f93959c7473750a4",
    # Issue 1442: one paragraph for a `.dev` submodule. The coordinator picked the rule
    # (decide run 20261228T104724Z-1442-task9) under the owner's words "for my approvals
    # coming up, run /sc:decide and decide for yourself", chat, 2026-12-27.
    _DEV_TASKS_RULE: "8a331240e3e7e4b217bdeec307e665002a93c4e62a0660361bf913ac10ee7276",
    _PR_RULE: "981aa71fde78a6a0a364672719bdf060f617a93af1f763b3a9d54e36d472b3a7",
    # Issue 1228: one sentence added to the dual-surface paragraph (name a core doc by its
    # home path, with no `.claude/` copy). Owner's words: "1228 - run sc:decide and decide
    # yourself", chat, 2026-12-26 03:31 UTC; the coordinator decided yes under them.
    _HARDCODE_RULE: "dae93112a6dac65138ee46d29bc8a656c7a92eaf3c56a5b3901a232a384ecc45",
    _WORKTREE: "b88ef1e6ef32b76a6d10b070d7d9ae23f8d20a8d90392da423745681ce3f55ee",
}

# (section, phrase) pairs that give a readable failure before the hash does.
_KEY_PHRASES = [
    (_PR_RULE, "--repo IronbellyOrg/IronClaude"),
    (_PR_RULE, "SuperClaude-Org"),
    (_PR_RULE, "github:ironbellyorg/ironclaude"),
    (_CLAUDE_DIR_RULE, "git add -f"),
    (_DEV_TASKS_RULE, "git add .dev/tasks"),
    (_HARDCODE_RULE, "make sync-dev"),
    (_HARDCODE_RULE, "~/.claude/skills/<name>/SKILL.md"),
    (_WORKTREE, "--agent claude"),
    (_WORKTREE, "every worktree gets an agent"),
]


def _section(heading: str, text: str | None = None) -> str:
    text = CLAUDE_MD.read_text(encoding="utf-8") if text is None else text
    assert text.count(heading) == 1, f"heading missing or repeated: {heading}"
    return text[text.index(heading) :].split("\n## ", 1)[0]


def _sha256(section: str) -> str:
    return hashlib.sha256(section.encode()).hexdigest()


@pytest.mark.parametrize("heading", list(_SECTION_SHA256))
def test_rule_section_is_unchanged(heading: str) -> None:
    assert _sha256(_section(heading)) == _SECTION_SHA256[heading], (
        f"CLAUDE.md section changed: {heading}; {_OWNER_YES}"
    )


@pytest.mark.parametrize(("heading", "phrase"), _KEY_PHRASES)
def test_rule_section_keeps_its_key_phrase(heading: str, phrase: str) -> None:
    assert phrase in _section(heading), (
        f"CLAUDE.md section {heading!r} lost {phrase!r}; {_OWNER_YES}"
    )


def test_pin_detects_a_one_word_edit() -> None:
    text = f"# t\n\n{_WORKTREE}\nevery worktree gets an agent\n\n## next\n"
    edited = text.replace("every", "some")
    assert _sha256(_section(_WORKTREE, text)) != _sha256(_section(_WORKTREE, edited))


# Size ratchet: the ceiling only ever moves down. A trim PR lowers it to the new size;
# raising it needs the issue 769 owner's yes. Issue 769 stages 1 and 2 are done: stage 1
# took the file from 29,163 to 22,046 bytes, stage 2 from 22,046 to 18,563.
_MAX_CLAUDE_MD_BYTES = 18846


def _over_ceiling(size: int) -> bool:
    return size > _MAX_CLAUDE_MD_BYTES


def test_claude_md_does_not_grow() -> None:
    size = len(CLAUDE_MD.read_bytes())
    assert not _over_ceiling(size), (
        f"CLAUDE.md is {size} bytes, over the ceiling of {_MAX_CLAUDE_MD_BYTES}; "
        f"the ceiling only moves down, and raising it needs the issue 769 owner's yes"
    )


def test_size_ratchet_detects_growth() -> None:
    assert not _over_ceiling(_MAX_CLAUDE_MD_BYTES)
    assert _over_ceiling(_MAX_CLAUDE_MD_BYTES + 1)


# Stage 1 archive: the parts moved out of CLAUDE.md live verbatim in the developer guide,
# each inside a four-backtick fence under "## Moved from CLAUDE.md". The hashes are of the
# part text with trailing newlines stripped, as cut from the pre-trim CLAUDE.md.
_REMOVED_PART_SHA256 = {
    "## 📦 Core Architecture": "be4b158c3f1d37acca5bc185fdfc2bb59b9d26500a6e45779f99383b8174df67",
    "## 🧪 Testing with PM Agent": "4d730b5c213a516d01956e9495f30dab6112428d32b9baa963f001d38424dc15",
    "## 💡 Core Development Principles": "1f109854b42ecaa09b22bc0b4f36ee24684e115418d109140fda059bb468cb84",
    "## 🔧 MCP Server Integration": "0b53b0adce6eb7dda03acbcb30a3a6c8bea7b0beab3f5f1a2a969b82560bc483",
    "## 🚀 Development & Installation": "6928187071424e1cc1a8d37e27fe9578ffb15b7332280112e0478b839fbcd03d",
    "## 📊 Package Information": "7b2b649414a5ded867174f32ebcd7d33b2dc89ab9e16982d8a0d05d6dc360f98",
    "### Required Commands": "367b8ead5b89fb8fff80fe241950c1f52a28c16f7ebe779e967598bd482d6530",
}
_ARCHIVE_HEADING = "\n## Moved from CLAUDE.md\n"
_FENCED_PART = re.compile(r"^````markdown\n(.*?)\n````$", re.S | re.M)


def _archived_part_hashes(archive: str) -> list[str]:
    assert archive.count(_ARCHIVE_HEADING) == 1, (
        f"archive section '## Moved from CLAUDE.md' missing or repeated; {_OWNER_YES}"
    )
    # The section is the last one of the file; its fenced parts hold `## ` lines of their own.
    section = archive[archive.index(_ARCHIVE_HEADING) + 1 :]
    return [_sha256(m.rstrip("\n")) for m in _FENCED_PART.findall(section)]


def _missing_parts(archive: str, expected: dict[str, str] | None = None) -> list[str]:
    expected = _REMOVED_PART_SHA256 if expected is None else expected
    held = set(_archived_part_hashes(archive))
    return [h for h, digest in expected.items() if digest not in held]


def test_archive_holds_every_removed_part_verbatim() -> None:
    missing = _missing_parts(ARCHIVE_MD.read_text(encoding="utf-8"))
    assert not missing, (
        f"docs/developer-guide/technical-architecture.md lost or altered {missing}; "
        f"{_OWNER_YES}"
    )


def test_archive_check_detects_an_altered_or_missing_part() -> None:
    archive = ARCHIVE_MD.read_text(encoding="utf-8")
    assert _missing_parts(archive) == [], f"archive already lacks a part; {_OWNER_YES}"
    altered = archive.replace(
        "Package name**: `superclaude`", "Package name**: `superclaudeX`"
    )
    assert altered != archive, f"the byte edit found nothing to alter; {_OWNER_YES}"
    assert _missing_parts(altered) == ["## 📊 Package Information"], (
        f"an altered part was not reported missing; {_OWNER_YES}"
    )
    unfenced = archive.replace("````markdown\n### Required", "````text\n### Required")
    assert len(_missing_parts(unfenced)) == 1, (
        f"a part missing from the archive was not reported; {_OWNER_YES}"
    )


@pytest.mark.parametrize("heading", list(_REMOVED_PART_SHA256))
def test_removed_part_heading_is_gone_from_claude_md(heading: str) -> None:
    lines = CLAUDE_MD.read_text(encoding="utf-8").splitlines()
    assert heading not in lines, (
        f"CLAUDE.md holds {heading!r} again; it lives in the archive now; {_OWNER_YES}"
    )


# Stage 2: four sections stay in CLAUDE.md as short texts; their full original text is held
# verbatim in the same archive section, under "(before stage 2)" subheadings. The hashes are
# of the original section (heading to the next `## ` heading, trailing newlines stripped),
# as cut from the CLAUDE.md of origin/integration before stage 2.
_PROJECT_STRUCTURE = "## 📂 Project Structure"
_DEV_WORKFLOW = "## 🔧 Development Workflow"
_COMPONENT_SYNC = "## 🔄 Component Sync"
_PLUGIN_OVERRIDE = "## Plugin Override — Skill-Creator Workspace Destination"
_CONDENSED_PART_SHA256 = {
    _PROJECT_STRUCTURE: "8cc0a4c5720c4c4cc32cc4cb45402aa45601733e97cfd275c34506e646291031",
    _DEV_WORKFLOW: "84b11166a091abfa10e70b8e2fca2f0dceb1f293222874dac6ff85309010dab2",
    _COMPONENT_SYNC: "5b40bae35707a10e49c921319e01b120afe4d429baa8135f18dbb11be6d9b938",
    _PLUGIN_OVERRIDE: "59928393b89ce77f54ec83faa05f287b3a7c8df34e234930b7435d3b12619589",
}
# Per-section byte ceilings: the new section size rounded up to the next multiple of 50.
_CONDENSED_MAX_BYTES = {
    _PROJECT_STRUCTURE: 300,
    _DEV_WORKFLOW: 600,
    _COMPONENT_SYNC: 300,
    _PLUGIN_OVERRIDE: 650,
}
_CONDENSED_KEY_PHRASES = [
    (_PLUGIN_OVERRIDE, ".dev/eval-workspaces/<skill-name>/"),
    (_PLUGIN_OVERRIDE, ".claude/skills/*-workspace/**"),
    (_COMPONENT_SYNC, "make sync-dev"),
    (_COMPONENT_SYNC, "make verify-sync"),
    (_COMPONENT_SYNC, "src/superclaude/"),
    (_DEV_WORKFLOW, "make install"),
    (_DEV_WORKFLOW, "make test"),
    (_DEV_WORKFLOW, "make lint"),
    (_DEV_WORKFLOW, "make sync-dev"),
    (_DEV_WORKFLOW, "make verify-sync"),
]


def test_archive_holds_every_condensed_part_verbatim() -> None:
    missing = _missing_parts(
        ARCHIVE_MD.read_text(encoding="utf-8"), _CONDENSED_PART_SHA256
    )
    assert not missing, (
        f"docs/developer-guide/technical-architecture.md lost or altered {missing}; "
        f"{_OWNER_YES}"
    )


def test_condensed_archive_check_detects_an_altered_or_unfenced_part() -> None:
    archive = ARCHIVE_MD.read_text(encoding="utf-8")
    assert _missing_parts(archive, _CONDENSED_PART_SHA256) == [], (
        f"archive already lacks a condensed part; {_OWNER_YES}"
    )
    altered = archive.replace(
        "sibling-workspace behavior", "sibling-workspace behaviour"
    )
    assert altered != archive, f"the byte edit found nothing to alter; {_OWNER_YES}"
    assert _missing_parts(altered, _CONDENSED_PART_SHA256) == [_PLUGIN_OVERRIDE], (
        f"an altered part was not reported missing; {_OWNER_YES}"
    )
    fence = f"````markdown\n{_PLUGIN_OVERRIDE}"
    unfenced = archive.replace(fence, f"````text\n{_PLUGIN_OVERRIDE}")
    assert unfenced != archive, f"the fence edit found nothing to change; {_OWNER_YES}"
    assert _missing_parts(unfenced, _CONDENSED_PART_SHA256) == [_PLUGIN_OVERRIDE], (
        f"an unfenced part was not reported missing; {_OWNER_YES}"
    )


@pytest.mark.parametrize("heading", list(_CONDENSED_PART_SHA256))
def test_condensed_section_is_short_and_is_not_the_original(heading: str) -> None:
    section = _section(heading)  # also asserts the heading appears exactly once
    assert _sha256(section.rstrip("\n")) != _CONDENSED_PART_SHA256[heading], (
        f"CLAUDE.md holds the full original of {heading!r} again; {_OWNER_YES}"
    )
    size = len(section.encode())
    assert size <= _CONDENSED_MAX_BYTES[heading], (
        f"CLAUDE.md section {heading!r} is {size} bytes, over its ceiling of "
        f"{_CONDENSED_MAX_BYTES[heading]}; {_OWNER_YES}"
    )


@pytest.mark.parametrize(("heading", "phrase"), _CONDENSED_KEY_PHRASES)
def test_condensed_section_keeps_its_load_bearing_phrase(
    heading: str, phrase: str
) -> None:
    assert phrase in _section(heading), (
        f"CLAUDE.md section {heading!r} lost {phrase!r}; {_OWNER_YES}"
    )
