"""check: the nine legs, the merge-commit read and the PREP_MERGED line."""

import pytest

from tests.release_prep.conftest import DEV, ROOT, SHA, rp

GOOD = {
    "pyproject.toml": 'version = "6.2.0"\n',
    "src/superclaude/__init__.py": '__version__ = "6.2.0"\n',
    "CHANGELOG.md": (
        "# Changelog\n\n## [Unreleased]\n\n## [6.2.0] - 2026-12-12\n### New: x\n- kept entry\n"
        "- [Release notes](docs/releases/v6.2.0.md)\n\n## [6.1.0] - 2026-11-01\n- old\n"
    ),
    "src/superclaude/cli/install_retired_data.py": 'SOURCE_TAGS = ("v5.0.0", "v6.1.0",)\n',
    "docs/releases/v6.2.0.md": "# 6.2.0\nGood notes\n",
}
BASE = "## [Unreleased]\n### New: x\n- kept entry\n\n## [6.1.0] - 2026-11-01\n- old\n"
LEGS = (
    "version_format",
    "version_files",
    "unreleased_empty",
    "section_ok",
    "entries_kept",
    "tag_absent",
    "source_tags",
    "notes",
    "scope",
)
FIVE = [
    "pyproject.toml",
    "src/superclaude/__init__.py",
    "CHANGELOG.md",
    "src/superclaude/cli/install_retired_data.py",
    "docs/releases/v6.2.0.md",
]


def prep(world, base=BASE, **over):
    """A prepared tree: the working tree and the merge commit hold the same files."""
    files = {**GOOD, **over}
    files = {path: text for path, text in files.items() if text is not None}
    world.working = dict(files)
    world.merge_paths = list(FIVE)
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
    "scope": (lambda w: w.staged.append("docs/releases/v9.9.9.md"), {}, BASE),
}


def _legs_in(out):
    return {
        line.split()[1]: line.split()[2]
        for line in out.splitlines()
        if line.startswith("CHECK ")
    }


def test_the_table_covers_all_nine_legs():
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
        f"next: the merge commit {SHA} is the commit to test"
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
    assert "/sc:pr-submit --monitor 3" in last and "release testing checks" in last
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


def test_a_squash_or_rebase_merged_pr_is_refused(world, call):
    prep(world)
    world.parents = 1
    code, last, out = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and "REFUSED" in last and "PREP_MERGED" not in last
    assert "Merge commit button" in last.split(" next: ", 1)[1]
    assert "commit=" not in last
    assert any(c[:3] == ["git", "rev-list", "--parents"] for c in world.calls)


def test_a_two_parent_merge_commit_passes(world, call):
    prep(world)
    assert call("check", "6.2.0", "--pr", "7")[1].startswith("RELEASE_PREP PREP_MERGED")


def test_a_failed_parent_read_is_a_stop(world, call):
    prep(world)
    world.fail["rev-list"] = 128
    code, last, _ = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and " token=git_failed " in last and "PREP_MERGED" not in last


def test_a_staged_notes_file_of_another_version_fails_the_scope_leg(world, call):
    prep(world)
    world.staged = ["pyproject.toml", "docs/releases/v9.9.9.md"]
    code, last, out = call("check", "6.2.0", "--base", f"origin/{DEV}")
    assert code == 1 and " leg=scope " in last and "CHECK scope fail" in out
    assert "docs/releases/v9.9.9.md" in out
    assert any(c[:3] == ["git", "diff", "--cached"] for c in world.calls)


def test_a_staged_task_file_passes_the_scope_leg_with_the_count(world, call):
    prep(world)
    world.staged = [".dev/tasks/to-do/x/x.md", ".dev/tasks/to-do/x/progress.md"]
    code, last, out = call("check", "6.2.0", "--base", f"origin/{DEV}")
    assert code == 0 and last.startswith("RELEASE_PREP CHECKED_OK")
    scope = next(line for line in out.splitlines() if line.startswith("CHECK scope"))
    assert scope.startswith("CHECK scope pass") and "2 task path(s)" in scope
    assert "out of the prep commit" in scope


def test_a_prep_that_changed_four_of_the_five_paths_passes_the_scope_leg(world, call):
    prep(world)
    world.staged = FIVE[:4]
    code, _, out = call("check", "6.2.0", "--base", f"origin/{DEV}")
    assert code == 0 and _legs_in(out)["scope"] == "pass"


def test_a_clean_index_passes_the_scope_leg(world, call):
    prep(world)
    assert _legs_in(call("check", "6.2.0")[2])["scope"] == "pass"


def test_a_task_folder_lookalike_is_outside_the_scope(world, call):
    prep(world)
    world.staged = [".dev/tasksx/y.md"]
    assert _legs_in(call("check", "6.2.0")[2])["scope"] == "fail"


def test_a_failed_index_read_fails_the_scope_leg(world, call):
    prep(world)
    world.fail["diff"] = 128
    code, last, out = call("check", "6.2.0")
    assert code == 1 and " leg=scope " in last
    assert "could not be read" in out


def test_a_merge_that_touched_a_sixth_path_fails_the_scope_leg_on_pr(world, call):
    prep(world)
    world.merge_paths = [*FIVE, "README.md"]
    code, last, out = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and " leg=scope " in last and "README.md" in out
    assert "commit=" not in last
    assert any(
        c[:3] == ["git", "diff", "--name-only"] and c[-2:] == [f"{SHA}^1", SHA]
        for c in world.calls
    )


def test_a_normal_prep_merge_passes_the_scope_leg_on_pr(world, call):
    prep(world)
    world.merge_paths = [*FIVE, ".dev/tasks/to-do/x/x.md"]
    code, last, out = call("check", "6.2.0", "--pr", "7")
    assert code == 0 and "PREP_MERGED" in last and _legs_in(out)["scope"] == "pass"


def test_check_accepts_base_or_pr_but_not_both(world):
    with pytest.raises(SystemExit) as stop:
        rp.main(["check", "6.2.0", "--base", "x", "--pr", "7"])
    assert stop.value.code == 2


AT_LEGS = tuple(leg for leg in LEGS if leg not in ("entries_kept", "scope"))


def _at_world(world, **over):
    """A prepared commit SHA; the working tree is emptied, so only the commit can be read."""
    prep(world, **over)
    world.working = {}


def test_at_passes_a_prepared_commit_on_the_seven_legs_that_need_no_base(world, call):
    _at_world(world)
    code, last, out = call("check", "6.2.0", "--at", SHA)
    assert code == 0 and last.startswith(
        f"RELEASE_PREP CHECKED_OK version=6.2.0 base={DEV} commit={SHA} "
    )
    assert _legs_in(out) == {name: "pass" for name in AT_LEGS}
    assert world.generator_calls()[-1][-2:] == ["--ref", SHA]
    # with no version typed it is read from pyproject.toml at the commit
    assert call("check", "--at", SHA)[1] == last


@pytest.mark.parametrize("leg", AT_LEGS)
def test_at_each_applicable_leg_can_be_the_first_failing_leg(leg, world, call):
    mutate, over, _base = BREAKS[leg]
    _at_world(world, **over)
    if mutate:
        mutate(world)
    code, last, out = call("check", "6.2.0", "--at", SHA)
    assert code == 1 and f" commit={SHA} leg={leg} " in last
    assert set(_legs_in(out)) == set(AT_LEGS)
    assert _legs_in(out)[leg] == "fail"


def test_at_skip_tag_leaves_out_tag_absent_and_a_taken_tag_fails_it_otherwise(
    world, call
):
    names = 'SOURCE_TAGS = ("v5.0.0", "v6.1.0", "v6.2.0",)\n'
    _at_world(world, **{"src/superclaude/cli/install_retired_data.py": names})
    _tag_taken(world)
    code, last, _ = call("check", "6.2.0", "--at", SHA)
    assert code == 1 and " leg=tag_absent " in last
    code, last, out = call("check", "6.2.0", "--at", SHA, "--skip-tag")
    assert code == 0 and "CHECKED_OK" in last and "tag_absent" not in _legs_in(out)


@pytest.mark.parametrize(
    "pyproject",
    ["", 'name = "x"\n', 'version = "6.3.0rc1"\n'],
    ids=["empty", "none", "rc"],
)
def test_at_without_a_usable_version_ends_in_version_files_before_any_leg(
    pyproject, world, call
):
    _at_world(world)
    world.at_ref[SHA]["pyproject.toml"] = pyproject
    code, last, out = call("check", "--at", SHA)
    assert code == 1 and f" commit={SHA} leg=version_files " in last
    assert _legs_in(out) == {}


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


def test_an_archive_only_tag_list_fails_the_tag_legs(world, call):
    prep(world)
    world.tag_text = "a\trefs/tags/archive/x\nb\trefs/tags/v3.9\n"
    out = call("check", "6.2.0")[2]
    assert "CHECK version_format fail" in out and "CHECK tag_absent fail" in out
    assert "v0.0.0" not in out


def test_a_released_version_in_the_pr_form_does_not_send_the_owner_to_a_fix_pr(
    world, call
):
    prep(world)
    _tag_taken(world)
    code, last, _ = call("check", "6.2.0", "--pr", "7")
    assert code == 1 and " leg=tag_absent " in last
    text = last.split(" next: ", 1)[1]
    assert "pr-submit" not in text and "fresh branch" not in text
    assert "/sc:release-prep" in text and "no version" in text


def test_a_newer_tag_in_the_pr_form_does_not_send_the_owner_to_a_fix_pr(world, call):
    prep(world)
    _newer_tag(world)
    _, last, _ = call("check", "6.2.0", "--pr", "7")
    assert " leg=version_format " in last
    assert "pr-submit" not in last and "no version" in last


def test_an_unreadable_tag_list_in_the_pr_form_does_not_say_already_released(
    world, call
):
    prep(world)
    world.tag_text = None
    _, last, _ = call("check", "6.2.0", "--pr", "7")
    text = last.split(" next: ", 1)[1]
    assert (
        "pr-submit" not in text
        and "released" not in text
        and "could not be read" in text
    )


def test_the_base_form_keeps_the_plain_repair_text_for_a_tag_leg(world, call):
    prep(world)
    _tag_taken(world)
    _, last, _ = call("check", "6.2.0")
    assert last.endswith("next: repair the tag_absent leg and run check again")


# ---- the source_tags leg runs the generator's own full comparison (R-07) ----------------


def _source_tags_line(out):
    return next(
        line for line in out.splitlines() if line.startswith("CHECK source_tags ")
    )


@pytest.mark.parametrize("form", [("--base", "origin/" + DEV), ("--pr", "7")])
def test_a_hand_edited_tuple_that_still_names_the_newest_tag_fails_source_tags(
    form, world, call
):
    # The tuple names v6.1.0 (the newest tag), so the old name-only test passed it; the
    # generator's --check says the hashes of the file are not what it would write.
    prep(world)
    world.generator_exit = 1
    code, last, out = call("check", "6.2.0", *form)
    assert code == 1 and " leg=source_tags " in last
    assert "CHECK source_tags fail" in out
    assert "out of date" in _source_tags_line(out)


@pytest.mark.parametrize("form", [("--base", "origin/" + DEV), ("--pr", "7")])
def test_a_regenerated_file_passes_source_tags_with_one_generator_run_over_every_tag(
    form, world, call
):
    prep(world)
    code, _, out = call("check", "6.2.0", *form)
    assert code == 0 and "CHECK source_tags pass" in out
    [argv] = world.generator_calls()
    assert argv[1:] == [
        "scripts/gen_retired_install_data.py",
        "--check",
        "--tag",
        "v5.0.0",
        "--tag",
        "v6.1.0",
        *(["--ref", SHA] if form[0] == "--pr" else []),
    ]
    assert rp._allowed(argv)  # the real runner would let this exact command run


def test_the_base_form_reads_the_working_tree_and_names_no_ref(world, call):
    prep(world)
    call("check", "6.2.0")
    [argv] = world.generator_calls()
    assert "--ref" not in argv


def test_a_generator_that_could_not_run_is_said_apart_from_out_of_date_data(
    world, call
):
    prep(world)
    world.generator_exit = 2
    code, _, out = call("check", "6.2.0")
    line = _source_tags_line(out)
    assert code == 1 and line.startswith("CHECK source_tags fail")
    assert "could not run" in line and "out of date" not in line


def test_the_failing_detail_says_to_run_the_generator_and_never_edit_by_hand(
    world, call
):
    prep(world)
    world.generator_exit = 1
    line = _source_tags_line(call("check", "6.2.0")[2])
    assert "scripts/gen_retired_install_data.py" in line
    assert "previous" in line and "never edit" in line


def test_a_failing_pr_run_does_not_print_the_merge_commit_for_this_leg(world, call):
    prep(world)
    world.generator_exit = 1
    assert SHA not in call("check", "6.2.0", "--pr", "7")[2]


def test_a_tuple_without_the_newest_tag_fails_without_running_the_generator(
    world, call
):
    prep(
        world,
        **{
            "src/superclaude/cli/install_retired_data.py": 'SOURCE_TAGS = ("v5.0.0",)\n'
        },
    )
    out = call("check", "6.2.0")[2]
    assert "CHECK source_tags fail" in out and "never edit" in out
    assert world.generator_calls() == []


def test_a_listed_name_that_is_not_a_release_tag_fails_without_running_the_generator(
    world, call
):
    prep(
        world,
        **{
            "src/superclaude/cli/install_retired_data.py": (
                'SOURCE_TAGS = ("--check", "v6.1.0",)\n'
            )
        },
    )
    out = call("check", "6.2.0")[2]
    assert "CHECK source_tags fail" in out
    assert world.generator_calls() == []


# ---- older sections, the date, duplicate lines and lowercase placeholders (R-12) --------

# The shape of the real 6.3.0 prep: a long run of older dated sections under the new one.
OLDER = (
    "## [6.1.0] - 2026-11-18\n- one\n\n"
    "## [6.0.0] - 2026-11-18\n- two\n\n"
    "## [5.0.0] - 2026-11-02\n- three\n"
)


def _cut(
    entries="### New: x\n- kept entry\n", heading="## [6.2.0] - 2026-12-12", older=OLDER
):
    return f"# Changelog\n\n## [Unreleased]\n\n{heading}\n{entries}\n{older}"


def _base(entries="### New: x\n- kept entry\n", older=OLDER):
    return f"## [Unreleased]\n{entries}\n{older}"


def _leg_line(out, leg):
    return next(line for line in out.splitlines() if line.startswith(f"CHECK {leg} "))


FORMS = [("--base", "origin/" + DEV), ("--pr", "7")]


@pytest.mark.parametrize("form", FORMS)
@pytest.mark.parametrize(
    "result_older",
    [
        OLDER.replace(
            "## [6.0.0] - 2026-11-18\n- two\n\n", ""
        ),  # a whole section deleted
        OLDER.replace("- two", "- 2"),  # an older entry changed
        OLDER.replace(
            "## [6.0.0] - 2026-11-18", "## [6.0.0] - 2026-11-19"
        ),  # a date changed
        "",  # every older section deleted
    ],
    ids=["deleted-one", "edited-entry", "edited-date", "deleted-all"],
)
def test_a_lost_or_changed_older_section_fails_entries_kept(
    result_older, form, world, call
):
    prep(world, base=_base(), **{"CHANGELOG.md": _cut(older=result_older)})
    code, last, out = call("check", "6.2.0", *form)
    assert code == 1 and " leg=entries_kept " in last
    detail = _leg_line(out, "entries_kept")
    assert "older section" in detail and "[" in detail
    assert "commit=" not in last


@pytest.mark.parametrize("form", FORMS)
def test_every_older_section_kept_unchanged_passes_entries_kept(form, world, call):
    prep(world, base=_base(), **{"CHANGELOG.md": _cut()})
    code, _, out = call("check", "6.2.0", *form)
    assert code == 0 and _legs_in(out)["entries_kept"] == "pass"


def test_blank_lines_between_older_sections_are_not_a_change(world, call):
    prep(
        world,
        base=_base(),
        **{"CHANGELOG.md": _cut(older=OLDER.replace("\n\n", "\n\n\n"))},
    )
    assert _legs_in(call("check", "6.2.0")[2])["entries_kept"] == "pass"


@pytest.mark.parametrize(
    ("heading", "word"),
    [
        (
            "## [6.2.0] - 2026-11-17",
            "earlier",
        ),  # backdated below the next older section
        ("## [6.2.0] - 2026-13-45", "date"),
        ("## [6.2.0] - x", "date"),
        ("## [6.2.0]", "date"),
        ("## [6.2.0] - 12/12/2026", "date"),
        ("## [6.2.0] - 2026-12-12 (draft)", "date"),
    ],
)
def test_a_malformed_or_backdated_date_fails_section_ok(heading, word, world, call):
    prep(world, base=_base(), **{"CHANGELOG.md": _cut(heading=heading)})
    code, last, out = call("check", "6.2.0")
    assert code == 1 and " leg=section_ok " in last
    assert word in _leg_line(out, "section_ok")


@pytest.mark.parametrize("day", ["2026-11-18", "2026-12-12"])
def test_a_date_not_earlier_than_the_next_older_section_passes(day, world, call):
    prep(world, base=_base(), **{"CHANGELOG.md": _cut(heading=f"## [6.2.0] - {day}")})
    assert _legs_in(call("check", "6.2.0")[2])["section_ok"] == "pass"


def test_a_lost_duplicate_line_fails_entries_kept(world, call):
    prep(
        world,
        base=_base("### New: x\n- same\n- same\n"),
        **{"CHANGELOG.md": _cut("### New: x\n- same\n")},
    )
    code, last, out = call("check", "6.2.0")
    assert code == 1 and " leg=entries_kept " in last
    assert "same" in _leg_line(out, "entries_kept")


def test_both_duplicate_lines_kept_passes_entries_kept(world, call):
    prep(
        world,
        base=_base("### New: x\n- same\n- same\n"),
        **{"CHANGELOG.md": _cut("### New: x\n- same\n- same\n")},
    )
    assert _legs_in(call("check", "6.2.0")[2])["entries_kept"] == "pass"


def test_an_unlabelled_heading_under_unreleased_fails_entries_kept(world, call):
    entries = "### Added: x\n- kept entry\n"
    prep(world, base=_base(entries), **{"CHANGELOG.md": _cut(entries)})
    code, last, out = call("check", "6.2.0")
    assert code == 1 and " leg=entries_kept " in last
    assert "### Added: x" in _leg_line(out, "entries_kept")


LOWER = [
    "[short-id]",
    "[major-release/minor-release/patch-release]",
    "[feature-category]",
    "[path/to/source/document.md]",
    "[source_type]",
    "[path/to/related/doc.md]",
    "[protocol]",
]


@pytest.mark.parametrize("token", LOWER)
def test_the_notes_leg_flags_lowercase_template_placeholders(token, world, call):
    line = f'  type: "{token}"'
    prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
    code, last, out = call("check", "6.2.0")
    assert code == 1 and " leg=notes " in last
    assert f"docs/releases/v6.2.0.md:2: {line.strip()}" in out


@pytest.mark.parametrize(
    "line",
    [
        "Run `superclaude install [--apply]` now.",  # a real line of v6.1.0.md
        "- [x] done",
        "- [ ] open",
        "See [text](docs/x.md), [the guide][ref] and [ref]: https://x.test.",
        "A subscript such as table[key] is not a placeholder.",
        "An empty list: autogen_source: []",
    ],
)
def test_the_notes_leg_accepts_lowercase_brackets_that_are_not_placeholders(
    line, world, call
):
    prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
    assert _legs_in(call("check", "6.2.0")[2])["notes"] == "pass"


REAL_NOTES = sorted((ROOT / "docs" / "releases").glob("v*.md"))
TEMPLATE = (
    ROOT / "src" / "superclaude" / "templates" / "workflow" / "changelog_template.md"
)


def test_there_are_real_release_notes_to_check():
    assert REAL_NOTES, (
        "docs/releases holds no v*.md file, so the loop below proves nothing"
    )


@pytest.mark.parametrize("path", REAL_NOTES, ids=lambda path: path.name)
def test_every_real_release_note_passes_the_notes_leg(path, world, call):
    prep(world, **{"docs/releases/v6.2.0.md": path.read_text(encoding="utf-8")})
    code, last, out = call("check", "6.2.0")
    assert _legs_in(out)["notes"] == "pass", out


def test_the_repository_changelog_template_fails_the_notes_leg(world, call):
    prep(world, **{"docs/releases/v6.2.0.md": TEMPLATE.read_text(encoding="utf-8")})
    code, last, _ = call("check", "6.2.0")
    assert code == 1 and " leg=notes " in last


@pytest.mark.parametrize("token", LOWER)
def test_each_lowercase_placeholder_line_of_the_real_template_fails_the_notes_leg(
    token, world, call
):
    lines = [
        line
        for line in TEMPLATE.read_text(encoding="utf-8").splitlines()
        if token in line
    ]
    assert lines, f"{token} is no longer in the template; update LOWER"
    for line in lines:
        prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
        assert _legs_in(call("check", "6.2.0")[2])["notes"] == "fail", line


# the writer (scripts/release_prep_write.py) on a real repository: see conftest `writer_repo`


def _writer_prep(w):
    """The whole prep: the writer's edit, the notes (the one hand edit), the prep commit."""
    assert w.run("edit", "6.2.0") == 0
    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
    assert w.run("commit", "6.2.0", "--base", w.base) == 0


def _writer_state(w):
    return (
        w.git("rev-parse", "HEAD"),
        w.git("status", "--porcelain"),
        [
            (w.repo / path).read_bytes()
            for path in (*rp.PREP_PATHS, rp._notes_path("6.2.0"))
        ],
    )


def test_writer_twice_passes_prep_check(writer_repo):
    w = writer_repo
    _writer_prep(w)
    assert rp.main(["check", "6.2.0", "--base", w.base]) == 0  # all nine legs
    changelog = (w.repo / "CHANGELOG.md").read_text(encoding="utf-8")
    assert (
        changelog.count("Read the [6.2.0 release notes](docs/releases/v6.2.0.md).") == 1
    )
    assert changelog.count("- an entry") == 2
    done = _writer_state(w)
    _writer_prep(w)  # a rerun after a stop changes nothing that is done
    assert _writer_state(w) == done


def test_writer_edit_refuses_the_origin_before_it_reads_tags(writer_repo, monkeypatch):
    w = writer_repo
    before = _edit_files(w)
    monkeypatch.setattr(rp, "_origin", lambda: None)
    monkeypatch.setattr(rp, "_tags", lambda: pytest.fail("the tags were read"))
    assert w.run("edit", "6.2.0") == 1
    assert _edit_files(w) == before


@pytest.mark.parametrize(
    "path, text",
    [
        ("CHANGELOG.md", "# Changelog\n\n## [Unreleased]\n\n## [6.1.0] - x\n- old\n"),
        ("src/superclaude/__init__.py", "# no version here\n"),
    ],
)
def test_writer_edit_refusal_leaves_the_version_files(writer_repo, path, text):
    w = writer_repo
    w.put(path, text)
    before = _edit_files(w)
    assert w.run("edit", "6.2.0") == 1
    assert _edit_files(w) == before


def _edit_files(w):
    return [(w.repo / path).read_bytes() for path in rp.PREP_PATHS]


def test_writer_prep_commit_stays_in_scope(writer_repo):
    w = writer_repo
    assert w.run("edit", "6.2.0") == 0
    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
    w.put(".dev/tasks/x/x.md", "task\n")
    w.git("add", ".dev/tasks")
    assert w.run("commit", "6.2.0", "--base", w.base) == 0
    committed = set(w.git("show", "--name-only", "--format=", "HEAD").split())
    assert committed == {*rp.PREP_PATHS, "docs/releases/v6.2.0.md"}
    assert w.git("diff", "--cached", "--name-only").split() == [".dev/tasks/x/x.md"]


def test_writer_stops_on_a_hook_error_and_on_a_hook_that_changes_files(
    writer_repo, capfd
):
    w = writer_repo
    assert w.run("edit", "6.2.0") == 0
    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
    head = w.git("rev-parse", "HEAD")
    hook = w.repo / ".git" / "hooks" / "pre-commit"
    hook.write_text("#!/bin/sh\necho hook said no >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    assert w.run("commit", "6.2.0", "--base", w.base) == 1  # git's own error stops it
    assert w.git("rev-parse", "HEAD") == head
    err = capfd.readouterr().err
    assert "hook said no" in err and "git commit failed" in err
    hook.write_text("#!/bin/sh\necho hooked > docs/hooked.md\n", encoding="utf-8")
    assert w.run("commit", "6.2.0", "--base", w.base) == 1  # a hook wrote a file
    assert "a hook changed files" in capfd.readouterr().err
    hook.unlink()
    assert (
        w.run("commit", "6.2.0", "--base", w.base) == 1
    )  # a rerun stops on that file too
    assert "a hook changed files" in capfd.readouterr().err
