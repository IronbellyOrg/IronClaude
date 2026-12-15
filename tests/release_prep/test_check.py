"""check: the eight legs, the merge-commit read and the PREP_MERGED line."""

import re
import shutil
import subprocess

import pytest

from tests.release_prep.conftest import DEV, ROOT, SHA, rp

GOOD = {
    "pyproject.toml": 'version = "6.2.0"\n',
    "src/superclaude/__init__.py": '__version__ = "6.2.0"\n',
    "CHANGELOG.md": (
        "# Changelog\n\n## [Unreleased]\n\n## [6.2.0] - 2026-12-12\n### New\n- kept entry\n"
        "- [Release notes](docs/releases/v6.2.0.md)\n\n## [6.1.0] - 2026-11-01\n- old\n"
    ),
    "src/superclaude/cli/install_retired_data.py": 'SOURCE_TAGS = ("v5.0.0", "v6.1.0",)\n',
    "docs/releases/v6.2.0.md": "# 6.2.0\nGood notes\n",
}
BASE = "## [Unreleased]\n### New\n- kept entry\n\n## [6.1.0] - 2026-11-01\n- old\n"
LEGS = (
    "version_format",
    "version_files",
    "unreleased_empty",
    "section_ok",
    "entries_kept",
    "tag_absent",
    "source_tags",
    "notes",
)


def prep(world, base=BASE, **over):
    """A prepared tree: the working tree and the merge commit hold the same files."""
    files = {**GOOD, **over}
    files = {path: text for path, text in files.items() if text is not None}
    world.working = dict(files)
    world.at_ref[SHA] = dict(files)
    world.at_ref[f"origin/{DEV}"] = {"CHANGELOG.md": base}
    world.at_ref[f"{SHA}^1"] = {"CHANGELOG.md": base}
    world.pr(7, "6.2.0", "MERGED")


def _newer_tag(w):
    w.tag_text += "d\trefs/tags/v6.3.0\n"


def _tag_taken(w):
    w.tag_text += "d\trefs/tags/v6.2.0\n"


# leg -> (a mutation that makes it the first failing leg, files to override, base)
BREAKS = {
    "version_format": (_newer_tag, {}, BASE),
    "version_files": (None, {"pyproject.toml": 'version = "6.1.0"\n'}, BASE),
    "unreleased_empty": (
        None,
        {
            "CHANGELOG.md": GOOD["CHANGELOG.md"].replace(
                "[Unreleased]\n", "[Unreleased]\n- stray\n"
            )
        },
        BASE,
    ),
    "section_ok": (
        None,
        {"CHANGELOG.md": "## [Unreleased]\n\n## [6.2.0] - x\n\n## [6.1.0]\n- old\n"},
        BASE,
    ),
    "entries_kept": (
        None,
        {},
        BASE.replace("- kept entry\n", "- kept entry\n- lost entry\n"),
    ),
    "tag_absent": (_tag_taken, {}, BASE),
    "source_tags": (
        None,
        {"src/superclaude/cli/install_retired_data.py": 'SOURCE_TAGS = ("v5.0.0",)\n'},
        BASE,
    ),
    "notes": (None, {"docs/releases/v6.2.0.md": "# X.Y.Z\nDate YYYY-MM-DD\n"}, BASE),
}


def _legs_in(out):
    return {
        line.split()[1]: line.split()[2]
        for line in out.splitlines()
        if line.startswith("CHECK ")
    }


def test_the_table_covers_all_eight_legs():
    assert tuple(BREAKS) == LEGS and [name for name, _ in rp.LEGS] == list(LEGS)


def test_a_prepared_tree_passes_every_leg(world, call):
    prep(world)
    code, last, out = call("check", "6.2.0")
    assert code == 0 and last.startswith(
        "RELEASE_PREP CHECKED_OK version=6.2.0 base=" + DEV
    )
    assert _legs_in(out) == {name: "pass" for name in LEGS}


@pytest.mark.parametrize("leg", LEGS)
def test_each_leg_can_be_the_first_failing_leg(leg, world, call):
    mutate, over, base = BREAKS[leg]
    prep(world, base=base, **over)
    if mutate:
        mutate(world)
    code, last, out = call("check", "6.2.0")
    assert code == 1
    assert f"CHECK {leg} fail" in out
    assert last.startswith("RELEASE_PREP CHECK_FAILED ") and f" leg={leg} " in last
    earlier = LEGS[: LEGS.index(leg)]
    assert all(_legs_in(out)[name] == "pass" for name in earlier)


def test_a_missing_file_fails_its_leg_and_never_passes_silently(world, call):
    prep(world, **{"docs/releases/v6.2.0.md": None})
    assert (
        "CHECK notes fail docs/releases/v6.2.0.md is missing"
        in call("check", "6.2.0")[2]
    )


def test_a_failed_tag_listing_fails_the_tag_legs(world, call):
    prep(world)
    world.tag_text = None
    out = call("check", "6.2.0")[2]
    assert "CHECK version_format fail" in out and "CHECK tag_absent fail" in out


def test_the_notes_leg_prints_the_matching_lines(world, call):
    prep(world, **{"docs/releases/v6.2.0.md": "# 6.2.0\nDate YYYY-MM-DD here\nfine\n"})
    assert (
        "docs/releases/v6.2.0.md:2: Date YYYY-MM-DD here" in call("check", "6.2.0")[2]
    )


def test_pr_runs_every_leg_on_the_merge_commit_and_prints_the_sha_on_a_pass(
    world, call, monkeypatch
):
    prep(world)
    monkeypatch.setattr(
        rp, "_read", lambda path: pytest.fail("the working tree was read")
    )
    code, last, out = call("check", "6.2.0", "--pr", "7")
    assert code == 0
    assert last == (
        f"RELEASE_PREP PREP_MERGED version=6.2.0 base={DEV} pr=7 commit={SHA} "
        f"next: /sc:release-testing --commit {SHA}"
    )
    assert _legs_in(out) == {name: "pass" for name in LEGS}
    assert [
        c
        for c in world.calls
        if c[:2] == ["git", "show"] and c[2].startswith(SHA + ":")
    ]


def test_pr_reads_the_merge_commit_not_the_working_tree(world, call):
    prep(world)
    world.working = {}  # a working tree that would fail every leg
    code, last, _ = call("check", "6.2.0", "--pr", "7")
    assert code == 0 and "PREP_MERGED" in last


def test_a_failing_pr_run_carries_the_fix_pr_text_and_no_sha(world, call):
    prep(world, **{"docs/releases/v6.2.0.md": "# X.Y.Z\n"})
    code, last, out = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and " leg=notes " in last
    assert "fix on a fresh branch from the development tip" in last
    assert "/sc:pr-submit --monitor 3" in last and "--pr <the fix PR number>" in last
    assert SHA not in out and "commit=" not in last


def test_an_open_pr_is_refused_by_check(world, call):
    prep(world)
    world.prs[0]["state"] = "OPEN"
    code, last, _ = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and "token=open_prep_pr" in last


def test_a_pr_closed_without_a_merge_is_refused(world, call):
    prep(world)
    world.prs[0].update(state="CLOSED", mergeCommit=None)
    code, last, _ = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and "REFUSED" in last


def test_check_accepts_base_or_pr_but_not_both(world):
    with pytest.raises(SystemExit) as stop:
        rp.main(["check", "6.2.0", "--base", "x", "--pr", "7"])
    assert stop.value.code == 2


PROMOTE_SH = (
    ROOT / "src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh"
)


def _promote_unreleased_count(changelog):
    """Run the real Case 1 awk program of promote.sh on ``changelog``; return its count."""
    text = PROMOTE_SH.read_text(encoding="utf-8")
    program = re.search(r"CHANGELOG\.md \| awk '\n(.*?)'\)", text, re.S).group(1)
    out = subprocess.run(
        ["awk", program], input=changelog, capture_output=True, text=True, check=True
    )
    return int(out.stdout)


@pytest.mark.skipif(shutil.which("awk") is None, reason="awk is needed")
@pytest.mark.parametrize("body", ["", "### New\n", "<!-- x -->\n", "- x\n"])
def test_the_unreleased_rule_of_promote_sh_agrees_with_the_prep_check(body):
    """The join test of line 4 of release-testing: the awk program of promote.sh (read from
    the script, not copied) and _leg_unreleased_empty give the same answer. The refusal
    itself is tested in tests/skills/test_release_testing_promote.py
    (test_unreleased_rule_matches_release_prep)."""
    changelog = GOOD["CHANGELOG.md"].replace(
        "[Unreleased]\n", f"[Unreleased]\n{body}", 1
    )
    ok, _ = rp._leg_unreleased_empty({"get": lambda _path: changelog})
    assert (_promote_unreleased_count(changelog) == 0) == ok
    assert ok == (body == "")


POST_CUT = GOOD[
    "CHANGELOG.md"
]  # a base that already holds the [6.2.0] cut (a fix PR's first parent)


def test_a_fix_pr_that_keeps_every_cut_entry_passes_entries_kept(world, call):
    prep(world, base=POST_CUT)
    code, last, out = call("check", "6.2.0", "--pr", "7")
    assert code == 0 and _legs_in(out)["entries_kept"] == "pass"


def test_a_fix_pr_that_drops_a_cut_entry_fails_entries_kept(world, call):
    prep(
        world,
        base=POST_CUT.replace("- kept entry\n", "- kept entry\n- dropped entry\n"),
    )
    code, last, out = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and " leg=entries_kept " in last
    assert "dropped entry" in out


@pytest.mark.parametrize(
    "line",
    [
        "### [Feature Name]",
        "**Impact**: [Brief impact summary - breaking/non-breaking, migration needed, etc.]",
        "[SHORT DESCRIPTION]",
    ],
)
def test_the_notes_leg_flags_mixed_case_template_placeholders(line, world, call):
    prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
    code, last, out = call("check", "6.2.0")
    assert code == 1 and " leg=notes " in last
    assert f"docs/releases/v6.2.0.md:2: {line}" in out


def test_the_notes_leg_accepts_links_and_checkboxes(world, call):
    notes = "# 6.2.0\nSee [Release notes](docs/x.md), [Guide][ref] and [Ref]: x.\n- [x] done\n"
    prep(world, **{"docs/releases/v6.2.0.md": notes})
    code, _, out = call("check", "6.2.0")
    assert code == 0 and _legs_in(out)["notes"] == "pass"


def test_a_pr_merged_into_another_branch_is_refused_by_check(world, call):
    prep(world)
    world.prs[0]["baseRefName"] = "some-feature"
    code, last, _ = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and "REFUSED" in last
    assert "some-feature" in last and DEV in last
