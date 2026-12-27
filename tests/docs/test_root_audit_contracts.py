"""Repository-root files stay usable and current (issue 1788)."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_root_npm_package_names_only_files_that_exist():
    manifest = ROOT / "package.json"
    if not manifest.exists():
        return
    data = json.loads(manifest.read_text(encoding="utf-8"))
    for entry in data.get("files", []):
        assert (ROOT / entry).exists(), entry


def test_no_finished_task_file_or_run_output_at_the_root():
    for name in ("POST-REFLECT-TASK.md", "return-contract.yaml"):
        assert not (ROOT / name).exists(), name


def test_documented_test_folders_exist():
    for name in (
        "README.md",
        "docs/generated/contributor-knowledge-base/contributor-workflow.md",
    ):
        text = (ROOT / name).read_text(encoding="utf-8")
        for path in re.findall(r"uv run pytest (tests/[\w./-]+)", text):
            if path != "tests/test_file.py":  # a placeholder in the guide
                assert (ROOT / path).exists(), f"{name}: {path}"


def test_knowledge_entries_about_removed_code_are_labelled():
    text = (ROOT / "KNOWLEDGE.md").read_text(encoding="utf-8")
    for entry in re.split(r"(?m)^(?=## )", text):
        named = re.findall(r"src/superclaude/cli/(?:roadmap|sprint)/[\w./]*", entry)
        if any(not (ROOT / path).exists() for path in named):
            assert "> **Historical:**" in entry, entry.splitlines()[0]
