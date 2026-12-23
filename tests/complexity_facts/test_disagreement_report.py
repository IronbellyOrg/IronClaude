"""The counts in the rating-disagreement report add up (issue 1630)."""

from pathlib import Path

REPORT = (
    Path(__file__).resolve().parents[2]
    / "docs/reference/complexity-rating-disagreement-diagnosis.md"
)
UNKNOWN = "no supported cause: unknown"
CLASSES = {
    "input gaps",
    "evidence missed",
    "scope changes",
    "count versus judgment",
    "aggregation",
    "bad original ratings",
    "reference disputes",
    "supported cause",
    UNKNOWN,
}
STAGES = ("At filing", "At claim")


def _rows(heading):
    """Body rows of the first table under a `## heading` or `### heading`."""
    text = REPORT.read_text(encoding="utf-8")
    section = text.split(f"# {heading}\n", 1)[1].split("\n#", 1)[0]
    lines = section[section.index("\n|") + 1 :].split("\n")
    end = next(
        (i for i, line in enumerate(lines) if not line.startswith("|")), len(lines)
    )
    return [[c.strip() for c in line.strip("|").split("|")] for line in lines[2:end]]


def test_sections_and_reference_statement():
    text = REPORT.read_text(encoding="utf-8")
    for heading in ("Denominators", "Classification", "Contrary examples", "Unknowns"):
        assert f"\n## {heading}\n" in text
    assert "AI-assisted references under human oversight" in text


def test_denominators_add_up():
    counts = {row[0]: [int(c) for c in row[1:]] for row in _rows("Denominators")}
    for stage in range(len(STAGES)):
        value = {name: row[stage] for name, row in counts.items()}
        assert (
            value["Verified"] + value["Unresolved or missing reference"]
            == value["Assigned eligible"]
        )
        assert (
            value["Compared"] + value["Verified, no usable rating"] == value["Verified"]
        )
        assert value["Disagreeing"] <= value["Compared"]


def test_quoted_figures_match_the_denominators():
    counts = {row[0]: [int(c) for c in row[1:]] for row in _rows("Denominators")}
    text = REPORT.read_text(encoding="utf-8")
    over = dict(
        zip(
            ("All assigned eligible", "Verified", "Compared"),
            (counts["Assigned eligible"], counts["Verified"], counts["Compared"]),
            strict=True,
        )
    )
    for name, totals in over.items():
        pairs = zip(counts["Disagreeing"], totals, strict=True)
        cells = " | ".join(f"{d} of {t}" for d, t in pairs)
        assert f"| {name} | {cells} |" in text
    for stage, bad, total in zip(
        STAGES, counts["Disagreeing"], counts["Compared"], strict=True
    ):
        assert f"**{stage}**, {bad} of {total} ratings are wrong" in text
    for row in _rows("Two simple baselines"):
        for column, stage in ((1, 0), (4, 1)):
            assert sum(map(int, row[column : column + 3])) == counts["Compared"][stage]


def test_each_disagreement_has_one_class_and_evidence():
    disagreeing = {row[0]: [int(c) for c in row[1:]] for row in _rows("Denominators")}[
        "Disagreeing"
    ]
    for stage, total in zip(STAGES, disagreeing, strict=True):
        rows = _rows(stage)
        assert {row[0] for row in rows} <= CLASSES
        assert len({row[0] for row in rows}) == len(rows)
        assert sum(int(row[1]) for row in rows) == total
        assert all(row[2] for row in rows if row[0] != UNKNOWN)
