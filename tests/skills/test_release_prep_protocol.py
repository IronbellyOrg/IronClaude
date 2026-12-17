"""Pins for the sc-release-prep-protocol skill: its shape, its order and its call rules."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
FOLDER = ROOT / "src" / "superclaude" / "skills" / "sc-release-prep-protocol"
SKILL = FOLDER / "SKILL.md"
TEXT = SKILL.read_text(encoding="utf-8")
FIVE_PATHS = (
    "pyproject.toml",
    "src/superclaude/__init__.py",
    "CHANGELOG.md",
    "docs/releases/vX.Y.Z.md",
    "src/superclaude/cli/install_retired_data.py",
)


def section(name: str) -> str:
    found = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", TEXT, re.S | re.M)
    assert found, f"no section {name}"
    return found.group(1)


def frontmatter() -> dict:
    head = TEXT.split("---\n", 2)[1]
    return dict(
        (key.strip(), val.strip().strip('"'))
        for key, _, val in (
            line.partition(":") for line in head.splitlines() if ":" in line
        )
    )


def test_frontmatter_name_and_tools():
    meta = frontmatter()
    assert meta["name"] == "sc:release-prep-protocol"
    assert meta["description"]
    assert meta["allowed-tools"] == "Read, Write, Edit, Bash, Skill"


def test_required_sections_exist():
    for name in (
        "Repository and GitHub call rules",
        "Waves",
        "Return contract",
        "Error handling",
        "Will Do",
        "Will Not Do",
    ):
        assert section(name).strip()


def test_the_stop_codes_of_the_error_table_equal_those_in_the_text():
    code = re.compile(r"E-[A-Z]+(?:-[A-Z]+)*")
    in_table = set(code.findall(section("Error handling")))
    elsewhere = set(code.findall(TEXT.replace(section("Error handling"), "")))
    assert in_table == {
        "E-NO-SCRIPT",
        "E-NO-ORIGIN",
        "E-GH-AUTH",
        "E-CHECK",
        "E-NO-LINE",
        "E-COMMIT",
        "E-SUBMIT",
        "E-BAD-ARGS",
        "E-SYNC",
        "E-PROTECT",
        "E-DOCS-COMMIT",
    }
    assert elsewhere == in_table  # the text uses every code of the table and no other


def test_check_runs_before_commit():
    lines = TEXT.splitlines()
    check = next(i for i, ln in enumerate(lines) if "release_prep.py check" in ln)
    stage = next(i for i, ln in enumerate(lines) if "`git add " in ln)
    commit = next(i for i, ln in enumerate(lines) if "`git commit " in ln)
    assert check < stage < commit


def test_the_check_runs_again_after_staging_and_before_the_commit():
    # the first check runs before anything is staged, so only a second check can catch a stray staged path
    lines = TEXT.splitlines()
    stage = next(i for i, ln in enumerate(lines) if "`git add " in ln)
    commit = next(i for i, ln in enumerate(lines) if "`git commit " in ln)
    between = lines[stage + 1 : commit]
    assert any("release_prep.py check" in ln and "staged" in ln for ln in between)


def test_the_stage_line_names_the_five_paths_and_the_commit_line_the_fixed_title():
    stage = next(ln for ln in TEXT.splitlines() if "`git add " in ln)
    assert all(path in stage for path in FIVE_PATHS)
    assert 'git commit -m "chore(release): prepare X.Y.Z"' in TEXT


def test_the_text_names_the_stop_sentence():
    assert "Prep stops here" in section("Waves")


def test_the_no_version_bullet_of_wave_1_shows_the_facts_and_says_the_owner_types_the_version():
    found = [
        ln
        for ln in section("Waves").splitlines()
        if ln.strip().startswith("- With no version the script printed facts")
    ]
    assert len(found) == 1
    for phrase in (
        "Show those lines",
        "at most one version",
        "Step 1",
        "the owner types the version",
    ):
        assert phrase in found[0], phrase


def test_the_call_rules_say_the_lines_above_the_last_line_are_evidence_to_show_the_owner():
    rules = section("Repository and GitHub call rules")
    assert "The lines above it are evidence" in rules
    assert "show them to the owner" in rules


def test_will_not_do_says_the_skill_does_not_choose_the_version_and_the_owner_types_it():
    found = [
        ln
        for ln in section("Will Not Do").splitlines()
        if ln.startswith("- Choose the version for the owner")
    ]
    assert len(found) == 1
    assert "Step 1 rule of the page" in found[0]
    assert "the owner types it" in found[0]


def test_the_only_slash_commands_in_the_waves_are_pr_submit_and_release_prep():
    assert set(re.findall(r"`(/sc:[a-z-]+)", section("Waves"))) == {"/sc:pr-submit"}
    assert set(re.findall(r"/sc:[a-z-]+", section("Waves"))) <= {
        "/sc:pr-submit",
        "/sc:release-prep",
    }


def test_no_real_branch_name_and_no_other_source_path():
    # the role words (development, staging, release) and the function name main are allowed
    for name in ("integration", "master"):
        assert not re.search(rf"\b{name}\b", TEXT), name
    # two of the five edited files start with the source prefix; no other path may
    paths = set(re.findall(r"src/superclaude/[\w./-]*", TEXT))
    assert paths == {
        "src/superclaude/__init__.py",
        "src/superclaude/cli/install_retired_data.py",
    }


def test_no_em_or_en_dash():
    assert "—" not in TEXT and "–" not in TEXT


def test_the_skill_never_pushes_merges_or_posts_by_itself():
    will_not = section("Will Not Do")
    assert "Push, merge, tag, approve or use `--admin`" in will_not
    assert "Post to GitHub except through pr-submit" in will_not
    assert not re.search(r"\bgit\s+(push|merge|tag)\b|\bgh\s+(pr|api)\b", TEXT)


@pytest.mark.parametrize(
    "word",
    [
        "REFUSED",
        "PREP_PR_OPEN",
        "PROPOSED",
        "PREP_IN_PROGRESS",
        "PREP_PR_MERGED",
        "CHECK_FAILED",
    ],
)
def test_the_waves_route_by_the_words_of_the_script(word):
    assert word in section("Waves") + section("Error handling")


def test_wave_1_stops_a_no_version_run_whatever_the_state_word():
    wave1 = next(ln for ln in section("Waves").splitlines() if "**Wave 1," in ln)
    assert (
        "With no version given, print the line and stop whatever its word is" in wave1
    )
    assert "`PREP_IN_PROGRESS`: go to Wave 2" in wave1  # only after the version rule


def test_wave_1_forwards_the_owner_pr_number_and_wave_4_prefers_it():
    waves = section("Waves")
    wave1 = next(ln for ln in waves.splitlines() if "**Wave 1," in ln)
    wave4 = next(ln for ln in waves.splitlines() if "**Wave 4," in ln)
    assert "with `--pr <n>` when the owner typed" in wave1
    assert "the number the owner typed, else the number `propose` printed" in wave4
