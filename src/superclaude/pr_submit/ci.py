"""CI-check classifier for the ``sc:pr-submit`` monitor (spec PR-SUBMIT-CI).

Pure: consumes an already-fetched checks payload and (optionally) failed-job
logs. Does not import or name any version-control command tokens (NFR-6).
With ``expect_checks`` true (set by ``expect_checks_after_push`` for a wait
that must see at least one check), an empty, missing or unreadable check list
stays ``polling`` instead of ``clean`` (issue #305, INV-034).
"""

from __future__ import annotations

import re

from .classifier import STATE_CLEAN, STATE_FINDINGS, STATE_POLLING
from .models import Finding, MonitorState

_MAX_FINDINGS = 10
# Job logs prefix each line (`job<TAB>step<TAB>`); do not require start-of-line.
_RUFF_TAIL = r":(?P<line>\d+):\d+:\s+\S+"
_PYTEST_TAIL = r":(?P<line>\d+):\s"
_RUFF_LINE = re.compile(r"(?P<path>(?:src|tests)/\S+\.py)" + _RUFF_TAIL)
_PYTEST_LINE = re.compile(r"(?P<path>(?:src|tests)/\S+\.py)" + _PYTEST_TAIL)
# Any other relative ``.py`` path, read only from lines the two above do not match.
_PATH_CHAR = r"[\w.\-+@/]"
_ANY_PATH = rf"(?<!{_PATH_CHAR})(?P<path>{_PATH_CHAR}*[\w\-+@]\.py)"
_RUFF_ANY = re.compile(_ANY_PATH + _RUFF_TAIL)
_PYTEST_ANY = re.compile(_ANY_PATH + _PYTEST_TAIL)
_PATH_RUN = re.compile(rf"{_PATH_CHAR}+")
# Never a place for auto-fix: dependencies, parent steps and agent or CI config.
_REFUSED_PARTS = frozenset({"..", ".venv", "site-packages", ".claude", ".github"})
_RUN_ID = re.compile(r"/actions/runs/(\d+)")
_HUMAN_NAME = "boundary"


def classify_checks(
    payload: dict, *, wait_sha: str | None = None, expect_checks: bool = False
) -> str:
    """Return ``polling`` / ``clean`` / ``findings``. Pure. No DetectionContract.

    If ``wait_sha`` is set and ``payload['head_sha']`` differs or is missing,
    return ``polling`` (the PR head cannot be shown to match this wait).

    A nonempty list is ``clean`` only when every entry is an object whose
    bucket is ``pass`` or ``skipping``; anything else that is not already a
    finding stays ``polling``.

    If ``expect_checks`` is true, a non-dict payload and an empty or missing
    check list return ``polling`` (never an early ``clean``). A nonempty list
    classifies the same either way.
    """
    if not isinstance(payload, dict):
        return STATE_POLLING if expect_checks or wait_sha else STATE_CLEAN
    if wait_sha and payload.get("head_sha") != wait_sha:
        return STATE_POLLING
    checks = payload.get("checks")
    if payload.get("state") == STATE_POLLING and not checks:
        return STATE_POLLING
    if not isinstance(checks, list) or not checks:
        return STATE_POLLING if expect_checks else STATE_CLEAN
    buckets = {str(c.get("bucket", "")).lower() for c in checks if isinstance(c, dict)}
    states = {str(c.get("state", "")).lower() for c in checks if isinstance(c, dict)}
    if "pending" in buckets:
        return STATE_POLLING
    if "fail" in buckets or "cancel" in buckets:
        return STATE_FINDINGS
    if any(s == "action_required" for s in states):
        return STATE_FINDINGS
    if all(
        isinstance(c, dict) and str(c.get("bucket", "")).lower() in {"pass", "skipping"}
        for c in checks
    ):
        return STATE_CLEAN
    return STATE_POLLING


def _evidence_is_zero(value: object) -> bool:
    """True only for an int (not bool) equal to 0; anything else fails closed."""
    return isinstance(value, int) and not isinstance(value, bool) and value == 0


def expect_checks_after_push(
    *,
    checks_seen_this_run: bool,
    pre_push_evidence: int | None,
    base_evidence: int | None,
) -> bool:
    """True when the push's CI wait must see at least one check before clean.
    Evidence values are check counts from the commit-scoped evidence read;
    -1 (failed or unparsable read) and None count as "had checks" (fail closed)."""
    return (
        checks_seen_this_run is True
        or not _evidence_is_zero(pre_push_evidence)
        or not _evidence_is_zero(base_evidence)
    )


def should_arm_ci_wait(state: object) -> bool:
    """True when Wave 8 should wait on checks after this Augment terminal."""
    name = getattr(state, "value", state)
    return name in {
        MonitorState.TERMINAL_CLEAN.value,
        MonitorState.REPORT_ONLY.value,
        MonitorState.HALT_MAX_ROUNDS.value,
        MonitorState.TERMINAL_AUGMENT_NO_RESPONSE.value,
    }


def ci_wait_autofix(state: object) -> bool:
    """True when Wave 8 may auto-fix CI findings (not after halt or silence)."""
    name = getattr(state, "value", state)
    return name in {
        MonitorState.TERMINAL_CLEAN.value,
        MonitorState.REPORT_ONLY.value,
    }


def is_human_gate(check: dict) -> bool:
    """True for cancel, ``action_required``, or a name containing ``boundary``."""
    if not isinstance(check, dict):
        return False
    bucket = str(check.get("bucket", "")).lower()
    state = str(check.get("state", "")).lower()
    name = str(check.get("name") or check.get("workflow") or "")
    return (
        bucket == "cancel" or state == "action_required" or _HUMAN_NAME in name.lower()
    )


def findings_from_logs(
    checks: list[dict], logs_by_run: dict[str, str]
) -> list[Finding]:
    """Parse pytest/ruff ``file:line``. Empty list if none parse (no fake path)."""
    found: list[Finding] = []
    seen: set[tuple[str, int]] = set()
    for check in checks:
        if not isinstance(check, dict) or is_human_gate(check):
            continue
        log = _log_for(check, logs_by_run)
        if not log:
            continue
        n_this = 0
        for path, line, body in _parse_file_line(log):
            key = (path, line)
            if key in seen:
                continue
            seen.add(key)
            found.append(Finding(path=path, line=line, body=body))
            n_this += 1
            if n_this >= _MAX_FINDINGS:
                break
    return found


def _run_id_from_link(link: str) -> str:
    match = _RUN_ID.search(link)
    return match.group(1) if match else ""


def _log_for(check: dict, logs_by_run: dict[str, str]) -> str:
    rid = _run_id_from_link(str(check.get("link") or ""))
    if rid and rid in logs_by_run:
        return logs_by_run[rid]
    return ""


def _reported_path(log: str, start: int, path: str, legacy: bool) -> str | None:
    """The repository path a log match names, or ``None`` when it must not be used.

    ``legacy`` matches begin at ``src/`` or ``tests/``; a relative folder prefix
    directly before one is kept. The line is absolute when any path run earlier
    in the same tab-separated field starts with ``/``, so a space inside a folder
    name does not hide it.
    """
    field = max(log.rfind("\n", 0, start), log.rfind("\t", 0, start)) + 1
    before = log[field:start]
    prefix = re.search(rf"{_PATH_CHAR}*$", before)[0]
    # An old-style match holds folders only; runs inside it are not earlier text.
    earlier = before if legacy else before + path
    absolute = any(run.startswith("/") for run in _PATH_RUN.findall(earlier))
    if not legacy and absolute:
        return None
    reported = path if absolute else (prefix + path).removeprefix("./")
    token = re.search(r"\S*$", before)[0] + path
    parts = {*reported.split("/"), *token.split("/")}
    if "://" in token or parts & _REFUSED_PARTS:
        return None
    return reported


def _parse_file_line(log: str) -> list[tuple[str, int, str]]:
    """pytest ``path:line:`` and ruff ``path:line:col:`` only. First N unique."""
    hits: list[tuple[str, int, str]] = []
    seen: set[tuple[str, int]] = set()
    for rx, legacy in (
        (_RUFF_LINE, True),
        (_PYTEST_LINE, True),
        (_RUFF_ANY, False),
        (_PYTEST_ANY, False),
    ):
        for match in rx.finditer(log):
            start = match.start()
            if not legacy:
                head = log.rfind("\n", 0, start) + 1
                end = log.find("\n", start)
                text = log[head : len(log) if end < 0 else end + 1]
                if _RUFF_LINE.search(text) or _PYTEST_LINE.search(text):
                    continue
            path = _reported_path(log, start, match.group("path"), legacy)
            line = int(match.group("line"))
            if path is None or line <= 0 or (path, line) in seen:
                continue
            seen.add((path, line))
            hits.append((path, line, match.group(0).strip()))
            if len(hits) >= _MAX_FINDINGS:
                return hits
    return hits
