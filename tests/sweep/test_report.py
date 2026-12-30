"""Tests for the pure renderer of ``superclaude sweep`` (DESIGN section 11, ``test_report.py`` row).

Covers FR-011, FR-016, NFR-005, NFR-008, NFR-015, SP-23, SP-24, the FR-020 header line,
FR-006 (rule 6 wording), SP-16, WC-13, SPEC section 11 remote coverage, the D9 note, the two
builder decisions (the ten dimensions are Sessions-table columns and never JSON keys;
dimension 9 prints ``frozen`` or ``unknown``, never ``not frozen``, OQ-11), and the two
DESIGN 7.5 cases added by reflect run 2 (the set-union session count and the three renderer
bans).

``SweepResult`` objects are built directly from ``models`` (a ``ClassifiedRow`` per row), or
through ``classify`` and ``classify_all`` where the case is about a classifier outcome. No
test here starts a process (the autouse guard in ``conftest.py`` enforces that). Fixed strings
are written out as literals taken from DESIGN, so a changed constant in ``report.py`` or
``classify.py`` fails here instead of passing silently.
"""

from __future__ import annotations

import dataclasses
import json
import re
import unicodedata
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.observe import sweepfile
from superclaude.cli.sweep import report
from superclaude.cli.sweep.classify import (
    NOTE_INVALID_CONTRACT,
    NOTE_NO_CONTRACT,
    RULES,
    classify,
    classify_all,
    policy_of,
    safe_to_close,
)
from superclaude.cli.sweep.models import (
    CLASSES,
    AskEvidence,
    Classification,
    ClassifiedRow,
    ContractRecord,
    OrcaObservation,
    PackageRecord,
    SafeToClose,
    SessionRow,
    SourceCoverage,
    SweepContext,
    SweepInput,
    SweepResult,
    TranscriptTail,
    WorktreeState,
)
from superclaude.contracts import progress as progress_contract

# --- Class names (models.CLASSES) and fixed strings, byte-exact from DESIGN 7.5 and 7.2 ----
WAITING = "waiting on a person"
STALLED = "stalled (proved)"
FENCED = "fenced"
WORKING = "working"
FINISHED = "finished"
IDLE = "idle"
PERSON_ACTIVE = "person session (active)"
UNKNOWN = "could not determine"
SILENT = "live but silent"

NO_RECORDS = "No matching records. This is not an all-clear."
BOUND_LINE = "[Show cap or time budget reached; row total is a lower bound]"
PAGE_LINE = "[Orca rows: worker list not read in full; total is a lower bound (see Source coverage)]"
WORKTREES_BANNER = "[child worktrees not discovered: Orca unavailable; worktree count is a lower bound]"
# DESIGN 7.5, second form: Orca answered but the ``orca worktree ps`` source is unscanned.
# ``full_result`` carries that source row with the reason "orca call failed (exit 1)".
WORKTREES_PS_BANNER = (
    "[child worktrees not discovered: orca worktree ps unscanned "
    "(orca call failed (exit 1)); worktree count is a lower bound]"
)
SP24 = "Stalled and fenced are not observed in Phase 1; a zero count does not mean none occurred."
SP16 = "could not join Orca workers to transcripts (tab map empty or stale)"
WC13 = "WC-13 violation, review"
ORIGIN_NOT_PROVED = (
    "origin not proved: no tab-map entry; may be a worker of a Run outside the scope"
)
SCOPE_LOWER_BOUND = "(lower bound: remote hosts not scanned)"
UNSCANNED_CONTRACT = "unscanned: contract not readable"

# The headings of DESIGN 7.5 in order; the Sessions heading carries (shown/total).
HEADINGS = [
    "## Source coverage",
    "## Waiting on a person (a)",
    "## Asks waiting for the owner",
    "## Waiting on a person (b)",
    "### Ready Tasks needing ownership review (creator not observable in Phase 1)",
    "## Could not determine",
    "## Retained problems",
    "## Sessions",
    "## Worktrees",
    "## Historical sessions",
    "## Shift Brief",
    "## What I could not determine",
]

SESSION_COLUMNS = [
    "ID",
    "Lifecycle",
    "Phase",
    "Health",
    "Approval",
    "Freshness",
    "Result",
    "Admission",
    "Evidence packet",
    "Policy",
    "Tests/review",
    "Class",
    "Rule",
    "Evidence",
    "Safe to close (terminal / worktree)",
    "Notes",
    "Next inspection",
]

UTC = timezone.utc
HOUR = timedelta(hours=1)
MINUTE = timedelta(minutes=1)
HTML_PAYLOAD = '<button>b</button> <form> <input> <a href="http://x">l</a>'


def distinct(n: int) -> str:
    return f"Distinct affected sessions: {n} (set union, not a sum)"


# --- Builders -----------------------------------------------------------------------------


def make_ctx(
    now: datetime, window: timedelta = 6 * HOUR, runs: tuple[str, ...] = ("R1",)
) -> SweepContext:
    return SweepContext(
        now=now,
        window=window,
        window_start=now - window,
        root=Path("/sweep-root"),
        runs=runs,
    )


@pytest.fixture
def ctx(fixed_now) -> SweepContext:
    assert fixed_now == datetime(2026, 11, 8, 12, 0, 0, tzinfo=UTC)
    return make_ctx(fixed_now)


def obs(dispatch: str = "D1", **kw) -> OrcaObservation:
    kw.setdefault("run", "R1")
    return OrcaObservation(dispatch=dispatch, **kw)


def srow(row_id: str = "orca:D1", **kw) -> SessionRow:
    base = dict(
        id=row_id.split(":", 1)[-1],
        person_started=None,
        orca=None,
        contract=None,
        transcript_path=None,
        transcript_readable=None,
        last_activity=None,
        gate_policy=None,
        row_id=row_id,
    )
    base.update(kw)
    return SessionRow(**base)


def crow(
    row_id: str,
    class_name: str,
    rule: str,
    *,
    kind: str | None = None,
    evidence: str = "evidence",
    notes: tuple[str, ...] = (),
    orca: OrcaObservation | None = None,
    contract: ContractRecord | None = None,
    person: bool | None = None,
    policy: str | None = None,
    last: datetime | None = None,
    **dims,
) -> ClassifiedRow:
    """A ``ClassifiedRow`` written out by hand (the renderer is a pure function of it)."""
    row = srow(
        row_id,
        person_started=person,
        orca=orca,
        contract=contract,
        last_activity=last,
        **dims,
    )
    return ClassifiedRow(
        row=row,
        classification=Classification(class_name, kind, rule, evidence, tuple(notes)),
        policy=policy,
        safe=SafeToClose(
            "could not determine",
            "could not determine",
            "terminal: not observed; worktree: not observed",
        ),
    )


def real(row: SessionRow, ctx: SweepContext) -> ClassifiedRow:
    """A ``ClassifiedRow`` produced by the real classifier, for the classifier-driven cases."""
    return ClassifiedRow(
        row=row,
        classification=classify(row, ctx),
        policy=policy_of(row),
        safe=safe_to_close(row, None),
    )


def wtree(path: str, **kw) -> WorktreeState:
    base = dict(
        path=path,
        status_read=True,
        uncommitted=False,
        unpushed=False,
        dev_tasks_unsaved=False,
        changed_paths=(),
        packages=(),
        shared_package_ids=(),
        frozen=None,
    )
    base.update(kw)
    return WorktreeState(**base)


def base_sources() -> tuple[SourceCoverage, ...]:
    return (
        SourceCoverage("orca worker-list R1", "read", 5, None),
        SourceCoverage("remote hosts", "unknown", None, None),
    )


def result_of(
    ctx: SweepContext,
    rows=(),
    *,
    worktrees=(),
    sources=None,
    orca_available: bool = True,
    orca_binary: str = "orca-ide",
    orca_version: str | None = None,
    truncated: bool = False,
    bound_reached: int = 0,
) -> SweepResult:
    rows = tuple(rows)
    counts = {name: 0 for name in CLASSES}
    for r in rows:
        counts[r.classification.class_name] += 1
    summary: dict[str, object] = {
        "counts": counts,
        "bound_reached": bound_reached,
        "visible": len(rows) - counts[IDLE],
        "historical": counts[IDLE],
        "total": len(rows),
        "total_is_lower_bound": True,
    }
    return SweepResult(
        rows=rows,
        worktrees=tuple(worktrees),
        waiting_a=tuple(
            r.row.row_id for r in rows if r.classification.waiting_kind == "a"
        ),
        waiting_b=tuple(
            r.row.row_id for r in rows if r.classification.waiting_kind == "b"
        ),
        summary=summary,
        context=ctx,
        sources=base_sources() if sources is None else tuple(sources),
        orca_available=orca_available,
        orca_binary=orca_binary,
        orca_version=orca_version,
        truncated=truncated,
        collected_start=ctx.now - MINUTE,
        collected_end=ctx.now,
    )


def full_result(ctx: SweepContext) -> SweepResult:
    """Every section populated, with rows and paths under ``.dev/tasks/`` and HTML payloads."""
    n = ctx.now
    contract_path = Path("/wt/.dev/tasks/to-do/pkg-a/return-contract.yaml")
    rows = [
        crow(
            "orca:A1",
            WAITING,
            "blocked_contract",
            kind="a",
            evidence=f"blocked contract {contract_path} {HTML_PAYLOAD}",
            orca=obs("A1", worktree_path="/wt/.dev/tasks/odd"),
            contract=ContractRecord(
                path=contract_path,
                worker_status="blocked",
                blocked_question=f"Which branch? {HTML_PAYLOAD}",
                mtime=n - 5 * HOUR,
            ),
        ),
        crow(
            "orca:A2",
            WAITING,
            "waiting_signal",
            kind="a",
            evidence="agent_wait is non-null (worker-show agentWait)",
            orca=obs("A2", agent_wait={"w": 1}, agent_wait_since=n - HOUR),
        ),
        crow(
            "orca:B1",
            WAITING,
            "waiting_signal",
            kind="b",
            evidence="frozen plan: contract worker_status failed with STOP code E-HALT-QA",
            orca=obs("B1", status="in_progress"),
            policy="frozen",
        ),
        crow(
            "orca:B2",
            WAITING,
            "waiting_signal",
            kind="b",
            evidence="ready Task: creator not observable; needs ownership review",
            orca=obs("B2", status="ready"),
        ),
        crow(
            "orca:U1",
            UNKNOWN,
            "fallback",
            evidence="no rule 1 to 8 matched",
            notes=(SP16,),
        ),
        crow(
            "orca:U2",
            UNKNOWN,
            "fallback",
            evidence=f"no rule 1 to 8 matched {HTML_PAYLOAD}",
            notes=(WC13,),
            orca=obs("U2", parent="D0"),
        ),
        crow("orca:W1", WORKING, "working", evidence="liveness_verdict live"),
        crow(
            "orca:F1",
            FINISHED,
            "finished",
            evidence=(
                f"Orca outcome succeeded; parsed contract {contract_path} "
                "worker_status succeeded"
            ),
        ),
        crow("orca:S1", STALLED, "orca_exit_proof", evidence="exited, no worker_done"),
        crow("orca:X1", FENCED, "fenced", evidence="fenced_evidence present"),
        crow(
            "transcript:P1",
            PERSON_ACTIVE,
            "person_active",
            evidence="active inside the window",
            person=True,
            notes=(ORIGIN_NOT_PROVED,),
            last=n - 5 * MINUTE,
        ),
        crow(
            "transcript:H1",
            IDLE,
            "idle",
            evidence="no activity inside the window",
            person=True,
            last=n - 30 * HOUR,
        ),
        crow(
            "[x] orca:C1",
            WORKING,
            "working",
            notes=(WC13,),
            orca=obs("C1", parent="D0"),
        ),
    ]
    worktrees = [
        wtree(
            "/wt/one",
            uncommitted=True,
            dev_tasks_unsaved=True,
            changed_paths=(".dev/tasks/to-do/pkg-a/progress.md",),
            packages=(
                PackageRecord(
                    "pkg-b", "to-do", None, True, True, "interrupted-archive"
                ),
            ),
            shared_package_ids=("pkg-c",),
            frozen=True,
            removable="no",
            removable_reason="unsaved path under .dev/tasks/",
        ),
        wtree(
            "/wt/.dev/tasks/odd",
            packages=(PackageRecord("pkg-a", "both", None, False, True, "conflict"),),
            shared_package_ids=("pkg-c",),
            removable="could not determine",
            removable_reason="worktree not observed",
        ),
    ]
    sources = [
        SourceCoverage("orca worker-list R1", "read", 5, None),
        SourceCoverage(
            "orca worktree ps", "unscanned", None, "orca call failed (exit 1)"
        ),
        SourceCoverage("ccsession orca-tabs", "read", None, None),
        SourceCoverage("remote hosts", "unknown", None, None),
    ]
    return result_of(
        ctx,
        rows,
        worktrees=worktrees,
        sources=sources,
        orca_version="1.4.246",
        truncated=True,
        bound_reached=1,
    )


def empty_result(ctx: SweepContext) -> SweepResult:
    return result_of(ctx, sources=())


def sweep_input(
    now: datetime,
    *,
    orca_rows=(),
    contracts=(),
    sources=None,
    truncated: bool = False,
) -> SweepInput:
    return SweepInput(
        orca_rows=tuple(orca_rows),
        contracts=tuple(contracts),
        transcripts=(),
        tab_map=(),
        worktrees=(),
        sources=(
            (
                SourceCoverage("orca worker-list R1", "read", None, None),
                SourceCoverage("ccsession orca-tabs", "read", None, None),
            )
            if sources is None
            else tuple(sources)
        ),
        orca_available=True,
        orca_binary="orca-ide",
        orca_version=None,
        truncated=truncated,
        collected_start=now,
        collected_end=now,
    )


def settled_input(now: datetime, *, sources=None) -> SweepInput:
    """One settled Orca row with its contract (finished) and one guard-refused row."""
    settled = obs("D1", outcome="succeeded", status="completed", worktree_path="/wt/a")
    guard = obs(
        "D2", body_text="guard refused: no admitted contract\naccepted by no one"
    )
    return sweep_input(
        now,
        orca_rows=(settled, guard),
        contracts=(
            ContractRecord(
                path=Path("/wt/a/return-contract.yaml"), worker_status="succeeded"
            ),
        ),
        sources=sources,
    )


# --- Text helpers -------------------------------------------------------------------------

_PIPE = re.compile(r"(?<!\\)\|")


def block(text: str, heading: str) -> str:
    """Lines from the line starting with ``heading`` up to the next ``## `` heading or footer."""
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(heading))
    end = len(lines)
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("## ") or lines[i] == "Inspection only.":
            end = i
            break
    return "\n".join(lines[start:end])


def header_block(text: str) -> str:
    return text.split("## Source coverage", 1)[0]


def split_cells(line: str) -> list[str]:
    return [c.strip() for c in _PIPE.split(line)[1:-1]]


def tables(text: str) -> list[tuple[list[str], list[dict[str, str]]]]:
    """Each Markdown table in ``text`` as (headers, rows as dicts)."""
    groups: list[list[str]] = []
    current: list[str] = []
    for line in text.splitlines():
        if line.startswith("|"):
            current.append(line)
        elif current:
            groups.append(current)
            current = []
    if current:
        groups.append(current)
    out = []
    for group in groups:
        headers = split_cells(group[0])
        body = [dict(zip(headers, split_cells(line))) for line in group[2:]]
        out.append((headers, body))
    return out


def headings_of(text: str) -> list[str]:
    heads = [line for line in text.splitlines() if line.startswith("#")]
    return [re.sub(r" \(\d+/\d+\)$", "", h) for h in heads]


def sessions_table(text: str) -> list[dict[str, str]]:
    return tables(block(text, "## Sessions"))[0][1]


def json_keys(value: object) -> set[str]:
    if isinstance(value, dict):
        return set(value) | {k for v in value.values() for k in json_keys(v)}
    if isinstance(value, list):
        return {k for v in value for k in json_keys(v)}
    return set()


# ===========================================================================================
# Layout: heading order (FR-011), SECTIONS, last line
# ===========================================================================================


@pytest.mark.parametrize("build", [full_result, empty_result], ids=["full", "empty"])
def test_heading_order_equals_section_7_5(ctx, build):
    text = report.render(build(ctx), ctx)
    assert headings_of(text) == HEADINGS
    assert re.search(r"(?m)^## Sessions \(\d+/\d+\)$", text)


def test_sections_tuple_has_thirteen_functions_and_render_joins_them(ctx):
    result = full_result(ctx)
    assert len(report.SECTIONS) == 13  # twelve, plus the asks group of issue 980
    assert report.render(result, ctx) == (
        "\n\n".join(section(result, ctx) for section in report.SECTIONS) + "\n"
    )


# ===========================================================================================
# Asks waiting for the owner (issue 980, WORKER-CONTRACT.md S14)
# ===========================================================================================

ASKS = "## Asks waiting for the owner"


def an_ask(**kw) -> AskEvidence:
    base = dict(
        ask_id="ask1:S1:rec:u-1#0",
        kind="marker",
        question="Merge PR 12?",
        record_uuid="u-1",
        record_ts=datetime(
            2026, 11, 8, 11, 40, tzinfo=UTC
        ),  # 20 minutes before ctx.now
    )
    base.update(kw)
    return AskEvidence(**base)


def ask_row(
    row_id: str = "transcript:S1", *asks: AskEvidence, last: datetime | None = None
) -> ClassifiedRow:
    return crow(
        row_id,
        WAITING,
        "terminal_ask",
        kind="a",
        asks=asks,
        transcript_readable=True,
        last=last,
    )


def test_marker_ask_is_listed_with_age_flag_and_the_question(ctx):
    result = result_of(ctx, [ask_row("transcript:S1", an_ask())])
    text = report.render(result, ctx)
    ((headers, body),) = tables(block(text, ASKS))
    assert headers == [
        "Ask ID",
        "Handle",
        "Kind",
        "Age",
        "Past limit",
        "Question",
        "Options",
    ]
    assert body == [
        {
            "Ask ID": "ask1:S1:rec:u-1#0",
            "Handle": "transcript:S1",
            "Kind": "marker",
            "Age": "20m",
            "Past limit": "yes",
            "Question": "Merge PR 12?",
            "Options": "none",
        }
    ]
    assert "Delivery limit: 10 minutes" in block(text, ASKS)
    # the row is in the asks group, not repeated as a contract question
    assert "transcript:S1" not in block(text, "## Waiting on a person (a)")
    payload = report.to_json(result, ctx, "/r.md")
    assert (
        payload["asks"]
        == [
            {
                "ask_id": "ask1:S1:rec:u-1#0",
                "kind": "marker",
                "row_id": "transcript:S1",
                "question": "Merge PR 12?",
                "options": [],
                "record_time": "2026-11-08T11:40:00Z",
                "age_seconds": 1200,
                "past_limit": True,
                "past_degraded_limit": True,  # 20 minutes old, past the 15 minute reading too
                "moved_on": False,
                "multi_select": False,
                "alias": None,
                "project_key": None,  # this row has no transcript file
                "project_folder": None,
                "source_path": None,
                "quality": [],
                "repairs": None,
                "fields": None,
                "expired": False,
            }
        ]
    )


def test_an_ask_with_a_source_path_a_quality_list_and_a_repair_link_is_serialised(ctx):
    ask = an_ask(
        ask_id="ask1:S1:tu:toolu_9#0",
        kind="file",
        source_path="/work/holds/hold-1.md",
        quality=("T2", "unannounced"),
        repairs="ask1:S1:rec:u-0#0",
        fields={
            "question": "Which order?",
            "options": [{"label": "A", "effect": "ship it\x1b[31m"}],
            "category": None,
            "evidence": ["src/a.py"],
        },
    )
    result = result_of(ctx, [ask_row("transcript:S1", ask)])
    item = report.to_json(result, ctx, "/r.md")["asks"][0]
    assert item["kind"] == "file"
    assert item["source_path"] == "/work/holds/hold-1.md"
    assert item["quality"] == ["T2", "unannounced"]
    assert item["repairs"] == "ask1:S1:rec:u-0#0"
    assert item["fields"]["category"] is None
    assert item["fields"]["evidence"] == ["src/a.py"]
    assert item["fields"]["options"][0]["label"] == "A"
    assert (
        "\x1b" not in item["fields"]["options"][0]["effect"]
    )  # every string is sanitized


def test_selection_ask_lists_every_option_in_order_and_is_inside_the_limit(ctx):
    ask = an_ask(
        ask_id="ask1:S2:tu:toolu_77",
        kind="selection",
        question="Push merge?",
        tool_use_id="toolu_77",
        options=(("Yes", "push now"), ("No", "stay local"), ("chat", "talk first")),
        record_ts=datetime(2026, 11, 8, 11, 55, tzinfo=UTC),
    )
    result = result_of(ctx, [ask_row("orca:D2", ask)])
    text = report.render(result, ctx)
    ((_, body),) = tables(block(text, ASKS))
    assert body[0]["Options"] == "1. Yes; 2. No; 3. chat"
    assert (body[0]["Age"], body[0]["Past limit"], body[0]["Kind"]) == (
        "5m",
        "no",
        "selection",
    )
    item = report.to_json(result, ctx, "/r.md")["asks"][0]
    assert [o["label"] for o in item["options"]] == ["Yes", "No", "chat"]
    assert item["options"][0] == {"label": "Yes", "description": "push now"}
    assert item["past_limit"] is False and item["age_seconds"] == 300


@pytest.mark.parametrize("build", [full_result, empty_result], ids=["full", "empty"])
def test_no_ask_says_none_and_is_not_an_all_clear(ctx, build):
    result = build(ctx)
    text = report.render(result, ctx)
    section = block(text, ASKS)
    assert report.ASKS_NONE in section.splitlines()
    assert NO_RECORDS not in section  # the full report still prints it nowhere
    assert report.to_json(result, ctx, "/r.md")["asks"] == []


def test_a_500_character_question_is_printed_whole_in_the_report_and_the_json(ctx):
    question = "q" * 250 + " " + "w" * 249
    assert len(question) == 500
    result = result_of(ctx, [ask_row("transcript:S1", an_ask(question=question))])
    text = report.render(result, ctx)
    ((_, body),) = tables(block(text, ASKS))
    assert body[0]["Question"] == question and "..." not in body[0]["Question"]
    assert report.to_json(result, ctx, "/r.md")["asks"][0]["question"] == question


def test_one_ask_held_by_two_rows_is_one_entry_and_oldest_asks_come_first(ctx):
    same = an_ask()
    newer = an_ask(
        ask_id="ask1:S3:rec:u-3#0", record_ts=datetime(2026, 11, 8, 11, 58, tzinfo=UTC)
    )
    rows = [
        ask_row("orca:D1", same),
        ask_row("transcript:S1", same),
        ask_row("transcript:S3", newer),
    ]
    result = result_of(ctx, rows)
    ((_, body),) = tables(block(report.render(result, ctx), ASKS))
    assert [b["Ask ID"] for b in body] == ["ask1:S1:rec:u-1#0", "ask1:S3:rec:u-3#0"]
    assert len(report.to_json(result, ctx, "/r.md")["asks"]) == 2


# --- the 72 hour expiry of an ask (issue 1452) ----------------------------------------------------------

EXPIRED_LINE = "Expired (session idle over 72 hours; unanswered, not relayed):"


def expired_of(ctx, last: datetime | None) -> bool:
    result = result_of(ctx, [ask_row("transcript:S1", an_ask(), last=last)])
    return report.to_json(result, ctx, "/r.md")["asks"][0]["expired"]


def test_an_ask_idle_exactly_72_hours_is_not_expired(ctx):
    assert expired_of(ctx, ctx.now - timedelta(hours=72)) is False


def test_an_ask_idle_72_hours_and_one_second_is_expired(ctx):
    assert expired_of(ctx, ctx.now - timedelta(hours=72, seconds=1)) is True


def test_an_ask_without_last_activity_is_not_expired(ctx):
    assert expired_of(ctx, None) is False


def test_an_ask_with_a_future_last_activity_is_not_expired(ctx):
    assert expired_of(ctx, ctx.now + HOUR) is False


def test_the_expired_line_appears_once_with_the_ask_ids_and_the_ask_stays_in_the_table(
    ctx,
):
    old = ctx.now - timedelta(hours=80)
    result = result_of(
        ctx,
        [
            ask_row("transcript:S1", an_ask(), last=old),
            ask_row("transcript:S3", an_ask(ask_id="ask1:S3:rec:u-3#0"), last=old),
            ask_row("transcript:S4", an_ask(ask_id="ask1:S4:rec:u-4#0"), last=ctx.now),
        ],
    )
    section = block(report.render(result, ctx), ASKS)
    lines = [ln for ln in section.splitlines() if ln.startswith(EXPIRED_LINE)]
    assert len(lines) == 1
    assert "ask1:S1:rec:u-1#0" in lines[0] and "ask1:S3:rec:u-3#0" in lines[0]
    assert "ask1:S4:rec:u-4#0" not in lines[0]
    assert "Ask coverage unknown" not in lines[0]
    ((_, body),) = tables(section)
    assert {b["Ask ID"] for b in body} == {
        "ask1:S1:rec:u-1#0",
        "ask1:S3:rec:u-3#0",
        "ask1:S4:rec:u-4#0",
    }


def test_the_expired_line_is_absent_when_nothing_is_expired(ctx):
    result = result_of(ctx, [ask_row("transcript:S1", an_ask(), last=ctx.now)])
    assert EXPIRED_LINE not in report.render(result, ctx)
    assert EXPIRED_LINE not in report.render(empty_result(ctx), ctx)


LAPSE = "last sweep older than the delivery limit"


def with_scan(ctx: SweepContext, minutes_ago: float | None) -> SweepContext:
    when = None if minutes_ago is None else ctx.now - timedelta(minutes=minutes_ago)
    return replace(ctx, last_scan_at=when)


def test_lapsed_net_shows_the_scan_time_and_the_lapse_line_in_header_and_footer(ctx):
    old = with_scan(ctx, 20)  # older than the 10 minute delivery limit
    result = result_of(old)
    text = report.render(result, old)
    assert "Last complete ask scan: 2026-11-08T11:40:00Z" in header_block(text)
    assert LAPSE in header_block(text)
    footer = text.split("Inspection only.", 1)[1]
    assert LAPSE in footer and footer.rstrip().endswith("Report complete")
    safety = report.to_json(result, old, "/r.md")["safety_net"]
    assert safety == {
        "last_scan_at": "2026-11-08T11:40:00Z",
        "limit_seconds": 600,
        "lapsed": True,
    }


@pytest.mark.parametrize("minutes_ago", [0, 5, 10])
def test_a_scan_inside_the_limit_prints_the_time_and_no_lapse_line(ctx, minutes_ago):
    fresh = with_scan(ctx, minutes_ago)
    result = result_of(fresh)
    text = report.render(result, fresh)
    assert "Last complete ask scan:" in header_block(text)
    assert LAPSE not in text
    assert report.to_json(result, fresh, "/r.md")["safety_net"]["lapsed"] is False


def test_an_unknown_or_future_scan_time_gives_no_lapse_line(ctx):
    unknown = with_scan(ctx, None)
    text = report.render(result_of(unknown), unknown)
    assert "Last complete ask scan" not in text and LAPSE not in text
    assert report.NO_SCAN_LINE in block(text, ASKS)
    assert report.to_json(result_of(unknown), unknown, "/r.md")["safety_net"] == {
        "last_scan_at": None,
        "limit_seconds": 600,
        "lapsed": None,
    }
    future = with_scan(ctx, -30)
    assert LAPSE not in report.render(result_of(future), future)
    assert (
        report.to_json(result_of(future), future, "/r.md")["safety_net"]["lapsed"]
        is None
    )


def test_ask_text_is_sanitized_and_coverage_unknown_is_listed(ctx):
    hostile = an_ask(question="go | [x](http://e) \x1b[31mred\x1b[0m")
    unknown = crow("transcript:S9", UNKNOWN, "fallback", ask_coverage_unknown=True)
    result = result_of(ctx, [ask_row("transcript:S1", hostile), unknown])
    section = block(report.render(result, ctx), ASKS)
    assert (
        "\x1b" not in section and "[x](http" not in section
    )  # escaped, not a live link
    assert r"go \| \[x\]" in section
    assert "Ask coverage unknown" in section and "transcript:S9" in section


def _coverage(ctx, rows=(), sources=None) -> dict:
    return report.to_json(result_of(ctx, rows, sources=sources), ctx, "/r.md")[
        "ask_coverage"
    ]


def test_ask_coverage_is_complete_when_nothing_is_unknown_or_unscanned(ctx):
    rows = [crow("transcript:S1", UNKNOWN, "fallback")]
    assert _coverage(ctx, rows) == {
        "complete": True,
        "unknown_rows": [],
        "excluded_rows": [],
        "unscanned_sources": [],
    }


def test_ask_coverage_lists_the_unknown_rows_sorted(ctx):
    rows = [
        crow("transcript:S9", UNKNOWN, "fallback", ask_coverage_unknown=True),
        crow("transcript:S2", UNKNOWN, "fallback", ask_coverage_unknown=True),
        crow("transcript:S5", UNKNOWN, "fallback"),
    ]
    assert _coverage(ctx, rows) == {
        "complete": False,
        "unknown_rows": ["transcript:S2", "transcript:S9"],
        "excluded_rows": [],
        "unscanned_sources": [],
    }


def test_ask_coverage_lists_excluded_rows_sorted_and_stays_complete(ctx):
    # Issue 1285: rows the stale rule leaves out are reported, never counted as unknown.
    rows = [
        crow("transcript:S9", UNKNOWN, "fallback", ask_coverage_excluded=True),
        crow("transcript:S2", UNKNOWN, "fallback", ask_coverage_excluded=True),
        crow("transcript:S5", UNKNOWN, "fallback"),
    ]
    assert _coverage(ctx, rows) == {
        "complete": True,
        "unknown_rows": [],
        "excluded_rows": ["transcript:S2", "transcript:S9"],
        "unscanned_sources": [],
    }
    assert "Ask coverage unknown" not in report.render(result_of(ctx, rows), ctx)


def test_ask_coverage_excluded_row_ids_pass_through_sanitize(ctx):
    rows = [
        crow("transcript:\x1b[31mred", UNKNOWN, "fallback", ask_coverage_excluded=True)
    ]
    (row_id,) = _coverage(ctx, rows)["excluded_rows"]
    assert "\x1b" not in row_id and row_id.startswith("transcript:")


def test_ask_coverage_names_only_unscanned_transcript_and_project_sources(ctx):
    sources = (
        SourceCoverage("claude project -home-x", "unscanned", None, "not readable"),
        SourceCoverage("transcript /home/x/s.jsonl", "unscanned", None, "not readable"),
        SourceCoverage("transcript /home/x/ok.jsonl", "3 records", 4, None),
        SourceCoverage("orca worktree ps", "unscanned", None, "orca call failed"),
    )
    assert _coverage(ctx, sources=sources) == {
        "complete": False,
        "unknown_rows": [],
        "excluded_rows": [],
        "unscanned_sources": ["claude project -home-x", "transcript /home/x/s.jsonl"],
    }


def test_ask_coverage_names_pass_through_sanitize(ctx):
    sources = (SourceCoverage("transcript \x1b[31mred", "unscanned", None, "x"),)
    (name,) = _coverage(ctx, sources=sources)["unscanned_sources"]
    assert "\x1b" not in name and name.startswith("transcript ")


def test_the_json_verdict_matches_what_the_relay_read_from_the_report_text(
    ctx, tmp_path
):
    """The relay's old rule (report text and sources list) and the new key never disagree."""
    from superclaude.cli.asks import relay

    flagged = crow("transcript:S9", UNKNOWN, "fallback", ask_coverage_unknown=True)
    clean = crow("transcript:S1", UNKNOWN, "fallback")
    bad = SourceCoverage("transcript /home/x/s.jsonl", "unscanned", None, "x")
    other = SourceCoverage("orca worktree ps", "unscanned", None, "down")
    cases = [
        ([clean], None),
        ([flagged], None),
        ([clean], (bad,)),
        ([clean], (other,)),
        ([flagged], (bad, other)),
    ]
    for rows, sources in cases:
        result = result_of(ctx, rows, sources=sources)
        payload = report.to_json(result, ctx, str(tmp_path / "r.md"))
        (tmp_path / "r.md").write_text(report.render(result, ctx), encoding="utf-8")
        old_rule = dict(payload)
        del old_rule["ask_coverage"]
        assert relay.coverage_unknown(payload) == relay.coverage_unknown(old_rule)


@pytest.mark.parametrize("build", [full_result, empty_result], ids=["full", "empty"])
def test_last_line_is_report_complete(ctx, build):
    text = report.render(build(ctx), ctx)
    assert text.endswith("Report complete\n")
    assert text.splitlines()[-1] == "Report complete"
    assert "Inspection only." in text.splitlines()


def test_header_first_line_and_scope_line_are_exact(ctx):
    lines = report.render(result_of(ctx, sources=base_sources()), ctx).splitlines()
    assert lines[0] == (
        "READ ONLY . observed 2026-11-08T12:00:00Z . collected 2026-11-08T11:59:00Z "
        "to 2026-11-08T12:00:00Z (not an atomic runtime snapshot)"
    )
    assert lines[1] == (
        "Scope: Runs R1 . worktrees 0 . sessions 0/0 "
        "(lower bound: remote hosts not scanned) . window 6h"
    )


def test_header_has_the_seven_exact_lines_of_design_7_5(ctx):
    # TST-F2: the four lines after the scope line were unpinned. The resolved binary name is
    # printed (never a bare ``orca``, NFR-003), the messages coverage is ``partial``, each
    # source carries its age, and the version line is the UNVERIFIED form for no version file.
    text = report.render(result_of(ctx, sources=base_sources()), ctx)

    assert header_block(text).rstrip("\n").splitlines() == [
        "READ ONLY . observed 2026-11-08T12:00:00Z . collected 2026-11-08T11:59:00Z "
        "to 2026-11-08T12:00:00Z (not an atomic runtime snapshot)",
        "Scope: Runs R1 . worktrees 0 . sessions 0/0 "
        "(lower bound: remote hosts not scanned) . window 6h",
        "Orca binary: orca-ide",
        "Sources: 2 source rows (0 unscanned), listed under Source coverage",
        "Messages coverage: partial",
        "Orca lock risk: UNVERIFIED (checked for Orca 1.4.245; observed unknown)",
        "Untracked paths: listed per file (--untracked-files=all); not observed in a "
        "worktree whose status was unread",
    ]


def test_header_has_no_run_source_line_by_default(ctx):
    assert ctx.run_source is None
    text = report.render(result_of(ctx, sources=base_sources()), ctx)
    assert "Run ledger" not in text
    assert len(header_block(text).rstrip("\n").splitlines()) == 7


def test_header_prints_run_source_line_when_set(ctx):
    line = "Run ids from the Run ledger built 2026-11-08T11:30:00Z"
    with_source = replace(ctx, run_source=line)
    lines = (
        header_block(
            report.render(result_of(with_source, sources=base_sources()), with_source)
        )
        .rstrip("\n")
        .splitlines()
    )
    assert lines.count(line) == 1
    assert lines[2] == line  # right after the Scope line
    assert len(lines) == 8


def test_header_sources_line_says_none_when_there_are_no_sources(ctx):
    lines = header_block(report.render(empty_result(ctx), ctx)).splitlines()

    assert "Sources: none" in lines
    assert "Orca binary: orca-ide" in lines


def test_source_coverage_is_the_only_source_list_and_prints_names_whole(ctx):
    name = "contract " + "n" * 250
    reason = "unreadable " + "r" * 250
    sources = (*base_sources(), SourceCoverage(name, "unscanned", None, reason))

    text = report.render(result_of(ctx, sources=sources), ctx)

    rows = tables(block(text, "## Source coverage"))[0][1]
    assert [r["Source"] for r in rows] == ["orca worker-list R1", "remote hosts", name]
    assert rows[2]["Unscanned"] == f"unscanned: {reason}"
    assert (text.count(name), text.count(reason)) == (1, 1)
    assert (
        "Sources: 3 source rows (1 unscanned), listed under Source coverage"
        in header_block(text).splitlines()
    )
    assert (
        "- 1 source rows were not scanned: see the rows marked unscanned in Source "
        "coverage"
    ) in block(text, "## What I could not determine").splitlines()
    assert text.splitlines()[-2:] == ["Inspection only.", "Report complete"]


def test_no_unread_source_leaves_the_unscanned_count_line_out(ctx):
    text = report.render(result_of(ctx, sources=base_sources()), ctx)

    assert "source rows were not scanned" not in text
    assert "(0 unscanned)" in header_block(text)


@pytest.mark.parametrize(
    ("build", "banner_shown", "ps_banner"),
    [
        # Orca answered and ``orca worktree ps`` is an unscanned source: since the FIN-F5 fix
        # the header prints the second DESIGN 7.5 form (WORKTREES_PS_BANNER), not the
        # "Orca unavailable" text, so the old banner is not shown here.
        (full_result, False, WORKTREES_PS_BANNER),
        (empty_result, False, None),
        (lambda c: result_of(c, orca_available=False), True, None),  # Orca unavailable
    ],
    ids=["ps-unscanned", "complete", "orca-unavailable"],
)
def test_discovery_incomplete_banner_is_in_the_header_only_when_discovery_is_incomplete(
    ctx, build, banner_shown, ps_banner
):
    text = report.render(build(ctx), ctx)
    header_lines = header_block(text).splitlines()

    assert (WORKTREES_BANNER in header_lines) is banner_shown
    assert text.count(WORKTREES_BANNER) == int(banner_shown)
    assert (WORKTREES_PS_BANNER in header_lines) is (ps_banner is not None)
    assert text.count(WORKTREES_PS_BANNER) == int(ps_banner is not None)
    # Once, on one line, in the header block only: no other banner line appears anywhere.
    assert text.count("[child worktrees not discovered") == int(
        banner_shown or ps_banner is not None
    )


def ps_unscanned_result(
    ctx: SweepContext, reason: str | None, coverage: str = "unscanned", **kw
) -> SweepResult:
    sources = (
        SourceCoverage("orca worker-list R1", "read", 5, None),
        SourceCoverage("orca worktree ps", coverage, None, reason),
    )
    return result_of(ctx, sources=sources, **kw)


def test_banner_names_the_worktree_list_truncated_reason_in_the_ps_unscanned_form(ctx):
    # Orca answered; only the ``orca worktree ps`` list was cut short (the probe records that
    # source as coverage ``read`` with the reason "worktree list truncated").
    text = report.render(
        ps_unscanned_result(ctx, "worktree list truncated", coverage="read"), ctx
    )

    expected = (
        "[child worktrees not discovered: orca worktree ps unscanned "
        "(worktree list truncated); worktree count is a lower bound]"
    )
    assert expected in header_block(text).splitlines()
    assert text.count("[child worktrees not discovered") == 1
    assert WORKTREES_BANNER not in text  # Orca did answer: never "Orca unavailable"


def test_banner_reason_is_the_sanitized_unscanned_text(ctx):
    # ``sanitize`` escapes ``|``, ``<``, ``>``, ``[`` and ``]`` and folds a newline to a space;
    # the banner must carry that sanitized text, on one line.
    reason = "cut | see <log>\nnext [3]"
    text = report.render(ps_unscanned_result(ctx, reason), ctx)

    expected = (
        "[child worktrees not discovered: orca worktree ps unscanned "
        "(cut \\| see &lt;log&gt; next \\[3\\]); worktree count is a lower bound]"
    )
    assert report.sanitize(reason) == "cut \\| see &lt;log&gt; next \\[3\\]"
    assert expected in header_block(text).splitlines()
    assert text.count("[child worktrees not discovered") == 1
    assert reason not in text


def test_orca_unavailable_keeps_the_old_banner_even_when_the_ps_row_has_a_reason(ctx):
    # Orca really was unavailable: the first DESIGN 7.5 form, unchanged, whatever the
    # ``orca worktree ps`` row says.
    result = ps_unscanned_result(ctx, "orca unavailable", orca_available=False)
    text = report.render(result, ctx)

    assert WORKTREES_BANNER in header_block(text).splitlines()
    assert text.count("[child worktrees not discovered") == 1
    assert (
        "worktree ps unscanned (orca unavailable)" not in text
    )  # no second-form banner


@pytest.mark.parametrize(
    "sources",
    [
        (SourceCoverage("orca worktree ps", "read", 3, None),),
        (SourceCoverage("orca task-list R1", "unscanned", None, "orca call failed"),),
    ],
    ids=["ps-read", "other-source-unscanned"],
)
def test_no_banner_when_only_a_source_other_than_ps_is_unscanned_or_ps_was_read(
    ctx, sources
):
    text = report.render(result_of(ctx, sources=sources), ctx)

    assert "[child worktrees not discovered" not in text


# ===========================================================================================
# Waiting (a) sort and Waiting (b) content (FR-011)
# ===========================================================================================


def test_ages_count_from_the_end_of_the_scan(ctx):
    """Issue 1699: a wait or a question stamped while the sweep read has a known age."""
    stamp = ctx.now + timedelta(seconds=10)
    waiting = crow(
        "orca:D1",
        WAITING,
        "waiting_signal",
        kind="a",
        orca=obs("D1", agent_wait={"w": 1}, agent_wait_since=stamp),
    )
    result = replace(
        result_of(ctx, [waiting, ask_row("transcript:S1", an_ask(record_ts=stamp))]),
        collected_end=ctx.now + timedelta(seconds=30),
    )

    text = report.render(result, ctx)
    payload = report.to_json(result, ctx, "/r.md")

    for heading in ("## Waiting on a person (a)", ASKS):
        ((_, body),) = tables(block(text, heading))
        assert [r["Age"] for r in body] == ["20s"], heading
    assert [a["age_seconds"] for a in payload["asks"]] == [20]


def test_waiting_a_sorts_oldest_first_then_unknown_age_with_ties_by_id(ctx):
    n = ctx.now
    d7 = crow(
        "orca:D7",
        WAITING,
        "waiting_signal",
        kind="a",
        orca=obs("D7", agent_wait={"w": 1}, agent_wait_since=n - 3 * HOUR),
    )
    d2 = crow(
        "orca:D2",
        WAITING,
        "waiting_signal",
        kind="a",
        orca=obs("D2", agent_wait={"w": 1}, agent_wait_since=n - 2 * HOUR),
    )
    # The earlier of the contract time (2h) and the agentWait time (1m) is the age: 2h.
    d3 = crow(
        "orca:D3",
        WAITING,
        "blocked_contract",
        kind="a",
        orca=obs("D3", agent_wait={"w": 1}, agent_wait_since=n - MINUTE),
        contract=ContractRecord(
            path=Path("/c3.yaml"),
            worker_status="blocked",
            blocked_question="Q-D3",
            mtime=n - 2 * HOUR,
        ),
    )
    d9 = crow(
        "orca:D9",
        WAITING,
        "blocked_contract",
        kind="a",
        orca=obs("D9", outcome="failed"),
        contract=ContractRecord(
            path=Path("/c9.yaml"),
            worker_status="blocked",
            blocked_question="Q-D9",
            mtime=n - 10 * MINUTE,
        ),
    )
    d1 = crow(
        "orca:D1",
        WAITING,
        "waiting_signal",
        kind="a",
        orca=obs("D1", agent_wait={"w": 1}),  # no agentWait time: unknown age
    )
    result = result_of(ctx, [d9, d3, d1, d7, d2])  # shuffled on purpose
    section = block(report.render(result, ctx), "## Waiting on a person (a)")
    rows = tables(section)[0][1]
    assert [(r["ID"], r["Age"]) for r in rows] == [
        ("orca:D7", "3h 0m"),
        ("orca:D2", "2h 0m"),
        ("orca:D3", "2h 0m"),
        ("orca:D9", "10m"),
        ("orca:D1", "unknown"),
    ]
    assert {r["ID"]: r["Question"] for r in rows}["orca:D9"] == "Q-D9"
    assert distinct(5) in section.splitlines()
    assert "Seen is not resolved" in section
    assert "Answered: could not determine" in section


def test_waiting_b_lists_frozen_then_ready_tasks_and_never_prints_question_text(ctx):
    secret = "SECRET-QUESTION-TEXT"
    frozen = real(
        srow(
            "orca:F1",
            orca=obs("F1"),
            contract=ContractRecord(
                path=Path("/c1.yaml"),
                worker_status="failed",
                reason="E-HALT-QA stop",
                blocked_question=secret,
            ),
        ),
        ctx,
    )
    ready = real(srow("orca:T1", orca=obs("T1", status="ready")), ctx)
    asking = real(
        srow(
            "orca:A1",
            orca=obs("A1", outcome="failed"),
            contract=ContractRecord(
                path=Path("/c2.yaml"),
                worker_status="blocked",
                blocked_question="VISIBLE-QUESTION",
                mtime=ctx.now - HOUR,
            ),
        ),
        ctx,
    )
    assert (frozen.classification.class_name, frozen.classification.waiting_kind) == (
        WAITING,
        "b",
    )
    assert ready.classification.waiting_kind == "b"
    assert asking.classification.waiting_kind == "a"
    text = report.render(result_of(ctx, [asking, ready, frozen]), ctx)
    b = block(text, "## Waiting on a person (b)")
    assert secret not in b
    assert secret not in text
    assert all("Question" not in headers for headers, _ in tables(b))
    assert "VISIBLE-QUESTION" in block(text, "## Waiting on a person (a)")  # (a) has it
    order = [
        b.index("orca:F1"),
        b.index("### Ready Tasks needing ownership review"),
        b.index("orca:T1"),
        b.index("Ready Tasks: 1"),
    ]
    assert order == sorted(order)


# ===========================================================================================
# Sanitize and cell (FR-016, SP-23)
# ===========================================================================================

INJECTIONS = {
    "pipe": ("a|b", "a\\|b"),
    "ansi": ("Q\x1b[31mredQ\x1b[0m", "QredQ"),
    "bidi": ("Qa" + chr(0x202E) + "bQ", "QabQ"),  # U+202E, right-to-left override
    "script": ("<script>alert(1)</script>", "&lt;script&gt;alert(1)&lt;/script&gt;"),
    "link": ("[click](http://evil.example)", "\\[click\\](http://evil.example)"),
}


def injected_result(ctx: SweepContext, payload: str) -> SweepResult:
    n = ctx.now
    rows = [
        crow(
            "orca:A1",
            WAITING,
            "blocked_contract",
            kind="a",
            evidence=payload,
            notes=(payload,),
            orca=obs("A1", worktree_path=payload),
            contract=ContractRecord(
                path=Path("/c.yaml"),
                worker_status="blocked",
                blocked_question=payload,
                mtime=n - HOUR,
            ),
        ),
        crow("orca:U1", UNKNOWN, "fallback", evidence=payload, notes=(payload,)),
        crow("orca:B1", WAITING, "waiting_signal", kind="b", evidence=payload),
    ]
    worktrees = [
        wtree(
            payload,
            packages=(PackageRecord(payload, "both", None, False, True, "conflict"),),
            removable_reason=payload,
        )
    ]
    sources = [SourceCoverage(payload, payload, None, payload)]
    return result_of(
        ctx,
        rows,
        worktrees=worktrees,
        sources=sources,
        orca_binary=payload,
        orca_version=payload,
    )


@pytest.mark.parametrize("name", list(INJECTIONS))
def test_injection_keeps_the_column_count_and_leaves_no_active_tag_or_link(
    fixed_now, name
):
    payload, expected = INJECTIONS[name]
    ctx = make_ctx(fixed_now, runs=(payload,))
    text = report.render(injected_result(ctx, payload), ctx)
    assert (
        expected in text
    )  # the payload is neutralised, not dropped (except ESC and bidi)
    assert "\x1b" not in text
    assert not any(
        unicodedata.category(ch) in ("Cc", "Cf") for ch in text if ch != "\n"
    )
    assert "<" not in text  # no active tag
    assert re.search(r"(?<!\\)\]\(", text) is None  # no live Markdown link
    assert headings_of(text) == HEADINGS  # a payload cannot add or move a heading
    # Every line of a table has as many unescaped pipes as the table's header line.
    width = None
    checked = 0
    for line in text.splitlines() + [""]:
        if line.startswith("|"):
            count = len(_PIPE.findall(line))
            width = count if width is None else width
            assert count == width, line
            checked += 1
        else:
            width = None
    assert checked >= 10  # not vacuous: the fixture has several tables


@pytest.mark.parametrize("length", [199, 200])
def test_cell_keeps_text_up_to_200_characters(length):
    assert report.cell("x" * length) == "x" * length


@pytest.mark.parametrize("length", [201, 300])
def test_cell_cuts_longer_text_to_200_characters_ending_in_dots(length):
    out = report.cell("x" * length)
    assert len(out) == 200
    assert out == "x" * 197 + "..."


def test_300_character_cell_prints_200_characters_while_the_json_value_is_whole(ctx):
    long = "y" * 300
    result = result_of(
        ctx,
        [crow("orca:U1", WORKING, "working", evidence=long)],  # stays in Sessions
        sources=base_sources(),
    )
    text = report.render(result, ctx)
    assert {r["Evidence"] for r in sessions_table(text)} == {"y" * 197 + "..."}
    assert all(len(r["Evidence"]) == 200 for r in sessions_table(text))
    assert report.to_json(result, ctx, "/r.md")["rows"][0]["evidence"] == long


# ===========================================================================================
# Determinism (NFR-005)
# ===========================================================================================


def test_render_twice_gives_equal_bytes_and_equal_json_apart_from_report_path(ctx):
    result = full_result(ctx)
    first, second = report.render(result, ctx), report.render(result, ctx)
    assert first.encode("utf-8") == second.encode("utf-8")
    one = report.to_json(result, ctx, "/reports/one.md")
    two = report.to_json(result, ctx, "/reports/two.md")
    assert one["report_path"] != two["report_path"]
    two["report_path"] = one["report_path"]
    assert json.dumps(one, sort_keys=True) == json.dumps(two, sort_keys=True)
    # The time printed comes from ctx.now alone.
    later = make_ctx(ctx.now + HOUR)
    assert "observed 2026-11-08T13:00:00Z" in report.render(result, later)


@pytest.mark.parametrize("path", ["/tmp/project[1]/a|b.md", "/tmp/<x>/a&b\\c.md"])
def test_json_report_path_is_the_real_path_not_the_markdown_escaped_one(ctx, path):
    # The skill Reads report_path as given, so it must not carry Markdown escapes.
    result = full_result(ctx)
    payload = json.loads(json.dumps(report.to_json(result, ctx, path)))
    assert payload["report_path"] == path


# ===========================================================================================
# Source loss (NFR-008), version line (NFR-015), header lines (FR-020, SPEC 321, 454)
# ===========================================================================================


def test_source_loss_gives_could_not_determine_with_the_unscanned_reason(ctx):
    control = classify_all(settled_input(ctx.now), ctx)
    assert {c.row.row_id: c.classification.class_name for c in control.rows} == {
        "orca:D1": FINISHED,
        "orca:D2": FINISHED,
    }
    lost = settled_input(
        ctx.now,
        sources=(
            SourceCoverage("orca worker-list R1", "read", None, None),
            SourceCoverage("ccsession orca-tabs", "read", None, None),
            SourceCoverage("contract D1", "unscanned", None, "contract unreadable"),
        ),
    )
    result = classify_all(lost, ctx)
    text = report.render(result, ctx)
    cls = {c.row.row_id: c.classification for c in result.rows}["orca:D1"]
    assert (cls.class_name, cls.rule) == (UNKNOWN, "fallback")
    assert UNSCANNED_CONTRACT in cls.notes

    section = block(text, "## Could not determine")
    assert f"- Note: {UNSCANNED_CONTRACT}" in section.splitlines()
    assert "- Source reason (contract): contract unreadable" in section.splitlines()
    assert [r["ID"] for _, rows in tables(section) for r in rows] == ["orca:D1"]
    assert [r["ID"] for r in sessions_table(text)] == ["orca:D2"]
    d1_lines = [ln.lower() for ln in text.splitlines() if ln.startswith("| orca:D1 ")]
    assert len(d1_lines) == 1  # its Could not determine row only
    assert "| finished |" not in d1_lines[0]
    assert "failed" not in d1_lines[0]
    detail = report.to_json(result, ctx, "/r.md")["rows"][0]["detail"]
    assert detail["recommendation"] == report.NEXT_INSPECTION["fallback"]
    coverage = tables(block(text, "## Source coverage"))[0][1]
    contract_row = {r["Source"]: r for r in coverage}["contract D1"]
    assert contract_row["Unscanned"] == "unscanned: contract unreadable"
    assert report.to_json(result, ctx, "/r.md")["rows"][0]["class"] == UNKNOWN
    assert "not frozen" not in text.lower()


def test_finished_row_with_an_incomplete_tail_reads_the_same_in_report_and_json(
    ctx, monkeypatch
):
    # Issue 766: a row proven finished keeps its class under an incomplete transcript tail,
    # and the Markdown report and the JSON say so alike (the note stays visible).
    from superclaude.cli.sweep import classify as classify_module
    from superclaude.cli.sweep.models import TabMapEntry

    monkeypatch.setattr(classify_module, "JOIN_PATH", "B")
    now = ctx.now
    start = now - timedelta(hours=2)
    row = obs(
        "D1",
        outcome="succeeded",
        status="completed",
        worktree_path="/wt/a",
        session_join="pane-1",
        dispatch_started=start,
        dispatch_ended=now - timedelta(hours=1),
        dispatch_status="completed",
    )
    seen = TranscriptTail(
        path=Path("/home/u/.claude/projects/key/S.jsonl"),
        session_id="S",
        readable=True,
        last_record_ts=now - timedelta(minutes=30),
        first_record_ts=now - timedelta(hours=1, minutes=30),
        tail_complete=False,
        mtime=now - timedelta(minutes=30),
        project_key="key",
    )
    inp = replace(
        sweep_input(
            now,
            orca_rows=(row,),
            contracts=(
                ContractRecord(
                    path=Path("/wt/a/return-contract.yaml"), worker_status="succeeded"
                ),
            ),
        ),
        transcripts=(seen,),
        tab_map=(TabMapEntry("pane-1", "S", "/wt/a", "term-1"),),
    )
    result = classify_all(inp, ctx)
    cls = {c.row.row_id: c.classification for c in result.rows}["orca:D1"]
    assert (cls.class_name, cls.rule) == (FINISHED, "finished")
    note = "session start not observable: transcript tail only"
    assert note in cls.notes

    text = report.render(result, ctx)
    session = {r["ID"]: r for r in sessions_table(text)}["orca:D1"]
    assert session["Class"] == FINISHED
    assert note in session["Notes"]
    assert "orca:D1" not in block(text, "## Could not determine")
    payload = report.to_json(result, ctx, "/r.md")
    json_row = next(r for r in payload["rows"] if r["row_id"] == "orca:D1")
    assert json_row["class"] == FINISHED
    assert note in json_row["notes"]


@pytest.mark.parametrize(
    ("observed", "line"),
    [
        (
            "1.4.245-aidev02.780594c521aa",
            "Orca lock risk: unlikely (checked for Orca 1.4.245)",
        ),
        (
            "1.4.246",
            "Orca lock risk: UNVERIFIED (checked for Orca 1.4.245; observed 1.4.246)",
        ),
        (
            None,  # a missing, unreadable or unparseable version file
            "Orca lock risk: UNVERIFIED (checked for Orca 1.4.245; observed unknown)",
        ),
    ],
    ids=["checked-build", "other-version", "missing-file"],
)
def test_orca_lock_risk_line_by_observed_version(ctx, observed, line):
    assert report.CHECKED_ORCA_VERSION == "1.4.245"
    text = report.render(result_of(ctx, orca_version=observed), ctx)
    assert line in header_block(text).splitlines()
    assert sum(1 for ln in text.splitlines() if ln.startswith("Orca lock risk:")) == 1


def test_bound_reached_line_is_in_the_header_only_when_the_count_is_at_least_one(ctx):
    reached = report.render(result_of(ctx, bound_reached=2), ctx)
    assert BOUND_LINE in header_block(reached).splitlines()
    assert "Show cap or time budget reached" in block(reached, "## Retained problems")
    none = report.render(result_of(ctx, bound_reached=0), ctx)
    assert BOUND_LINE not in none
    assert "Show cap or time budget reached" not in none


def test_full_worker_list_page_prints_the_lower_bound_line_and_json_true(ctx):
    result = classify_all(sweep_input(ctx.now, truncated=True), ctx)
    text = report.render(result, ctx)
    assert PAGE_LINE in header_block(text).splitlines()
    assert (
        report.to_json(result, ctx, "/r.md")["summary"]["total_is_lower_bound"] is True
    )
    # total_is_lower_bound is always True in Phase 1: remote hosts are never scanned.
    plain = classify_all(sweep_input(ctx.now), ctx)
    assert PAGE_LINE not in report.render(plain, ctx)
    assert (
        report.to_json(plain, ctx, "/r.md")["summary"]["total_is_lower_bound"] is True
    )


def test_remote_coverage_row_and_scope_line_never_say_there_are_no_sessions(ctx):
    text = report.render(result_of(ctx, sources=base_sources()), ctx)
    headers, rows = tables(block(text, "## Source coverage"))[0]
    remote = [r for r in rows if r[headers[0]] == "remote hosts"]
    assert [r["Coverage"] for r in remote] == ["unknown"]
    scope = next(ln for ln in text.splitlines() if ln.startswith("Scope:"))
    assert SCOPE_LOWER_BOUND in scope
    assert "no sessions" not in text.lower()


# ===========================================================================================
# Fixed strings: SP-24, empty section, SP-16, WC-13, D9 note, rule 6 wording
# ===========================================================================================


@pytest.mark.parametrize("build", [full_result, empty_result], ids=["full", "empty"])
def test_sp24_footnote_is_in_the_sessions_section(ctx, build):
    text = report.render(build(ctx), ctx)
    assert SP24 in block(text, "## Sessions").splitlines()
    assert text.count(SP24) == 1


def test_empty_sections_print_the_exact_no_records_string(ctx):
    text = report.render(empty_result(ctx), ctx)
    for heading in (
        "## Source coverage",
        "## Waiting on a person (a)",
        "## Could not determine",
        "## Retained problems",
        "## Sessions",
        "## Worktrees",
        "## Historical sessions",
    ):
        assert NO_RECORDS in block(text, heading).splitlines(), heading
    # Waiting (b) is empty twice: the frozen-plan list and the Ready Tasks list.
    assert block(text, "## Waiting on a person (b)").splitlines().count(NO_RECORDS) == 2
    for heading in ("## Shift Brief", "## What I could not determine"):
        assert NO_RECORDS not in block(text, heading)
    assert NO_RECORDS not in header_block(text)
    # A populated report prints it nowhere.
    assert NO_RECORDS not in report.render(full_result(ctx), ctx)


RULE_CLASS = {
    "blocked_contract": (WAITING, "a"),
    "orca_exit_proof": (STALLED, None),
    "fenced": (FENCED, None),
    "waiting_signal": (WAITING, "b"),
    "terminal_ask": (WAITING, "a"),
    "silent": (SILENT, None),
    "working": (WORKING, None),
    "finished": (FINISHED, None),
    "idle": (IDLE, None),
    "person_active": (PERSON_ACTIVE, None),
    "fallback": (UNKNOWN, None),
}
BANNED_WORD = re.compile(r"\b(stop|retry|release|merge|remov\w*)\b", re.IGNORECASE)


def test_next_inspection_map_has_an_entry_per_rule_and_only_names_a_read(ctx):
    names = {rule.name for rule in RULES}
    assert set(RULE_CLASS) == names  # a new rule needs a row here
    assert set(report.NEXT_INSPECTION) == names
    for name, value in report.NEXT_INSPECTION.items():
        assert value.strip(), name
        assert BANNED_WORD.search(value) is None, (name, value)


def test_every_sessions_row_has_a_next_inspection_cell_from_the_map(ctx):
    rows = [
        crow(f"orca:{name}", cls, name, kind=kind)
        for name, (cls, kind) in RULE_CLASS.items()
    ]
    rows.append(crow("orca:ZZ", WORKING, "no_such_rule"))  # a rule with no map entry
    text = report.render(result_of(ctx, rows), ctx)
    cells = {r["ID"]: r["Next inspection"] for r in sessions_table(text)}
    # idle rows are under Historical sessions and undetermined ones under their reason
    assert set(cells) == {
        r.row.row_id for r in rows if r.classification.class_name not in (IDLE, UNKNOWN)
    }
    for name, (cls, _kind) in RULE_CLASS.items():
        if cls not in (IDLE, UNKNOWN):
            assert cells[f"orca:{name}"] == report.NEXT_INSPECTION[name]
    assert cells["orca:ZZ"].strip()
    assert all(v.strip() and BANNED_WORD.search(v) is None for v in cells.values())


def test_json_recommendation_is_the_next_inspection_text_of_the_rule(ctx):
    rows = [
        crow(f"orca:{name}", cls, name, kind=kind)
        for name, (cls, kind) in RULE_CLASS.items()
    ]
    rows.append(crow("orca:ZZ", WORKING, "no_such_rule"))  # a rule with no map entry
    result = result_of(ctx, rows)
    cells = {
        r["ID"]: r["Next inspection"]
        for r in sessions_table(report.render(result, ctx))
    }
    detail = {
        r["row_id"]: r["detail"] for r in report.to_json(result, ctx, "/r.md")["rows"]
    }
    for name, (cls, _kind) in RULE_CLASS.items():
        assert detail[f"orca:{name}"]["recommendation"] == report.NEXT_INSPECTION[name]
        if cls not in (IDLE, UNKNOWN):  # the classes with a Sessions row
            assert detail[f"orca:{name}"]["recommendation"] == cells[f"orca:{name}"]
    # an unknown rule gets the default, and the table prints the same text
    assert detail["orca:ZZ"]["recommendation"] == report._NEXT_DEFAULT
    assert cells["orca:ZZ"] == detail["orca:ZZ"]["recommendation"]
    assert all(d["source"]["recommendation"] == "derived" for d in detail.values())
    assert report.to_json(result, ctx, "/r.md")["schema_version"] == 1


def test_next_inspection_waiting_signal_and_fallback_fit_every_outcome():
    # FIN-F3: one rule name matches rows with different evidence, so the map entry names
    # what the row's own Evidence cell names and never a list that can be empty.
    waiting = report.NEXT_INSPECTION["waiting_signal"]
    for named in ("agent-wait entry", "contract", "Task in Orca task-list"):
        assert named in waiting
    fallback = report.NEXT_INSPECTION["fallback"]
    assert "Evidence and Notes cells" in fallback
    assert "(if none, the session's last transcript lines)" in fallback


def test_sessions_safe_to_close_cell_carries_its_reason(ctx):
    # FIN-F2: the report prints the reason behind each Safe to close value, not only the value.
    hand = crow("orca:S1", UNKNOWN, "fallback")
    released = real(
        srow(
            "orca:S2",
            orca=obs(
                "S2",
                liveness_verdict="exited",
                status="completed",
                outcome="succeeded",
                terminal_state="released",
                next_action="none",
            ),
        ),
        ctx,
    )

    text = report.render(result_of(ctx, [hand, released]), ctx)

    column = "Safe to close (terminal / worktree)"
    cells = {row_id: row[column] for row_id, row in listed_rows(text).items()}
    assert cells["orca:S1"] == (
        "could not determine / could not determine "
        "(terminal: not observed; worktree: not observed)"
    )
    assert cells["orca:S2"] == (
        "no / could not determine (terminal: not releasable "
        "(terminal_state=released, next_action=none); worktree: worktree not observed)"
    )
    assert block(text, "## Sessions").splitlines().count(report.SAFE_TO_CLOSE_LINE) == 1
    assert "never prints yes in Phase 1" in report.SAFE_TO_CLOSE_LINE


def test_orca_dropping_mid_run_is_not_reported_as_nothing_read(ctx):
    # FIN-F6: Orca sources read before the drop are real, so the line names only the
    # sources marked unscanned.
    text = report.render(result_of(ctx, orca_available=False), ctx)

    lines = block(text, "## What I could not determine").splitlines()

    assert (
        "- Orca became unavailable; the Orca sources marked unscanned above were not read"
        in lines
    )
    assert not any("Orca sources were not read" in line for line in lines)


def test_sp16_literal_is_printed_under_could_not_determine(ctx):
    with_note = result_of(ctx, [crow("orca:U1", UNKNOWN, "fallback", notes=(SP16,))])
    section = block(report.render(with_note, ctx), "## Could not determine")
    assert f"- Note: {SP16}" in section.splitlines()  # in its group, once
    assert section.count(SP16) == 1
    without = result_of(ctx, [crow("orca:U1", UNKNOWN, "fallback")])
    assert SP16 not in report.render(without, ctx)


def groups_of(section: str) -> list[str]:
    """The text of each reason group of a Could not determine section."""
    return re.split(r"^(?=Reason R\d+ )", section, flags=re.MULTILINE)[1:]


@pytest.mark.parametrize(
    ("reasons", "expected"),
    [
        pytest.param(
            (
                "unscanned: show cap reached",
                "unscanned: time budget reached (90 s)",
                "unscanned: orca call failed (exit 1)",
                "orca unavailable",
            ),
            4,
            id="four-different-reasons",
        ),
        pytest.param(("orca unavailable",) * 4, 1, id="one-reason"),
    ],
)
def test_undetermined_rows_are_grouped_by_their_unread_reason(ctx, reasons, expected):
    rows = [obs(f"D{n}", outcome="succeeded", status="completed") for n in range(1, 5)]
    sources = tuple(
        SourceCoverage(f"orca worker-show D{n}", "unscanned", None, reason)
        for n, reason in enumerate(reasons, 1)
    )
    result = classify_all(sweep_input(ctx.now, orca_rows=rows, sources=sources), ctx)
    assert {r.classification.class_name for r in result.rows} == {UNKNOWN}

    section = block(report.render(result, ctx), "## Could not determine")

    assert len(groups_of(section)) == expected
    ids = [r["ID"] for _, table in tables(section) for r in table]
    assert sorted(ids) == [f"orca:D{n}" for n in range(1, 5)]
    assert section.splitlines().count(report.UNDETERMINED_NEXT_LINE) == 1
    for reason in set(reasons):
        assert section.count(f"- Source reason (worker-show): {reason}") == 1


def test_notes_that_differ_only_past_the_cell_cut_give_two_groups(ctx):
    long = "n" * 210
    rows = [
        crow("orca:U1", UNKNOWN, "fallback", notes=(long + "a",)),
        crow("orca:U2", UNKNOWN, "fallback", notes=(long + "b",)),
    ]

    section = block(report.render(result_of(ctx, rows), ctx), "## Could not determine")

    assert len(groups_of(section)) == 2
    assert {f"- Note: {long}a", f"- Note: {long}b"} <= set(section.splitlines())


def test_a_reason_group_prints_shared_text_once_and_keeps_every_value(ctx):
    rows = [
        crow(
            f"orca:U{n}",
            UNKNOWN,
            "fallback",
            evidence=evidence,
            notes=("same note",),
            lifecycle=lifecycle,
        )
        for n, evidence, lifecycle in (
            (1, "ev-a", "running"),
            (2, "ev-a", "stopped"),
            (3, "ev-b", "running"),
        )
    ]

    section = block(report.render(result_of(ctx, rows), ctx), "## Could not determine")

    lines = section.splitlines()
    assert lines[2] == (
        "3 sessions, 1 reasons. Each is in one reason group below and not in the "
        "Sessions table."
    )
    assert lines.count("- Note: same note") == 1
    assert "- Evidence E1 (2 sessions): ev-a" in lines
    table = {r["ID"]: r for r in tables(section)[0][1]}
    assert [table[f"orca:U{n}"]["Evidence"] for n in (1, 2, 3)] == ["E1", "E1", "ev-b"]
    assert [table[f"orca:U{n}"]["Lifecycle"] for n in (1, 2, 3)] == [
        "running",
        "stopped",
        "running",
    ]
    shared = next(ln for ln in lines if ln.startswith("- Same for all: "))
    assert report.SAFE_COLUMN in shared
    assert "Lifecycle" not in shared


def rebuilt_rows(section: str) -> dict[str, dict[str, str]]:
    """Every row of the reason groups with all its values: the table cells, plus what the
    group prints once (``Same for all``, ``Evidence``), with the evidence codes expanded."""
    columns = (*report._SESSION_DIMENSIONS, report.SAFE_COLUMN)
    found: dict[str, dict[str, str]] = {}
    for group in groups_of(section):
        codes: dict[str, str] = {}
        once: dict[str, str] = {}
        for line in group.splitlines():
            if code := re.match(r"- Evidence (E\d+) \(\d+ sessions\): (.*)", line):
                codes[code[1]] = code[2]
            elif line.startswith("- Evidence: "):
                once["Evidence"] = line.removeprefix("- Evidence: ")
            elif line.startswith("- Same for all: "):
                for part in line.removeprefix("- Same for all: ").split(" . "):
                    name = next(c for c in columns if part.startswith(f"{c} "))
                    once[name] = part.removeprefix(f"{name} ")
        for _, table in tables(group):
            for row in table:
                values = {**once, **row}
                values["Evidence"] = codes.get(values["Evidence"], values["Evidence"])
                found[values.pop("ID")] = values
    return found


def test_every_value_of_every_undetermined_row_can_be_rebuilt(ctx):
    released = SafeToClose("no", "could not determine", "not releasable")
    rows = [
        crow(
            f"orca:U{n}",
            UNKNOWN,
            "fallback",
            evidence=evidence,
            notes=(note,),
            lifecycle=lifecycle,
        )
        for n, evidence, note, lifecycle in (
            (1, "ev-a", "note one", "running"),
            (2, "ev-a", "note one", "stopped"),
            (3, "ev-b", "note one", "running"),
            (4, "ev-c", "note two", "running"),
            (5, "ev-c", "note two", "running"),
        )
    ]
    rows[2] = replace(rows[2], safe=released)  # differs inside its group

    section = block(report.render(result_of(ctx, rows), ctx), "## Could not determine")

    expected = {
        r.row.row_id: {
            **{
                name: value or "none"
                for name, value in zip(
                    report._SESSION_DIMENSIONS, report._dimension_cells(r)
                )
            },
            report.SAFE_COLUMN: report._safe_cell(r),
            "Evidence": r.classification.evidence,
        }
        for r in rows
    }
    assert len(groups_of(section)) == 2
    assert rebuilt_rows(section) == expected
    assert (
        expected["orca:U3"][report.SAFE_COLUMN]
        != (expected["orca:U1"][report.SAFE_COLUMN])
    )


NO_CONTRACT_HEADING = "### Settled workers with no contract read"


def test_settled_workers_with_no_contract_read_are_their_own_group(ctx):
    unread = crow("orca:U1", UNKNOWN, "fallback", notes=(NOTE_NO_CONTRACT,))
    other = crow("orca:U2", UNKNOWN, "fallback", notes=("some other reason",))
    section = block(
        report.render(result_of(ctx, [unread, other]), ctx), "## Could not determine"
    )
    head, group = section.split(NO_CONTRACT_HEADING)
    assert [r["ID"] for r in tables(head)[0][1]] == ["orca:U2"]
    assert [r["ID"] for r in tables(group)[0][1]] == ["orca:U1"]
    assert report.NO_CONTRACT_LINE in group
    assert (
        "Distinct affected sessions: 2" in group
    )  # one distinct line covers both tables


def test_no_settled_group_heading_when_no_row_has_the_missing_contract_note(ctx):
    plain = result_of(ctx, [crow("orca:U1", UNKNOWN, "fallback")])
    assert NO_CONTRACT_HEADING not in report.render(plain, ctx)


def test_report_literal_equals_the_classifier_note():
    assert report.NO_CONTRACT == NOTE_NO_CONTRACT
    assert report.INVALID_CONTRACT == NOTE_INVALID_CONTRACT


def test_invalid_contract_rows_of_any_class_are_listed_under_retained_problems(ctx):
    reasons = f"{NOTE_INVALID_CONTRACT} missing keys reason"
    finished = crow(
        "orca:D1",
        FINISHED,
        "finished",
        notes=("partial: usable not yet judged", reasons),  # not the first note
    )
    waiting = crow("orca:D2", WAITING, "waiting_signal", kind="a", notes=(reasons,))
    valid = crow("orca:D3", FINISHED, "finished")
    unread = crow("orca:U1", UNKNOWN, "fallback", notes=(NOTE_NO_CONTRACT,))
    text = report.render(result_of(ctx, [finished, waiting, valid, unread]), ctx)

    retained = block(text, "## Retained problems").splitlines()
    assert f"- orca:D1 ({FINISHED}): {reasons}" in retained
    assert f"- orca:D2 ({WAITING}): {reasons}" in retained
    assert not any("orca:D3" in line or "orca:U1" in line for line in retained)
    assert NO_RECORDS not in retained
    # the unread row stays in its own group, and no invalid row joins it
    group = block(text, "## Could not determine").split(NO_CONTRACT_HEADING)[1]
    assert "orca:U1" in group and "orca:D1" not in group and "orca:D2" not in group
    assert len(report.SECTIONS) == 13


def test_no_invalid_contract_bullet_when_no_row_has_the_note(ctx):
    plain = result_of(ctx, [crow("orca:D1", FINISHED, "finished")])
    retained = block(report.render(plain, ctx), "## Retained problems")
    assert NOTE_INVALID_CONTRACT not in retained


def test_wc13_row_is_listed_under_retained_problems(ctx):
    flagged = crow(
        "orca:D9", WORKING, "working", notes=(WC13,), orca=obs("D9", parent="D0")
    )
    plain = crow("orca:D8", WORKING, "working")
    text = report.render(result_of(ctx, [plain, flagged]), ctx)
    retained = block(text, "## Retained problems").splitlines()
    assert "- orca:D9: WC-13 violation, review" in retained
    assert not any("orca:D8" in line for line in retained)
    assert NO_RECORDS not in retained


def test_d9_origin_not_proved_note_is_in_the_row_and_in_the_json_notes(ctx):
    row = crow(
        "transcript:P1",
        PERSON_ACTIVE,
        "person_active",
        person=True,
        notes=(ORIGIN_NOT_PROVED,),
        last=ctx.now - MINUTE,
    )
    result = result_of(ctx, [row])
    printed = sessions_table(report.render(result, ctx))[0]
    assert ORIGIN_NOT_PROVED in printed["Notes"]
    entry = report.to_json(result, ctx, "/r.md")["rows"][0]
    assert entry["person_started"] is True
    assert ORIGIN_NOT_PROVED in entry["notes"]


def test_rule6_finished_rows_never_say_admitted_or_accepted(ctx):
    result = classify_all(settled_input(ctx.now), ctx)
    classes = {c.row.row_id: c.classification.class_name for c in result.rows}
    assert classes == {"orca:D1": FINISHED, "orca:D2": FINISHED}
    # The guard-refused body quotes both words; the report must not repeat them.
    text = report.render(result, ctx)
    dumped = json.dumps(report.to_json(result, ctx, "/r.md"), ensure_ascii=False)
    for word in ("admitted", "accepted"):
        assert word not in text.lower()
        assert word not in dumped.lower()


# ===========================================================================================
# Builder decisions: ten dimensions as columns (OQ-11), dimension 9
# ===========================================================================================

DIMENSION_KEYS = {
    "lifecycle",
    "phase",
    "health",
    "approval",
    "freshness",
    "freshness_age_s",
    "result",
    "admission",
    "evidence_packet",
    "tests_review",
}
ROW_KEYS = {
    "row_id",
    "class",
    "waiting_kind",
    "rule",
    "evidence",
    "notes",
    "policy",
    "person_started",
    "safe_to_close",
}


def dimension_result(ctx: SweepContext) -> SweepResult:
    return result_of(
        ctx,
        [
            crow(
                "orca:P1",
                WORKING,
                "working",
                policy="frozen",
                lifecycle="running",
                phase="build",
                health="failed result",
                approval="granted",
                freshness="fresh",
                freshness_age_s=30,
                result="succeeded",
                admission="unknown",
                evidence_packet="present",
                tests_review=None,
            ),
            crow("orca:P2", WORKING, "working", policy=None, tests_review="passed"),
        ],
    )


def test_ten_dimensions_are_sessions_columns_and_not_json_keys(ctx):
    result = dimension_result(ctx)
    text = report.render(result, ctx)
    headers, rows = tables(block(text, "## Sessions"))[0]
    assert headers == SESSION_COLUMNS
    first = {r["ID"]: r for r in rows}["orca:P1"]
    assert (first["Lifecycle"], first["Phase"], first["Health"]) == (
        "running",
        "build",
        "failed result",
    )
    assert (first["Approval"], first["Freshness"], first["Result"]) == (
        "granted",
        "fresh (30s)",
        "succeeded",
    )
    assert (first["Admission"], first["Evidence packet"]) == ("unknown", "present")
    assert first["Tests/review"] == "unavailable"  # None prints unavailable
    payload = report.to_json(result, ctx, "/r.md")
    assert dimension_guard_violations(payload) == []


# Issue 706 (owner ruling Q3 = yes, recorded in the design task's owner-answers.md): a row gains
# the additive key ``detail``, and four dimension keys may appear, only under
# ``rows[].detail.dimensions``. Everything else in DIMENSION_KEYS stays out of the JSON.
# Issue 1599 adds the fifth key ``progress``.
DETAIL_DIMENSION_KEYS = {
    "lifecycle",
    "health",
    "result",
    "freshness",
    "progress",
    "retry",
}


def dimension_guard_violations(payload: dict) -> list[str]:
    """What breaks the R1-01 rule: row keys, the exact dimensions object, any stray key."""
    out = []
    for r in payload["rows"]:
        if set(r) != ROW_KEYS | {"detail"}:
            out.append(f"row keys {sorted(r)}")
        dims = r.get("detail", {}).get("dimensions", {})
        if set(dims) != DETAIL_DIMENSION_KEYS:
            out.append(f"detail.dimensions keys {sorted(dims)}")
    rest = {
        **payload,
        "rows": [
            {**r, "detail": {k: v for k, v in r["detail"].items() if k != "dimensions"}}
            for r in payload["rows"]
        ],
    }
    stray = json_keys(rest) & DIMENSION_KEYS
    if stray:
        out.append(f"dimension keys outside detail.dimensions: {sorted(stray)}")
    return out


def _dimension_payload(ctx: SweepContext) -> dict:
    return json.loads(
        json.dumps(
            report.to_json(dimension_result(ctx), ctx, "/r.md"), ensure_ascii=False
        )
    )


def test_the_dimension_guard_fails_on_a_dimension_key_at_the_row_top_level(ctx):
    payload = _dimension_payload(ctx)
    payload["rows"][0]["lifecycle"] = "running"
    assert dimension_guard_violations(payload) != []


@pytest.mark.parametrize(
    "where",
    ["row", "detail", "dimensions", "links", "top"],
)
@pytest.mark.parametrize(
    "key",
    [
        "phase",
        "approval",
        "admission",
        "evidence_packet",
        "tests_review",
        "freshness_age_s",
    ],
)
def test_the_dimension_guard_fails_on_a_never_exported_key_anywhere(ctx, where, key):
    payload = _dimension_payload(ctx)
    holder = {
        "row": payload["rows"][0],
        "detail": payload["rows"][0]["detail"],
        "dimensions": payload["rows"][0]["detail"]["dimensions"],
        "links": payload["rows"][0]["detail"]["links"],
        "top": payload,
    }[where]
    holder[key] = "x"
    assert dimension_guard_violations(payload) != []


def test_the_dimension_guard_fails_on_a_dimension_key_outside_detail_dimensions(ctx):
    payload = _dimension_payload(ctx)
    payload["rows"][0]["detail"]["health"] = "x"
    payload["summary"]["freshness"] = 1
    assert len(dimension_guard_violations(payload)) == 1


# --- Issue 706: rows[].detail and worktrees[].branch / origin_repo ---------------------------

# The JSON shape written before issue 706 (types per key); every one must survive.
PRE_706_TOP = {
    "schema_version": int,
    "observed_at": str,
    "collected": dict,
    "scope": dict,
    "window": str,
    "orca_available": bool,
    "sources": list,
    "rows": list,
    "worktrees": list,
    "waiting": dict,
    "asks": list,
    "safety_net": dict,
    "summary": dict,
    "report_path": str,
}
PRE_706_ROW = {
    "row_id": str,
    "class": str,
    "waiting_kind": (str, type(None)),
    "rule": str,
    "evidence": str,
    "notes": list,
    "policy": (str, type(None)),
    "person_started": (bool, type(None)),
    "safe_to_close": dict,
}
PRE_706_WORKTREE = {
    "path": str,
    "status_read": bool,
    "uncommitted": (bool, type(None)),
    "unpushed": (bool, type(None)),
    "dev_tasks_unsaved": (bool, type(None)),
    "frozen": (bool, type(None)),
    "packages": list,
    "shared_package_ids": list,
    "removable": str,
    "removable_reason": (str, type(None)),
}
FORK = "ironbellyorg/ironclaude"


def _survives(spec: dict, value: dict) -> list[str]:
    out = []
    for key, typ in spec.items():
        allowed = typ if isinstance(typ, tuple) else (typ,)
        if key not in value:
            out.append(f"missing {key}")
        elif type(value[key]) not in allowed:
            out.append(f"{key}: {type(value[key]).__name__}")
    return out


def detail_result(ctx, branch=None, origin=None, *, with_worktree=True):
    wts = [wtree("/wt/a", branch=branch, origin_repo=origin)] if with_worktree else []
    row = crow(
        "orca:D1",
        WORKING,
        "working",
        evidence="liveness_verdict live",
        orca=obs("D1", worktree_path="/wt/a/" if with_worktree else None),
        lifecycle="running",
        health="ok",
        result="unknown",
    )
    return result_of(ctx, [row], worktrees=wts)


def test_json_keeps_every_key_written_before_issue_706(ctx):
    payload = report.to_json(detail_result(ctx, "x/issue-1", FORK), ctx, "/r.md")
    assert _survives(PRE_706_TOP, payload) == []
    assert payload["schema_version"] == 1
    assert type(payload["schema_version"]) is int
    assert all(_survives(PRE_706_ROW, r) == [] for r in payload["rows"])
    assert all(_survives(PRE_706_WORKTREE, w) == [] for w in payload["worktrees"])
    # the one top-level key added since is ask_coverage (issue 757)
    assert set(payload) == set(PRE_706_TOP) | {"ask_coverage"}
    assert payload["worktrees"][0]["branch"] == "x/issue-1"
    assert payload["worktrees"][0]["origin_repo"] == FORK


@pytest.mark.parametrize(
    ("branch", "origin", "number", "url"),
    [
        (
            "ironbelly/issue-706",
            FORK,
            706,
            "https://github.com/ironbellyorg/ironclaude/issues/706",
        ),
        (
            "issue-706-words",
            FORK,
            706,
            "https://github.com/ironbellyorg/ironclaude/issues/706",
        ),
        (
            "ironbelly/issue-706-plan",
            FORK,
            706,
            "https://github.com/ironbellyorg/ironclaude/issues/706",
        ),
        ("main", FORK, None, None),
        ("feature/x", FORK, None, None),
        ("ironbelly/issue-706", "superclaude-org/superclaude_framework", 706, None),
        ("ironbelly/issue-706", None, 706, None),
        (None, FORK, None, None),
    ],
)
def test_issue_number_comes_from_the_branch_and_a_url_only_for_the_fork(
    ctx, branch, origin, number, url
):
    payload = report.to_json(detail_result(ctx, branch, origin), ctx, "/r.md")
    detail = payload["rows"][0]["detail"]
    assert (detail["branch"], detail["origin_repo"]) == (branch, origin)
    issue = detail["links"]["issue"]
    if number is None:
        assert issue is None
    else:
        assert issue == {"number": number, "url": url, "basis": "branch name"}
    assert detail["links"]["pull_request"] is None


@pytest.mark.parametrize(
    "branches, origin, linked",
    [
        (("a/issue-9",), FORK, True),
        ((), FORK, False),  # none, which is also what an unread source gives
        (("a/issue-9", "a/issue-9"), FORK, False),
        (("a/issue-9",), "superclaude-org/superclaude_framework", False),
    ],
)
def test_pull_request_link_needs_exactly_one_pull_request_of_the_branch(
    ctx, branches, origin, linked
):
    from superclaude.cli.sweep.models import PullRequest

    pulls = tuple(
        PullRequest(n, "t" * 200, b, True) for n, b in enumerate(branches, start=7)
    )
    result = dataclasses.replace(
        detail_result(ctx, "a/issue-9", origin), pull_requests=pulls
    )
    payload = report.to_json(result, ctx, "/r.md")
    link = payload["rows"][0]["detail"]["links"]["pull_request"]
    assert link == (
        {
            "number": 7,
            "url": f"https://github.com/{FORK}/pull/7",
            "draft": True,
            "title": "t" * report.PR_TITLE_MAX,
            "basis": "branch name",
        }
        if linked
        else None
    )


def test_detail_of_a_row_with_a_worktree_is_complete(ctx):
    payload = report.to_json(detail_result(ctx, "a/issue-9", FORK), ctx, "/r.md")
    assert payload["rows"][0]["detail"] == {
        "worktree_path": "/wt/a/",
        "branch": "a/issue-9",
        "origin_repo": FORK,
        "links": {
            "issue": {
                "number": 9,
                "url": "https://github.com/ironbellyorg/ironclaude/issues/9",
                "basis": "branch name",
            },
            "pull_request": None,
        },
        "dimensions": {
            "lifecycle": "running",
            "health": "ok",
            "result": "unknown",
            "freshness": "unknown",
            "progress": "unknown",
            "retry": "none",
        },
        "summary": "working: liveness_verdict live",
        "recommendation": report.NEXT_INSPECTION["working"],
        "source": {
            "worktree_path": "orca",
            "branch": "git",
            "origin_repo": "git",
            "links": "derived",
            "dimensions": "sweep",
            "summary": "derived",
            "recommendation": "derived",
        },
        "request_loop": {  # issue 1264: a row built without a log
            "session_id": None,
            "log_path": None,
            "terminals": [],
            "kind": "unknown",
            "log_complete": None,
            "first_request_at": None,
            "newest_request_at": None,
            "last_reply_at": None,
            "helper_newest_write_at": None,
            "helpers_complete": False,
            "replaced": None,
        },
    }


def test_a_row_without_a_worktree_has_null_path_branch_origin_and_issue(ctx):
    payload = report.to_json(detail_result(ctx, with_worktree=False), ctx, "/r.md")
    detail = payload["rows"][0]["detail"]
    assert detail["worktree_path"] is None
    assert detail["branch"] is None
    assert detail["origin_repo"] is None
    assert detail["links"] == {"issue": None, "pull_request": None}
    assert detail["dimensions"] == {
        "lifecycle": "running",
        "health": "ok",
        "result": "unknown",
        "freshness": "unknown",
        "progress": "unknown",
        "retry": "none",
    }
    assert detail["summary"] == "working: liveness_verdict live"
    # the recommendation does not depend on a worktree
    assert detail["recommendation"] == report.NEXT_INSPECTION["working"]
    assert set(detail["source"]) == {
        "worktree_path",
        "branch",
        "origin_repo",
        "links",
        "dimensions",
        "summary",
        "recommendation",
    }
    assert json_keys(payload).isdisjoint(
        {"phase", "approval", "admission", "evidence_packet", "tests_review"}
    )
    assert dimension_guard_violations(payload) == []


def listed_rows(text: str) -> dict[str, dict[str, str]]:
    """Every row that is not historical, as printed: in the Sessions table, or in its
    reason group when it could not be determined."""
    sessions = block(text, "## Sessions").split("\n### ")[0]
    found = {r["ID"]: r for _, table in tables(sessions) for r in table}
    found.update(rebuilt_rows(block(text, "## Could not determine")))
    return found


def dimension_cells(text: str) -> dict[str, tuple[str, str, str, str]]:
    """``ID -> (Lifecycle, Health, Result, Freshness)`` as printed for each listed row."""
    return {
        row_id: (r["Lifecycle"], r["Health"], r["Result"], r["Freshness"])
        for row_id, r in listed_rows(text).items()
    }


def test_undetermined_rows_are_left_out_of_the_sessions_table(ctx):
    rows = [
        crow("orca:U1", UNKNOWN, "fallback"),
        crow("orca:W1", WORKING, "working"),
        crow("orca:I1", IDLE, "idle"),
    ]

    text = report.render(result_of(ctx, rows), ctx)

    section = block(text, "## Sessions").splitlines()
    assert section[0] == "## Sessions (1/3)"
    assert section[2] == (
        "1 here + 1 under Could not determine = 2 visible; + 1 under Historical "
        "sessions = 3 total"
    )
    assert [r["ID"] for r in sessions_table(text)] == ["orca:W1"]


def test_a_sessions_section_with_no_table_rows_keeps_its_sum_and_fixed_lines(ctx):
    text = report.render(result_of(ctx, [crow("orca:U1", UNKNOWN, "fallback")]), ctx)

    assert [ln for ln in block(text, "## Sessions").splitlines() if ln] == [
        "## Sessions (0/1)",
        "0 here + 1 under Could not determine = 1 visible; + 0 under Historical "
        "sessions = 1 total",
        report.SP24_LINE,
        report.SAFE_TO_CLOSE_LINE,
        NO_RECORDS,
    ]


def test_an_undetermined_row_with_an_invalid_contract_points_to_its_group(ctx):
    reasons = f"{NOTE_INVALID_CONTRACT} missing keys reason"
    rows = [
        crow("orca:U1", UNKNOWN, "fallback", notes=(reasons,)),
        crow("orca:D1", FINISHED, "finished", notes=(reasons,)),
    ]

    text = report.render(result_of(ctx, rows), ctx)

    retained = block(text, "## Retained problems").splitlines()
    assert f"- orca:U1 ({UNKNOWN}): invalid contract, see reason R1" in retained
    assert f"- orca:D1 ({FINISHED}): {reasons}" in retained
    assert f"- Note: {reasons}" in block(text, "## Could not determine").splitlines()


def ttail(sid: str, last: datetime, *, readable: bool = True) -> TranscriptTail:
    return TranscriptTail(
        path=Path(f"/home/u/.claude/projects/key/{sid}.jsonl"),
        session_id=sid,
        readable=readable,
        last_record_ts=last,
        first_record_ts=last,
        tail_complete=True,
        mtime=last,
        project_key="key",
    )


def test_lifecycle_health_and_result_cells_come_from_the_classifier(ctx):
    # TST-F4: the cells are filled by ``classify_all`` (not by hand) and printed by ``render``.
    # D1 settled with a succeeded contract; D2 settled with a failed contract; D3 running with
    # no contract; D4 has no outcome and a blocked contract (the Result prints ``null``).
    inp = sweep_input(
        ctx.now,
        orca_rows=(
            obs("D1", outcome="succeeded", status="completed", worktree_path="/wt/ok"),
            obs("D2", outcome="failed", status="completed", worktree_path="/wt/bad"),
            obs("D3", outcome="pending", status="in_progress", worktree_path="/wt/run"),
            obs("D4", status="in_progress", worktree_path="/wt/blocked"),
        ),
        contracts=(
            ContractRecord(Path("/wt/ok/return-contract.yaml"), "succeeded"),
            ContractRecord(Path("/wt/bad/return-contract.yaml"), "failed"),
            ContractRecord(
                Path("/wt/blocked/return-contract.yaml"),
                "blocked",
                blocked_question="Which branch?",
            ),
        ),
    )

    text = report.render(classify_all(inp, ctx), ctx)

    assert dimension_cells(text) == {
        "orca:D1": ("settled", "unknown", "succeeded", "unknown"),
        "orca:D2": ("settled", "failed result", "failed", "unknown"),
        "orca:D3": ("running", "unknown", "unknown", "unknown"),
        "orca:D4": ("unknown", "unknown", "null", "unknown"),
    }


def test_freshness_cell_comes_from_the_classifier_for_a_fresh_and_a_stale_transcript(
    ctx,
):
    # TST-F4: no Orca row is in scope, so the join guard holds and each transcript is a person
    # session. The fresh one is 5 min old; the stale ones are 7 h old (the window is 6 h).
    # A readable stale transcript is historical (idle) and not a Sessions row; an unreadable
    # one is could not determine, so its stale freshness is printed.
    fresh = ttail("fresh-one", ctx.now - 5 * MINUTE)
    stale_readable = ttail("stale-readable", ctx.now - 7 * HOUR)
    stale_unreadable = ttail("stale-unreadable", ctx.now - 7 * HOUR, readable=False)
    inp = replace(
        sweep_input(ctx.now),
        transcripts=(fresh, stale_readable, stale_unreadable),
    )

    result = classify_all(inp, ctx)
    text = report.render(result, ctx)

    assert dimension_cells(text) == {
        "transcript:fresh-one": ("unknown", "unknown", "unknown", "fresh (300s)"),
        "transcript:stale-unreadable": (
            "unknown",
            "unknown",
            "unknown",
            "stale (25200s)",
        ),
    }
    by_id = {r.row.row_id: r for r in result.rows}
    assert by_id["transcript:stale-readable"].classification.class_name == IDLE
    assert by_id["transcript:stale-readable"].row.freshness == "stale"
    assert by_id["transcript:stale-readable"].row.freshness_age_s == 25200
    assert "transcript:stale-readable" in block(text, "## Historical sessions")


def test_dimension_9_prints_frozen_or_unknown_never_not_frozen(ctx):
    result = dimension_result(ctx)
    text = report.render(result, ctx)
    policy = {r["ID"]: r["Policy"] for r in sessions_table(text)}
    assert policy == {"orca:P1": "frozen", "orca:P2": "unknown"}
    assert "not frozen" not in text.lower()
    payload = report.to_json(result, ctx, "/r.md")
    assert [r["policy"] for r in payload["rows"]] == ["frozen", None]
    assert "not frozen" not in json.dumps(payload).lower()


# ===========================================================================================
# DESIGN 7.5 cases added by reflect run 2: set-union count and the three renderer bans
# ===========================================================================================


def test_every_session_count_line_is_a_set_union_not_a_sum(ctx):
    # S is listed twice: in Waiting (b) by its kind and in Could not determine by its class.
    rows = [
        crow("orca:A1", WAITING, "waiting_signal", kind="a"),
        crow("orca:A2", WAITING, "waiting_signal", kind="a"),
        crow("orca:B1", WAITING, "waiting_signal", kind="b"),
        crow("orca:S", UNKNOWN, "fallback", kind="b"),
        crow("orca:U1", UNKNOWN, "fallback"),
    ]
    text = report.render(result_of(ctx, rows), ctx)
    count_lines = [ln for ln in text.splitlines() if "Distinct affected sessions" in ln]
    pattern = re.compile(r"^Distinct affected sessions: \d+ \(set union, not a sum\)$")
    assert all(pattern.match(ln) for ln in count_lines)
    # Waiting (a), Waiting (b), Could not determine: two each; the Shift Brief union is 5.
    assert count_lines == [distinct(2), distinct(2), distinct(2), distinct(5)]
    assert distinct(6) not in text  # the sum of the section counts
    assert distinct(5) in block(text, "## Shift Brief").splitlines()


def test_report_holds_no_action_control(ctx):
    text = report.render(full_result(ctx), ctx)
    # The payloads are present, so the checks below are not vacuous.
    assert "&lt;button&gt;" in text
    assert "\\[x\\] orca:C1" in text
    assert re.search(r"(?m)^\s*[-*+]\s+\[[ xX]\]", text) is None
    assert re.search(r"(?<!\\)\[[ xX]\]", text) is None
    low = text.lower()
    for tag in ("<button", "<form", "<input", "<a "):
        assert tag not in low, tag


def test_report_holds_no_command_to_paste(ctx):
    text = report.render(full_result(ctx), ctx)
    assert "```" not in text
    assert "~~~" not in text
    assert not any(line.lstrip().startswith("$ ") for line in text.splitlines())
    assert len(text.splitlines()) > 40  # the fixture fills every section


def test_report_gives_no_advice_to_delete_anything_under_dev_tasks(ctx):
    text = report.render(full_result(ctx), ctx)
    mentions = [ln for ln in text.splitlines() if ".dev/tasks/" in ln.lower()]
    assert len(mentions) >= 4  # Waiting (a), Retained problems, Sessions, Worktrees
    banned = re.compile(r"delete|remove|rm |clean", re.IGNORECASE)
    for line in mentions:
        assert banned.search(line) is None, line


# --- Issue 954, Task 8: the kept-copy labels reach both report formats ---------------------------------

KEPT_SOURCES = (
    ("contract D1", "read (kept copy)", 5, None),
    ("contract D3", "unscanned", None, "kept copy refused: hash mismatch"),
    (
        "contract D4",
        "read (kept copy; window check skipped: dispatch_ended absent)",
        7,
        None,
    ),
    ("contract D5", "read (kept copy; window start unknown)", 9, None),
    (
        "contract D6",
        "unscanned",
        None,
        "kept copy refused: kept_at outside the dispatch window",
    ),
)


def _kept_report_result(ctx):
    finished = obs("D1", outcome="succeeded", status="completed")
    conflict = obs("D2", outcome="failed", status="completed")
    kept_paths = {
        d: Path(f"/sweep-root/.dev/run-contracts/{d}/return-contract.yaml")
        for d in ("D1", "D2")
    }
    inp = sweep_input(
        ctx.now,
        orca_rows=(finished, conflict),
        contracts=(
            ContractRecord(
                path=kept_paths["D1"], worker_status="succeeded", kept_dispatch="D1"
            ),
            ContractRecord(
                path=kept_paths["D2"], worker_status="succeeded", kept_dispatch="D2"
            ),
        ),
        sources=tuple(SourceCoverage(*s) for s in KEPT_SOURCES),
    )
    return classify_all(inp, ctx)


def test_the_kept_copy_labels_reach_the_text_report_and_the_json(ctx):
    # report.py already prints each source's coverage and unscanned text, and each row's evidence
    # and notes, through ``sanitize`` (lines 305-319 and 905-928); this test shows that sanitize
    # leaves every kept-copy label as written, so report.py needs no edit.
    result = _kept_report_result(ctx)
    text = report.render(result, ctx)
    payload = report.to_json(result, ctx, "/r.md")

    sources = {s["name"]: s for s in payload["sources"]}
    for name, coverage, _, unscanned in KEPT_SOURCES:
        assert sources[name]["coverage"] == coverage
        assert sources[name]["unscanned"] == unscanned
        assert coverage in text
        if unscanned:
            assert f"unscanned: {unscanned}" in text

    rows = {r["row_id"]: r for r in payload["rows"]}
    assert rows["orca:D1"]["class"] == FINISHED
    assert "parsed kept copy" in rows["orca:D1"]["evidence"]
    assert "parsed kept copy" in text
    assert rows["orca:D2"]["class"] == UNKNOWN
    assert (
        "conflict: kept copy disagrees with the Orca outcome"
        in rows["orca:D2"]["notes"]
    )
    assert "conflict: kept copy disagrees with the Orca outcome" in text


# --- The progress key (issue 1099, Task 9) ---------------------------------------------------

BEFORE_1099_KEYS = [
    "schema_version",
    "observed_at",
    "collected",
    "scope",
    "window",
    "orca_available",
    "sources",
    "rows",
    "worktrees",
    "waiting",
    "asks",
    "ask_coverage",
    "summary",
    "safety_net",
    "report_path",
]


def _task_facts(key: str, packages: int = 1) -> progress_contract.WorktreeFacts:
    counts = progress_contract.TaskCounts(
        total=4, complete=1, open=3, blocked=0, ruled=0, retrying=0, unstarted=2
    )
    package = progress_contract.PackageFacts(
        package_key=f"TASK-WF-{key}-20261223-000000",
        plan_revision="a" * 16,
        source_revision="b" * 16,
        input_revision="c" * 16,
        stage_index=2,
        phase="running",
        state="ok",
        reason=None,
        tasks=counts,
    )
    return progress_contract.WorktreeFacts(
        worktree_key=key,
        label=key,
        active=True,
        stage_word="implement",
        stage_index=2,
        basis="ledger",
        retries=0,
        last_change_at=None,
        steps=(),
        packages=tuple(
            dataclasses.replace(package, package_key=f"{package.package_key}-{n}")
            for n in range(packages)
        ),
    )


def _sweep_rows(count: int = 3, evidence: str = "evidence") -> list[ClassifiedRow]:
    return [
        crow(
            f"orca:D{n}",
            WORKING,
            "working",
            evidence=evidence,
            orca=obs(f"D{n}"),
            lifecycle="running",
            health="ok",
            result="unknown",
        )
        for n in range(1, count + 1)
    ]


def _listed(path: str, count: int) -> tuple[PackageRecord, ...]:
    """``count`` package records of the real entry size (a 28 character id)."""
    stem = path.rsplit("/", 1)[-1]
    return tuple(
        PackageRecord(
            id=f"TASK-WF-{stem[-5:]}{n:05d}-20261223-000000"[:28],
            location="to-do",
            has_final_line=None,
            archiving_marker=False,
            active=None,
            state="open",
        )
        for n in range(count)
    )


def _worktrees(count: int, listed: int, *, facts: bool, packages: int = 1):
    return [
        wtree(
            f"/wt/w{n:03d}",
            packages=_listed(f"/wt/w{n:03d}", listed),
            progress=_task_facts(f"w{n:03d}", packages) if facts else None,
        )
        for n in range(count)
    ]


def _size(payload: dict) -> int:
    return len(json.dumps(payload).encode("utf-8"))


def test_the_old_output_is_unchanged_when_no_worktree_carries_progress_facts(ctx):
    for worktrees in ([], _worktrees(3, 2, facts=False)):
        result = result_of(ctx, _sweep_rows(), worktrees=worktrees)
        payload = report.to_json(result, ctx, "/r.md")
        assert "progress" not in payload
        assert list(payload) == BEFORE_1099_KEYS


def test_progress_is_one_added_key_beside_worktrees_and_nothing_else_moves(ctx):
    rows = _sweep_rows()
    with_facts = result_of(ctx, rows, worktrees=_worktrees(3, 2, facts=True))
    without = result_of(ctx, rows, worktrees=_worktrees(3, 2, facts=False))

    payload = report.to_json(with_facts, ctx, "/r.md")
    before = report.to_json(without, ctx, "/r.md")

    keys = list(payload)
    assert keys[keys.index("worktrees") + 1] == "progress"
    assert [k for k in keys if k != "progress"] == list(before)
    assert {k: v for k, v in payload.items() if k != "progress"} == before
    document = payload["progress"]
    assert progress_contract.validate_document(document) == []
    assert document["observedAt"] == report._iso(with_facts.collected_end)
    assert document["generatedAt"] == report._iso(ctx.now)  # the scan's own clock
    assert document["producer"]["name"] == "superclaude-sweep"
    assert document["project"]["activeWorktrees"] == 3
    assert document["project"]["omittedWorktrees"] == 0
    assert all("packages_omitted" not in w for w in payload["worktrees"])


def test_a_worktree_without_facts_among_others_is_an_unread_unknown_row(ctx):
    worktrees = _worktrees(2, 1, facts=True) + [wtree("/wt/unread/")]
    payload = report.to_json(
        result_of(ctx, _sweep_rows(), worktrees=worktrees), ctx, "/r.md"
    )

    document = payload["progress"]
    unread = [w for w in document["worktrees"] if w["worktreeKey"] == "unread"]
    assert len(unread) == 1 and unread[0]["active"] is None
    assert unread[0]["reason"] == "unread"
    assert document["project"]["unknownWorktrees"] == 1
    assert document["coverage"] == "partial"
    assert progress_contract.validate_document(document) == []


def _hundred_worktrees(ctx, rows=None):
    """100 worktrees, each listing 235 packages: the sweep section alone is over budget."""
    return result_of(
        ctx, rows or _sweep_rows(), worktrees=_worktrees(100, 235, facts=True)
    )


def test_step_two_cuts_the_package_lists_from_the_last_worktree_backwards(ctx):
    full = _hundred_worktrees(ctx)
    plain = dataclasses.replace(
        full,
        worktrees=tuple(dataclasses.replace(w, progress=None) for w in full.worktrees),
    )
    uncut = report.to_json(plain, ctx, "/r.md")
    assert (
        _size(uncut) > progress_contract.SWEEP_FILE_BUDGET_BYTES
    )  # without progress already

    payload = report.to_json(full, ctx, "/r.md")

    document = payload["progress"]
    assert document["project"]["omittedWorktrees"] == 100
    assert document["worktrees"] == []
    assert document["coverage"] == "partial"
    assert _size(payload) <= progress_contract.SWEEP_FILE_BUDGET_BYTES
    assert _size(payload) <= sweepfile.SWEEP_FILE_MAX_BYTES
    entries = payload["worktrees"]
    cut = [i for i, w in enumerate(entries) if "packages_omitted" in w]
    assert cut and cut == list(range(cut[0], 100))  # a suffix: the last ones
    assert cut[0] > 0
    for i in cut:
        assert entries[i]["packages"] == [] and entries[i]["packages_omitted"] == 235
    for i in range(cut[0]):
        assert entries[i] == uncut["worktrees"][i]  # the earlier entries are untouched
    # the cut stops as soon as the file fits: one more list restored would not fit
    restored = {**payload, "worktrees": list(entries)}
    restored["worktrees"][cut[-1]] = uncut["worktrees"][cut[-1]]
    assert _size(restored) > progress_contract.SWEEP_FILE_BUDGET_BYTES
    # only progress and the cut entries differ; session rows are byte-equal
    assert json.dumps(payload["rows"]) == json.dumps(uncut["rows"])
    assert {k: v for k, v in payload.items() if k not in ("progress", "worktrees")} == {
        k: v for k, v in uncut.items() if k != "worktrees"
    }
    assert (
        sweepfile.parse_sweep(json.dumps(payload).encode("utf-8")).state == sweepfile.OK
    )


def test_step_one_alone_fits_when_only_the_progress_rows_are_over(ctx):
    rows = _sweep_rows()
    facts = lambda listed: result_of(  # noqa: E731
        ctx, rows, worktrees=_worktrees(100, listed, facts=True, packages=3)
    )
    plain = lambda listed: report.to_json(  # noqa: E731
        result_of(ctx, rows, worktrees=_worktrees(100, listed, facts=False)),
        ctx,
        "/r.md",
    )
    # the bytes one listed package adds, and the progress document without any cut
    unit = _size(plain(2)) - _size(plain(1))
    document = progress_contract.build_document(
        [w.progress for w in facts(1).worktrees],
        producer={"name": "superclaude-sweep", "version": "0"},
        project_key="/sweep-root",
        observed_at="2026-11-08T12:00:00Z",
        generated_at="2026-11-08T12:00:00Z",
        discovered=100,
        unreadable=0,
    )
    doc_len = len(json.dumps(document).encode("utf-8")) + len(', "progress": ')
    listed = (
        progress_contract.SWEEP_FILE_BUDGET_BYTES - doc_len // 2 - _size(plain(0))
    ) // unit
    assert _size(plain(listed)) < progress_contract.SWEEP_FILE_BUDGET_BYTES
    assert _size(plain(listed)) + doc_len > progress_contract.SWEEP_FILE_BUDGET_BYTES

    payload = report.to_json(facts(listed), ctx, "/r.md")

    assert 0 < payload["progress"]["project"]["omittedWorktrees"] < 100
    assert payload["progress"]["worktrees"]  # the first rows are kept
    assert all("packages_omitted" not in w for w in payload["worktrees"])
    assert _size(payload) <= progress_contract.SWEEP_FILE_BUDGET_BYTES


def test_session_rows_alone_over_budget_empty_every_list_and_publish_over_budget(ctx):
    rows = _sweep_rows(3, evidence="x" * 700_000)
    result = result_of(ctx, rows, worktrees=_worktrees(5, 20, facts=True))
    plain = dataclasses.replace(
        result,
        worktrees=tuple(
            dataclasses.replace(w, progress=None) for w in result.worktrees
        ),
    )
    uncut = report.to_json(plain, ctx, "/r.md")

    payload = report.to_json(result, ctx, "/r.md")

    assert len(json.dumps(uncut["rows"])) > progress_contract.SWEEP_FILE_BUDGET_BYTES
    assert _size(payload) > progress_contract.SWEEP_FILE_BUDGET_BYTES  # published over
    assert all(
        w["packages"] == [] and w["packages_omitted"] == 20
        for w in payload["worktrees"]
    )
    assert payload["progress"]["project"]["omittedWorktrees"] == 5
    assert payload["progress"]["coverage"] == "partial"
    assert json.dumps(payload["rows"]) == json.dumps(
        uncut["rows"]
    )  # never dropped or cut


_LISTING = "orca worktree ps"
_SHORT_LISTS = {
    "complete": ((SourceCoverage(_LISTING, "read", None, None),), True, "complete"),
    "truncated": (
        (SourceCoverage(_LISTING, "read", None, "worktree list truncated"),),
        True,
        "partial",
    ),
    "unread": (
        (SourceCoverage(_LISTING, "unscanned", None, "timeout"),),
        True,
        "partial",
    ),
    "unavailable": ((), False, "partial"),
    "project unknown": (
        (SourceCoverage("project scope", "root only", None, "identity unknown: x"),),
        True,
        "partial",
    ),
}


@pytest.mark.parametrize("case", sorted(_SHORT_LISTS))
def test_progress_coverage_is_partial_when_the_worktree_list_may_be_short(ctx, case):
    sources, available, coverage = _SHORT_LISTS[case]
    result = result_of(
        ctx,
        _sweep_rows(),
        worktrees=_worktrees(2, 1, facts=True),
        sources=sources,
        orca_available=available,
    )

    document = report.to_json(result, ctx, "/r.md")["progress"]

    assert document["coverage"] == coverage
    assert document["project"]["activeWorktrees"] == 2  # the listed ones still count
    assert progress_contract.validate_document(document) == []


def test_a_live_but_silent_row_is_in_the_sessions_table_and_the_shift_brief(ctx):
    text = report.render(
        result_of(
            ctx,
            [crow("orca:Q1", SILENT, "silent"), crow("orca:W1", WORKING, "working")],
        ),
        ctx,
    )

    cells = {r["ID"]: r for r in sessions_table(text)}
    assert SILENT in cells["orca:Q1"].values()
    brief = block(text, "## Shift Brief").splitlines()
    assert (
        "Sessions waiting on a person (a or b), live but silent or could not determine:"
        in brief
    )
    assert "Distinct affected sessions: 1 (set union, not a sum)" in brief


def test_published_step_names_are_sanitized(ctx):
    from superclaude.contracts import progress

    package = progress.PackageFacts(
        package_key="pk",
        plan_revision="",
        source_revision="",
        input_revision="",
        stage_index=2,
        phase="running",
        state="ok",
        reason=None,
        tasks=None,
        task_steps=(("1", "a\x1b[31m|b" + "c" * 200, "open"),),
    )
    facts = dataclasses.replace(
        progress.unknown_worktree("w", "w", "unread"), packages=(package,)
    )
    result = detail_result(ctx)
    result = dataclasses.replace(
        result,
        worktrees=tuple(
            dataclasses.replace(w, progress=facts) for w in result.worktrees
        ),
    )
    (_, name, _) = report._progress_facts(result)[0].packages[0].task_steps[0]
    assert "\x1b" not in name and "a|b" not in name
    assert len(name) == progress.TASK_STEP_NAME_MAX


# ===========================================================================================
# Packages stored once (issue 939, REQ-939003)
# ===========================================================================================

NOT_READ = "(worktree not fully read, see Source coverage)"


def package(pid: str, state: str) -> PackageRecord:
    return PackageRecord(pid, "to-do", None, False, None, state)


def rebuilt_packages(text: str) -> dict[str, dict[str, tuple[str, bool]]]:
    """``{worktree: {id: (state, shared)}}`` as the Worktrees section alone gives it."""
    section = block(text, "## Worktrees")
    ids: dict[str, list[str]] = {}
    titles: dict[str, tuple[str, bool]] = {}
    for line in section.splitlines():
        if title := re.match(
            r"(S\d+) \(state (differs by worktree|[a-z-]+)"
            r"(, active in several worktrees)?, \d+ packages, \d+ worktrees\)$",
            line,
        ):
            titles[title[1]] = (title[2], bool(title[3]))
        elif listed := re.match(r"(S\d+): (.*)$", line):
            ids.setdefault(listed[1], []).extend(listed[2].split(", "))
    found: dict[str, dict[str, tuple[str, bool]]] = {}
    for row in tables(section)[0][1]:
        held = found.setdefault(row["Path"], {})
        for item in row["Packages"].split(f" {NOT_READ}")[0].split(", "):
            if item in ("none", "none seen"):
                continue
            cell = re.match(r"(S\d+)(?:=([a-z-]+)( \(shared\))?)?$", item)
            assert cell, item
            value = (cell[2], bool(cell[3])) if cell[2] else titles[cell[1]]
            for pid in ids[cell[1]]:
                held[pid.replace("&#44;", ",")] = value
    return found


def test_the_worktree_package_map_can_be_rebuilt_from_the_report(ctx):
    long = "TASK-" + "x" * 245
    odd = "TASK,with ## marks"
    trees = [
        wtree(
            "/w1",
            packages=(
                package("a", "archived"),
                package(long, "unfinished"),
                package(odd, "archived"),
                package("m", "archived"),
            ),
        ),
        wtree(
            "/w2",
            packages=(package("a", "archived"), package("m", "conflict")),
            shared_package_ids=("a",),
        ),
        wtree("/w3"),
    ]
    trees.append(wtree("/" + "p" * 250, packages=(package("a", "archived"),)))

    text = report.render(result_of(ctx, worktrees=trees), ctx)

    assert rebuilt_packages(text) == {
        w.path: {
            report.sanitize(p.id): (p.state, p.id in w.shared_package_ids)
            for p in w.packages
        }
        for w in trees
    }
    section = block(text, "## Worktrees")
    catalog = [ln for ln in section.splitlines() if re.match(r"S\d+: ", ln)]
    listed = [pid for ln in catalog for pid in ln.split(": ", 1)[1].split(", ")]
    assert sorted(listed) == sorted(["a", long, odd.replace(",", "&#44;"), "m"])
    assert all(len(ln) <= report.PACKAGE_LINE_MAX or ", " not in ln for ln in catalog)
    assert text.count(long) == 1
    assert (
        section.splitlines().count(
            f"Packages of {ctx.root}: 4 packages in 4 sets, each package listed once"
        )
        == 1
    )


def test_a_long_set_wraps_between_ids_with_its_label_on_every_line(ctx):
    ids = [f"TASK-{n:04d}-" + "y" * 40 for n in range(30)]
    trees = [wtree("/w1", packages=tuple(package(i, "archived") for i in ids))]

    text = report.render(result_of(ctx, worktrees=trees), ctx)

    lines = [ln for ln in text.splitlines() if ln.startswith("S1: ")]
    assert len(lines) > 1
    assert all(len(ln) <= report.PACKAGE_LINE_MAX for ln in lines)
    assert [i for ln in lines for i in ln[4:].split(", ")] == ids


def test_a_mark_only_set_keeps_its_state_and_one_conflict_still_prints(ctx):
    trees = [
        wtree(
            "/w1",
            packages=(package("a", "archived"), package("b", "conflict")),
            shared_package_ids=("a",),
        ),
        wtree("/w2", packages=(package("a", "archived"), package("b", "archived"))),
    ]

    text = report.render(result_of(ctx, worktrees=trees), ctx)

    lines = block(text, "## Worktrees").splitlines()
    assert "S1 (state differs by worktree, 1 packages, 2 worktrees)" in lines
    assert (
        "S2 (state archived, active in several worktrees, 1 packages, 2 worktrees)"
        in lines
    )
    retained = block(text, "## Retained problems").splitlines()
    assert [ln for ln in retained if ln.startswith("- ")] == [
        "- S1: 1 packages in both to-do/ and done/ (conflict), see Worktrees",
        "- S2: 1 packages active in several worktrees, see Worktrees",
    ]


def test_an_interrupted_archive_prints_one_line_for_its_set(ctx):
    trees = [
        wtree(
            "/w1",
            packages=(
                package("a", "interrupted-archive"),
                package("b", "interrupted-archive"),
            ),
        )
    ]

    text = report.render(result_of(ctx, worktrees=trees), ctx)

    assert (
        "- S1: 2 packages with an interrupted archive (.archiving marker present), "
        "see Worktrees"
    ) in block(text, "## Retained problems").splitlines()


@pytest.mark.parametrize(
    ("name", "reason", "held", "cell"),
    [
        pytest.param(
            "package folder /w1/.dev/tasks/done",
            "package folder not readable",
            True,
            f"S1 {NOT_READ}",
            id="folder-unread",
        ),
        pytest.param(
            "package ledger /w1/.dev/tasks/to-do/a/progress.md",
            "ledger not readable",
            False,
            f"none seen {NOT_READ}",
            id="ledger-unread",
        ),
        pytest.param(
            "package /w1/.dev/tasks/to-do/a",
            "outside root",
            False,
            f"none seen {NOT_READ}",
            id="package-unread",
        ),
        pytest.param(
            "git status /w1",
            "worktree not readable",
            False,
            f"none seen {NOT_READ}",
            id="worktree-unreadable",
        ),
        pytest.param(
            "git status /w1",
            "time budget reached (90 s)",
            False,
            "none",
            id="status-unread-for-time",
        ),
        pytest.param(
            "package folder /w10/.dev/tasks/done",
            "package folder not readable",
            False,
            "none",
            id="another-worktree",
        ),
    ],
)
def test_an_unread_worktree_never_reads_as_one_with_no_package(
    ctx, name, reason, held, cell
):
    packages = (package("a", "archived"),) if held else ()
    result = result_of(
        ctx,
        worktrees=[wtree("/w1", packages=packages)],
        sources=(SourceCoverage(name, "unscanned", None, reason),),
    )

    section = block(report.render(result, ctx), "## Worktrees")

    assert tables(section)[0][1][0]["Packages"] == cell


@pytest.mark.parametrize(
    ("origins", "scope_row", "printed"),
    [
        pytest.param(("o/a", "o/b"), False, True, id="two-repositories"),
        pytest.param(("o/a", "o/a"), True, True, id="repo-check-not-run"),
        pytest.param(("o/a", None), False, False, id="one-repository-read"),
    ],
)
def test_the_repository_line_prints_only_when_one_repository_is_not_proven(
    ctx, origins, scope_row, printed
):
    trees = [
        wtree(f"/w{n}", packages=(package("a", "archived"),), origin_repo=origin)
        for n, origin in enumerate(origins, 1)
    ]
    sources = (
        (SourceCoverage("project scope", "repo check not run", None, "no row"),)
        if scope_row
        else ()
    )

    text = report.render(result_of(ctx, worktrees=trees, sources=sources), ctx)

    lines = block(text, "## Worktrees").splitlines()
    assert lines.count(report.REPO_NOT_CONFIRMED) == int(printed)
