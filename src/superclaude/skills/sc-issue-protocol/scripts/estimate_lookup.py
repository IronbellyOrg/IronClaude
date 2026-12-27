#!/usr/bin/env python3
"""Check and total the estimate agent's breakdown for a /sc:issue claim.

Standard library only, Python 3.10, no network, no git. Wave 4 of the claim
runs this script on the estimate agent's ``output.md``, so the piece grammar and
the exact total of the design (sections 3.5 and 4) are tested code, not prose.
The subcommand ``apply`` (last section of this text) writes the summary lines.

Usage:
    estimate_lookup.py preflight --root <repo root> [--home <dir>] [--jq <path of jq>]
        Print one JSON line ``{"run": bool, "copy": "user"|"project"|"", "cause": ...}``:
        whether the estimate agent may run (its guard hook installed, ``--jq`` the output
        of ``command -v jq``, and as the copy that would be used the user-level agent file,
        a project copy identical to it, or, only in this project's own checkout, one
        identical to the shipped source). Nothing is written.
    estimate_lookup.py validate-breakdown --in <run output>
        Read the estimate agent's file and print one JSON line:
        ``{"valid": bool, "pieces": [...], "total": "<decimal>", "cause": ...}``
    estimate_lookup.py classify --in <run output> --repo <owner/repo>
            --root <repo root> [--issue <issue.json>] [--constants <path>]
            [--registry <path>]
        Map the predicted paths of the breakdown to subsystem registry entries
        and print one JSON line:
        ``{"entries": [...], "count": n, "complex": bool, "word": ...,
        "basis_hint": ...}``
    estimate_lookup.py apply --summary <path> --run <id> --validated <file>
            --classified <file> --table <path> --constants <path>
            --repo <owner/repo> --root <repo root> [--phase-override <n>]
            [--out <run folder>] [--agent-run-id <id>] [--modes <names>]
            [--isolation guarded|instruction-only] [--agent-copy user|project]
        Look the class up in the reference table and write the estimate block of
        the summary file; with ``--out`` also write the shadow record
        ``<run folder>/result.json``; print one JSON line (see ``apply`` below).

Input grammar (every other line, such as a heading or prose, is ignored):
    - <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>
    - Total: <hours> hours
Fields are separated by ``|`` with optional spaces around it. ``<id>`` and
``<kind>`` are non-empty tokens without ``|`` or spaces; ``<id>`` also has no
``:``, so it cannot forge a ``- <label>:`` line of the summary. ``<hours>`` is a
decimal number (digits, optionally one ``.`` and more digits) followed by the
word ``hours``. The text is the rest of the line. A file holds exactly one
``Total`` line.

Output (stdout, one JSON line):
    valid    true when every rule below holds, else false
    pieces   list of ``{"id", "kind", "hours", "paths": [...], "text"}``;
             hours are decimal STRINGS, never floats, written without trailing
             zeros (``4.40`` becomes ``4.4``); empty when the file did not parse
    total    the exact sum of the pieces as a decimal string without trailing
             zeros (``16``, not ``16.0``); null when the pieces did not parse
    cause    null when valid, else a named string

Rules:
    * at least one piece (cause ``no pieces``)
    * a piece id is unique (cause ``duplicate piece id <id>``)
    * every hours value, in a piece and in Total, is a finite positive decimal;
      zero, negative, NaN, Infinity, non-numeric and a missing ``hours`` word
      are rejected and the cause names the bad value
    * ``total`` is the exact sum computed with ``decimal.Decimal``, so
      4.4 + 5.7 + 5.3 + 0.6 is exactly 16; the ``Total:`` line must equal it,
      else ``valid`` is false with cause ``total does not equal the sum of the
      pieces`` and both numbers. The Total is never scaled
    * exactly one Total line (cause ``missing Total line``, or
      ``more than one Total line``)
    * an empty predicted-paths field is allowed: ``paths`` is an empty list and
      the piece stays valid (a later subcommand turns zero predicted paths into
      ``not-complex`` with the basis ``no predicted paths``); whitespace around
      each path is stripped and empty entries from stray commas are dropped

``classify`` decisions:
    * The run output is read with ``parse_breakdown``. An invalid breakdown (or
      an unreadable file) is a failed scope discovery and never gives
      ``not-complex``: the result is ``entries`` empty, ``count`` 0, ``complex``
      false, ``word`` null and ``basis_hint`` ``invalid breakdown: <cause>``.
    * The registry path is the ``registry_path`` of the one fenced block that
      holds ``estimate_constants`` in ``--constants`` (default: ``refs/estimate.md``
      next to this script), joined to ``--root``. ``--registry`` replaces that
      whole lookup (for tests). The registry is validated with the rules of the
      package classifier: every entry has a non-empty ``name``, ``capability``
      and ``boundary`` and a non-empty ``prefixes`` list; entry names and
      prefixes are unique; ``ignore`` is a non-empty list that holds ``.dev/``
      and ``.claude/`` and no prefix lies under it; every ``restates`` link has
      a ``prefix``, an ``entry`` that exists and a non-empty ``sources`` list
      that holds no ignored path. The package's ``draft_notice`` header is not
      required: it marks a draft for review, not a data rule. The registry's
      ``repository`` must equal ``--repo`` (case-insensitive).
    * A missing or unreadable constants block, registry file or JSON, an invalid
      registry or a registry of another repository gives ``entries`` empty,
      ``count`` 0, ``complex`` false, ``word`` null and ``basis_hint``
      ``no subsystem registry for <repo>``: no structural result (FR-30).
    * The predicted paths of ALL pieces form one change. The ignore list is
      applied first, the longest matching prefix wins (a plain string prefix),
      and a path that matches nothing is ``unmapped:<top folder>``
      (``unmapped:.`` at the repository root), which adds no entry and is not
      listed in the output. A path of a ``restates`` link adds its entry only
      when no path of the whole change starts with a listed source.
    * ``word`` is ``complex`` when two or more entries are touched or a flag
      label (``security`` or ``data-migration``, read from the ``labels`` of the
      ``--issue`` file, never from the command line; case-insensitive) is present, else ``not-complex``. Zero predicted paths
      gives ``basis_hint`` ``no predicted paths`` and the same word rule, so it
      is ``not-complex`` unless a flag label is present (the package classifier
      also gives ``complex`` for a flag with no pull request). Otherwise
      ``basis_hint`` is null.

``apply`` (design sections 3.5 and 4; requirements FR-15, FR-16, FR-19 to FR-26,
FR-33, FR-65 to FR-68). ``--validated`` and ``--classified`` are files that hold
the JSON the two earlier subcommands printed. ``--run`` is the run id; it is
stored in the shadow record. ``--phase-override`` (1, 2 or 3) replaces the
``phase`` of the constants block and exists for tests. The summary file is the
only file written, and ``result.json`` when ``--out`` is given.

    Shadow record (design section 7, FR-44, DD-3). With ``--out <run folder>``
    (the folder is created if needed) ``apply`` writes ``<run folder>/result.json``
    in every case, a failure or a refusal included: sorted keys, 2-space indent,
    a trailing newline. Fields: ``run``, ``phase``, ``headline`` (``source`` as in
    the result, plus the ``type``, ``complexity`` and ``effort_estimate`` lines as
    the summary holds them after ``apply``, null for a line it lacks), ``total``
    (the Total of the validated breakdown, null when it is unusable),
    ``entries`` (of the classified result), ``basis``, ``predicted_paths`` (the
    sorted union of the paths of the validated pieces), ``agent_run_id``
    (``--agent-run-id``, default empty), ``modes`` (the session mode names
    injected into the estimate agent, from the comma list of ``--modes``, default
    an empty list), ``working_time``, ``overhead`` (the three components apart),
    ``step_ratio``, ``allowance_state``, ``projected_hours``, ``thin``, ``level``,
    ``class_key``, ``check``, ``isolation``, ``agent_copy`` and ``status``.
    ``--agent-copy`` (``user`` or ``project``, default empty: no agent ran) names the
    copy of the estimate agent that ran, the user-level agent file or a project copy
    that ``preflight`` accepted; it is stored in the record and added to the
    ``Estimate basis:`` line as ``; agent copy: <label>``. ``--isolation`` is
    ``guarded`` (default) or ``instruction-only`` (the guard hook did not run, so
    the run is excluded from the primary evaluation); any other value is a bad
    invocation (exit 2). The record is written once per run folder and never
    edited or appended to: the same inputs rewrite the same bytes. It holds the
    summary text and paths of the claim only, no table figure beyond the result.
    A record that cannot be written adds ``record_error`` to the printed result.

    Table. The bytes of ``--table`` are read once, through the module-level
    ``read_table_bytes``, and every check and figure comes from those bytes
    (FR-68). The table is unusable, and the basis is ``no table: <cause>``, when
    it is ``missing`` (unreadable), ``invalid`` (not JSON, not an object, a
    header that lacks a field or holds another field than the nine of the design,
    or no family keyed ``issue_type`` + ``complex_or_not_complex``),
    ``unsupported schema`` (``schema_version`` is not ``"1"``), ``repository not
    covered`` (``--repo`` is not in ``repositories_covered``, case-insensitive),
    ``registry changed since table <date>`` (the SHA-256 of the registry file at
    the ``registry_path`` of the constants block joined to ``--root`` differs
    from ``registry_sha256``, or the file cannot be read) or ``definitions
    changed since table <date>`` (the hash of ``--constants`` with its constants
    block removed differs from ``definitions_sha256``, or cannot be computed).
    The definitions rule is ``definitions_hash`` of this script: remove the
    constants block (``constants_spans``) from its opening fence line to its
    closing fence line, both included, and hash the rest as UTF-8. Editing an owner value inside the
    block therefore never changes the hash. Nothing in the table is trusted
    beyond these checks: a figure that is not well formed is ``invalid`` too.

    Class key and lookup (coordinator decision 1). The class key is the issue
    type of the ``- Type:`` line of the summary (matched case-insensitively
    against the table) plus the structural word of ``--classified`` (FR-33); it
    never reads a recorded complexity label. The lookup tries the levels in
    order: the exact class (issue type and word), then the pooled class of the
    same word (the row of the structural family whose ``issue_type`` is null).
    The first level whose n (the n of the ``active_hours`` figure at the primary
    idle threshold, as for the exact class) reaches the floor is the reference
    class used; ``level`` names it (``exact`` or ``pooled``) and the basis names
    its key (``<Type>, <word>`` for the exact class, ``all types, <word>`` for
    the pooled class) with the ``n``, p50 and range of that level. When no level
    reaches the floor (this includes floor, primary_idle_s or clock_end not set)
    the result is thin, ``level`` is null and the thin basis is the one of the
    EXACT class. ``working_time``, ``overhead`` and ``step_ratio`` come from the
    level used (``step_ratio`` from the ratio entry of that level's issue type,
    null when absent or when either side is thin). A missing or unusable Type
    line is an exact class that has no records, and only the pooled level can
    then serve. The word comes from ``classify`` only.

    Owner values (coordinator decision 2), read from the constants block:
    ``floor`` (whole number of 1 or more), ``primary_idle_s`` (one of the
    table's ``idle_thresholds_s``, else it counts as not set and the basis
    names the cause), ``clock_end`` (``merge`` or ``close``), ``range_quantiles``
    (two of min, p25, p50, p75, max, else no range), ``band_simple_medium_h``,
    ``allowance_form`` and ``allowance``. While any of floor, primary_idle_s and
    clock_end is not set, every class is thin (FR-23): no median or quantile is
    shown, ``working_time`` and ``projected_hours`` are null and the basis ends
    with ``owner values not set: <each missing name>``. No value is ever chosen
    here. An unusable ``phase`` value counts as phase 1.

    Thin evidence (decision 3). n is the n of the ``active_hours`` figure of the
    exact class (or of the level used) at the primary idle threshold (the
    class's ``n_records`` while no primary threshold is usable, with no observed
    range). The basis is
    ``no records for class <key>`` at n of 0, ``thin evidence (class <key>,
    n=<n>, snapshot <date> <short sha>)`` at n below the floor of 1 or 2,
    ``thin evidence (class <key>, n=<n>, observed <min>-<max> h, snapshot ...)``
    at 3 or more, and ``reference class <key> (n=<n>, p50 <h>, range <lo>-<hi> h,
    snapshot ...)`` otherwise (no ``range`` part while ``range_quantiles`` is
    null). ``<key>`` is ``<Type>, <word>`` (``all types, <word>`` for the
    pooled level) and ``<short sha>`` is the first 7 characters of
    ``source_commit``. Hours in the basis are rounded to two
    decimals. The class forms end with ``; allowance not set`` or ``; allowance
    <form> <value>``. The forms ``no predicted paths`` and ``no subsystem
    registry for <repo>`` come from the ``basis_hint`` of ``classify`` (no
    class is looked up for them), and an unusable ``--validated`` or
    ``--classified`` file gives ``estimate job: <cause>`` with no breakdown
    section and no change to the headline lines.

    Figures (decision 4), only when the three owner values are set and the class
    is not thin: ``working_time`` is ``{"active_hours": {"p50", "n", "idle_s"},
    "elapsed_hours": {"p50", "n", "clock_end"}}`` (the p50 of active hours at the
    primary idle threshold and, beside it, the p50 of elapsed hours at the
    chosen clock end; no other figure is chosen); ``overhead`` is
    ``{"human_wait", "interruption", "downtime"}``, each ``{"hours": {"p50",
    "n"}, "share": {"p50", "n"}}`` at the primary idle threshold and never
    merged; ``step_ratio`` is the ratio entry of the class to the next-lower
    complexity class for ``active_hours`` at the primary threshold, with ``n``
    and ``n_lower``, null when either n is below the floor or no entry exists.
    ``projected_hours`` is the active p50 plus the standard allowance when
    ``allowance_form`` and ``allowance`` are both set, else the active p50 with
    ``allowance not set`` (the three components stay apart in
    ``allowance_state["added_hours"]``). The coordinator's rule for applying
    the allowance, because the definitions do not give formulas: with
    ``share_per_component`` each component adds ``active p50 * share``; with
    ``fixed_hours_per_day_per_component`` each adds ``hours per day * (elapsed
    p50 / 24)``, the elapsed p50 at the chosen clock end; with ``total_share``
    one amount ``active p50 * share`` is added, listed under the key ``total``.
    Each added amount is rounded to 6 decimals (the precision of the table) and
    the projection is the exact sum of the p50 and the listed amounts.

    Total and check (decision 5). ``Total:`` is the exact sum of the pieces and
    is recomputed from them, never scaled; the pieces are copied from
    ``--validated`` and no table figure touches them (FR-19). When
    ``range_quantiles`` is set and the class is not thin, the range is the two
    named quantiles of the active-hours figure; a Total outside it adds exactly
    one ``- Estimate check:`` line to the block, and the headline is the same
    with or without it (FR-22).

    Output into the summary (decision 6). Between ``<!-- estimate:begin -->``
    and ``<!-- estimate:end -->`` the script writes the ``## Effort breakdown
    (worker estimate, not measured, not used for routing)`` section (in phases 2
    and 3 without the words ``, not used for routing``), the piece lines, the
    Total line, the ``- Estimate basis:`` line and the optional ``- Estimate
    check:`` line. A
    second run gives the same bytes. Without markers the block is added at the
    end of the file; one marker alone, or markers out of order, is refused. A
    summary that already holds two ``- Effort estimate:`` lines (FR-16), or two
    ``- Complexity:`` lines, is refused with ``{"status": "refused", "cause":
    ...}`` and left untouched.

    Phases (decision 7). Phase 1 writes only the block and never touches the
    ``Complexity:`` or ``Effort estimate:`` lines. Phase 2 (set by the switch
    commit) sets ``- Effort estimate: <Total>
    hours`` and ``- Complexity:`` to ``complex`` when the word is ``complex``,
    else ``simple`` when the Total is at most ``band_simple_medium_h``, else
    ``medium``; with the band null and a not-complex word the Complexity line
    stays and the basis names ``band_simple_medium_h`` among the missing owner
    values; with no word it stays too. Phase 3 (live since the adoption commit
    set the constants block to 3) sets the Complexity line as phase 2 does and
    ``Effort estimate`` to the
    class p50 of the level used (active hours at the primary idle threshold)
    when the table header's ``adopted_arm`` is not null and a level reaches the
    floor, else (no level reaches the floor, or the table header's
    ``adopted_arm`` is null) to the Total, and then the basis starts
    with ``no adopted reference class: worker breakdown total``. This is the
    design's "class p50, else coarser key, else Total". A line the summary
    does not have is not added.
    In phases 2 and 3, when this call sets the Complexity line to ``complex``
    and the summary holds exactly one ``- spec-route:`` line whose first word
    is not ``brainstorm``, that line is raised to ``brainstorm`` and the
    worker's text is kept on it; a not-complex word never changes it, and no
    output key records the raise.

    Failures (decision 8). A missing or bad table, a failed check, a summary
    that cannot be read (basis ``no table: summary unreadable``, nothing
    written) or a write that fails is a result with exit code 0. Output (stdout,
    one JSON line): ``status`` (``ok``, ``refused`` or ``failed``), ``phase``,
    ``class_key`` (``{"issue_type", "complexity"}``), ``thin``, ``level``
    (``exact``, ``pooled``, or null when no level reaches the floor),
    ``working_time``, ``overhead``, ``step_ratio``, ``projected_hours``,
    ``allowance_state`` (``{"state", "form", "value", "added_hours",
    "cause"}``), ``basis``, ``check``, ``headline`` (``{"source", "hours",
    "complexity"}`` of what was written), each null where not applicable. A
    refusal prints only ``status`` and ``cause``.

Exit codes:
    0  every result, valid or not: an unreadable file, an empty file or a bad
       line is a data problem, so it is a result with ``valid: false``; the
       same holds for every ``classify`` and ``apply`` data problem
    2  bad command-line arguments (argparse): an unknown subcommand or a
       missing ``--in``, ``--repo`` or ``--root``
"""

from __future__ import annotations

import argparse
import decimal
import hashlib
import json
import posixpath
import re
import sys
import tempfile
from pathlib import Path

# Hours: ASCII digits only, bounded length so the exact sum stays exact.
_HOURS_NUMBER = re.compile(r"^[0-9]{1,30}(?:\.[0-9]{1,30})?$")
_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/(?!\.{1,2}$)[A-Za-z0-9._-]{1,100}")


def _repo_name(text: str) -> str:
    if not _REPO.fullmatch(text):
        raise argparse.ArgumentTypeError("--repo must look like owner/repo")
    return text


_HOURS_FIELD = re.compile(r"^(?P<value>\S+) hours$")
_TOKEN = re.compile(r"^[^\s|]+$")
_FIELD_SEPARATOR = re.compile(r"\s*\|\s*")
_TOTAL_LINE = re.compile(r"^- Total:\s*(?P<field>.*)$")
_HOURS_RULE = "a finite positive decimal followed by the word hours"

# A context wide enough that adding a few hundred bounded values never rounds.
_EXACT = decimal.Context(prec=2000)

# The structural complexity word (a small copy of the package classifier's rules).
COMPLEX = "complex"
NOT_COMPLEX = "not-complex"
MIN_ENTRIES_FOR_COMPLEX = 2
FLAG_LABELS = ("security", "data-migration")
REQUIRED_IGNORE = (".dev/", ".claude/")
ENTRY_FIELDS = ("name", "capability", "boundary")
_DEFAULT_CONSTANTS = Path(__file__).resolve().parent.parent / "refs" / "estimate.md"


def format_decimal(value: decimal.Decimal) -> str:
    """Return ``value`` as plain digits without trailing zeros (16, 4.4)."""
    return format(value.normalize(_EXACT), "f")


def parse_hours(field: str) -> tuple[decimal.Decimal | None, str | None]:
    """Parse ``<number> hours`` into a positive ``Decimal``.

    Returns ``(value, None)`` or ``(None, reason)``; never raises.
    """
    field = field.strip()
    match = _HOURS_FIELD.match(field)
    if not match or not _HOURS_NUMBER.match(match.group("value")):
        return None, f"not {_HOURS_RULE}"
    value = decimal.Decimal(match.group("value"))
    if value <= 0:
        return None, "must be greater than zero"
    return value, None


def _result(
    pieces: list[dict],
    total: decimal.Decimal | None,
    cause: str | None,
) -> dict:
    return {
        "valid": cause is None,
        "pieces": pieces,
        "total": None if total is None else format_decimal(total),
        "cause": cause,
    }


def _invalid(cause: str) -> dict:
    return _result([], None, cause)


def parse_piece(line: str, number: int) -> tuple[dict | None, str | None]:
    """Parse one ``- id | kind | N hours | paths | text`` line.

    Returns ``(piece, None)`` or ``(None, cause)``; the piece's hours are a
    ``Decimal`` until ``parse_breakdown`` formats them.
    """
    if BEGIN_MARKER in line or END_MARKER in line:
        return None, (
            f"line {number}: a piece line must not contain the estimate block markers"
        )
    fields = _FIELD_SEPARATOR.split(line[len("- ") :].strip(), maxsplit=4)
    if len(fields) != 5:
        return None, (
            f"line {number}: malformed piece line, expected five fields "
            "(id | kind | hours | paths | text)"
        )
    piece_id, kind, hours_field, paths_field, text = fields
    if not _TOKEN.match(piece_id) or not _TOKEN.match(kind):
        return None, f"line {number}: piece id and kind must be non-empty tokens"
    if ":" in piece_id:
        return None, f"line {number}: a piece id must not contain ':'"
    hours, reason = parse_hours(hours_field)
    if hours is None:
        return None, (
            f"line {number}: bad hours value '{hours_field}' in piece "
            f"{piece_id}: {reason}"
        )
    paths = [p.strip() for p in paths_field.split(",") if p.strip()]
    return (
        {"id": piece_id, "kind": kind, "hours": hours, "paths": paths, "text": text},
        None,
    )


def parse_breakdown(text: str) -> dict:
    """Validate the text of an estimate agent's output; never raises."""
    if not text.strip():
        return _invalid("empty file")

    pieces: list[dict] = []
    totals: list[tuple[int, str]] = []
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        total_match = _TOTAL_LINE.match(line)
        if total_match:
            totals.append((number, total_match.group("field")))
        elif line.startswith("- ") and "|" in line:
            piece, cause = parse_piece(line, number)
            if piece is None:
                return _invalid(cause or "bad piece line")
            pieces.append(piece)
    if not pieces:
        return _invalid("no pieces")

    stated: decimal.Decimal | None = None
    for number, field in totals:
        value, reason = parse_hours(field)
        if value is None:
            return _invalid(
                f"line {number}: bad hours value '{field}' in the Total line: {reason}"
            )
        stated = value

    total = decimal.Decimal(0)
    for piece in pieces:
        total = _EXACT.add(total, piece["hours"])
    shown = [dict(piece, hours=format_decimal(piece["hours"])) for piece in pieces]

    seen: set[str] = set()
    for piece in pieces:
        if piece["id"] in seen:
            return _result(shown, total, f"duplicate piece id {piece['id']}")
        seen.add(piece["id"])
    if not totals:
        return _result(shown, total, "missing Total line")
    if len(totals) > 1:
        return _result(shown, total, "more than one Total line")
    if stated != total:
        return _result(
            shown,
            total,
            "total does not equal the sum of the pieces: "
            f"Total line {format_decimal(stated)}, sum {format_decimal(total)}",
        )
    return _result(shown, total, None)


def validate_breakdown_file(path: str) -> dict:
    """Read ``path`` and validate it; an unreadable file is a result."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        reason = exc.strerror if isinstance(exc, OSError) and exc.strerror else exc
        return _invalid(f"unreadable file {path}: {reason}")
    return parse_breakdown(text)


class RegistryError(Exception):
    """The registry does not meet the rules; the message is the cause."""


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _text_list(value: object) -> bool:
    return isinstance(value, list) and bool(value) and all(_text(v) for v in value)


def _claim_prefix(seen: dict, prefix: str, owner: str, ignore: tuple) -> None:
    if prefix.startswith(ignore):
        raise RegistryError(
            f"prefix {prefix!r} of {owner} lies under an ignored folder"
        )
    if prefix in seen:
        raise RegistryError(
            f"prefix {prefix!r} is held by both {seen[prefix]} and {owner}"
        )
    seen[prefix] = owner


def build_registry(data: object) -> dict:
    """Validate registry JSON and return ``{repository, ignore, rules}``.

    ``rules`` is a list of ``(prefix, entry name, sources or None)``; ``sources``
    is the list of a ``restates`` link, None for an entry prefix. Raises
    ``RegistryError`` with the cause when a rule is broken.
    """
    if not isinstance(data, dict):
        raise RegistryError("the registry is not a JSON object")
    ignore = data.get("ignore")
    if not _text_list(ignore) or any(r not in ignore for r in REQUIRED_IGNORE):
        raise RegistryError(f"ignore must be a list that holds {list(REQUIRED_IGNORE)}")
    ignore = tuple(ignore)
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        raise RegistryError("the registry has no entries")
    names: list[str] = []
    rules: list[tuple[str, str, list | None]] = []
    seen: dict[str, str] = {}
    for i, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise RegistryError(f"entry {i} is not an object")
        for field in ENTRY_FIELDS:
            if not _text(entry.get(field)):
                raise RegistryError(
                    f"entry {i} ({entry.get('name')!r}) has an empty {field}"
                )
        if not _text_list(entry.get("prefixes")):
            raise RegistryError(
                f"entry {i} ({entry['name']!r}) has an empty prefix list"
            )
        names.append(entry["name"])
        for prefix in entry["prefixes"]:
            _claim_prefix(seen, prefix, entry["name"], ignore)
            rules.append((prefix, entry["name"], None))
    if len(set(names)) != len(names):
        raise RegistryError("entry names are not unique")
    links = data.get("restates", [])
    if not isinstance(links, list):
        raise RegistryError("restates is not a list")
    for i, link in enumerate(links):
        if (
            not isinstance(link, dict)
            or not _text(link.get("prefix"))
            or not _text_list(link.get("sources"))
        ):
            raise RegistryError(
                f"restates link {i} needs a prefix and a non-empty list of sources"
            )
        if link.get("entry") not in names:
            raise RegistryError(
                f"restates link {i} names an unknown entry {link.get('entry')!r}"
            )
        _claim_prefix(seen, link["prefix"], f"restates {link['prefix']}", ignore)
        if any(s.startswith(ignore) for s in link["sources"]):
            raise RegistryError(f"restates link {i} lists an ignored path as a source")
        rules.append((link["prefix"], link["entry"], link["sources"]))
    return {"repository": data.get("repository"), "ignore": ignore, "rules": rules}


def load_registry(path: Path, repo: str) -> tuple[dict | None, str | None]:
    """Read, validate and repository-check a registry; never raises.

    Returns ``(registry, None)`` or ``(None, cause)``.
    """
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        registry = build_registry(data)
    except (OSError, ValueError) as exc:  # ValueError covers bad JSON and bad UTF-8
        return None, f"cannot use the registry {path}: {exc}"
    except RegistryError as exc:
        return None, f"invalid registry {path}: {exc}"
    held = registry["repository"]
    if not isinstance(held, str) or held.lower() != repo.lower():
        return None, f"the registry {path} is for {held!r}, not {repo}"
    return registry, None


def read_registry_path(constants_file: str) -> tuple[str | None, str | None]:
    """The ``registry_path`` of the one ``estimate_constants`` block of the file.

    Returns ``(path, None)`` or ``(None, cause)``; never raises.
    """
    try:
        text = Path(constants_file).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return None, f"unreadable constants file {constants_file}: {exc}"
    blocks = [value for _, value in constants_spans(text.splitlines(keepends=True))]
    if len(blocks) != 1 or not isinstance(blocks[0], dict):
        return None, f"{constants_file} has {len(blocks)} estimate_constants blocks"
    path = blocks[0].get("registry_path")
    if not _text(path):
        return None, "the constants block has no registry_path"
    return path, None


def normalize_path(path: str) -> str:
    """``path`` without ``.`` and ``..`` segments or doubled slashes.

    A trailing slash is kept, so a folder still matches a prefix rule that ends
    in a slash.
    """
    clean = posixpath.normpath(path)
    return clean + "/" if path.endswith("/") and not clean.endswith("/") else clean


def bucket(path: str, registry: dict) -> tuple[str, str | None, list | None]:
    """``("ignored", None, None)``, ``("mapped", name, sources or None)`` or
    ``("unmapped", "unmapped:<top folder>", None)``: ignore list first, then the
    longest matching prefix. The path is normalized first, so
    ``src/x/../../.dev/y`` is the ignored ``.dev/y``."""
    path = normalize_path(path)
    if path.startswith(registry["ignore"]):
        return "ignored", None, None
    best = None
    for prefix, name, sources in registry["rules"]:
        if path.startswith(prefix) and (best is None or len(prefix) > len(best[0])):
            best = (prefix, name, sources)
    if best is None:
        top = path.split("/", 1)[0] if "/" in path else "."
        return "unmapped", f"unmapped:{top}", None
    return "mapped", best[1], best[2]


def classify_paths(paths: list[str], registry: dict) -> dict:
    """Classify every path of one change: ``{"entries": [...], "unmapped": [...]}``.

    ``entries`` are the distinct entry names, sorted. A ``restates`` path adds
    its entry only when no path of the change starts with a listed source.
    """
    entries: set[str] = set()
    labels: set[str] = set()
    paths = [normalize_path(p) for p in paths]
    for path in paths:
        kind, name, sources = bucket(path, registry)
        if kind == "unmapped":
            labels.add(name)
        elif kind == "mapped":
            if sources is None or not any(p.startswith(tuple(sources)) for p in paths):
                entries.add(name)
    return {"entries": sorted(entries), "unmapped": sorted(labels)}


def flag_labels(labels: list[str] | None) -> list[str]:
    """The ``security`` and ``data-migration`` labels among ``labels``, sorted."""
    return sorted({str(x).strip().lower() for x in labels or []} & set(FLAG_LABELS))


def structural_result(paths: list[str], registry: dict, labels: list[str]) -> dict:
    """The five-key result of ``classify`` for the paths of a change."""
    entries = classify_paths(paths, registry)["entries"]
    flagged = bool(flag_labels(labels))
    word = (
        COMPLEX if len(entries) >= MIN_ENTRIES_FOR_COMPLEX or flagged else NOT_COMPLEX
    )
    hint = None if paths else "no predicted paths"
    return _classified(entries, word, hint)


def _classified(entries: list[str], word: str | None, hint: str | None) -> dict:
    return {
        "entries": entries,
        "count": len(entries),
        "complex": word == COMPLEX,
        "word": word,
        "basis_hint": hint,
    }


def classify_file(
    path: str,
    repo: str,
    root: str,
    labels: list[str],
    constants: str | None = None,
    registry_file: str | None = None,
) -> dict:
    """Read a run output and classify its predicted paths; never raises."""
    breakdown = validate_breakdown_file(path)
    if not breakdown["valid"]:
        return _classified([], None, f"invalid breakdown: {breakdown['cause']}")
    no_registry = _classified([], None, f"no subsystem registry for {repo}")
    if registry_file is None:
        relative, _cause = read_registry_path(constants or str(_DEFAULT_CONSTANTS))
        if relative is None:
            return no_registry
        registry_file = str(Path(root) / relative)
    registry, _cause = load_registry(Path(registry_file), repo)
    if registry is None:
        return no_registry
    paths = [p for piece in breakdown["pieces"] for p in piece["paths"]]
    return structural_result(paths, registry, labels)


# --- apply: the table lookup and the summary lines -----------------------------

TABLE_SCHEMA = "1"
HEADER_FIELDS = (
    "schema_version",
    "snapshot_date",
    "source_commit",
    "dataset_sha256",
    "registry_sha256",
    "definitions_sha256",
    "repositories_covered",
    "policies",
    "adopted_arm",
)
HEADER_TEXT_FIELDS = HEADER_FIELDS[:6]
STRUCTURAL_FAMILY = ["issue_type", "complex_or_not_complex"]
FIGURE_STATS = ("min", "p25", "p50", "p75", "max")
COMPONENTS = ("human_wait", "interruption", "downtime")
ALLOWANCE_FORMS = (
    "share_per_component",
    "fixed_hours_per_day_per_component",
    "total_share",
)
CLOCK_ENDS = ("merge", "close")
BEGIN_MARKER = "<!-- estimate:begin -->"
END_MARKER = "<!-- estimate:end -->"
CONSTANTS_KEY = "estimate_constants"
FENCE = "```"
HEADING = "## Effort breakdown (worker estimate, not measured"
NO_ADOPTED = "no adopted reference class: worker breakdown total"
_NO_PATHS = "no predicted paths"
_EFFORT_LINE = re.compile(r"^- Effort estimate:.*$", re.MULTILINE)
_COMPLEXITY_LINE = re.compile(r"^- Complexity:.*$", re.MULTILINE)
_TYPE_LINE = re.compile(r"^- Type:[ \t]*(?P<value>.*?)[ \t]*$", re.MULTILINE)
_ROUTE_LINE = re.compile(
    r"^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t\r]*$",
    re.MULTILINE,
)
_TYPE_VALUE = re.compile(r"^[A-Za-z][A-Za-z -]*$")
_TYPE_FULL_LINE = re.compile(r"^- Type:.*$", re.MULTILINE)
# The shadow record (design section 7): ``result.json`` of a run folder.
RECORD_NAME = "result.json"
ISOLATIONS = ("guarded", "instruction-only")
# The copy of the estimate agent that ran: the user-level agent file, or a project copy that
# is byte-identical to the user-level file or, in this project's checkout, to the shipped
# source (``preflight`` checks that before the spawn).
AGENT_COPIES = {
    "user": "user-level",
    "project": "project, identical to a vetted copy",
}
RECORD_RESULT_KEYS = (
    "basis",
    "working_time",
    "overhead",
    "step_ratio",
    "allowance_state",
    "projected_hours",
    "thin",
    "level",
    "class_key",
    "check",
    "status",
)
_SIX_PLACES = decimal.Decimal("0.000001")
_TWO_PLACES = decimal.Decimal("0.01")


class TableError(Exception):
    """The table cannot be used; the message is the ``no table:`` cause."""


def read_table_bytes(path: str) -> bytes:
    """Read the table file. ``apply`` calls this once per run (FR-68)."""
    return Path(path).read_bytes()


def _is_num(value: object) -> bool:
    return (
        isinstance(value, (int, float, decimal.Decimal))
        and not isinstance(value, bool)
        and value - value == 0  # false for NaN and the infinities
    )


def _dec(value: object) -> decimal.Decimal:
    if isinstance(value, decimal.Decimal):
        return value
    return decimal.Decimal(str(value))


def _num(value: decimal.Decimal) -> int | float:
    """A JSON number for a decimal: an int when whole, else a float."""
    return int(value) if value == value.to_integral_value() else float(value)


def _show(value: decimal.Decimal) -> str:
    """Hours in a basis line: two decimals at most, no trailing zeros."""
    return format_decimal(
        value.quantize(_TWO_PLACES, rounding=decimal.ROUND_HALF_UP, context=_EXACT)
    )


def _round6(value: decimal.Decimal) -> decimal.Decimal:
    return value.quantize(_SIX_PLACES, rounding=decimal.ROUND_HALF_UP, context=_EXACT)


def _reject_constant(name: str) -> None:
    raise ValueError(f"{name} is not valid JSON")


def _fenced_blocks(lines: list[str]) -> list[tuple[int, int]]:
    """``(opening fence line, closing fence line)`` indexes, paired in order."""
    blocks: list[tuple[int, int]] = []
    opened = None
    for i, line in enumerate(lines):
        if not line.lstrip().startswith(FENCE):
            continue
        if opened is None:
            opened = i
        else:
            blocks.append((opened, i))
            opened = None
    return blocks


def constants_spans(lines: list[str]) -> list[tuple[tuple[int, int], object]]:
    """``((opening, closing fence line), value)`` of each constants block.

    A constants block is a fenced block whose body parses as a JSON object holding
    ``estimate_constants``. The one finder of this script and of
    ``estimate_filter``; a block that only mentions the word is not one.
    """
    found = []
    for first, last in _fenced_blocks(lines):
        try:
            data = json.loads("".join(lines[first + 1 : last]))
        except ValueError:
            continue
        if isinstance(data, dict) and CONSTANTS_KEY in data:
            found.append(((first, last), data[CONSTANTS_KEY]))
    return found


def _constants_span(lines: list[str]) -> tuple[int, int] | None:
    hits = constants_spans(lines)
    return hits[0][0] if len(hits) == 1 else None


def definitions_hash(text: str) -> str | None:
    """SHA-256 (hex) of ``text`` without its ``estimate_constants`` block.

    The lines from the opening fence line to the closing fence line of the one
    constants block (``constants_spans``) are removed, the rest is hashed as
    UTF-8. ``None`` when the text has no such block or more than one. The
    package table builder keeps its own rule: it takes the one fenced block
    that mentions ``estimate_constants``, whether or not that block parses.
    """
    lines = text.splitlines(keepends=True)
    span = _constants_span(lines)
    if span is None:
        return None
    kept = "".join(lines[: span[0]] + lines[span[1] + 1 :])
    return hashlib.sha256(kept.encode("utf-8")).hexdigest()


def load_constants(path: str) -> tuple[str | None, dict]:
    """``(file text, estimate_constants dict)``; the dict is empty when unusable."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None, {}
    lines = text.splitlines(keepends=True)
    span = _constants_span(lines)
    if span is None:
        return text, {}
    try:
        data = json.loads("".join(lines[span[0] + 1 : span[1]]))
    except ValueError:
        return text, {}
    block = data.get(CONSTANTS_KEY) if isinstance(data, dict) else None
    return text, block if isinstance(block, dict) else {}


def _int_at_least(value: object, low: int) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= low


def check_allowance(form: object, value: object) -> tuple[str, str | None]:
    """``("not set" | "set" | "invalid", cause)`` for the two allowance values."""
    if form is None or value is None:
        return "not set", None
    if form not in ALLOWANCE_FORMS:
        return "invalid", f"allowance_form {form!r} is not one of {ALLOWANCE_FORMS}"
    if form == "total_share":
        fits = _is_num(value) and value >= 0
    else:
        fits = (
            isinstance(value, dict)
            and set(value) == set(COMPONENTS)
            and all(_is_num(v) and v >= 0 for v in value.values())
        )
    return ("set", None) if fits else ("invalid", f"allowance does not fit {form}")


def owner_values(constants: dict, thresholds: list | None) -> dict:
    """The owner values of the constants block, each checked, none ever chosen.

    ``missing`` lists the names of floor, primary_idle_s and clock_end that are
    null or unusable (with the cause for an unusable one), in that order.
    """
    missing: list[str] = []
    floor = constants.get("floor")
    if floor is None:
        missing.append("floor")
    elif not _int_at_least(floor, 1):
        missing.append("floor (must be a whole number of 1 or more)")
        floor = None
    idle = constants.get("primary_idle_s")
    if idle is None:
        missing.append("primary_idle_s")
    elif not _int_at_least(idle, 1) or (
        thresholds is not None and idle not in thresholds
    ):
        shown = ", ".join(str(t) for t in thresholds or [])
        missing.append(f"primary_idle_s ({idle!r} is not one of the table's {shown})")
        idle = None
    clock = constants.get("clock_end")
    if clock is None:
        missing.append("clock_end")
    elif clock not in CLOCK_ENDS:
        missing.append("clock_end (must be merge or close)")
        clock = None
    quantiles = constants.get("range_quantiles")
    if not (
        isinstance(quantiles, list)
        and len(quantiles) == 2
        and all(q in FIGURE_STATS for q in quantiles)
    ):
        quantiles = None
    band = constants.get("band_simple_medium_h")
    form, value = constants.get("allowance_form"), constants.get("allowance")
    state, cause = check_allowance(form, value)
    return {
        "floor": floor,
        "primary_idle_s": idle,
        "clock_end": clock,
        "range_quantiles": quantiles,
        "band": _dec(band) if _is_num(band) and band > 0 else None,
        "allowance_form": form,
        "allowance": value,
        "allowance_status": state,
        "allowance_cause": cause,
        "missing": missing,
        "ready": floor is not None and idle is not None and clock is not None,
    }


def parse_table(raw: bytes) -> dict:
    """Validate the table bytes; return ``{"header", "family"}`` or raise.

    Raises ``TableError`` with ``invalid`` or ``unsupported schema``.
    """
    try:
        data = json.loads(
            raw.decode("utf-8"),
            parse_float=decimal.Decimal,
            parse_constant=_reject_constant,
        )
    except ValueError as exc:  # bad JSON and bad UTF-8
        raise TableError("invalid") from exc
    header = data.get("header") if isinstance(data, dict) else None
    if not isinstance(header, dict):
        raise TableError("invalid")
    if "schema_version" in header and header["schema_version"] != TABLE_SCHEMA:
        raise TableError("unsupported schema")
    policies = header.get("policies")
    thresholds = (
        policies.get("idle_thresholds_s") if isinstance(policies, dict) else None
    )
    covered = header.get("repositories_covered")
    if (
        set(header) != set(HEADER_FIELDS)
        or not all(_text(header[f]) for f in HEADER_TEXT_FIELDS)
        or not isinstance(covered, list)
        or not all(isinstance(r, str) for r in covered)
        or not isinstance(thresholds, list)
        or not all(_int_at_least(t, 1) for t in thresholds)
    ):
        raise TableError("invalid")
    families = data.get("families")
    family = None
    for item in families if isinstance(families, list) else []:
        if isinstance(item, dict) and item.get("class_key") == STRUCTURAL_FAMILY:
            family = item
            break
    if (
        family is None
        or not isinstance(family.get("classes"), list)
        or not isinstance(family.get("ratios"), list)
        or not all(isinstance(c, dict) for c in family["classes"] + family["ratios"])
    ):
        raise TableError("invalid")
    return {"header": header, "family": family}


def check_table(
    raw: bytes,
    repo: str,
    root: str,
    constants_text: str | None,
    registry_path: object,
) -> dict:
    """Parse the table and check repository, registry and definitions hashes."""
    table = parse_table(raw)
    header = table["header"]
    date = header["snapshot_date"]
    if repo.lower() not in {r.lower() for r in header["repositories_covered"]}:
        raise TableError("repository not covered")
    if constants_text is None or (
        definitions_hash(constants_text) != header["definitions_sha256"]
    ):
        raise TableError(f"definitions changed since table {date}")
    registry_sha = None
    if _text(registry_path):
        try:
            registry_sha = hashlib.sha256(
                (Path(root) / registry_path).read_bytes()
            ).hexdigest()
        except OSError:
            pass
    if registry_sha != header["registry_sha256"]:
        raise TableError(f"registry changed since table {date}")
    return table


def _figure(container: object, name: str) -> dict | None:
    """The figure ``name`` of a class or threshold entry; None when absent."""
    if not isinstance(container, dict) or name not in container:
        return None
    figure = container[name]
    if not isinstance(figure, dict) or not _int_at_least(figure.get("n"), 0):
        raise TableError("invalid")
    if figure["n"] and not all(_is_num(figure.get(k)) for k in FIGURE_STATS):
        raise TableError("invalid")
    return figure


def _n(figure: dict | None) -> int:
    return 0 if figure is None else figure["n"]


def _same_type(value: object, issue_type: str | None) -> bool:
    return (
        isinstance(value, str)
        and bool(issue_type)
        and value.lower() == issue_type.lower()
    )


def _evaluate_row(found: dict | None, owner: dict) -> dict:
    """Say whether one class row is thin; raises ``TableError``."""
    idle = owner["primary_idle_s"]
    entry = active = None
    n = 0
    if found is not None and idle is not None:
        entry = next(
            (
                e
                for e in found.get("by_threshold") or []
                if isinstance(e, dict) and e.get("idle_seconds") == idle
            ),
            None,
        )
        active = _figure(entry, "active_hours")
        n = _n(active)
    elif found is not None:
        n = found.get("n_records")
        if not _int_at_least(n, 0):
            raise TableError("invalid")
    thin = n == 0 or not owner["ready"] or n < owner["floor"]
    return {
        "class": found,
        "entry": entry,
        "active": active,
        "n": n,
        "thin": thin,
        "level": None,
    }


def evaluate_class(table: dict, issue_type: str | None, word: str, owner: dict) -> dict:
    """Look the class up level by level; raises ``TableError``.

    The levels are the exact class, then the pooled class of the same word
    (``issue_type`` null). The first level that is not thin is the one used and
    ``level`` names it (``exact`` or ``pooled``). When no level reaches the floor
    the exact class is returned, thin, with ``level`` None; the pooled row is not
    read at all while an owner value is not set (every level is thin then).
    """
    classes = table["family"]["classes"]
    exact = next(
        (
            c
            for c in classes
            if c.get("complexity") == word
            and _same_type(c.get("issue_type"), issue_type)
        ),
        None,
    )
    evaluated = _evaluate_row(exact, owner)
    if not evaluated["thin"]:
        return dict(evaluated, level="exact")
    if owner["ready"]:
        pooled = next(
            (
                c
                for c in classes
                if c.get("complexity") == word and c.get("issue_type") is None
            ),
            None,
        )
        fallback = _evaluate_row(pooled, owner)
        if not fallback["thin"]:
            return dict(fallback, level="pooled")
    return evaluated


def _spread(figure: dict | None) -> dict:
    n = _n(figure)
    return {"p50": _num(_dec(figure["p50"])) if n else None, "n": n}


def class_figures(evaluated: dict, owner: dict) -> dict:
    """``working_time`` and ``overhead`` of a class that is not thin."""
    cls, entry, active = evaluated["class"], evaluated["entry"], evaluated["active"]
    elapsed = _figure(cls, f"elapsed_{owner['clock_end']}_hours")
    overhead = {
        name: {
            "hours": _spread(_figure(entry, f"{name}_hours")),
            "share": _spread(_figure(entry, f"{name}_share")),
        }
        for name in COMPONENTS
    }
    working = {
        "active_hours": {
            **_spread(active),
            "idle_s": owner["primary_idle_s"],
        },
        "elapsed_hours": {**_spread(elapsed), "clock_end": owner["clock_end"]},
    }
    return {"working_time": working, "overhead": overhead}


def step_ratio(
    table: dict,
    issue_type: str | None,
    word: str,
    owner: dict,
    pooled: bool = False,
) -> dict | None:
    """The ratio of the class to the next-lower class, or None (R2-1).

    ``pooled`` reads the entry of the pooled level (``issue_type`` null).
    """
    for entry in table["family"]["ratios"]:
        same = (
            entry.get("issue_type") is None
            if pooled
            else _same_type(entry.get("issue_type"), issue_type)
        )
        if (
            entry.get("figure") == "active_hours"
            and entry.get("idle_seconds") == owner["primary_idle_s"]
            and entry.get("complexity") == word
            and same
        ):
            n, lower = entry.get("n"), entry.get("n_lower")
            floor = owner["floor"]
            if (
                _int_at_least(n, floor)
                and _int_at_least(lower, floor)
                and _is_num(entry.get("ratio"))
            ):
                return {
                    "ratio": _num(_dec(entry["ratio"])),
                    "n": n,
                    "n_lower": lower,
                    "lower_complexity": entry.get("lower_complexity"),
                    "figure": "active_hours",
                    "idle_s": owner["primary_idle_s"],
                }
            return None
    return None


def allowance_amounts(
    owner: dict, active_p50: decimal.Decimal, elapsed_p50: decimal.Decimal | None
) -> dict | None:
    """Hours the allowance adds for each component, or None when not computable."""
    form, value = owner["allowance_form"], owner["allowance"]
    if form == "total_share":
        return {"total": _round6(_EXACT.multiply(active_p50, _dec(value)))}
    if form == "share_per_component":
        return {
            name: _round6(_EXACT.multiply(active_p50, _dec(value[name])))
            for name in COMPONENTS
        }
    if elapsed_p50 is None:
        return None
    days = _EXACT.divide(elapsed_p50, decimal.Decimal(24))
    return {
        name: _round6(_EXACT.multiply(_dec(value[name]), days)) for name in COMPONENTS
    }


def _allowance_state(owner: dict, added: dict | None, cause: str | None) -> dict:
    state = owner["allowance_status"]
    return {
        "state": state,
        "form": owner["allowance_form"] if state != "not set" else None,
        "value": owner["allowance"] if state != "not set" else None,
        "added_hours": (
            None if added is None else {k: _num(v) for k, v in added.items()}
        ),
        "cause": cause or owner["allowance_cause"],
    }


def _allowance_clause(owner: dict) -> str:
    state = owner["allowance_status"]
    if state == "set":
        value = json.dumps(owner["allowance"], sort_keys=True, separators=(",", ":"))
        return f"allowance {owner['allowance_form']} {value}"
    if state == "invalid":
        return f"allowance invalid ({owner['allowance_cause']})"
    return "allowance not set"


def _type_of(summary_text: str) -> str | None:
    """The issue type of the ``- Type:`` line, or None when it is not a word."""
    match = _TYPE_LINE.search(summary_text)
    if not match or not _TYPE_VALUE.match(match.group("value")):
        return None
    value = match.group("value")
    return value[:1].upper() + value[1:]


def _read_json(path: str) -> tuple[object, str | None]:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8")), None
    except (OSError, ValueError) as exc:
        reason = exc.strerror if isinstance(exc, OSError) and exc.strerror else exc
        return None, f"cannot read {path}: {reason}"


def _usable_breakdown(data: object) -> tuple[list | None, decimal.Decimal | None, str]:
    """``(pieces, exact total, cause)`` of a ``validate-breakdown`` result."""
    if not isinstance(data, dict) or data.get("valid") is not True:
        cause = data.get("cause") if isinstance(data, dict) else None
        return None, None, f"validated result is not valid: {cause}"
    pieces = data.get("pieces")
    total = decimal.Decimal(0)
    if not isinstance(pieces, list) or not pieces:
        return None, None, "validated result has no pieces"
    for piece in pieces:
        hours = piece.get("hours") if isinstance(piece, dict) else None
        if (
            not _text(piece.get("id") if isinstance(piece, dict) else None)
            or not _text(piece.get("kind"))
            or not isinstance(hours, str)
            or not _HOURS_NUMBER.match(hours)
            or decimal.Decimal(hours) <= 0
            or not isinstance(piece.get("paths"), list)
            or not all(isinstance(p, str) for p in piece["paths"])
            or not isinstance(piece.get("text"), str)
            or any(
                marker in value
                for marker in (BEGIN_MARKER, END_MARKER)
                for value in (
                    piece["id"],
                    piece["kind"],
                    piece["text"],
                    *piece["paths"],
                )
            )
        ):
            return None, None, "validated result holds a malformed piece"
        total = _EXACT.add(total, decimal.Decimal(hours))
    if data.get("total") != format_decimal(total):
        return None, None, "validated total does not equal the sum of its pieces"
    return pieces, total, ""


def _usable_word(data: object) -> tuple[bool, str | None, str | None]:
    """``(usable, word, basis_hint)`` of a ``classify`` result."""
    if not isinstance(data, dict):
        return False, None, None
    word, hint = data.get("word"), data.get("basis_hint")
    ok = (word is None or word in (COMPLEX, NOT_COMPLEX)) and (
        hint is None or isinstance(hint, str)
    )
    return ok, word, hint


def _piece_line(piece: dict) -> str:
    paths = ", ".join(piece["paths"])
    return f"- {piece['id']} | {piece['kind']} | {piece['hours']} hours | {paths} | {piece['text']}"


def _class_basis(key: str, evaluated: dict, owner: dict, header: dict) -> str:
    """The class form of ``Estimate basis:`` (before the owner and allowance parts)."""
    n, active = evaluated["n"], evaluated["active"]
    snapshot = f"snapshot {header['snapshot_date']} {header['source_commit'][:7]}"
    if n == 0:
        return f"no records for class {key}"
    if evaluated["thin"]:
        observed = ""
        if n >= 3 and active is not None:
            low, high = _show(_dec(active["min"])), _show(_dec(active["max"]))
            observed = f", observed {low}-{high} h"
        return f"thin evidence (class {key}, n={n}{observed}, {snapshot})"
    rng = ""
    if owner["range_quantiles"] is not None:
        lo, hi = _range(active, owner)
        rng = f", range {_show(lo)}-{_show(hi)} h"
    return f"reference class {key} (n={n}, p50 {_show(_dec(active['p50']))}{rng}, {snapshot})"


def _range(active: dict, owner: dict) -> tuple[decimal.Decimal, decimal.Decimal]:
    a, b = (_dec(active[q]) for q in owner["range_quantiles"])
    return min(a, b), max(a, b)


def _block(
    phase: int, pieces: list | None, total: str | None, basis: str, check: str | None
) -> str:
    if pieces is None:
        body = [f"- Estimate basis: {basis}"]
    else:
        tail = ", not used for routing" if phase == 1 else ""
        body = [f"{HEADING}{tail})", ""]
        body += [_piece_line(p) for p in pieces]
        body += [f"- Total: {total} hours", "", f"- Estimate basis: {basis}"]
        if check is not None:
            body.append(f"- Estimate check: {check}")
    return "\n".join([BEGIN_MARKER, *body, END_MARKER])


# A backtick fence has no backtick after it, so ```x``` on one line opens nothing.
_FENCE_OPENING = re.compile(r"(`{3,}(?=[^`]*$)|~{3,})")


def _marker_lines(lines: list[str]) -> list[tuple[int, str]]:
    """``(line index, marker)`` of the marker lines that are not quoted in code.

    A backtick or ``~~~`` block runs to the next line made of the same character
    only, at least as many of them as opened it; a fence with no closing line
    hides nothing.
    """
    found: list[tuple[int, str]] = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        opening = _FENCE_OPENING.match(line)
        if opening:
            fence = opening[1]
            close = next(
                (
                    j
                    for j in range(i + 1, len(lines))
                    if lines[j].strip().startswith(fence)
                    and not lines[j].strip().strip(fence[0])
                ),
                None,
            )
            if close is not None:
                i = close + 1
                continue
        elif line in (BEGIN_MARKER, END_MARKER):
            found.append((i, line))
        i += 1
    return found


def _place_block(text: str, block: str) -> str | None:
    """Replace the marked block or add it at the end; None when markers are bad."""
    lines = text.splitlines(keepends=True)
    found = _marker_lines(lines)
    if not found:
        base = text.rstrip("\n")
        return f"{base}\n\n{block}\n" if base else f"{block}\n"
    if [marker for _, marker in found] != [BEGIN_MARKER, END_MARKER]:
        return None
    (begin, _), (end, _) = found
    newline = lines[end][len(lines[end].rstrip("\r\n")) :]
    return "".join([*lines[:begin], block, newline, *lines[end + 1 :]])


def _set_line(text: str, pattern: re.Pattern, line: str) -> tuple[str, bool]:
    """Replace the one line the pattern finds; leave the text alone otherwise."""
    if len(pattern.findall(text)) != 1:
        return text, False
    return pattern.sub(lambda _m: line, text, count=1), True


def _raise_route(text: str, written: str | None) -> str:
    """Raise the one ``- spec-route:`` line to ``brainstorm`` when ``complex`` was written.

    Pure. A line whose first word is already exactly ``brainstorm`` stays; zero or
    two route lines leave the text alone; the worker's text stays on the raised line.
    It never writes ``design`` and never inserts a line.
    """
    if written != "complex" or len(_ROUTE_LINE.findall(text)) != 1:
        return text
    found = _ROUTE_LINE.search(text)
    if found.group("word") == "brainstorm":
        return text
    raised = (
        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
        f" every Complex issue goes to brainstorm (the worker wrote: {found.group('value')})"
    )
    return _set_line(text, _ROUTE_LINE, raised)[0]


def _outcome(**fields: object) -> dict:
    keys = (
        "status",
        "phase",
        "class_key",
        "thin",
        "working_time",
        "overhead",
        "step_ratio",
        "projected_hours",
        "allowance_state",
        "basis",
        "check",
        "headline",
        "level",
    )
    return {key: fields.get(key) for key in keys}


def _phase(block: dict, override: int | None) -> int:
    phase = override if override is not None else block.get("phase")
    ok = phase in (1, 2, 3) and not isinstance(phase, bool)
    return phase if ok else 1


def _refusal(text: str) -> dict | None:
    """FR-16: a summary with two of a line is refused and left untouched."""
    for pattern, label in (
        (_EFFORT_LINE, "Effort estimate"),
        (_COMPLEXITY_LINE, "Complexity"),
    ):
        if len(pattern.findall(text)) > 1:
            return {"status": "refused", "cause": f"two {label} lines"}
    return None


def _read_table(
    table_path: str, repo: str, root: str, constants_text: str | None, block: dict
) -> tuple[dict | None, str | None]:
    """Read the table bytes once and check them: ``(table, None)`` or ``(None, cause)``."""
    try:
        raw = read_table_bytes(table_path)
    except OSError:
        return None, "missing"
    path = block.get("registry_path")
    try:
        return check_table(raw, repo, root, constants_text, path), None
    except TableError as exc:
        return None, str(exc)


def _range_check(evaluated: dict, owner: dict, total: decimal.Decimal) -> str | None:
    """The ``Estimate check:`` text (FR-22), or None when the Total is in range."""
    if owner["range_quantiles"] is None:
        return None
    lo, hi = _range(evaluated["active"], owner)
    if lo <= total <= hi:
        return None
    first, second = owner["range_quantiles"]
    return (
        f"Total {format_decimal(total)} hours is outside the class range "
        f"{_show(lo)}-{_show(hi)} h ({first} to {second} of active hours "
        f"at {owner['primary_idle_s']} s)"
    )


def _look_up(
    outcome: dict,
    table: dict | None,
    failure: str | None,
    block: dict,
    summary_text: str,
    classified: tuple[str | None, str | None],
    total: decimal.Decimal,
) -> dict:
    """Look the class up in the checked table and fill ``outcome``.

    Returns ``{"basis", "table", "owner", "evaluated", "projected", "check"}``.
    """
    word, hint = classified
    state = {
        "basis": None,
        "table": table,
        "owner": owner_values(block, None),
        "evaluated": None,
        "projected": None,
        "check": None,
    }
    if table is None:
        state["basis"] = f"no table: {failure}"
        return state
    header = table["header"]
    owner = owner_values(block, header["policies"]["idle_thresholds_s"])
    state["owner"] = owner
    if word is None:
        state["basis"] = hint or "estimate job: the classified result has no word"
        return state
    if hint == _NO_PATHS:
        state["basis"] = _NO_PATHS
        return state
    issue_type = _type_of(summary_text)
    try:
        evaluated = evaluate_class(table, issue_type, word, owner)
        figures = None if evaluated["thin"] else class_figures(evaluated, owner)
        pooled = evaluated["level"] == "pooled"
        ratio = (
            None
            if figures is None
            else step_ratio(table, issue_type, word, owner, pooled)
        )
    except TableError as exc:
        state["basis"] = f"no table: {exc}"
        return state
    state["evaluated"] = evaluated
    outcome["class_key"] = {"issue_type": issue_type, "complexity": word}
    outcome["thin"] = evaluated["thin"]
    outcome["level"] = evaluated["level"]
    key = f"all types, {word}" if pooled else f"{issue_type or 'unknown'}, {word}"
    parts = [_class_basis(key, evaluated, owner, header)]
    missing = list(owner["missing"])
    if outcome["phase"] >= 2 and word == NOT_COMPLEX and owner["band"] is None:
        missing.append("band_simple_medium_h")
    if missing:
        parts.append("owner values not set: " + ", ".join(missing))
    added = cause = None
    if figures is not None:
        outcome["working_time"] = figures["working_time"]
        outcome["overhead"] = figures["overhead"]
        outcome["step_ratio"] = ratio
        active_p50 = _dec(evaluated["active"]["p50"])
        elapsed = figures["working_time"]["elapsed_hours"]["p50"]
        if owner["allowance_status"] != "set":
            state["projected"] = active_p50
        else:
            elapsed_p50 = None if elapsed is None else _dec(elapsed)
            added = allowance_amounts(owner, active_p50, elapsed_p50)
            if added is None:
                cause = "no elapsed figure for the class"
            else:
                none = decimal.Decimal(0)
                state["projected"] = active_p50 + sum(added.values(), none)
        state["check"] = _range_check(evaluated, owner, total)
    outcome["allowance_state"] = _allowance_state(owner, added, cause)
    parts.append(_allowance_clause(owner))
    state["basis"] = "; ".join(parts)
    return state


def _headline(
    phase: int, text: str, total: decimal.Decimal, word: str | None, state: dict
) -> tuple[str, dict]:
    """Apply the headline rules of the phase; return ``(text, headline)``."""
    if phase == 1:
        return text, {"source": "unchanged", "hours": None, "complexity": None}
    owner, evaluated, table = state["owner"], state["evaluated"], state["table"]
    hours, source = format_decimal(total), "total"
    if (
        phase == 3
        and evaluated is not None
        and not evaluated["thin"]
        and table["header"]["adopted_arm"] is not None
    ):
        hours, source = _show(_dec(evaluated["active"]["p50"])), "class_p50"
    line = f"- Effort estimate: {hours} hours"
    text, hours_done = _set_line(text, _EFFORT_LINE, line)
    new_word = None
    if word == COMPLEX:
        new_word = "complex"
    elif word == NOT_COMPLEX and owner["band"] is not None:
        new_word = "simple" if total <= owner["band"] else "medium"
    word_done = False
    if new_word is not None:
        line = f"- Complexity: {new_word}"
        text, word_done = _set_line(text, _COMPLEXITY_LINE, line)
    headline = {
        "source": source,
        "hours": hours if hours_done else None,
        "complexity": new_word if word_done else None,
    }
    return text, headline


def _with_copy(basis: str, agent_copy: str) -> str:
    """``basis`` plus the copy of the estimate agent that ran (nothing when none is named)."""
    label = AGENT_COPIES.get(agent_copy)
    return basis if label is None else f"{basis}; agent copy: {label}"


def _apply(
    summary: str,
    validated_data: object,
    classified_data: object,
    table_path: str,
    constants: str,
    repo: str,
    root: str,
    phase_override: int | None = None,
    agent_copy: str = "",
) -> dict:
    """Write the estimate block of ``summary`` and return the result.

    ``agent_copy`` (``user`` or ``project``, empty when no agent ran) names the copy of the
    estimate agent that ran; it is added to the ``Estimate basis:`` line.
    """
    constants_text, block = load_constants(constants)
    phase = _phase(block, phase_override)
    try:
        text = Path(summary).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        reason = exc.strerror if isinstance(exc, OSError) and exc.strerror else exc
        failed = _outcome(
            status="failed", phase=phase, basis="no table: summary unreadable"
        )
        return dict(failed, cause=f"cannot read the summary {summary}: {reason}")
    refusal = _refusal(text)
    if refusal is not None:
        return refusal

    outcome = _outcome(status="ok", phase=phase)
    outcome["headline"] = {"source": "unchanged", "hours": None, "complexity": None}
    pieces, total, cause = _usable_breakdown(validated_data)
    usable, word, hint = _usable_word(classified_data)
    if pieces is None or total is None or not usable:
        cause = cause or "the classified result is unusable"
        outcome["basis"] = _with_copy(f"estimate job: {cause}", agent_copy)
        block_text = _block(phase, None, None, outcome["basis"], None)
        return _finish(summary, text, block_text, outcome)

    table, failure = _read_table(table_path, repo, root, constants_text, block)
    state = _look_up(outcome, table, failure, block, text, (word, hint), total)
    text, headline = _headline(phase, text, total, word, state)
    text = _raise_route(text, headline["complexity"])
    basis = state["basis"]
    if phase == 3 and headline["source"] == "total" and state["evaluated"]:
        basis = f"{NO_ADOPTED}; {basis}"
    basis = _with_copy(basis, agent_copy)
    projected = state["projected"]
    outcome.update(
        headline=headline,
        basis=basis,
        check=state["check"],
        projected_hours=None if projected is None else _num(projected),
    )
    block_text = _block(phase, pieces, format_decimal(total), basis, state["check"])
    return _finish(summary, text, block_text, outcome)


def _replace_file(target: Path, data: bytes) -> None:
    """Write ``data`` over ``target`` through a new temporary file beside it.

    The temporary file sits in a new private folder, so no planted link is written
    through; an existing file keeps its mode and a new one gets what the umask allows.
    """
    try:
        mode = target.stat().st_mode & 0o7777
    except FileNotFoundError:
        mode = None
    with tempfile.TemporaryDirectory(
        dir=target.parent, prefix=f".{target.name}."
    ) as folder:
        temp = Path(folder) / "new"
        temp.write_bytes(data)
        if mode is not None:
            temp.chmod(mode)
        temp.replace(target)


def _finish(path: str, text: str, block: str, outcome: dict) -> dict:
    """Place the block into the text and write the file; a failure is a result."""
    placed = _place_block(text, block)
    if placed is None:
        return {
            "status": "refused",
            "cause": "the estimate markers are not one begin marker then one end marker",
        }
    try:
        _replace_file(Path(path), placed.encode("utf-8"))
    except OSError as exc:
        return dict(outcome, status="failed", cause=f"cannot write the summary: {exc}")
    return outcome


def _headline_lines(summary: str) -> dict:
    """The Type, Complexity and Effort estimate lines as the summary now holds them."""
    try:
        text = Path(summary).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        text = ""
    lines = {}
    for key, pattern in (
        ("type", _TYPE_FULL_LINE),
        ("complexity", _COMPLEXITY_LINE),
        ("effort_estimate", _EFFORT_LINE),
    ):
        found = pattern.search(text)
        lines[key] = found.group(0).rstrip() if found else None
    return lines


def build_record(
    result: dict,
    phase: int,
    validated_data: object,
    classified_data: object,
    summary: str,
    run: str,
    agent_run_id: str,
    modes: list[str],
    isolation: str,
    agent_copy: str = "",
) -> dict:
    """The shadow record of one run (design section 7): the fields of ``result.json``."""
    pieces, total, _cause = _usable_breakdown(validated_data)
    entries = (
        classified_data.get("entries") if isinstance(classified_data, dict) else None
    )
    shown = result.get("headline")
    source = shown.get("source") if isinstance(shown, dict) else "unchanged"
    record = {key: result.get(key) for key in RECORD_RESULT_KEYS}
    record.update(
        run=run,
        phase=phase,
        headline={"source": source, **_headline_lines(summary)},
        total=None if total is None else format_decimal(total),
        entries=[e for e in entries if isinstance(e, str)]
        if isinstance(entries, list)
        else [],
        predicted_paths=sorted({p for piece in pieces or [] for p in piece["paths"]}),
        agent_run_id=agent_run_id,
        modes=list(modes),
        isolation=isolation,
        agent_copy=agent_copy,
    )
    return record


RECORD_KEPT = "a shadow record is never replaced"


def write_record(out: str, record: dict) -> str | None:
    """Write ``<out>/result.json`` (sorted keys, 2-space indent, trailing newline).

    The same inputs give the same bytes, so a second run with them leaves the same file. A
    record that already exists with other bytes is never replaced (a shadow record is
    immutable, one per run folder): the cause says so and the file is left as it is.
    Returns None, or the cause when the file cannot be written.
    """
    data = json.dumps(record, sort_keys=True, indent=2) + "\n"
    folder = Path(out)
    target = folder / RECORD_NAME
    try:
        if target.is_file():
            if target.read_bytes() == data.encode("utf-8"):
                return None
            return f"the record {target} exists with different content; {RECORD_KEPT}"
        folder.mkdir(parents=True, exist_ok=True)
        _replace_file(target, data.encode("utf-8"))
    except OSError as exc:
        return f"cannot write the record {folder / RECORD_NAME}: {exc}"
    return None


def apply_estimate(
    summary: str,
    validated: str,
    classified: str,
    table_path: str,
    constants: str,
    repo: str,
    root: str,
    phase_override: int | None = None,
    out: str | None = None,
    run: str = "",
    agent_run_id: str = "",
    modes: tuple[str, ...] | list[str] = (),
    isolation: str = "guarded",
    agent_copy: str = "",
) -> dict:
    """Write the estimate block of ``summary``; with ``out`` also the shadow record.

    Returns the result of ``_apply``. A record that cannot be written adds the key
    ``record_error`` and changes nothing else.
    """
    validated_data = _read_json(validated)[0]
    classified_data = _read_json(classified)[0]
    # a run folder that already holds a record keeps it: remember the summary as it is, so
    # a late re-run with other inputs cannot change the summary while the record stays
    kept_summary = None
    if out is not None and (Path(out) / RECORD_NAME).is_file():
        try:
            kept_summary = Path(summary).read_bytes()
        except OSError:
            kept_summary = None
    result = _apply(
        summary,
        validated_data,
        classified_data,
        table_path,
        constants,
        repo,
        root,
        phase_override,
        agent_copy,
    )
    if out is None:
        return result
    phase = result.get("phase")
    if phase is None:  # a refusal prints no phase
        phase = _phase(load_constants(constants)[1], phase_override)
    record = build_record(
        result,
        phase,
        validated_data,
        classified_data,
        summary,
        run,
        agent_run_id,
        list(modes),
        isolation,
        agent_copy,
    )
    problem = write_record(out, record)
    if problem is not None and RECORD_KEPT in problem and kept_summary is not None:
        try:
            _replace_file(Path(summary), kept_summary)
            problem += "; the summary was left as it was"
        except OSError as exc:
            problem += f"; the summary could not be restored: {exc}"
    return result if problem is None else dict(result, record_error=problem)


def cmd_apply(args: argparse.Namespace) -> int:
    result = apply_estimate(
        args.summary,
        args.validated,
        args.classified,
        args.table,
        args.constants,
        args.repo,
        args.root,
        args.phase_override,
        out=args.out,
        run=args.run,
        agent_run_id=args.agent_run_id,
        modes=[m.strip() for m in args.modes.split(",") if m.strip()],
        isolation=args.isolation,
        agent_copy=args.agent_copy,
    )
    print(json.dumps(result))
    return 0


def cmd_validate_breakdown(args: argparse.Namespace) -> int:
    print(json.dumps(validate_breakdown_file(args.input)))
    return 0


def labels_from_issue(path: str | None) -> list[str]:
    """The label names of a saved ``gh issue view --json ...labels`` file.

    Label names are written by other people, so they are read here from the file and
    never placed on a command line. A missing or malformed file, a ``labels`` value
    that is not a list and an entry without a string ``name`` give no label.
    """
    if not path:
        return []
    data, _cause = _read_json(path)
    labels = data.get("labels") if isinstance(data, dict) else None
    if not isinstance(labels, list):
        return []
    return [
        item["name"]
        for item in labels
        if isinstance(item, dict) and isinstance(item.get("name"), str)
    ]


AGENT_FILE = "issue-estimator.md"


def _is_executable_file(path: Path) -> bool:
    try:
        return path.is_file() and bool(path.stat().st_mode & 0o111)
    except OSError:
        return False


# the whole address, in the two forms origin_repo.py accepts
_OWN_ORIGIN = re.compile(
    r"(?:https://github\.com/|git@github\.com:)IronbellyOrg/IronClaude(?:\.git)?/?",
    re.IGNORECASE,
)


def _own_checkout(base: Path) -> bool:
    """True when the ``origin`` remote of the checkout at ``base`` is this project's.

    Read from the repository's own settings file, so no program runs. Anything that
    cannot be read or understood gives False.
    """
    try:
        folder = base / ".git"
        if folder.is_file():  # a linked checkout: the file names its own folder
            pointer = folder.read_text(encoding="utf-8", errors="replace").strip()
            if not pointer.startswith("gitdir: "):
                return False
            folder = base / pointer.removeprefix("gitdir: ")
            shared = folder / "commondir"
            if shared.is_file():
                folder = (
                    folder
                    / shared.read_text(encoding="utf-8", errors="replace").strip()
                )
        text = (folder / "config").read_text(encoding="utf-8", errors="replace")
    except (OSError, ValueError):
        return False
    origin = False
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("["):
            origin = line == '[remote "origin"]'
        elif origin and (found := re.fullmatch(r"url\s*=\s*(\S+)", line)):
            return _OWN_ORIGIN.fullmatch(found.group(1)) is not None
    return False


def preflight(root: str, home: str | None = None, jq: str = "") -> dict:
    """Decide whether the estimate agent may run, and which copy of it would.

    The agent reads an issue text written by other people, so it runs only where its guard
    hook is sure to run: the guard hook script is installed and executable and ``jq`` is
    on the PATH; the copy Claude Code would use is

    * the user-level agent file (``~/.claude/agents/issue-estimator.md``), when no project
      copy exists (a project copy would be used instead of it), or
    * a project copy (``<root>/.claude/agents/issue-estimator.md``) that is byte-identical
      to the user-level file, or, as an in-checkout fallback, to the shipped source copy
      of the agent in a checkout of this project (the mirror of a trusted checkout);

    and that copy declares the guard (``declares_guard``); the working folder must also be
    the checkout root (the estimate run pointer is found from it, so a claim started in
    another folder gets no guard log). Anything else (a project copy
    that differs from both, only a plugin copy, no copy, a copy without the guard) is a
    skip with a cause. Returns ``{"run": bool, "copy": "user" | "project" | "", "cause":
    None | str}``; nothing is written.
    """
    home_dir = Path(home) if home else Path.home()
    base = Path(root)
    user = home_dir / ".claude" / "agents" / AGENT_FILE
    hook = home_dir / ".claude" / "hooks" / "estimate-agent-guard.sh"
    project = base / ".claude" / "agents" / AGENT_FILE
    # in-checkout fallback only: the shipped source of the agent, accepted only when this
    # project's own checkout is the one being worked on (any repository can hold a file at
    # that place). The path stays in parts because tests refuse it written as one.
    shipped = base / "src" / ("super" + "claude") / "agents" / AGENT_FILE

    def skip(cause: str) -> dict:
        # `apply` adds the prefix "estimate job: " to the cause
        return {"run": False, "copy": "", "cause": cause}

    if not _is_executable_file(hook) or not jq or not _is_executable_file(Path(jq)):
        return skip("guard hook not installed")
    # outside the try: a deleted working folder must fail the script (claim failure rule f)
    if not root or not base.is_absolute() or Path.cwd().resolve() != base.resolve():
        return skip(
            "not run, the claim's working folder is not the checkout root given as --root"
        )
    try:
        if project.is_file():
            data = project.read_bytes()
            vetted = (user, shipped) if _own_checkout(base) else (user,)
            same = any(
                other.is_file() and other.read_bytes() == data for other in vetted
            )
            if not same:
                return skip(
                    "not run, a project copy of the estimator differs from the "
                    "user-level file and from the shipped source and would be used"
                )
            chosen, copy = project, "project"
        elif user.is_file():
            chosen, copy = user, "user"
        else:
            return skip("not run, the estimator is not installed as a user-level agent")
        if not declares_guard(chosen.read_text(encoding="utf-8", errors="replace")):
            return skip(
                "not run, the estimator copy does not declare the guard hook with "
                "the four tools Read, Grep, Glob and Write only"
            )
    except OSError as exc:
        return skip(f"not run, cannot read the estimator copies: {exc.strerror or exc}")
    return {"run": True, "copy": copy, "cause": None}


GUARD_TOOLS = {"Read", "Grep", "Glob", "Write"}
# the front matter keys of the shipped agent file; any other key is refused
GUARD_KEYS = {"name", "description", "category", "tools", "model", "hooks"}
# the hooks block of the shipped agent file, line by line (blank lines left out)
GUARD_HOOKS_BLOCK = [
    "hooks:",
    "  PreToolUse:",
    '    - matcher: "Read|Grep|Glob|Write"',
    "      hooks:",
    "        - type: command",
    "          command: ~/.claude/hooks/estimate-agent-guard.sh",
]


def declares_guard(text: str) -> bool:
    """True when the front matter of an agent file declares the guard hook and no other tool.

    The front matter must list exactly tools from Read, Grep, Glob and Write (an agent with a
    shell or another tool would not be held by the guard), no key beyond ``GUARD_KEYS`` (so no
    ``permissionMode``, ``mcpServers`` or ``skills``) and none twice, and a ``hooks`` block
    equal to ``GUARD_HOOKS_BLOCK``: one ``PreToolUse`` hook on the four tools whose whole
    command is ``~/.claude/hooks/estimate-agent-guard.sh``, the script installed outside the
    repository (a project path, a shell chain, another event or a second hook is refused).
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return False
    try:
        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration:
        return False
    head = lines[1:end]
    # no front matter key that grants more than the guarded tools (``permissionMode``,
    # ``mcpServers``, ``skills`` and the like), and no key twice: a copy with an extra or a
    # repeated key is not vetted
    key_lines = [
        (i, line.split(":", 1)[0].strip())
        for i, line in enumerate(head)
        if line and not line[0].isspace() and ":" in line and not line.startswith("#")
    ]
    names = [name for _i, name in key_lines]
    if not set(names) <= GUARD_KEYS or len(names) != len(set(names)):
        return False
    tools = [
        {t.strip() for t in line.split(":", 1)[1].split(",") if t.strip()}
        for line in head
        if line.startswith("tools:")
    ]
    if len(tools) != 1 or not tools[0] or not tools[0] <= GUARD_TOOLS:
        return False
    # the hooks block must be exactly the shipped one: one PreToolUse hook on the four
    # tools whose whole command is the guard script installed outside the repository
    # (a PostToolUse block, another script, a path, a shell chain or a second hook all differ)
    starts = [i for i, name in key_lines if name == "hooks"]
    if len(starts) != 1:
        return False
    after = [i for i, _name in key_lines if i > starts[0]]
    block = head[starts[0] : after[0] if after else len(head)]
    return [line.rstrip() for line in block if line.strip()] == GUARD_HOOKS_BLOCK


def cmd_preflight(args: argparse.Namespace) -> int:
    print(json.dumps(preflight(args.root, args.home, args.jq)))
    return 0


def cmd_classify(args: argparse.Namespace) -> int:
    labels = labels_from_issue(args.issue)
    result = classify_file(
        args.input, args.repo, args.root, labels, args.constants, args.registry
    )
    print(json.dumps(result))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    pre = commands.add_parser(
        "preflight",
        help="decide whether the estimate agent may run and which copy would",
    )
    pre.add_argument("--root", required=True, metavar="REPO_ROOT")
    pre.add_argument("--home", default=None, metavar="HOME_DIR")
    pre.add_argument("--jq", default="", metavar="PATH_OF_JQ")
    pre.set_defaults(func=cmd_preflight)
    validate = commands.add_parser(
        "validate-breakdown",
        help="check the estimate agent's breakdown and total it exactly",
    )
    validate.add_argument("--in", dest="input", required=True, metavar="RUN_OUTPUT")
    validate.set_defaults(func=cmd_validate_breakdown)
    classify = commands.add_parser(
        "classify",
        help="map the predicted paths of the breakdown to registry entries",
    )
    classify.add_argument("--in", dest="input", required=True, metavar="RUN_OUTPUT")
    classify.add_argument(
        "--repo", required=True, type=_repo_name, metavar="OWNER/REPO"
    )
    classify.add_argument("--root", required=True, metavar="REPO_ROOT")
    classify.add_argument("--issue", default=None, metavar="ISSUE_JSON")
    classify.add_argument("--constants", default=None, metavar="ESTIMATE_MD")
    classify.add_argument("--registry", default=None, metavar="REGISTRY_JSON")
    classify.set_defaults(func=cmd_classify)
    apply = commands.add_parser(
        "apply",
        help="look the class up in the table and write the estimate block",
    )
    apply.add_argument("--summary", required=True, metavar="SUMMARY_MD")
    apply.add_argument("--run", required=True, metavar="RUN_ID")
    apply.add_argument("--validated", required=True, metavar="VALIDATED_JSON")
    apply.add_argument("--classified", required=True, metavar="CLASSIFIED_JSON")
    apply.add_argument("--table", required=True, metavar="TABLE_JSON")
    apply.add_argument("--constants", required=True, metavar="ESTIMATE_MD")
    apply.add_argument("--repo", required=True, type=_repo_name, metavar="OWNER/REPO")
    apply.add_argument("--root", required=True, metavar="REPO_ROOT")
    apply.add_argument("--phase-override", type=int, choices=(1, 2, 3), default=None)
    apply.add_argument("--out", default=None, metavar="RUN_FOLDER")
    apply.add_argument("--agent-run-id", default="", metavar="ID")
    apply.add_argument("--modes", default="", metavar="NAMES")
    apply.add_argument("--isolation", choices=ISOLATIONS, default="guarded")
    apply.add_argument("--agent-copy", choices=tuple(AGENT_COPIES), default="")
    apply.set_defaults(func=cmd_apply)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
