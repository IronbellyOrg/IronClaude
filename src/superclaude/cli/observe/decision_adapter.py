"""Read-only dashboard adapter of the outstanding-decision ledger (issue 989, requirements 10.3).

Two jobs, both without any I/O:

* ``dashboard_rows`` maps the ``decisions-view/1`` items that ``asks.decision_view.build_view``
  returns to dashboard rows with the fields of requirements 10.3. A row copies the view item's
  fields unchanged (``SHARED_FIELDS``): status, age and time to answer are never derived a second
  time here. A value the view does not hold shows as ``UNAVAILABLE``, a marker that is neither
  zero nor an empty string (requirements 10.4: absent data is "shown as unavailable, not
  simulated").
* ``submit_answer`` is the future ``ledger-answer/1`` entry point. While
  ``decision_record.DASHBOARD_ANSWERS_RELEASED`` is False (version 1; read at call time, never
  copied, never flipped here) it accepts no answer: it returns the refusal ``dashboard_not_released``
  (the token requirements 7.1 gives ``asks answer --channel dashboard``; it is none of the six
  result values, which requirement 10.3 defines for the released path) and touches nothing.

The observer's rules hold here too. No Orca call: this module does not import ``adapter.py``,
``subprocess`` or ``os``, takes no runner and writes no file. No closing writer exists in this
plan, so even with the flag True the answer path stops at validation and returns ``unavailable``
(requirements 10.3: an unavailable canonical source "applies nothing"); ``applied`` is never
returned by this module.

Relation to ``questions.py``: ``QuestionRecord`` stays the one model of an Orca question row
(retained by ``(Run id, message.id)``, with no closure source, so it never closes anything). This
module builds no question row and keeps no copy of one. An Orca question reaches an ask only
through ``proven``: a mapping from the question key ``QuestionRecord.key`` to the detector ask id,
which the caller has proven (requirements 10.3: "only after an adapter proves its mapping to the
detector ask id. Never join by question text."). A key without a proof, or a proof naming an ask
the view does not hold, joins nothing. ``question_line`` applies the 400 character payload cap of
``parse._read_payload`` (``ASK_CAP``, the same sanitize, strip and ``...`` cut) to the one-line
form of the question; the question as the ledger stores it stays in ``question`` (requirements
10.3: "the exact question"). The ledger stores it in the sweep-cleaned form (``sanitize`` of
``sweep/report.py``: line breaks folded; backslash, pipe, angle and square brackets escaped), not as
the worker wrote it.

Declared scaffolding for the future dashboard: no production code calls this module yet.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from superclaude.cli.asks import decision_record
from superclaude.cli.asks.decision_record import MAX_EVENT_BYTES, PIPELINES
from superclaude.cli.asks.decision_view import SCHEMA as VIEW_SCHEMA
from superclaude.cli.observe.parse import ASK_CAP
from superclaude.cli.observe.sanitize import sanitize

UNAVAILABLE = (
    "UNAVAILABLE"  # a measurement or fact the view does not hold (never 0, never "")
)

# View item fields copied into a row unchanged (requirements 10.2 and 10.3).
SHARED_FIELDS = (
    "code",
    "ask_id",
    "worktree",
    "session",
    "run",
    "dispatch",
    "kind",
    "question",
    "options",
    "payload_hash",
    "source",
    "asked_at",
    "age_s",
    "status",
    "flags",
    "flag_words",
    "possible_duplicates",
    "source_retired",
    "category",
    "complexity",
)

# ------------------------------------------------------------------ the dashboard rows


def question_line(text: Any) -> str:
    """The one-line display form of a question, cut as ``parse._read_payload`` cuts ``ask``.

    ``UNAVAILABLE`` when there is no text (an ask whose ``asked`` line is not in any source).
    """
    if not isinstance(text, str):
        return UNAVAILABLE
    line = sanitize(text, "line").strip()
    if not line:
        return UNAVAILABLE
    return line if len(line) <= ASK_CAP else line[: ASK_CAP - 3] + "..."


def _mark(value: Any) -> Any:
    """``value``, or ``UNAVAILABLE`` when the view holds none. A real 0 or "" is kept."""
    return UNAVAILABLE if value is None else value


def _freshness(view: Mapping, item: Mapping) -> dict:
    """Where the item was read from and how current that read is (requirements 10.2 ``sources``)."""
    found = next((s for s in view["sources"] if s["name"] == item["source"]), None)
    return {
        "name": _mark(item["source"]),
        "path": found["path"] if found else None,
        "read_from": _mark(found["read_from"] if found else None),
        "status": _mark(found["status"] if found else None),
        "scan_at": _mark(view["scan_at"]),
        "generated_at": view["generated_at"],
        "complete": view["complete"],
        "coverage": list(view["coverage"]),
    }


def _pipelines(decided: list) -> list[dict]:
    """The Decide results of one ask, grouped by pipeline in ``PIPELINES`` order.

    A pipeline with no result still gets one entry, every field ``UNAVAILABLE``, so a missing
    measurement is never read as zero. Results are copied as the view holds them.
    """
    out: list[dict] = []
    for pipeline in PIPELINES:
        results = [d for d in decided if d.get("pipeline") == pipeline]
        for d in results:
            out.append(
                {
                    "pipeline": pipeline,
                    "config": d["config"],
                    "attempt": d["attempt"],
                    "status": _mark(d.get("status")),
                    "recommendation": _mark(d.get("answer")),
                    "tokens": _mark(d.get("tokens")),
                    "seconds": _mark(d.get("seconds")),
                    "result_ref": _mark(d.get("result_ref")),
                    "at": d.get("at"),
                    "by": d.get("by"),
                    "event_id": d.get("event_id"),
                }
            )
        if not results:
            out.append(
                {
                    "pipeline": pipeline,
                    "config": UNAVAILABLE,
                    "attempt": UNAVAILABLE,
                    "status": UNAVAILABLE,
                    "recommendation": UNAVAILABLE,
                    "tokens": UNAVAILABLE,
                    "seconds": UNAVAILABLE,
                    "result_ref": UNAVAILABLE,
                    "at": None,
                    "by": None,
                    "event_id": None,
                }
            )
    return out


def _detail(item: Mapping) -> dict:
    """The row detail (requirements 10.3): the human answer verbatim, its channel and location,
    its time, and the separate per-pipeline recommendations and measurements.

    The answer fields are None while the ask is open or withdrawn without an answer; they are
    copied from ``item["answer"]``, so time to answer and its reason are the fold's own values.
    """
    answer = item["answer"] or {}
    return {
        "answer": answer.get("answer"),
        "channel": answer.get("channel"),
        "location": answer.get("evidence"),
        "answer_at": answer.get("evidence_at"),
        "match": answer.get("match"),
        "time_to_answer_s": answer.get("time_to_answer_s"),
        "time_to_answer_reason": answer.get("time_to_answer_reason"),
        "pipelines": _pipelines(item["decided"]),
    }


def dashboard_rows(
    view: Mapping, proven: Mapping[tuple, str] | None = None
) -> list[dict]:
    """One dashboard row per ``decisions-view/1`` item, in the view's order.

    A row holds ``SHARED_FIELDS`` unchanged plus: ``question_line`` (the capped one-line form),
    ``discovered_at`` (always ``UNAVAILABLE``: an item carries no record time of its ``asked``
    event, only ``asked_at``; requirements 5.3 says ``asked_at`` is "never scan time" and gives no
    rule for a discovered time, so the adapter does not stand the scan time in for it),
    ``matching_warning`` (the item's flags, candidate words and possible duplicates, as the view
    holds them), ``source_freshness``, ``source_aliases`` (the Orca question keys the caller has
    proven for this ask, ``[{"run", "message_id"}]``) and ``detail``.

    ``proven`` maps an Orca question key ``(Run id, message id)`` to a detector ask id. It is the
    only way a question joins an ask; text is never compared.
    """
    if view.get("schema") != VIEW_SCHEMA:
        raise ValueError(f"not a {VIEW_SCHEMA} view: {view.get('schema')!r}")
    aliases: dict[str, list[dict]] = {}
    for key, ask_id in sorted((proven or {}).items(), key=lambda kv: repr(kv[0])):
        if isinstance(key, tuple) and len(key) == 2 and isinstance(ask_id, str):
            aliases.setdefault(ask_id, []).append({"run": key[0], "message_id": key[1]})
    rows = []
    for item in view["items"]:
        row = {name: item[name] for name in SHARED_FIELDS}
        row.update(
            question_line=question_line(item["question"]),
            discovered_at=UNAVAILABLE,
            matching_warning={
                "flags": item["flags"],
                "words": item["flag_words"],
                "possible_duplicates": item["possible_duplicates"],
            },
            source_freshness=_freshness(view, item),
            source_aliases=aliases.get(item["ask_id"], []),
            detail=_detail(item),
        )
        rows.append(row)
    return rows


def item_for_question(
    view: Mapping, key: tuple, proven: Mapping[tuple, str] | None
) -> Mapping | None:
    """The view item an Orca question joins, or None.

    ``key`` is ``QuestionRecord.key``. The join goes only through ``proven``; two questions with
    the same text, or an ask with the same text as a question, never join without it.
    """
    ask_id = (proven or {}).get(key)
    if not isinstance(ask_id, str):
        return None
    return next((i for i in view["items"] if i["ask_id"] == ask_id), None)


# ------------------------------------------------- the future answer contract (ledger-answer/1)

ANSWER_SCHEMA = "ledger-answer/1"
# The result values of requirements 10.3 (the released path). ``applied`` is never returned here.
RESULTS = ("applied", "ambiguous", "stale", "unauthorized", "unavailable", "oversized")
NOT_RELEASED = (
    "dashboard_not_released"  # the refusal while the flag is False (7.1, 10.1)
)
INVALID = (
    "invalid_request"  # a request that is not a ledger-answer/1 (released path only)
)

ANSWER_REQUIRED = (
    "project_id",
    "worktree",
    "ask_id",
    "expected_payload_hash",
    "response_id",
    "answer",
)
ANSWER_OPTIONAL = ("selected_options",)
_HASH = re.compile(r"[0-9a-f]{64}")


@dataclass(frozen=True)
class LedgerAnswer:
    """``ledger-answer/1`` (requirements 10.3). The adapter adds actor, time and the verified
    origin receipt server-side; the client does not send them."""

    project_id: str
    worktree: str  # registered worktree name
    ask_id: str
    expected_payload_hash: str  # the ``asked`` payload hash the client saw
    response_id: str  # one id per human response; a retry repeats it
    answer: str
    selected_options: tuple[int, ...] | None = None  # zero-based option indices


@dataclass(frozen=True)
class AnswerResult:
    """``result`` is one of ``RESULTS``, ``NOT_RELEASED`` or ``INVALID``. Nothing is applied by
    this module, so ``event_id`` is always None."""

    result: str
    reason: str = ""
    response_id: str | None = None
    event_id: str | None = None


def validate_answer(raw: Any) -> LedgerAnswer | str:
    """The ``LedgerAnswer`` of ``raw``, or the reason ``raw`` is not a ``ledger-answer/1``.

    Reasons: ``not_object``, ``missing_field:<key>``, ``bad_field:<key>``, ``unknown_field:<key>``.
    """
    if not isinstance(raw, Mapping):
        return "not_object"
    for key in ANSWER_REQUIRED:
        if key not in raw:
            return f"missing_field:{key}"
    for key in raw:
        if key not in ANSWER_REQUIRED + ANSWER_OPTIONAL:
            return f"unknown_field:{key}"
    for key in ANSWER_REQUIRED:
        value = raw[key]
        if not isinstance(value, str) or (key != "answer" and not value):
            return f"bad_field:{key}"
    if _HASH.fullmatch(raw["expected_payload_hash"]) is None:
        return "bad_field:expected_payload_hash"
    chosen = raw.get("selected_options")
    if chosen is not None and not (
        isinstance(chosen, (list, tuple))
        and all(
            isinstance(i, int) and not isinstance(i, bool) and i >= 0 for i in chosen
        )
    ):
        return "bad_field:selected_options"
    return LedgerAnswer(
        **{key: raw[key] for key in ANSWER_REQUIRED},
        selected_options=None if chosen is None else tuple(chosen),
    )


def submit_answer(
    raw: Any, view: Mapping, *, authenticated: bool = False
) -> AnswerResult:
    """Accept no dashboard answer while ``DASHBOARD_ANSWERS_RELEASED`` is False; write nothing.

    Released path (specified, not built: this plan never releases it), in this order:
    a malformed request is ``invalid_request``; an answer whose UTF-8 text alone exceeds
    ``MAX_EVENT_BYTES`` is ``oversized`` (requirements 6.4); a caller without the released
    authentication proof is ``unauthorized``; an ask the view does not hold is ``unavailable``;
    an ``expected_payload_hash`` that differs from the view item's is ``stale`` (the
    ``hash_mismatch`` case). Anything that passes is still ``unavailable``: no canonical writer is
    connected here, and requirements 10.3 says an unavailable source "applies nothing". The
    ``ambiguous`` value belongs to the released writer's code matching and is not produced here.
    This function has no path, no file and no runner, so none of these results writes anything.
    """
    if (
        not decision_record.DASHBOARD_ANSWERS_RELEASED
    ):  # read at call time, never copied
        return AnswerResult(NOT_RELEASED, "DASHBOARD_ANSWERS_RELEASED is False")
    answer = validate_answer(raw)
    if isinstance(answer, str):
        return AnswerResult(INVALID, answer)
    sent = answer.response_id
    if len(answer.answer.encode("utf-8", "surrogatepass")) > MAX_EVENT_BYTES:
        return AnswerResult("oversized", "answer is over MAX_EVENT_BYTES", sent)
    if not authenticated:
        return AnswerResult("unauthorized", "no released authentication proof", sent)
    item = next((i for i in view["items"] if i["ask_id"] == answer.ask_id), None)
    if item is None:
        return AnswerResult("unavailable", "ask not in the view", sent)
    if answer.expected_payload_hash != item["payload_hash"]:
        return AnswerResult("stale", "hash_mismatch", sent)
    return AnswerResult("unavailable", "no canonical writer connected", sent)
