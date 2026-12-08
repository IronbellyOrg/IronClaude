"""Tests of the proposal generator and its machine check: the readers on small markdown, then the committed proposal."""
from pathlib import Path

import pytest

from tools import findings_figures as ff
from tools import proposal_figures as pf
from tools import table as tb

ESTIMATION = Path(__file__).resolve().parents[1]
PROPOSAL = ESTIMATION / pf.PROPOSAL
TEMPLATE = Path(__file__).resolve().parent / pf.TEMPLATE
EVIDENCE_PRESENT = all((ESTIMATION / rel).is_file() for rel in pf.EVIDENCE_FILES) and PROPOSAL.is_file()
FLOORS = [5, 10, 15]

SAMPLE = """# Title

## One

Intro line.

- Alpha: 3. n 3; source a.md; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.
  - nested bullet
- Beta: 9.

### Sub

Source: `a.md`, a table.

| Class | n | Thin status of n (floors 5, 10 and 15) |
| --- | --- | --- |
| x | 3 | thin at 5, 10, 15 |
| y | 20 | not thin |

## Two

- Alpha: other section.
"""


def doc():
    return pf.Doc(SAMPLE, "sample.md")


# ---- the readers ----

def test_span_finds_a_section_by_nested_headings_and_stops_at_the_next_heading_of_its_level():
    d = doc()
    lo, hi = d.span("One", "Sub")
    assert d.lines[lo:hi][0] == "" and "| x | 3 |" in "\n".join(d.lines[lo:hi]) and "Two" not in "\n".join(d.lines[lo:hi])
    with pytest.raises(pf.ProposalError, match="not found"):
        d.span("One", "Missing")


def test_bullet_returns_the_one_bullet_of_the_section_without_its_dash_and_refuses_zero_or_two():
    d = doc()
    assert d.bullet("One", prefix="Alpha").startswith("Alpha: 3.")
    assert d.bullet("Two", prefix="Alpha") == "Alpha: other section."
    with pytest.raises(pf.ProposalError, match="0 bullets"):
        d.bullet("One", prefix="Gamma")
    with pytest.raises(pf.ProposalError, match="2 bullets"):
        d.bullet(prefix="Alpha")


def test_table_is_selected_by_its_header_cells_and_keeps_its_source_line():
    t = doc().table("One", header=["Class", "n"])
    assert t["rows"] == [["x", "3", "thin at 5, 10, 15"], ["y", "20", "not thin"]]
    assert t["source"] == "Source: `a.md`, a table."
    text = pf.table_text(t)
    assert text.splitlines()[0].startswith("Source:") and "| y | 20 | not thin |" in text
    with pytest.raises(pf.ProposalError, match="0 tables"):
        doc().table("One", header=["Nothing"])


def test_status_column_accepts_the_floors_and_refuses_a_status_that_does_not_follow_from_n():
    t = doc().table("One", header=["Class"])
    pf.status_column(t, "n", "Thin status of n (floors 5, 10 and 15)", FLOORS)
    t["rows"][0][2] = "not thin"
    with pytest.raises(pf.ProposalError, match="the evidence prints 'not thin' beside n 3"):
        pf.status_column(t, "n", "Thin status of n (floors 5, 10 and 15)", FLOORS)


def test_annotation_is_the_form_of_the_evidence_and_follows_table_flag():
    assert pf.annotation(7, "x.md", FLOORS) == "n 7; source x.md; thin status at the floors 5, 10 and 15: thin at 10, 15."
    assert ff.ANNOTATION.fullmatch(pf.annotation(2, "x.md", FLOORS))
    assert pf.annotation(2, "x.md", FLOORS).endswith(": n only.")
    assert pf.annotation(15, "x.md", FLOORS).endswith(": not thin.")


def test_nest_indents_bullets_only():
    assert pf.nest("- a\n- b") == "  - a\n  - b"


def test_band_note_says_overlap_when_the_values_overlap():
    simple = "Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; source d.jsonl; thin status at the floors 5, 10 and 15: thin at 15."
    medium = "Recorded medium: 3 distinct values, 6, 8, 12 hours. n 19; source d.jsonl; thin status at the floors 5, 10 and 15: not thin."
    assert "do not overlap" in pf.band_note(simple, medium)
    overlapping = medium.replace("6, 8, 12", "3, 8, 12")
    assert "overlap, so no band" in pf.band_note(simple, overlapping)


def test_ratio_note_names_a_ratio_below_one_and_whether_every_ratio_is_thin():
    below = {"ratio": "0.669", "small": 3}
    above = {"ratio": "3.445", "small": 6}
    none = {"ratio": "n only", "small": 1}
    assert "below one" in pf.ratio_note([below, above, none], FLOORS)
    assert "above one" in pf.ratio_note([above], FLOORS)
    assert "thin at the highest floor" in pf.ratio_note([below], FLOORS)
    assert "Some ratios reach the highest floor" in pf.ratio_note([{"ratio": "2.000", "small": 20}], FLOORS)
    assert pf.ratio_note([none], FLOORS).startswith("No step ratio")


def test_thin_status_of_every_n_in_the_class_tables_follows_table_flag():
    for n, expected in [(0, "n only"), (2, "n only"), (3, "thin at 5, 10, 15"), (4, "thin at 5, 10, 15"), (5, "thin at 10, 15"),
                        (9, "thin at 10, 15"), (10, "thin at 15"), (14, "thin at 15"), (15, "not thin")]:
        assert tb.flag(n, FLOORS) == expected
    rows = [{"class": "A / b", "figure": "elapsed hours at close", "n": n, "p50": "1.000", "p75": "2.000", "lower": "-", "n_lower": None,
             "ratio": "-", "small": n, "thin": tb.flag(n, FLOORS)} for n in (2, 3, 5, 10, 15)]
    lines = pf.class_table(rows, FLOORS, ("elapsed hours at close",)).splitlines()[2:]
    assert [row.split(" | ")[3] for row in lines] == ["n only", "thin at 5, 10, 15", "thin at 10, 15", "thin at 15", "not thin"]


# ---- the check, on the committed proposal ----

needs_evidence = pytest.mark.skipif(not EVIDENCE_PRESENT, reason="evidence or proposal not generated yet")


@pytest.fixture(scope="module")
def live():
    figures = pf.compute(ESTIMATION)
    template = TEMPLATE.read_text(encoding="utf-8")
    return figures, template, PROPOSAL.read_text(encoding="utf-8")


@needs_evidence
def test_the_committed_proposal_passes_the_machine_check_and_equals_a_fresh_render(live):
    figures, template, text = live
    assert pf.check(text, figures, template, ESTIMATION) == []
    assert pf.render(figures, template) == text
    assert pf.render(figures, template) == pf.render(pf.compute(ESTIMATION), template)  # two renders are byte-identical


@needs_evidence
def test_the_template_holds_no_digit_outside_a_label_or_a_placeholder(live):
    figures, template, _ = live
    assert pf.template_problems(template, figures["meta"]) == []
    assert pf.template_problems(template + "\nThe class took 12 hours.\n", figures["meta"]) == ["digit typed in the template: 12"]


@needs_evidence
def test_a_typed_number_without_n_source_and_status_fails(live):
    figures, template, text = live
    problems = pf.check(text + "\n- The median took 7.77 hours.\n", figures, template, ESTIMATION)
    assert any("number not in the three evidence files or the policy: 7.77" in p for p in problems)
    assert any("has no n, source and thin status" in p for p in problems)


@needs_evidence
def test_a_figure_copied_from_the_evidence_but_without_its_annotation_fails(live):
    figures, template, text = live
    problems = pf.check(text + "\n- Records of public repositories: 55.\n", figures, template, ESTIMATION)
    assert any("figure 55 has no n, source and thin status" in p for p in problems)


@needs_evidence
def test_a_thin_status_that_does_not_follow_from_n_fails(live):
    figures, template, text = live
    wrong = "n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin."
    problems = pf.check(text + f"\n- Seven records: 7. {wrong}\n", figures, template, ESTIMATION)
    assert any("thin status 'not thin' does not follow from n 7" in p for p in problems)


@needs_evidence
def test_a_wrong_listed_hash_fails_and_names_the_file(live):
    figures, template, text = live
    digest = pf.file_hash(ESTIMATION / "dataset" / pf.SNAPSHOT / "table.json")
    problems = pf.check(text.replace(digest, "0" * 64), figures, template, ESTIMATION)
    assert any("the SHA-256 listed for dataset/4ee616f7a807/table.json is not the hash of the file" in p for p in problems)


@needs_evidence
def test_the_listed_hashes_equal_the_hashes_of_the_files(live):
    _, _, text = live
    import hashlib
    for name in pf.SNAPSHOT_FILES:
        digest = hashlib.sha256((ESTIMATION / "dataset" / pf.SNAPSHOT / name).read_bytes()).hexdigest()
        assert f"| `dataset/{pf.SNAPSHOT}/{name}` | {digest} |" in text
    for name in pf.QUOTED_DOCS:
        assert f"| `{name}` | {pf.file_hash(ESTIMATION / name)} |" in text


@needs_evidence
def test_a_missing_decision_entry_or_answer_line_fails(live):
    figures, template, text = live
    gone = text.replace("### O-13: ", "### O-13 removed: ")
    assert "no entry for O-13" in pf.check(gone, figures, template, ESTIMATION)
    one = text.replace("  - Relabel its value:", "Relabel its value:")
    assert "O-14: fewer than two answer lines" in pf.check(one, figures, template, ESTIMATION)


@needs_evidence
def test_every_decision_has_the_five_lines_and_a_recommendation_that_is_labelled(live):
    _, _, text = live
    assert pf.decision_problems(text) == []
    for ident in pf.OWNER_DECISIONS + pf.ADDED_DECISIONS:
        assert f"\n### {ident}: " in text
    bare = text.replace("- Recommendation: Needs Clay. The data of this phase does not inform the choice, so none is given.",
                        "- Recommendation: Use the value six.", 1)
    assert any("neither 'Needs Clay' nor that it is a recommendation" in p for p in pf.decision_problems(bare))


@needs_evidence
def test_form_faults_fail(live):
    figures, template, text = live
    assert "an em dash" in pf.check(text + "\nA line — with a dash.\n", figures, template, ESTIMATION)
    assert "trailing spaces" in pf.check(text.replace("\n## How to approve", " \n## How to approve"), figures, template, ESTIMATION)
    assert "no line 'version: 1'" in pf.check(text.replace("\nversion: 1\n", "\n"), figures, template, ESTIMATION)
    assert any("last section does not name" in p for p in pf.check(text.replace(pf.STORY_FILE, "x.md"), figures, template, ESTIMATION))
    assert "an unfilled placeholder" in pf.check(text + "\n{{x}}\n", figures, template, ESTIMATION)


@needs_evidence
def test_the_two_required_sections_and_the_done_next_table_exist(live):
    _, _, text = live
    assert "\n## How projected time varies with complexity\n" in text
    assert "\n## Standard allowance for human replies, interruptions and downtime\n" in text
    first = text.split("\n## ")[1]  # the first section after the title block
    assert first.startswith("What is done and what is next")
    assert "| Item | State | What it means |" in first and "| DONE" in first and "| NEXT" in first


@needs_evidence
def test_the_last_section_names_the_pull_request_the_story_file_the_snapshot_and_the_version(live):
    _, _, text = live
    closing = text.split("\n## ")[-1]
    assert closing.startswith("How to approve")
    for needle in ("pull request", pf.STORY_FILE, pf.SNAPSHOT, "version 1", "second planning run", "needs a new version"):
        assert needle.lower() in closing.lower()
    assert (ESTIMATION.parents[1] / pf.STORY_FILE).is_file()  # the story file named there exists


def test_render_refuses_an_unknown_placeholder():
    with pytest.raises(pf.ProposalError, match="placeholders without a figure"):
        pf.render({"text": {"a": "1"}}, "x {{a}} {{b}}")
