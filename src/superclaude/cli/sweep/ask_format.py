"""The one machine definition of the ask block (issue 1298).

Pure and standard-library only: no file, process or network access. The sweep, the `asks check`
command and the hook text all read the same constants and functions, so the block a worker is told
to write, the block the check accepts and the block the sweep relays cannot drift apart.

A block starts at a marker line (``DECISION NEEDED:``) outside a code fence and runs to the next
marker line or the end of its text block. Its field lines are ``Key: value``; ``Options:`` takes the
``- <label>: <effect>`` lines under it. A bare marker line with no field lines is the legacy form and
stays a valid ask.
"""

import json
import re
import shlex
from collections.abc import Iterable
from dataclasses import dataclass

MARKER = "DECISION NEEDED:"
BLOCK_KEYS = (
    "Category",
    "Context",
    "Options",
    "Recommend",
    "Risk",
    "Evidence",
    "Complexity",
    "Prior answer",
)
RESERVED_KEYS = ("Decide", "Deadline", "Answer", "Answered", "Ledger")
CATEGORIES = ("fact", "prior-answer", "open-decision", "high-stakes", "owner-only")
# The seven labels of the sentence in src/superclaude/core/ISSUE-STANDARD.md that contains "Only Owner answer", in that order.
AUTHORITY_LABELS = (
    "Owner answer",
    "ruling",
    "direction",
    "Agent-accepted default",
    "Agent triage",
    "Inference",
    "Unverified",
)
LIMITS = {"T1_words": 3, "T4_effect_words": 3, "T7_context_chars": 600}

_FENCE = re.compile(r"^\s{0,3}(```|~~~)")
_QUESTION_ARG = re.compile(r"--question(?:\s+|=)(?:'([^']*)'|\"([^\"]*)\"|(\S+))")
_CODE = re.compile(r"\b[A-Z]{1,4}-?\d{1,4}[a-z]?\b")
_KEY_LINE = re.compile(r"^(?P<key>[A-Z][A-Za-z]*(?: [A-Za-z]+)?):[ \t]*(?P<value>.*)$")
_OPTION_LINE = re.compile(r"^\s*-\s+(?P<label>[^:]+?)\s*:\s*(?P<effect>.*)$")
_RECOMMEND = re.compile(
    r"^(?P<label>.+?)\s*\((?P<authority>[^()]*)\)\s*:\s*(?P<reason>.*)$"
)
_RECOMMEND_NONE = re.compile(r"^none\s*\((?P<reason>.+)\)\s*$", re.IGNORECASE)
_NONE_REASON = re.compile(r"^none\s*\(.+\)\s*$", re.IGNORECASE)
_KNOWN = frozenset(BLOCK_KEYS) | frozenset(RESERVED_KEYS)

SOURCES = ("chat", "bash", "ask-user", "write", "edit")

# Plain words for every finding and flag id (the implementer may reword; tests pin ids, not words,
# except legacy_marker).
QUALITY_TEXT = {
    "T1": "the question line is too short to stand alone",
    "T2": "required lines are missing (Category, Context, Options, Recommend or Evidence)",
    "T3": "the category is missing or is not one of the five",
    "T4": "fewer than two options, or an option does not say what it does",
    "T5": "no recommendation, or it names no option and authority",
    "T6": "no evidence path or link",
    "T7": "the context is empty or too long",
    "T8": "an internal code is used without a plain explanation",
    "T9": "a high-stakes ask has no risk line",
    "T10": "a prior-answer ask names no earlier answer",
    "W1": "the block is not the last part of its message",
    "W2": "two blocks in one file",
    "W3": "several questions in one call (grouping is lost)",
    "W4": "a line key outside the format",
    "W5": "no option marked as recommended",
    "W6": 'no "In plain words" section in an opted-in file',
    "legacy_marker": "legacy marker, no fields",
    "unannounced": "file ask with no chat message that names the file",
    "delivery_unknown": "the file write was not confirmed",
    "legacy_form": "old file form (needs_human_decision)",
    "unknown_version": "unknown ask_format version",
    "unparsed": "the question text could not be read exactly",
}
# The names the sweep stores for the soft checks (design section 3.1: "W3 `multi_question`"); the
# plain words are the same, so a lookup works with either the check id or the stored name.
FINDING_NAMES = {
    "W1": "not_last",
    "W2": "two_blocks",
    "W3": "multi_question",
    "W4": "unknown_key",
    "W5": "no_recommended_label",
    "W6": "no_plain_words",
}
QUALITY_TEXT.update({name: QUALITY_TEXT[fid] for fid, name in FINDING_NAMES.items()})
_HARD = frozenset({"T1", "T2", "T3", "T4", "T5", "T6", "T7", "T9", "T10"})
_ORDER = [
    "T1",
    "T2",
    "T3",
    "T4",
    "T5",
    "T6",
    "T7",
    "T9",
    "T10",
    "T8",
    "W1",
    "W2",
    "W3",
    "W4",
    "W5",
    "W6",
    "legacy_marker",
    "unannounced",
    "delivery_unknown",
    "legacy_form",
    "unknown_version",
    "unparsed",
]


def _block_template() -> str:
    return "\n".join(
        [
            f"{MARKER} <the question in one plain sentence>",
            "Category: " + " | ".join(CATEGORIES),
            "Context: <one to three plain sentences a reader coming in blind needs>",
            "Options:",
            "- <label>: <what choosing it does>",
            "- <label>: <what choosing it does>",
            "Recommend: <label> (<authority>): <one-line reason>",
            "Risk: <what can go wrong, or none (<reason>)>",
            "Evidence: <path or URL>[; <path or URL>]",
            "Complexity: <quick | standard | deep>",
            "Prior answer: <link, file:line or quote ref | none>",
        ]
    )


BLOCK_TEMPLATE = _block_template()


@dataclass(frozen=True)
class Finding:
    """One failed check."""

    id: str
    hard: bool
    text: str


@dataclass(frozen=True)
class Check:
    result: str  # "valid" (no hard finding; soft ones may exist) | "invalid" | "unavailable"
    findings: tuple[Finding, ...]
    first_line: str  # marker line cut to 120 characters
    blocks: int  # live blocks seen


def _finding(fid: str) -> Finding:
    return Finding(fid, fid in _HARD, QUALITY_TEXT[fid])


def marker_lines(text_blocks: list[str]) -> list[tuple[int, int, str]]:
    """``(block index, line index, rest of line)`` for each marker line outside a code fence."""
    lines = [
        (i, j, ln)
        for i, t in enumerate(text_blocks)
        for j, ln in enumerate(t.splitlines())
    ]
    fences = sum(1 for _, _, ln in lines if _FENCE.match(ln))
    honour_fences = (
        fences % 2 == 0
    )  # an unbalanced fence is "unknown": relay, never hide
    found: list[tuple[int, int, str]] = []
    in_fence = False
    for i, j, ln in lines:
        if honour_fences and _FENCE.match(ln):
            in_fence = not in_fence
            continue
        if in_fence or not ln.startswith(MARKER):
            continue
        found.append((i, j, ln[len(MARKER) :].strip()))
    return found


def blocks(text: str) -> list[str]:
    """Live blocks: each runs from its marker line to the next marker line or the end of the text."""
    marks = marker_lines([text])
    lines = text.splitlines()
    out = []
    for n, (_, j, _) in enumerate(marks):
        end = marks[n + 1][1] if n + 1 < len(marks) else len(lines)
        out.append("\n".join(lines[j:end]))
    return out


def _scan(block: str) -> dict:
    """Read one block into ordered field entries. Internal: ``parse`` and ``check`` both use it."""
    lines = block.splitlines()
    question_lines: list[str] = []
    entries: list[dict] = []  # {"key": str, "value": str, "options": [..]} in order
    unknown: list[str] = []
    current: dict | None = None
    started = False
    for k, ln in enumerate(lines):
        if k == 0 and ln.startswith(MARKER):
            question_lines.append(ln[len(MARKER) :].strip())
            continue
        m = _KEY_LINE.match(ln)
        if m and m.group("key") in _KNOWN:
            started = True
            current = {
                "key": m.group("key"),
                "value": m.group("value").strip(),
                "options": [],
            }
            entries.append(current)
            continue
        if m:  # a key outside the format, before or after the first known field
            unknown.append(m.group("key"))
            current = None
            continue
        if current is None:
            if not started and ln.strip():
                question_lines.append(ln.strip())
            continue
        opt = _OPTION_LINE.match(ln) if current["key"] == "Options" else None
        if opt:
            current["options"].append(
                {
                    "label": opt.group("label").strip(),
                    "effect": opt.group("effect").strip(),
                }
            )
        elif ln.strip():
            if current["key"] == "Options" and current["options"]:
                last = current["options"][-1]
                last["effect"] = (last["effect"] + " " + ln.strip()).strip()
            else:
                current["value"] = (current["value"] + " " + ln.strip()).strip()
    return {
        "question": " ".join(q for q in question_lines if q).strip(),
        "entries": entries,
        "unknown": unknown,
    }


def _recommend(value: str) -> dict | None:
    value = value.strip()
    if not value:
        return None
    m = _RECOMMEND_NONE.match(value)
    if m:
        return {"label": "none", "authority": None, "reason": m.group("reason").strip()}
    m = _RECOMMEND.match(value)
    if m:
        return {
            "label": m.group("label").strip(),
            "authority": m.group("authority").strip(),
            "reason": m.group("reason").strip(),
        }
    return {"label": value, "authority": None, "reason": ""}


def _first(entries: list[dict], key: str) -> dict | None:
    return next((e for e in entries if e["key"] == key), None)


def parse(text: str) -> dict:
    """The fields of the first live block (or of the whole text when it holds no marker line).

    A missing field is ``None``, ``[]`` or ``{}``.
    """
    live = blocks(text)
    scan = _scan(live[0] if live else text)
    entries = scan["entries"]

    def val(key: str) -> str | None:
        e = _first(entries, key)
        return e["value"] if e else None

    opts = _first(entries, "Options")
    rec = _first(entries, "Recommend")
    ev = val("Evidence")
    return {
        "question": scan["question"],
        "category": val("Category"),
        "context": val("Context"),
        "options": [dict(o) for o in opts["options"]] if opts else [],
        "recommend": _recommend(rec["value"]) if rec else None,
        "risk": val("Risk"),
        "evidence": [t.strip() for t in ev.split(";") if t.strip()] if ev else [],
        "complexity": val("Complexity"),
        "prior_answer": val("Prior answer"),
        "reserved": {
            e["key"]: e["value"] for e in entries if e["key"] in RESERVED_KEYS
        },
    }


def _words(s: str) -> int:
    return len(s.split())


def _t8(texts: Iterable[str]) -> bool:
    for t in texts:
        for m in _CODE.finditer(t):
            if "(" not in t[m.end() : m.end() + 60]:
                return True
    return False


def _check_block(block: str) -> set[str]:
    """Finding ids of one block."""
    scan = _scan(block)
    entries = scan["entries"]
    ids: set[str] = set()
    fields = [e for e in entries if e["key"] in _KNOWN]
    if not fields:
        return {"legacy_marker"}
    question = scan["question"]
    if _words(question) < LIMITS["T1_words"]:
        ids.add("T1")
    keys = [e["key"] for e in entries]
    category = _first(entries, "Category")
    cat = category["value"] if category else None
    non_fact = cat != "fact"
    required = ["Category", "Context", "Evidence"] + (
        ["Options", "Recommend"] if non_fact else []
    )
    if any(k not in keys for k in required) or len(keys) != len(set(keys)):
        ids.add("T2")
    if category is not None and cat not in CATEGORIES:
        ids.add("T3")
    options = []
    if non_fact:
        opts = _first(entries, "Options")
        options = opts["options"] if opts else []
        labels = [o["label"] for o in options]
        if (
            len(options) < 2
            or len(set(labels)) != len(labels)
            or any(_words(o["effect"]) < LIMITS["T4_effect_words"] for o in options)
        ):
            ids.add("T4")
        rec = _first(entries, "Recommend")
        parsed = _recommend(rec["value"]) if rec else None
        authorities = {a.lower() for a in AUTHORITY_LABELS}
        ok = bool(parsed) and (
            parsed["label"] == "none"
            and bool(parsed["reason"])
            or (
                parsed["label"] in labels
                and (parsed["authority"] or "").lower() in authorities
            )
        )
        if not ok:
            ids.add("T5")
    ev = _first(entries, "Evidence")
    if ev is not None:
        tokens = [t.strip() for t in ev["value"].split(";") if t.strip()]
        if not (
            _NONE_REASON.match(ev["value"].strip())
            or any("/" in t or t.startswith("https://") for t in tokens)
        ):
            ids.add("T6")
    ctx = _first(entries, "Context")
    if ctx is not None and not (1 <= len(ctx["value"]) <= LIMITS["T7_context_chars"]):
        ids.add("T7")
    if cat == "high-stakes" and _first(entries, "Risk") is None:
        ids.add("T9")
    if cat == "prior-answer":
        pa = _first(entries, "Prior answer")
        if (
            pa is None
            or not pa["value"].strip()
            or pa["value"].strip().lower() == "none"
        ):
            ids.add("T10")
    texts = [question]
    if ctx is not None:
        texts.append(ctx["value"])
    texts += [o["effect"] for o in options]
    if _t8(texts):
        ids.add("T8")
    if scan["unknown"]:
        ids.add("W4")
    return ids


def _strip_frontmatter(text: str) -> str:
    t = text.lstrip("\ufeff")
    lines = t.splitlines()
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i >= len(lines) or lines[i].strip() != "---":
        return text
    for j in range(i + 1, len(lines)):
        if lines[j].strip() == "---":
            return "\n".join(lines[j + 1 :])
    return text


def file_opt_in(text: str) -> str | None:
    """The ``ask_format`` value when the leading frontmatter holds the line, else None."""
    lines = text.lstrip("\ufeff").splitlines()
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i >= len(lines) or lines[i].strip() != "---":
        return None
    for ln in lines[i + 1 :]:
        if ln.strip() == "---":
            return None
        m = re.match(r"^ask_format:[ \t]*(\S.*?)[ \t]*$", ln)
        if m:
            return m.group(1)
    return None


def read_question_arg(command: str) -> tuple[str | None, bool]:
    """``(question, unparsed)`` of the first ``--question`` in a Bash command. Never executes anything."""

    def old() -> str | None:
        m = _QUESTION_ARG.search(command)
        return next((g for g in m.groups() if g), None) if m else None

    try:
        tokens = shlex.split(command)
    except ValueError:
        return old(), True
    for k, tok in enumerate(tokens):
        value = None
        if tok == "--question" and k + 1 < len(tokens):
            value = tokens[k + 1]
        elif tok.startswith("--question="):
            value = tok[len("--question=") :]
        else:
            continue
        if "$(" in value or "`" in value or "$" in value:
            return old(), True
        return value, False
    return None, False


def _sorted_findings(ids: set[str]) -> tuple[Finding, ...]:
    return tuple(_finding(i) for i in _ORDER if i in ids)


def _ask_user(text: str) -> Check:
    try:
        data = json.loads(text)
        questions = data.get("questions") if isinstance(data, dict) else None
        if not isinstance(questions, list) or not questions:
            return Check("unavailable", (), "", 0)
    except (ValueError, AttributeError):
        return Check("unavailable", (), "", 0)
    ids: set[str] = set()
    if len(questions) > 1:
        ids.add("W3")
    texts = []
    first = ""
    for q in questions:
        if not isinstance(q, dict):
            continue
        qt = q.get("question") if isinstance(q.get("question"), str) else ""
        first = first or qt
        texts.append(qt)
        shown = q.get("options") if isinstance(q.get("options"), list) else []
        labels = [o.get("label", "") for o in shown if isinstance(o, dict)]
        texts += [
            o.get("description", "")
            for o in shown
            if isinstance(o, dict) and isinstance(o.get("description"), str)
        ]
        if labels and not any(
            isinstance(lb, str) and lb.rstrip().endswith("(Recommended)")
            for lb in labels
        ):
            ids.add("W5")
    if _t8(texts):
        ids.add("T8")
    return Check("valid", _sorted_findings(ids), first[:120], len(questions))


def check(text: str, *, source: str) -> Check:
    """Check the ask(s) in ``text``. ``source`` is one of chat, bash, ask-user, write, edit."""
    if source not in SOURCES:
        return Check("unavailable", (), "", 0)
    if source == "ask-user":
        return _ask_user(text)
    ids: set[str] = set()
    if source == "bash":
        question, unparsed = read_question_arg(text)
        if unparsed:
            ids.add("unparsed")
        if question is None or not question.strip():
            return Check("valid", _sorted_findings(ids), "", 0)
        live = blocks(question) or [
            question if question.startswith(MARKER) else MARKER + " " + question
        ]
    else:
        body = _strip_frontmatter(text) if source in ("write", "edit") else text
        live = blocks(body)
        if (
            source in ("write", "edit")
            and file_opt_in(text) is not None
            and "## In plain words" not in text
        ):
            ids.add("W6")
    if len(live) > 1:
        ids.add("W2" if source in ("write", "edit") else "W1")
    for b in live:
        ids |= _check_block(b)
    first = live[0].splitlines()[0][:120] if live else ""
    result = "invalid" if any(i in _HARD for i in ids) else "valid"
    return Check(result, _sorted_findings(ids), first, len(live))


def refusal_text(findings: Iterable[Finding]) -> str:
    """The text a worker sees when a block fails: each failed check in plain words, then the template."""
    items = [f"{f.id}: {f.text}" for f in findings]
    head = "ask-format: this question does not match the ask block."
    if items:
        head += " Failed checks: " + "; ".join(items) + "."
    return (
        head
        + " Write it as one block, last in the message:\n"
        + BLOCK_TEMPLATE
        + "\nKeep the same first line."
    )
