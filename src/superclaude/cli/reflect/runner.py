"""Reflect-wrapper thin orchestrator + atomic race-safe frontmatter write-back.

``ReflectRunner.run`` is the THIN orchestration path (NFR-1, no reflect-logic
duplication): derive -> preflight -> build prompt + ``ClaudeProcess`` -> launch
-> parse contract -> derive verdict (delegated to ``contract.py``) -> atomic
race-safe frontmatter write-back (FR-6) + ``wrapper-result.yaml`` sidecar (FR-7).

Isolation guardrails:
- No imports from other CLI runner packages.
- Zero ``async def`` / ``await``.
- The only reflect-launch path is ``ClaudeProcess`` (subprocess) -- never an
  Agent/Task surface (NFR-7).

The ``_IndentDumper`` is copied locally (lower coupling than importing the
private symbol from ``recommend.cache``); the atomic writer uses a randomized
same-dir temp name so parallel sessions never collide on a deterministic
``.tmp`` suffix.
"""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import uuid
from datetime import datetime, timezone
from pathlib import Path

import yaml

from superclaude.cli.pipeline.process import ClaudeProcess

from .change_input import ReviewInputError, collect_review_input
from .config import (
    create_review_snapshot,
    teardown_review_snapshot,
    tree_unchanged_since_head,
)
from .contract import classify_fix, derive_verdict, parse_contract
from .ensemble import (
    ADVERSARIAL_SUBRUN_DIR,
    REFLECT_REVIEW_LENS,
    SWARM_SUBRUN_DIR,
    build_adversarial_prompt,
    build_worker_prompt,
    run_tier2_ensemble,
)
from .models import ReflectConfig, ReflectResult, Verdict

# The three model-class aliases reflect resolves at Wave 0 for Tier-2 topology.
_MODEL_ALIAS_ENV_VARS = (
    "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL",
)

# First ``---...---`` frontmatter block (preamble-tolerant, non-greedy).
_FRONTMATTER_RE = re.compile(r"^---[ \t]*\n(.*?)\n---[ \t]*$", re.MULTILINE | re.DOTALL)
# Top-level ``reflect_post:`` key line (column-0, no indent).
_REFLECT_POST_KEY_RE = re.compile(r"^reflect_post\s*:")

# FR-2 / contract Section 3.1 recursion breaker. Exported == "1" into EVERY child
# the wrapper spawns inside the fix subtree (the audit AND the auto-run /sc:implement), so
# any nested ``superclaude reflect run`` terminal gate self-suppresses (exits 0).
# The audit is ``/sc:reflect`` (NOT ``superclaude reflect run``) so it does NOT
# self-suppress; only the auto-run ``/sc:implement``'s OWN terminal gate does.
_WRAPPER_MARKER = "SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE"

# Unchecked MDTM checklist item (``- [ ]``) -- the phase-incompleteness signal for
# the preflight guard (R-002 D-I1). A ``- [x]`` item does NOT match.
_UNCHECKED_ITEM_RE = re.compile(r"^\s*- \[ \]", re.MULTILINE)
# A fenced code block (```` ```/~~~ ````...same-fence). Stripped from the scan region so
# a ``- [ ]`` shown as an EXAMPLE inside a fence is not mistaken for a real unchecked
# checklist item (which would spuriously over-block a complete phase).
_FENCED_CODE_RE = re.compile(
    r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$", re.MULTILINE | re.DOTALL
)

# Depths whose audit runs as the Tier-2 reviewer ensemble. ``resolve_config`` floors
# ``quick`` to ``standard``, so every CLI run falls in this set.
_TIER2_DEPTHS = frozenset({"standard", "deep"})


class _IndentDumper(yaml.SafeDumper):
    """SafeDumper that indents block sequences under their key (yamllint-conformant).

    PyYAML's default places a block sequence's ``-`` at the parent key's indent,
    which the repo yamllint config (``indent-sequences: true``) rejects.
    Overriding ``increase_indent`` to never go indentless emits ``key:\\n  - item``.
    """

    def increase_indent(self, flow=False, indentless=False):  # noqa: N802 (PyYAML API)
        return super().increase_indent(flow, False)


def _atomic_write_text(path: Path, text: str) -> None:
    """Atomically write ``text`` to ``path`` (randomized same-dir temp + os.replace).

    Uses a randomized same-directory temp name (NOT a deterministic ``.tmp``
    suffix, which collides under parallel sessions) so ``os.replace`` stays
    atomic and the worktree-concurrency last-write-wins window is bounded. A
    ``finally`` block removes a leftover temp file if ``os.replace`` never ran.
    """
    parent = path.parent
    parent.mkdir(parents=True, exist_ok=True)
    tmp = parent / f".{path.name}.tmp.{os.getpid()}.{uuid.uuid4().hex}"
    try:
        tmp.write_text(text, encoding="utf-8")
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def _build_reflect_post_value(
    result: ReflectResult, *, head: str, reviewed_at: str
) -> dict:
    """Build the §6 structured ``reflect_post`` mapping (field order is fixed)."""
    run_id = reviewed_at
    if result.contract_path:
        run_id = Path(result.contract_path).parent.name or reviewed_at
    deviations = result.deviations or {}
    return {
        "verdict": result.verdict.value,
        "status": result.status,
        "run_id": run_id,
        "tier_reached": result.tier_reached,
        "report": result.report_path,
        "contract": result.contract_path,
        "reason": result.reason,
        "deviations": {
            "authorized": int(deviations.get("authorized", 0) or 0),
            "necessary": int(deviations.get("necessary", 0) or 0),
            "drift": int(deviations.get("drift", 0) or 0),
            "regression": int(deviations.get("regression", 0) or 0),
        },
        "head": head,
        "reviewed_at": reviewed_at,
        # FX7 additive: honest-accounting visibility siblings, APPENDED at the end so
        # the existing key order (test_writeback.py:80-91 asserts presence, not exact) is
        # preserved. Absent-on-old blocks read as False (unverified) downstream.
        "verification_verified": result.verification_verified,
        "reviewers_verified": result.reviewers_verified,
        "regression_verified": result.regression_verified,
        "task_sha256": result.task_sha256,
    }


def _tasklist_digest(tasklist_path: Path) -> str | None:
    """sha256 of the task file with its ``reflect_post:`` block removed."""
    try:
        text = tasklist_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError):
        return None
    fm_match = _FRONTMATTER_RE.match(text)
    if fm_match is not None:
        lines = fm_match.group(1).split("\n")
        for start, line in enumerate(lines):
            if _REFLECT_POST_KEY_RE.match(line):
                end = start + 1
                while end < len(lines) and lines[end].startswith((" ", "\t")):
                    end += 1
                del lines[start:end]
                break
        text = text[: fm_match.start(1)] + "\n".join(lines) + text[fm_match.end(1) :]
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write_reflect_post(
    tasklist_path: Path,
    result: ReflectResult,
    *,
    head: str,
    reviewed_at: str,
) -> str:
    """Atomically replace ONLY the ``reflect_post:`` frontmatter block (FR-6).

    Reads the tasklist bytes once, string-splices the new ``reflect_post:``
    block in place (preserving every other byte of the frontmatter AND the
    entire markdown body), then applies the compare-before-write race guard:
    if the on-disk bytes changed since the read, does NOT overwrite and returns
    ``"frontmatter-stale"`` (the caller writes the sidecar and exits non-zero).
    Otherwise atomically writes and returns ``"written"``.

    Only the ``reflect_post:`` block is re-serialized (with ``_IndentDumper``,
    block style per OQ5) -- sibling frontmatter keys are never re-dumped, so
    they stay byte-for-byte identical. ``extract_frontmatter`` is deliberately
    NOT used (it drops the nested ``deviations`` mapping).
    """
    raw = tasklist_path.read_bytes()
    # F1: normalize CRLF -> LF for matching + splice-index computation, mirroring
    # the canonical ``extract_frontmatter`` parser (frontmatter.py). ``raw`` (the
    # ORIGINAL bytes) is preserved for the race guard below. FR-6 byte-preservation
    # is about not corrupting/reordering body CONTENT, not preserving CR bytes:
    # we normalize the whole working text to LF and write LF-consistent output.
    text = raw.decode("utf-8").replace("\r\n", "\n")

    # ``match``, not ``search``: a later ``---`` block in the body is never ours.
    fm_match = _FRONTMATTER_RE.match(text)
    if fm_match is None:
        return "frontmatter-missing"

    value = _build_reflect_post_value(result, head=head, reviewed_at=reviewed_at)
    dumped = yaml.dump(
        {"reflect_post": value},
        Dumper=_IndentDumper,
        sort_keys=False,
        default_flow_style=False,
        allow_unicode=True,
    )
    dumped_lines = dumped.rstrip("\n").split("\n")

    body = fm_match.group(1)
    lines = body.split("\n")
    start_idx: int | None = None
    for i, line in enumerate(lines):
        if _REFLECT_POST_KEY_RE.match(line):
            start_idx = i
            break

    if start_idx is None:
        # No existing reflect_post: key -- append the block to the frontmatter.
        new_lines = lines + dumped_lines
    else:
        end_idx = start_idx + 1
        while end_idx < len(lines) and lines[end_idx].startswith((" ", "\t")):
            end_idx += 1
        new_lines = lines[:start_idx] + dumped_lines + lines[end_idx:]

    new_body = "\n".join(new_lines)
    new_text = text[: fm_match.start(1)] + new_body + text[fm_match.end(1) :]

    # RACE GUARD: do not overwrite if the file changed since we read it.
    if tasklist_path.read_bytes() != raw:
        return "frontmatter-stale"

    _atomic_write_text(tasklist_path, new_text)
    return "written"


def write_sidecar(
    output_dir: Path,
    result: ReflectResult,
    *,
    env_alias_count: int,
    write_status: str,
) -> Path:
    """Write the ``wrapper-result.yaml`` sidecar (FR-7) -- ALWAYS, any verdict.

    The sidecar is the dual gate signal that survives even when the frontmatter
    write fails: it records the derived verdict, raw status, tier, reason,
    report/contract paths, deviations, the child exit code, the preflight
    ``env_alias_count`` (distinct models named by the three model aliases in the
    exact child env, an unset alias counting as Claude Code's built-in; see
    :func:`count_model_aliases`), and the frontmatter ``write_status``. Returns the sidecar path.
    """
    deviations = result.deviations or {}
    data = {
        "verdict": result.verdict.value,
        "status": result.status,
        "tier_reached": result.tier_reached,
        "reason": result.reason,
        "report": result.report_path,
        "contract": result.contract_path,
        "deviations": {
            "authorized": int(deviations.get("authorized", 0) or 0),
            "necessary": int(deviations.get("necessary", 0) or 0),
            "drift": int(deviations.get("drift", 0) or 0),
            "regression": int(deviations.get("regression", 0) or 0),
        },
        "child_exit_code": result.child_exit_code,
        "env_alias_count": env_alias_count,
        "write_status": write_status,
        # FR-3: auto-fix loop bookkeeping (sidecar-only; NOT in reflect_post: per U5).
        "fix_iterations": result.fix_iterations,
        "fix_converged": result.fix_converged,
        # L2 reviewer-isolation telemetry (sidecar is the ONLY guaranteed emission on
        # a precondition STOP, where no reflect contract is produced). Pure telemetry —
        # does NOT alter the verdict. Mirrors the U5 fix_* sidecar-only precedent.
        "reviewer_isolation": result.reviewer_isolation,
        "audit_tree_dirty": result.audit_tree_dirty,
        "reviewer_grounding_root": result.reviewer_grounding_root,
        # FX7 additive: honest-accounting visibility siblings (append-only).
        "verification_verified": result.verification_verified,
        "reviewers_verified": result.reviewers_verified,
        "regression_verified": result.regression_verified,
        # B2: config-error / runner-error cause (sidecar-only; NOT in reflect_post:
        # per the U5 precedent — deliberately absent from _build_reflect_post_value).
        "error_detail": result.error_detail,
    }
    sidecar_path = output_dir / "wrapper-result.yaml"
    _atomic_write_text(
        sidecar_path,
        yaml.dump(
            data,
            Dumper=_IndentDumper,
            sort_keys=False,
            default_flow_style=False,
            allow_unicode=True,
        ),
    )
    return sidecar_path


def _child_env() -> dict[str, str]:
    """Reconstruct the EXACT env the child reflect will see (FR-10/FR-11).

    Builds a throwaway ``ClaudeProcess`` and calls its public, side-effect-free
    ``build_env()`` so the alias count matches what the child sees. Do NOT scrub
    env by hand -- ``build_env`` already pops ``CLAUDECODE`` /
    ``CLAUDE_CODE_ENTRYPOINT`` and preserves HOME/MCP/``ANTHROPIC_DEFAULT_*``.
    """
    probe = ClaudeProcess(
        prompt="",
        output_file=Path(os.devnull),
        error_file=Path(os.devnull),
    )
    return probe.build_env()


# Claude Code's own alias for each slot, used when the env var is unset.
_BUILTIN_ALIASES = ("opus", "sonnet", "haiku")


def count_model_aliases(env: dict[str, str]) -> int:
    """Count the distinct model classes behind the three model aliases.

    Each ``ANTHROPIC_DEFAULT_*_MODEL`` that is set names its model; an unset one
    falls back to Claude Code's built-in alias (``opus``/``sonnet``/``haiku``),
    which Claude Code resolves itself. Coder issue #270 removes all three env
    vars, so counting only the set ones would drop every Coder run to Tier-1.
    The count is below 3 only when two aliases carry the identical string; a
    built-in alias and an explicit id for the same model (``opus`` and
    ``claude-opus-5-6``) are not detected as the same.

    ≥3 distinct classes -> full Tier-2 diversity; 2 -> degraded; 1 -> T1-only
    (research 08 §4). The count is recorded in the sidecar; low counts surface
    as a ``degraded`` verdict via the contract, not as a preflight blocker.
    """
    resolved = {
        (env.get(var) or "").strip() or builtin
        for var, builtin in zip(_MODEL_ALIAS_ENV_VARS, _BUILTIN_ALIASES)
    }
    return len(resolved)


def _phase_incomplete_blocker(tasklist_path: Path) -> str | None:
    """Return ``"phase-incomplete"`` iff an unchecked ``- [ ]`` item appears BEFORE
    the reflect-gate boundary token; else ``None`` (fail-open) (R-002 D-I1).

    Defensive: reads + CRLF-normalizes the tasklist (``None`` on ``OSError`` or an
    undecodable ``UnicodeDecodeError`` -- fail-open on an unreadable file), strips
    the leading frontmatter so a ``- [ ]`` inside frontmatter cannot false-trigger,
    and locates the FIRST OCCURRENCE (character offset) of the boundary token
    (``_WRAPPER_MARKER`` or the substring ``superclaude reflect run``). If no boundary
    token is found (``### T`` shapes / advisory runs carry no in-file completion marker), returns
    ``None`` (fail-open). Otherwise returns ``"phase-incomplete"`` iff any ``- [ ]``
    item exists in the body region BEFORE that boundary. The gate item itself and the
    trailing Done-transition item sit AT/AFTER the boundary and are positionally
    excluded, so a legitimate gate run never self-blocks. Frontmatter ``status`` is
    NEVER consulted (it is ``Doing`` by construction at gate time). No other
    runner's parser is imported (reflect isolation guardrail).
    """
    try:
        text = tasklist_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    text = text.replace("\r\n", "\n")
    # Strip a leading frontmatter block so its contents can't false-trigger -- but ONLY
    # when it is at the very START of the file (``.match``, NOT ``.search``). ``.search``
    # could match a later ``--- ... ---`` block (a body thematic break / YAML example)
    # and wrongly drop real pre-gate checklist items, letting an incomplete phase
    # fail-open.
    fm_match = _FRONTMATTER_RE.match(text)
    if fm_match is not None:
        body = text[fm_match.end() :]
    else:
        body = text
    # Locate the reflect-gate boundary. PREFER the specific recursion-breaker marker
    # (``SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE``) -- it is unlikely to appear in prose;
    # only fall back to the less-specific ``superclaude reflect run`` substring when
    # the marker is absent. Taking the earliest occurrence of EITHER token let a prose
    # mention of the command (earlier than the real gate item) set a false-early
    # boundary, skipping unchecked items and spuriously failing open.
    token_idx = body.find(_WRAPPER_MARKER)
    if token_idx == -1:
        token_idx = body.find("superclaude reflect run")
        if token_idx == -1:
            return None  # fail-open: no in-file completion signal to judge.
    # Anchor the boundary at the START of the token's LINE, not its character offset.
    # The gate item carries the token AFTER its ``- [ ]`` prefix on the same line, so a
    # mid-line char offset would leave that prefix inside ``pre_boundary`` and the guard
    # would self-block a legitimate gate run (the gate + trailing Done items must be
    # positionally excluded, per the docstring guarantee).
    boundary = body.rfind("\n", 0, token_idx) + 1
    pre_boundary = body[:boundary]
    # Ignore ``- [ ]`` shown inside fenced code blocks (examples / quoted syntax) -- only
    # real checklist items count. The boundary was located on the UN-stripped body above,
    # so a fenced gate command is never lost by this strip.
    pre_boundary = _FENCED_CODE_RE.sub("", pre_boundary)
    if _UNCHECKED_ITEM_RE.search(pre_boundary):
        return "phase-incomplete"
    return None


def preflight(config: ReflectConfig) -> str | None:
    """Validate launch prerequisites; return a blocker slug or ``None``.

    Asserts the ``claude`` binary is present (before launch) and the resolved
    inputs are sane (tasklist present, base/head resolved). Returns a short slug
    the caller routes to ``blocked`` (e.g. ``"claude-binary-missing"``,
    ``"base-unresolved"``), or ``None`` on success.

    This function does NOT construct ``ClaudeProcess`` so it is safe in the
    FR-12 dry-run/print path; the exact-child-env alias count is taken via
    ``_child_env()`` on the real launch path only. No env scrubbing is performed
    (FR-10 -- the default ``ClaudeProcess(env_vars=None)`` already provides the
    bare real-env overlay).
    """
    if shutil.which("claude") is None:
        return "claude-binary-missing"
    if not config.tasklist_path.is_file():
        return "tasklist-missing"
    if not config.base:
        return "base-unresolved"
    if not config.head:
        return "head-unresolved"
    incomplete = _phase_incomplete_blocker(config.tasklist_path)
    if incomplete is not None:
        return incomplete
    return None


def _read_existing_reflect_post(tasklist_path: Path) -> dict | None:
    """Parse the existing ``reflect_post`` mapping from the frontmatter (G2).

    Parses the ``reflect_post:`` block directly (NOT via ``extract_frontmatter``,
    which drops the nested mapping). Returns the mapping (or ``None`` when no
    parseable block is present / the value is not a mapping, e.g. ``PENDING``).
    """
    try:
        text = tasklist_path.read_text(encoding="utf-8")
    except OSError:
        return None
    # F1: normalize CRLF -> LF before matching (mirror extract_frontmatter) so a
    # CRLF-saved tasklist's reflect_post block parses (read-only path, no write).
    text = text.replace("\r\n", "\n")
    fm_match = _FRONTMATTER_RE.match(text)
    if fm_match is None:
        return None
    lines = fm_match.group(1).split("\n")
    start_idx: int | None = None
    for i, line in enumerate(lines):
        if _REFLECT_POST_KEY_RE.match(line):
            start_idx = i
            break
    if start_idx is None:
        return None
    end_idx = start_idx + 1
    while end_idx < len(lines) and lines[end_idx].startswith((" ", "\t")):
        end_idx += 1
    block = "\n".join(lines[start_idx:end_idx])
    try:
        parsed = yaml.safe_load(block)
    except yaml.YAMLError:
        return None
    if isinstance(parsed, dict):
        value = parsed.get("reflect_post")
        return value if isinstance(value, dict) else None
    return None


class ReflectRunner:
    """Thin orchestrator: derive -> preflight -> launch -> parse -> write-back.

    Constructed from a resolved ``ReflectConfig``. ``run()`` is the single
    entrypoint. It never classifies deviations or applies a tier rubric -- all
    verdict logic is delegated to ``contract.derive_verdict`` (NFR-1 thinness).
    """

    def __init__(self, config: ReflectConfig) -> None:
        self.config = config

    # -- prompt + dry-run preview -----------------------------------------

    def _build_prompt(self) -> str:
        """Compose the §8 ``/sc:reflect`` stdin prompt (real reflect flags only)."""
        config = self.config
        parts = ["/sc:reflect", "--mode", "post"]
        # FR-9: --no-promote is the hard default; dropped only on --promote.
        if not config.promote:
            parts.append("--no-promote")
        # FR-RH1: forward --no-reachability to /sc:reflect ONLY when disabled
        if not config.reachability:
            parts.append("--no-reachability")
        # Pass <BASE> as a SINGLE ref (not <BASE>..HEAD) so reflect diffs it
        # against the current WORKING TREE -- this captures uncommitted/staged
        # task work (the usual /sc:implement outcome), which a commit-range silently
        # misses (#153). <BASE> is start_commit when present, else merge-base
        # (config._resolve_base) -- the tightest correct scope, de-ranged but
        # NOT downgraded to unconditional merge-base.
        parts += ["--diff", config.base]
        parts += ["--tasklist", str(config.tasklist_path)]
        if config.spec_path is not None:
            parts += ["--spec", str(config.spec_path)]
        parts += ["--depth", config.depth]
        # FR-1: under --fix, reflect AUTHORS (never runs) the corrective sc:workflow
        # plan and emits its path (`remediation_plan_path`); the wrapper auto-runs it
        # via /sc:implement. One route at every depth.
        if config.fix:
            parts.append("--remediate")
        if config.executor_model:
            parts += ["--executor-model", config.executor_model]
        parts += ["--output", str(config.output_dir)]
        return " ".join(parts)

    def _claude_argv_preview(self) -> str:
        """Render the ``claude`` argv for dry-run WITHOUT constructing ClaudeProcess.

        F6: byte-matches ``ClaudeProcess.build_command()`` (pipeline/process.py)
        flag set AND order so ``--print-command`` shows the argv that actually
        runs. The FR-12 dry-run-never-constructs guarantee forbids building a real
        ``ClaudeProcess`` here (enforced by ``test_dry_run_never_launches``).

        L1b (design (a)): the Tier-1 grounded-audit child runs under the
        restricted reviewer profile (``reviewer_profile=True``), so its argv DROPS
        ``--dangerously-skip-permissions`` AND ``--tools default``. The order is
        mirrored literally to the restricted ``build_command()`` output: ``--print
        --verbose --no-session-persistence --max-turns <N> --output-format
        stream-json [--model <M>]`` (``--model`` appended last, only when set,
        matching the builder's conditional).
        """
        config = self.config
        argv = (
            "claude --print --verbose "
            "--no-session-persistence "
            f"--max-turns {config.max_turns} --output-format stream-json"
        )
        if config.model:
            argv += f" --model {config.model}"
        return argv

    def _preview_text(self) -> str:
        """Render what ``--print-command`` / ``--dry-run`` print for the route that runs.

        Launch-free (FR-12): it builds text only. It never constructs a process,
        creates the output directory, reads the environment or builds a transport.
        On the legacy route the text is the argv line plus the ``/sc:reflect`` prompt.
        On the ensemble route it is the reviewer brief (sent through the transport)
        and the conditional scorer (``claude`` argv plus ``/sc:adversarial`` stdin);
        the reviewer paths in the scorer stdin are symbolic because the real files
        do not exist yet.
        """
        config = self.config
        argv = self._claude_argv_preview()
        if not self._uses_ensemble_route():
            return argv + "\n" + self._build_prompt()

        if config.tier2_fallback_enabled:
            fallback = f"on (ladder {' -> '.join(config.tier2_fallback_ladder)})"
        else:
            fallback = "off"
        isolate = "on" if config.isolate_reviewers else "off"
        try:
            review = collect_review_input(config)
        except ReviewInputError as exc:
            brief = f"(no brief: {exc}; a real run would launch no reviewer)"
            review = None
            self._preview_blocker = "review-input-unreadable"
        else:
            brief = build_worker_prompt(config, review)

        # Settings that reach neither a reviewer brief nor the scorer stdin here.
        unused = []
        if config.spec_path is not None:
            unused.append("spec_path")
        if config.executor_model:
            unused.append("executor_model")
        if not config.reachability:
            unused.append("--no-reachability")
        if config.fix:
            unused.append("--fix")

        swarm_dir = config.output_dir / SWARM_SUBRUN_DIR
        symbolic_paths = [
            f"{swarm_dir}/{REFLECT_REVIEW_LENS}-{i:02d}-<model>.final.md"
            for i in range(max(config.reviewers, 2))
        ]
        scorer_stdin = build_adversarial_prompt(
            symbolic_paths, config.output_dir / ADVERSARIAL_SUBRUN_DIR
        )

        lines = [
            "Tier 2 ensemble route (preview only: nothing is launched and no "
            "output directory is created)",
            f"depth={config.depth} transport={config.transport} "
            f"reviewers={config.reviewers} fallback={fallback} "
            f"isolate_reviewers={isolate}",
        ]
        if unused:
            lines.append(
                "Set but carried by no reviewer or scorer prompt on this route: "
                + ", ".join(unused)
            )
        if review is not None and review.incomplete:
            lines.append(
                "The reviewers would not see the whole change, so the run cannot pass. "
                "Not sent: "
                + (
                    ", ".join(f"{p} ({why})" for p, why in review.left_out)
                    or "the part over the length limit"
                )
            )
        lines += [
            "",
            "[1/2] REVIEWERS - sent through the transport (not through claude); "
            "the same brief goes to every reviewer slot and to every fallback "
            "reviewer",
            "--- reviewer brief ---",
            brief,
            "--- end reviewer brief ---",
            "",
            "[2/2] SCORER (conditional: runs only when at least 2 reviewers "
            "succeed; with reviewers=1 that needs fallback reviewers to succeed "
            "after a primary failure)",
            f"argv: {argv}",
            f"stdin: {scorer_stdin}",
            "note: the reviewer paths above are the primary reviewer slots, shown "
            f"symbolically; the real files are {swarm_dir}/{REFLECT_REVIEW_LENS}-"
            "00-<model>.final.md and so on. With fallback on, each fallback reviewer "
            f"that succeeds (files under {swarm_dir}/fallback-<slot>/) adds one more "
            "path to both lists, so the real lists can be longer than shown",
        ]
        return "\n".join(lines)

    # -- orchestration ----------------------------------------------------

    def _uses_ensemble_route(self) -> bool:
        """True when the audit takes the Tier-2 ensemble route (spec section 9).

        Decided by depth alone. The launch and the dry-run preview both ask this.
        """
        return self.config.depth in _TIER2_DEPTHS

    def _audit_once(self) -> ReflectResult:
        """Launch one reflect audit, parse the pinned contract, derive verdict.

        FR-RH2.1: a real Tier-2 audit (``expected_tier == 2``) forms the reviewer
        ensemble via the swarm dispatch library (``ensemble.run_tier2_ensemble``)
        rather than a single in-process ``claude -p`` fan-out. The Tier-1 grounded
        pass keeps its single ``ClaudeProcess`` launch unchanged.
        """
        config = self.config
        expected_tier = 2 if config.depth in _TIER2_DEPTHS else 1
        config.output_dir.mkdir(parents=True, exist_ok=True)
        if self._uses_ensemble_route():
            # FR-RH2.2: the ensemble builds the reflect-review lens brief per
            # worker from `config`; the `/sc:reflect` slash command is a
            # Claude-Code artifact, not a proxy-worker prompt, so it is NOT passed.
            run_tier2_ensemble(config)
            rc = 0
        else:
            # The reflect Tier-1 grounded pass (`/sc:reflect` via
            # `ClaudeProcess`) is unchanged.
            proc = ClaudeProcess(
                prompt=self._build_prompt(),
                output_file=config.output_dir / "reflect-stdout.json",
                error_file=config.output_dir / "reflect-stderr.log",
                model=config.model,
                timeout_seconds=config.timeout_seconds,
                max_turns=config.max_turns,  # G1: explicit, never the primitive's 100.
                output_format="stream-json",
                # Contract 3.1: marker exported into the audit child too. The audit is
                # /sc:reflect (not `superclaude reflect run`), so it does NOT self-suppress;
                # build_env() overlays this on the full inherited env (process.py:97-112).
                env_vars={_WRAPPER_MARKER: "1"},
                # L1b (design (a)): this Tier-1 grounded-audit child is a REVIEW-class
                # launch, so it runs under the restricted reviewer profile (drops
                # --dangerously-skip-permissions + `--tools default`) and cannot mutate
                # the repo it audits. The remediation executor (_apply_remediation) is
                # deliberately NOT restricted — it must retain write tools to apply fixes.
                reviewer_profile=True,
                # L2: ground the audit child in the snapshot worktree when reviewer
                # isolation is active (None otherwise -> live CWD, today's behavior).
                cwd=config.reviewer_grounding_root,
            )
            proc.start()
            rc = proc.wait()
        contract = parse_contract(config.contract_path)
        result = derive_verdict(
            contract,
            expected_tier=expected_tier,
            allow_single_vendor=config.allow_single_vendor,
            child_rc=rc,
            promoting=config.promote,
        )
        result.contract_path = str(config.contract_path)
        return result

    def _apply_remediation(self, remediation_path: str, iteration: int) -> int:
        """Auto-run the corrective plan as a SECOND top-level ClaudeProcess (FR-1/D3).

        Launches ``/sc:implement <remediation_path>`` (the sc:workflow plan), with the
        recursion-breaker marker exported (== "1"), so a corrective tasklist's OWN
        terminal ``superclaude reflect run`` gate self-suppresses. THINNESS (NFR-1):
        this launches ONLY via ``ClaudeProcess`` -- never a raw ``subprocess.run`` /
        ``Popen``. Returns the child rc; the loop fails closed on a non-zero rc.
        """
        config = self.config
        proc = ClaudeProcess(
            prompt=f"/sc:implement {remediation_path}",
            output_file=config.output_dir / f"fix-{iteration}-stdout.json",
            error_file=config.output_dir / f"fix-{iteration}-stderr.log",
            model=config.model,
            timeout_seconds=config.timeout_seconds,
            max_turns=config.max_turns,
            output_format="stream-json",
            env_vars={_WRAPPER_MARKER: "1"},
        )
        proc.start()
        return proc.wait()

    def _stopped_precondition(
        self, config: ReflectConfig, env_alias_count: int, *, reason: str
    ) -> ReflectResult:
        """L2 STOP: build the ``stopped-precondition`` result + always-write sidecar.

        The verdict stays ``BLOCKED`` (exit 2, unchanged fail-closed contract); only
        ``status`` (``stopped-precondition``) + ``reason`` + the reviewer-isolation
        telemetry are new. The sidecar is the ONLY guaranteed emission on this path
        (no reflect contract is produced because no child launches).
        """
        result = ReflectResult(
            verdict=Verdict.BLOCKED,
            status="stopped-precondition",
            tier_reached=None,
            reason=reason,
            report_path=None,
            contract_path=None,
            deviations={},
            child_exit_code=None,
            write_status="not-attempted",
            reviewer_isolation="stopped-precondition",
            audit_tree_dirty=config.audit_tree_dirty,
            reviewer_grounding_root=None,
        )
        write_sidecar(
            config.output_dir,
            result,
            env_alias_count=env_alias_count,
            write_status="not-attempted",
        )
        return result

    def run(self) -> ReflectResult:
        """Execute the wrapper run and return the derived ``ReflectResult``."""
        config = self.config

        # (1) Preflight (no ClaudeProcess construction -- FR-12 safe).
        blocker = preflight(config)

        # (2) Dry-run / print-command: print the plan of the route that would run
        #     and return WITHOUT launching. ClaudeProcess is never constructed in
        #     this path (FR-12).
        if config.print_command or config.dry_run:
            self._preview_blocker = None
            print(self._preview_text())
            blocker = blocker or self._preview_blocker
            # A preview writes nothing, but a blocker the real run would hit fails it.
            return ReflectResult(
                verdict=Verdict.PASS if blocker is None else Verdict.BLOCKED,
                status=None,
                tier_reached=None,
                reason=blocker or "dry-run",
                report_path=None,
                contract_path=None,
                deviations={},
                child_exit_code=None,
                write_status="dry-run",
            )

        # Past the dry-run gate: now safe to touch the exact child env.
        env_alias_count = count_model_aliases(_child_env())

        # Preflight blocker -> blocked verdict + sidecar.
        if blocker is not None:
            result = ReflectResult(
                verdict=Verdict.BLOCKED,
                status=None,
                tier_reached=None,
                reason=blocker,
                report_path=None,
                contract_path=None,
                deviations={},
                child_exit_code=None,
                write_status="not-attempted",
            )
            write_sidecar(
                config.output_dir,
                result,
                env_alias_count=env_alias_count,
                write_status="not-attempted",
            )
            return result

        # (3.5) Resume short-circuit (G2): skip a still-clean HEAD.
        if config.resume:
            prior = _read_existing_reflect_post(config.tasklist_path)
            if (
                isinstance(prior, dict)
                and prior.get("head") == config.head
                and prior.get("verdict") == "pass"
                and prior.get("task_sha256") is not None
                and prior.get("task_sha256") == _tasklist_digest(config.tasklist_path)
                and tree_unchanged_since_head(config)
            ):
                result = ReflectResult(
                    verdict=Verdict.PASS,
                    status=prior.get("status"),
                    tier_reached=prior.get("tier_reached"),
                    reason="resume-clean-head",
                    report_path=prior.get("report"),
                    contract_path=prior.get("contract"),
                    deviations=prior.get("deviations") or {},
                    child_exit_code=None,
                    write_status="resume-skipped-clean-head",
                )
                write_sidecar(
                    config.output_dir,
                    result,
                    env_alias_count=env_alias_count,
                    write_status="resume-skipped-clean-head",
                )
                return result

        # (3.6) L2 reviewer-isolation snapshot gate (only when --isolate-reviewers).
        #       Placed AFTER the dry-run gate (FR-12 unaffected) and the resume
        #       short-circuit, BEFORE the audit loop. The default (flag-off) path
        #       skips this entirely, preserving today's #153 dirty-tree-audit
        #       behavior byte-for-byte. COR-1: a dirty (uncommitted) audit target
        #       cannot be captured by a committed-ref snapshot -> STOP rather than
        #       audit a snapshot that omits it. Reviewers ground in the snapshot,
        #       never the live shared worktree.
        snapshot_path: Path | None = None
        if config.isolate_reviewers:
            if config.audit_tree_dirty:
                return self._stopped_precondition(
                    config, env_alias_count, reason="dirty"
                )
            snapshot_path, stop_reason = create_review_snapshot(config)
            if stop_reason is not None:
                return self._stopped_precondition(
                    config, env_alias_count, reason=stop_reason
                )
            config.reviewer_grounding_root = snapshot_path

        # (4-5) Bounded audit -> classify -> apply -> re-verify loop (FR-1/FR-3, D1/D3).
        # Termination is guaranteed by BOTH the `max` bound and the
        # PASS/not-fix/untrusted/classification/cannot-repair/failed-apply breaks (NFR-3).
        # The loop + write-back is wrapped in try/finally so the L2 snapshot is ALWAYS
        # torn down (success / STOP / exception); the always-write sidecar runs INSIDE
        # the try so the finally teardown never swallows it.
        try:
            iteration = 1
            max_iters = config.max_fix_iterations
            while True:
                # Digest before the audit: an edit made while it runs is not passed.
                task_sha256 = _tasklist_digest(config.tasklist_path)
                result = self._audit_once()  # SAME --base reused every re-audit (NFR-4)
                result.task_sha256 = task_sha256
                # Converged: a clean PASS exits 0.
                if result.verdict is Verdict.PASS:
                    break
                # Audit-only (no --fix): a single audit, no loop.
                if not config.fix:
                    break
                # Untrusted audit: DEGRADED/BLOCKED are terminal -- NEVER auto-fixed,
                # even if the deviations dict coincidentally carries drift>0 (contract
                # Section 4; mirrors derive_verdict blocked->degraded->halted->pass).
                if result.verdict is not Verdict.HALTED:
                    break
                # Trustworthy HALTED: classify the carve-out off the just-parsed contract.
                contract = parse_contract(config.contract_path)
                if classify_fix(contract or {}, result.deviations) != "auto-fixable":
                    break  # human-required / none -> terminal HALT, NO apply, NO promote.
                # Need a remediation pointer to repair (FR-8 consume; never guess a dir).
                # The plan pointer is the only one; an old report's `remediation_task_path`
                # still loads but is ignored (the MDTM route was removed in 6.1.0).
                remediation = result.remediation_plan_path
                if not remediation:
                    break  # cannot repair -> terminal HALT (merged-requirements:182-184).
                # FR-3 bound: at most `max` apply->verify cycles.
                if iteration > max_iters:
                    break
                # (B) APPLY the corrective artifact as a SECOND top-level subprocess.
                apply_rc = self._apply_remediation(remediation, iteration)
                if apply_rc != 0:
                    # Fail-closed: a failed /sc:implement apply must NOT be re-audited (it would
                    # score partial/garbage state and risk a misleading verdict). Leave
                    # `result` at its HALTED verdict (NEVER PASS); surface WHY in the
                    # sidecar reason (write_sidecar serializes `reason`). This breaks
                    # BEFORE incrementing -> no audit#(k+1) on a failed apply.
                    result.reason = (
                        f"fix-apply-failed (rc={apply_rc}, prior={result.reason})"
                    )
                    break
                iteration += 1  # RE-VERIFY on the next loop turn.

            # Bookkeeping (FR-3): completed apply->verify cycles + convergence flag.
            result.fix_iterations = iteration - 1
            result.fix_converged = result.verdict is Verdict.PASS

            # L2 telemetry: a snapshot was created (success path). Only the two
            # ClaudeProcess review children are snapshot-`cwd`-grounded; the
            # text-in/out swarm workers still read the live tasklist path, so the
            # honest operator-visible value is "snapshot-children-only", NOT the
            # overclaiming "snapshot" (D1 telemetry-honesty fix).
            if snapshot_path is not None:
                result.reviewer_isolation = "snapshot-children-only"
                result.reviewer_grounding_root = str(snapshot_path)
            result.audit_tree_dirty = config.audit_tree_dirty

            # (6) Atomic race-safe write-back + always-write sidecar (INSIDE the try
            #     so the finally teardown never swallows the guaranteed sidecar emit).
            reviewed_at = datetime.now(timezone.utc).isoformat()
            write_status = write_reflect_post(
                config.tasklist_path,
                result,
                head=config.head,
                reviewed_at=reviewed_at,
            )
            result.write_status = write_status
            # FR-6: an unwritable/stale frontmatter must fail-closed (non-zero exit).
            if write_status != "written" and result.verdict is Verdict.PASS:
                result.verdict = Verdict.BLOCKED
                result.reason = write_status or "frontmatter-unwritable"
            write_sidecar(
                config.output_dir,
                result,
                env_alias_count=env_alias_count,
                write_status=write_status,
            )
            return result
        finally:
            # A-3: always tear down the snapshot (success / STOP / exception). Uses
            # `git worktree remove --force`, never `rm -rf` / `git stash`.
            if snapshot_path is not None:
                teardown_review_snapshot(config, snapshot_path)
