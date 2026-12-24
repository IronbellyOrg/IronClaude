"""Freeze and verify of the grader evaluation (issue 1438).

Cases, scorers and arms are hashed before any scored call. The root hash covers those three
groups only. The environment (git head, Python, `uv.lock`, the launcher files) is recorded and
reported, and never gates: a commit that changes no gated input must not stop a stage.

- `freeze` writes `freeze.json` and refuses when the study already has a scored result row.
- `verify` recomputes the three gated groups and names the first group and item that differs.
- `verify_ci` checks only the stored hashes of the case file, the arms file and the analysis
  plan, and that every result row carries the stored root; it regenerates no prompt and hashes
  no scorer source.
- `stored_root` is what a run reads; a run never recomputes the root.

The first study keeps its files in `tests/review/grader_eval/`; a later study id uses its own
folder `studies/<study id>/` and leaves the earlier files unchanged.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.review.grader_eval import batches
from superclaude.cli.review.panel import sha256_json

SCHEMA = "grader-eval-freeze/1"
# The first study's files sit in the evaluation folder itself; every later study has its own
# folder under `studies/`. A literal, so a new study id never takes over the first one's files.
FIRST_STUDY = "grader-eval-1438-1"
GATED = ("cases", "scorers", "arms")
ROW_STUDY = "study"
ROW_SCORED = "scored"
ROW_ROOT = "freeze_root"

_EVAL = "tests/review/grader_eval"
_DECIDE = "src/superclaude/cli/review/decide/eval"
_SKILL = "src/superclaude/skills/sc-spec-panel-stoprule-protocol"
CASES_FILE = f"{_EVAL}/cases.json"
ARMS_FILE = f"{_EVAL}/arms.json"
PLAN_FILE = f"{_EVAL}/analysis-plan.md"
TIERS_FILE = "src/superclaude/cli/review/data/review-tiers.default.json"
SCORER_GLOB = "src/superclaude/cli/review/grader_eval/*.py"
SCORER_FILES = (
    "src/superclaude/cli/review/grader.py",
    f"{_SKILL}/scripts/stoprule.py",
    f"{_SKILL}/refs/rubric.md",
    f"{_SKILL}/refs/canaries.json",
    PLAN_FILE,
    f"{_DECIDE}/stats.py",
    f"{_DECIDE}/calls.py",
    f"{_DECIDE}/evidence.py",
    f"{_DECIDE}/runner_supervisor.py",
)
ENV_FILES = (
    "src/superclaude/cli/pipeline/process.py",
    f"{_DECIDE}/runner_env.py",
    f"{_DECIDE}/runner_judge.py",
)
CI_FILES = (CASES_FILE, ARMS_FILE, PLAN_FILE)


class FreezeError(Exception):
    """A freeze or verify step was refused."""


class FreezeMismatch(FreezeError):
    """A gated input differs from the stored freeze; `group` and `item` name the first difference."""

    def __init__(self, group: str, item: str):
        super().__init__(f"{group}: {item} differs from the freeze")
        self.group = group
        self.item = item


@dataclass(frozen=True)
class Layout:
    """Where the study files live. `head` replaces `git rev-parse HEAD` (tests)."""

    repo: Path = batches.REPO
    head: Callable[[], str] | None = None

    @property
    def eval_dir(self) -> Path:
        return self.repo / _EVAL

    def path(self, rel: str) -> Path:
        return self.repo / rel


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def storage_dir(layout: Layout, study_id: str) -> Path:
    base = layout.eval_dir
    return base if study_id == FIRST_STUDY else base / "studies" / study_id


def study_id_of(layout: Layout) -> str:
    return json.loads(layout.path(ARMS_FILE).read_text(encoding="utf-8"))["study_id"]


def read_rows(layout: Layout, study_id: str) -> list[dict[str, Any]]:
    path = storage_dir(layout, study_id) / "results.jsonl"
    if not path.exists():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def has_scored_rows(layout: Layout, study_id: str) -> bool:
    return any(
        r.get(ROW_SCORED) is True and r.get(ROW_STUDY) == study_id
        for r in read_rows(layout, study_id)
    )


def scorer_paths(layout: Layout) -> list[str]:
    found = sorted(
        p.relative_to(layout.repo).as_posix()
        for p in layout.repo.glob(SCORER_GLOB)
        if p.is_file()
    )
    return sorted(set(found) | set(SCORER_FILES))


def _hash_all(layout: Layout, rels) -> dict[str, str]:
    out = {}
    for rel in rels:
        path = layout.path(rel)
        if not path.is_file():
            raise FreezeError(f"gated input missing: {rel}")
        out[rel] = sha256_file(path)
    return out


def compute_groups(layout: Layout) -> dict[str, dict[str, str]]:
    """The three gated groups: item name to sha256."""
    cases_path = layout.path(CASES_FILE)
    data = batches.load_cases(cases_path)
    prompts = batches.rendered_prompts(data)
    cases = _hash_all(layout, [CASES_FILE])
    for batch_id, text in sorted(prompts.items()):
        cases[f"prompt:{batch_id}"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return {
        "cases": cases,
        "scorers": _hash_all(layout, scorer_paths(layout)),
        "arms": _hash_all(layout, [ARMS_FILE, TIERS_FILE]),
    }


def root_hash(groups: Mapping[str, Any]) -> str:
    """`sha256_json` over the three gated groups only."""
    return sha256_json({g: groups[g] for g in GATED})


def environment(layout: Layout) -> dict[str, Any]:
    """Recorded and reported, never gating."""
    if layout.head is not None:
        head = layout.head()
    else:
        try:
            head = subprocess.run(
                ["git", "rev-parse", "HEAD"],
                cwd=layout.repo,
                capture_output=True,
                text=True,
                check=True,
            ).stdout.strip()
        except (OSError, subprocess.CalledProcessError):
            head = "unknown"
    lock = layout.path("uv.lock")
    env = {
        "git_head": head,
        "python": sys.version.split()[0],
        "uv_lock": sha256_file(lock) if lock.is_file() else None,
    }
    for rel in ENV_FILES:
        path = layout.path(rel)
        env[rel] = sha256_file(path) if path.is_file() else None
    return env


def load_freeze(layout: Layout, study_id: str) -> dict[str, Any]:
    path = storage_dir(layout, study_id) / "freeze.json"
    if not path.is_file():
        raise FreezeError(f"no freeze.json for study {study_id}; run freeze first")
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != SCHEMA:
        raise FreezeError(f"{path}: schema must be {SCHEMA}")
    return data


def stored_root(layout: Layout, study_id: str) -> str:
    """The freeze root a run reads. It is never recomputed."""
    return load_freeze(layout, study_id)["root"]


def freeze(
    layout: Layout = Layout(), study_id: str | None = None, now: str | None = None
) -> dict[str, Any]:
    """Write `freeze.json` for the study; refused when the study has a scored row."""
    study = study_id or study_id_of(layout)
    if has_scored_rows(layout, study):
        raise FreezeError(
            f"study {study} has a scored row: a change after the first scored call is a rerun; "
            "start a new study id"
        )
    groups = compute_groups(layout)
    doc = {
        "schema": SCHEMA,
        "study_id": study,
        "frozen_at": now or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "root": root_hash(groups),
        **groups,
        "environment": environment(layout),
    }
    out = storage_dir(layout, study)
    out.mkdir(parents=True, exist_ok=True)
    (out / "freeze.json").write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    return doc


def verify(layout: Layout = Layout(), study_id: str | None = None) -> dict[str, Any]:
    """Recompute the three gated groups. Raises `FreezeMismatch` naming the first group and item
    that differs; environment differences are returned as report lines and never fail."""
    study = study_id or study_id_of(layout)
    stored = load_freeze(layout, study)
    current = compute_groups(layout)
    for group in GATED:
        old, new = stored[group], current[group]
        for item in sorted(set(old) | set(new)):
            if old.get(item) != new.get(item):
                raise FreezeMismatch(group, item)
    if root_hash(current) != stored["root"]:
        raise FreezeMismatch("root", "root hash")
    lines = []
    now = environment(layout)
    for key in sorted(set(stored["environment"]) | set(now)):
        if stored["environment"].get(key) != now.get(key):
            lines.append(
                f"environment: {key} changed from {stored['environment'].get(key)} to {now.get(key)}"
            )
    return {"ok": True, "root": stored["root"], "environment": lines}


def verify_ci(layout: Layout = Layout(), study_id: str | None = None) -> dict[str, Any]:
    """The CI check: stored hashes of the case file, the arms file and the analysis plan, and the
    freeze root of every result row. No prompt is rendered and no scorer source is hashed."""
    study = study_id or study_id_of(layout)
    stored = load_freeze(layout, study)
    flat = {**stored["cases"], **stored["scorers"], **stored["arms"]}
    for rel in CI_FILES:
        path = layout.path(rel)
        if not path.is_file() or sha256_file(path) != flat.get(rel):
            group = (
                "cases"
                if rel == CASES_FILE
                else "arms"
                if rel == ARMS_FILE
                else "scorers"
            )
            raise FreezeMismatch(group, rel)
    for n, row in enumerate(read_rows(layout, study), start=1):
        if row.get(ROW_ROOT) != stored["root"]:
            raise FreezeMismatch("results", f"row {n} freeze root")
    return {"ok": True, "root": stored["root"]}
