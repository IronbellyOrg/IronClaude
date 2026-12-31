"""Hash freeze of a /sc:handoff eval study: ``freeze`` and ``verify`` (design sections 8.1, 8.5).

The shape follows the freeze of the decide eval; nothing is imported from it.

``<study_dir>`` holds ``arms.json`` and ``analysis-plan.md`` and receives
``freeze.json``, with one record per freeze kind. ``<private_dir>`` holds the case
files under ``cases/<case id>/`` and the random ``study.key``. ``freeze.json`` holds
hashes and item names only: case files enter as HMAC-SHA256 under the study key.
A record is never replaced; a changed input needs a new study (results are never
rescored, only rerun).
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
from dataclasses import asdict
from pathlib import Path
from typing import Any

from superclaude.cli.engine.digest import sha256_hex
from superclaude.cli.review.handoff.eval.combos import CONTROLS
from superclaude.cli.review.handoff.roles import Budget
from superclaude.cli.review.handoff.runstate import atomic_write

SCHEMA = "handoff-freeze/1"
MANIFEST = "freeze.json"
KEY_FILE = "study.key"
KINDS = ("preliminary", "final", "post-study")
ROLES_ITEM = "roles"  # the one item a post-study freeze may change
PACKAGE_ROOT = Path(__file__).resolve().parents[4]  # the `superclaude` folder
_HANDOFF = "cli/review/handoff"
_DATA = "cli/review/data"
_BRIEFS = "skills/sc-handoff-protocol/refs"
# item name -> file under the `superclaude` folder; a missing one refuses the freeze
FROZEN_FILES = {
    "key-schema.json": f"{_HANDOFF}/eval/data/key-schema.json",
    ROLES_ITEM: f"{_DATA}/handoff-roles.default.json",
    **{
        f"briefs/{name}": f"{_BRIEFS}/{name}"
        for name in (
            "chunk-brief.md",
            "assembler-brief.md",
            "reviewer-brief.md",
            "output-contract.md",
        )
    },
    "judge-prompt.md": f"{_HANDOFF}/eval/data/judge-prompt.md",
    "panel-template": f"{_DATA}/review-panel.handoff-review.json",
    "tiers.json": f"{_DATA}/review-tiers.default.json",
    "id-map.json": f"{_HANDOFF}/eval/data/id-map.json",
    "chunk-summary.schema.json": f"{_HANDOFF}/data/chunk-summary.schema.json",
    "score.py": f"{_HANDOFF}/eval/score.py",
    "contract.py": f"{_HANDOFF}/contract.py",
    "safety.py": f"{_HANDOFF}/safety.py",
    "credential_scanner.py": "cli/audit/credential_scanner.py",
    "judge.py": f"{_HANDOFF}/eval/judge.py",
    "assemble.py": f"{_HANDOFF}/assemble.py",  # holds part of the reviser's brief
    "evidence.py": "cli/review/decide/eval/evidence.py",  # the call-validity rules
    "combos.py": f"{_HANDOFF}/eval/combos.py",  # read live: which models run at all
    # its body opens every reader and reviewer prompt; all the agent files hold it
    "reviewer-agent": "agents/handoff-gpt-6-luna.md",
    # joined before the final freeze: what the scorer, the judges, the prompts and
    # the validity rules import (a preliminary record does not hold them)
    "report.py": f"{_HANDOFF}/eval/report.py",
    "stats.py": "cli/review/decide/eval/stats.py",
    "models.py": "skills/ccsession-tag/models.py",  # which names are one model
    "handoff_cmd.py": "cli/review/handoff_cmd.py",
    **{
        f"{name}.py": f"{_HANDOFF}/{name}.py"
        for name in (
            "accept",
            "engine",
            "intake",
            "chunking",
            "facts",
            "publish",
            "roles",
            "runstate",
            "policy",
        )
    },
    **{
        f"{name}.py": f"cli/review/{name}.py"
        # merge_cmd and ledger_cmd run as programs of their own (engine.py)
        for name in (
            "panel",
            "findings",
            "findings_v2",
            "ledger",
            "manifest",
            "merge_cmd",
            "ledger_cmd",
        )
    },
}
STUDY_FILES = ("arms.json", "analysis-plan.md")
# the page trial's result: `eval freeze` asks for a passed one, and it is locked with
# the study
TRIAL_FILE = "pages-trial.json"
# Recorded by hash only: not scorers, so `verify` never compares them.
LAUNCHERS = (
    f"{_HANDOFF}/eval/runner.py",
    f"{_HANDOFF}/eval/probes.py",
    f"{_HANDOFF}/eval/stagep.py",
    "cli/review/decide/eval/proxy.py",
    "cli/review/decide/eval/calls.py",
    "cli/review/decide/eval/runner_env.py",
    f"{_HANDOFF}/eval/cli.py",
    "cli/pipeline/process.py",
    "skills/ccsession-tag/local-gateway-alias-proxy.py",
)
_CASE_FILE = re.compile(r"cases/[a-z][0-9]{2}/[a-z]+\.jsonl?")
_ARM_ID = re.compile(r"[A-Za-z0-9-]{1,40}")


class FreezeError(Exception):
    """A refused freeze or verify; the message names items, never their content."""


def _sha(data: bytes) -> str:
    return sha256_hex(data)


def _json_sha(value: Any) -> str:
    return _sha(json.dumps(value, sort_keys=True, separators=(",", ":")).encode())


def _read(path: Path, name: str) -> bytes:
    try:
        return path.read_bytes()
    except OSError as exc:
        raise FreezeError(f"cannot read {name}") from exc


def _read_json(path: Path, name: str) -> dict[str, Any]:
    try:
        value = json.loads(_read(path, name))
    except ValueError as exc:
        raise FreezeError(f"{name} is not valid JSON") from exc
    if not isinstance(value, dict):
        raise FreezeError(f"{name} is not a JSON object")
    return value


def _study_key(private: Path, *, create: bool) -> bytes:
    path = private / KEY_FILE
    if create and not path.exists():
        atomic_write(path, os.urandom(32))  # mode 0600
    key = _read(path, KEY_FILE)
    if len(key) != 32:
        raise FreezeError(f"{KEY_FILE} is not 32 bytes")
    return key


def _arm_items(study: Path) -> dict[str, str]:
    """One item per arm; an arm without its provenance is refused."""
    arms = _read_json(study / "arms.json", "arms.json").get("arms")
    if not (isinstance(arms, list) and arms):
        raise FreezeError("arms.json holds no arms")
    controls = {c["arm_id"] for c in CONTROLS}
    items: dict[str, str] = {}
    for arm in arms:
        aid = arm.get("arm_id") if isinstance(arm, dict) else None
        if not (isinstance(aid, str) and _ARM_ID.fullmatch(aid)) or (
            f"arm:{aid}" in items
        ):
            raise FreezeError("arms.json: a missing, bad or duplicate arm_id")
        provenance = arm.get("provenance")
        provenance = provenance if isinstance(provenance, dict) else {}
        # a control, or a combination added for a stated reason, comes from no report
        # line, only from its own row
        if (arm.get("kind") == "control" and aid in controls) or (
            arm.get("kind") == "added"
        ):
            ok = bool(provenance.get("row"))
        else:
            ok = isinstance(provenance.get("line"), int)
        if not ok:
            raise FreezeError(f"arm {aid} has no provenance line")
        items[f"arm:{aid}"] = _json_sha(arm)
    return items


def _items(study: Path, private: Path, key: bytes, package: Path) -> dict[str, str]:
    cases = sorted(p for p in (private / "cases").rglob("*") if p.is_file())
    if not cases:
        raise FreezeError("the private root holds no case files under cases/")
    items: dict[str, str] = {}
    for path in cases:
        name = path.relative_to(private).as_posix()
        if not _CASE_FILE.fullmatch(name):  # a free file name could carry case text
            raise FreezeError("a case file is not cases/<case id>/<name>.json[l]")
        items[name] = hmac.new(key, _read(path, name), hashlib.sha256).hexdigest()
    for name, rel in FROZEN_FILES.items():
        items[name] = _sha(_read(package / rel, name))
    for name in STUDY_FILES:
        items[name] = _sha(_read(study / name, name))
    if (study / TRIAL_FILE).is_file():
        items[TRIAL_FILE] = _sha(_read(study / TRIAL_FILE, TRIAL_FILE))
    # limits also default in roles.py, which a preliminary record does not hold
    items["budget-defaults"] = _json_sha(asdict(Budget()))
    return items | _arm_items(study)


def _records(study: Path) -> dict[str, Any]:
    path = study / MANIFEST
    if not path.exists():
        return {}
    body = _read_json(path, MANIFEST)
    if body.get("schema") != SCHEMA or not isinstance(body.get("records"), dict):
        raise FreezeError(f"{MANIFEST} is not a {SCHEMA} manifest")
    return body["records"]


def _differing(old: dict[str, str], new: dict[str, str]) -> list[str]:
    return sorted(n for n in old.keys() | new.keys() if old.get(n) != new.get(n))


def freeze_study(
    study_dir: str | os.PathLike[str],
    private_dir: str | os.PathLike[str],
    kind: str,
    *,
    package_root: str | os.PathLike[str] | None = None,
) -> dict[str, Any]:
    """Add the ``kind`` record to ``freeze.json`` and return it.

    Refuses when this kind or a later one is already frozen; ``post-study`` also needs
    a ``final`` record and may differ from it in the roles file only.
    """
    if kind not in KINDS:
        raise FreezeError(f"kind must be one of {', '.join(KINDS)}")
    study, private = Path(study_dir), Path(private_dir).resolve()
    if any((folder / ".git").exists() for folder in (private, *private.parents)):
        raise FreezeError("the private root must lie outside every git checkout")
    records = _records(study)
    if held := next((k for k in KINDS[KINDS.index(kind) :] if k in records), None):
        raise FreezeError(f"the study already holds a {held} freeze; start a new study")
    if kind == "post-study" and "final" not in records:
        raise FreezeError("a post-study freeze needs the final freeze")
    key = _study_key(private, create=not records)
    package = Path(package_root) if package_root else PACKAGE_ROOT
    items = _items(study, private, key, package)
    if kind == "post-study":
        changed = _differing(records["final"]["items"], items)
        if other := [name for name in changed if name != ROLES_ITEM]:
            raise FreezeError(f"differs from the final freeze: {', '.join(other)}")
    record = {
        "root": _json_sha(items),
        "items": items,
        "launchers": {
            rel: _sha(path.read_bytes()) if (path := package / rel).is_file() else None
            for rel in LAUNCHERS
        },
    }
    body = {"schema": SCHEMA, "records": records | {kind: record}}
    atomic_write(study / MANIFEST, json.dumps(body, indent=2) + "\n")
    return record


def verify_study(
    study_dir: str | os.PathLike[str],
    kind: str,
    private_dir: str | os.PathLike[str] | None = None,
    *,
    package_root: str | os.PathLike[str] | None = None,
) -> str:
    """Recompute every item of the ``kind`` record; return its root or raise.

    ``private_dir`` None means ``~/.cache/handoff-eval/<name of study_dir>``.
    """
    study = Path(study_dir)
    private = (
        Path(private_dir)
        if private_dir
        else Path.home() / ".cache" / "handoff-eval" / study.resolve().name
    )
    record = _records(study).get(kind)
    if not record:
        raise FreezeError(f"{MANIFEST} holds no {kind} freeze")
    package = Path(package_root) if package_root else PACKAGE_ROOT
    items = _items(study, private, _study_key(private, create=False), package)
    if kind == "preliminary":  # made before the list grew: its own files only
        items = {
            name: value
            for name, value in items.items()
            if name in record["items"] or name not in FROZEN_FILES
        }
    if changed := _differing(record["items"], items):
        raise FreezeError(f"differs from the {kind} freeze: {', '.join(changed)}")
    return record["root"]
