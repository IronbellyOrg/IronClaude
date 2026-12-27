"""``scripts/README.md`` indexes the folder, and the scripts removed in issue 1789 stay removed."""

from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts"
REMOVED = (
    "githubhttps.sh",
    "cleanup.sh",
    "ab_test_workflows.py",
    "analyze_workflow_metrics.py",
)


def test_readme_names_every_file_in_scripts():
    readme = (SCRIPTS / "README.md").read_text(encoding="utf-8")
    missing = [
        path.name
        for path in sorted(SCRIPTS.iterdir())
        if path.is_file()
        and path.name != "README.md"
        and f"| `{path.name}` |" not in readme
    ]
    assert missing == []


def test_removed_scripts_stay_removed():
    assert [name for name in REMOVED if (SCRIPTS / name).exists()] == []
