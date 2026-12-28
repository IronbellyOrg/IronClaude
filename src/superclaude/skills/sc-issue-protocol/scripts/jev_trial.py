#!/usr/bin/env python3
"""Recorded-only trial: Jev's scores beside the duplicate check (issue 1728).

``/sc:issue --create`` keeps deciding everything. For 20 completed checks of
IronbellyOrg/IronClaude this script also sends Jev the index lines of the existing
issues, holding back secret-like ones, and records what Jev would have picked, or why
the filing was not run. Nothing here writes into the draft folder.

Standard library only. To remove the trial: delete this script, its test, the
``## Jev trial`` section of ``refs/create.md``, its row in ``SKILL.md`` and its
``TARGET = 20`` entry in ``tests/skills/test_decide_pipeline_suite.py``.
"""

from __future__ import annotations

import argparse
import hashlib
import http.client
import ipaddress
import json
import math
import os
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timezone
from functools import partial
from pathlib import Path
from statistics import median
from urllib.parse import urlsplit

try:
    import fcntl
except ImportError:  # no file lock (Windows): nothing is recorded or sent
    fcntl = None

sys.path.insert(0, str(Path(__file__).resolve().parent))

from comment_scan import kinds_found  # noqa: E402
from fetch_candidates import index_line  # noqa: E402
from merge_related_issues import _cells, parse  # noqa: E402
from origin_repo import ClaimError, read_origin  # noqa: E402

REPO = "IronbellyOrg/IronClaude"
ISSUE_URL = f"https://github.com/{REPO}/issues/"
MODEL = "jev-1.14.0"
LIMIT = 0.23
TARGET = 20
GIT_TIMEOUT = 30.0  # seconds
BATCH = 32
FILING_TOKENS = 2_000_000  # coordinator order of 2026-12-24; was 1,000,000
REQUEST_TOKENS = 60_000
QUESTION_TOKENS = 28_000
BYTES_PER_TOKEN = 3.5
USD_PER_MTOK = 0.042
REQUEST_SECONDS = 30
FILING_SECONDS = 300
STALE_SECONDS = 600
LOCK_SECONDS = 2
REPORT_NAME = "comparison.md"
UNKNOWN = "unavailable"  # a value that cannot be known; never 0

# --- the owner confirms these before the switch-on --------------------------------
# The readings are changed here only. counts() can only narrow what counts: the create
# step (refs/create.md) runs "start" after the rulings are joined, so also counting a
# check that stopped earlier needs that step changed too.


def counts(draft: Path) -> bool:
    """Counting rule: only a check whose rulings were joined takes one of the places."""
    return (draft / "related-issues.md").is_file()


COUNTING_LIMIT = "A check that stopped before its rulings were joined is not counted."


# What result means yes, no, or change and retest. The switch-on stores this text and
# the report prints it beside the figures; no code marks a reading as met.
RETEST_LIMITS = (0.15, 0.10)  # the report's table of other limits shows these too
READINGS = (
    "No answer: Jev ran on fewer than 15 filings, or those filings hold fewer than 20 "
    "Duplicate or Overlap rulings.",
    f"Yes: at score limit {LIMIT} no Duplicate is missed and at least 95% of "
    "Overlaps are on Jev's list.",
    f"Change and retest: that holds only at limit {RETEST_LIMITS[0]:.2f} or "
    f"{RETEST_LIMITS[1]:.2f}.",
    "No: otherwise.",
)

# --- end of what the owner confirms ----------------------------------------------

TODAY_FIELDS = (
    "issues",
    "screen_parts",
    "judge_groups",
    "shortlist",
    "duplicate",
    "overlap",
    "characters_handed_over",
    "screen_seconds",
    "judge_seconds",
    "tokens",
    "cost_usd",
)
RULINGS = (("duplicate", "Duplicate"), ("overlap", "Overlap"))  # field, ruling kind
LIMITS_OF_REPORT = (
    "Judges only ruled what today's screen picked, so this report cannot say whether "
    "Jev found anything that screen missed.",
    "Today's tokens and cost are unavailable.",
    "Jev's time is for one-at-a-time sending.",
    "The request form was tested only on issue pairs already seen, not on new filings.",
    "A session that skips the step leaves no trace, so this counts recorded filings "
    "only.",
    COUNTING_LIMIT,
)
JEV_FIELDS = (
    "model",
    "requests_planned",
    "requests_sent",
    "estimated_tokens",
    "input_tokens",
    "output_tokens",
    "cost_usd",
    "seconds",
    "scores",
    "list",
    "withheld",
)

# How Jev is asked may change before the switch-on (issue 1731). Each part has one
# place: the wording is QUESTIONS, the text sent for an issue is entry_text, and the
# score limit of Jev's list is LIMIT.

# name: (question, what "true" means, what "false" means). Copied word for word from
# the study of issue 1104; a test pins them.
QUESTIONS = {
    "shared_work": (
        "Would finishing `existing_issue` also finish part of the work that `new_issue` asks for?",
        "Some of what `new_issue` asks for would then already be done.",
        "All of what `new_issue` asks for would still be left to do.",
    ),
    "same_code": (
        "Would the work in `existing_issue` change a command, file or component that the work in `new_issue` also changes?",
        "Both name, or clearly need to change, one particular command, file or component.",
        "They change different things, or share only general words such as issue, agent, skill, test or docs.",
    ),
    "needs_existing": (
        "Does the work in `new_issue` have to wait for the work in `existing_issue`?",
        "`new_issue` uses something that `existing_issue` has still to build, fix or decide.",
        "`new_issue` can be done today without anything from `existing_issue`.",
    ),
    "needed_by_existing": (
        "Does the work in `existing_issue` have to wait for the work in `new_issue`?",
        "`existing_issue` uses something that `new_issue` has still to build, fix or decide.",
        "`existing_issue` can be done today without anything from `new_issue`.",
    ),
}


def entry_text(record: dict) -> str:
    """The text sent to Jev for one existing issue."""
    return index_line(record)


def _posed(record: dict) -> str:
    """The new issue of the switch-on check: an existing issue's title and body."""
    return f"{record['title']}\n\n{record['body']}"


def secret_like(record: dict) -> bool:
    """True when an issue is held back: its title, its whole body or its sent line
    looks secret-like.

    The line alone is not enough: it cuts the body after 500 characters and lists a
    backticked word bare.
    """
    texts = (record["title"], record["body"], _posed(record), entry_text(record))
    return any(kinds_found(text) for text in texts)


def own_repo() -> bool:
    """True only when ``origin`` is the trial repository."""
    try:
        return read_origin().casefold() == REPO.casefold()
    except ClaimError:
        return False


def repo_records(draft: str | Path) -> list[dict] | None:
    """The fetched issues, or None unless origin and every url are the trial repository.

    A missing or unreadable ``candidates.json`` raises: that is an error, not a
    foreign repository.
    """
    if not own_repo():
        return None
    records = json.loads((Path(draft) / "candidates.json").read_text(encoding="utf-8"))
    prefix = ISSUE_URL.casefold()
    for record in records:
        if not str(record.get("url", "")).casefold().startswith(prefix):
            return None
    return records


def description_body(text: str) -> str:
    """The description without its template heading line."""
    lines = text.strip().splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
    return "\n".join(lines).strip()


def filing_id(text: str) -> str:
    """One filing is one description, whatever its heading or blank lines."""
    plain = " ".join(description_body(text).split())
    return hashlib.sha256(plain.encode("utf-8")).hexdigest()[:16]


def _dumps(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=False).encode("utf-8")


def _question(line: str, name: str) -> dict:
    ask, yes, no = QUESTIONS[name]
    return {
        "type": "noul",
        "instructions": {"existing_issue": line, "question": ask},
        "criteria": {"true": yes, "false": no},
    }


def build_requests(
    new_issue: str, lines: list[tuple[int, str]]
) -> tuple[list[bytes], list[int]]:
    """Request bodies of up to BATCH issues, and the numbers held back as secret-like.

    The state holds the new issue only. Each issue's index line is repeated inside each
    of its four questions, the form measured by the study of issue 1104.
    """
    withheld = sorted(number for number, line in lines if kinds_found(line))
    kept = sorted((n, line) for n, line in lines if n not in set(withheld))
    bodies = []
    for start in range(0, len(kept), BATCH):
        batch = kept[start : start + BATCH]
        state = {"new_issue": new_issue}
        questions = {
            f"i{n}_{name}": _question(line, name)
            for n, line in batch
            for name in QUESTIONS
        }
        bodies.append(_dumps({"model": MODEL, "state": state, "questions": questions}))
    return bodies, withheld


def estimate(size: int) -> int:
    """Estimated input tokens of ``size`` bytes, on the high side."""
    return math.ceil(size / BYTES_PER_TOKEN)


def over_limit(bodies: list[bytes]) -> bool:
    """True when the filing, a request, or state plus one question is too big."""
    total = 0
    for body in bodies:
        total += estimate(len(body))
        data = json.loads(body)
        longest = max(len(_dumps(q)) for q in data["questions"].values())
        if (
            estimate(len(body)) > REQUEST_TOKENS
            or estimate(len(_dumps(data["state"])) + longest) > QUESTION_TOKENS
        ):
            return True
    return total > FILING_TOKENS


# --- the trial folder, the lock and the count -------------------------------------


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


def store_dir() -> Path | None:
    """The trial folder of the main checkout, shared by all its worktrees.

    A missing or hanging ``git`` raises: an unread folder is not an empty trial.
    """
    result = subprocess.run(
        ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=GIT_TIMEOUT,
    )
    common = Path(result.stdout.strip())
    if result.returncode != 0 or common.name != ".git":
        return None
    store = common.parent / ".dev" / "issues" / "1728" / "jev-trial"
    return None if _dev_unfetched(store) else store


@contextmanager
def locked(store: Path):
    """Yield True while the trial lock is held, False if it cannot be had in time."""
    if fcntl is None:
        yield False
        return
    store.mkdir(parents=True, exist_ok=True)
    ignore = store / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n", encoding="utf-8")
    with open(store / "lock", "a", encoding="utf-8") as handle:
        deadline = time.monotonic() + LOCK_SECONDS
        while True:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    yield False
                    return
                time.sleep(0.02)
        yield True  # closing the file releases the lock


def write_json(path: Path, value: object) -> None:
    """Replace ``path`` atomically with an owner-only file."""
    handle, temporary = tempfile.mkstemp(dir=path.parent, suffix=".tmp")  # mode 0600
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            json.dump(value, out, ensure_ascii=False)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def record_path(store: Path, filing: str) -> Path:
    return store / "records" / f"{filing}.json"


def new_record(filing: str, position: int) -> dict:
    """A record with every field present and no figure known yet."""
    return {
        "id": filing,
        "started": time.time(),
        "position": position,
        "today": dict.fromkeys(TODAY_FIELDS, UNKNOWN),
        "jev": {
            "status": "started",
            "reason": None,
            **dict.fromkeys(JEV_FIELDS, UNKNOWN),
        },
    }


def create_record(store: Path, filing: str) -> tuple[str, int | None]:
    """Take one of the TARGET places: ("counted", position), or why not."""
    with locked(store) as held:
        if not held:
            return "skipped", None
        path = record_path(store, filing)
        path.parent.mkdir(mode=0o700, exist_ok=True)
        if path.exists():
            return "already counted", None
        others = list(path.parent.glob("*.json"))
        if len(others) >= TARGET or (store / REPORT_NAME).exists():
            return "full", None
        # A removed record frees its number: take the lowest one no record holds.
        taken = {json.loads(p.read_text(encoding="utf-8"))["position"] for p in others}
        position = min(set(range(1, TARGET + 1)) - taken)
        write_json(path, new_record(filing, position))
        return "counted", position


def _stale(record: dict) -> bool:
    return time.time() - record["started"] > STALE_SECONDS


def read_record(path: Path) -> dict:
    """One record; a sender that never came back reads as not run."""
    record = json.loads(path.read_text(encoding="utf-8"))
    if record["jev"]["status"] == "started" and _stale(record):
        record["jev"].update(status="not_run", reason="did_not_finish")
    return record


def read_records(store: Path) -> list[dict]:
    records = [read_record(path) for path in (store / "records").glob("*.json")]
    return sorted(records, key=lambda record: record["position"])


def update_record(
    store: Path, filing: str, jev: dict, today: dict | None = None
) -> bool:
    """Write into a running record. False once it is finished, stale or reported."""
    with locked(store) as held:
        if not held or (store / REPORT_NAME).exists():
            return False
        path = record_path(store, filing)
        record = json.loads(path.read_text(encoding="utf-8"))
        if record["jev"]["status"] != "started" or _stale(record):
            return False
        record["jev"].update(jev)
        record["today"].update(today or {})
        write_json(path, record)
        return True


# --- the sender: one request at a time, no retry, closed failure reasons ----------

# Where a key may travel unencrypted: private, loopback and Tailscale addresses.
PLAIN_HTTP = [
    ipaddress.ip_network(network)
    for network in (
        "10.0.0.0/8",
        "172.16.0.0/12",
        "192.168.0.0/16",
        "127.0.0.0/8",
        "100.64.0.0/10",
        "::1/128",
        "fc00::/7",
    )
]


def refusal(url: str, key: str) -> str | None:
    """Why nothing may be sent: "no_key", "unsafe_address", or None."""
    if not url or not key:
        return "no_key"
    try:
        parts = urlsplit(url)
        host, _ = parts.hostname, parts.port
        if not host or "@" in parts.netloc or "\\" in parts.netloc:
            return "unsafe_address"
        if parts.scheme == "https":
            return None
        address = ipaddress.ip_address(host)
    except ValueError:
        return "unsafe_address"
    allowed = any(address in network for network in PLAIN_HTTP)
    return None if parts.scheme == "http" and allowed else "unsafe_address"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # never send the key on to another address


def post(url: str, key: str, body: bytes, timeout: float) -> bytes:
    """One POST. ``url`` must have passed ``refusal``."""
    request = urllib.request.Request(
        url,
        data=body,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    handlers = [_NoRedirect]
    if urlsplit(url).scheme == "http":  # a proxy could carry the key outside
        handlers.append(urllib.request.ProxyHandler({}))
    opener = urllib.request.build_opener(*handlers)
    done: list[tuple[bytes | None, Exception | None]] = []

    def exchange() -> None:
        try:
            with opener.open(request, timeout=timeout) as reply:
                raw = reply.read()  # a cut-off body of declared length raises
                coding = reply.headers.get("Transfer-Encoding", "").lower()
                if reply.headers.get("Content-Length") is None and coding != "chunked":
                    # Limit: with no declared length a cut-off body and a complete
                    # but malformed one look the same, so both read as "network".
                    try:
                        json.loads(raw)
                    except ValueError:  # also a cut inside a multi-byte character
                        raise http.client.IncompleteRead(b"") from None
                done.append((raw, None))
        except Exception as error:
            done.append((None, error))

    # The socket timeout restarts with every byte, so the whole exchange gets one
    # clock of its own. A thread given up on dies with the sender's process.
    worker = threading.Thread(target=exchange, daemon=True)
    worker.start()
    worker.join(timeout)
    if not done:
        raise TimeoutError
    raw, error = done[0]
    if error:
        raise error
    return raw


def check_reply(raw: bytes, ids: list[str]) -> tuple[str | None, dict | None, dict]:
    """(failure reason, token counts, score by question id); usage is read first."""
    try:
        reply = json.loads(raw)
        usage = reply["usage"]
        tokens = {name: usage[name] for name in ("input_tokens", "output_tokens")}
        if any(type(count) is not int or count < 0 for count in tokens.values()):
            return "bad_reply", None, {}
    except (ValueError, KeyError, TypeError):
        return "bad_reply", None, {}
    try:
        if reply["model"] != MODEL:
            return "bad_reply", tokens, {}
        scores = {qid: reply["answers"][qid]["noul"] for qid in ids}
    except (KeyError, TypeError):
        return "bad_reply", tokens, {}
    if any(type(v) not in (int, float) or not 0 <= v <= 1 for v in scores.values()):
        return "bad_reply", tokens, {}
    return None, tokens, scores


def _reason(error: Exception) -> str:
    """A closed reason; the message of an error is never kept."""
    if isinstance(error, urllib.error.HTTPError):
        return f"http_{error.code}"
    if isinstance(error, urllib.error.URLError):
        return "timeout" if isinstance(error.reason, TimeoutError) else "network"
    if isinstance(error, TimeoutError):
        return "timeout"
    if isinstance(error, (OSError, http.client.HTTPException)):
        return "network"
    return f"error_{type(error).__name__}"


def not_sent(reason: str) -> dict:
    """The result of a filing that sent nothing."""
    return {"status": "not_run", "reason": reason, "requests_sent": 0}


def read_config(store: Path) -> dict:
    """The settings the switch-on saved; empty when there are none to read."""
    try:
        config = json.loads((store / "config.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return config if isinstance(config, dict) else {}


def saved_limit(config: dict) -> float:
    """The score limit the switch-on saved; the code's limit if that is unusable."""
    limit = config.get("limit")
    return limit if _number(limit) and 0 <= limit <= 1 else LIMIT


def send_all(bodies: list[bytes], send, limit: float = LIMIT) -> dict:
    """Send the bodies in turn with ``send(body, timeout)``; stop at the first failure.

    Returns the ``jev`` fields of a record. What cannot be known stays UNKNOWN.
    """
    start = time.monotonic()
    reason, sent, model = None, 0, UNKNOWN
    totals: dict[str, int] = {}
    scores: dict[str, dict] = {}
    for body in bodies:
        left = FILING_SECONDS - (time.monotonic() - start)
        if left <= 0:
            reason = "timeout"
            break
        try:
            ids = list(json.loads(body)["questions"])
            sent += 1
            reason, tokens, answers = check_reply(
                send(body, min(REQUEST_SECONDS, left)), ids
            )
        except Exception as error:  # every failure ends the filing
            reason, tokens, answers = _reason(error), None, {}
        for name, count in (tokens or {}).items():
            totals[name] = totals.get(name, 0) + count
        if reason:
            break
        model = MODEL
        for qid, score in answers.items():
            number, name = qid[1:].split("_", 1)
            scores.setdefault(number, {})[name] = score
    result = {
        "status": "not_run" if reason else "ok",
        "reason": reason,
        "model": model,
        "requests_sent": sent,
        "input_tokens": totals.get("input_tokens", UNKNOWN),
        "output_tokens": totals.get("output_tokens", UNKNOWN),
        "cost_usd": UNKNOWN,
        "seconds": round(time.monotonic() - start, 3) if sent else UNKNOWN,
        "scores": UNKNOWN,
        "list": UNKNOWN,
    }
    if "input_tokens" in totals:
        result["cost_usd"] = totals["input_tokens"] * USD_PER_MTOK / 1_000_000
    if not reason:
        result["scores"] = {n: [s[q] for q in QUESTIONS] for n, s in scores.items()}
        result["list"] = sorted(
            int(n) for n, s in scores.items() if max(s.values()) >= limit
        )
    return result


def finish_check(store: Path, result: dict) -> None:
    """Save the switch-on check's result, unless it was given up as too old."""
    with locked(store) as held:
        if not held:
            return
        path = store / "check.json"
        check = json.loads(path.read_text(encoding="utf-8"))
        if check["status"] != "pending" or _stale(check):
            return
        reason = result["reason"]
        if not reason:  # the posed issue must rank itself among the top three
            which = list(QUESTIONS).index("shared_work")
            own = result["scores"][str(check["own_number"])][which]
            if sum(s[which] > own for s in result["scores"].values()) > 2:
                reason = "wrong_ranking"
        check["status"] = "failed" if reason else "passed"
        check["reason"] = reason
        check["usage"] = {
            name: result.get(name, UNKNOWN)
            for name in ("input_tokens", "output_tokens")
        }
        write_json(path, check)


def run_job(job: dict) -> None:
    """One job of the ``send`` command: a filing's requests, or the switch-on check."""
    store = Path(job["store"])
    url, key = (os.environ.get(n, "") for n in ("JEV_API_URL", "JEV_API_KEY"))
    try:
        reason = refusal(url, key)
        if reason:
            result = not_sent(reason)
        else:
            bodies = [body.encode("utf-8") for body in job["bodies"]]
            limit = saved_limit(read_config(store))  # the check has no settings yet
            result = send_all(bodies, partial(post, url, key), limit)
    except Exception as error:
        result = not_sent(f"error_{type(error).__name__}")
    if job.get("check"):
        finish_check(store, result)
    else:
        update_record(store, job["filing"], result)
        maybe_report(store)  # the sender that finishes the last filing reports


def _send(_args) -> int:
    try:
        run_job(json.load(sys.stdin))
    except Exception:  # no output: the record then reads as did_not_finish
        pass
    return 0


# --- today's figures and the one report -------------------------------------------


def _elapsed(before: list[Path], after: Path) -> float | str:
    """Seconds from the newest of ``before`` to ``after``, by file time."""
    seconds = after.stat().st_mtime - max(path.stat().st_mtime for path in before)
    return round(seconds, 3) if seconds >= 0 else UNKNOWN


def today(draft: str | Path) -> dict:
    """What today's check of this draft folder shows. Reads only."""
    draft = Path(draft)
    figures: dict = dict.fromkeys(TODAY_FIELDS, UNKNOWN)
    candidates = draft / "candidates.json"
    if candidates.is_file():
        figures["issues"] = len(json.loads(candidates.read_text(encoding="utf-8")))
    indexes = list(draft.glob("index-*.txt"))
    groups = list(draft.glob("group-*.md"))
    if indexes:
        figures["screen_parts"] = len(indexes)
        figures["characters_handed_over"] = sum(
            len(path.read_text(encoding="utf-8")) for path in indexes + groups
        )
    shortlist = draft / "shortlist.json"
    if shortlist.is_file():
        flagged = json.loads(shortlist.read_text(encoding="utf-8"))
        figures["shortlist"] = sorted(int(record["number"]) for record in flagged)
        figures["judge_groups"] = len(groups)
        if indexes:
            figures["screen_seconds"] = _elapsed(indexes, shortlist)
    related = draft / "related-issues.md"
    if related.is_file():
        rows = [_cells(row) for row in parse(related.read_text(encoding="utf-8"))[0]]
        for field, kind in RULINGS:
            figures[field] = sorted(
                int(cells[0].lstrip("#"))
                for cells in rows
                if len(cells) > 1 and cells[1] == kind
            )
        if shortlist.is_file():
            figures["judge_seconds"] = _elapsed([shortlist], related)
    return figures


def _number(value: object) -> bool:
    return type(value) in (int, float)


def _text(value: object, spec: str = "") -> str:
    return format(value, spec) if _number(value) else UNKNOWN


def _size(value: object) -> int | str:
    return len(value) if isinstance(value, list) else UNKNOWN


def _spread(values: list, spec: str = "g") -> str:
    known = [value for value in values if _number(value)]
    if not known:
        return UNKNOWN
    return (
        f"median {format(median(known), spec)}, smallest {format(min(known), spec)}, "
        f"largest {format(max(known), spec)}"
    )


def _targets(record: dict) -> tuple[list, list]:
    """This filing's Duplicate and Overlap rulings: counted, and withheld from Jev."""
    withheld = record["jev"]["withheld"]
    held = set(withheld) if isinstance(withheld, list) else set()
    counted, left_out = [], []
    for field, kind in RULINGS:
        values = record["today"][field]
        for number in values if isinstance(values, list) else []:
            (left_out if number in held else counted).append((kind, number))
    return counted, left_out


def _listed(record: dict, limit: float) -> set[int]:
    scores = record["jev"]["scores"]
    return {int(number) for number, s in scores.items() if max(s) >= limit}


def _share(found: int, total: int) -> str:
    return f"{found} of {total}" if total else "cannot be judged"


def _coverage(usable: list[dict], limit: float) -> dict[str, str]:
    """Duplicate, Overlap and total coverage over the filings where Jev ran."""
    found = dict.fromkeys([kind for _, kind in RULINGS], 0)
    total = dict(found)
    for record in usable:
        listed = _listed(record, limit)
        for kind, number in _targets(record)[0]:
            total[kind] += 1
            found[kind] += number in listed
    shares = {kind: _share(found[kind], total[kind]) for kind in found}
    shares["total"] = _share(sum(found.values()), sum(total.values()))
    return shares


def _miss(record: dict, kind: str, number: int) -> str:
    """One ruled issue Jev left off its list, with its best score and rank."""
    scores = record["jev"]["scores"]
    lead = f"- filing {record['position']}: #{number} ({kind}), "
    if str(number) not in scores:
        return lead + "not scored"
    best = max(scores[str(number)])
    rank = 1 + sum(max(s) > best for s in scores.values())
    return lead + f"highest score {best:g}, rank {rank} of {len(scores)}"


def _row(record: dict, limit: float = LIMIT) -> str:
    jev, seen = record["jev"], record["today"]
    status = "ok" if jev["status"] == "ok" else f"not run: {jev['reason']}"
    coverage = "not counted"
    if jev["status"] == "ok":
        coverage = _coverage([record], limit)["total"]
    cells = (
        record["position"],
        status,
        _size(jev["list"]),
        _size(seen["shortlist"]),
        _text(seen["issues"]),
        coverage,
        _text(jev["seconds"], ".1f"),
        _text(seen["screen_seconds"], ".0f"),
        _text(seen["judge_seconds"], ".0f"),
        _text(jev["input_tokens"]),
        _text(jev["output_tokens"]),
        _text(jev["cost_usd"], ".4f"),
    )
    return "| " + " | ".join(str(cell) for cell in cells) + " |"


def _total(records: list[dict], field: str, spec: str = "") -> str:
    """The sum over every filing holding the figure; a failed filing's is partial."""
    known = [r["jev"] for r in records if _number(r["jev"][field])]
    if not known:
        return UNKNOWN
    total, of = format(sum(jev[field] for jev in known), spec), len(records)
    part = sum(jev["status"] != "ok" for jev in known)  # not ok: no later figures
    if not part:
        return f"{total} (known for {len(known)} of {of})"
    return f"at least {total} (complete for {len(known) - part} of {of}, partial for {part})"


def _date(stamp: float) -> str:
    return datetime.fromtimestamp(stamp, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def report_text(records: list[dict], config: dict) -> str:
    """The report: figures beside the stored readings, with no verdict."""
    usable = [r for r in records if r["jev"]["status"] == "ok"]
    reasons = Counter(r["jev"]["reason"] for r in records if r not in usable)
    saved = saved_limit(config)
    shares = _coverage(usable, saved)
    left_out = [
        f"- filing {r['position']}: #{number} ({kind})"
        for r in usable
        for kind, number in _targets(r)[1]
    ]
    misses = [
        _miss(r, kind, number)
        for r in usable
        for kind, number in _targets(r)[0]
        if number not in _listed(r, saved)
    ]
    look_back = []
    for limit in sorted({*RETEST_LIMITS, saved, 0.35}):
        at = _coverage(usable, limit)
        lengths = [len(_listed(r, limit)) for r in usable]
        look_back.append(
            f"| {limit:g} | {at['Duplicate']} | {at['Overlap']} | {at['total']} "
            f"| {_spread(lengths)} |"
        )
    times = (
        ("Jev", "jev", "seconds"),
        ("Today's screen", "today", "screen_seconds"),
        ("Today's judges", "today", "judge_seconds"),
    )
    lines = [
        "# Jev beside the duplicate check (issue 1728)",
        "",
        "## In plain words",
        "",
        "Background: for 20 filings an outside scoring model, Jev, was to score every "
        "issue sent to it beside today's duplicate check; how many filings it ran on "
        "is given below. Nothing it said was used.",
        "What each answer does: yes, no, or change and retest. The owner alone decides; "
        "this report switches nothing over.",
        "Risks: few usable filings make any reading weak; see the limits at the end.",
        "",
        "## Filings and settings",
        "",
        f"- Dates: {_date(min(r['started'] for r in records))} to "
        f"{_date(max(r['started'] for r in records))}",
        f"- Settings: model {config.get('model', UNKNOWN)}, score limit "
        f"{saved}, {config.get('target', UNKNOWN)} filings",
        f"- Usable filings (Jev ran): {len(usable)} of {len(records)}",
        "- Not run, by reason: "
        + (", ".join(f"{k} {n}" for k, n in sorted(reasons.items())) or "none"),
        "",
        "## Proposed readings (stored at the switch-on; none is marked as met)",
        "",
        *[f"- {reading}" for reading in config.get("readings", [UNKNOWN])],
        "",
        "## Coverage",
        "",
        "Rules: coverage counts only filings where Jev ran, and of those every "
        "Duplicate and Overlap ruling whose issue was sent. Ruled issues held back "
        "as secret-like are listed apart and left out.",
        "",
        f"- Duplicate rulings on Jev's list: {shares['Duplicate']}",
        f"- Overlap rulings on Jev's list: {shares['Overlap']}",
        f"- Total: {shares['total']}",
        "",
        "Ruled but held back from Jev:",
        *(left_out or ["- none"]),
        "",
        "Every miss:",
        *(misses or ["- none"]),
        "",
        "## Every filing",
        "",
        "| Filing | Status | Jev list | Today's list | Issues read | Coverage "
        "| Jev s | Screen s | Judge s | Jev input tokens | Jev output tokens "
        "| Jev cost USD |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
        *[_row(r, saved) for r in records],
        "",
        "## Totals",
        "",
        "List lengths and times are over the filings where Jev ran.",
        f"- Jev list length: {_spread([len(r['jev']['list']) for r in usable])}",
        "- Today's shortlist length: "
        f"{_spread([_size(r['today']['shortlist']) for r in usable])}",
        *[
            f"- {name} seconds: median "
            f"{_text(_median([r[part][field] for r in usable]), '.1f')}"
            for name, part, field in times
        ],
        f"- Jev input tokens, all filings: {_total(records, 'input_tokens')}",
        f"- Jev output tokens, all filings: {_total(records, 'output_tokens')}",
        f"- Jev cost USD (list price), all filings: {_total(records, 'cost_usd', '.4f')}",
        "- Today's tokens and cost: unavailable",
        "",
        "## Other score limits (looked at afterwards, not a test)",
        "",
        "| Limit | Duplicate | Overlap | Total | Jev list length |",
        "|---|---|---|---|---|",
        *look_back,
        "",
        "## Limits of this report",
        "",
        *[f"- {sentence}" for sentence in LIMITS_OF_REPORT],
        "",
        "Stored scores let another score limit be tried with no new calls.",
        "",
    ]
    return "\n".join(lines)


def _median(values: list) -> float | str:
    known = [value for value in values if _number(value)]
    return median(known) if known else UNKNOWN


def maybe_report(store: Path) -> bool:
    """Write the report once TARGET records exist and none is running. True if there."""
    target = store / REPORT_NAME
    if target.exists():
        return True
    records = read_records(store)
    if len(records) < TARGET or any(r["jev"]["status"] == "started" for r in records):
        return False
    handle, temporary = tempfile.mkstemp(dir=store, suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            out.write(report_text(records, read_config(store)))
        os.link(temporary, target)  # atomic; fails if another writer was first
    except FileExistsError:
        pass
    finally:
        Path(temporary).unlink(missing_ok=True)
    return True


def _report(_args) -> int:
    try:
        store = store_dir()
        if store is None:
            print(f"0 of {TARGET} recorded, 0 still running")
        elif maybe_report(store):
            print(store / REPORT_NAME)
        else:
            records = read_records(store)
            running = sum(r["jev"]["status"] == "started" for r in records)
            print(f"{len(records)} of {TARGET} recorded, {running} still running")
    except Exception as error:  # the message could quote a stored file
        print(f"report failed: error_{type(error).__name__}")
        return 1
    return 0


# --- the command run during a filing ----------------------------------------------


def launch(job: dict) -> None:
    """Hand one job to a sender of its own session; do not wait for it."""
    sender = subprocess.Popen(
        [sys.executable, str(Path(__file__).resolve()), "send"],
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    sender.stdin.write(json.dumps(job).encode("utf-8"))
    sender.stdin.close()


def _fill_and_send(
    store: Path, filing: str, draft: Path, text: str
) -> tuple[str | None, bool]:
    """Fill the new record and send, or record why not: (that reason, it was saved)."""
    records = repo_records(draft)
    if records is None:  # another project's filing is not counted
        with locked(store):
            record_path(store, filing).unlink(missing_ok=True)
        return "foreign", True
    figures = today(draft)
    new_issue = description_body(text)
    held = {record["number"] for record in records if secret_like(record)}
    bodies, _ = build_requests(
        new_issue,
        [(r["number"], entry_text(r)) for r in records if r["number"] not in held],
    )
    fields = {
        "requests_planned": len(bodies),
        "estimated_tokens": sum(estimate(len(body)) for body in bodies),
        "withheld": sorted(held),
    }
    if kinds_found(new_issue):
        reason = "secret_in_description"
    elif not bodies:  # every issue held back, or none: not a run Jev could be judged on
        reason = "nothing_to_send"
    elif over_limit(bodies):
        reason = "over_token_limit"
    else:
        key = os.environ.get("JEV_API_KEY", "")
        reason = refusal(os.environ.get("JEV_API_URL", ""), key)
    if not reason and not update_record(store, filing, fields, figures):
        # Today's figures were not saved (a busy lock): the sender's later save
        # carries none of them, so nothing is sent. One more try to say why.
        reason = "not_saved"
    if reason:
        saved = update_record(store, filing, {**fields, **not_sent(reason)}, figures)
        return reason, saved
    decoded = [body.decode("utf-8") for body in bodies]
    launch({"store": str(store), "filing": filing, "bodies": decoded})
    return None, True


def start(draft: Path) -> str:
    """The one line of the ``start`` command."""
    store = store_dir()
    if store is None or not (store / "config.json").is_file():
        return "jev trial: off"
    maybe_report(store)  # write a report that is due and missing
    if not own_repo() or not counts(draft):
        return "skipped"
    text = (draft / "description.md").read_text(encoding="utf-8")
    filing = filing_id(text)
    outcome, position = create_record(store, filing)
    if outcome == "full" and maybe_report(store):
        return f"full; report: {store / REPORT_NAME}"
    if outcome != "counted":
        return outcome
    # From here on the filing holds a place, so the line always names it.
    try:
        reason, saved = _fill_and_send(store, filing, draft, text)
    except Exception as error:
        reason = f"error_{type(error).__name__}"
        try:
            saved = update_record(store, filing, not_sent(reason))
        except Exception:  # the record then reads as did_not_finish
            saved = False
    if reason == "foreign":
        return "skipped"
    line = f"filing {position} of {TARGET}"
    own = f"; this one not run: {reason}" if reason else ""
    if not saved:  # the record still reads started: a count would leave it out
        return f"{line}{own}; not recorded"
    try:
        not_run = sum(r["jev"]["status"] == "not_run" for r in read_records(store))
        line, own = f"{line}, {not_run} not run{own}", ""
        if maybe_report(store):
            line += f"; report: {store / REPORT_NAME}"
    except Exception as error:  # the message could quote a stored file
        line += f"{own}; count unavailable: error_{type(error).__name__}"
    return line


def _start(args) -> int:
    try:
        line = start(Path(args.draft))
    except Exception:  # a filing is never disturbed
        line = "skipped"
    print(line)
    return 0


# --- the switch-on, in two calls --------------------------------------------------


def _set_up(store: Path) -> bool:
    """A trial, a check or a record already exists."""
    return (
        (store / "config.json").exists()
        or (store / "check.json").exists()
        or any((store / "records").glob("*.json"))
    )


def _was_on(store: Path) -> bool:
    """Signs that the trial was on before: settings moved aside, a record, the report.

    shortcut: settings moved to a name not starting with config.json, with no record
    yet, leave no sign; only a check an earlier version left passed can meet that.
    """
    return (
        any(path.name != "config.json" for path in store.glob("config.json*"))
        or any((store / "records").glob("*.json"))
        or (store / REPORT_NAME).exists()
    )


def begin_check(draft: Path) -> str:
    """Send the one check request. Returns "check started" or "refused: <reason>"."""
    store = store_dir()
    if store is None:
        return "refused: no_main_checkout"
    if _set_up(store):
        return "refused: already_set_up"
    key = os.environ.get("JEV_API_KEY", "")
    reason = refusal(os.environ.get("JEV_API_URL", ""), key)
    if reason:
        return f"refused: {reason}"
    records = repo_records(draft)
    if records is None:
        return "refused: wrong_repository"
    clean = [record for record in records if not secret_like(record)]
    chosen = sorted(clean, key=lambda record: record["number"])[-BATCH:]
    if len(chosen) < BATCH:
        return "refused: too_few_issues"
    own = chosen[-1]
    bodies, _ = build_requests(
        _posed(own), [(record["number"], entry_text(record)) for record in chosen]
    )
    if over_limit(bodies):
        return "refused: over_token_limit"
    with locked(store) as held:
        if not held:
            return "refused: locked"
        if _set_up(store):
            return "refused: already_set_up"
        check = {
            "status": "pending",
            "reason": None,
            "started": time.time(),
            "own_number": own["number"],
            "usage": {},
        }
        write_json(store / "check.json", check)
    decoded = [body.decode("utf-8") for body in bodies]
    launch({"store": str(store), "check": True, "bodies": decoded})
    return "check started"


def read_check() -> str:
    """The second call: switch the trial on only after a passed check."""
    store = store_dir()
    if store is None:
        return "refused: no_main_checkout"
    if (store / "config.json").exists():
        return "trial on"
    path = store / "check.json"
    if not path.is_file():
        return "check failed: no_check"
    with locked(store) as held:
        if not held:
            return "check still running"
        check = json.loads(path.read_text(encoding="utf-8"))
        if check["status"] == "pending":
            if not _stale(check):
                return "check still running"
            check.update(status="failed", reason="did_not_finish")
            write_json(path, check)
        if check["status"] == "passed" and _was_on(store):
            check["status"] = "used"  # an earlier version switched on without the mark
            write_json(path, check)
        if check["status"] == "used":  # switched on once; the settings were moved away
            return "refused: trial_paused"
        if check["status"] != "passed":
            return f"check failed: {check['reason']}"
        config = {
            "model": MODEL,
            "limit": LIMIT,
            "target": TARGET,
            "armed": time.time(),
            "readings": list(READINGS),
        }
        # A passed check switches the trial on once. The mark leads, so a crash
        # between the two writes leaves a refused switch-on, never a second one.
        check["status"] = "used"
        write_json(path, check)
        write_json(store / "config.json", config)
    return "trial on"


def _arm(args) -> int:
    try:
        if args.draft is None:
            line = read_check()
        elif args.draft.strip():
            line = begin_check(Path(args.draft))
        else:  # an option given empty is a broken first call, never the second
            line = "refused: no_draft"
    except Exception as error:  # the message could quote a file or a reply
        line = f"refused: error_{type(error).__name__}"
    print(line)
    return 0 if line in ("check started", "check still running", "trial on") else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("start", help="record one duplicate check").add_argument(
        "--draft", required=True, help="the draft folder of the filing"
    )
    commands.add_parser("arm", help="switch the trial on, in two calls").add_argument(
        "--draft", help="first call: a folder filled by fetch_candidates.py"
    )
    commands.add_parser("send", help="internal: run one job read from stdin")
    commands.add_parser("report", help="print the report path, or the count so far")
    args = parser.parse_args(argv)
    handlers = {"start": _start, "arm": _arm, "send": _send, "report": _report}
    return handlers[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
