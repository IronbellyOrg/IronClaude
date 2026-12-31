"""Findings block (findings-v1), fix map (fixmap-v1), anchors, fingerprints and clusters.

Everything here is deterministic and uses the standard library only.

GRADING_STATEMENT (below) is the one written statement of the core grading rule and of where each rule
difference between findings-v1 and findings-v2 applies.
"""

from __future__ import annotations

import difflib
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, Callable, Collection, Iterable, Sequence

SEVERITIES = ("CRITICAL", "MAJOR", "MINOR")
ROLES = ("plan", "spec", "source", "test", "diff", "artifact")
CATEGORIES = (
    "contradiction",
    "unpassable-check",
    "data-loss",
    "safety",
    "missing-requirement",
    "other",
)
GRADING_STATEMENT = """\
Grading statement for the shared finding model (owner card D1-a: findings-v1 and review-ledger/1 are the
core, findings-v2 is reflect's extension).

Core rule: consequence grading (PR 582; `review fixcheck` applies it). A finding is blocking by its
consequence, not by its label, so a MAJOR finding may be non-blocking.

Rule 1 (anchor). Applies to the core and to findings-v2: a finding needs an anchor or citations, and a
missing anchor is accepted only when every citation passes check_citation_shape; "validates" means the
shape check at parse time, while the file-level check stays advisory.
Rule 2 (prior lines). Core only: findings-v1 accepts prior lines, because the 4-review cap depends on round
memory; findings-v2 refuses them because it serves one-pass callers such as reflect.
Rule 3 (empty block). Core: a bare empty block means "no findings". Findings-v2 only: an empty block is
complete only when coverage rows were assigned and every one is observed. Departure from RP-4 section C3
rule 3: no coverage-proof parameter is added to the core, because no core caller asks for proof and the
callers that do (cluster_cmd.py, verify_cmd.py) already parse with findings_v2.parse_block.
Rule 4 (MAJOR grading). Core: a MAJOR finding may be non-blocking. Findings-v2 only, and only when
reflect_category is set: severity and blocking must agree (MAJOR or CRITICAL blocks, MINOR does not); that
stricter rule stays confined to reflect's extension.
"""
PRIOR_STATUSES = ("resolved", "open", "regressed")
ACTIONS = ("applied", "rejected")

ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,15}\Z")
_FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})\s*([^`\s]*)\s*$")
_HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")
_REF_TOKEN = re.compile(r"\b(?:[A-Z]{1,4}-[0-9]+(?:\.[0-9]+)*|P[0-9])\b")
_SECTION_REF = re.compile(r"^\d+(?:\.\d+)*$")
FINDINGS_HEADING = re.compile(r"^#{1,6}\s+Findings block\s*$", re.M | re.I)
_HEAD_FIXMAP = re.compile(r"^#{1,6}\s+Fix map\s*$", re.M | re.I)


# ---------------------------------------------------------------- blocks


def blocks_after(
    text: str, heading: re.Pattern[str], info: str
) -> tuple[bool, list[tuple[int, list[tuple[int, str]], bool]]]:
    """(heading found, [(fence start line, [(line number, line text), ...], closed), ...]) for fences with this info string.

    closed is False when the scan reached the end of the text without the closing fence: a truncated block.
    """
    m = heading.search(text)
    if not m:
        return False, []
    start_line = len(text[: m.start()].splitlines())
    lines = text.splitlines()
    out: list[tuple[int, list[tuple[int, str]], bool]] = []
    i = start_line + 1
    while i < len(lines):
        fm = _FENCE.match(lines[i])
        if not fm:
            i += 1
            continue
        marker, label = fm.group(1), fm.group(2)
        body: list[tuple[int, str]] = []
        j = i + 1
        closed = False
        while j < len(lines):
            close = _FENCE.match(lines[j])
            if (
                close
                and close.group(1)[0] == marker[0]
                and len(close.group(1)) >= len(marker)
                and not close.group(2)
            ):
                closed = True
                break
            body.append((j + 1, lines[j]))
            j += 1
        if label == info:
            out.append((i + 1, body, closed))
        i = j + 1
    return True, out


def _check_flat(value: Any, name: str, lo: int | None, hi: int) -> str | None:
    if not isinstance(value, str):
        return f"{name} must be a string"
    n = len(flat(value))
    if lo is not None and n < lo:
        return f"{name} must have at least {lo} characters after whitespace flattening"
    if n > hi:
        return f"{name} must have at most {hi} characters"
    return None


def one_of(value: Any, allowed: Collection[str]) -> bool:
    return isinstance(value, str) and value in allowed


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def check_citation_shape(c: Any) -> str | None:
    """An error message for one citation's shape, or None. Reads no file."""
    if not isinstance(c, dict):
        return "a citation must be an object"
    if not one_of(c.get("role"), ROLES):
        return "citation role must be plan, spec, source, test, diff or artifact"
    path = c.get("path")
    if not isinstance(path, str) or not path:
        return "citation path must be a non-empty string"
    win = PureWindowsPath(path)
    if (
        PurePosixPath(path).is_absolute()
        or win.is_absolute()
        or win.drive
        or path.startswith(("\\", "/"))
        or ".." in path.replace("\\", "/").split("/")
    ):
        return "citation path must be repo-relative"
    start, end = c.get("line_start"), c.get("line_end")
    if not _is_int(start) or not _is_int(end) or start < 1 or end < start:
        return "citation line_start and line_end must be integers with 1 <= line_start <= line_end"
    if c.get("quote") is not None:
        return _check_flat(c["quote"], "citation quote", 12, 200)
    return None


def _citation_list_error(citations: Any) -> str | None:
    """The message when citations is not a list of 1 to 8 entries, else None."""
    if not isinstance(citations, list) or not 1 <= len(citations) <= 8:
        return "citations must be a list of 1 to 8 citations"
    return None


def check_anchor_or_citations(obj: dict) -> str | None:
    """Grading rule 1: a finding needs an anchor or citations; a missing anchor is allowed only with valid citations."""
    citations = obj.get("citations")
    if citations is None:
        if obj.get("anchor") is None:
            return "a finding needs an anchor or citations"
        return _check_flat(obj["anchor"], "anchor", 12, 200)
    err = _citation_list_error(citations)
    if err:
        return err
    err = next((e for e in map(check_citation_shape, citations) if e), None)
    if not err and obj.get("anchor") is not None:
        err = _check_flat(obj["anchor"], "anchor", 12, 200)
    return err


def check_citation_file(
    citation: dict, snapshot: set[str], root: Path, cache: dict
) -> tuple[str | None, str | None]:
    """(flag, reason) for one well-formed citation; (None, None) when it checks out. Advisory, never raises.

    missing-file (not-in-snapshot, outside-root, not-readable), out-of-range, quote-not-found.
    """
    path = citation["path"]
    if path not in snapshot:
        return "missing-file", "not-in-snapshot"
    if path not in cache:
        try:
            target = (root / path).resolve()
            if root != target and root not in target.parents:
                cache[path] = ("outside-root", None)
            else:
                cache[path] = (
                    "ok",
                    target.read_text(encoding="utf-8", errors="replace").splitlines(),
                )
        except OSError:
            cache[path] = ("unreadable", None)
    state, lines = cache[path]
    if state == "outside-root":
        return "missing-file", "outside-root"
    if state == "unreadable":
        return "missing-file", "not-readable"
    if citation["line_end"] > len(lines):
        return "out-of-range", f"file has {len(lines)} lines"
    quote = citation.get("quote")
    if quote and flat(quote) not in flat(
        " ".join(lines[citation["line_start"] - 1 : citation["line_end"]])
    ):
        return "quote-not-found", "quote is not in the cited lines"
    return None, None


class CitationCheckError(ValueError):
    """Raised by check_finding_citations(hard_fail=True) once every row is computed.

    failures holds (number, citation, flag, reason) rows in citation order: every flagged citation,
    every malformed member (flag malformed-citation) and, as number 0 with citation None, an invalid
    citation list. The message is built from number, flag and reason only.
    """

    def __init__(self, failures: list[tuple[int, Any, str, str | None]]) -> None:
        self.failures = list(failures)
        lines = [f"{len(self.failures)} citation(s) failed the strict check"]
        for number, _citation, flag, reason in self.failures:
            who = "citation list" if number == 0 else f"citation {number}"
            lines.append(f"{who}: {flag} ({reason})")
        super().__init__("\n".join(lines))


def check_finding_citations(
    finding: dict,
    snapshot: set[str],
    root: Path,
    cache: dict,
    *,
    hard_fail: bool = False,
) -> list[tuple[int, dict, str | None, str | None]]:
    """One (number from 1, citation, flag, reason) row per well-formed citation of the finding.

    A malformed citation is skipped but still counted: the block checker reports it.

    With hard_fail=True the check is strict: absent or None citations return []; any other problem raises
    one CitationCheckError after every row is computed and cache is filled as a default call fills it.
    The problems are every non-None flag, a malformed member and an invalid list (not a list, or fewer
    than 1 or more than 8 entries; number 0, nothing read). Without hard_fail nothing here changes.

    cache is keyed by path only: a strict retry after a fix needs a new dict. root must be an absolute
    resolved path (a relative root flags every citation missing-file, outside-root). An empty snapshot
    flags every citation.
    """
    if not hard_fail:
        rows = []
        for i, c in enumerate(finding.get("citations") or [], 1):
            if check_citation_shape(c) is not None:
                continue
            flag, reason = check_citation_file(c, snapshot, root, cache)
            rows.append((i, c, flag, reason))
        return rows
    citations = finding.get("citations")
    if citations is None:
        return []
    list_error = _citation_list_error(citations)
    if list_error:
        raise CitationCheckError([(0, None, "malformed-citation", list_error)])
    rows = []
    failures: list[tuple[int, Any, str, str | None]] = []
    for i, c in enumerate(citations, 1):
        shape_error = check_citation_shape(c)
        if shape_error is not None:
            failures.append((i, c, "malformed-citation", shape_error))
            continue
        flag, reason = check_citation_file(c, snapshot, root, cache)
        rows.append((i, c, flag, reason))
        if flag is not None:
            failures.append((i, c, flag, reason))
    if failures:
        raise CitationCheckError(failures)
    return rows


def check_identity(obj: dict, seen: set[str]) -> str | None:
    """The id, duplicate, severity, blocking and category rules of one finding line."""
    fid = obj.get("id")
    if not isinstance(fid, str) or not ID.match(fid):
        return "id must match ^[A-Za-z0-9][A-Za-z0-9._-]{0,15}$"
    if fid in seen:
        return f"duplicate id '{fid}'"
    if obj.get("severity") not in SEVERITIES:
        return "severity must be CRITICAL, MAJOR or MINOR"
    if not isinstance(obj.get("blocking"), bool):
        return "blocking must be a boolean"
    if obj["blocking"] and obj["severity"] == "MINOR":
        return "a MINOR finding cannot be blocking"
    if obj.get("category") not in CATEGORIES:
        return "category is not one of the allowed values"
    return None


def check_evidence(obj: dict) -> str | None:
    """The anchor or citations rule, then anchor2."""
    err = check_anchor_or_citations(obj)
    if err:
        return err
    if obj.get("anchor2") is not None:
        return _check_flat(obj["anchor2"], "anchor2", 12, 200)
    return None


def check_refs(obj: dict) -> str | None:
    refs = obj.get("refs", [])
    if (
        not isinstance(refs, list)
        or len(refs) > 8
        or not all(isinstance(r, str) for r in refs)
    ):
        return "refs must be a list of at most 8 strings"
    return None


def check_claim(obj: dict) -> str | None:
    return _check_flat(obj.get("claim"), "claim", None, 300)


def lens_error(value: Any, allowed: tuple[str, ...]) -> str | None:
    """None for an absent (null) lens or an allowed one."""
    if value is None or one_of(value, allowed):
        return None
    return "lens must be " + ", ".join(allowed[:-1]) + " or " + allowed[-1]


def check_coverage_rows(obj: dict) -> str | None:
    rows = obj.get("coverage_rows")
    if rows is not None and not (
        isinstance(rows, list) and all(isinstance(r, str) for r in rows)
    ):
        return "coverage_rows must be a list of strings"
    return None


@dataclass(frozen=True)
class Extension:
    """The fields and lens values only one extension block may carry."""

    fields: tuple[str, ...]
    lenses: tuple[str, ...]


CORE_LENSES = ("spec", "decide")
_FIELDS = ("deviation_class", "reflect_category")
EXTENSIONS = {"findings-v2": Extension(_FIELDS, ("reflect-pre", "reflect-post"))}


def _extension_error(obj: dict) -> str | None:
    for info, ext in EXTENSIONS.items():
        for name in ext.fields:
            if obj.get(name) is not None:
                return f"{name} is only allowed in a {info} block"
        if one_of(obj.get("lens"), ext.lenses):
            return f"lens '{obj['lens']}' is only allowed in a {info} block"
    return None


def _check_finding(obj: dict, seen: set[str]) -> str | None:
    return (
        check_identity(obj, seen)
        or check_evidence(obj)
        or check_refs(obj)
        or check_claim(obj)
        or _extension_error(obj)
        or lens_error(obj.get("lens"), CORE_LENSES)
        or check_coverage_rows(obj)
    )


@dataclass(frozen=True)
class BlockFormat:
    """One findings fence: its label, its line check and how parse_findings treats it."""

    info: str
    check: Callable[[dict, set[str]], str | None]  # the first error of one line
    accepts_priors: bool
    noun: str  # "report" or "text" in the unclosed message


CORE_FORMAT = BlockFormat("findings-v1", _check_finding, True, "report")


def parse_block(report_text: str) -> dict:
    """Parse the findings-v1 block of a review report (contract C4.1)."""
    res = parse_findings(report_text, CORE_FORMAT)
    return {key: res[key] for key in ("ok", "findings", "priors", "errors")}


def parse_findings(text: str, fmt: BlockFormat) -> dict:
    """{ok, findings, priors, errors, line (the block's fence line, else 0), closed} of the fmt block."""
    found, blocks = blocks_after(text, FINDINGS_HEADING, fmt.info)
    res: dict[str, Any] = {"ok": True, "findings": [], "priors": [], "errors": []}
    res.update(line=0, closed=True)
    if not found:
        res["ok"] = False
        res["errors"].append(
            {"line": 0, "msg": "heading '## Findings block' is missing"}
        )
        return res
    if not blocks:
        res["ok"] = False
        res["errors"].append(
            {
                "line": 0,
                "msg": f"no fenced block with info string {fmt.info} after the heading",
            }
        )
        return res
    if len(blocks) > 1:
        res["ok"] = False
        res["errors"].append(
            {
                "line": blocks[-1][0],
                "msg": f"more than one {fmt.info} block; the last one is used",
            }
        )
    res["line"], res["closed"] = blocks[-1][0], blocks[-1][2]
    if not blocks[-1][2]:
        res["ok"] = False
        res["errors"].append(
            {
                "line": blocks[-1][0],
                "msg": f"the {fmt.info} block is not closed: the {fmt.noun} ends inside it (truncated)",
            }
        )
    seen: set[str] = set()
    for lineno, raw in blocks[-1][1]:
        if not raw.strip():
            continue
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError as exc:
            res["ok"] = False
            res["errors"].append({"line": lineno, "msg": f"not valid JSON: {exc.msg}"})
            continue
        if not isinstance(obj, dict):
            res["ok"] = False
            res["errors"].append(
                {"line": lineno, "msg": "a line must be a JSON object"}
            )
            continue
        if "prior" in obj:
            if not fmt.accepts_priors:
                res["ok"] = False
                res["errors"].append(
                    {"line": lineno, "msg": f"{fmt.info} does not accept prior lines"}
                )
                continue
            pid, status = obj.get("prior"), obj.get("status")
            if not isinstance(pid, str) or not pid or status not in PRIOR_STATUSES:
                res["ok"] = False
                res["errors"].append(
                    {
                        "line": lineno,
                        "msg": "prior line needs a prior id and status resolved, open or regressed",
                    }
                )
                continue
            res["priors"].append({"prior": pid, "status": status})
            continue
        err = fmt.check(obj, seen)
        if err:
            res["ok"] = False
            res["errors"].append({"line": lineno, "msg": err})
            continue
        seen.add(obj["id"])
        obj.setdefault("refs", [])
        res["findings"].append(obj)
    return res


_TABLE_APPLIED = re.compile(
    r"^\s*\|\s*\**\s*([A-Za-z0-9][A-Za-z0-9._-]*)\s*\**\s*\|\s*\**\s*applied\b",
    re.I | re.M,
)


def parse_fixmap(text: str) -> dict:
    """Parse the fixmap-v1 block of a reviser output (C4.2), with a table fallback."""
    found, blocks = blocks_after(text, _HEAD_FIXMAP, "fixmap-v1")
    res: dict[str, Any] = {"ok": True, "items": [], "errors": []}
    if not found or not blocks:
        res["ok"] = False
        res["errors"].append(
            {
                "line": 0,
                "msg": "fix map block is missing"
                if found
                else "heading '## Fix map' is missing",
            }
        )
        res["items"] = [
            {"id": m.group(1), "action": "applied", "reason": ""}
            for m in _TABLE_APPLIED.finditer(text)
        ]
        return res
    if len(blocks) > 1:
        res["ok"] = False
        res["errors"].append(
            {
                "line": blocks[-1][0],
                "msg": "more than one fixmap-v1 block; the last one is used",
            }
        )
    if not blocks[-1][2]:
        res["ok"] = False
        res["errors"].append(
            {
                "line": blocks[-1][0],
                "msg": "the fixmap-v1 block is not closed: the output ends inside it (truncated)",
            }
        )
    for lineno, raw in blocks[-1][1]:
        if not raw.strip():
            continue
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError as exc:
            res["ok"] = False
            res["errors"].append({"line": lineno, "msg": f"not valid JSON: {exc.msg}"})
            continue
        if (
            not isinstance(obj, dict)
            or not isinstance(obj.get("id"), str)
            or obj.get("action") not in ACTIONS
            or not isinstance(obj.get("reason", ""), str)
        ):
            res["ok"] = False
            res["errors"].append(
                {
                    "line": lineno,
                    "msg": "fix map line needs id, action applied or rejected, and a reason",
                }
            )
            continue
        res["items"].append(
            {"id": obj["id"], "action": obj["action"], "reason": obj.get("reason", "")}
        )
    return res


# ---------------------------------------------------------------- anchors


def flat(s: str) -> str:
    return " ".join(s.split())


def locate(text: str, quote: str) -> list[tuple[int, int]]:
    """Every occurrence of the whitespace-flattened quote as a half-open 0-based line range."""
    q = flat(quote)
    if not q:
        return []
    chars: list[str] = []
    line_of: list[int] = []
    prev_space = True
    for line, row in enumerate(text.splitlines(keepends=True)):
        for ch in row:
            if ch.isspace():
                if not prev_space:
                    chars.append(" ")
                    line_of.append(line)
                    prev_space = True
            else:
                chars.append(ch)
                line_of.append(line)
                prev_space = False
    norm = "".join(chars)
    out: list[tuple[int, int]] = []
    pos = norm.find(q)
    while pos != -1:
        end = pos + len(q) - 1
        out.append((line_of[pos], line_of[end] + 1))
        pos = norm.find(q, pos + 1)
    return out


def section_of(text: str, line: int) -> str:
    """The section number (or slug) of the nearest heading at or above the 0-based line."""
    lines = text.splitlines()
    for i in range(min(line, len(lines) - 1), -1, -1):
        m = _HEADING.match(lines[i])
        if m:
            title = m.group(1)
            num = re.match(r"^(\d+(?:\.\d+)*)", title)
            if num:
                return num.group(1)
            return re.sub(r"[^a-z0-9]+", "-", title.lower())
    return "top"


def refs_norm(finding: dict) -> list[str]:
    """Uppercase, unique, sorted requirement ids and section numbers named by a finding."""
    pieces = [
        finding.get("anchor") or "",
        finding.get("anchor2") or "",
        finding.get("claim") or "",
    ]
    refs = [r for r in (finding.get("refs") or []) if isinstance(r, str)]
    pieces.extend(refs)
    found: set[str] = set()
    for piece in pieces:
        for m in _REF_TOKEN.finditer(piece):
            found.add(m.group(0).upper())
    for r in refs:
        if _SECTION_REF.match(r.strip()):
            found.add(r.strip())
    return sorted(t for t in found if not t.startswith("SHA-"))


def fingerprint(section: str, refs: Iterable[str]) -> str:
    return hashlib.sha256(
        ("v1|" + section + "|" + ",".join(refs)).encode("utf-8")
    ).hexdigest()[:16]


def annotate(finding: dict, text: str) -> dict:
    """Return a copy of a finding with span, span2, section, refs_norm, fp and anchor flags for a document version."""
    out = dict(finding)
    # Set only by the multi-file binder: a reviewer-written key must not switch on path matching.
    for key in ("path", "path2", "quote"):
        out.pop(key, None)
    anchor = finding.get("anchor")
    spans = locate(text, anchor) if anchor is not None else []
    out["anchor_status"] = (
        "no-anchor" if anchor is None else ("found" if spans else "missing")
    )
    out["anchor_ambiguous"] = len(spans) > 1
    out["span"] = spans[0] if spans else None
    out["span2"] = None
    if finding.get("anchor2"):
        spans2 = locate(text, finding["anchor2"])
        out["span2"] = spans2[0] if spans2 else None
    out["refs_norm"] = refs_norm(finding)
    out["section"] = section_of(text, out["span"][0]) if out["span"] else "none"
    out["fp"] = fingerprint(out["section"], out["refs_norm"])
    return out


def _spans(x: dict) -> list[tuple[int, int]]:
    return [tuple(s) for s in (x.get("span"), x.get("span2")) if s]  # type: ignore[misc]


def same_defect(a: dict, b: dict) -> bool:
    """Two findings (or a finding and a ledger row view) describe the same defect on one document version."""
    if "path" in a or "path" in b:
        # Several files (review-ledger/2): only the file and the first lines decide.
        s1, s2 = a.get("span"), b.get("span")
        return bool(
            a.get("path")
            and a.get("path") == b.get("path")
            and s1
            and s2
            and s1[0] <= s2[1] + 3
            and s2[0] <= s1[1] + 3
        )
    # A shared fingerprint means the same section and the same requirement refs; with no refs it
    # only means the same section, which is not evidence of one defect, so fall through to spans.
    if a.get("fp") and a.get("fp") == b.get("fp") and a.get("refs_norm"):
        return True
    ra, rb = set(a.get("refs_norm") or []), set(b.get("refs_norm") or [])
    if ra & rb or (not ra and not rb):
        for s1 in _spans(a):
            for s2 in _spans(b):
                if s1[0] <= s2[1] + 3 and s2[0] <= s1[1] + 3:
                    return True
    return False


def cluster(findings: Sequence[dict]) -> list[list[dict]]:
    """Union-find over annotated findings in input order; cluster order is the order of the first member."""
    n = len(findings)
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(n):
        for j in range(i + 1, n):
            if same_defect(findings[i], findings[j]):
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[max(ri, rj)] = min(ri, rj)
    groups: dict[int, list[dict]] = {}
    order: list[int] = []
    for i in range(n):
        r = find(i)
        if r not in groups:
            groups[r] = []
            order.append(r)
        groups[r].append(findings[i])
    return [groups[r] for r in order]


# ---------------------------------------------------------------- span mapping


def opcodes(old_text: str, new_text: str) -> list[tuple[str, int, int, int, int]]:
    return difflib.SequenceMatcher(
        None, old_text.splitlines(), new_text.splitlines(), autojunk=False
    ).get_opcodes()


def _map_line(line: int, ops: Sequence[tuple[str, int, int, int, int]]) -> int:
    for tag, i1, i2, j1, j2 in ops:
        if i1 <= line < i2:
            return j1 + (line - i1) if tag == "equal" else j1
    # past the end of the old text (or an empty old text): follow the last opcode
    if ops:
        _tag, _i1, i2, _j1, j2 = ops[-1]
        return j2 + (line - i2)
    return line


def map_span(
    span: Sequence[int] | None, ops: Sequence[tuple[str, int, int, int, int]]
) -> tuple[int, int] | None:
    """Map a half-open old line range into the new version (a replaced or deleted line maps to the start of its new range)."""
    if span is None:
        return None
    s, e = span
    ns = _map_line(s, ops)
    ne = _map_line(max(e - 1, s), ops) + 1
    return (ns, max(ne, ns + 1))


def hunks_touch(
    span: Sequence[int] | None, ops: Sequence[tuple[str, int, int, int, int]]
) -> bool:
    """True when a non-equal hunk overlaps the old span (a zero-width hunk at p touches spans with start <= p <= end)."""
    if span is None:
        return False
    s, e = span
    for tag, i1, i2, _j1, _j2 in ops:
        if tag == "equal":
            continue
        if i1 == i2:
            if s <= i1 <= e:
                return True
        elif i1 < e and s < i2:
            return True
    return False
