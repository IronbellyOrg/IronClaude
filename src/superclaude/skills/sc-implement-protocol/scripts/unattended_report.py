#!/usr/bin/env python3
"""Helper for the unattended mode of /sc:implement (stdlib only).

Run form (``<skill base>`` is the directory the loaded skill announces):

  uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>

Subcommands (stdout and exit codes):

  parse -- "<raw $ARGUMENTS>"
      Scan the raw argument line once and print ONE JSON object with the keys
      ``unattended``, ``report_dir`` (the directory when the flag appears exactly
      once, else null), ``report_dir_count``, ``plan_review``, ``plan_only``,
      ``waive_plan_review``, ``source`` (the raw source tokens, not classified)
      and ``rest`` (the pass-through option tokens). On a refusal the object also
      has ``refusal`` (the exact text), ``stop_code`` (an E-* code, or null for a
      chat-only refusal) and ``reason`` (or null). Exit 0, or 2 on a refusal.
  check-dir --report-dir <d> [--root <d>] [--ledger-dir <d>] [--package <d>] [--source <f>]
      Print ``OK`` (exit 0) or one refusal line (exit 2): the report directory
      must be usable (see ``check_dir``). ``--root`` is the checkout root and
      defaults to the working directory; nothing else finds it.
  gate --report <f> --plan <f> [--stoprule-script <f>] [--waive-plan-review]
      Check that the plan passed the stoprule review panel and print ONE JSON object
      with the keys ``ok``, ``status`` (``ok``, ``failed`` or ``blocked``), ``reason``,
      ``review``, ``spec12``, ``confirmed``, ``check_exit``, ``hint`` and ``waived``.
      Exit 0 when ``ok`` is true, else 2. The output holds counts, codes and the
      report path only, never finding text. See ``gate`` for the closed list of
      reasons. ``--stoprule-script`` overrides the verifier lookup (tests only).
  write --report-dir <d> --stop <code|none> --command <line> [--root <d>] [--ledger <f>]
        [--plan <f>] [--tasks-total <n>] [--mode <m>] [--final-review <v>] [--archive <v>]
        [--reason <r>] [--halt-reason <r>] [--question-file <f>] [--followups-json <f>]
        [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>] [--plan-only]
      Read the ledger, derive the facts and the worker status from it (the closed STOP
      mapping, ``stop_status``), and write ``<report-dir>/return-contract.yaml`` once,
      atomically. A blocked result needs ``--question-file``: the contract question is
      the ledger-derived task lead, that text as data, and the ``Next:`` ending the
      helper decides. The waiver is read from ``--command`` too. ``--plan-only`` writes
      the preflight contract: with ``--stop none`` the ledger is read-only checked as a
      real run would meet it (``preflight_stop``), ``report_path`` is null, ``artifacts``
      is empty and ``implement`` gains ``plan_only``, ``preflight`` and, for
      ``ready-gate-not-checked``, ``preflight_note``. Prints one JSON object
      (``contract``, ``worker_status``, ``reason``, ``tasks_total``, ``tasks_complete``)
      and exits 0, or prints the refusal on stderr, writes nothing and exits 2.

The only program this script runs is the stoprule verifier (``gate``), as a fixed
argument list with no shell. It reads no environment value except the home
directory used to find that verifier. Its only write is the one contract file of
``write`` (and the report directory that holds it).
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

WC4_TEXT = (
    "unattended mode needs exactly one report directory: --report-dir <dir>, "
    "or this command's own directory output flag"
)
FLAGS_TEXT = "--report-dir, --plan-review and --plan-only need --unattended"
WAIVE_TEXT = "--waive-plan-review needs --unattended"
LEGACY_TEXT = "Removed flags: --type/--framework/--safe/--with-tests. Pass a spec path."
NO_RULING_TEXT = (
    "--force is refused: the protocol never continues past a non-compliant "
    "verdict without a recorded Ruling"
)
WAIVER_CONFLICT_TEXT = "--waive-plan-review and --plan-review cannot be given together"
DUP_REVIEW_TEXT = "--plan-review may be given only once"

BANNED = ("--type", "--framework", "--safe", "--with-tests")
BANNED_PREFIXES = ("--type=", "--framework=")
VALUE_OPTS = ("--spec", "--prd", "--tasklist", "--ledger")
FLAG_OPTS = ("--resume", "--skip-final-review", "--commit-tasks")


# --- parse -----------------------------------------------------------------------
def tokenize(line: str) -> list[tuple[str, bool]]:
    """Split on whitespace; a token that starts with a quote runs to the matching
    quote and is marked quoted. A quote inside a word is literal (an apostrophe in
    prose). Raises ValueError when a quote at a token start never closes."""
    toks: list[tuple[str, bool]] = []
    i, n = 0, len(line)
    while i < n:
        if line[i].isspace():
            i += 1
            continue
        buf: list[str] = []
        quoted = False
        if line[i] in "\"'":
            end = line.find(line[i], i + 1)
            if end < 0:
                raise ValueError("unbalanced quote")
            buf.append(line[i + 1 : end])
            quoted = True
            i = end + 1
        while i < n and not line[i].isspace():
            buf.append(line[i])
            i += 1
        toks.append(("".join(buf), quoted))
    return toks


def _is_opt(tok: tuple[str, bool]) -> bool:
    return not tok[1] and tok[0].startswith("--")


def _new_state() -> dict:
    return {
        "unattended": False,
        "plan_only": False,
        "waive": False,
        "report_dirs": [],
        "plan_reviews": [],
        "stop": None,  # first (code, text, reason) in walk order
        "rest": [],
    }


def _value(toks, i):
    """The value token after option i, or None when there is none."""
    if i + 1 < len(toks) and not _is_opt(toks[i + 1]):
        return toks[i + 1][0]
    return None


def _consume(toks, i, st, tail: bool) -> int:
    """Apply the option at toks[i]; return the next index, or -1 when it is not an
    option the tail may hold (the tail accepts only the known options)."""
    text = toks[i][0]
    if text == "--unattended":
        st["unattended"] = True
        return i + 1
    if text == "--plan-only":
        st["plan_only"] = True
        return i + 1
    if text == "--waive-plan-review":
        st["waive"] = True
        return i + 1
    if text in ("--report-dir", "--plan-review"):
        val = _value(toks, i)
        st["report_dirs" if text == "--report-dir" else "plan_reviews"].append(val)
        return i + (1 if val is None else 2)
    if text == "--force":
        if st["stop"] is None:
            st["stop"] = ("E-NO-RULING", NO_RULING_TEXT, None)
        return i + 1
    if text in FLAG_OPTS:
        st["rest"].append(text)
        return i + 1
    if text in VALUE_OPTS:
        val = _value(toks, i)
        st["rest"] += [text] if val is None else [text, val]
        return i + (1 if val is None else 2)
    if not tail and (text in BANNED or text.startswith(BANNED_PREFIXES)):
        if st["stop"] is None:
            st["stop"] = ("E-LEGACY", LEGACY_TEXT, None)
        return i + 1
    if tail:
        return -1
    st["rest"].append(text)  # unknown option in the prefix: pass it through
    return i + 1


def parse_line(raw: str, is_source=os.path.isfile) -> tuple[dict, int]:
    out: dict = {
        "unattended": False,
        "report_dir": None,
        "report_dir_count": 0,
        "plan_review": None,
        "plan_only": False,
        "waive_plan_review": False,
        "source": [],
        "rest": [],
    }

    def refuse(text, code=None, reason=None):
        out.update(refusal=text, stop_code=code, reason=reason)
        return out, 2

    try:
        toks = tokenize(raw)
    except ValueError as exc:
        return refuse(f"cannot read the argument line: {exc}")
    st = _new_state()
    i = 0
    while i < len(toks) and _is_opt(toks[i]):
        i = _consume(toks, i, st, tail=False)
    source = toks[i:]
    # After a single existing file the rest may be options, as --resume is today;
    # one stray word makes the whole remainder text and none of it counts.
    if source and is_source(source[0][0]):
        trial = copy.deepcopy(st)
        j = 1
        while j < len(source) and _is_opt(source[j]):
            j = _consume(source, j, trial, tail=True)
            if j < 0:
                break
        if j == len(source):
            st, source = trial, source[:1]
    dirs, reviews = st["report_dirs"], st["plan_reviews"]
    out.update(
        unattended=st["unattended"],
        report_dir=dirs[0] if len(dirs) == 1 else None,
        report_dir_count=len(dirs),
        plan_review=reviews[0] if len(reviews) == 1 else None,
        plan_only=st["plan_only"],
        waive_plan_review=st["waive"],
        source=[t[0] for t in source],
        rest=st["rest"],
    )
    if not st["unattended"]:
        if st["waive"]:
            return refuse(WAIVE_TEXT)
        if dirs or reviews or st["plan_only"]:
            return refuse(FLAGS_TEXT)
        return out, 0
    if st["stop"] is not None:
        code, text, reason = st["stop"]
        return refuse(text, code, reason)
    if st["waive"] and reviews:
        return refuse(WAIVER_CONFLICT_TEXT, "E-PLAN-NOT-REVIEWED", "waiver-conflict")
    if len(dirs) != 1 or dirs[0] is None:
        return refuse(WC4_TEXT)
    if len(reviews) > 1:
        return refuse(DUP_REVIEW_TEXT)
    return out, 0


# --- check-dir -------------------------------------------------------------------
def _rel_to(path: Path, base: Path):
    try:
        return path.relative_to(base)
    except ValueError:
        return None


def check_dir(report_dir, root=None, ledger_dir=None, package=None, source=None):
    """Return None when the report directory is usable, else the reason it is not."""
    raw = str(report_dir)
    if not raw.strip():
        return "the directory name is empty"
    if ".." in Path(raw).parts:
        return "the path contains .."
    root_abs = Path(os.path.abspath(root if root else "."))
    root_real = Path(os.path.realpath(root_abs))
    abs_dir = Path(os.path.abspath(raw))
    base = root_abs
    rel = _rel_to(abs_dir, root_abs)
    if rel is None:
        base, rel = root_real, _rel_to(abs_dir, root_real)
    if rel is None:
        return "it is outside <checkout>/.dev/"
    parts = rel.parts
    if any(p in (".git", ".codegraph") for p in parts):
        return "it is inside .git/ or .codegraph/"
    for a, b in zip(parts, parts[1:]):
        if a == ".claude" and b in ("skills", "agents", "commands"):
            return "it is under a skills/, agents/ or commands/ folder of a .claude/ folder"
    if len(parts) < 2 or parts[0] != ".dev":
        return "it is outside <checkout>/.dev/"
    if parts[1] in ("implement", "tasks"):
        return "it is inside .dev/implement/ or .dev/tasks/"
    cur = base
    for p in parts:
        cur = cur / p
        if os.path.islink(cur):
            return f"a path component is a symlink: {cur}"
    dir_real = Path(os.path.realpath(abs_dir))
    if _rel_to(dir_real, root_real / ".dev") is None or dir_real == root_real / ".dev":
        return "its real path is outside <checkout>/.dev/"
    for label, other in (
        ("ledger directory", ledger_dir),
        ("package", package),
        ("source file", source),
    ):
        if other is not None and Path(os.path.realpath(other)).is_relative_to(dir_real):
            return f"it contains, or is, the {label}: {other}"
    if os.path.lexists(abs_dir / "return-contract.yaml"):
        return "it already holds a return-contract.yaml"
    if os.path.lexists(abs_dir):
        usable = os.path.isdir(abs_dir) and os.access(abs_dir, os.W_OK | os.X_OK)
    else:
        near = abs_dir.parent
        while not os.path.lexists(near):
            near = near.parent
        usable = os.path.isdir(near) and os.access(near, os.W_OK | os.X_OK)
    if not usable:
        return "it is neither an existing writable directory nor creatable"
    return None


# --- gate ------------------------------------------------------------------------
# The sentinel pattern of stoprule.py (SENTINEL_RE); a test checks it against the
# sentinel stoprule.py itself writes.
SENTINEL_RE = re.compile(r"^<!-- stoprule v1 (.*) -->$")
VERIFIER_REL = Path("skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py")
VERIFIER_TIMEOUT = 120  # seconds
REVIEW_CAP = 4
ESCALATION_HEADING = "## Escalation to the user"


def spec12(plan) -> str:
    """The first 12 hex of the SHA-256 of the plan text, as stoprule.py hashes it
    (read as UTF-8 text, so CRLF becomes LF, then re-encoded)."""
    text = Path(plan).read_text(encoding="utf-8")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def last_sentinel(text: str):
    """The fields of the last stoprule sentinel line, or None."""
    found = None
    for line in text.splitlines():
        m = SENTINEL_RE.match(line.strip())
        if m:
            found = dict(f.split("=", 1) for f in m.group(1).split() if "=" in f)
    return found


def find_verifier(override=None, home=None):
    """The stoprule.py to run: the override, else the copy installed under the user's
    home. Never a copy found in the checkout being worked on: the verifier runs as
    code, and a target repository must not choose which code runs. None when there is
    none (the gate then fails closed)."""
    if override:
        return Path(override) if Path(override).is_file() else None
    try:
        installed = Path(home) if home else Path.home()
    except RuntimeError:
        return None
    candidate = installed / ".claude" / VERIFIER_REL
    return candidate if candidate.is_file() else None


def _result(ok, status, reason, **extra) -> dict:
    out = {
        "ok": ok,
        "status": status,
        "reason": reason,
        "review": None,
        "spec12": None,
        "confirmed": None,
        "check_exit": None,
        "hint": None,
        "waived": False,
    }
    out.update(extra)
    return out


def gate(report, plan, stoprule_script=None, waive=False, home=None) -> dict:
    """Decide whether the build may start. Without the waiver the plan needs a
    stoprule report with verdict PASS, no confirmed blocker, review 1 to 4, a spec
    hash equal to the plan's, and a verifier (run without --spec) that exits 0."""

    def refuse(status, reason, **extra):
        return _result(False, status, reason, **extra)

    if waive:
        if report is not None:
            return refuse("failed", "waiver-conflict")
        try:
            return _result(True, "ok", "waived", spec12=spec12(plan), waived=True)
        except (OSError, UnicodeDecodeError):
            return refuse("failed", "plan-unreadable")
    if not report:
        return refuse("failed", "no-report")
    try:
        if not Path(report).is_file():
            return refuse("failed", "unreadable")
        text = Path(report).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return refuse("failed", "unreadable")
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    verdict = lines[-1] if lines else ""
    fields = last_sentinel(text)
    review = re.fullmatch(r"([0-9]+)/([0-9]+)", (fields or {}).get("review", ""))
    confirmed = (fields or {}).get("confirmed", "")
    if (
        verdict not in ("verdict: PASS", "verdict: FAIL")
        or not review
        or not re.fullmatch(r"[0-9]+", confirmed)
    ):
        return refuse("failed", "not-stoprule")
    n, cap, confirmed = int(review.group(1)), int(review.group(2)), int(confirmed)
    seen = {"review": n, "confirmed": confirmed}
    if not 1 <= n <= REVIEW_CAP or cap != REVIEW_CAP:
        return refuse("failed", "over-cap", **seen)
    if verdict == "verdict: FAIL":
        hint = (
            f"The loop ended with open blocking findings: read the section "
            f"'{ESCALATION_HEADING}' of {report}; the owner decides, run no fifth review."
            if n == REVIEW_CAP
            else "Revise the plan, then run the next review; implement runs none."
        )
        return refuse("blocked", f"fail-review-{n}", hint=hint, **seen)
    try:
        plan12 = spec12(plan)
    except (OSError, UnicodeDecodeError):
        return refuse("failed", "plan-unreadable", **seen)
    seen["spec12"] = plan12
    if plan12 != fields.get("spec"):
        return refuse("failed", "plan-changed", **seen)
    script = find_verifier(stoprule_script, home)
    if script is None:
        return refuse("failed", "verifier-missing", **seen)
    if confirmed != 0:
        return refuse(
            "failed", "tampered", **seen
        )  # PASS with a blocker: contradicts the ledger
    # No --spec: with it, the verifier re-reads every file the report cites, so a
    # resume after the build edited one would fail; the spec hash above binds the plan.
    argv = [sys.executable, str(script), "check", "--report", str(report)]
    try:
        done = subprocess.run(
            argv,
            capture_output=True,
            stdin=subprocess.DEVNULL,
            timeout=VERIFIER_TIMEOUT,
            shell=False,
        )
    except OSError:
        return refuse("failed", "verifier-missing", **seen)
    except subprocess.TimeoutExpired:
        return refuse("failed", "tampered", **seen)  # no exit code: fail closed
    seen["check_exit"] = done.returncode
    if done.returncode != 0:
        return refuse("failed", "tampered", **seen)
    return _result(True, "ok", "ok", **seen)


# --- write -----------------------------------------------------------------------
CONTRACT_FILE = "return-contract.yaml"
QUESTION_CAP = 4000  # characters of blocked_question
INPUT_CAP = 1 << 20  # bytes of any input file
MODES = ("managed", "legacy-file")
FINAL_VALUES = ("pass", "issues", "skipped", "not-run", "n/a")
ARCHIVE_VALUES = ("archived", "already-archived", "blocked", "n/a")
SAFETY_VALUES = ("clean", "hit", "unavailable", "not-run")
FAIL_REVIEW = ("fail-review-1", "fail-review-2", "fail-review-3", "fail-review-4")
# Stops that happen before any plan is read: no plan, no task count, no ledger.
PRE_PLAN_STOPS = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-NO-RULING")
BLOCKED_STOPS = ("E-HALT-QA", "E-NO-RULING", "index-locked")
FAILED_STOPS = (
    "E-ARCHIVE-MARKER", "E-RESUME-NEEDED", "E-NO-SOURCE", "E-SOURCE-MISSING",
    "E-NO-TASKS", "E-NO-AC", "E-LEGACY", "E-LEDGER-CORRUPT", "E-LEDGER-PATH",
    "E-MANAGED-INVALID", "E-MANAGED-CONFLICT", "E-MANAGED-REVIEW-FAIL",
    "E-PLAN-CHANGED", "E-COMMIT-PRECONDITION", "E-COMMIT-REFUSED",
)  # fmt: skip
NO_RULING_QUESTION = (
    "The brief passed --force. /sc:implement never continues past a non-compliant "
    "verdict because of a flag, so the run did not start. Remove --force from the "
    "Command: line. Next: fix"
)
WAIVED_LINE = "plan review waived by the brief (--waive-plan-review)"
WAIVED_REVIEW = {"waived": True, "report": None, "spec12": None, "review": None}
RESUME_REASONS = ("reviewer-down", "erase-incomplete", "ref-failed", "adviser-missing")
# Every reason the gate prints, plus the waiver conflict of parse.
GATE_REASONS = (
    "no-report", "unreadable", "not-stoprule", "over-cap", "plan-changed", "tampered",
    "verifier-missing", "plan-unreadable", "waiver-conflict", *FAIL_REVIEW,
)  # fmt: skip
# Halts that no Ruling can accept (refs/retry.md): the question offers fix or resume only.
INELIGIBLE_HALTS = ("no-snapshot", "head-moved", "no-evidence")
# Stops that name a task in the question; the others (a lock, a panel verdict, an
# archive block) have no task to name.
TASK_STOPS = ("E-HALT-QA", "E-NO-RULING")
HELPER_PATH = Path(__file__).resolve().parent / "archive_workspace.py"
_ARCHIVE_HELPER = None


class Refuse(Exception):
    """An input the writer will not use. Nothing has been written."""


class LedgerCorrupt(Exception):
    """The ledger is empty, cut short or not in the ledger grammar."""


def archive_helper():
    """The sibling archive_workspace.py, loaded by file path (its compiled ledger
    patterns are reused, not copied). Bytecode is not written next to it."""
    global _ARCHIVE_HELPER
    if _ARCHIVE_HELPER is None:
        keep = sys.dont_write_bytecode
        sys.dont_write_bytecode = True
        try:
            spec = importlib.util.spec_from_file_location(
                "archive_workspace_helper", HELPER_PATH
            )
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
        except Exception as exc:  # fail closed on any load problem
            raise Refuse(f"cannot load {HELPER_PATH.name}: {type(exc).__name__}")
        finally:
            sys.dont_write_bytecode = keep
        _ARCHIVE_HELPER = mod
    return _ARCHIVE_HELPER


def ledger_patterns():
    """(kind, compiled pattern) in the order archive_workspace._parse_ledger tries them."""
    aw = archive_helper()
    return (
        ("header", aw._HEADER),
        ("plan", aw._PLAN),
        ("start", aw._START),
        ("verdict", aw._VERDICT),
        ("ruling", aw._RULING),
        ("retry", aw._RETRY),
        ("halt", aw._HALT),
        ("final", aw._FINAL),
        ("archive", aw._ARCH),
    )


# How strict each ledger reader is: ~/.claude/skills/sc-implement-protocol/refs/ledger.md
def read_ledger(path):
    """[(kind, match)] for every line. Legacy and managed ledgers share one grammar,
    so one line-by-line loop serves both. Raises LedgerCorrupt; never repairs."""
    patterns = ledger_patterns()
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        raise LedgerCorrupt("the ledger cannot be read as UTF-8 text")
    if not text.endswith("\n"):
        raise LedgerCorrupt("the ledger is empty or its last line is cut")
    records = []
    for i, line in enumerate(text.split("\n")[:-1]):
        for kind, rx in patterns:
            m = rx.match(line)
            if m:
                break
        else:
            raise LedgerCorrupt(f"unparseable ledger line {i + 1}")
        if (i == 0) != (kind == "header"):
            raise LedgerCorrupt("the header must be line 1 only")
        records.append((kind, m))
    return records


def ledger_facts(records) -> dict:
    """What the ledger itself says. ``complete`` counts tasks whose LATEST verdict line
    is complete; ``halted`` is the first task whose latest record is a halt or a blocked
    verdict; ``ruled`` are tasks whose complete line keeps a non-compliant verdict (the
    post-ruling complete line, ledger.md)."""
    order: list[str] = []
    tasks: dict[str, list] = {}
    files: list[str] = []
    latest: dict[
        str, tuple[str, str]
    ] = {}  # task -> (status, verdict) of its latest line
    final = None  # the token of the latest FINAL line (pass, issues, ...)
    for kind, m in records:
        if kind in ("start", "verdict", "ruling", "retry", "halt"):
            tid = m.group(1)
            if tid not in tasks:
                order.append(tid)
                tasks[tid] = []
            tasks[tid].append((kind, m))
        if kind == "verdict":
            files += [f for f in m.group(6).split(",") if f]
            latest[m.group(1)] = (m.group(2), m.group(3))
        elif kind == "final":
            final = m.group(1)
    complete, ruled, halted, halt_reason = [], [], None, None
    for tid in order:
        verdicts = [m for k, m in tasks[tid] if k == "verdict"]
        kinds = [k for k, _ in tasks[tid]]
        # A complete line counts only when the task's latest start line comes BEFORE its
        # latest verdict: an orphan complete line, or one that a later start line reopens,
        # ran no task (the resume table in ledger.md reads the records after the latest start).
        last_v = max((i for i, k in enumerate(kinds) if k == "verdict"), default=-1)
        last_s = max((i for i, k in enumerate(kinds) if k == "start"), default=-1)
        started = 0 <= last_s < last_v
        if started and verdicts and verdicts[-1].group(2) == "complete":
            complete.append(tid)
            if verdicts[-1].group(3) != "compliant":
                ruled.append(tid)
        kind, m = tasks[tid][-1]
        if halted is None and (
            kind == "halt" or (kind == "verdict" and m.group(2) == "blocked")
        ):
            halted = tid
            halt_reason = m.group(3) if kind == "halt" else None
    first_open = next((t for t in order if t not in complete), None)
    return {
        "tasks": order,
        "complete": complete,
        "ruled": ruled,
        "halted": halted,
        "halt_reason": halt_reason,
        "first_open": first_open,
        "files": files,
        "verdicts": latest,
        "final": final,
    }


NO_FACTS = ledger_facts([])  # the facts of no ledger, and of a corrupt one

TASK_KINDS = ("start", "verdict", "ruling", "retry", "halt")
PREFLIGHT_NOTE = (
    "ready-gate-not-checked is not permission to build: a real run still needs a passing "
    "--plan-review, or the coordinator's --waive-plan-review"
)


def task_records(records, tid):
    """The task's records after its latest start line (the definitions of the per-task
    resume table in refs/ledger.md)."""
    mine = [(k, m) for k, m in records if k in TASK_KINDS and m.group(1) == tid]
    cut = max((i for i, (k, _) in enumerate(mine) if k == "start"), default=-1)
    return mine[cut + 1 :]


def _verdict(rec, status=None) -> bool:
    return rec[0] == "verdict" and (status is None or rec[1].group(2) == status)


def eligible_rulings(rs) -> list[int]:
    """Indexes in ``rs`` of the Ruling lines that are eligible (refs/retry.md, Ruling
    eligibility rule): (a) a halt follows the latest blocked line, the Ruling follows that
    halt, and no verdict lies between them; or (b) the task has no retry and no halt, the
    Ruling follows its latest blocked line, and no verdict lies between them."""
    blocked = [i for i, r in enumerate(rs) if _verdict(r, "blocked")]
    if not blocked:
        return []
    last = blocked[-1]
    halts = [i for i, r in enumerate(rs) if r[0] == "halt"]
    plain = not halts and not any(r[0] == "retry" for r in rs)
    out = []
    for i, r in enumerate(rs):
        if r[0] != "ruling":
            continue
        anchors = [last] if plain else [h for h in halts if h > last]
        if any(a < i and not any(_verdict(x) for x in rs[a + 1 : i]) for a in anchors):
            out.append(i)
    return out


def preflight_stop(plan, mode, archive, records, facts):
    """What a real run would stop on, found from the ledger alone and read-only, for a
    plan-only run whose executor saw no refusal: (stop, reason, halt_reason, task).
    ``stop`` is ``none`` when the run would go on. Order of the real run: the PLAN pin
    rule (refs/managed-workspace.md), then the first non-complete task through the
    per-task resume table (refs/ledger.md): row R, rows P and H, row B."""
    go = ("none", None, None, None)
    if mode == "managed" and archive == "already-archived":
        return go  # the archive helper answers already-archived and no task runs
    pins = [m for k, m in records if k == "plan"]
    if mode == "managed" and pins and any(k == "start" for k, _ in records):
        # Before the first start line a differing hash is re-pinned and stops nothing.
        now, source = plan_sha256(plan), Path(plan).parent / "source.md"
        pinned_plan, pinned_source = pins[-1].group(1), pins[-1].group(2)
        if now is not None and (
            pinned_plan != now
            or (source.is_file() and pinned_source != plan_sha256(source))
        ):
            return ("E-PLAN-CHANGED", None, None, None)
    tid = facts["first_open"]
    if tid is None:
        return go
    rs = task_records(records, tid)
    good = eligible_rulings(rs)
    if any(not any(_verdict(x, "complete") for x in rs[i + 1 :]) for i in good):
        return go  # row R: the eligible Ruling is turned into the complete line
    has_halt = any(r[0] == "halt" for r in rs)
    has_retry = any(r[0] == "retry" for r in rs)
    verdicts = [r for r in rs if _verdict(r)]
    if has_halt or (verdicts and _verdict(verdicts[-1], "blocked") and not has_retry):
        return ("E-HALT-QA", None, "operator-review-not-run", tid)  # rows H and P
    live = [r for i, r in enumerate(rs) if r[0] != "ruling" or i in good]
    if has_retry and live and _verdict(live[-1], "blocked"):  # row B
        n = int([m for k, m in rs if k == "retry"][-1].group(2))
        if n == 5:
            return ("E-HALT-QA", None, "ladder-end", tid)
    return go


def stop_status(stop, reason, final_review):
    """failed or blocked for a stop code, None for a code the helper does not know.
    Closed over the STOP table of SKILL.md plus E-PLAN-NOT-REVIEWED and the helper-only
    token index-locked."""
    if stop in BLOCKED_STOPS:
        return "blocked"
    if stop == "E-ARCHIVE-BLOCKED":  # blocked after a FINAL that found issues
        return "blocked" if final_review == "issues" else "failed"
    if stop == "E-PLAN-NOT-REVIEWED":  # blocked only for a panel FAIL
        return "blocked" if reason in FAIL_REVIEW else "failed"
    return "failed" if stop in FAILED_STOPS else None


def next_ending(stop, halt_reason) -> str:
    """The closing line of a blocked question. The short ending (no Ruling) is for a
    halt a Ruling cannot accept; every other blocked question offers the Ruling."""
    if halt_reason in INELIGIBLE_HALTS:
        return "Next: fix | resume"
    return "Next: fix | ruling | resume"


def build_question(body, stop, tid, facts, halt_reason) -> str:
    """The blocked_question: a ledger-derived lead (task id, latest verdict, halt
    reason), the executor's text as data, and the Next ending the helper decides. Any
    Next line the executor wrote is dropped, so the helper's ending is the only one."""
    body = body.rstrip()
    while True:
        m = re.search(r"(?:^|\n)[ \t]*Next:[^\n]*$", body)
        if not m:
            break
        body = body[: m.start()].rstrip()
    if not body.strip():
        raise Refuse("a blocked result needs a non-empty --question-file")
    lead = ""
    if tid is not None and stop in TASK_STOPS:
        status, verdict = facts["verdicts"].get(tid, (None, None))
        lead = f"Task T{tid}"
        lead += f", latest verdict {verdict} ({status})" if verdict else ""
        lead += f", halt reason {halt_reason}.\n" if halt_reason else ".\n"
    ending = "\n" + next_ending(stop, halt_reason)
    return lead + body[: QUESTION_CAP - len(lead) - len(ending)] + ending


def _is_source_or_archived(path: str) -> bool:
    # A finished managed run has moved its package from to-do/ to done/ by write time.
    return os.path.isfile(path) or os.path.isfile(
        path.replace("/tasks/to-do/", "/tasks/done/", 1)
    )


def command_waives(command: str) -> bool:
    """True when the --command line carries --waive-plan-review as a standalone,
    unquoted option token, read by the same scan that parse uses (the leading command
    name is dropped first)."""
    raw = re.sub(r"^\s*/sc:implement(?=\s|$)", "", command)
    try:
        tokenize(raw)
    except ValueError:
        raise Refuse("--command has an unbalanced quote, so its flags cannot be read")
    return parse_line(raw, _is_source_or_archived)[0]["waive_plan_review"]


def check_finished(a, total, facts) -> None:
    """A --stop of none with every task complete must be backed by the options and the
    ledger as a finished run (UI-08, first row), or the write is refused: managed means
    archived or already-archived; legacy means a FINAL line that matches --final-review
    (pass or issues), the skip flag, or a single task (the per-task review is the pass)."""
    if a.mode == "managed":
        if a.archive not in ("archived", "already-archived"):
            raise Refuse(
                "a finished managed run needs --archive archived or already-archived"
            )
        if a.final_review == "issues":
            raise Refuse(
                "a managed run whose final review found issues is E-ARCHIVE-BLOCKED"
            )
    elif a.final_review in ("pass", "issues"):
        if facts["final"] != a.final_review:
            raise Refuse(
                f"--final-review {a.final_review} does not match the FINAL line of the ledger"
            )
    elif a.final_review != "skipped" and total > 1:
        raise Refuse(
            "a legacy run of 2 or more tasks needs --final-review pass, issues or skipped"
        )


def read_input(path, what) -> str:
    p = Path(path)
    try:
        if not p.is_file() or p.stat().st_size > INPUT_CAP:
            raise Refuse(f"{what} is not a readable file of at most 1 MiB")
        return p.read_bytes().decode("utf-8")  # bytes: text mode would fold CRLF
    except (OSError, UnicodeDecodeError):
        raise Refuse(f"{what} cannot be read as UTF-8 text")


def read_json(path, what):
    try:
        return json.loads(read_input(path, what))
    except (ValueError, RecursionError):
        raise Refuse(f"{what} is not valid JSON")


def _is_int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _str_list(v) -> bool:
    return isinstance(v, list) and all(isinstance(x, str) for x in v)


def clean_followups(data) -> dict:
    data = {} if data is None else data
    if not isinstance(data, dict) or set(data) - {
        "notes_files",
        "minor_count",
        "safety_scan",
    }:
        raise Refuse(
            "--followups-json must be an object with notes_files, minor_count, safety_scan"
        )
    out = {
        "notes_files": data.get("notes_files", []),
        "minor_count": data.get("minor_count", 0),
        "safety_scan": data.get("safety_scan", "not-run"),
    }
    if not _str_list(out["notes_files"]) or not _is_int(out["minor_count"]):
        raise Refuse("--followups-json has a wrongly typed field")
    if out["minor_count"] < 0 or out["safety_scan"] not in SAFETY_VALUES:
        raise Refuse("--followups-json has an out-of-range field")
    return out


def clean_plan_review(data):
    if data is None:
        return None
    keys = ("report", "review", "verdict", "spec12", "check_exit", "waived")
    if not isinstance(data, dict) or set(data) - set(keys):
        raise Refuse("--plan-review-json must be an object of the plan_review keys")
    ok = {
        "report": lambda v: v is None or isinstance(v, str),
        "review": lambda v: v is None or (_is_int(v) and 1 <= v <= REVIEW_CAP),
        "verdict": lambda v: v in (None, "PASS", "FAIL"),
        "spec12": lambda v: (
            v is None or (isinstance(v, str) and re.fullmatch(r"[0-9a-f]{12}", v))
        ),
        "check_exit": lambda v: v is None or _is_int(v),
        "waived": lambda v: isinstance(v, bool),
    }
    if not all(ok[k](data[k]) for k in data):
        raise Refuse("--plan-review-json has a wrongly typed field")
    if data.get("waived") is True:  # a waived run has no report to cite
        return {"waived": True, "report": None, "spec12": None, "review": None}
    return {k: data[k] for k in keys if k in data}


def _under(path: str, base: str):
    """The path relative to base when it lies inside base, else None."""
    rel = os.path.relpath(path, base)
    return None if rel == ".." or rel.startswith(".." + os.sep) else rel


def root_relative(raw, base, root):
    """The path as a posix path relative to the checkout root, or None when it is
    empty or outside the root (by its name or by where its links lead)."""
    if not raw:
        return None
    path = os.path.normpath(raw if os.path.isabs(raw) else os.path.join(base, raw))
    root_abs = os.path.abspath(root)
    root_real = os.path.realpath(root_abs)
    rel = _under(path, root_abs)
    if rel is None:
        rel = _under(path, root_real)
    if rel is None or rel == "." or _under(os.path.realpath(path), root_real) is None:
        return None
    return Path(rel).as_posix()


def collect_artifacts(root, report_dir, ledger, mode, facts, exclude) -> list:
    """Product files of the ledger, each task notes file, codegraph.md and the nested
    contracts, minus paths outside the checkout and minus ``exclude``."""
    # (path, folder a relative path is relative to, must exist): the ledger's files= are
    # repo-relative; the others come from the command line, so the working directory.
    found = [(f, root, False) for f in facts["files"]]
    others = []
    if ledger is not None:
        base = Path(ledger).parent
        run = base / "artifacts" if mode == "managed" else base
        others += [run / "retries" / f"T{t}" / "notes.md" for t in facts["tasks"]]
        others.append(run / "codegraph.md")
    others += sorted(Path(report_dir).glob(f"nested/*/{CONTRACT_FILE}"))
    found += [(str(p), ".", True) for p in others]
    skip = {root_relative(x, root, root) for x in exclude}
    out: list[str] = []
    for raw, where, must_exist in found:
        if must_exist and not Path(raw).is_file():
            continue  # a notes file or codegraph.md that was never written
        rel = root_relative(raw, where, root)
        if rel is not None and rel not in skip and rel not in out:
            out.append(rel)
    return out


def check_review_proof(review) -> None:
    """A run that finished every task must carry the answer of `gate` (a passing review)
    or the waiver: `gate` is the only step that checks the review, so a null, an empty
    object or a failing result is no proof. Raises Refuse."""
    ok = review is not None and (
        review.get("waived") is True
        or (
            review.get("verdict") == "PASS"
            and review.get("check_exit") == 0
            and review.get("review") is not None
            and bool(review.get("spec12"))
        )
    )
    if not ok:
        raise Refuse(
            "a finished run needs --plan-review-json with a passing gate result "
            "(verdict PASS, check_exit 0, review and spec12) or --waive-plan-review "
            "in --command: it has no plan-review proof"
        )


def build_contract(a) -> dict:
    """The whole contract as a dict, or Refuse. Reads files; writes nothing."""
    stop, reason = a.stop, a.reason
    if not re.fullmatch(r"none|[A-Za-z][A-Za-z0-9-]*", stop):
        raise Refuse("--stop must be a stop code or none")
    if reason is not None and not re.fullmatch(
        r"[A-Za-z0-9][A-Za-z0-9,._-]{0,199}", reason
    ):
        raise Refuse("--reason must be one short token")
    if a.halt_reason is not None and not re.fullmatch(r"[a-z][a-z-]*", a.halt_reason):
        raise Refuse("--halt-reason must be a halt reason token")
    if a.halt_reason is not None and stop != "E-HALT-QA":
        raise Refuse("--halt-reason goes only with --stop E-HALT-QA")
    if a.ledger and not a.plan:
        raise Refuse("--ledger needs --plan")
    pre = stop in PRE_PLAN_STOPS or (
        stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"
    )
    preplan = pre and not a.plan  # no plan, no task count: the five options are omitted
    required = {
        "--plan": a.plan, "--tasks-total": a.tasks_total, "--mode": a.mode,
        "--final-review": a.final_review, "--archive": a.archive,
    }  # fmt: skip
    missing = [k for k, v in required.items() if v is None]
    if missing and not preplan:
        raise Refuse("missing " + ", ".join(missing))
    if not preplan and a.tasks_total < 0:
        raise Refuse("--tasks-total must be 0 or more")
    followups = clean_followups(
        read_json(a.followups_json, "--followups-json")
        if a.followups_json and not preplan
        else None
    )
    unresolved = (
        []
        if preplan or not a.unresolved_json
        else read_json(a.unresolved_json, "--unresolved-json")
    )
    if not _str_list(unresolved) or not all(unresolved):
        raise Refuse("--unresolved-json must be a list of non-empty strings")
    review = clean_plan_review(
        read_json(a.plan_review_json, "--plan-review-json")
        if a.plan_review_json and not preplan
        else None
    )
    exclude = [] if not a.exclude_json else read_json(a.exclude_json, "--exclude-json")
    if not _str_list(exclude):
        raise Refuse("--exclude-json must be a list of paths")
    if not preplan and not (
        stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"
    ):
        # The waiver is read from the command line too, so a brief cannot pass it
        # silently (--plan-review-json cannot hide it) and cannot be claimed without it.
        flag = command_waives(a.command)
        given = bool(review and review.get("waived"))
        if flag and review is not None and not given:
            raise Refuse(
                "--command carries --waive-plan-review but --plan-review-json says a review ran"
            )
        if given and not flag:
            raise Refuse(
                "--plan-review-json says waived but --command lacks --waive-plan-review"
            )
        if flag and review is None:
            review = dict(WAIVED_REVIEW)

    if (
        a.plan_only
        and stop == "none"
        and (a.final_review != "n/a" or a.archive not in ("n/a", "already-archived"))
    ):
        raise Refuse(
            "a plan-only run has no final review and no archive: pass n/a for both"
        )

    ledger = a.ledger if a.ledger and Path(a.ledger).is_file() else None
    facts, records, corrupt = NO_FACTS, [], False
    if ledger is not None:
        try:
            records = read_ledger(ledger)
            facts = ledger_facts(records)
        except LedgerCorrupt:
            corrupt = True
    if corrupt:  # the ledger is the proof, so it overrides what the executor passed
        stop, reason = "E-LEDGER-CORRUPT", None
    total = 0 if preplan else a.tasks_total
    done = len(facts["complete"])
    pre_halt = pre_task = None  # what a preflight found in the ledger
    if a.plan_only and stop == "none":
        stop, reason, pre_halt, pre_task = preflight_stop(
            a.plan, a.mode, a.archive, records, facts
        )
    if stop == "none":
        if a.plan_only:
            status = "succeeded"  # nothing runs: the checks all passed
        elif total > 0 and done == total:
            check_finished(a, total, facts)
            check_review_proof(review)
            status = "succeeded"
        elif facts["halted"] is not None:
            status, stop = (
                "blocked",
                "E-HALT-QA",
            )  # the ledger says halted: that is the stop
        else:
            raise Refuse(
                "--stop none needs every task complete or a halt or blocked last record"
            )
    else:
        if stop == "E-RESUME-NEEDED" and reason not in RESUME_REASONS:
            raise Refuse("E-RESUME-NEEDED needs --reason " + "|".join(RESUME_REASONS))
        if stop == "E-PLAN-NOT-REVIEWED" and reason not in GATE_REASONS:
            raise Refuse(
                "E-PLAN-NOT-REVIEWED needs a gate --reason: " + "|".join(GATE_REASONS)
            )
        status = stop_status(stop, reason, a.final_review)
        if status is None:
            raise Refuse(f"unknown stop code {stop}")
    waived = bool(review and review.get("waived"))
    if status == "succeeded":
        if a.plan_only:  # nothing ran: only the waiver is left to say
            derived, unresolved = [], []
        else:
            derived = [
                f"task T{t} completed under an earlier Ruling line"
                for t in facts["ruled"]
            ]
            derived += (
                ["final review found issues"] if a.final_review == "issues" else []
            )
            derived += (
                ["safety scan found a hit in a notes file"]
                if followups["safety_scan"] == "hit"
                else []
            )
        derived += [WAIVED_LINE] if waived else []
        unresolved = derived + [
            u for u in unresolved if u not in derived
        ]  # one line per cause
        status = "partial" if unresolved else "succeeded"

    halted, halt_reason = facts["halted"], a.halt_reason
    if halt_reason is None and stop == "E-HALT-QA":
        halt_reason = facts["halt_reason"]
    if halt_reason == "operator-review-not-run":
        halted = facts["first_open"]
    if pre_task is not None:  # the preflight named the task and the reason itself
        halted, halt_reason = pre_task, pre_halt
    elif a.plan_only and status in ("succeeded", "partial"):
        halted = (
            None  # a ready preflight halted nothing, whatever an old ledger line says
        )
    question = None
    if status == "blocked":
        if (
            preplan and stop == "E-NO-RULING"
        ):  # --force: no ledger, no question file; fixed text
            question = NO_RULING_QUESTION
        elif a.question_file:
            question = build_question(
                read_input(a.question_file, "--question-file"),
                stop,
                halted,
                facts,
                halt_reason,
            )
        else:
            raise Refuse("a blocked result needs a non-empty --question-file")
    contract = {
        "worker_contract_version": "1",
        "worker_status": status,
        "command": a.command,
        "report_path": None if preplan or a.plan_only else ledger,
        "artifacts": []
        if preplan or a.plan_only
        else collect_artifacts(
            a.root or ".", a.report_dir, ledger, a.mode, facts, exclude
        ),
        "blocked_question": question,
        "reason": f"{stop}" + (f" reason={reason}" if reason else "")
        if status in ("failed", "blocked")
        else None,
        "implement": {
            "mode": None if preplan else a.mode,
            "ledger_path": None if preplan else ledger,
            "plan_path": None if preplan else a.plan,
            "plan_sha256": None if preplan else plan_sha256(a.plan),
            "plan_review": review,
            "tasks_total": total,
            "tasks_complete": done,
            "halted_task": None if halted is None else f"T{halted}",
            "halt_reason": halt_reason,
            "stop_code": stop
            if stop.startswith("E-")
            else None,  # index-locked is no E- code
            "final_review": "n/a" if preplan else a.final_review,
            "archive": "n/a" if preplan else a.archive,
            "followups": followups,
            "unresolved": unresolved,
            "staging": "deferred",
        },
    }
    if a.plan_only:  # the three keys a preflight adds to the UI-07 set
        if status in ("succeeded", "partial"):
            how = (
                "ready-gate-waived" if waived
                else "ready" if review is not None
                else "ready-gate-not-checked"
            )  # fmt: skip
        else:
            how = None  # a refusal: status and reason are the real run's, nothing is ready
        contract["implement"]["plan_only"] = True
        contract["implement"]["preflight"] = how
        if how == "ready-gate-not-checked":
            contract["implement"]["preflight_note"] = PREFLIGHT_NOTE
    return contract


def plan_sha256(plan):
    """The SHA-256 of the plan's bytes, as the managed ledger pins it (not the 12-hex
    ``spec=`` value of the stoprule report); None when the plan cannot be read."""
    try:
        return hashlib.sha256(Path(plan).read_bytes()).hexdigest()
    except OSError:
        return None


def quote(s: str) -> str:
    """A double-quoted YAML scalar. Control characters, line separators and anything the
    YAML reader rejects are escaped, so no executor text can add a line or a key."""
    out = []
    for ch in s:
        o = ord(ch)
        if ch in '"\\':
            out.append("\\" + ch)
        elif ch in "\n\r\t":
            out.append({"\n": "\\n", "\r": "\\r", "\t": "\\t"}[ch])
        elif o < 0x20 or 0x7F <= o <= 0x9F:
            out.append(f"\\x{o:02x}")
        elif o in (0x2028, 0x2029, 0xFEFF, 0xFFFE, 0xFFFF) or 0xD800 <= o <= 0xDFFF:
            out.append(f"\\u{o:04x}")
        else:
            out.append(ch)
    return '"' + "".join(out) + '"'


def _scalar(v) -> str:
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v) if isinstance(v, int) else quote(v)


def dump(mapping: dict, indent: int = 0) -> list[str]:
    """Block YAML for a mapping of scalars, lists of strings and nested mappings."""
    pad, lines = " " * indent, []
    for key, val in mapping.items():
        if isinstance(val, dict) and val:
            lines += [f"{pad}{key}:"] + dump(val, indent + 2)
        elif isinstance(val, list) and val:
            lines += [f"{pad}{key}:"] + [f"{pad}  - {_scalar(x)}" for x in val]
        elif isinstance(val, (dict, list)):
            lines.append(f"{pad}{key}: {'{}' if isinstance(val, dict) else '[]'}")
        else:
            lines.append(f"{pad}{key}: {_scalar(val)}")
    return lines


def _dev_unfetched(path) -> bool:
    """True when ``path``, as given or with links followed, lies in a ``.dev``
    submodule that is not fetched (issue 1442)."""
    for here in (Path(os.path.abspath(path)), Path(os.path.realpath(path))):
        for folder in (here, *here.parents):
            modules = folder.parent / ".gitmodules"
            if (
                folder.name == ".dev"
                and not (folder / ".git").exists()
                and modules.is_file()
            ):
                try:
                    if ".dev" in modules.read_text("utf-8").split():
                        return True
                except (OSError, UnicodeDecodeError):
                    pass
    return False


def write_contract(a) -> dict:
    """Write <report-dir>/return-contract.yaml once and atomically, or raise Refuse
    with nothing written. The ledger and every other file are only read."""
    if not a.report_dir.strip():
        raise Refuse("--report-dir is empty")
    final = Path(a.report_dir) / CONTRACT_FILE
    if _dev_unfetched(final):
        raise Refuse("--report-dir lies in a .dev submodule that is not fetched")
    if os.path.lexists(final):
        raise Refuse(f"{CONTRACT_FILE} already exists in the report directory")
    reason = check_dir(
        a.report_dir,
        a.root,
        ledger_dir=os.path.dirname(os.path.abspath(a.ledger)) if a.ledger else None,
        source=a.plan,
    )
    if reason:
        raise Refuse(f"--report-dir is not usable: {reason}")
    contract = build_contract(a)
    text = "\n".join(dump(contract)) + "\n"
    try:
        os.makedirs(a.report_dir, exist_ok=True)
    except OSError as exc:
        raise Refuse(f"cannot create the report directory: {exc.strerror}")
    tmp = final.with_name(f".{CONTRACT_FILE}.{os.getpid()}.tmp")
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        # shortcut: check-then-rename, two writers racing into one directory could
        # overwrite; one Task per directory and check-dir make that a misuse.
        if os.path.lexists(final):
            raise Refuse(f"{CONTRACT_FILE} already exists in the report directory")
        os.replace(tmp, final)
    except OSError as exc:
        raise Refuse(f"cannot write the contract: {exc.strerror}")
    finally:
        try:
            os.unlink(tmp)
        except OSError:
            pass  # renamed away, or never created
    return {
        "contract": str(final),
        "worker_status": contract["worker_status"],
        "reason": contract["reason"],
        "tasks_total": contract["implement"]["tasks_total"],
        "tasks_complete": contract["implement"]["tasks_complete"],
    }


# --- command line ----------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("parse", help="scan the raw argument line (put it after --)")
    p.add_argument("raw", nargs="*")
    c = sub.add_parser("check-dir", help="check the report directory")
    c.add_argument("--report-dir", required=True)
    c.add_argument("--root", default=None, help="checkout root (default: cwd)")
    c.add_argument("--ledger-dir")
    c.add_argument("--package")
    c.add_argument("--source")
    g = sub.add_parser("gate", help="check the stoprule panel report of the plan")
    g.add_argument("--report")
    g.add_argument("--plan", required=True)
    g.add_argument("--stoprule-script", help="verifier to run (tests only)")
    g.add_argument("--waive-plan-review", action="store_true")
    w = sub.add_parser("write", help="write <report-dir>/return-contract.yaml once")
    w.add_argument("--report-dir", required=True)
    w.add_argument("--stop", required=True, help="a stop code, or none")
    w.add_argument("--command", required=True, help="the exact command line")
    w.add_argument("--root", default=None, help="checkout root (default: cwd)")
    w.add_argument("--ledger")
    w.add_argument("--plan")
    w.add_argument("--tasks-total", type=int)
    w.add_argument("--mode", choices=MODES)
    w.add_argument("--final-review", choices=FINAL_VALUES)
    w.add_argument("--archive", choices=ARCHIVE_VALUES)
    w.add_argument(
        "--plan-only", action="store_true", help="write the preflight contract"
    )
    w.add_argument("--reason")
    w.add_argument("--halt-reason")
    for name in ("question", "followups", "unresolved", "plan-review", "exclude"):
        w.add_argument(f"--{name}-{'file' if name == 'question' else 'json'}")
    return ap


def main(argv=None) -> int:
    a = build_parser().parse_args(argv)
    if a.cmd == "parse":
        out, code = parse_line(" ".join(a.raw))
        print(json.dumps(out))
        return code
    if a.cmd == "gate":
        out = gate(a.report, a.plan, a.stoprule_script, a.waive_plan_review)
        print(json.dumps(out))
        return 0 if out["ok"] else 2
    if a.cmd == "write":
        try:
            summary = write_contract(a)
        except Refuse as exc:
            print(f"write refused: {exc}", file=sys.stderr)
            return 2
        print(json.dumps(summary))
        return 0
    reason = check_dir(a.report_dir, a.root, a.ledger_dir, a.package, a.source)
    if reason is None:
        print("OK")
        return 0
    print(f"unusable report directory: {reason}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
