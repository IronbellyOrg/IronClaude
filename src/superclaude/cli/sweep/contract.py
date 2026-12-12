"""The sweep's JSON as the ask relay reads it: the contract between the two modules (issue 1210).

``superclaude asks relay`` (``cli/asks/relay.py``) reads a few paths of the JSON that
``superclaude sweep run`` prints. This module is the one place that names them, so a change to
either side shows up in ``tests/sweep/test_relay_contract.py``. It imports only ``report``, which
imports only ``models``, so ``cli/asks/relay.py`` can import it at load time without a cycle.
"""

from __future__ import annotations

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
