"""Document header, fallback document, status rules and result line for /sc:handoff
(design section 5.4 C9, sections 6.6 and 6.7, MR sections 2.5, 5.2 and INV-009).

The first half builds everything the code writes without a model. The second half
(``publish``, ``unchanged_rerun``, crash recovery; design sections 7.2 and 7.3 and
MR section 2.6) composes the final text and puts it on OUT.

``Run`` holds what the functions read: the run state (``RunState``), the facts
(``facts.json``) and the accepted chunk summaries (``summaries/<id>.json``). Every
string written passes ``safety.redact_text``; a string that is shortened is
redacted in full first and cut second (``_fit``). Run state changes only through
``runstate`` (``save``, ``transition``, ``load``).
"""

from __future__ import annotations

import hashlib
import os
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.review import ledger as ledger_mod
from superclaude.cli.review.handoff.assemble import blocking_rows
from superclaude.cli.review.handoff.contract import MODEL_SECTIONS, check, trim
from superclaude.cli.review.handoff.engine import LEDGER_FILE
from superclaude.cli.review.handoff.facts import Facts, critical_facts
from superclaude.cli.review.handoff.intake import rehash_prefix
from superclaude.cli.review.handoff.runstate import (
    RunState,
    RunStateError,
    atomic_write,
    load,
    save,
    transition,
)
from superclaude.cli.review.handoff.safety import redact_text

try:  # the command line must import where fcntl does not exist
    import fcntl
except ImportError:  # shortcut: no lock there, two publishers of one OUT can race
    fcntl = None  # type: ignore[assignment]

LABEL = "publish"
LENSES = ("support", "coverage", "operations")
SHARE_PERCENT = 25  # DEGRADED when the facts-only share is strictly above this
GIT_COMMANDS = (
    "git branch --show-current",
    "git status --short",
    "git log --oneline -5",
)
COMMAND_CAP = 120
SUMMARY_ITEM_CAP = 160  # characters of one decision, ruled-out or open item
NEWEST_FILES = 6
NEWEST_COMMANDS = 8
HISTOGRAM_CAP = 600
FAIL_CODES = (2, 3, 4, 5, 6, 7)
SUCCESS_STATUSES = ("COMPLETE", "PARTIAL")
# Closed list of failure reasons (design section 6.6).
REASONS = (
    "unreadable_log",
    "empty_log",
    "no_conversation",
    "output_dir_not_writable",
    "internal_usage",
    "prefix_changed",
    "source_missing",
    "secret_left",
    "degraded",
    "env_not_gateway",
    "route_unproven",
    "out_changed",
    "out_edited",
)
# Exit codes of section 6.6 that ``publish`` returns.
EXIT_SOURCE = 3  # prefix_changed, source_missing
EXIT_SECRET = 4  # secret_left
EXIT_DEGRADED = 5  # degraded
EXIT_OUT = 7  # out_changed, out_edited
DEGRADED_FILE = "degraded-handoff.md"


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


@dataclass(frozen=True)
class Run:
    """The inputs of the functions below (the shape is this module's own choice)."""

    state: RunState
    facts: Facts
    summaries: tuple[Mapping[str, Any], ...] = ()  # accepted chunk summaries
    unfit_critical: tuple[str, ...] = ()  # critical facts the final check could not fit
    generated: str = field(default_factory=_utc_now)
    run_dir: Path | str = ""  # the run folder; ``publish`` needs it
    draft: Path | str = ""  # the reviewed ``draft-<n>.md``; ``publish`` needs it


@dataclass(frozen=True)
class Result:
    """Outcome of a run: ``code`` 0 is success, 2 to 7 a failure (section 6.6)."""

    code: int
    status: str = ""  # COMPLETE or PARTIAL, on success
    reused: bool = False
    reason: str = ""  # one of REASONS, on failure
    run_id: str = ""
    out: str | Path = ""  # absolute path of OUT, on success
    output_unchanged: bool | None = None  # None prints "unknown"
    diagnostic: str | Path = ""  # absolute path, or empty for "none"


# ---- safe text ---------------------------------------------------------------


def _redact(value: Any) -> str:
    return redact_text(str(value), source_label=LABEL).text


def _safe(value: Any) -> str:
    """One redacted line: redacted, whitespace squeezed, then redacted again, because
    joining lines can bring a name and its value together."""
    return _redact(" ".join(_redact(value).split()))


def _fit(value: Any, cap: int) -> str:
    """Redact all of ``value``, then keep its first ``cap`` characters."""
    return _safe(value)[:cap]


def _cite(ln: Any, frozen: int) -> str:
    if isinstance(ln, int) and 1 <= ln <= frozen:
        return f"[L{ln}]"
    return f"[L1-{max(frozen, 1)}]"  # no usable line: cite the whole log


def _span_cite(first: Any, last: Any, frozen: int) -> str:
    if (
        isinstance(first, int)
        and isinstance(last, int)
        and 1 <= first <= last <= frozen
    ):
        return f"[L{first}-{last}]"
    return _cite(None, frozen)


def _item(text: Any, mark: str, cite: str) -> str:
    return f"{_safe(text)} ({mark}) {cite}"


def _bullets(
    critical: list[str],
    others: list[str],
    section_lines: int,
    empty: str,
    frozen: int,
) -> list[str]:
    """Bullets for a section of ``section_lines`` lines.

    Critical facts are never dropped: when they alone overflow the section, the
    overflow is joined into the last bullet. The other items fill what is left and
    only the newest are kept, so a large log cannot push the document over the caps.
    """
    room = section_lines - 1  # the heading takes one line
    if len(critical) > room:
        items = [*critical[: room - 1], " ; ".join(critical[room - 1 :])]
    else:
        slots = room - len(critical)
        items = [*critical, *others[max(0, len(others) - slots) :]]
    if not items:
        items = [_item(empty, "unknown", _cite(None, frozen))]
    return [f"- {item}" for item in items]


# ---- status ------------------------------------------------------------------


def _last_round(run: Run) -> Mapping[str, Any]:
    return run.state.rounds[-1] if run.state.rounds else {}


def _completed(run: Run) -> list[Mapping[str, Any]]:
    reviewers = _last_round(run).get("reviewers") or []
    return [r for r in reviewers if r.get("completion") == "complete"]


def required_lenses(entry: Mapping[str, Any]) -> set[str]:
    """An eval arm round (2 to 4 seats) needs the lenses it seated; the panel needs
    all three."""
    if entry.get("arm"):
        return {r.get("lens") for r in entry.get("reviewers") or []}
    return set(LENSES)


def degraded_reasons(run: Run) -> list[str]:
    """Why the run is DEGRADED (rules of MR section 2.5); empty when it is not."""
    state = run.state
    out: list[str] = []
    chunks = state.chunks
    if not chunks:  # no model-planned chunk: no share to compute
        out.append("no_planned_chunk")
    else:
        unread = [c for c in chunks if c.get("state") != "accepted"]
        if len(unread) * 100 > len(chunks) * SHARE_PERCENT:  # integers, no rounding
            out.append("facts_only_share")
        newest = max(chunks, key=lambda c: c.get("ln_end", 0))
        if newest.get("state") != "accepted":
            out.append("newest_chunk_unread")
    done = _completed(run)
    if len(done) < 2:
        out.append("too_few_reviewers")
    if required_lenses(_last_round(run)) - {r.get("lens") for r in done}:
        out.append("lens_not_completed")
    if (_last_round(run).get("verdict") or {}).get("blocking_ids"):
        out.append("blocking_open")
    if run.unfit_critical:
        out.append("critical_unfit")
    if state.assembler.get("fallback_used"):
        out.append("assembler_failed")
    return out


def status(run: Run) -> str:
    """COMPLETE, PARTIAL or DEGRADED.

    Correct only after the last review round: call it when the run has finished
    review, never in the middle of one.
    """
    if degraded_reasons(run):
        return "DEGRADED"
    reviewers = _last_round(run).get("reviewers") or []
    one_failed = any(  # a re-dispatched seat had failed once
        r.get("completion") != "complete" or r.get("redispatched_from")
        for r in reviewers
    )
    stand_ins = any(c.get("state") != "accepted" for c in run.state.chunks)
    if stand_ins or run.state.skeleton or one_failed:
        return "PARTIAL"
    return "COMPLETE"


# ---- header ------------------------------------------------------------------


def _models(state: RunState) -> str:
    by_role: dict[str, list[str]] = {}
    seen = [(a.get("role"), a.get("requested_model")) for a in state.attempts]
    for rnd in state.rounds:
        seen += [
            ("reviewer", r.get("requested_model")) for r in rnd.get("reviewers") or []
        ]
    for role, model in seen:
        if role and model and model not in by_role.setdefault(str(role), []):
            by_role[str(role)].append(str(model))
    return "; ".join(f"{r}={','.join(m)}" for r, m in by_role.items()) or "none"


def _review(state: RunState) -> str:
    verdict = (state.rounds[-1].get("verdict") or {}) if state.rounds else {}
    return f"rounds={len(state.rounds)} verdict={verdict.get('decision') or 'none'}"


def _counts(counts: Mapping[str, Any]) -> str:
    return ", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "none"


def build_header(run: Run) -> str:
    """The 14-line header block: one field per line, no title line, no log text."""
    state, src = run.state, run.state.source
    size = state.size_at_finish
    fields = (
        ("status", status(run)),
        ("handoff-version", "2"),
        ("log", src.get("path")),
        ("frozen-lines", src.get("frozen_lines")),
        ("covered_sha256", src.get("covered_sha256")),
        ("captured_size", src.get("captured_size")),
        ("tail_pending", "true" if state.tail_pending else "false"),
        ("size_at_finish", "unknown" if size is None else size),
        ("generated", run.generated),
        ("run", state.run_id),
        ("models", f"requested only, served not verified; {_models(state)}"),
        ("reviewer independence", "not verified"),
        ("review", _review(state)),
        ("redactions", _counts(run.facts.redactions)),
    )
    return "\n".join(
        f"{key}: {_safe('unknown' if value in (None, '') else value)}"
        for key, value in fields
    )


# ---- resume checks and gaps --------------------------------------------------


def _last_name(spans: Iterable[Mapping[str, Any]]) -> str:
    newest = max(spans, key=lambda s: s.get("last_ln", 0), default=None)
    return _safe(newest["name"]) if newest else "unknown"


def resume_checks(facts: Facts) -> str:
    """The ``## Resume checks`` section: three git commands, no ``-C <cwd>``."""
    data = facts.data
    return "\n".join(
        [
            "## Resume checks",
            "Run these in your own worktree first; if git disagrees with this "
            "document, trust git and say so.",
            *(f"- {command}" for command in GIT_COMMANDS),
            f"The log's last gitBranch: {_last_name(data.get('branches') or [])}; "
            f"last cwd: {_last_name(data.get('cwds') or [])}",
        ]
    )


def _range(chunk: Mapping[str, Any]) -> str:
    return f"{chunk.get('id')} L{chunk.get('ln_start')}-{chunk.get('ln_end')}"


def _open_blocking(run: Run) -> list[str]:
    """Ids of the ledger rows that still block (F8): the last verdict names none when
    its round was not merged. Without a readable ledger, what that verdict says."""
    if run.run_dir:
        try:
            book = ledger_mod.load(str(Path(run.run_dir) / LEDGER_FILE))
            return [str(row["lid"]) for row in blocking_rows(book)]
        except ledger_mod.LedgerError:
            pass
    verdict = _last_round(run).get("verdict") or {}
    return [str(i) for i in verdict.get("blocking_ids") or []]


def gaps(run: Run) -> str:
    """The ``## Gaps`` section: stand-in and skeleton ranges, the type histogram."""
    state, src = run.state, run.state.source
    stand_ins = [_range(c) for c in state.chunks if c.get("state") != "accepted"]
    skeleton = state.skeleton
    tiers = {
        tier: n
        for tier in ("F1", "F2")
        if (n := sum(1 for c in state.chunks if c.get("fidelity") == tier))
    }
    cuts: dict[str, int] = {}
    for event in state.budget_events:
        kind = str(event.get("kind"))
        cuts[kind] = cuts.get(kind, 0) + 1
    blocking = _open_blocking(run)
    lines = [
        "## Gaps",
        f"- facts-only chunks: {', '.join(stand_ins) or 'none'}",
        "- skeleton: "
        + (f"L{skeleton['ln_start']}-{skeleton['ln_end']}" if skeleton else "none"),
        f"- unread tail: {'yes' if state.tail_pending else 'no'}; "
        f"pending_tail_bytes={src.get('pending_tail_bytes', 0)}",
        f"- fidelity tiers: {_counts(tiers)}",
        f"- review: {_review(state)}; open blocking: {', '.join(blocking) or 'none'}",
        "- record types: "
        + _fit(_counts(src.get("type_histogram") or {}), HISTOGRAM_CAP),
        f"- invalid lines: {src.get('invalid_lines', 0)}",
        f"- budget cuts: {_counts(cuts)}",
        f"- redactions: {sum(run.facts.redactions.values())}",
    ]
    return "\n".join(_safe(line) for line in lines)


# ---- fallback document -------------------------------------------------------


def _critical(run: Run, *kinds: str, frozen: int) -> list[str]:
    """Critical facts of the given kinds, each in full (``check`` needs them whole)."""
    out = []
    for fact in critical_facts(run.facts):
        if fact.get("kind") in kinds:
            label = str(fact["kind"]).replace("_", " ")
            out.append(
                _item(
                    f"{label}: {fact.get('text', '')}",
                    "observed",
                    _cite(fact.get("ln"), frozen),
                )
            )
    return out


def _summary_items(
    run: Run, key: str, frozen: int, *, only_open: bool = False
) -> list[str]:
    out = []
    for summary in run.summaries:
        mark = "observed" if summary.get("source") == "facts" else "reported"
        for entry in summary.get(key) or []:
            if only_open and not entry.get("unresolved_at_chunk_end"):
                continue
            text = str(entry.get("text", ""))
            if entry.get("why"):
                text += f" because {entry['why']}"
            text = _fit(text, SUMMARY_ITEM_CAP)  # redact all of it, then cut
            out.append(_item(text, mark, _cite(entry.get("ln"), frozen)))
    return out


def _files_and_branches(facts: Facts, frozen: int) -> list[str]:
    data = facts.data
    out = [
        _item(
            f"branch {b.get('name')}",
            "observed",
            _span_cite(b.get("first_ln"), b.get("last_ln"), frozen),
        )
        for b in data.get("branches") or []
    ]
    cwds = sorted(data.get("cwds") or [], key=lambda c: c.get("last_ln", 0))[-1:]
    out += [
        _item(
            f"working directory {c.get('name')}",
            "observed",
            _span_cite(c.get("first_ln"), c.get("last_ln"), frozen),
        )
        for c in cwds
    ]
    files = sorted(data.get("files_edited") or [], key=lambda f: f.get("last_ln", 0))
    out += [
        _item(
            f"file edited {f.get('path')}", "observed", _cite(f.get("last_ln"), frozen)
        )
        for f in files[-NEWEST_FILES:]
    ]
    return out


def _commands(facts: Facts, frozen: int) -> list[str]:
    commands = facts.data.get("commands") or []
    shown = [c for c in commands if c.get("test") or c.get("is_error")]
    shown = (shown or commands)[-NEWEST_COMMANDS:]
    return [
        _item(
            f"command {_fit(c.get('cmd', ''), COMMAND_CAP)} -> {c.get('outcome')}",
            "unknown" if c.get("outcome") in (None, "none") else "observed",
            _cite(c.get("ln"), frozen),
        )
        for c in shown
    ]


def fallback_document(run: Run) -> str:
    """The deterministic document built from the facts and the chunk summaries.

    It holds every critical fact, so it passes mode ``final`` of ``contract.check``
    when the caps allow it.
    """
    n = int(run.state.source.get("frozen_lines") or 0)
    # (critical facts, other items) per section: the critical ones are never dropped
    bodies: dict[str, tuple[list[str], list[str]]] = {
        "## Goal and current status": (
            _critical(run, "latest_goal", "no_human_prompt", "latest_status", frozen=n),
            [],
        ),
        "## Next steps": (_critical(run, "next_requested_action", frozen=n), []),
        "## Pending question or permission prompt": (
            _critical(run, "pending_question", frozen=n),
            [],
        ),
        "## Standing instructions from the person": (
            # extracted by code only: a summary also reads tool output
            _critical(run, "standing_instruction", frozen=n),
            [],
        ),
        "## Decisions made and why": ([], _summary_items(run, "decisions", n)),
        "## Ruled out: do not repeat": ([], _summary_items(run, "ruled_out", n)),
        "## Files and branches": ([], _files_and_branches(run.facts, n)),
        "## Commands and tests": ([], _commands(run.facts, n)),
        "## Open problems": (
            _critical(run, "uncertain_outward_action", frozen=n),
            _summary_items(run, "open_items", n, only_open=True),
        ),
    }
    parts = [build_header(run), resume_checks(run.facts)]
    for section in MODEL_SECTIONS:
        critical, others = bodies[section.heading]
        body = _bullets(critical, others, section.lines, "none found by code", n)
        parts.append("\n".join([section.heading, *body]))
    parts.append(gaps(run))
    text = "\n\n".join(parts) + "\n"
    # safety net: if the caps still do not hold, trim the oldest items of the four
    # trimmable sections; a critical fact is kept and ``check`` then reports the cap
    text = trim(text, critical=critical_facts(run.facts), mode="final")
    return text if text.endswith("\n") else text + "\n"


# ---- result line -------------------------------------------------------------

_TRI: dict[bool | None, str] = {True: "true", False: "false", None: "unknown"}


def _absolute(path: str | Path) -> str:
    if not Path(path).is_absolute():
        raise ValueError(f"not an absolute path: {path!r}")
    return _redact(path)


def result_line(result: Result) -> str:
    """The success line plus the absolute OUT path, or the one failure line."""
    run_id = _safe(result.run_id) or "none"
    if result.code == 0:
        if result.status not in SUCCESS_STATUSES:
            raise ValueError(
                f"success status must be COMPLETE or PARTIAL: {result.status!r}"
            )
        reused = "true" if result.reused else "false"
        head = f"handoff: success status={result.status} reused={reused} run={run_id}"
        return f"{head}\n{_absolute(result.out)}"
    if result.code not in FAIL_CODES:
        raise ValueError(f"failure code must be one of {FAIL_CODES}: {result.code!r}")
    if result.reason not in REASONS:
        raise ValueError(f"reason is not on the closed list: {result.reason!r}")
    diagnostic = _absolute(result.diagnostic) if result.diagnostic else "none"
    return (
        f"handoff: failed code={result.code} reason={result.reason} "
        f"output_unchanged={_TRI[result.output_unchanged]} run={run_id} "
        f"diagnostic={diagnostic}"
    )


# ---- publication (design section 7.3, MR section 2.6) ------------------------


def _sha256_of(path: Path) -> str | None:
    """sha256 of a file, or None when it does not exist."""
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except FileNotFoundError:
        return None


def _prepared_sha(state: RunState) -> str | None:
    """OUT's hash when ``prepare`` looked, None when OUT did not exist."""
    at = state.out_at_prepare
    return at.get("sha256") if at.get("exists") else None


def out_unchanged(state: RunState) -> bool | None:
    """True when OUT is as ``prepare`` saw it (absent then and now, or the same
    bytes); None when OUT cannot be read."""
    try:
        return _sha256_of(Path(state.out)) == _prepared_sha(state)
    except OSError:
        return None


def _fsync_dir(path: Path) -> None:
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _write_tmp(tmp: Path, text: str) -> str:
    """Write ``tmp`` mode 0600, fsync it, return its sha256."""
    raw = text.encode("utf-8")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "wb") as handle:
        os.fchmod(handle.fileno(), 0o600)
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())
    return hashlib.sha256(raw).hexdigest()


def _compose(run: Run) -> str:
    """Header, resume checks, the nine model sections of the draft, gaps (SECTIONS order)."""
    draft = Path(run.draft).read_text(encoding="utf-8").strip()
    parts = [build_header(run), resume_checks(run.facts), draft, gaps(run)]
    return "\n\n".join(parts) + "\n"


def _failure(run: Run, code: int, reason: str) -> Result:
    """End the run ``failed``; OUT was not touched by this call."""
    transition(run.state, "failed")
    save(Path(run.run_dir), run.state)
    return Result(
        code=code, reason=reason, run_id=run.state.run_id, output_unchanged=True
    )


def _degraded(run: Run) -> Result:
    """End the run DEGRADED: the fallback document goes to the run folder, not to OUT."""
    state = run.state
    # the fallback header must say DEGRADED, so it is built from a copy of the state
    # that records the assembler as failed
    marked = replace(
        run, state=replace(state, assembler={**state.assembler, "fallback_used": True})
    )
    path = Path(run.run_dir) / DEGRADED_FILE
    atomic_write(path, fallback_document(marked))
    state.status = "DEGRADED"
    transition(state, "degraded")
    save(Path(run.run_dir), state)
    return Result(
        code=EXIT_DEGRADED,
        reason="degraded",
        run_id=state.run_id,
        output_unchanged=True,
        diagnostic=path,
    )


def _commit(run: Run, sha: str) -> Result:
    """Step 4 of section 7.3 after the rename: record ``published``."""
    state = run.state
    state.output_sha256 = sha
    state.status = status(run)
    transition(state, "published")
    save(Path(run.run_dir), state)
    return Result(
        code=0, status=state.status, reused=False, run_id=state.run_id, out=state.out
    )


def publish(run: Run) -> Result:
    """Put the final document on OUT, or end the run without touching OUT.

    Call it only when the run has finished review: ``status(run)`` is correct only
    after the last review round. ``run.run_dir`` is the run folder and ``run.draft``
    the reviewed ``draft-<n>.md``; the run state is ``reviewed`` (or ``publishing``,
    after a crash).

    Order: compose and ``check`` mode ``final`` (a failure ends DEGRADED, exit 5);
    final secret scan (any hit is exit 4); re-hash the covered prefix of the log
    (exit 3); write ``<OUT>.tmp-<pid>`` and store its hash as ``publishing_sha256``;
    compare OUT with ``out_at_prepare`` (exit 7); rename; commit ``published``.
    Recovery: state ``publishing`` and OUT equal to ``publishing_sha256`` finishes
    the commit; OUT equal to ``out_at_prepare`` retries; anything else is exit 7.
    """
    if not run.run_dir or not run.draft:
        raise ValueError("publish needs run.run_dir and run.draft")
    state, src = run.state, run.state.source
    out, run_dir = Path(state.out), Path(run.run_dir)
    if state.state == "publishing":
        if state.publishing_sha256:
            current = _sha256_of(out)
            if current == state.publishing_sha256:
                return _commit(run, current)
            if current != _prepared_sha(state):
                return _failure(run, EXIT_OUT, "out_changed")
    else:
        transition(state, "publishing")
        save(run_dir, state)

    # growth: stat only, no read; the header carries it, so it comes before the compose
    try:
        size: int | None = os.stat(src["path"]).st_size
    except OSError:
        size = None
    if size is not None:
        state.tail_pending = size > int(src.get("captured_size") or 0)
        state.size_at_finish = size

    if status(run) == "DEGRADED":
        return _degraded(run)
    text = _compose(run)
    frozen = int(src.get("frozen_lines") or 0)
    if check(text, run.facts.data, frozen, critical_facts(run.facts), "final"):
        return _degraded(run)
    # earlier steps redact, so a hit here means something got past them: do not
    # patch the text, stop
    if redact_text(text, source_label=LABEL).hits:
        return _failure(run, EXIT_SECRET, "secret_left")
    try:
        same = rehash_prefix(src["path"], src["covered_end"]) == src["covered_sha256"]
    except OSError:
        return _failure(run, EXIT_SOURCE, "source_missing")
    if not same:
        return _failure(run, EXIT_SOURCE, "prefix_changed")

    tmp = out.with_name(f"{out.name}.tmp-{os.getpid()}")
    state.publishing_sha256 = _write_tmp(tmp, text)
    save(run_dir, state)
    # two runs can publish to one OUT: the lock on OUT's folder makes the second
    # one compare after the first one's rename, so it ends out_changed
    lock = os.open(out.parent, os.O_RDONLY)
    try:
        if fcntl is not None:
            fcntl.flock(lock, fcntl.LOCK_EX)
        if _sha256_of(out) != _prepared_sha(state):
            tmp.unlink(missing_ok=True)
            return _failure(run, EXIT_OUT, "out_changed")
        os.replace(tmp, out)
        _fsync_dir(out.parent)
    finally:
        os.close(lock)  # closing the descriptor releases the lock
    return _commit(run, state.publishing_sha256)


# ---- unchanged rerun (MR section 2.6 step 5) ---------------------------------


def _rerun(
    run_dir: Path | str, covered_sha256: str, policy_sha256: str
) -> tuple[str, RunState | None]:
    """``("reuse" | "out_edited" | "none", the published run state or None)``."""
    try:
        state = load(Path(run_dir))
    except RunStateError:
        return "none", None
    if not (
        state.state == "published"
        and state.output_sha256
        and state.source.get("covered_sha256") == covered_sha256
        and state.policy_sha256 == policy_sha256
    ):
        return "none", None
    current = _sha256_of(Path(state.out))
    if current == state.output_sha256:
        return "reuse", state
    # a deleted OUT is not an edit: the caller makes a new run
    return ("none" if current is None else "out_edited"), state


def unchanged_rerun(
    run_dir: Path | str, covered_sha256: str, policy_sha256: str
) -> bool:
    """True when the run is published with these hashes and OUT is still its output."""
    return _rerun(run_dir, covered_sha256, policy_sha256)[0] == "reuse"


def rerun_result(
    run_dir: Path | str, covered_sha256: str, policy_sha256: str
) -> Result | None:
    """The result of an unchanged rerun: success ``reused``, exit 7 ``out_edited``,
    or None when the rerun is not a match and a new run is needed."""
    verdict, state = _rerun(run_dir, covered_sha256, policy_sha256)
    if state is None or verdict == "none":
        return None
    if verdict == "reuse":
        return Result(
            code=0,
            status=state.status or "",
            reused=True,
            run_id=state.run_id,
            out=state.out,
        )
    return Result(
        code=EXIT_OUT,
        reason="out_edited",
        run_id=state.run_id,
        output_unchanged=True,
    )
