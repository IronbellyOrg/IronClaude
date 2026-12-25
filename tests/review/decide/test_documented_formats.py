"""The file formats and card rules the skill's text gives are the ones the code checks.

`refs/stages.md` documents `legend-map.json`, `evidence.json` and the sensitivity result with one
example each; the part of `refs/roles/judge.md` above `## Comparison` is all the card writer
gets. Each name is compared with the code's own constant and each example goes to its real
checker. Invented text only.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from superclaude.cli.review.decide.pipeline import cards, claims, evidence, sensitivity
from superclaude.cli.review.decide.pipeline import legend as lg

SKILL = Path(__file__).parents[3] / "src/superclaude/skills/sc-decide-protocol"
STAGES = (SKILL / "refs/stages.md").read_text(encoding="utf-8")
# only this part of the judge's text reaches the card writer
CARD_RULES = " ".join(
    (SKILL / "refs/roles/judge.md")
    .read_text(encoding="utf-8")
    .split("## Comparison")[0]
    .split()
)


def section(title: str) -> str:
    """The text under `### title` of the stage notes, up to the next heading."""
    found = re.search(rf"(?ms)^### {re.escape(title)}\n(.*?)(?=^##|\Z)", STAGES)
    assert found, title
    return found[1]


def blocks(title: str) -> list[str]:
    """The fenced blocks of a section, in order, each ending with a line break."""
    return re.findall(r"(?ms)^```\w*\n(.*?^)```$", section(title))


# ---- the names in the text are the code's ----


def test_the_evidence_shape_names_every_field_the_check_knows():
    text = section("evidence.json")
    for name in (*evidence.REQUIRED, *evidence.OPTIONAL):
        assert f"`{name}`" in text, name
    shown = json.loads(blocks("evidence.json")[1])["entries"][0]
    assert set(shown) == set(evidence.REQUIRED)  # the example has every required field


def test_the_legend_shape_names_every_field_the_check_reads():
    shape = section("legend-map.json").split("\n\n")[0]  # the first paragraph
    for name in ("records", "record", "digest", "entries"):
        assert f'"{name}"' in shape, name
    for name in ("state_word", "legend_line", "label"):  # each row, and what it means
        assert f'"{name}"' in shape and f"`{name}`" in section("legend-map.json"), name
    assert "one of the seven labels" in " ".join(section("legend-map.json").split())
    assert len(lg.LABELS) == 7


def test_the_card_rules_name_the_kinds_the_none_fields_and_every_barred_word():
    for kind in cards.KINDS:
        assert f"`{kind}`" in CARD_RULES, kind
    for field in (*cards.NONE_FIELDS, *cards.NOT_OPEN_NONE):
        assert f"`{field}`" in CARD_RULES, field
    assert "begins with: " + ", ".join(cards.WORDS) + " (" in CARD_RULES
    assert "`none: <reason>`" in CARD_RULES
    # the values the check never reads as card text are named, so no writer drops them
    for field in (*claims.LABEL_FIELDS, *cards.FIXED):
        assert f"`{field}`" in CARD_RULES, field
    for label in lg.OWNER_LABELS:
        assert f"`{label}`" in CARD_RULES, label
    # the two points where the text and the gate used to disagree
    assert "with the dependency's id, its text and the label `Inference`" in CARD_RULES
    assert (
        "only when every premise of the card carries one of the first three labels"
        in (CARD_RULES)
    )


def test_the_stage_notes_name_the_claim_commands_and_where_a_card_is_saved():
    running = STAGES.split("## Running the pipeline")[1].split("\n## ")[0]
    for said in ("claims extract", "claims brief", "claims check", "cards/<id>.json"):
        assert said in running, said


# ---- each example passes its real checker ----


def test_the_legend_example_passes_the_legend_check(tmp_path):
    record, example = blocks("legend-map.json")
    data = json.loads(example)
    path = tmp_path / data["records"][0]["record"]
    path.parent.mkdir(parents=True)
    path.write_text(record, encoding="utf-8")
    maps, rejected = lg.check_legend(data, tmp_path)
    assert rejected == []
    assert maps == {path.resolve(): {"DONE": "Owner ruling"}}


def test_the_evidence_example_passes_the_evidence_check(tmp_path):
    saved, example = blocks("evidence.json")
    data = json.loads(example)
    entry = data["entries"][0]
    path = tmp_path / entry["snapshot"]
    path.parent.mkdir(parents=True)
    path.write_text(saved, encoding="utf-8")
    request = {
        "sources": [entry["source"], data["searched"][0]["source"]],
        "decisions": [{"id": entry["questions"][0], "source_refs": []}],
    }
    kept, uncovered = evidence.check(tmp_path, request, data)
    assert kept["entries"] == [entry] and kept["dropped"] == []
    assert uncovered == []


def test_the_sensitivity_example_passes_the_sensitivity_check():
    shown, reply = blocks("The sensitivity result")
    card = json.loads(shown)
    draft = {**card, "premises": [dict(p) for p in card["premises"]]}
    for premise in draft["premises"]:
        del premise["vary"]  # the brief adds the mark
    brief = sensitivity.sensitivity_brief([draft])
    assert json.loads(brief.rsplit("```json\n", 1)[1].split("\n```")[0]) == [card]
    flips = sensitivity.validate_sensitivity(reply, [draft])
    assert [f["premises"] for f in flips["d1"]] == [["e1"], ["d2"]]
