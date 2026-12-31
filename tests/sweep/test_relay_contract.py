"""The sweep JSON that ``superclaude asks relay`` reads (issue 1210, Task 2 of the Stage 1 plan).

``cli/sweep/contract.py`` names the paths of the sweep JSON that ``cli/asks/relay.py`` reads
(``CONSUMED_FIELDS``). These tests run a real ``sweep run`` through ``CliRunner`` on a fixture
with one transcript ask, check that every path is there with the type the relay reads, feed the
same payload to ``relay.check``, and then delete or rename each path in turn to record what the
relay does.

The fixture is built here, because no existing test runs ``sweep run`` on a transcript that holds
an ask: ``tests/sweep/test_asks.py`` and ``tests/sweep/test_terminal_ask.py`` call the tail reader
and ``report.to_json`` directly.

Outcome classes of a mutation (section 5.3 of the design):

* ``fail-open``: ``relay.check`` returns 0, so the relay agent runs more often (a cost).
* ``tolerated``: the relay has a documented fallback, and ``check`` still returns 0.
* ``must-fail``: the relay would drop an ask or treat a scan as complete without seeing it, and
  ``check`` could return 1 (a silent all-clear). The test never records that exit 1 as expected;
  it asserts that the presence check of this file reports the missing path, which is the failure
  the contract test exists to raise.
"""

from __future__ import annotations

import copy
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import relay, store
from superclaude.cli.sweep import commands, contract, probes, report, sweep_group
from superclaude.cli.sweep import ledger as run_ledger

RUN = "run_aaaaaaaaaaaa"
SID = "00000000-0000-4000-8000-0000000000d1"
QUESTION = "Merge pull request 12 into integration?"


# --- the fixture: one sweep run with one transcript ask --------------------------------------


@pytest.fixture
def sweep_payload(sweep_root, patch_orca, patch_git, monkeypatch, fixed_now) -> dict:
    """The JSON of ``sweep run --run RUN`` on a person session whose last words are an ask."""
    return _run_sweep(
        sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, timedelta(minutes=10)
    )


def _run_sweep(
    sweep_root, patch_orca, patch_git, monkeypatch, fixed_now, idle: timedelta
) -> dict:
    """The sweep JSON when the session's last record, the ask, is ``idle`` old."""
    monkeypatch.setattr(probes, "read_orca_version", lambda: None)
    monkeypatch.delenv("ORCA_CLI_COMMAND", raising=False)
    patch_git.default = "## main\0"

    class _Clock(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed_now

    monkeypatch.setattr(commands, "datetime", _Clock)

    patch_orca.respond(
        ("orchestration", "worker-list", "--run", RUN, "--json"), {"workers": []}
    )
    patch_orca.respond(
        ("orchestration", "task-list", "--ready", "--run", RUN, "--json"), {"tasks": []}
    )
    patch_orca.respond(
        ("orchestration", "task-list", "--run", RUN, "--json"), {"tasks": []}
    )
    patch_orca.respond(("worktree", "ps", "--json"), {"worktrees": []})

    stamp = (fixed_now - idle).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    record = {
        "type": "assistant",
        "uuid": "uuid-0001",
        "sessionId": SID,
        "timestamp": stamp,
        "message": {
            "role": "assistant",
            "content": [
                {
                    "type": "text",
                    "text": f"Plan is ready.\n\nDECISION NEEDED: {QUESTION}",
                }
            ],
        },
    }
    sweep_root.transcript(
        session_id=SID, raw=(json.dumps(record) + "\n").encode("utf-8")
    )

    result = CliRunner().invoke(
        sweep_group,
        [
            "run",
            "--json-version",
            str(contract.RELAY_JSON_VERSION),
            "--run",
            RUN,
            "--root",
            str(sweep_root.root),
        ],
    )
    assert result.exit_code == 0, result.stderr
    payload = json.loads(result.stdout)
    assert [a["question"] for a in payload["asks"]] == [QUESTION]
    return payload


# --- reading a path of the contract ---------------------------------------------------------


def locations(payload: dict, path: str) -> list[tuple[dict, str]]:
    """Every ``(object, key)`` the path points at; empty when a step of the path is missing."""
    *steps, last = path.split(".")
    nodes: list = [payload]
    for step in steps:
        found: list = []
        for node in nodes:
            if step.endswith("[]"):
                items = node.get(step[:-2]) if isinstance(node, dict) else None
                if isinstance(items, list):
                    found.extend(items)
            elif isinstance(node, dict) and step in node:
                found.append(node[step])
        nodes = found
    return [(n, last) for n in nodes if isinstance(n, dict) and last in n]


def missing_fields(payload: dict) -> list[str]:
    """The presence check: the paths of ``CONSUMED_FIELDS`` that the payload does not carry."""
    return [p for p in contract.CONSUMED_FIELDS if not locations(payload, p)]


def delete(payload: dict, path: str) -> dict:
    mutated = copy.deepcopy(payload)
    for node, key in locations(mutated, path):
        del node[key]
    return mutated


def rename(payload: dict, path: str) -> dict:
    mutated = copy.deepcopy(payload)
    for node, key in locations(mutated, path):
        node[f"{key}_renamed"] = node.pop(key)
    return mutated


def _options_ok(value) -> bool:
    return isinstance(value, list) and all(
        isinstance(o, dict)
        and isinstance(o.get("label"), str)
        and isinstance(o.get("description"), str)
        for o in value
    )


# The type the relay reads each path as (the code that reads it is named in the comment).
TYPES = {
    # run_sweep refuses any other version
    "schema_version": lambda v: type(v) is int and v == 1,
    "asks[].ask_id": lambda v: (
        isinstance(v, str) and v
    ),  # store.observe, pending_relays
    "asks[].kind": lambda v: isinstance(v, str),  # store.observe, format_body
    "asks[].row_id": lambda v: isinstance(v, str),  # own_project_asks, format_body
    "asks[].question": lambda v: isinstance(v, str),  # store.observe, format_body
    "asks[].options": _options_ok,  # store.observe, format_body
    "asks[].project_key": lambda v: v is None or isinstance(v, str),  # own_project_asks
    "asks[].project_folder": lambda v: v is None or isinstance(v, str),  # _in_project
    "asks[].source_path": lambda v: (
        v is None or isinstance(v, str)
    ),  # store.observe, format_body
    "asks[].quality": lambda v: (
        isinstance(v, list) and all(isinstance(q, str) for q in v)
    ),
    "asks[].repairs": lambda v: (
        v is None or isinstance(v, str)
    ),  # store.observe, format_body
    "asks[].fields": lambda v: (
        v is None or isinstance(v, dict)
    ),  # the dashboard, not the relay
    "asks[].expired": lambda v: isinstance(v, bool),  # relay._is_expired, expired_rows
    "ask_coverage.complete": lambda v: isinstance(v, bool),  # coverage_unknown
    "ask_coverage.unknown_rows": lambda v: isinstance(v, list),  # relay.send summary
    "ask_coverage.excluded_rows": lambda v: (
        isinstance(v, list) and all(isinstance(r, str) for r in v)
    ),  # excluded_rows
    "report_path": lambda v: isinstance(v, str) and Path(v).is_file(),  # fallback path
    "sources[].name": lambda v: isinstance(v, str),  # fallback path
    "sources[].unscanned": lambda v: v is None or isinstance(v, str),  # fallback path
    "scope.root": lambda v: (
        isinstance(v, str) and v
    ),  # coverage_unknown, own_project_asks
    "scope.runs": lambda v: (
        isinstance(v, list)
        and len(v) == 1
        and re.fullmatch(run_ledger.RUN_ID_RE, v[0]) is not None
    ),  # single_run
}


def test_every_consumed_field_has_a_reader_type():
    assert set(TYPES) == set(contract.CONSUMED_FIELDS)


def test_the_payload_carries_every_consumed_field_with_the_type_the_relay_reads(
    sweep_payload,
):
    assert missing_fields(sweep_payload) == []
    for path in contract.CONSUMED_FIELDS:
        for node, key in locations(sweep_payload, path):
            assert TYPES[path](node[key]), (path, node[key])
    assert len(sweep_payload["asks"]) == 1
    assert sweep_payload["sources"], "the fixture must emit at least one source"


# --- relay.check on the same payload --------------------------------------------------------


def run_check(tmp_path: Path, payload: dict, now: datetime) -> tuple[int, int]:
    """``relay.check`` over a fixed payload: ``(exit code, pending relays)`` in a fresh ledger."""
    ledger = tmp_path / "asks-state" / "asks.json"
    run_file = tmp_path / "run-state" / "run-ledger.json"
    code = relay.check(now, ledger, run_file, lambda: (copy.deepcopy(payload), ""))
    pending = store.pending_relays(ledger, now, relay.single_run(payload))
    return code, len(pending)


def test_check_returns_0_with_one_pending_ask(tmp_path, sweep_payload, fixed_now):
    assert run_check(tmp_path, sweep_payload, fixed_now) == (0, 1)


# --- the source prefixes --------------------------------------------------------------------


def test_the_prefixes_are_one_object_and_cover_every_transcript_source(sweep_payload):
    assert contract.ASK_SOURCE_PREFIXES == ("claude project ", "transcript ")
    assert report.ASK_SOURCE_PREFIXES is contract.ASK_SOURCE_PREFIXES
    assert relay.ASK_SOURCE_PREFIXES is contract.ASK_SOURCE_PREFIXES
    names = [s["name"] for s in sweep_payload["sources"]]
    transcript_like = [
        n for n in names if re.search(r"transcript|claude project", n, re.IGNORECASE)
    ]
    assert transcript_like, names
    assert all(n.startswith(contract.ASK_SOURCE_PREFIXES) for n in transcript_like), (
        transcript_like
    )


# --- the mutation table (section 5.3 of the design) -----------------------------------------

# What ``relay.check`` does when a path of the sweep JSON is deleted or renamed, measured on the
# code of the base commit 68b0ad5cf. Each row names the reader.
#
# fail-open: ``check`` returns 0, so the relay agent runs (a cost, not a loss).
# tolerated: the path is read only on a path that this payload does not take (the report-text
#   fallback runs only when ``ask_coverage`` is absent as a whole; ``unknown_rows`` is read only by
#   ``relay.send`` for its summary); ``check`` still returns 0.
# must-fail: on this code a missing path can drop an ask or hide a pending one, and ``check``
#   returns 1 (a silent all-clear). The test does not record that exit 1 as expected: it asserts that
#   the presence check of this file reports the path, which is the failure the contract test
#   exists to raise. Deviation from the plan table: ``asks[].project_key`` belongs here too
#   (``own_project_asks`` drops a transcript ask whose key is missing), and ``scope.runs`` returns 0
#   in a single scan but 1 on a second scan (see the test after the table). ``scope.root`` used to
#   be must-fail too; since issue 1324 (item c) ``coverage_unknown`` counts a payload without a
#   usable root as unknown coverage, so a missing root is fail-open.
MUTATION_CLASS = {
    # only run_sweep reads it, and it fails the scan; ``check`` over a fixed payload returns 0
    "schema_version": "fail-open",
    "asks[].ask_id": "fail-open",  # store.observe raises KeyError, check catches it
    "asks[].kind": "fail-open",  # recorded as None; the ask is still pending
    "asks[].row_id": "fail-open",  # own_project_asks keeps it by project_key; recorded as None
    "asks[].question": "fail-open",  # recorded as None; the ask is still pending
    "asks[].options": "fail-open",  # recorded as []; the ask is still pending
    "asks[].project_key": "must-fail",
    "asks[].project_folder": "tolerated",  # issue 1238: an older sweep omits it; the key decides
    "asks[].source_path": "tolerated",  # issue 1298: read with .get; an older sweep omits it
    "asks[].quality": "tolerated",
    "asks[].repairs": "tolerated",
    "asks[].fields": "tolerated",  # the store and the relay never read it
    "asks[].expired": "tolerated",  # issue 1452: an older sweep omits it and nothing expires
    "ask_coverage.complete": "fail-open",  # None is not True: coverage counts as unknown
    "ask_coverage.unknown_rows": "tolerated",
    "ask_coverage.excluded_rows": "tolerated",  # an older sweep excludes nothing
    "report_path": "tolerated",
    "sources[].name": "tolerated",
    "sources[].unscanned": "tolerated",
    "scope.root": "fail-open",  # coverage_unknown: no root is unknown coverage (issue 1324 item c)
    "scope.runs": "must-fail",
}


def test_every_consumed_field_has_a_mutation_class():
    assert set(MUTATION_CLASS) == set(contract.CONSUMED_FIELDS)
    assert set(MUTATION_CLASS.values()) <= {"fail-open", "tolerated", "must-fail"}
    assert {p for p, c in MUTATION_CLASS.items() if c == "must-fail"} >= {"scope.runs"}
    assert MUTATION_CLASS["scope.root"] == "fail-open"


@pytest.mark.parametrize("how", ["delete", "rename"])
@pytest.mark.parametrize("path", contract.CONSUMED_FIELDS)
def test_a_mutated_path_gets_the_outcome_of_its_class(
    tmp_path, sweep_payload, fixed_now, path, how
):
    mutate = delete if how == "delete" else rename
    mutated = mutate(sweep_payload, path)
    # the presence check of this file reports exactly this path, for every class
    assert missing_fields(mutated) == [path]
    if MUTATION_CLASS[path] == "must-fail":
        return  # the presence check failing is the outcome; check's exit is never recorded
    code, _pending = run_check(tmp_path, mutated, fixed_now)
    assert code == 0


def test_a_missing_ask_id_is_never_recorded_or_relayed(
    tmp_path, sweep_payload, fixed_now
):
    mutated = delete(sweep_payload, "asks[].ask_id")
    assert run_check(tmp_path, mutated, fixed_now) == (0, 0)


@pytest.mark.parametrize("how", ["delete", "rename"])
def test_a_missing_scope_runs_loses_a_pending_ask_only_on_a_second_scan(
    tmp_path, sweep_payload, fixed_now, how
):
    """Why ``scope.runs`` is must-fail: the exit of the second scan is read, never recorded.

    The first scan stores the ask under the Run. A second scan without ``scope.runs`` asks for
    the rows of no Run, so the pending ask of the Run is not listed. The test asserts only what
    the contract needs: the ask is still pending for its Run after that scan, and the presence
    check reports the path.
    """
    mutate = delete if how == "delete" else rename
    assert run_check(tmp_path, sweep_payload, fixed_now) == (0, 1)
    second = mutate(sweep_payload, "scope.runs")
    assert missing_fields(second) == ["scope.runs"]
    ledger = tmp_path / "asks-state" / "asks.json"
    relay.check(
        fixed_now,
        ledger,
        tmp_path / "run-state" / "run-ledger.json",
        lambda: (copy.deepcopy(second), ""),
    )
    assert len(store.pending_relays(ledger, fixed_now, RUN)) == 1
