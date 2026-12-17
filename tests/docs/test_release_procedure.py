"""Pin the commands and structure of the release procedure page (issue 826, rewritten for 1269).

The page uses role placeholders (`<development>`, `<staging>`, `<release>`) for the branch names.
This file reads only the page and the prep skill; it never runs a script.
"""

import re
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
_PAGE = _REPO / "docs" / "developer-guide" / "release-procedure.md"
_PREP_SKILL = _REPO / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"
_TEXT = _PAGE.read_text(encoding="utf-8")

_FORK = "--repo IronbellyOrg/IronClaude"
_FORK_API = "gh api repos/IronbellyOrg/IronClaude"

# One entry per command written in Steps 2 to 6 of the page. The Step 2 precondition (the previous
# release is merged back) is checked as a whole fenced line by test_step2_has_its_own_commands, the
# Step 3 ancestry line by test_step3_has_its_own_ancestry_check, and `--verify-tag` by
# test_verify_tag_on_the_release_line. A future step that adds a command adds a row here.
_REQUIRED_COMMANDS = (
    # Step 2: prepare the release in development
    "git fetch --tags",
    "uv run python scripts/gen_retired_install_data.py --tag vPREVIOUS   # add --tag",
    "uv run python scripts/gen_retired_install_data.py --tag vPREVIOUS --check",
    "uv run --no-project python scripts/release_prep.py propose X.Y.Z",
    "uv run --no-project python scripts/release_prep.py check X.Y.Z --base origin/<development>",
    "git add pyproject.toml src/superclaude/__init__.py CHANGELOG.md docs/releases/vX.Y.Z.md"
    " src/superclaude/cli/install_retired_data.py",
    'git commit -m "chore(release): prepare X.Y.Z"',
    "/sc:pr-submit --monitor 3 --head <branch> --base <development>",
    "--base <development> --head <branch>",
    "gh pr view <p> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus",
    "gh pr merge <p> --repo IronbellyOrg/IronClaude --merge --match-head-commit <prep-head-sha>",
    # Step 3: the record and the ancestry of the release branch
    "record.sh check --staging <staging> --repo IronbellyOrg/IronClaude --head <head-sha>",
    # Step 4: the release PR, the merge, the tag and the publish
    "/sc:pr-submit --monitor 3 --frozen-head --head <staging> --base <release>",
    "gh pr view <n> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid",
    "git rev-parse origin/<release>",
    "gh pr checks <n> --repo IronbellyOrg/IronClaude --watch",
    "gh api repos/IronbellyOrg/IronClaude --jq",
    "gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <reviewed-head-sha>",
    "--json state,baseRefName,headRefName,headRefOid,mergeCommit",
    "git rev-parse --verify -q <merge-sha>^2",
    "git rev-parse --verify -q <merge-sha>^3",
    "git rev-parse <merge-sha>^1 <merge-sha>^2",
    "git rev-parse <merge-sha>^{tree} <reviewed-head-sha>^{tree}",
    "git tag --list vX.Y.Z",
    "git ls-remote --tags origin vX.Y.Z",
    "git tag -a vX.Y.Z <merge-sha>",
    "git rev-parse vX.Y.Z^{commit}",
    "git push origin vX.Y.Z",
    "git ls-remote origin 'refs/tags/vX.Y.Z^{}'",
    "git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>",
    "gh issue comment <parent> --repo IronbellyOrg/IronClaude --body-file <evidence-file>",
    "gh api repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues --paginate",
    'gh issue close <n> --repo IronbellyOrg/IronClaude --reason "not planned"',
    "gh issue close <parent> --repo IronbellyOrg/IronClaude --comment",
    # Step 5: merge the release branch back
    "git merge-base --is-ancestor <merge-sha> origin/<development>",
    "/sc:pr-submit --monitor 3 --frozen-head --head <release> --base <development>",
    "gh pr view <m> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid",
    "gh pr checks <m> --repo IronbellyOrg/IronClaude --watch",
    "gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>",
    # Step 6: post-release
    "git switch -c post-release-vX.Y.Z origin/<development>",
    "/sc:post-release vX.Y.Z",
)

_BANNED_MERGE_OPTIONS = ("--admin", "--auto", "--squash", "--rebase", "--delete-branch")

_PRECONDITION = "git merge-base --is-ancestor origin/<release> origin/<development>"
_STEP3_ANCESTRY = "git merge-base --is-ancestor origin/<release> origin/<staging>"
_NOTES_LINE = "git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>"
_SWITCH_SENTENCE = "switch your own clone to the head branch"


def _fenced_lines(text=_TEXT):
    """Stripped lines inside triple-backtick fences; a fence marker may be indented."""
    inside = False
    lines = []
    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("```"):
            inside = not inside
        elif inside:
            lines.append(stripped)
    return lines


def _section(title_start):
    """Page text from the H2 heading that starts with title_start up to the next H2 heading."""
    out = []
    inside_fence = False
    found = False
    for line in _TEXT.split("\n"):
        if line.strip().startswith("```"):
            inside_fence = not inside_fence
        is_h2 = line.startswith("## ") and not inside_fence
        if is_h2 and found:
            break
        if is_h2 and line[3:].startswith(title_start):
            found = True
        if found:
            out.append(line)
    assert found, f"no H2 heading starts with {title_start!r}"
    return "\n".join(out)


def _h2_headings():
    inside_fence = False
    headings = []
    for line in _TEXT.split("\n"):
        if line.strip().startswith("```"):
            inside_fence = not inside_fence
        elif line.startswith("## ") and not inside_fence:
            headings.append(line[3:])
    return headings


def _slug(heading):
    """GitHub anchor: lowercase, drop characters that are not word characters, spaces or hyphens."""
    return re.sub(r"[^\w\s-]", "", heading.lower()).replace(" ", "-")


@pytest.mark.parametrize("command", _REQUIRED_COMMANDS)
def test_required_command_is_on_the_page(command):
    assert command in _TEXT


@pytest.mark.parametrize(
    ("step", "pr"), [("Step 2", "<p>"), ("Step 4", "<n>"), ("Step 5", "<m>")]
)
def test_merge_steps_read_the_review_state_before_the_merge(step, pr):
    # Issue 900: every pull request needs one approving review, so each merge command of the
    # procedure must be preceded, inside the same fence, by a read of reviewDecision and
    # mergeStateStatus, and the text must say what to do when the review is missing.
    section = _section(step)
    lines = _fenced_lines(section)
    read = f"gh pr view {pr} --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus"
    reads = [i for i, ln in enumerate(lines) if ln.startswith(read)]
    merges = [i for i, ln in enumerate(lines) if ln.startswith(f"gh pr merge {pr} ")]
    assert reads and merges, f"{step}: no review-state read or no merge line"
    assert reads[0] < merges[0], f"{step}: the review-state read comes after the merge"
    assert "APPROVED" in section and "REVIEW_REQUIRED" in section, step


def test_step2_has_its_own_commands():
    # The whole fenced precondition line inside Step 2 only: Step 3 holds a different check
    # (origin/<staging>), and Step 5 states the same ancestry fact in prose, so a substring test of
    # the page would still pass after the Step 2 line was deleted.
    step2 = _section("Step 2")
    assert _PRECONDITION in _fenced_lines(step2)
    assert "do Step 5 first" in step2


def test_step3_has_its_own_ancestry_check():
    step3 = _section("Step 3")
    lines = _fenced_lines(step3)
    assert _STEP3_ANCESTRY in lines
    assert "git fetch origin <release> <staging>" in lines
    assert _PRECONDITION not in lines  # a different check from the Step 2 precondition
    assert "release branch holds a commit that staging lacks" in step3


def test_step4_warns_that_checks_may_not_be_registered_yet():
    # Seen in the scratch rehearsal: `gh pr checks --watch` seconds after the release PR was opened
    # printed "no checks reported" and exited 1, and passed when repeated about 30 seconds later.
    step4 = _section("Step 4")
    assert "no checks reported" in step4
    assert "until it lists at least one check" in step4


def test_verify_tag_on_the_release_line():
    # The page also explains the flag in prose, so only the fenced release line counts.
    release_lines = [
        line for line in _fenced_lines() if line.startswith("gh release create")
    ]
    assert release_lines, "no fenced `gh release create` line"
    for line in release_lines:
        assert "--verify-tag" in line


def test_release_notes_come_from_the_merge_commit_in_step4_only():
    step4 = _fenced_lines(_section("Step 4"))
    assert _NOTES_LINE in step4
    release = [i for i, ln in enumerate(step4) if ln.startswith("gh release create")]
    assert release, "no fenced `gh release create` line in Step 4"
    assert step4.index(_NOTES_LINE) < release[0], (
        "the notes line comes after the release line"
    )
    line = step4[release[0]]
    assert "--notes-file <notes-file>" in line and "docs/releases/" not in line
    assert _NOTES_LINE not in _fenced_lines(_section("Step 2")), (
        "the merge commit does not exist during prep"
    )


def test_the_tag_is_compared_before_it_is_pushed():
    lines = _fenced_lines(_section("Step 4"))
    create = next(i for i, ln in enumerate(lines) if ln.startswith("git tag -a vX.Y.Z"))
    compare = lines.index("git rev-parse vX.Y.Z^{commit}")
    push = lines.index("git push origin vX.Y.Z")
    prove = lines.index("git ls-remote origin 'refs/tags/vX.Y.Z^{}'")
    assert create < compare < push < prove
    assert "&&" not in lines[create] and "&&" not in lines[push]


def test_release_and_merge_back_are_opened_with_pr_submit():
    steps = {"Step 4": _section("Step 4"), "Step 5": _section("Step 5")}
    wanted = {
        "Step 4": "/sc:pr-submit --monitor 3 --frozen-head --head <staging> --base <release>",
        "Step 5": "/sc:pr-submit --monitor 3 --frozen-head --head <release> --base <development>",
    }
    for step, text in steps.items():
        assert any(ln.startswith(wanted[step]) for ln in _fenced_lines(text)), step
        assert _SWITCH_SENTENCE in text.replace("switching your", "switch your"), step
        assert not [
            ln for ln in _fenced_lines(text) if ln.startswith("gh pr create")
        ], step
        assert "gh pr create" not in text, step


def test_only_the_prep_fallback_uses_gh_pr_create():
    creates = [ln for ln in _fenced_lines() if ln.startswith("gh pr create")]
    assert len(creates) == 1
    assert "--base <development> --head <branch>" in creates[0]
    assert creates[0] in _fenced_lines(_section("Step 2"))


def test_page_has_the_go_wrong_table():
    step4 = _section("Step 4")
    assert "If something goes wrong" in step4
    for word in ("untagged", "revert", "new patch version", "bump PR"):
        assert word in step4, word
    rows = [ln for ln in step4.splitlines() if ln.startswith("| ") and "---" not in ln]
    assert len(rows) - 1 == 8, "eight rows below the header"
    # The two rows of review B2 (design section 13): none of these words stood on the page before.
    declined = next(r for r in rows if "no tag is wanted" in r)
    for word in (
        "candidate_open",
        "partial",
        "`NOT_ANCESTOR`",
        "staging has not moved",
    ):
        assert word in declined, word
    assert "`go merge-back X.Y.Z at <sha8>`" in declined
    wrong = next(r for r in rows if "The merge-back is wrong" in r)
    assert "revert pull request" in wrong and "led by a person" in wrong
    assert "`NOT_ANCESTOR`" in wrong


def test_step5_says_the_merge_back_is_also_done_after_a_declined_tag():
    step5 = _section("Step 5")
    assert "also done after an untagged merge when the owner declines the tag" in step5


@pytest.mark.parametrize("step", ["Step 4", "Step 5"])
def test_the_owner_merges_by_hand_and_runs_the_skill_again(step):
    section = _section(step)
    assert re.search(r"hand merge|merges by hand|by the owner", section), step
    assert "`/sc:release X.Y.Z` again" in section, step


def test_prep_stops_here_and_is_not_run_again_after_the_merge():
    step2 = _section("Step 2")
    assert "Prep stops here" in step2
    assert "`/sc:release-prep X.Y.Z`" in step2
    assert "prep is not run again after the merge" in step2
    assert "/sc:release-testing --commit <sha>" not in step2


def test_stage_and_commit_lines_equal_the_prep_skill():
    # The merged prep skill owns the stage line and the commit line; the page copies both.
    skill = _PREP_SKILL.read_text(encoding="utf-8")
    add = re.search(r"`(git add [^`]+)`", skill)
    commit = re.search(r"`(git commit -m [^`]+)`", skill)
    assert add and commit, "the prep skill no longer carries its stage and commit lines"
    lines = _fenced_lines(_section("Step 2"))
    assert add.group(1) in lines
    assert commit.group(1) in lines


def test_the_by_hand_record_line_has_the_form_of_the_contract():
    # Text only: this file never runs record.sh. The form is `check --staging <role value> --repo
    # <R> --head <40-hex>`; if the real script's usage line differs, this row and the page change
    # together.
    lines = _fenced_lines(_section("Step 3"))
    assert (
        "bash ~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check --staging"
        " <staging> --repo IronbellyOrg/IronClaude --head <head-sha>" in lines
    )


def test_every_gh_line_names_the_fork():
    for line in _fenced_lines():
        if line.startswith("gh "):
            assert _FORK in line or line.startswith(_FORK_API), line


def test_banned_merge_options():
    for line in _fenced_lines():
        for option in _BANNED_MERGE_OPTIONS:
            assert option not in line, f"{option} in fenced line: {line}"
    inside = False
    for line in _TEXT.split("\n"):
        if line.strip().startswith("```"):
            inside = not inside
            continue
        if inside:
            continue
        # Issue 900: every pull request needs a review now, so the release owner may use
        # --admin; prose may name it only as that owner-only bypass, never as a default.
        if "--admin" in line:
            assert "release owner" in line.lower(), line
        if any(
            option in line for option in _BANNED_MERGE_OPTIONS if option != "--admin"
        ):
            assert "never" in line.lower(), line


@pytest.mark.parametrize(
    "removed",
    [
        "--base master --head <branch>",
        "--limit 3",
        "Every merge to `master` therefore reaches",
        "git switch --detach",
        "./update.sh",
        "update.sh",
        "uv build",
        "human-run test guides",
        "line 74",
        "G1-G9",
        "go/no-go gate",
        "rides along",
        "No workflow, script or Makefile",
        "every step. No",
        "make sync-dev",
        ".files | length",
    ],
)
def test_removed_text_is_gone(removed):
    assert removed not in _TEXT


def test_step6_names_the_command_output_and_not_the_guides():
    step6 = _section("Step 6")
    assert "docs/testing/vX.Y.Z/" in step6
    assert "guides" not in step6
    assert "the WARN bullet of Wave 0" in step6


def test_the_page_names_the_agent_path():
    assert "`/sc:release X.Y.Z`" in _TEXT
    assert "`/sc:release-prep X.Y.Z`" in _TEXT


def test_contents_links_resolve():
    headings = _h2_headings()
    slugs = [_slug(h) for h in headings]
    contents = _section("Contents")
    anchors = re.findall(r"\]\(#([^)]+)\)", contents)
    assert len(anchors) == 8
    for anchor in anchors:
        assert anchor in slugs, anchor
    expected = [
        "Contents",
        "What a release is here",
        "Step 1",
        "Step 2",
        "Step 3",
        "Step 4",
        "Step 5",
        "Step 6",
        "Sources",
    ]
    assert len(headings) == len(expected), headings
    for heading, start in zip(headings, expected):
        assert heading.startswith(start), (heading, start)


# --- release prep runs the docs update (issue 1374) --------------------------------------------

_PIPELINE = _REPO / "docs" / "developer-guide" / "release-pipeline.md"


def test_step2_says_the_prep_pull_request_carries_the_docs_update_as_a_second_commit():
    step2 = " ".join(_section("Step 2").split())
    assert (
        "carries the version bump, the changelog cut, the release notes and the docs "
        "update, as a second commit"
    ) in step2
    assert "docs(release): sync the docs of X.Y.Z" in step2
    assert "byte for byte unchanged" in step2
    assert "check X.Y.Z --base origin/<development> --docs" in step2


def test_the_page_gives_no_by_hand_line_for_the_docs_update():
    for line in _fenced_lines(_section("Step 2")):
        assert "docs(release)" not in line, line
        assert "post-release" not in line, line
        assert "--anchor" not in line, line
    assert "The page gives no by-hand line for the docs update" in " ".join(
        _section("Step 2").split()
    )


def test_the_page_no_longer_says_a_release_is_followed_by_post_release():
    assert "followed by `/sc:post-release`" not in _TEXT
    assert "and the post-release follow-through" not in _TEXT
    assert "It runs only after the tag exists" not in _TEXT


def test_prep_stops_here_says_both_commits_and_the_next_release_covers_later_merges():
    step2 = " ".join(_section("Step 2").split())
    stop = step2[step2.index("Prep stops here") :]
    assert "carries both commits" in stop
    assert "stored anchor" in stop and "next release" in stop


def test_step6_is_the_repair_path_and_a_repair_run_keeps_the_stored_anchor():
    step6 = " ".join(_section("Step 6").split())
    assert "repair" in step6 and "prepped without the docs update" in step6
    assert "a repair run keeps the anchor an earlier run stored" in step6.lower()
    # the example of the before-tag form is left out on purpose: a fenced line of it would read
    # as a by-hand command, and the docs update is the skill's step
    assert "--anchor" not in "\n".join(_fenced_lines(_section("Step 6")))


def test_the_pipeline_drawing_ends_at_release_with_next_none_and_boxes_the_docs_update():
    text = _PIPELINE.read_text(encoding="utf-8")
    drawing = (
        text.split("## The pipeline", 1)[1].split("```text", 1)[1].split("```", 1)[0]
    )
    assert "-> next: none" in drawing
    assert "next: /sc:post-release" not in drawing
    assert "docs update" in drawing and "drift list" in drawing
    assert "next: /sc:post-release vX.Y.Z" not in text


def test_step6_gives_the_carry_rule_as_the_reason_the_repair_run_keeps_the_anchor():
    """The kept anchor serves the next release's update, not the repair run's own diff."""
    step6 = " ".join(_section("Step 6").split())
    assert (
        "writes it into its own manifest unchanged, so the next release's update still "
        "starts from that anchor and not from the tag"
    ) in step6
    assert "so it looks at the changes since that anchor" not in step6
