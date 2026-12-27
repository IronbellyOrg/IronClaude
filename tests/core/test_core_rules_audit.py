"""Issue 1784: core rule files name only what exists and ship their own text."""

from __future__ import annotations

import hashlib
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
CORE = SRC / "rules" / "core"


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_anti_sycophancy_is_not_a_copy_of_anti_hallucination():
    assert _sha(CORE / "anti_sycophancy.md") != _sha(
        CORE / "anti_hallucination_task_completion_rules.md"
    )


def test_anti_sycophancy_body_is_about_sycophancy():
    text = (CORE / "anti_sycophancy.md").read_text(encoding="utf-8")
    body = text.split("---", 2)[2]
    assert "sycophancy" in body.lower()


def test_core_rule_names_no_missing_script_or_auto_loading():
    text = (CORE / "ib_agent_core.md").read_text(encoding="utf-8")
    lowered = text.lower()
    for gone in (
        "automated_qa_workflow.sh",
        "parse_checklist.py",
        "pablov_evidence_mining.sh",
        "rollover_context_functions.sh",
        "session_message_counter.sh",
        "load-context2",
        "bash_default_timeout_ms",
        "sessionstart",
        "auto-loading",
        "already loaded",
        "automatically selected",
    ):
        assert gone not in lowered, gone
    assert "Do NOT proceed with assumptions or placeholders" in text


def test_other_rule_files_name_no_missing_command_script_or_hook():
    for rel in (
        "core/DIRECTORY_STRUCTURE.md",
        "core/quality_gates.md",
        "prompts/agent_library.md",
        "contextual/context_embedding.md",
    ):
        text = (SRC / "rules" / rel).read_text(encoding="utf-8")
        for gone in (
            "commands/rf",
            "/rf:",
            "automated_qa_workflow.sh",
            "load-context2",
            "ibtask_prompt",
            "session hooks",
        ):
            assert gone not in text, f"{rel}: {gone}"


def test_never_installed_folders_stay_removed():
    plugin = SRC.parents[1] / "plugins" / "superclaude"
    for base in (SRC, plugin):
        for name in ("modes", "mcp"):
            files = [p for p in (base / name).rglob("*") if p.suffix != ".pyc"]
            assert not [p for p in files if p.is_file()], base / name
