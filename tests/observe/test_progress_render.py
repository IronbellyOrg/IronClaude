"""The band line builders (issue 1099, Task 14): the three mock-ups of section 5 of
``.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md``, cell for cell,
in unicode and in ASCII mode, and the state rules."""

from __future__ import annotations

import re

import pytest
from rich.cells import cell_len

from superclaude.cli.observe.render import (
    BAND_REASON_WORDS,
    band_lines,
    band_project_line,
    band_worktree_line,
)
from superclaude.cli.observe.terminal import GLYPHS, glyph, resolve_policy
from superclaude.cli.observe.view import ProgressBand, ProjectRow, WorktreeRow


def policy(width: int, ascii_mode: bool = True):
    return resolve_policy({}, "utf-8", {"ascii": True} if ascii_mode else {}, width, 40)


def project(**over) -> ProjectRow:
    data = dict(
        active=3,
        unknown=0,
        omitted=0,
        partial=False,
        done=5,
        total=10,
        open=5,
        blocked=1,
        known=3,
        known_of=3,
        awaiting_final=0,
    )
    data.update(over)
    return ProjectRow(**data)


def row(key: str, **over) -> WorktreeRow:
    data = dict(
        key=key,
        label=key,
        active=True,
        stage_word="implement",
        stage_index=2,
        stage_of=3,
        basis="ledger+plan",
        reason=None,
        done=3,
        total=5,
        blocked=0,
        retries=0,
        last_change_at=None,
        last_change_age_seconds=None,
        packages=1,
        milestones=None,
        measurable=True,
    )
    data.update(over)
    return WorktreeRow(**data)


def band(project_row: ProjectRow, rows, **over) -> ProgressBand:
    data = dict(age_seconds=40, stale=False, coverage="complete")
    data.update(over)
    return ProgressBand(project=project_row, rows=tuple(rows), **data)


def uni(text: str) -> str:
    """The unicode form of an ASCII mock-up: only the cells inside ``[...]`` change."""
    return re.sub(
        r"\[([#-]+)\]",
        lambda m: (
            "["
            + m.group(1)
            .replace("#", GLYPHS["block"][0])
            .replace("-", GLYPHS["bar_empty"][0])
            + "]"
        ),
        text,
    )


SPEC = dict(
    stage_index=1,
    done=None,
    total=None,
    milestones=(2, 4),
    packages=0,  # milestones speak only while no plan is bound
    basis="artifact-presence",
    stage_word=None,
)

# The mock-ups, with the two-cell indent of a worktree row; the documents' own indent of the
# mock-up block is dropped.
MOCKS = {
    80: (
        band(
            project(),
            [
                row("issue-1374"),
                row("issue-1099", **SPEC),
                row("issue-hidden"),
            ],
        ),
        3,
        [
            "PROJECT 3 active  [#####-----]  5/10 tasks  open 5  blocked 1  +1 more",
            "  issue-1374              stage 2/3      [######----]   3/5 tasks",
            "  issue-1099              stage 1/3      [#####-----]   2/4 milestones",
        ],
    ),
    116: (
        band(
            project(active=2, unknown=1, partial=True, known=2, known_of=3),
            [
                row(
                    "issue-1374",
                    blocked=1,
                    retries=1,
                    last_change_age_seconds=1200,
                ),
                row(
                    "issue-1301",
                    active=None,
                    done=None,
                    total=None,
                    reason="plan-changed",
                ),
            ],
        ),
        3,
        [
            "PROJECT 2 active +?  [#######-------]  5/10 known tasks  open 5  blocked 1  known 2/3  awaiting final 0  age 40s",
            "  issue-1374              stage 2/3      [########------]   3/5 tasks    1 blocked  retries 1  20m",
            "  issue-1301              stage 2/3      plan changed",
        ],
    ),
    160: (
        band(
            project(active=2, unknown=1, partial=True, known=2, known_of=3),
            [
                row(
                    "issue-1374 +2 pkgs",
                    blocked=1,
                    retries=1,
                    last_change_age_seconds=1200,
                ),
                row("issue-1099", **SPEC),
            ],
        ),
        3,
        [
            "PROJECT 2 active +?  [##########----------]  5/10 known tasks  open 5  blocked 1  known 2/3  awaiting final 0  age 40s",
            "  issue-1374 +2 pkgs      stage 2/3      [############--------]   3/5 tasks    1 blocked  retries 1  last change 20m",
            "  issue-1099              stage 1/3 spec [##########----------]   2/4 milestones  basis artifact-presence",
        ],
    ),
}


@pytest.mark.parametrize("width", sorted(MOCKS))
@pytest.mark.parametrize("ascii_mode", [True, False], ids=["ascii", "unicode"])
def test_the_three_mockups_match_cell_for_cell(width, ascii_mode):
    progress_band, budget, expected = MOCKS[width]
    pol = policy(width, ascii_mode)

    lines = [ln.plain for ln in band_lines(progress_band, pol, budget, width)]

    assert lines == ([uni(t) for t in expected] if not ascii_mode else expected)
    assert all(cell_len(line) <= width for line in lines)


def test_the_unicode_and_ascii_bar_glyphs_come_from_the_glyph_table():
    assert GLYPHS["bar_empty"] == ("░", "-")
    assert glyph("bar_empty", policy(80, False)) == "░"
    assert glyph("bar_empty", policy(80, True)) == "-"
    assert glyph("block", policy(80, True)) == "#"


def test_filled_cells_are_the_floor_of_width_times_complete_over_total():
    pol = policy(80)
    for done, total, filled in (
        (1, 3, 3),
        (2, 3, 6),
        (0, 5, 0),
        (5, 5, 10),
        (9, 10, 9),
    ):
        text = band_worktree_line(row("a", done=done, total=total), pol).plain
        assert f"[{'#' * filled}{'-' * (10 - filled)}]" in text


def test_a_label_that_would_wrap_is_cut_to_one_line_inside_the_width():
    long = row("x" * 80)
    for width in (80, 116, 160):
        lines = band_lines(band(project(), [long]), policy(width), 2, width)
        assert len(lines) == 2
        assert all("\n" not in ln.plain and cell_len(ln.plain) <= width for ln in lines)
        assert ">" in lines[1].plain  # the house truncate glyph
        assert (
            "stage 2/3" in lines[1].plain
        )  # the stage and the fraction survive the cut


def test_a_known_reason_replaces_the_bar_and_the_counts_with_its_words():
    for reason, words in BAND_REASON_WORDS.items():
        text = band_worktree_line(
            row("a", done=None, total=None, reason=reason), policy(116)
        ).plain
        assert text.rstrip().endswith(words) and "[" not in text and "/5" not in text
    assert (
        "no evidence"
        in band_worktree_line(
            row("a", active=None, done=None, total=None, reason="no-evidence"),
            policy(80),
        ).plain
    )


def test_unknown_with_no_reason_shows_unknown_and_never_a_percent():
    text = band_worktree_line(
        row("a", active=None, done=None, total=None), policy(80)
    ).plain
    assert text.rstrip().endswith("unknown")
    for width in (80, 116, 160):
        for _, (progress_band, budget, _expected) in MOCKS.items():
            joined = "".join(
                ln.plain
                for ln in band_lines(progress_band, policy(width), budget, width)
            )
            assert "%" not in joined


def test_zero_active_worktrees_shows_0_active_and_no_bar_or_percent():
    line = band_project_line(
        band(project(active=0, done=0, total=0, open=0, blocked=0), []), policy(116)
    ).plain
    assert line.startswith("PROJECT 0 active") and "[" not in line and "%" not in line
    assert "known" not in line and "awaiting" not in line


def test_total_zero_with_active_worktrees_shows_the_count_and_divides_nothing():
    for width in (80, 116, 160):
        line = band_project_line(
            band(project(active=3, done=0, total=0, open=0, blocked=0), []),
            policy(width),
        ).plain
        assert line.startswith("PROJECT 3 active") and "[" not in line
        assert "%" not in line and "tasks" not in line


def test_stale_keeps_the_last_fraction_with_stale_beside_it():
    line = band_project_line(band(project(), [], stale=True), policy(80)).plain
    assert "5/10 tasks stale" in line


def test_the_budget_decides_the_lines_and_the_rest_shows_as_more_on_the_project_row():
    many = band(project(), [row(f"issue-{n}") for n in range(5)])
    pol = policy(116)
    assert band_lines(many, pol, 0, 116) == []
    assert band_lines(None, pol, 5, 116) == []
    only = band_lines(many, pol, 1, 116)
    assert len(only) == 1 and only[0].plain.endswith("+5 more")
    three = band_lines(many, pol, 3, 116)
    assert len(three) == 3 and three[0].plain.endswith("+3 more")
    assert [ln.plain.split()[0] for ln in three[1:]] == ["issue-0", "issue-1"]
    everything = band_lines(many, pol, 6, 116)
    assert len(everything) == 6 and "more" not in everything[0].plain


def test_a_narrow_width_cuts_the_tail_and_no_line_is_wider_than_the_width():
    signals = row("issue-1374", blocked=1, retries=1, last_change_age_seconds=1200)
    for width in (80, 90, 116, 130, 160, 200):
        lines = band_lines(band(project(), [signals]), policy(width), 2, width)
        assert all(cell_len(ln.plain) <= width for ln in lines)
    cut = band_lines(band(project(), [signals]), policy(116), 2, 70)
    assert all(cell_len(ln.plain) <= 70 for ln in cut)
    assert "3/5 tasks" in cut[1].plain  # the fraction comes before the signals


def test_file_derived_text_is_one_line_with_no_control_characters():
    odd = row(
        "a", label="bad\nlabel"
    )  # the view cleans labels; the builder never wraps
    lines = band_lines(band(project(), [odd]), policy(80), 2, 80)
    assert all("\n" not in ln.plain for ln in lines)


def test_a_project_row_that_does_not_fit_drops_context_pieces_but_keeps_more():
    wide = band(project(active=2, unknown=1, partial=True, known=2, known_of=3), [])
    pol = policy(116)
    full = band_project_line(wide, pol, 5, 200).plain
    assert full.endswith("age 40s  +5 more")
    for width in (full.index("  +5 more") - 1, 100, 85):
        text = band_project_line(wide, pol, 5, width).plain
        assert cell_len(text) <= width
        assert text.endswith("+5 more") and "5/10 known tasks" in text
    assert "age" not in band_project_line(wide, pol, 5, 100).plain  # the age goes first


@pytest.mark.parametrize("width", [80, 116, 160])
def test_a_bound_package_shows_its_tasks_even_with_brainstorm_milestones(width):
    both = row("a", milestones=(4, 4), done=3, total=5, blocked=1, retries=1)
    text = band_worktree_line(both, policy(width)).plain
    assert "3/5 tasks" in text and "milestones" not in text and " spec" not in text
    if width >= 116:
        assert "1 blocked" in text and "retries 1" in text


def test_a_bound_package_that_cannot_be_counted_shows_its_reason_not_milestones():
    stale = row("a", milestones=(4, 4), done=None, total=None, reason="plan-changed")
    text = band_worktree_line(stale, policy(116)).plain
    assert text.rstrip().endswith("plan changed") and "milestones" not in text
