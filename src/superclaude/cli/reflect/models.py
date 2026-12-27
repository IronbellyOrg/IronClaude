"""Reflect-wrapper data models -- domain types for ``superclaude reflect run``.

Standalone dataclasses + the 4-state ``Verdict`` enum consumed by the thin
fail-closed wrapper around the POST ``/sc:reflect`` gate. These types are the
shared vocabulary between ``config.py`` (input resolution), ``contract.py``
(verdict derivation), and ``runner.py`` (orchestration).

Isolation guardrails (NFR-1 thinness, Risk Section 10):
- No imports from other CLI runner packages.
- Zero ``async def`` / ``await`` anywhere in the package.
- This module imports nothing from ``commands.py`` / ``runner.py`` /
  ``config.py`` / ``contract.py`` -- it is types only.

The exit-code mapping is the load-bearing fail-closed contract (spec Section 6):
``pass`` -> 0 (the ONLY exit-0 path), ``halted`` -> 10, ``degraded`` -> 11,
``blocked`` -> 2.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path


class Verdict(str, Enum):
    """The 4-state fail-closed verdict derived from ``return-contract.yaml``.

    Ordering is decided by ``contract.derive_verdict`` (first-match-wins:
    blocked -> degraded -> halted -> pass). Only ``PASS`` exits zero.
    """

    PASS = "pass"
    HALTED = "halted"
    DEGRADED = "degraded"
    BLOCKED = "blocked"

    @property
    def exit_code(self) -> int:
        """Process exit code for this verdict (spec Section 6 table).

        pass -> 0, halted -> 10, degraded -> 11, blocked -> 2.
        """
        return {
            Verdict.PASS: 0,
            Verdict.HALTED: 10,
            Verdict.DEGRADED: 11,
            Verdict.BLOCKED: 2,
        }[self]

    @property
    def is_promotable(self) -> bool:
        """True only for a clean, full, non-degraded Tier-2 pass."""
        return self is Verdict.PASS


@dataclass
class ReflectConfig:
    """Resolved launch inputs for one ``superclaude reflect run`` invocation.

    Produced by ``config.resolve_config`` from CLI args + tasklist frontmatter
    + git state. Consumed by ``runner.ReflectRunner`` to build the
    ``/sc:reflect`` prompt and construct ``ClaudeProcess``.
    """

    tasklist_path: Path
    base: str
    head: str
    spec_path: Path | None
    depth: str
    executor_model: str | None
    output_dir: Path
    model: str
    timeout_seconds: int
    max_turns: int
    promote: bool
    allow_single_vendor: bool
    tmux: bool
    dry_run: bool
    print_command: bool
    resume: bool
    # Auto-fix evolution (D1/D3/D6): appended AFTER all existing non-default
    # fields to respect the dataclass field-ordering rule.
    base_override: str | None
    fix: bool
    max_fix_iterations: int
    # §5.1 `--transport`: enum `{openai_compat, stub}`; default
    # `openai_compat`; Tier-2 worker transport where `stub` is the
    # deterministic, network-free, credit-free CI lane.
    transport: str = "openai_compat"
    # §5.1 `--reviewers`: int; default `3`; Tier-2 reviewer slots,
    # clamped to `[2,4]` except `1` is the negative-witness case.
    reviewers: int = 3
    # L2 reviewer-isolation snapshot gate (`--isolate-reviewers`). PINNED OFF by
    # default (flag-gated opt-in) so today's #153 dirty-tree-audit behavior is
    # preserved and the Phase-9 POST gate is not self-bricked. When True, the
    # runner STOPs on a non-committable target and otherwise grounds reviewers in
    # a `git worktree` snapshot. `audit_tree_dirty` is the COR-5 probe result
    # (only meaningful when `isolate_reviewers` is True; False otherwise).
    isolate_reviewers: bool = False
    audit_tree_dirty: bool = False
    # Set by ``runner.run()`` AFTER a successful snapshot is created: the path the
    # two ClaudeProcess review children (Tier-1 audit + adversarial scorer) ground
    # in as their CWD. The text-in/out Tier-2 swarm workers hold no CWD and read the
    # live tasklist path (telemetry reports `snapshot-children-only`). None when
    # isolation is off or the gate STOPped (no child launches then).
    reviewer_grounding_root: Path | None = None
    # FR-RH1 (UC-2): contracted-sink reachability gate enabled; default True
    reachability: bool = True
    # §7.2 Tier-2 fallback model ladder: after primary normalize, bounded
    # T1Model01 -> T1Model02 quorum top-up so a single transient primary reviewer
    # failure no longer collapses a deep run to Tier-1. Defaulted so every existing
    # ``ReflectConfig(...)`` construction site stays valid; `resolve_config` derives
    # the effective enablement (stub transport defaults OFF).
    tier2_fallback_enabled: bool = True
    tier2_fallback_ladder: tuple[str, ...] = ("T1Model01", "T1Model02")
    tier2_fallback_max_attempts: int = 2

    @property
    def contract_path(self) -> Path:
        """Pinned location of the contract the wrapper parses (FR-4/FR-5)."""
        return self.output_dir / "return-contract.yaml"


@dataclass
class ReflectResult:
    """Derived verdict + write-back outcome for one wrapper run.

    Built by ``contract.derive_verdict`` (verdict + reason + contract reads)
    and finalized by ``runner`` (``write_status`` after the frontmatter
    write-back). The command keys its process exit off ``verdict.exit_code``.
    """

    verdict: Verdict
    status: str | None
    tier_reached: int | None
    reason: str
    report_path: str | None
    contract_path: str | None
    deviations: dict[str, int] = field(default_factory=dict)
    child_exit_code: int | None = None
    write_status: str = ""
    # Auto-fix loop bookkeeping (D1/D3/FR-3) + consumed remediation pointer
    # (FR-8). Defaulted so all 7 `ReflectResult(...)` construction sites in the
    # reflect package (total across commands.py, runner.py, contract.py) stay valid.
    fix_iterations: int = 0
    fix_converged: bool = False
    # Contract 1.8.0: the ``sc:workflow`` tasklist ``<slug>.md`` the wrapper runs via
    # ``/sc:implement``.
    remediation_plan_path: str | None = None
    # L2 reviewer-isolation telemetry (pure telemetry — does NOT alter the verdict;
    # the STOP happens in the runner before derive_verdict). Defaulted so all
    # 7 `ReflectResult(...)` construction sites in the reflect package stay valid.
    # reviewer_isolation: "disabled" (flag off)
    #   | "snapshot-children-only" (a snapshot was created and the two ClaudeProcess
    #     review children — Tier-1 audit child + adversarial scorer — are
    #     snapshot-`cwd`-grounded, while the text-in/out swarm workers still read the
    #     live tasklist path; the honest value, supersedes the pre-D1 overclaiming
    #     "snapshot")
    #   | "stopped-precondition" (gate STOPped before launch).
    reviewer_isolation: str = "disabled"
    audit_tree_dirty: bool = False
    reviewer_grounding_root: str | None = None
    # FX7 additive honest-accounting visibility siblings. Defaulted so all 7
    # `ReflectResult(...)` construction sites in the reflect package (total across
    # commands.py, runner.py, contract.py) stay valid; absent-on-old contracts flow as
    # False (unverified / fail-closed). These are visibility-only — they do NOT
    # alter the verdict (the verdict-DEGRADE routings they would inform are
    # deferred to needs_human_decision PENDINGs).
    verification_verified: bool = False
    reviewers_verified: bool = False
    regression_verified: bool = False
    # B2: config-error / runner-error observability. Sidecar-only — carries
    # str(exc)[:500] of the underlying cause; serialized in write_sidecar but
    # NEVER in the committable reflect_post frontmatter (see runner._build_reflect_post_value).
    error_detail: str | None = None
    # Digest of the audited task file (without ``reflect_post``); ``--resume`` needs it.
    task_sha256: str | None = None

    @property
    def outcome(self) -> str:
        """``"success"`` only for a passing verdict; else ``"failed"``."""
        return "success" if self.verdict is Verdict.PASS else "failed"
