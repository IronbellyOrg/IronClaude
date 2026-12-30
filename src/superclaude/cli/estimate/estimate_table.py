"""Build the shipped reference table ``data/estimate-table.json`` from a finalized snapshot.

Run from the repository root: ``uv run superclaude estimate build-table --snapshot
.dev/estimation/dataset/<id> --source-commit <hash>``.

The file holds a header and aggregates only (design section 3.2): per class of each
family of ``table.json`` (issue type plus the recorded complexity word; issue type plus
``complex`` or ``not-complex``) and each idle threshold, n, p25, p50, p75, min and max of
active hours, of elapsed hours at both clock ends and of each overhead component (human
wait, interruption, downtime) in hours and as a share of working time, and the class to
class p50 step ratios with both n. No class is marked thin (the floor is an owner value,
so the lookup applies it to the stored n). No record, issue number, record key or
non-public repository is written. The same arguments give the same bytes.

``definitions_sha256`` rule (copied exactly by the standalone lookup script, see
``definitions_hash``): take the text of ``refs/estimate.md``; find the fenced code block
whose lines contain ``estimate_constants`` (a fence line is a line whose first
non-blank characters are three backticks; the block runs from its opening fence line to
the next fence line); remove every line from the opening fence line to the closing fence
line, inclusive; encode the remaining text as UTF-8 and take its SHA-256. A text with no
such block, or with more than one, is an error. Changing an owner value inside the block
therefore never changes the hash.

The policy values ``primary_idle_s``, ``clock_end`` and ``range_quantiles`` are the
owner values of the constants block at build time; claims read the live block, so an
owner edit after the build leaves them stale until the next build.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from superclaude.cli.estimate import build_dataset, table

SCHEMA_VERSION = "1"
DEFINITIONS_PATH = Path("src/superclaude/skills/sc-issue-protocol/refs/estimate.md")
TABLE_PATH = Path("src/superclaude/skills/sc-issue-protocol/data/estimate-table.json")
CONSTANTS_KEY = "estimate_constants"
FENCE = "```"
# Nothing here may reach the shipped file: record, issue number, a repository of the
# organization other than this project's own (a non-public one must never appear in a
# committed file), local data.
FORBIDDEN = re.compile(
    r"#\d|record_key|IronbellyOrg(?:/|__)(?!IronClaude(?![A-Za-z0-9_.-]))|\.dev/estimation/local",
    re.IGNORECASE,
)


class EstimateTableError(Exception):
    """A snapshot or definitions file the table build refuses."""


def _constants_span(lines):
    """``(opening fence index, closing fence index)`` of the one block holding ``estimate_constants``."""
    blocks, opened = [], None
    for i, line in enumerate(lines):
        if not line.lstrip().startswith(FENCE):
            continue
        if opened is None:
            opened = i
        else:
            blocks.append((opened, i))
            opened = None
    hits = [b for b in blocks if any(CONSTANTS_KEY in ln for ln in lines[b[0] : b[1]])]
    if len(hits) != 1:
        raise EstimateTableError(
            f"expected one fenced block holding {CONSTANTS_KEY}, found {len(hits)}"
        )
    return hits[0]


def definitions_hash(text):
    """SHA-256 (hex) of ``text`` with the fenced block that holds ``estimate_constants`` removed."""
    lines = text.splitlines(keepends=True)
    start, end = _constants_span(lines)
    kept = "".join(lines[:start] + lines[end + 1 :])
    return build_dataset.sha256_bytes(kept.encode("utf-8"))


OWNER_POLICY_KEYS = ("primary_idle_s", "clock_end", "range_quantiles")


def _owner_policies(text):
    """The three owner policy values of the constants block of ``text`` (an explicit null stays null)."""
    lines = text.splitlines(keepends=True)
    start, end = _constants_span(lines)
    try:
        data = json.loads("".join(lines[start + 1 : end]))
    except ValueError as exc:
        raise EstimateTableError(f"the {CONSTANTS_KEY} block is not valid JSON: {exc}")
    block = data.get(CONSTANTS_KEY) if isinstance(data, dict) else None
    if not isinstance(block, dict):
        raise EstimateTableError(
            f"the {CONSTANTS_KEY} block holds no {CONSTANTS_KEY} object"
        )
    missing = [key for key in OWNER_POLICY_KEYS if key not in block]
    if missing:
        raise EstimateTableError(
            f"the {CONSTANTS_KEY} object lacks {', '.join(missing)}"
        )
    return {key: block[key] for key in OWNER_POLICY_KEYS}


def _public_repositories(manifest):
    return sorted(
        r["repository"] for r in manifest["repositories"] if r["visibility"] == "public"
    )


def build(snapshot, source_commit, definitions=DEFINITIONS_PATH, adopted_arm=None):
    """The table dict of a snapshot folder (``<estimation root>/dataset/<id>``).

    ``adopted_arm`` is the text the header records for the arm the claim adopts (null until one is adopted).
    """
    if not source_commit:
        raise EstimateTableError("--source-commit is required")
    snapshot, definitions = Path(snapshot), Path(definitions)
    definitions_text = definitions.read_bytes().decode("utf-8")
    owner = _owner_policies(definitions_text)
    root = snapshot.resolve().parents[1]
    policy, policy_sha, _ = build_dataset.check_policy(root)
    manifest = json.loads((snapshot / "manifest.json").read_text(encoding="utf-8"))
    if (
        manifest["policy_sha256"] != policy_sha
        or manifest["snapshot_id"] != snapshot.name
    ):
        raise EstimateTableError(
            f"{snapshot}: the manifest does not match policy.json or the folder name"
        )
    registry_sha = build_dataset.file_hash(root / "subsystems.json")
    if registry_sha is None or registry_sha != manifest.get("registry_sha256"):
        raise EstimateTableError(
            f"{root / 'subsystems.json'} differs from the registry the snapshot was built with"
        )
    dataset = snapshot / "dataset.jsonl"
    built = table.build_table(table.load(dataset), policy, manifest)
    stored = (snapshot / "table.json").read_text(encoding="utf-8")
    if stored != build_dataset.dumps(built) + "\n":
        raise EstimateTableError(
            f"{snapshot / 'table.json'} is not the table of {dataset.name}; run `estimate table` first"
        )
    return {
        "header": {
            "schema_version": SCHEMA_VERSION,
            "snapshot_date": manifest["raw_data_captured"],
            "source_commit": source_commit,
            "dataset_sha256": build_dataset.sha256_bytes(dataset.read_bytes()),
            "registry_sha256": registry_sha,
            "definitions_sha256": definitions_hash(definitions_text),
            "repositories_covered": _public_repositories(manifest),
            "policies": {
                "gap_rule": policy["gap_rule"]["rule"],
                "idle_thresholds_s": built["idle_thresholds_seconds"],
                "primary_idle_s": owner["primary_idle_s"],
                "clock_end": owner["clock_end"],
                "range_quantiles": owner["range_quantiles"],
            },
            "adopted_arm": adopted_arm,
        },
        "families": built["families"],
    }


def run(
    snapshot,
    source_commit,
    out=TABLE_PATH,
    definitions=DEFINITIONS_PATH,
    adopted_arm=None,
):
    """Write the table to ``out`` and return it."""
    result = build(snapshot, source_commit, definitions, adopted_arm)
    text = build_dataset.dumps(result, order=("header", "families")) + "\n"
    found = FORBIDDEN.search(text)
    if found:
        raise EstimateTableError(f"the table would hold {found.group()!r}")
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))
    return result
