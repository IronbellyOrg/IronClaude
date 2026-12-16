"""The changelog entry and the user guide section of /sc:post-release (issue 1386, findings B1, N3).

POST_RELEASE_DOCS_ROOT points the cases at another copy of the docs, for example the files of an
earlier release read with `git show` into a temporary folder, to see a case fail.
"""

import os
import re
from pathlib import Path

ROOT = Path(
    os.environ.get("POST_RELEASE_DOCS_ROOT", Path(__file__).resolve().parents[2])
)
DASHES = ("\N{EM DASH}", "\N{EN DASH}")


def _changelog() -> str:
    return (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")


def _entry() -> str:
    # Found by its heading: the entry sits under [Unreleased] until a release cut moves it
    # under its version heading, and the test must pass on both sides of the cut.
    text = _changelog()
    start = text.index("### Changed: /sc:post-release reads its git answers")
    return text[start : text.index("\n### ", start + 1)]


def _guide_section() -> str:
    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
    start = text.index("### `/sc:post-release` - Post-Release Follow-Through")
    return text[start : text.index("\n---\n", start)]


def test_the_tracked_issue_1386_evidence_cites_only_files_that_are_in_its_own_folder():
    # PR 1404 review (Augment): `.dev/issues/` is an untracked work folder, so a ledger that names
    # `.dev/issues/1386/...` points a reader of the pull request at files they cannot reach.
    folder = (
        ROOT / ".dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/issue-1386"
    )
    if (
        not folder.is_dir()
    ):  # the package is archived or moved later; nothing to check then
        return
    for path in folder.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        assert ".dev/issues/1386/" not in text, path.name


def test_release_prep_heading_does_not_touch_the_list_above_it():
    lines = _changelog().splitlines()
    index = lines.index(
        "### New command: /sc:release-prep and the sc-release-prep-protocol skill (issue 1321)"
    )
    assert lines[index - 1] == ""


def test_unreleased_entry_names_the_change_in_plain_english():
    entry = _entry()
    assert "(issue 1386)" in entry
    for phrase in (
        "scripts/resolve.py",
        "`incomplete`",
        "schema_version` 2",
        "never a worker",
        "STOP rules",
        "`.new` pair",
    ):
        assert phrase in entry, phrase
    assert not [d for d in DASHES if d in entry]


def test_user_guide_says_a_person_runs_it_and_it_is_never_a_worker():
    section = _guide_section()
    assert "never-as-worker list" in section
    assert "a person, in their own session" in section
    assert "no `--unattended` mode" in section


def test_user_guide_says_what_it_writes_and_how_a_run_is_resumed():
    section = _guide_section()
    assert (
        "`post-release-report.md`" in section
        and "`post-release-manifest.json`" in section
    )
    assert re.search(r"say `incomplete`", section)
    assert "run the same command again" in section


def _the_one_line_starting(path: str, opening: str) -> str:
    # The list lives on one line; a mention of the command on another line must not rescue it.
    lines = [
        ln
        for ln in (ROOT / path).read_text(encoding="utf-8").splitlines()
        if ln.startswith(opening)
    ]
    assert len(lines) == 1, (path, opening, len(lines))
    return lines[0]


def test_developer_guide_never_as_worker_list_names_post_release():
    line = _the_one_line_starting(
        "docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md",
        "- The never-as-worker list (",
    )
    assert "`/sc:post-release`" in line


def test_orchestrator_page_never_worker_list_names_post_release():
    line = _the_one_line_starting(
        "docs/user-guide/orchestrator-mode.md", "- Some commands are never workers:"
    )
    assert "`/sc:post-release`" in line
