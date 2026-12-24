"""Resolve a Decide configuration to its panel (Task 6).

A Decide run resolves its panel with the review engine's own resolver, always with
`--env gateway --strict-distinct --kind first` (`superclaude review panel resolve`, called
in process here), and writes `panel-resolution.json`. A `direct-*` configuration has no panel:
it calls one seat file directly and resolves nothing.

Nothing here names a model: the panel files name tiers, the tier file names models, and the
seat file of a model is named by a rule on its id (`seat_agent`).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from superclaude.cli.review import panel as pnl
from superclaude.cli.review.decide import contract

ENV = "gateway"
KIND = "first"
STRICT_DISTINCT = True
# The panel file each named configuration resolves; `v0`, `quick-worker-tier2` and the
# `direct-*` configurations have none.
CONFIG_PANEL = {
    "quick-t3": "decide-quick-t3",
    "quick-t4": "decide-quick-t4",
    "quick-duo": "decide-quick-duo",
    "quick-trio": "decide-quick-trio",
    "standard": "decide-standard",
    "deep": "decide-deep",
    "deep-opus": "decide-deep-opus",
}
# A `direct-*` configuration calls this seat file with no resolve and no panel.
DIRECT_SEATS = {
    "direct-t3": "decide-seat-qwen4-max",
    "direct-t4": "decide-seat-gpt-6-luna",
}
# The constant agents of the full pipeline (standard and deep); a quick run uses seats only.
CONSTANT_AGENTS = ("decide-collector", "decide-reader", "decide-grader")
FULL_PIPELINE = ("standard", "deep", "deep-opus")
SKILL = Path("skills") / "sc-decide-protocol" / "panels"


def seat_agent(model: str) -> str:
    """The seat file (agent type) of a model: `decide-seat-` plus the model id with every
    character other than a lowercase letter or digit turned into `-`."""
    return "decide-seat-" + re.sub(r"[^a-z0-9]", "-", model)


def panel_dirs(extra: str | Path | None = None) -> list[Path]:
    """Where the panel files may be: the given folder, the project and user skill folders
    (`.claude/skills/...`, `~/.claude/skills/...`), then the packaged skill."""
    found: list[Path] = [Path(extra)] if extra else []
    found += [
        Path.cwd() / ".claude" / SKILL,
        Path.home() / ".claude" / SKILL,
        Path(__file__).resolve().parents[4] / SKILL,  # the `superclaude` folder
    ]
    return found


def find_panel_file(name: str, panel_dir: str | Path | None = None) -> Path:
    for folder in panel_dirs(panel_dir):
        candidate = folder / f"{name}.json"
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"panel file {name}.json not found")


def is_direct(config: str) -> bool:
    return config in DIRECT_SEATS


def needs_panel(config: str) -> bool:
    return config in CONFIG_PANEL


def constants_for(config: str) -> list[str]:
    return list(CONSTANT_AGENTS) if config in FULL_PIPELINE else []


def resolve_panel(
    config: str,
    *,
    run_id: str,
    panel_dir: str | Path | None = None,
    tiers_path: str | Path | None = None,
    hard_exclude_class: tuple[str, ...] = (),
) -> tuple[dict[str, Any], dict[str, Any]]:
    """`(resolution, flags)` for a configuration that has a panel.

    `flags` records what was passed (env, strict-distinct, kind, hard-excluded classes) so a
    frozen arm can be compared with it."""
    if config not in CONFIG_PANEL:
        raise ValueError(f"configuration {config!r} has no panel to resolve")
    panel = json.loads(
        find_panel_file(CONFIG_PANEL[config], panel_dir).read_text("utf-8")
    )
    tiers = pnl.load_tiers(str(tiers_path) if tiers_path else None)
    class_map = tiers.get("classes", {})
    hard: list[str] = []
    for name in hard_exclude_class:
        ids = [m for m, c in class_map.items() if c.lower() == name.lower()]
        if not ids:
            raise ValueError(f"unknown class {name!r} for the hard exclusion")
        hard.extend(ids)
    resolution = pnl.resolve(
        panel,
        tiers,
        ENV,
        run_id,
        KIND,
        hard_exclude=hard,
        strict_distinct=STRICT_DISTINCT,
    )
    flags = {
        "env": ENV,
        "strict_distinct": STRICT_DISTINCT,
        "kind": KIND,
        "hard_exclude_class": sorted(hard_exclude_class),
    }
    return resolution, flags


def slot_count(config: str, panel_dir: str | Path | None = None) -> int:
    """The number of reviewers the panel file asks for (the sum of its slot counts)."""
    panel = json.loads(
        find_panel_file(CONFIG_PANEL[config], panel_dir).read_text("utf-8")
    )
    return sum(int(s["count"]) for s in panel["slots"])


def write_resolution(output_dir: str | Path, resolution: dict[str, Any]) -> Path:
    """Write `panel-resolution.json` (sorted keys, like the command line prints it).

    Written under a temporary name and renamed into place, so a symbolic link planted at the
    name is replaced, never followed."""
    path = Path(output_dir) / "panel-resolution.json"
    contract._write_atomic(
        path, json.dumps(resolution, indent=2, sort_keys=True) + "\n"
    )
    return path
