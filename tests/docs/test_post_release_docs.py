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


# --- release prep runs the docs update (issue 1374) --------------------------------------------


def _guide(heading: str) -> str:
    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
    start = text.index(heading)
    return text[start : text.index("\n---\n", start)]


def test_user_guide_post_release_section_names_the_new_inputs_and_the_repair_role():
    section = _guide("### `/sc:post-release` - Post-Release Follow-Through")
    for flag in (
        "`--anchor",
        "`--since",
        "`--protect",
        "`drift`",
        "`--manifest",
        "`--head",
    ):
        assert flag in section, flag
    assert "release prep runs this command itself" in section
    assert "only as the repair after a tag" in section
    assert "It needs an existing release tag." not in section
    assert "needs an existing release tag unless `--anchor` is given" in section


def test_user_guide_release_prep_section_says_prep_runs_the_docs_update_in_two_commits():
    section = " ".join(_guide("### `/sc:release-prep` - Prepare a Release").split())
    assert "runs the docs update" in section and "two commits" in section
    assert "`docs(release): sync the docs of X.Y.Z`" in section
    for code in ("`E-SYNC`", "`E-PROTECT`", "`E-DOCS-COMMIT`"):
        assert code in section, code
    assert "`state` field" in section and "`synced`" in section


def test_user_guide_release_section_says_a_finished_run_ends_next_none():
    section = _guide("### `/sc:release` - Release a Tested Candidate")
    assert "a finished run ends with `next: none`" in section
    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
    assert "next: /sc:post-release" not in text


def test_no_page_sends_a_person_to_post_release_as_the_normal_next_step():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "followed by `/sc:post-release`" not in readme
    index = (ROOT / "docs/developer-guide/documentation-index.md").read_text(
        encoding="utf-8"
    )
    assert "and post-release follow-through" not in index
    for path in (
        "docs/developer-guide/documentation-index.md",
        "docs/developer-guide/README.md",
    ):
        text = (ROOT / path).read_text(encoding="utf-8")
        assert (
            "`/sc:release-prep`, `/sc:release-testing`, `/sc:release` and `/sc:post-release`"
            not in text
        ), path
    guide = _guide("### `/sc:release-testing`")
    assert "(runs after the release)" not in guide


def _changelog_entry(heading: str) -> str:
    # Found by its heading across the whole changelog: the entry sits under [Unreleased] until a
    # release cut moves it under its version heading, and the test must pass on both sides of the cut.
    text = _changelog()
    start = text.index("\n" + heading) + 1
    end = re.search(r"\n##+ ", text[start:])
    return text[start : start + end.start()] if end else text[start:]


DOCS_UPDATE_HEADING = "### Changed: release prep runs the docs update"


def test_the_changelog_entry_finder_works_before_and_after_a_release_cut(
    tmp_path, monkeypatch
):
    entry = f"{DOCS_UPDATE_HEADING} before the merge\n\n- the text of the entry\n"
    layouts = {
        "before the cut": f"# Changelog\n\n## [Unreleased]\n\n{entry}\n### Next\n\n- x\n",
        "after the cut": f"# Changelog\n\n## [Unreleased]\n\n## [6.5.0] - 2026-12-18\n\n{entry}\n## [6.4.1]\n\n- y\n",
    }
    monkeypatch.setitem(globals(), "ROOT", tmp_path)
    for name, text in layouts.items():
        (tmp_path / "CHANGELOG.md").write_text(text, encoding="utf-8")
        found = _changelog_entry(DOCS_UPDATE_HEADING)
        assert found == entry, name


def test_the_changelog_entry_for_the_docs_update_is_under_unreleased():
    entry = _changelog_entry(DOCS_UPDATE_HEADING)
    for phrase in (
        "`/sc:release-prep`",
        "`/sc:post-release`",
        "`--anchor ",
        "`--protect ",
        "`drift`",
    ):
        assert phrase in entry, phrase
    assert not [d for d in DASHES if d in entry]


def test_g06_still_expects_two_skill_matches_in_the_post_release_command_file():
    """Regression guard: the command file keeps its two `Skill sc:post-release-protocol` matches."""
    command = (ROOT / "src/superclaude/commands/post-release.md").read_text(
        encoding="utf-8"
    )
    assert command.count("Skill sc:post-release-protocol") >= 2
    g06 = (ROOT / "docs/testing/release/G06-pr-git-closeout.md").read_text(
        encoding="utf-8"
    )
    assert "grep -c 'Skill sc:post-release-protocol'" in g06
    assert "then `1`, then `2` or more" in g06


def test_g06_bare_command_step_names_the_before_tag_and_drift_forms():
    g06 = (ROOT / "docs/testing/release/G06-pr-git-closeout.md").read_text(
        encoding="utf-8"
    )
    step = g06[g06.index("#### cmd: post-release") :].split("#### ", 2)[1]
    assert "`--anchor" in step and "`drift`" in step


def test_user_guide_prep_row_and_scope_sentence_name_the_docs_update():
    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
    (row,) = [ln for ln in text.splitlines() if ln.startswith("| [`/sc:release-prep`]")]
    assert "runs the docs update" in row and "second commit" in row
    section = " ".join(_guide("### `/sc:release-prep` - Prepare a Release").split())
    assert (
        "Before the docs commit the check runs with `--docs` and the scope leg reads "
        "the staged docs paths; after the merge (in release testing's check) it also accepts "
        "the paths any commit of the pull request changed, the docs commit or a review fix; "
        "a path in a product-code folder never passes"
    ) in section


def test_user_guide_release_section_keeps_its_related_line_and_the_history_sentence():
    section = _guide("### `/sc:release` - Release a Tested Candidate")
    related = section.split("**Related:**", 1)[1]
    assert "`/sc:post-release` (the repair after a tag)" in related
    assert "a finished run ends with `next: none`" in section


def test_the_changelog_entry_names_the_right_owner_of_the_stop_codes():
    entry = _changelog_entry(DOCS_UPDATE_HEADING)
    assert (
        "the release-prep skill and command gain the stop codes `E-SYNC`, `E-PROTECT` "
        "and `E-DOCS-COMMIT`"
    ) in entry
    assert (
        "`scripts/release_prep.py` gains `check --docs`, the state `synced` and the `protect:` line"
        in entry
    )
