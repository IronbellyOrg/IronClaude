"""Read-only probe: what the sweep says for each STOP code of a refused /sc:implement brief.

Run: uv run pytest <this file> -q -s
It only builds in-memory rows and prints classify.policy_of / classify.classify results.
It asserts nothing about the fix, so it passes before and after; read the printed PROBE lines.
"""

from datetime import datetime, timedelta, timezone
from pathlib import Path

from superclaude.cli.sweep.classify import classify, policy_of
from superclaude.cli.sweep.models import ContractRecord, SessionRow, SweepContext

NOW = datetime(2026, 11, 8, 12, 0, tzinfo=timezone.utc)
CTX = SweepContext(
    now=NOW,
    window=timedelta(hours=6),
    window_start=NOW - timedelta(hours=6),
    root=Path("/sweep-root"),
    runs=("R1",),
)


def make_row(status, reason=None, command=None):
    contract = ContractRecord(
        path=Path("/sweep-root/.dev/reports/run/return-contract.yaml"),
        worker_status=status,
        reason=reason,
        command=command,
    )
    return SessionRow(
        id="x",
        person_started=None,
        orca=None,
        contract=contract,
        transcript_path=None,
        transcript_readable=None,
        last_activity=None,
        gate_policy=None,
        row_id="orca:D1",
    )


CASES = [
    ("failed", "E-NO-SOURCE", "/sc:implement"),
    ("failed", "E-SOURCE-MISSING", "/sc:implement"),
    ("failed", "E-LEGACY", "/sc:implement"),
    ("failed", "E-PLAN-NOT-REVIEWED", "/sc:implement"),
    ("blocked", "E-PLAN-NOT-REVIEWED", "/sc:implement"),
    ("blocked", "E-NO-SOURCE", "/sc:implement"),
    ("failed", "E-NO-RULING", "/sc:implement"),
    ("failed", "E-HALT-QA", "/sc:implement"),
    ("blocked", "E-HALT-QA", "/sc:implement"),
    ("failed", "E-NO-SOURCE E-QA-FAIL", "/sc:implement"),
    ("failed", "E-RESUME-NEEDED", "/sc:implement"),
    ("blocked", None, "/sc:implement x"),
]


def test_probe_print_policy_for_each_code():
    from superclaude.cli.sweep import classify as classify_module

    for status, reason, command in CASES:
        row = make_row(status, reason, command)
        cls = classify(row, CTX)
        print(
            f"REF status={status} reason={reason} -> stop_codes="
            f"{classify_module._stop_codes(row.contract)} freeze_codes="
            f"{classify_module._freeze_codes(row.contract)}"
        )
        print(
            f"PROBE status={status} reason={reason} -> policy={policy_of(row)} "
            f"class={cls.class_name} rule={cls.rule} kind={cls.waiting_kind}"
        )
