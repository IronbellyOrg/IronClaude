"""Every model the Decide panels resolve to has a seat file under the naming rule (Task 4).

The naming rule: `decide-seat-` plus the model id with every character other than a lowercase
letter or digit turned into `-`. The `model:` line is the model's picker id (`claude-gw-` plus
the lower-cased slug, as `gateway_alias` of the ccsession tag skill builds it); a Claude model
has no picker id of its own, so its seat file names the tier whose first model it is. The Opus
seat is not shipped: the owner answered B6 "eval-only unless the margin is met", and the eval
generates that file into its private HOME (Task 9).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from superclaude.cli.review import panel as pnl

ROOT = Path(__file__).resolve().parents[2]
AGENTS = ROOT / "src/superclaude/agents"
GOLDEN = (
    ROOT / "src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json"
)
CONSTANTS = {
    # Write since issue 1720: it writes the evidence file, the legend map and the snapshots
    "decide-collector": ("haiku", "Read, Grep, Bash, Write"),
    "decide-reader": ("haiku", "none"),
    # A named model that no panel seats (issue 1720): on Tier 1b the grader was the same model
    # as a seat of `deep`. The owner, in chat, 2026-12-26: "B5 - change one seat".
    "decide-grader": ("claude-gw-muse-spark-1.3", "Read"),
}
# The owner, 2026-12-24: only "smaller Flash models or Ember Luna or haiku" may hold two seats.
MAY_HOLD_TWO = ("flash", "ember", "luna", "haiku")


def seat_name(model: str) -> str:
    return "decide-seat-" + re.sub(r"[^a-z0-9]", "-", model)


def picker_id(model: str, tiers: dict) -> str:
    """The `model:` line of a seat file."""
    if model.startswith("claude"):
        for name in ("tier1a", "tier1b"):
            entry = tiers["aliases"][name]
            if entry["models"][0] == model:
                return entry["alias"].removesuffix("[1m]")
        raise AssertionError(f"{model} is the first model of no Claude tier")
    return "claude-gw-" + re.sub(r"[^A-Za-z0-9.]+", "-", model).strip("-").lower()


def split(text: str) -> tuple[str, str]:
    m = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    assert m, "no frontmatter"
    return m.group(1), m.group(2)


def field(fm: str, key: str) -> str | None:
    m = re.search(rf"^{key}:[ \t]*(.*)$", fm, re.M)
    return m.group(1).strip() if m else None


def resolved_models() -> list[str]:
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    seen: list[str] = []
    for panel in golden["panels"]:
        for reviewer in panel["reviewers"]:
            if reviewer["model"] not in seen:
                seen.append(reviewer["model"])
    return seen


def opus_model() -> str:
    return pnl.load_tiers()["aliases"]["tier1a"]["models"][0]


def shipped_models() -> list[str]:
    tiers = pnl.load_tiers()
    return [m for m in resolved_models() if tiers["classes"].get(m) != "opus"]


def test_the_golden_resolves_ten_models_and_one_of_them_is_opus():
    tiers = pnl.load_tiers()
    models = resolved_models()
    assert len(models) == 10
    assert not [m for m in models if tiers["classes"][m] == "glm"]
    assert [m for m in models if tiers["classes"][m] == "opus"] == [opus_model()]


@pytest.mark.parametrize("model", shipped_models())
def test_every_resolved_model_except_opus_has_a_seat_file(model):
    path = AGENTS / f"{seat_name(model)}.md"
    assert path.is_file(), f"{path.name} is missing"
    fm, _ = split(path.read_text(encoding="utf-8"))
    assert field(fm, "name") == seat_name(model)
    assert field(fm, "model") == picker_id(model, pnl.load_tiers())
    assert field(fm, "tools") == "Read, Grep, Glob"
    assert field(fm, "effort") == "high"


def test_the_opus_seat_is_not_shipped():
    assert not (AGENTS / f"{seat_name(opus_model())}.md").exists()
    # no panel picks GLM, but its seat file stays for a call by name
    assert sorted(p.stem for p in AGENTS.glob("decide-seat-*.md")) == sorted(
        [*(seat_name(m) for m in shipped_models()), "decide-seat-glm-5-4"]
    )


def test_the_ten_seat_files_share_one_body():
    bodies = {
        split(p.read_text(encoding="utf-8"))[1] for p in AGENTS.glob("decide-seat-*.md")
    }
    assert len(bodies) == 1
    body = bodies.pop()
    for rule in (
        "Read-only",
        "format the brief",
        "file and line",
        "Never claim owner authority",
    ):
        assert rule in body


@pytest.mark.parametrize("name", sorted(CONSTANTS))
def test_the_constant_files_have_their_model_tools_and_effort(name):
    model, tools = CONSTANTS[name]
    fm, body = split((AGENTS / f"{name}.md").read_text(encoding="utf-8"))
    assert field(fm, "name") == name
    assert field(fm, "model") == model
    assert field(fm, "tools") == tools
    assert field(fm, "effort") == "high"
    assert "Never claim owner authority" in body


def model_of(agent: str, tiers: dict) -> str:
    """The model an agent file's `model:` line asks for: a named model, a shared name, or the
    first model of a tier."""
    fm, _ = split((AGENTS / f"{agent}.md").read_text(encoding="utf-8"))
    picker = field(fm, "model")
    for entry in tiers["aliases"].values():
        if entry["alias"].removesuffix("[1m]") == picker:
            return entry["models"][0]
    return picker.removeprefix("claude-gw-")


@pytest.mark.parametrize("config", ["standard", "deep"])
def test_no_large_model_sits_twice_in_a_full_run(config):
    """The panel's five seats and the three constant agents, as the tier file gives them today."""
    from superclaude.cli.review.decide.pipeline import resolve as rs

    tiers = pnl.load_tiers()
    resolution, _ = rs.resolve_panel(config, run_id="20261226T000000Z-synthetic")
    seats = {r["slot_id"]: r["model"] for r in resolution["reviewers"]}
    assert len(seats) == 5 and not [m for m in seats.values() if "glm" in m]
    seats |= {name: model_of(name, tiers) for name in rs.CONSTANT_AGENTS}
    held: dict[str, list[str]] = {}
    for seat, model in seats.items():
        held.setdefault(model, []).append(seat)
    twice = {
        model: names
        for model, names in held.items()
        if len(names) > 1 and not any(word in model for word in MAY_HOLD_TWO)
    }
    assert not twice, twice


def test_glm_5_4_sets_an_effort_it_accepts():
    """GLM 5.4 refuses `medium` with HTTP 400 (docs/reference/model-aliases.md)."""
    fm, _ = split((AGENTS / "decide-seat-glm-5-4.md").read_text(encoding="utf-8"))
    assert field(fm, "model") == "claude-gw-glm-5.4"
    assert field(fm, "effort") not in (None, "medium")


CORE_TOOLS = (
    "Read",
    "Grep",
    "Glob",
    "Bash",
    "Edit",
    "Write",
    "WebFetch",
    "Agent",
    "Skill",
)


def test_the_reader_has_no_usable_tool_in_its_file():
    """`tools: []` does not mean "no tools": the session's agent list on 2026-12-23 showed an
    agent with that line as "All tools". The reader therefore lists no real tool name
    (`tools: none` names nothing that exists) and also denies every core tool.
    UNVERIFIED at run time: that Claude Code gives `tools: none` an empty tool set. The Task 11
    launch probe is the first run that can show it; this test pins only what the file says."""
    fm, _ = split((AGENTS / "decide-reader.md").read_text(encoding="utf-8"))
    assert field(fm, "tools") == "none"
    denied = {t.strip() for t in (field(fm, "disallowedTools") or "").split(",")}
    assert set(CORE_TOOLS) <= denied


def test_no_picker_id_appears_outside_the_frontmatter_of_the_thirteen_files():
    for path in AGENTS.glob("decide-*.md"):
        _, body = split(path.read_text(encoding="utf-8"))
        assert "claude-gw-" not in body, path.name
