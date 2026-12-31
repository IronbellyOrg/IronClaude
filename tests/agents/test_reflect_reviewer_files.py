"""Every model the @wonsol panel can reach on the gateway has its own reflect-reviewer file."""

from __future__ import annotations

from pathlib import Path

from superclaude.cli.review import launch
from superclaude.cli.review import panel as pnl

AGENTS = Path(__file__).resolve().parents[2] / "src/superclaude/agents"
ROLE = "reflect-reviewer"
OWN_KEYS = ("name", "description", "model")


def reachable_models() -> set[str]:
    """First picks and backups of every @wonsol seat, stand-ins included."""
    tiers = pnl.load_tiers()
    stand_ins = tiers["environments"]["gateway"].get("stand_ins", {})
    models: set[str] = set()
    for slot in pnl.load_panel("@wonsol")["slots"]:
        models.update(tiers["aliases"][slot["tier"]]["models"])
        models.update(stand_ins.get(slot["tier"], []))
    return models


def parts(path: Path) -> tuple[dict[str, str], str]:
    head, body = path.read_text(encoding="utf-8")[4:].split("\n---\n", 1)
    return dict(line.split(": ", 1) for line in head.splitlines()), body


def expected_model(model: str) -> str:
    if launch.is_claude(model):
        return f"claude-gw-current-{launch.claude_family(model)}"
    return f"claude-gw-{model}"


def test_every_reachable_model_has_a_reviewer_file_equal_to_the_plain_one():
    names = {launch.agent_for(ROLE, model): model for model in reachable_models()}
    missing = sorted(
        f"{name}.md" for name in names if not (AGENTS / f"{name}.md").is_file()
    )
    assert not missing, f"missing reviewer files: {', '.join(missing)}"
    head, body = parts(AGENTS / f"{ROLE}.md")
    shared = {k: v for k, v in head.items() if k not in OWN_KEYS}
    for name, model in names.items():
        own_head, own_body = parts(AGENTS / f"{name}.md")
        assert own_head["name"] == name
        assert own_head["model"] == expected_model(model), name
        assert own_body == body, f"{name}: body differs from {ROLE}.md"
        assert {k: v for k, v in own_head.items() if k not in OWN_KEYS} == shared, name
