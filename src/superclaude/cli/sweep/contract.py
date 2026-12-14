"""The sweep's JSON as the ask relay reads it: the contract between the two modules (issue 1210).

``superclaude asks relay`` (``cli/asks/relay.py``) reads a few paths of the JSON that
``superclaude sweep run`` prints. This module is the one place that names them, so a change to
either side shows up in ``tests/sweep/test_relay_contract.py``. It imports only ``report``, which
imports only ``models``, so ``cli/asks/relay.py`` can import it at load time without a cycle.
"""

from __future__ import annotations

import hashlib
import json

# The constant stays defined in ``report``: ``tests/sweep/test_classify.py`` allows ``report.py``
# to import only ``models`` from this package, so ``report`` cannot import it back from here, and
# that test is not edited. This is the same object. Follow-up FU-5 (section 11 of the issue 1210 design) moves the definition here.
from .report import ASK_SOURCE_PREFIXES  # noqa: F401  (a re-export)

# The paths of the sweep JSON that ``cli/asks/relay.py`` reads. ``[]`` means "each entry of this
# list"; every other step is an object key.
CONSUMED_FIELDS = (
    "asks[].ask_id",
    "asks[].kind",
    "asks[].row_id",
    "asks[].question",
    "asks[].options",
    "asks[].project_key",
    "ask_coverage.complete",
    "ask_coverage.unknown_rows",
    "ask_coverage.excluded_rows",  # issue 1285: row ids left out of ask coverage
    "report_path",
    "sources[].name",
    "sources[].unscanned",
    "scope.root",
    "scope.runs",
)

# The paths of the sweep JSON that the change watcher module (``cli/coord_watch``) reads from the
# in-process payload of the sweep module (issue 1347). Same path syntax as ``CONSUMED_FIELDS``.
# ``tests/sweep/test_watch_contract.py`` pins each name against ``report.to_json``.
WATCH_CONSUMED_FIELDS = (
    "schema_version",
    "observed_at",  # the observation identity of the watcher; it changes on every scan
    "window",
    "scope.root",
    "scope.runs",
    "rows[].row_id",
    "rows[].class",
    "rows[].waiting_kind",
    "rows[].rule",
    "rows[].policy",
    "rows[].person_started",
    "rows[].notes",
    "rows[].detail.dimensions.result",
    "sources[].name",
    "sources[].unscanned",
    "ask_coverage.complete",
)

# What decides whether a tick is quiet (no new report pair): the watcher's paths without
# ``observed_at``, which differs on every tick. The stability test of Task 5 may remove a path
# that also varies between two scans of one unchanged state; the pin only says this list is a
# subset of ``WATCH_CONSUMED_FIELDS`` without ``observed_at``.
QUIET_FINGERPRINT_FIELDS = tuple(p for p in WATCH_CONSUMED_FIELDS if p != "observed_at")


def field_values(data: object, path: str) -> list:
    """Every value the path points at, in document order; ``[]`` in a step means "each entry"."""
    nodes: list = [data]
    for step in path.split("."):
        found: list = []
        for node in nodes:
            if step.endswith("[]"):
                items = node.get(step[:-2]) if isinstance(node, dict) else None
                if isinstance(items, list):
                    found.extend(items)
            elif isinstance(node, dict) and step in node:
                found.append(node[step])
        nodes = found
    return nodes


def fingerprint(data: object, paths: tuple[str, ...] = QUIET_FINGERPRINT_FIELDS) -> str:
    """The SHA-256 of the values at ``paths``: equal for two scans that differ only elsewhere."""
    values = {path: field_values(data, path) for path in paths}
    text = json.dumps(values, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
