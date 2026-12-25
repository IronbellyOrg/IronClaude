"""Time budget, agent names and the roles file for /sc:handoff (design sections 5.4 C11, 5.6, DD-7, DD-8, DD-14).

The roles file holds the gateway prefix and the route proof of every model; this module
never spells the prefix itself.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, fields
from importlib import resources
from pathlib import Path
from typing import Any

from superclaude.cli.review.handoff.runstate import atomic_write

N_MAX_CAP = 30
WAVE_SIZE = 3
AGENT_PREFIX = "handoff-"
ROLES_SCHEMA = "handoff-roles/1"
ROLES_FILE = "handoff-roles.default.json"
TIERS_FILE = "review-tiers.default.json"
RUN_TIERS_FILE = "tiers.json"
SOURCE_TIERS = ("tier2", "tier2b", "tier3", "tier4")
BARRED_CLASSES = ("opus", "sonnet", "fable")
SEAT_NAMES = ("summarizer", "assembler", "reviewer_ra", "reviewer_rb")

# One table of the model sets (design section 5.4 C11). The size of "arms" comes from the
# study's arms file (a later task), so it is None here.
MODEL_SETS: dict[str, dict[str, Any]] = {
    "seat_models": {
        "size": 7,
        "source": "union of the four seat lists of the roles file",
        "tasks": ["Task 10", "Task 34"],
    },
    "models_entries": {
        "size": 9,
        "source": "the models entries of the roles file (one agent file each)",
        "tasks": ["Task 10", "Task 29"],
    },
    "probed_models": {
        "size": 7,
        "source": "the seat models: the route-proof probe covers no eval-only model",
        "tasks": ["Task 31"],
    },
    "eval_universe": {
        "size": 10,
        "source": "the distinct ids of tiers 2, 2b, 3 and 4 of review-tiers.default.json",
        "tasks": ["Task 20", "Task 33"],
    },
    "arms": {
        "size": None,
        "source": "the distinct models of the arms of the study (Stage 0 identity set)",
        "tasks": ["Task 32"],
    },
}


class RolesError(Exception):
    """The roles file is unreadable or breaks a rule of section 5.6."""


@dataclass(frozen=True)
class Budget:
    """Time and size allowances (DD-14). The values are provisional."""

    wall_s: int = 1800
    a_read: int = 120
    a_write: int = 120
    a_review: int = 120
    a_revise: int = 120
    a_retry: int = 120
    a_local: int = 140
    chunk_chars: int = 160000
    page_chars: int = 24000
    line_cap: int = 8000
    summary_chars: int = 4000
    assembler_input_chars: int = 200000
    token_ceiling: int = 2500000

    def r_down(self) -> int:
        """Seconds kept for everything after the read waves."""
        return (
            self.a_write
            + 2 * self.a_review
            + self.a_revise
            + self.a_local
            + self.a_retry
        )

    def n_max(self) -> int:
        """Most chunks the read waves can finish in time; 0 when nothing fits."""
        waves = (self.wall_s - self.r_down()) // self.a_read
        return max(0, min(N_MAX_CAP, WAVE_SIZE * waves))


def _is_claude(model_id: str) -> bool:
    return model_id.startswith(("claude", "anthropic"))


def _family(model_id: str) -> str:
    """A Claude model id without its version: its agent runs on the family name."""
    return re.sub(r"(-\d+)+$", "", model_id)


def agent_name(model_id: str) -> str:
    """Agent file name of a model id (DD-8): no dots, so the name is always valid. A
    Claude agent runs on its family's stand-in, so its name holds no version."""
    name = model_id.lower()
    if _is_claude(name):
        name = _family(name)
    return AGENT_PREFIX + name.replace(".", "-")


@dataclass(frozen=True)
class Roles:
    """A roles file that passed ``load_roles``, with the tier file it was checked against."""

    version: str
    tiers_version: str
    gateway_prefix: str
    budget: Budget
    models: dict[str, dict[str, Any]]
    seats: dict[str, list[str]]
    tiers: dict[str, Any]

    def launch_id(self, model: str) -> str:
        """The id an agent file names. A Claude model is named by its family (the
        gateway's stand-in for the newest one, issue 1716): the gateway gives no
        prefixed alias of an exact Claude id."""
        if _is_claude(model):
            return f"{self.gateway_prefix}current-{_family(model)}"
        return self.gateway_prefix + model


def _packaged(name: str) -> dict[str, Any]:
    ref = resources.files("superclaude.cli.review") / "data" / name
    return json.loads(ref.read_text(encoding="utf-8"))


def _need(ok: bool, message: str) -> None:
    if not ok:
        raise RolesError(message)


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def load_roles(path: Path | None = None, tiers: dict[str, Any] | None = None) -> Roles:
    """Read and check a roles file; fail closed with ``RolesError``.

    ``path`` None reads the packaged file; ``tiers`` None reads the packaged tier file.
    """
    try:
        raw = (
            json.loads(Path(path).read_text(encoding="utf-8"))
            if path is not None
            else _packaged(ROLES_FILE)
        )
    except (OSError, ValueError) as exc:
        raise RolesError(f"cannot read the roles file: {type(exc).__name__}") from exc
    tiers = tiers if tiers is not None else _packaged(TIERS_FILE)
    _need(
        isinstance(raw, dict) and raw.get("schema") == ROLES_SCHEMA,
        f"schema must be {ROLES_SCHEMA!r}",
    )
    for key in ("version", "tiers_version", "gateway_prefix"):
        _need(isinstance(raw.get(key), str) and raw[key], f"{key} must be a string")
    budget_raw = raw.get("budget")
    names = {f.name for f in fields(Budget)}
    _need(
        isinstance(budget_raw, dict)
        and set(budget_raw) <= names
        and all(_is_int(v) for v in budget_raw.values()),
        "budget must map Budget field names to integers",
    )
    budget = Budget(**budget_raw)
    _need(budget.n_max() > 0, "budget leaves no room for a read wave (n_max is 0)")
    in_tier = {
        t: set(tiers["aliases"].get(t, {}).get("models", [])) for t in SOURCE_TIERS
    }
    models = raw.get("models")
    _need(isinstance(models, dict) and models, "models must be a non-empty object")
    for mid, entry in models.items():
        _need(
            any(mid in ids for ids in in_tier.values()),
            f"model {mid!r} is outside tiers {', '.join(SOURCE_TIERS)}",
        )
        cls = tiers.get("classes", {}).get(mid)
        _need(cls not in BARRED_CLASSES, f"model {mid!r} has class {cls!r}")
        _need(isinstance(entry, dict), f"models.{mid} must be an object")
        _need(entry.get("class") == cls, f"models.{mid}.class must be {cls!r}")
        _need(
            entry.get("from_tiers") == [t for t in SOURCE_TIERS if mid in in_tier[t]],
            f"models.{mid}.from_tiers does not match the tier file",
        )
        proof = entry.get("route_proof")
        _need(
            isinstance(proof, dict) and isinstance(proof.get("passed"), bool),
            f"models.{mid}.route_proof.passed must be a boolean",
        )
    seats = raw.get("seats")
    _need(
        isinstance(seats, dict) and set(seats) == set(SEAT_NAMES),
        f"seats must name exactly {', '.join(SEAT_NAMES)}",
    )
    for seat, ids in seats.items():
        _need(
            isinstance(ids, list)
            and ids
            and len(set(ids)) == len(ids)
            and all(i in models for i in ids),
            f"seats.{seat} must list distinct ids of models",
        )
    return Roles(
        raw["version"],
        raw["tiers_version"],
        raw["gateway_prefix"],
        budget,
        models,
        seats,
        tiers,
    )


def route_ok(roles: Roles, model_id: str) -> bool:
    """True only when the model's route proof has passed (DD-7)."""
    entry = roles.models.get(model_id)
    return bool(entry) and entry["route_proof"]["passed"] is True


def release_minimum_ok(roles: Roles) -> bool:
    """PQ-3: first assembler model, 1 summarizer, 1 ra and 2 rb models are proven."""

    def proven(seat: str) -> int:
        return sum(route_ok(roles, m) for m in roles.seats[seat])

    return (
        route_ok(roles, roles.seats["assembler"][0])
        and proven("summarizer") >= 1
        and proven("reviewer_ra") >= 1
        and proven("reviewer_rb") >= 2
    )


def write_run_tiers(roles: Roles, run_dir: Path) -> str:
    """Write the run's tier file and return its sha256.

    Each list keeps only proven models, in seat order. With an empty list the file does
    not pass ``panel.validate_tiers``; it is not checked here.
    """
    aliases = {
        tier: {
            "alias": roles.tiers["aliases"][tier]["alias"],
            "models": [m for m in roles.seats[seat] if route_ok(roles, m)],
        }
        for tier, seat in (("tier2", "reviewer_ra"), ("tier4", "reviewer_rb"))
    }
    ids = [m for entry in aliases.values() for m in entry["models"]]
    body = {
        "schema": roles.tiers["schema"],
        "version": roles.tiers["version"],
        "aliases": aliases,
        "names": {m: roles.tiers["names"].get(m, m) for m in ids},
        "classes": {m: roles.models[m]["class"] for m in ids},
        "environments": {
            "gateway": {"available": "all", "stand_ins": {}, "launch": {}}
        },
    }
    text = json.dumps(body, indent=2, ensure_ascii=False) + "\n"
    atomic_write(Path(run_dir) / RUN_TIERS_FILE, text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
