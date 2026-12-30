"""Stale or wrong statements fixed by the documentation audit follow-up stay fixed (issue 1791)."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]


def _read(path: str) -> str:
    return (_REPO / path).read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "name",
    [
        "spec-panel-review-loop",
        "surgical-remediation",
        "sc-closeout",
        "sc-issue-command",
        "prd-spec-flag",
        "issue-pipeline-guard-g2-no-to",
    ],
)
def test_design_page_says_it_is_historical(name):
    text = _read(f"docs/designs/{name}.md")
    status = [ln for ln in text.splitlines() if re.match(r"(\*\*)?Status\b", ln)]
    assert len(status) == 1, status
    assert "Historical" in status[0]
    assert status[0] in text.splitlines()[:10]
    assert not re.search(
        r"(?i)nothing (is )?implemented|nothing is built|planning only, no code", text
    )


def test_pm_agent_guide_path_and_activation_claims():
    text = _read("docs/agents/pm-agent-guide.md")
    assert "`src/superclaude/agents/pm-agent.md`" in text
    assert (_REPO / "src/superclaude/agents/pm-agent.md").is_file()
    assert not re.search(
        r"(?i)auto-activat|auto-trigger|scheduled activation|on 1st of month", text
    )
    example = text.split("### Workflow 3")[1]
    assert "ask for approval" in example
    assert not re.search(r"(?m)^ *- (Delete|Merge|Archive|Consolidate) ", example)


def test_bare_review_migration_is_recorded_as_complete():
    assert not (_REPO / "src/superclaude/skills/sc-bare-review/scripts").exists()
    text = _read("docs/dev/migration-skill.md")
    flat = " ".join(re.sub(r"(?m)^> ?", "", text).split())
    assert "migration is complete" in flat
    assert "dispatch path is still in tree" not in flat
    assert ".dev/releases/Current/" not in text


def test_mcp_optional_design_is_english_and_claims_no_missing_folders():
    text = _read("docs/mcp/mcp-optional-design.md")
    assert "docs/patterns/" not in text
    assert "docs/mistakes/" not in text
    assert not re.search(r"[\u3000-\u30ff\u3400-\u9fff\uff00-\uffef]", text)
    assert not re.search(r"(?i)\breads?( them)? at session start", text)


def test_agent_disposition_table_matches_the_agent_folder_and_its_count_line():
    text = _read("docs/developer-guide/agent-dispositions.md")
    rows = re.findall(
        r"^\| ([a-z0-9-]+) \| (keep|refactor|simplify|remove|removed) \|", text, re.M
    )
    for name, disposition in rows:
        if disposition in ("keep", "refactor"):
            assert (_REPO / "src/superclaude/agents" / f"{name}.md").is_file(), name
    count = re.search(
        r"^Count: (\d+) listed.*?: keep (\d+), refactor (\d+), simplify (\d+), removed (\d+); (\d+) remain",
        text,
        re.M,
    )
    listed, keep, refactor, simplify, removed, remain = map(int, count.groups())
    totals = [
        sum(d == kind for _, d in rows)
        for kind in ("keep", "refactor", "simplify", "removed")
    ]
    assert [keep, refactor, simplify, removed] == totals
    assert (listed, remain) == (len(rows), len(rows) - removed)


def test_command_guide_has_a_row_for_every_command_and_a_decide_section():
    text = _read("docs/user-guide/commands.md")
    files = (_REPO / "src/superclaude/commands").glob("*.md")
    missing = [
        f.name for f in files if f.name != "README.md" and f"| `{f.name}` |" not in text
    ]
    assert not missing
    assert "\n### `/sc:decide` " in text


def test_workflow_metrics_file_is_json_lines():
    lines = _read("docs/memory/workflow_metrics.jsonl").splitlines()
    records = [json.loads(line) for line in lines if line.strip()]
    assert records and all(isinstance(r, dict) for r in records)


@pytest.mark.parametrize("name", ["last_session", "next_actions"])
def test_old_session_notes_say_they_are_historical(name):
    head = "\n".join(_read(f"docs/memory/{name}.md").splitlines()[:10])
    assert "Status (read first):** historical, 2025-10-17" in head


def test_links_to_the_old_reflection_design_and_notes_say_historical():
    for path in (
        "docs/reference/README.md",
        "docs/memory/README.md",
        "docs/user-guide/memory-system.md",
    ):
        links = [
            ln
            for ln in _read(path).splitlines()
            if "pm-agent-autonomous-reflection.md" in ln
        ]
        assert links and all("historical design, 2025-10-17" in ln for ln in links), (
            path
        )
    memory = _read("docs/memory/README.md")
    for name in ("last_session", "next_actions"):
        entry = memory.split(f"#### {name}.md\n\n", 1)[1].splitlines()[0]
        assert entry.startswith("Historical, 2025-10-17"), name


def test_swarm_readme_links_every_page_and_metrics_page_cites_no_missing_file():
    readme = _read("docs/swarm/README.md")
    pages = [
        p.name for p in (_REPO / "docs/swarm").glob("*.md") if p.name != "README.md"
    ]
    assert not [name for name in pages if f"]({name})" not in readme]
    metrics = _read("docs/swarm/post-release-metrics.md")
    for name in (
        "phase-9-tasklist.md",
        "merged-requirements.compressed.md",
        "phase-9-cp2.md",
    ):
        assert name not in metrics
    assert "No review window date or owner is recorded" in metrics


def test_untagged_release_page_does_not_send_readers_to_a_missing_tag():
    text = _read("docs/releases/v6.3.0.md")
    assert "@v6.3.0" not in text
    assert "checkout v6.3.0" not in text
