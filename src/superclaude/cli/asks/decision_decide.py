"""Turn a ledger ask into a Decide request, route Decide's result and build the reply texts (issue 1623).

Pure functions over plain dicts: they read no file, run no command and write nothing, so every rule
of the written escalation rule (``docs/reference/decision-ledger.md``, "Routing a Decide result") is
tested without a ledger. The command group that reads the ledger and records the result is
``decide_commands``. This module imports from the ``sweep`` package only, never from the review
package, whose ``__init__`` loads every review subcommand.
"""

from __future__ import annotations

import re
from datetime import datetime
from typing import Any

from superclaude.cli.sweep.ask_format import _HARD, CATEGORIES

# The reasons ``asks decide build`` refuses an ask, in the order they are tried. A refusal means no
# Decide run and no draft: the question goes to the person as it always did.
BUILD_REFUSALS = (
    "unmatched",
    "not_open",
    "already_decided",
    "no_category",
    "bad_quality",
    "multi_question",
    "fewer_than_two_options",
    # Decide reads the files a question names inside the worker's checkout, never the coordinator's:
    # ``no_worktree`` (the ledger row names none) is decided here, ``worktree_gone`` (the named
    # checkout is not listed or not on disk) by the command, which needs the list of checkouts.
    "no_worktree",
    "worktree_gone",
)
# A quality id that makes the question unfit for Decide: the hard-fail ids of the ask format and the
# note that the question text could not be read exactly.
BAD_QUALITY = frozenset(_HARD) | {"unparsed"}
REPO = "IronbellyOrg/IronClaude"
REQUEST_SCHEMA = "decide-request/1"
CONFIG = "v0"  # what a run folder with no `config` in its request or result is read as
# Switched off for now (issue 917): every request is built as `v0` and `build` takes no
# `--depth`. The same switch for a request run by hand is `contract.NOT_READY`.
DEPTHS_READY = False
DEPTHS = (
    "quick",
    "standard",
    "deep",
)  # a depth is also the pipeline of the recorded line
TITLE_CHARS = 80

# The escalate tokens of the written rule, in the order the checks run: the first that fires gives
# ``escalate``. ``shadow_phase`` comes last: every check passed but ``--live`` was not given.
ROUTE_TOKENS = (
    "ask_closed",
    "not_dispatch",
    "person_typed",
    "no_category",
    "bad_quality",
    "category_reserved",
    "reserved_action",
    "multi_question",
    "repeat",
    "no_result",
    "not_ready",
    "unknown_config",
    "not_verified",
    "row_failed",
    "no_pick",
    "confidence_low",
    "disagrees",
    "no_terminal",
    "shadow_phase",
)
RESERVED_CATEGORIES = ("high-stakes", "owner-only", "prior-answer")
# Stems or phrases of an outward or owner-only action. Each word of an entry is a word stem: a text
# word that starts with it matches, so ``merg`` matches merge, merging and merged. The matched
# entry is returned so the list can be tuned; no hit rate is claimed.
RESERVED_WORDS = (
    "ruling",
    "plan approval",
    "approv the plan",
    "plan hash",
    "grant",
    "permiss",
    "merg",
    "push",
    "publish",
    "releas",
    "delet",
    "forc",
    "paid run",
    "instal",
    "clos the issue",
    # added after review: irreversible or outward actions the first fifteen missed
    "deploy",
    "drop",
    "upload",
    "revert",
    "reset",
    "send",
    "pay",
    "subscrib",
    "remov",
    "eras",
    "overwrit",
    "truncat",
    "wipe",
    "purg",
    "purchas",
    "rotat",
    "revok",
    "secret",
    "credential",
    "password",
    "migrat",
    "rollback",
    "roll back",
    "restor",
    "disabl",
    # irregular past forms that the stems "send" and "pay" cannot reach (a stem matches the start
    # of a word, and sent and paid do not start with them)
    "sent",
    "paid",
)
_WORD = re.compile(r"[a-z0-9]+")


def _fields_of(classified: dict | None) -> dict:
    fields = classified.get("fields") if isinstance(classified, dict) else None
    return fields if isinstance(fields, dict) else {}


def _quality_of(fields: dict) -> list[str]:
    quality = fields.get("quality")
    return (
        [q for q in quality if isinstance(q, str)] if isinstance(quality, list) else []
    )


def _options_of(fields: dict) -> list[dict]:
    options = fields.get("options")
    return (
        [o for o in options if isinstance(o, dict)] if isinstance(options, list) else []
    )


def has_category(classified: dict | None) -> bool:
    """True when the ``classified`` annotation holds one of the five categories of the ask format."""
    return (
        isinstance(classified, dict)
        and isinstance(classified.get("category"), str)
        and classified["category"] in CATEGORIES
    )


def is_multi_question(fields: dict) -> bool:
    """True for a selection that lets several options be ticked, or a call that holds several questions."""
    return bool(fields.get("multi_select")) or "multi_question" in _quality_of(fields)


def default_depth(classified: dict | None) -> str:
    """The depth an ask's category gets: ``deep`` for high stakes, else ``standard``; always
    ``standard`` while ``DEPTHS_READY`` is off."""
    if not DEPTHS_READY:
        return "standard"
    category = classified.get("category") if isinstance(classified, dict) else None
    return "deep" if category == "high-stakes" else "standard"


def pipeline_of(config: Any) -> str:
    """The pipeline of a configuration name: any ``quick-*`` or ``deep*`` name, else standard."""
    text = str(config or "")
    return next((d for d in ("quick", "deep") if text.startswith(d)), "standard")


def build_refusal(
    row: dict | None,
    classified: dict | None,
    decided_events: list[dict],
    depth: str | None = None,
) -> str | None:
    """The first token of ``BUILD_REFUSALS`` that applies to the ask, else None.

    ``row`` is the ledger row (its ``status`` is ``open``, ``answered`` or ``withdrawn``), None for an
    ask id the ledger does not hold; ``classified`` is the ask's ``classified`` event (None for an ask
    first ingested before issue 1623, so the old backlog never reaches Decide); ``decided_events`` are
    the ``decided`` lines already written for the ask id; only a line of the same pipeline as
    ``depth`` (the category's depth when None) refuses.
    """
    if row is None:
        return "unmatched"
    if row.get("status") != "open":
        return "not_open"
    wanted = depth or default_depth(classified)
    if any(line.get("pipeline") == wanted for line in decided_events):
        return "already_decided"
    if not has_category(classified):
        return "no_category"
    fields = _fields_of(classified)
    if BAD_QUALITY & set(_quality_of(fields)):
        return "bad_quality"
    if is_multi_question(fields):
        return "multi_question"
    if len(_options_of(fields)) < 2:
        return "fewer_than_two_options"
    worktree = row.get("worktree")
    if not (isinstance(worktree, str) and worktree):
        return "no_worktree"
    return None


def make_run_id(now: datetime, code: str, depth: str) -> str:
    """``<UTC yyyymmddThhmmssZ>-<ledger code>-<depth>``: the run folder name and attempt id."""
    return f"{now.strftime('%Y%m%dT%H%M%SZ')}-{code}-{depth}"


def _option_text(option: dict) -> str:
    label = str(option.get("label") or "")
    effect = str(option.get("effect") or "")
    return f"{label}: {effect}" if effect else label


def _context_of(fields: dict) -> str:
    lines = []
    for name, key in (("Context", "context"), ("Risk", "risk")):
        value = fields.get(key)
        if isinstance(value, str) and value.strip():
            lines.append(f"{name}: {value.strip()}")
    evidence = fields.get("evidence")
    if isinstance(evidence, list) and evidence:
        lines.append("Evidence: " + "; ".join(str(e) for e in evidence))
    return "\n".join(lines)


def build_request(
    row: dict,
    classified: dict,
    *,
    run_id: str,
    output_dir: str,
    worktree: str | None = None,
    depth: str | None = None,
) -> dict[str, Any]:
    """The ``decide-request/1`` object for one stored ask: one decision with its options in order.

    ``config`` names the depth (``quick`` is ``quick-t3``), the category's depth when ``depth`` is
    None; the request holds no model id. While ``DEPTHS_READY`` is off ``config`` is ``v0``.

    The question and the option labels are the sweep's sanitized copy, so they are word for word
    against the stored ledger text, not necessarily against the worker's raw text. The asker's
    ``Recommend:`` line (label, authority, reason) is never written into the request, so Decide
    answers independently and a later disagreement means something; no key of the contract's
    ``FORBIDDEN_FIELDS`` is produced. ``worktree`` is the absolute path of the worker's checkout
    (``origin.worktree``): the run reads the files of the question there, while ``output_dir`` stays
    in the Coordinator checkout.
    """
    fields = _fields_of(classified)
    options = _options_of(fields)
    depth = depth or default_depth(classified)
    question = str(fields.get("question") or row.get("question") or "")
    origin: dict[str, Any] = {
        "kind": "ask-ledger",
        "ask_id": row["ask_id"],
        "labels": [str(o.get("label") or "") for o in options],
    }
    if worktree:
        origin["worktree"] = worktree
    return {
        "schema": REQUEST_SCHEMA,
        "run_id": run_id,
        "output_dir": output_dir,
        "repo": REPO,
        "config": CONFIG
        if not DEPTHS_READY
        else ("quick-t3" if depth == "quick" else depth),
        "origin": origin,
        "decisions": [
            {
                "id": "d1",
                "title": question[:TITLE_CHARS],
                "question": question,
                "options": [
                    {"id": f"o{i}", "text": _option_text(o)}
                    for i, o in enumerate(options, 1)
                ],
                "context": _context_of(fields),
            }
        ],
    }


# ------------------------------------------------------------------------------ routing


def normalise(text: Any) -> str:
    """Lower case with the spaces collapsed: the text two asks are compared by."""
    return " ".join(str(text or "").lower().split())


def reserved_match(texts: list[str]) -> str | None:
    """The first entry of ``RESERVED_WORDS`` that one of ``texts`` contains, else None.

    The match is case-insensitive and word by word: every word of an entry is a stem, and the
    words of the text must follow each other, so ``approv the plan`` matches "approve the plan" and
    ``clos the issue`` matches "closing the issue".
    """
    for entry in RESERVED_WORDS:
        stems = entry.split()
        for text in texts:
            words = _WORD.findall(str(text or "").lower())
            for start in range(len(words) - len(stems) + 1):
                if all(words[start + i].startswith(s) for i, s in enumerate(stems)):
                    return entry
    return None


def is_repeat(
    row: dict,
    classified_by_ask: dict[str, dict],
    decided_events: list[dict],
    attempt: str,
    *,
    pipeline: str | None = None,
    config: str | None = None,
) -> bool:
    """True when an earlier ``answer`` of Decide already covers this ask (the ``repeat`` token).

    Two cases: another ``decided`` line of the same ask id with route ``answer`` (a line written by
    this run's own ``pipeline``, ``config`` and ``attempt`` never counts, which is the case a second
    ``route`` call meets), or another ask of the same worktree with the same normalised question
    text that has such a line. ``classified_by_ask`` maps an ask id to its ``classified`` event with
    the key ``worktree`` added by the caller from the ledger row; a line of route ``escalate``
    never counts.
    """
    ask_id = row["ask_id"]

    def is_own(line: dict) -> bool:
        return (
            line.get("attempt") == attempt
            and (pipeline is None or line.get("pipeline") == pipeline)
            and (config is None or line.get("config") == config)
        )

    answered = [
        line
        for line in decided_events
        if line.get("route") == "answer" and not is_own(line)
    ]
    if any(line.get("ask_id") == ask_id for line in answered):
        return True
    mine = normalise(
        _fields_of(classified_by_ask.get(ask_id)).get("question") or row.get("question")
    )
    if not mine:
        return False
    answered_ids = {line.get("ask_id") for line in answered}
    for other_id, other in classified_by_ask.items():
        if other_id == ask_id or other_id not in answered_ids:
            continue
        if other.get("worktree") != row.get("worktree"):
            continue
        if normalise(_fields_of(other).get("question")) == mine:
            return True
    return False


def _row_of(result: dict | None) -> dict | None:
    rows = result.get("decisions") if isinstance(result, dict) else None
    if not isinstance(rows, list):
        return None
    dicts = [r for r in rows if isinstance(r, dict)]
    return next((r for r in dicts if r.get("id") == "d1"), dicts[0] if dicts else None)


def _pick(facts: dict) -> tuple[str | None, str | None, str | None]:
    """``(option id, option label, confidence)`` of Decide's pick, each None when not usable."""
    row = _row_of(facts.get("result"))
    request = facts.get("request")
    confidence = row.get("confidence_level") if row else None
    if not row or not isinstance(request, dict):
        return None, None, confidence
    decisions = request.get("decisions")
    decision = decisions[0] if isinstance(decisions, list) and decisions else {}
    ids = [o.get("id") for o in decision.get("options") or [] if isinstance(o, dict)]
    pick = row.get("pick_option_id")
    if not isinstance(pick, str) or pick not in ids:
        return None, None, confidence
    labels = (request.get("origin") or {}).get("labels") or []
    label = labels[ids.index(pick)] if ids.index(pick) < len(labels) else None
    return pick, label, confidence


def _rule(facts: dict) -> tuple[str, str | None]:
    """The reason the written rule gives with the live gate ignored, and the reserved entry matched."""
    if facts.get("closed"):
        return "ask_closed", None
    # ``dispatch`` is the proven worker assignment (``decide_worker.prove``), not the ledger's field
    if facts.get("kind") not in ("dispatch", "marker") or not facts.get("dispatch"):
        return "not_dispatch", None
    if facts.get("person_typed"):
        return "person_typed", None
    category = facts.get("category")
    if category not in CATEGORIES:
        return "no_category", None
    quality = facts.get("quality") or []
    if BAD_QUALITY & set(quality):
        return "bad_quality", None
    if category in RESERVED_CATEGORIES:
        return "category_reserved", None
    texts = [
        facts.get("question") or "",
        *(facts.get("option_labels") or []),
        *(facts.get("option_effects") or []),
    ]
    matched = reserved_match(texts)
    if matched:
        return "reserved_action", matched
    if facts.get("multi_select") or "multi_question" in quality:
        return "multi_question", None
    if facts.get("repeat"):
        return "repeat", None
    result = facts.get("result")
    if not isinstance(result, dict):
        return "no_result", None
    if result.get("state") != "READY":
        return "not_ready", None
    request = facts.get("request")
    built = request.get("config") if isinstance(request, dict) else None
    if result.get("config") != built:
        return "unknown_config", None
    if result.get("verified") is False:  # a quick run checks no evidence
        return "not_verified", None
    row = _row_of(result)
    if row is None or row.get("status") in ("failed", "BLOCKED"):
        return "row_failed", None
    pick_id, pick_label, confidence = _pick(facts)
    if pick_id is None:
        return "no_pick", None
    if confidence != "high":
        return "confidence_low", None
    recommend = facts.get("recommend")
    label = recommend.get("label") if isinstance(recommend, dict) else None
    if isinstance(label, str) and normalise(label) not in ("", "none"):
        if normalise(label) != normalise(pick_label):
            if facts.get("worker_confidence") != "high":
                return "disagrees", None
    if facts.get("released"):  # every check passed, but nothing can be delivered
        return "no_terminal", None
    return "ok", None


def route(facts: dict) -> dict[str, Any]:
    """Apply the written escalation rule to one ask and its Decide result (``facts`` is a plain dict).

    Keys of ``facts``: ``closed`` (the ask is no longer open), ``kind``, ``dispatch`` (the proven
    worker assignment, else None), ``person_typed``, ``released`` (the worker's terminal is
    released), ``category``, ``quality``, ``question``,
    ``option_labels``, ``option_effects``, ``multi_select``, ``repeat``, ``result`` (the parsed
    ``result.json`` or None), ``request`` (the parsed ``request.json``), ``recommend`` (the asker's
    ``{label, authority, reason}`` or None), ``worker_confidence`` (None or a level) and ``live``.
    ``would_route`` and ``would_reason`` are what the rule gives with the live gate ignored; the
    route is ``answer`` only when that is ``answer`` and ``live`` is true, else ``escalate`` with the
    reason ``shadow_phase`` when only the gate stopped it.
    """
    reason, matched = _rule(facts)
    would_route = "answer" if reason == "ok" else "escalate"
    pick_id, pick_label, confidence = _pick(facts)
    if would_route == "answer" and not facts.get("live"):
        final_route, final_reason = "escalate", "shadow_phase"
    else:
        final_route, final_reason = would_route, reason
    return {
        "route": final_route,
        "reason": final_reason,
        "would_route": would_route,
        "would_reason": reason,
        "matched": matched,
        "pick_id": pick_id,
        "pick_label": pick_label,
        "confidence": confidence,
    }


# ------------------------------------------------------------------------ reply texts

REPLY_KINDS = ("decide", "fact", "owner")
ACK_LINE = "Acknowledge this answer as WC-12 says."
MAX_RATIONALE_WORDS = 150
_DECIDE_PARTS = frozenset({"pick", "confidence", "rationale"})
_FACT_PARTS = frozenset({"fact", "sources"})
_OWNER_PARTS = frozenset({"resolved"})


class ReplyRefused(ValueError):
    """The reply text cannot be built; ``reason`` is the token the command prints."""

    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


def _get(source: Any, key: str) -> Any:
    if isinstance(source, dict):
        return source.get(key)
    return getattr(source, key, None)


def reply_text(kind: str, **parts: Any) -> str:
    """The text the coordinator sends a worker with ``orca orchestration reply``: one of three kinds.

    ``decide`` (parts ``pick``, ``confidence``, ``rationale``): a labelled Decide recommendation, never
    the owner's answer; it carries no other Decide field. ``fact`` (parts ``fact``, ``sources``): a
    cited fact labelled "Not an owner decision", refused with no source (owner answer OD-2, issue
    917: the receiving worker checks the cited source itself). ``owner`` (part ``resolved``, the
    folded ledger answer of the ask: ``status``, ``answer``, ``channel``, ``evidence_at``): the
    owner's recorded words, quoted verbatim with channel and date; ``resolved`` is what the fold
    applies, so a later valid ``corrected`` event wins over the first answer. It is refused unless
    that effective status is ``answered``. Every text ends with the acknowledgement line.
    Raises ``ReplyRefused``.
    """
    allowed = {"decide": _DECIDE_PARTS, "fact": _FACT_PARTS, "owner": _OWNER_PARTS}.get(
        kind
    )
    if allowed is None:
        raise ReplyRefused("unknown_kind")
    extra = sorted(set(parts) - allowed)
    if extra:
        raise ReplyRefused(f"unknown_part:{extra[0]}")
    if kind == "decide":
        lines = _decide_lines(parts)
    elif kind == "fact":
        lines = _fact_lines(parts)
    else:
        lines = _owner_lines(parts)
    return "\n".join([*lines, ACK_LINE])


_SHELL_CHARS = re.compile(r"[$`\\;|&<>!]")


def typed_line(code: str, question: str, **parts: Any) -> str:
    """The one line typed into a worker's terminal for a screen question (parts as for ``decide``).

    It starts with ``[coordinator]`` so it is never read as the person's words, and it holds no line
    break, control character or character a shell would act on, so it runs nothing if the pane turned
    out to be a bare shell. Raises ``ReplyRefused``.
    """
    short = " ".join(question.split())[:TITLE_CHARS]
    text = f'[coordinator] For your question {code} ("{short}"): '
    text = _SHELL_CHARS.sub("", text + " ".join(_decide_lines(parts)))
    return " ".join("".join(c if c.isprintable() else " " for c in text).split())


def _decide_lines(parts: dict) -> list[str]:
    pick = str(parts.get("pick") or "").strip()
    if not pick:
        raise ReplyRefused("no_pick")
    if parts.get("confidence") != "high":
        raise ReplyRefused("confidence_not_high")
    words = str(parts.get("rationale") or "").split()
    why = " ".join(words[:MAX_RATIONALE_WORDS])
    return [
        "Decide recommendation (not an owner decision; the owner has not reviewed it yet).",
        f"Pick: {pick}",
        "Confidence: high",
        f"Why: {why}",
        "The owner sees this in the next report; a later message from the coordinator "
        "overrules it.",
    ]


def _fact_lines(parts: dict) -> list[str]:
    fact = str(parts.get("fact") or "").strip()
    sources = [str(s).strip() for s in parts.get("sources") or [] if str(s).strip()]
    if not fact:
        raise ReplyRefused("no_fact")
    if not sources:
        raise ReplyRefused("no_source")
    return [
        "Not an owner decision.",
        f"Fact: {fact}",
        *(f"Source: {s}" for s in sources),
        "Check each cited source yourself before you act: read the file, search it, or run "
        "git show on it.",
    ]


def _owner_lines(parts: dict) -> list[str]:
    resolved = parts.get("resolved")
    answer = _get(resolved, "answer")
    if (
        resolved is None
        or _get(resolved, "status") != "answered"
        or not isinstance(answer, str)
        or not answer
    ):
        raise ReplyRefused("not_answered")
    return [
        "Owner answer, quoted from the ledger.",
        answer,
        f"Channel: {_get(resolved, 'channel')}",
        f"Date: {_get(resolved, 'evidence_at') or 'unknown'}",
    ]
