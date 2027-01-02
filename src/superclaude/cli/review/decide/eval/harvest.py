"""Harvest of eligible past decisions, the issue 409 matcher and the seeded draw (CORE layer).

Requirements: section 4.1 to 4.3 (FR-A-020 to FR-A-026), FR-A-032, FR-A-035.

`eval harvest --out <pool.jsonl>` scans four read-only sources:

- S1 session transcripts (two folder patterns, main checkout and worktree sessions),
- S2 decision records and S3 the owner memory folder (file names only, never opened:
  they are pointers and never make a candidate),
- S4 owner issue comments, read with `gh api` against `IronbellyOrg/IronClaude` only,
  through `_proc.run_readonly`.

Text is read in memory to judge eligibility (E1 to E13) and is never written: a row of
`pool.jsonl` holds references (`POOL_KEYS`) only. Eligible candidates go to `pool.jsonl`,
every exclusion to `excluded.jsonl` beside it. `eval select` (`select_main`) is the
seeded, quota-bound draw that reads `pool.jsonl` and writes `selection.json`.

This module reads no key files (`cases.KEY_OPENERS` is not touched) and holds no
model-input function.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import _proc, cases

REPO = "IronbellyOrg/IronClaude"
# The owner's GitHub login: an explicit run input (`--owner-login`); the default is the
# login named in the repository's own decision records. A login alone proves nothing
# (an agent can post under it), so S4 answers also pass the E9 agent-marker check.
DEFAULT_OWNER_LOGIN = "ironbelly"
S1_PATTERNS = (
    "-home-coder-workspaces-IronClaude*/*.jsonl",
    "-home-coder-workspaces-worktrees-IronClaude-*/*.jsonl",
)
DEFAULT_409 = (
    ".dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/"
    "open-decisions.md"
)
S2_GLOB = ".dev/**/owner-questions*.md"
N = 30
CONTEXT_LIMIT_BYTES = 120 * 1024
# Caps and floors of FR-A-024.
CAP_BINARY, CAP_SESSION, CAP_WEEK, CAP_DOMAIN, CAP_ISSUE = 12, 3, 6, 10, 2
FLOOR_MULTI, FLOOR_OVERRIDE = 10, 6
SELECTION_SCHEMA = "decide-eval-selection/1"

POOL_KEYS = frozenset(
    {
        "id",
        "source",
        "session",
        "ask_ref",
        "answer_ref",
        "decision_index",
        "ask_at",
        "answer_at",
        "issue",
        "strata",
    }
)
STRATA_KEYS = frozenset({"option_count", "binary", "override", "domain", "week"})
# Which failing rule is logged when several fail (the others stay in `rules`).
RULE_PRIORITY = (
    "E1", "E2", "E5", "E13", "E8", "E9", "E6", "E10", "E7", "E3", "E4", "E11", "E12",
)  # fmt: skip


class HarvestError(Exception):
    """A named harvest problem; `code` is printed on exit 1."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


# ---------------------------------------------------------------- small text helpers


def _norm(text: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


_DN_RE = cases.DECISION_RE  # moved to cases: build_case reads clicked answers the same way
_OPT_RE = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*\*)?"
    r"(?:\(?(?:option\s+)?([A-Za-z]|\d{1,2})[).:]|option\s+([A-Za-z]|\d{1,2})\s*[:.)-])"
    r"\s*(?:\*\*)?\s*(\S.*)$",
    re.IGNORECASE,
)
_YN_RE = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*\*)?(yes|no)"
    r"(?:\s*:\s*(?:\*\*)?|\*\*\s*:?|\s+-\s+)\s*(\S.*)$",
    re.IGNORECASE,
)
_YN_LEAD_RE = re.compile(r"(?i)^\s*(yes|no|y|n)\b\s*(?:[.,:;!)\u2014-]|$)")
_TAG_RE = re.compile(r"(?i)\s*\(recommended\)")
_REC_RE = re.compile(
    r"(?i)\brecommend(?:s|ed|ation)?\b[^.\n]{0,20}?\boption\s+\(?([A-Za-z]|\d{1,2})\b"
)
_LEAD_RE = re.compile(
    r"(?i)^\s*(?:option\s+)?\(?([A-Za-z]|\d{1,2})\)?\s*(?:[.,:;!)\u2014-]|$)"
)
_ISSUE_RE = re.compile(r"(?i)(?:#|\bissues?\s+)(\d{2,5})\b")


def _label_index(label: str) -> int:
    """Index of an option label (one letter or one or two digits), else -1.

    Never raises: transcript text is arbitrary, so a label that is not one of those
    forms must be skipped by the caller, not crash the harvest.
    """
    if re.fullmatch(r"\d{1,2}", label):
        return int(label) - 1
    if re.fullmatch(r"[A-Za-z]", label):
        return ord(label.lower()) - ord("a")
    return -1


def _yes_no_options(body: str) -> tuple[list[str], int | None] | None:
    """A yes/no ask: one `Yes: ..` line followed by one `No: ..` line, in that order.

    The options keep their `Yes:` and `No:` prefix so `map_answer` can read a leading
    yes or no as the label. Returns None unless there is exactly one of each.
    """
    found: list[tuple[str, str]] = []
    for line in body.splitlines():
        m = _YN_RE.match(line)
        if m:
            found.append((m.group(1).capitalize(), m.group(2).strip(" *")))
    if [w for w, _ in found] != ["Yes", "No"]:
        return None
    recommended = next((i for i, (_, t) in enumerate(found) if _TAG_RE.search(t)), None)
    return [f"{w}: {_TAG_RE.sub('', t).strip()}" for w, t in found], recommended


def parse_options(text: str) -> tuple[list[str], int | None]:
    """Options of a text ask (first run `A) ..`, `1. ..`) and the recommended index."""
    marker = _DN_RE.search(text)
    body = text[marker.start() :] if marker else text
    runs: list[tuple[list[str], int | None]] = []
    run: list[str] = []
    run_rec: int | None = None
    for line in body.splitlines():
        m = _OPT_RE.match(line)
        if not m:
            continue
        idx = _label_index(m.group(1) or m.group(2) or "")
        if idx < 0:
            continue
        if idx == 0 and run:
            runs.append((run, run_rec))
            run, run_rec = [], None
        if idx != len(run):
            continue
        if _TAG_RE.search(m.group(3)):
            run_rec = idx
        run.append(_TAG_RE.sub("", m.group(3)).strip(" *"))
    if run:
        runs.append((run, run_rec))
    options, recommended = next(
        (r for r in runs if len(r[0]) >= 2), runs[0] if runs else ([], None)
    )
    if len(options) < 2:
        yes_no = _yes_no_options(body)
        if yes_no:
            options, recommended = yes_no
    rec_match = _REC_RE.search(body)
    if rec_match and recommended is None:
        recommended = _label_index(rec_match.group(1))
    if recommended is not None and recommended >= len(options):
        recommended = None
    return options, recommended


def map_answer(answer: str, options: list[str]) -> int | None:
    """Index of the one option the answer names, or None (off-list or ambiguous)."""
    texts = [_norm(t) for t in options]
    flat = _norm(answer)
    if flat and texts.count(flat) == 1:
        return texts.index(flat)
    lead = _LEAD_RE.match(answer)
    by_label = _label_index(lead.group(1)) if lead else None
    yn = _YN_LEAD_RE.match(answer)
    if yn and len(options) == 2 and options[0].startswith("Yes: ") and (
        options[1].startswith("No: ")
    ):
        by_label = 0 if yn.group(1).lower() in ("yes", "y") else 1
    if by_label is not None and by_label >= len(options):
        by_label = None
    hits = [
        i
        for i, t in enumerate(texts)
        if len(t) >= 3 and re.search(rf"\b{re.escape(t)}\b", flat)
    ]
    hits = [i for i in hits if not any(j != i and texts[i] in texts[j] for j in hits)]
    if by_label is not None:
        return by_label if not hits or by_label in hits else None
    return hits[0] if len(hits) == 1 else None


_DOMAIN_WORDS = (
    ("models", r"\b(model|opus|sonnet|haiku|tier|alias|llm)s?\b"),
    ("release", r"\b(release|version|changelog|publish|tag)s?\b"),
    ("orchestration", r"\b(orchestrat\w*|coordinator|worker|worktree|watcher|dispatch)s?\b"),
    ("tooling", r"\b(cli|tool|hook|lint|command|skill|script|test)s?\b"),
    ("process", r"\b(process|workflow|policy|rule|plan|review|issue|pr)s?\b"),
)  # fmt: skip


def classify_domain(text: str) -> str:
    for name, pattern in _DOMAIN_WORDS:
        if re.search(pattern, text, re.IGNORECASE):
            return name
    return "other"


# ---------------------------------------------------------------- eligibility patterns

_DECIDE_RE = re.compile(
    r"(?i)(/sc:decide|sc-decide|decide[-_ ]eval|decide[-_ ]request|decide[-_ ]result"
    r"|owner30|\bdecide (?:eval|track|command|pipeline|baseline)"
    r"|(?:#|\bissues?\s+)917\b)"
)
_BARE = frozenset(
    {
        "yes", "y", "ok", "okay", "go", "go ahead", "approved", "approve", "proceed",
        "stop", "no", "sure", "do it", "lgtm", "yep", "agreed", "accepted", "fine",
        "default", "recommended", "the default", "go with the recommendation",
        "go with the default", "go with recommended", "do the recommended",
        "looks good",
    }
)  # fmt: skip
_DEFER_STRONG_RE = re.compile(
    r"(?i)\b(you decide|you choose|you pick|your call|up to you|ask me again"
    r"|ask me later|not now|defer(?:red)?)\b"
)
_LATER_RE = re.compile(r"(?i)\blater\b")
_CHAT_ONLY_RE = re.compile(
    r"(?i)\b(as i (?:said|mentioned|told)|i (?:told|mentioned) you"
    r"|on the (?:dashboard|other terminal|other screen)"
    r"|in (?:the |an? )?(?:other|another) (?:terminal|session|chat))\b"
)
_MACHINE_PREFIXES = (
    "<task-notification", "<system-reminder", "<command-name", "<command-message",
    "<local-command", "[Request interrupted", "Caveat:",
)  # fmt: skip
_DELEGATED_RE = re.compile(
    r"(?i)\b(delegated authority|under (?:the )?(?:standing|delegated) "
    r"(?:rule|authority)|(?:coordinator|agent) (?:ruled|decided|approved|answered)"
    r"|ruling:)"
)
_RELAY_RE = re.compile(
    r"(?i)\b(?:the )?(?:owner|he|she)\s+(?:said|answered|wrote|replied|ruled|approved|chose)\b"
)
_QUOTE_RE = re.compile(r"[\"\u201c\u201d]|(?m:^>)")
_AGENT_COMMENT_RE = re.compile(
    r"(?i)(generated with \[?claude code|co-authored-by|\U0001f916|<!-- sc:"
    r"|posted by (?:the )?(?:coordinator|agent))"
)


# ---------------------------------------------------------------- candidates


@dataclass
class Cand:
    source: str  # "S1" or "S4"
    session: str  # transcript path or "issue <N>"
    ask_ref: str
    answer_ref: str
    index: int
    ask_at: str | None
    answer_at: str | None
    question: str
    options: list[str]
    recommended: int | None
    answer: str
    context_bytes: int
    other_before: bool
    answer_kind: str  # typed | selection | machine | comment | agent-comment
    issue: int | None
    superseded: bool = False
    partial: bool = False
    rules: list[str] = field(default_factory=list)
    matched_409: str | None = None
    duplicate_of: str | None = None

    @property
    def cid(self) -> str:
        raw = f"{self.source}|{self.session}|{self.ask_ref}|{self.index}"
        return "d" + hashlib.sha256(raw.encode("utf-8")).hexdigest()[:10]

    @property
    def dedup_key(self) -> str:
        words = _norm(self.question)[:400] + "|" + "|".join(_norm(o) for o in self.options)
        return hashlib.sha256(words.encode("utf-8")).hexdigest()

    def sort_key(self) -> tuple[str, str, int, str]:
        return (self.ask_at or "", self.ask_ref, self.index, self.source)


def _utc(value: Any) -> tuple[str | None, datetime | None]:
    try:
        moment = cases.parse_iso(value)
    except cases.CaseError:
        return None, None
    return cases.format_utc(moment), moment


_result_text = cases.result_text  # moved to cases, see `_DN_RE`
_PAIR_RE = cases.PAIR_RE


def _asks_in(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """The asks of one assistant entry: a DECISION NEEDED text or AskUserQuestion calls."""
    asks: list[dict[str, Any]] = []
    text = cases.entry_text(entry)
    if _DN_RE.search(text):
        options, rec = parse_options(text)
        asks.append(
            {"question": text[_DN_RE.search(text).start() :], "options": options,
             "recommended": rec, "tool_id": None}
        )  # fmt: skip
    for block in cases.content_blocks(entry):
        if not (isinstance(block, dict) and block.get("type") == "tool_use"):
            continue
        if block.get("name") != "AskUserQuestion":
            continue
        for q in cases.as_list(cases.as_dict(block.get("input")).get("questions")):
            if not isinstance(q, dict):
                continue
            raw = [o for o in cases.as_list(q.get("options")) if isinstance(o, dict)]
            labels = [str(o.get("label", "")) for o in raw]
            rec = next((i for i, lb in enumerate(labels) if _TAG_RE.search(lb)), None)
            asks.append(
                {
                    "question": f"{q.get('header', '')} {q.get('question', '')}".strip(),
                    "options": [_TAG_RE.sub("", lb).strip() for lb in labels],
                    "recommended": rec,
                    "tool_id": block.get("id") if isinstance(block.get("id"), str) else None,
                    "raw_question": str(q.get("question", "")),
                }
            )
    return asks


def _is_sidechain(entry: dict[str, Any]) -> bool:
    return bool(entry.get("isSidechain"))


def s1_candidates(path: Path) -> list[Cand]:
    """Every ask in one session file that is followed by an owner message."""
    entries = cases.read_transcript(path)
    lines = sorted(entries)
    stamps = sorted(
        (m, n) for n in lines if (m := _utc(entries[n].get("timestamp"))[1]) is not None
    )
    out: list[Cand] = []
    for pos, n in enumerate(lines):
        entry = entries[n]
        if _is_sidechain(entry) or cases.entry_role(entry) != "assistant":
            continue
        asks = _asks_in(entry)
        if not asks:
            continue
        ask_at, ask_dt = _utc(entry.get("timestamp"))
        tool_ids = {a["tool_id"] for a in asks if a["tool_id"]}
        answer_line, tool_text = None, None
        superseded = False
        between_text = len(cases.entry_text(entry).encode("utf-8"))
        for m in lines[pos + 1 :]:
            later = entries[m]
            if _is_sidechain(later):
                continue
            if cases.entry_role(later) == "user":
                result = next(
                    (
                        b
                        for b in cases.content_blocks(later)
                        if isinstance(b, dict)
                        and b.get("type") == "tool_result"
                        and isinstance(b.get("tool_use_id"), str)
                        and b["tool_use_id"] in tool_ids
                    ),
                    None,
                )
                if result is not None:
                    answer_line, tool_text = m, _result_text(result)
                    break
                if cases.is_owner_turn(later):
                    answer_line = m
                    break
            elif cases.entry_role(later) == "assistant":
                between_text += len(cases.entry_text(later).encode("utf-8"))
                if _asks_in(later):
                    superseded = True
        if answer_line is None:
            continue
        answer = entries[answer_line]
        answer_at, answer_dt = _utc(answer.get("timestamp"))
        if answer_dt is not None:
            others = [m for m, ln in stamps if ln != n][:1]
            other_before = bool(others) and others[0] < answer_dt
        else:
            other_before = False
        raw_text = cases.entry_text(answer)
        pairs = dict(_PAIR_RE.findall(tool_text)) if tool_text is not None else {}
        for index, ask in enumerate(asks):
            partial = False
            if tool_text is not None and ask["tool_id"]:
                words = pairs.get(ask["raw_question"], "")
                partial = not words
                kind = "selection"
            else:
                words = raw_text
                kind = (
                    "machine"
                    if raw_text.lstrip().startswith(_MACHINE_PREFIXES)
                    else "typed"
                )
            out.append(
                Cand(
                    source="S1", session=str(path), ask_ref=f"{path}:{n}",
                    answer_ref=f"{path}:{answer_line}", index=index, ask_at=ask_at,
                    answer_at=answer_at, question=ask["question"],
                    options=ask["options"], recommended=ask["recommended"],
                    answer=words, context_bytes=between_text, other_before=other_before,
                    answer_kind=kind, issue=_first_issue(ask["question"]),
                    superseded=superseded, partial=partial,
                )
            )  # fmt: skip
    return out


def _first_issue(text: str) -> int | None:
    found = _ISSUE_RE.search(text)
    return int(found.group(1)) if found else None


def _json_arrays(text: str) -> list[dict[str, Any]]:
    """`gh api --paginate` prints one JSON array per page, back to back."""
    decoder, pos, out = json.JSONDecoder(), 0, []
    while pos < len(text):
        while pos < len(text) and text[pos].isspace():
            pos += 1
        if pos >= len(text):
            break
        value, pos = decoder.raw_decode(text, pos)
        out.extend(value if isinstance(value, list) else [value])
    return [v for v in out if isinstance(v, dict)]


def fetch_comments() -> list[dict[str, Any]]:
    """Issue comments of the fork, read with `gh api` through `_proc` (read-only)."""
    path = f"repos/{REPO}/issues/comments?per_page=100&sort=created&direction=asc"
    try:
        # The whole-repository paginated read outlasts the 60 second default.
        result = _proc.run_readonly(["gh", "api", path, "--paginate"], timeout=600)
        if result.returncode != 0:
            raise HarvestError("E-GH", f"gh api exited {result.returncode}")
        return _json_arrays(result.stdout)
    except HarvestError:
        raise
    except Exception as exc:  # gh missing, refused or timed out
        raise HarvestError("E-GH", f"gh could not be run: {type(exc).__name__}") from exc


def s4_candidates(comments: list[dict[str, Any]], owner_login: str) -> list[Cand]:
    """An owner comment that answers an earlier comment of the same issue that holds options."""
    threads: dict[int, list[dict[str, Any]]] = {}
    for cm in comments:
        url = str(cm.get("issue_url", ""))
        if url.rsplit("/", 1)[-1].isdigit() and cm.get("id") is not None:
            threads.setdefault(int(url.rsplit("/", 1)[-1]), []).append(cm)
    out: list[Cand] = []
    for number, thread in sorted(threads.items()):
        thread.sort(key=lambda c: (str(c.get("created_at", "")), int(c["id"])))
        for k, ask in enumerate(thread):
            body = str(ask.get("body") or "")
            options, rec = parse_options(body)
            if not (_DN_RE.search(body) or len(options) >= 2):
                continue
            later = [c for c in thread[k + 1 :] if _login(c) == owner_login]
            if not later:
                continue
            ans = later[0]
            between = thread[k + 1 : thread.index(ans)]
            ask_at, _ = _utc(ask.get("created_at"))
            answer_at, answer_dt = _utc(ans.get("created_at"))
            text = str(ans.get("body") or "")
            kind = "agent-comment" if _AGENT_COMMENT_RE.search(text) else "comment"
            out.append(
                Cand(
                    source="S4", session=f"issue {number}",
                    ask_ref=f"comment {ask['id']}", answer_ref=f"comment {ans['id']}",
                    index=0, ask_at=ask_at, answer_at=answer_at, question=body,
                    options=options, recommended=rec, answer=text,
                    context_bytes=sum(
                        len(str(c.get("body") or "").encode("utf-8")) for c in [ask, *between]
                    ),
                    other_before=answer_dt is not None, answer_kind=kind,
                    issue=number,
                    superseded=any(
                        _DN_RE.search(str(c.get("body") or ""))
                        or len(parse_options(str(c.get("body") or ""))[0]) >= 2
                        for c in between
                    ),
                )
            )  # fmt: skip
    return out


def _login(comment: dict[str, Any]) -> str:
    return str((comment.get("user") or {}).get("login", ""))


# ---------------------------------------------------------------- issue 409 matcher


@dataclass
class Row409:
    qid: str
    topic: str
    dates: frozenset[str]


_ROW_RE = re.compile(r"^\|\s*(Q\d+)\s*\|(.*)$")
_HEAD_RE = re.compile(r"^#{2,4}\s+(Q\d+)\.\s+(.+)$")
_DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")


def load_409(path: str | Path) -> list[Row409]:
    """Question rows and card titles of the issue 409 decision record (fail closed if absent)."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise HarvestError("E-409-MISSING", f"cannot read the issue 409 record: {path}") from exc
    rows: list[Row409] = []
    for line in text.splitlines():
        row, head = _ROW_RE.match(line), _HEAD_RE.match(line)
        if row:
            topic = row.group(2).split("|", 1)[0]
            rows.append(Row409(row.group(1), topic.strip(), frozenset(_DATE_RE.findall(line))))
        elif head:
            rows.append(Row409(head.group(1), head.group(2).strip(), frozenset()))
    if not rows:
        raise HarvestError("E-409-MISSING", f"no question rows found in {path}")
    return rows


def match_409(rows: list[Row409], question: str, answer_at: str | None) -> str | None:
    """The 409 question id a candidate matches by question text and answer date.

    Text matches when the record's topic appears in the question, or at least 80 percent
    of the topic's words (3 or more) do. When the record row carries dates (of any card
    with that id) the answer date must be one of them; a row with no date matches on
    text alone.
    """
    flat = _norm(question)
    words = set(flat.split())
    dates: dict[str, set[str]] = {}
    for r in rows:
        dates.setdefault(r.qid, set()).update(r.dates)
    for r in rows:
        topic = _norm(r.topic)
        tokens = set(topic.split())
        if len(tokens) < 3:
            continue
        text_hit = topic in flat or len(tokens & words) / len(tokens) >= 0.8
        if not text_hit:
            continue
        day = (answer_at or "")[:10]
        if not dates[r.qid] or day in dates[r.qid]:
            return r.qid
    return None


# ---------------------------------------------------------------- eligibility


def failed_rules(c: Cand) -> list[str]:
    """Rule ids E1 to E11 that fail for one candidate (E12 and E13 are set by the caller)."""
    failed: list[str] = []
    mapped = None if (c.superseded or c.partial) else map_answer(c.answer, c.options)
    combined = f"{c.question}\n{' '.join(c.options)}\n{c.answer}"
    flat = _norm(c.answer)
    if not (c.ask_at and c.answer_at and (flat or c.partial)):
        failed.append("E1")
    if len(c.options) < 2:
        failed.append("E2")
    if mapped is None:
        failed.append("E3")
    if not c.other_before:
        failed.append("E4")
    if _DECIDE_RE.search(combined):
        failed.append("E5")
    if flat in _BARE:
        failed.append("E6")
    if _CHAT_ONLY_RE.search(c.answer):
        failed.append("E7")
    if cases.secret_hit(combined):
        failed.append("E8")
    relay = _RELAY_RE.search(c.answer) and not _QUOTE_RE.search(c.answer)
    if (
        c.answer_kind in ("machine", "agent-comment")
        or _DELEGATED_RE.search(c.answer)
        or relay
    ):
        failed.append("E9")
    if (
        c.partial
        or _DEFER_STRONG_RE.search(c.answer)
        or (_LATER_RE.search(c.answer) and len(flat.split()) <= 6)
    ):
        failed.append("E10")
    if c.context_bytes > CONTEXT_LIMIT_BYTES:
        failed.append("E11")
    return failed


def strata_of(c: Cand) -> dict[str, Any]:
    mapped = map_answer(c.answer, c.options)
    answer_dt = cases.parse_utc(c.answer_at or "1970-01-01T00:00:00Z")
    return {
        "option_count": len(c.options),
        "binary": len(c.options) == 2,
        "override": c.recommended is not None
        and mapped is not None
        and mapped != c.recommended,
        "domain": classify_domain(f"{c.question}\n{c.answer}"),
        "week": answer_dt.strftime("%G-W%V"),
    }


def pool_row(c: Cand) -> dict[str, Any]:
    """References only: no question, option or answer text."""
    return {
        "id": c.cid, "source": c.source, "session": c.session, "ask_ref": c.ask_ref,
        "answer_ref": c.answer_ref, "decision_index": c.index, "ask_at": c.ask_at,
        "answer_at": c.answer_at, "issue": c.issue, "strata": strata_of(c),
    }  # fmt: skip


def excluded_row(c: Cand) -> dict[str, Any]:
    return {
        "id": c.cid, "source": c.source, "session": c.session, "ask_ref": c.ask_ref,
        "answer_ref": c.answer_ref, "decision_index": c.index, "rule": c.rules[0],
        "rules": c.rules, "matched_409": c.matched_409, "duplicate_of": c.duplicate_of,
    }  # fmt: skip


@dataclass
class Harvest:
    rows: list[dict[str, Any]]
    excluded: list[dict[str, Any]]
    stats: dict[str, Any]


def classify(cands: list[Cand], rows409: list[Row409]) -> tuple[list[Cand], list[Cand]]:
    """Collapse duplicates (FR-A-021), apply E1 to E13; returns (eligible, excluded)."""
    cands = sorted(cands, key=Cand.sort_key)
    first: dict[str, Cand] = {}
    kept: list[Cand] = []
    excluded: list[Cand] = []
    for c in cands:
        earlier = first.get(c.dedup_key)
        if earlier is None:
            first[c.dedup_key] = c
            kept.append(c)
        else:
            c.rules, c.duplicate_of = ["DUP"], earlier.cid
            excluded.append(c)
    survivors: list[Cand] = []
    for c in kept:
        c.matched_409 = match_409(rows409, c.question, c.answer_at)
        found = failed_rules(c) + (["E13"] if c.matched_409 else [])
        if found:
            c.rules = [r for r in RULE_PRIORITY if r in found]
            excluded.append(c)
        else:
            survivors.append(c)
    per_ask: Counter[tuple[str, str]] = Counter()
    eligible: list[Cand] = []
    for c in survivors:  # E12: one ask yields at most two cases
        per_ask[(c.session, c.ask_ref)] += 1
        if per_ask[(c.session, c.ask_ref)] > 2:
            c.rules = ["E12"]
            excluded.append(c)
        else:
            eligible.append(c)
    return eligible, sorted(excluded, key=Cand.sort_key)


def _list_names(root: Path, pattern: str) -> int:
    """Pointer index: count file names only; the files are never opened."""
    return sum(1 for p in root.glob(pattern) if p.is_file()) if root.is_dir() else 0


def harvest(
    *,
    s1_root: Path | None = None,
    s2_root: Path | None = None,
    s3_dir: Path | None = None,
    matcher_file: Path | None = None,
    owner_login: str = DEFAULT_OWNER_LOGIN,
) -> Harvest:
    """Scan S1 to S4 and return the eligible pool rows and the logged exclusions."""
    s1_root = s1_root or Path.home() / ".claude" / "projects"
    s3_dir = s3_dir or (
        Path.home() / ".claude" / "projects" / "-home-coder-workspaces-IronClaude" / "memory"
    )
    rows409 = load_409(matcher_file or Path(DEFAULT_409))
    cands: list[Cand] = []
    files = unreadable = 0
    seen: set[Path] = set()
    for pattern in S1_PATTERNS:
        for path in sorted(s1_root.glob(pattern)):
            if path in seen or not path.is_file():
                continue
            seen.add(path)
            files += 1
            try:
                cands += s1_candidates(path)
            except (cases.CaseError, UnicodeDecodeError):
                unreadable += 1
    comments = fetch_comments()
    s4 = s4_candidates(comments, owner_login)
    eligible, excluded = classify(cands + s4, rows409)
    counts = Counter(c.rules[0] for c in excluded)
    stats = {
        "s1_files": files, "s1_unreadable": unreadable, "s1_candidates": len(cands),
        "s4_comments": len(comments), "s4_candidates": len(s4),
        "s2_pointer_files": _list_names(s2_root or Path.cwd(), S2_GLOB),
        "s3_pointer_files": _list_names(s3_dir, "*.md"),
        "eligible": len(eligible), "excluded_by_rule": dict(sorted(counts.items())),
    }  # fmt: skip
    return Harvest([pool_row(c) for c in eligible], [excluded_row(c) for c in excluded], stats)


# ---------------------------------------------------------------- seeded draw (FR-A-025)


def seed_of(data: bytes) -> int:
    """`int(sha256(data)[:16], 16)`: the first 16 hex digits of the digest, read as hex."""
    return int(hashlib.sha256(data).hexdigest()[:16], 16)


def shuffled(rows: list[dict[str, Any]], seed: int) -> list[dict[str, Any]]:
    """Fisher-Yates on `random.Random(seed).random()` (reproducible across versions)."""
    rng, out = random.Random(seed), list(rows)
    for i in range(len(out) - 1, 0, -1):
        j = int(rng.random() * (i + 1))
        out[i], out[j] = out[j], out[i]
    return out


def floors_feasible(slots: int, need_multi: int, need_override: int, rest: dict[str, int]) -> str | None:
    """None when both floors can still be met, else the quota id that cannot."""
    if need_multi > min(slots, rest["multi"]):
        return "Q-FLOOR-MULTI"
    if need_override > min(slots, rest["override"]):
        return "Q-FLOOR-OVERRIDE"
    overlap = min(need_multi, need_override, rest["both"])
    if need_multi + need_override - overlap > slots:
        return "Q-FLOOR-BOTH"
    return None


def _flags(row: dict[str, Any]) -> tuple[bool, bool]:
    s = row["strata"]
    return (not s["binary"], bool(s["override"]))


def draw(rows: list[dict[str, Any]], seed: int, n: int = N) -> dict[str, Any]:
    """Walk the seeded shuffle; take each candidate that keeps every quota satisfiable."""
    walk = shuffled(rows, seed)
    pool_multi = sum(1 for r in rows if _flags(r)[0])
    pool_override = sum(1 for r in rows if _flags(r)[1])
    floor_multi, floor_override = min(FLOOR_MULTI, pool_multi), min(FLOOR_OVERRIDE, pool_override)
    suffix = [{"multi": 0, "override": 0, "both": 0}]
    for r in reversed(walk):
        multi, over = _flags(r)
        prev = suffix[-1]
        suffix.append(
            {
                "multi": prev["multi"] + multi,
                "override": prev["override"] + over,
                "both": prev["both"] + (multi and over),
            }
        )
    suffix.reverse()  # suffix[i] counts walk[i:]
    chosen: list[dict[str, Any]] = []
    skipped: list[dict[str, str]] = []
    tail: list[str] = []
    count: Counter[tuple[str, Any]] = Counter()
    got_multi = got_override = 0
    for i, row in enumerate(walk):
        if len(chosen) >= n:
            tail.append(row["id"])
            continue
        s = row["strata"]
        multi, over = _flags(row)
        why = None
        if s["binary"] and count[("binary", True)] >= CAP_BINARY:
            why = "Q-BINARY-MAX"
        elif count[("session", row["session"])] >= CAP_SESSION:
            why = "Q-SESSION-MAX"
        elif count[("week", s["week"])] >= CAP_WEEK:
            why = "Q-WEEK-MAX"
        elif count[("domain", s["domain"])] >= CAP_DOMAIN:
            why = "Q-DOMAIN-MAX"
        elif row["issue"] is not None and count[("issue", row["issue"])] >= CAP_ISSUE:
            why = "Q-ISSUE-MAX"
        else:
            why = floors_feasible(
                n - len(chosen) - 1,
                max(0, floor_multi - got_multi - multi),
                max(0, floor_override - got_override - over),
                suffix[i + 1],
            )
        if why:
            skipped.append({"id": row["id"], "rule": why})
            continue
        chosen.append(row)
        got_multi += multi
        got_override += over
        count[("binary", True)] += bool(s["binary"])
        count[("session", row["session"])] += 1
        count[("week", s["week"])] += 1
        count[("domain", s["domain"])] += 1
        if row["issue"] is not None:
            count[("issue", row["issue"])] += 1
    return {
        "schema": SELECTION_SCHEMA,
        "seed": seed,
        "n": n,
        "eligible": len(rows),
        "chosen": [r["id"] for r in chosen],
        "walk_order": [r["id"] for r in walk],
        "skipped": skipped,
        "tail": tail,
        "beyond_drawn": len(tail),
        "floors": {
            "multi": {"nominal": FLOOR_MULTI, "required": floor_multi, "got": got_multi},
            "override": {
                "nominal": FLOOR_OVERRIDE,
                "required": floor_override,
                "got": got_override,
            },
        },
    }


def relaxed_quotas(taken: list[dict[str, Any]], rows: list[dict[str, Any]]) -> list[str]:
    """Sorted ids of every FR-A-024 quota the `taken` set breaks, judged as `draw` judges it.

    A cap is broken only when the set exceeds it; a floor is the smaller of its nominal
    value and the pool's own count of that kind (`rows` is the whole pool).
    """
    broke: set[str] = set()
    caps = (
        ("Q-SESSION-MAX", CAP_SESSION, lambda r: r["session"]),
        ("Q-WEEK-MAX", CAP_WEEK, lambda r: r["strata"]["week"]),
        ("Q-DOMAIN-MAX", CAP_DOMAIN, lambda r: r["strata"]["domain"]),
        ("Q-ISSUE-MAX", CAP_ISSUE, lambda r: r["issue"]),
    )
    for rule, cap, key in caps:
        counted = Counter(key(r) for r in taken if key(r) is not None)
        if any(c > cap for c in counted.values()):
            broke.add(rule)
    if sum(1 for r in taken if r["strata"]["binary"]) > CAP_BINARY:
        broke.add("Q-BINARY-MAX")
    if sum(_flags(r)[0] for r in taken) < min(FLOOR_MULTI, sum(_flags(r)[0] for r in rows)):
        broke.add("Q-FLOOR-MULTI")
    if sum(_flags(r)[1] for r in taken) < min(FLOOR_OVERRIDE, sum(_flags(r)[1] for r in rows)):
        broke.add("Q-FLOOR-OVERRIDE")
    return sorted(broke)


def take_first(rows: list[dict[str, Any]], seed: int, k: int) -> dict[str, Any]:
    """`select --n k`: the first k candidates of the seeded walk, whatever the quotas say."""
    walk = shuffled(rows, seed)
    taken = walk[:k]
    got_multi = sum(_flags(r)[0] for r in taken)
    got_override = sum(_flags(r)[1] for r in taken)
    return {
        "schema": SELECTION_SCHEMA,
        "seed": seed,
        "n": k,
        "eligible": len(rows),
        "chosen": [r["id"] for r in taken],
        "walk_order": [r["id"] for r in walk],
        "skipped": [],
        "tail": [],
        "beyond_drawn": len(rows) - k,
        "relaxed": relaxed_quotas(taken, rows),
        "floors": {
            "multi": {
                "nominal": FLOOR_MULTI,
                "required": min(FLOOR_MULTI, sum(_flags(r)[0] for r in rows)),
                "got": got_multi,
            },
            "override": {
                "nominal": FLOOR_OVERRIDE,
                "required": min(FLOOR_OVERRIDE, sum(_flags(r)[1] for r in rows)),
                "got": got_override,
            },
        },
    }


def stop_line(drawn: int, eligible: int) -> str:
    """The one `DECISION NEEDED:` line of FR-A-026 (no quota relaxed, nothing padded)."""
    return (
        f"DECISION NEEDED: only {drawn} cases satisfy the quotas ({eligible} eligible "
        f"past decisions); run with n = {drawn}, or widen the sources? No quota is "
        "relaxed and no case is padded."
    )


# ---------------------------------------------------------------- files and commands


def read_pool(data: bytes) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for number, line in enumerate(data.decode("utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        row = cases.loads_strict(line)
        if not isinstance(row, dict) or set(row) != POOL_KEYS:
            raise HarvestError("E-POOL", f"pool line {number} does not have the reference keys")
        if not isinstance(row["strata"], dict) or set(row["strata"]) != STRATA_KEYS:
            raise HarvestError("E-POOL", f"pool line {number} has bad strata")
        rows.append(row)
    return rows


def _jsonl(rows: list[dict[str, Any]]) -> str:
    return "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows)


_ERRORS = (HarvestError, cases.CaseError, OSError, UnicodeDecodeError, _proc.Timeout)


def _fail(exc: Exception) -> None:
    default = "E-TIMEOUT" if isinstance(exc, _proc.Timeout) else "E-ERROR"
    code = getattr(exc, "code", default)
    print(f"{code}: {exc}", file=sys.stderr)
    sys.exit(1)


def harvest_main(args: list[str]) -> None:
    """`harvest --out <pool.jsonl> [--owner-login L] [--s1-root D] [--s2-root D]
    [--s3-dir D] [--matcher-file F]`; exit 0, 1 on a named error, 2 on usage."""
    parser = argparse.ArgumentParser(
        prog="superclaude review decide eval harvest", allow_abbrev=False
    )
    parser.add_argument("--out", required=True)
    parser.add_argument("--owner-login", default=DEFAULT_OWNER_LOGIN)
    parser.add_argument("--s1-root")
    parser.add_argument("--s2-root")
    parser.add_argument("--s3-dir")
    parser.add_argument("--matcher-file")
    ns = parser.parse_args(args)
    out = Path(ns.out)
    try:
        cases.assert_outside_git(out.parent)
        result = harvest(
            s1_root=Path(ns.s1_root) if ns.s1_root else None,
            s2_root=Path(ns.s2_root) if ns.s2_root else None,
            s3_dir=Path(ns.s3_dir) if ns.s3_dir else None,
            matcher_file=Path(ns.matcher_file) if ns.matcher_file else None,
            owner_login=ns.owner_login,
        )
        cases.write_text(out, _jsonl(result.rows))
        cases.write_text(out.with_name("excluded.jsonl"), _jsonl(result.excluded))
    except _ERRORS as exc:
        _fail(exc)
    st = result.stats
    print(f"pool: {out} ({st['eligible']} eligible); excluded: {out.with_name('excluded.jsonl')}")
    print(
        f"sources: S1 files={st['s1_files']} (unreadable {st['s1_unreadable']}) "
        f"candidates={st['s1_candidates']}; S4 comments={st['s4_comments']} "
        f"candidates={st['s4_candidates']}; S2 pointers={st['s2_pointer_files']}; "
        f"S3 pointers={st['s3_pointer_files']}"
    )
    print(f"E={st['eligible']}; excluded by rule: {json.dumps(st['excluded_by_rule'])}")
    if st["eligible"] < N:
        print(stop_line(st["eligible"], st["eligible"]))
    sys.exit(0)


def fetch_comments_main(args: list[str]) -> None:
    """`fetch-comments --out <file>`: save the fork's issue comments as a JSON list.

    The file is the `comments_file` of a comment-form `build-case` spec. It must be outside
    every git checkout. Prints only the count. Exit 0, 1 with `E-GH` when the read fails
    (or another named error), 2 on usage.
    """
    parser = argparse.ArgumentParser(
        prog="superclaude review decide eval fetch-comments", allow_abbrev=False
    )
    parser.add_argument("--out", required=True)
    ns = parser.parse_args(args)
    out = Path(ns.out)
    try:
        cases.assert_outside_git(out.parent)
        comments = fetch_comments()
        cases.write_json(out, comments)
    except _ERRORS as exc:
        _fail(exc)
    print(f"comments: {len(comments)}")
    sys.exit(0)


def select_main(args: list[str]) -> None:
    """`select --pool <pool.jsonl> [--out <selection.json>] [--n <k>]`: the seeded draw.

    With `--n k` (1 up to the pool size) it takes the first k of the seeded walk, whatever
    the quotas say, and lists the quotas that set breaks in `relaxed`; no stop line.
    Exit 0 (also when the draw is short: the `DECISION NEEDED:` line says so), 1 on a
    named error, 2 on usage.
    """
    parser = argparse.ArgumentParser(
        prog="superclaude review decide eval select", allow_abbrev=False
    )
    parser.add_argument("--pool", required=True)
    parser.add_argument("--out")
    parser.add_argument("--n", type=int)
    ns = parser.parse_args(args)
    pool = Path(ns.pool)
    out = Path(ns.out) if ns.out else pool.with_name("selection.json")
    try:
        cases.assert_outside_git(out.parent)
        data = pool.read_bytes()
        rows = read_pool(data)
        if ns.n is None:
            selection = draw(rows, seed_of(data))
        elif 1 <= ns.n <= len(rows):
            selection = take_first(rows, seed_of(data), ns.n)
        else:
            print(f"--n must be from 1 to {len(rows)} (the pool size), got {ns.n}", file=sys.stderr)
            sys.exit(2)
        selection["pool_sha256"] = hashlib.sha256(data).hexdigest()
        cases.write_json(out, selection)
    except _ERRORS as exc:
        _fail(exc)
    drawn = len(selection["chosen"])
    if ns.n is not None:
        print(f"selection: {out}; chosen={drawn}; relaxed={json.dumps(selection['relaxed'])}")
        sys.exit(0)
    print(f"selection: {out}; E={selection['eligible']}; drawn={drawn}; skipped={len(selection['skipped'])}")
    print(f"eligible decisions available beyond the drawn {N}: {selection['beyond_drawn']}")
    floors = selection["floors"]
    for name, f in floors.items():
        if f["got"] < f["nominal"]:
            print(f"shortfall: {name} floor {f['got']} of {f['nominal']}")
    if drawn < N:
        print(stop_line(drawn, selection["eligible"]))
    sys.exit(0)
