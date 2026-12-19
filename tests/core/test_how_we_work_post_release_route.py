"""The routing guide says post-release is the repair and the engine behind the prep run (issue 1374).

The six case S13 phrases stay pinned by test_how_we_work_routing_table.py and
tests/recommend/test_routing_refresh.py; this file pins what changed around them.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE = ROOT / "src/superclaude/core/HOW-WE-WORK.md"
PLUGIN_COPY = ROOT / "plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md"
TEXT = GUIDE.read_text(encoding="utf-8")

S13_PHRASES = (
    "<existing release tag>",
    "supplied output",
    "tagged commit",
    "consolidated-plan gate",
    "separate outward-action approval",
    "never fabricated success",
)


def _row(start: str) -> str:
    (row,) = [ln for ln in TEXT.splitlines() if ln.startswith(start)]
    return row


def test_no_line_routes_a_person_to_post_release_after_release():
    for old in (
        "which runs before `/sc:post-release`",
        "then `/sc:post-release`",
        "`/sc:post-release` follows the tag",
        "Tagged-release follow-through",
        "shipped tagged-release docs",
    ):
        assert old not in TEXT, old


def test_the_docs_row_makes_post_release_the_repair_and_prep_the_normal_caller():
    row = _row("| Docs repair after a tag |")
    assert "`/sc:post-release <existing-tag>`" in row
    assert "only as the repair" in row
    assert "`/sc:release-prep` runs the docs update itself" in row


def test_the_order_rows_name_prep_testing_release_and_no_post_release_step():
    prep = _row("| `/sc:release-prep` |")
    assert "runs the docs update itself" in prep and "second commit" in prep
    assert "then `/sc:post-release`" not in prep
    release = _row("| `/sc:release` |")
    assert "ends with `next: none`" in release and "no docs step" in release
    testing = _row("| `/sc:release-testing` |")
    assert "`/sc:post-release`" not in testing
    candidate = _row("| Release candidate testing |")
    assert "which ends with `next: none`" in candidate


def test_the_post_release_route_row_keeps_the_six_s13_phrases_and_names_the_repair_role():
    row = _row("| post-release |")
    for phrase in S13_PHRASES:
        assert phrase in row, phrase
    assert "run by release prep before the merge" in row and "repair" in row


def test_the_plugin_copy_is_a_byte_copy():
    """Regression guard: passes on the unchanged text too; the copy rule of the project CLAUDE.md."""
    assert PLUGIN_COPY.read_bytes() == GUIDE.read_bytes()
