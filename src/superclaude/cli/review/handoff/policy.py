"""Policy hash for /sc:handoff (design section 5.4 C13, MR section 2.6 step 6).

``policy_sha256`` is one sha256 over every rule that shapes a run: the intake
rules, the safety rules, the chunk rules and the values the caller passes in
(``tiers.json``, the roles file, the panel template, the four briefs, the schema
ids and the assembly rules). A change in any of them changes the hash, so the
reuse of an earlier run or of a cached chunk summary stops.

The module reads no file of its own except the source of ``safety.py``, which is
hashed as bytes. Limit: the hash covers the names in ``PROJECTORS`` and the
pattern names, not the source of ``intake.py`` or the regexes of the extra
patterns (the safety source hash does cover those regexes).
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from superclaude.cli.review.handoff import chunking, intake, safety
from superclaude.cli.review.handoff.roles import Budget

POLICY_SCHEMA = "handoff-policy/1"
BRIEF_COUNT = 4  # chunk, assembler, reviewer and output-contract briefs


@dataclass(frozen=True)
class RunInputs:
    """The values of one run that live outside this package.

    The hashes are the sha256 hex of the files named; ``schema_ids`` lists every
    schema id the run writes; ``assembly_rules`` is any JSON-able value.
    """

    tiers_sha256: str
    roles_sha256: str
    template_sha256: str
    brief_sha256: Mapping[str, str]  # brief name -> sha256, exactly four
    schema_ids: Sequence[str]
    assembly_rules: Any
    budget: Budget = field(default_factory=Budget)


def _intake_rules() -> dict[str, Any]:
    return {
        "frozen_file": intake.FROZEN_FILE,
        "sniff_lines": intake.SNIFF_LINES,
        "sniff_percent": intake.SNIFF_PERCENT,
        "last_prompts": intake.LAST_PROMPTS,
        "stub_type_chars": intake.STUB_TYPE_CHARS,
        "label": intake.LABEL,
        "thinking_blocks": list(intake.THINKING_BLOCKS),
        "tool_input_keys": list(intake.TOOL_INPUT_KEYS),
        "default_cut": dataclasses.asdict(intake.DEFAULT_CUT),
        "prompt_cut": dataclasses.asdict(intake.PROMPT_CUT),
        "projectors": sorted(intake.PROJECTORS),
    }


def _safety_rules() -> dict[str, Any]:
    source = Path(safety.__file__).read_bytes()
    return {
        "pattern_names": sorted(
            name
            for name, _pat, _shared in [
                *safety._PATTERNS,
                *safety._LAST_PASS_PATTERNS,
            ]
        ),
        "key_deny_name": safety.KEY_DENY_NAME,
        "key_deny_words": list(safety.KEY_DENY_WORDS),
        "max_passes": safety.MAX_PASSES,
        "unscannable_marker": safety.UNSCANNABLE_MARKER,
        "source_sha256": hashlib.sha256(source).hexdigest(),
    }


def _chunk_rules(budget: Budget) -> dict[str, Any]:
    return {
        "budget": dataclasses.asdict(budget),
        "pair_span": chunking.PAIR_SPAN,
        "prompt_zone_percent": chunking.PROMPT_ZONE_PERCENT,
        "skeleton_prompt_chars": chunking.SKELETON_PROMPT_CHARS,
        "tier_limits": {str(k): list(v) for k, v in chunking.TIER_LIMITS.items()},
    }


def policy_sha256(run_inputs: RunInputs) -> str:
    """Return the sha256 hex of every rule that shapes a run."""
    if len(run_inputs.brief_sha256) != BRIEF_COUNT:
        raise ValueError(
            f"expected {BRIEF_COUNT} brief hashes, got {len(run_inputs.brief_sha256)}"
        )
    document = {
        "schema": POLICY_SCHEMA,
        "intake": _intake_rules(),
        "safety": _safety_rules(),
        "chunks": _chunk_rules(run_inputs.budget),
        "tiers_sha256": run_inputs.tiers_sha256,
        "roles_sha256": run_inputs.roles_sha256,
        "template_sha256": run_inputs.template_sha256,
        "briefs": dict(run_inputs.brief_sha256),
        "schema_ids": sorted(run_inputs.schema_ids),
        "assembly_rules": run_inputs.assembly_rules,
    }
    canonical = json.dumps(document, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
