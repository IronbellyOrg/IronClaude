"""The ask net as an engine module (issue 1210, Stage 1).

The module is coarse on purpose: ``relay.check`` is the safety path, so ``process`` calls it whole
and the sweep starts inside ``check``'s exception handler, exactly as before. ``gather`` builds the
``sweep`` callable and does not call it; ``ingest`` is the identity; ``output`` carries the 0 or 1
of ``check``. ``relay_command`` computes the sweep timeout from its own budget clock and passes it
in ``ModuleContext.params``, so this module makes no clock call and reads no engine state.

``relay.run_sweep`` and ``relay.check`` are read through ``relay`` at call time, so a test that
patches them there still lands.
"""

from __future__ import annotations

import functools
from datetime import datetime
from pathlib import Path
from typing import Any

from superclaude.cli.engine.allowlist import check
from superclaude.cli.engine.contract import (
    Allowlist,
    ModuleContext,
    ModuleOutput,
    ModuleSpec,
)

from . import relay
from .policy import (  # noqa: F401  (the policies are named here: they are this module's data)
    ASK_CONTROL,
    ASK_READ_GIT,
    ASK_READ_ORCA,
    ASK_SEND,
)


class AsksModule:
    """``asks relay --check`` behind the four-stage contract."""

    def gather(self, ctx: ModuleContext) -> dict[str, Any]:
        """Build the ``sweep`` callable of ``relay_command``; it is called later, inside ``check``."""
        params = ctx.params
        sweep = functools.partial(
            relay.run_sweep, params["run_id"], timeout_s=params["sweep_timeout_s"]
        )
        return {
            "sweep": sweep,
            "ledger_file": params["ledger_file"],
            "run_ledger_file": params["run_ledger_file"],
        }

    def ingest(self, raw: dict[str, Any], ctx: ModuleContext) -> dict[str, Any]:
        return raw

    def process(self, rows: dict[str, Any], ctx: ModuleContext) -> int:
        """``relay.check`` called whole: 0 means run the relay agent, 1 only a complete empty scan."""
        return relay.check(
            ctx.now, rows["ledger_file"], rows["run_ledger_file"], rows["sweep"]
        )

    def output(self, result: int, ctx: ModuleContext) -> ModuleOutput:
        return ModuleOutput(ok=True, payload=None, reason=None, exit_code=result)


def run_check(
    now: datetime,
    deadline: float,
    ledger_file: Path,
    run_ledger_file: Path,
    run_id: str | None,
    sweep_timeout_s: float,
) -> int:
    """Run the module for ``asks relay --check`` and return the exit code of ``relay.check``.

    The module ignores ``root`` and reads no engine state; ``state_dir`` is the folder of the ask
    ledger, which ``check`` already uses.
    """
    module = AsksModule()
    ctx = ModuleContext(
        now=now,
        deadline=deadline,
        root=Path("."),
        state_dir=Path(ledger_file).parent,
        params={
            "run_id": run_id,
            "sweep_timeout_s": sweep_timeout_s,
            "ledger_file": ledger_file,
            "run_ledger_file": run_ledger_file,
        },
    )
    rows = module.ingest(module.gather(ctx), ctx)
    return module.output(module.process(rows, ctx), ctx).exit_code


# Named by ``SPEC.module``; the tick worker never runs it in Stage 1.
MODULE = AsksModule()

SPEC = ModuleSpec(
    name="asks",
    module="superclaude.cli.asks.module:MODULE",
    trigger="orca-automation",
    cadence_s=300.0,
    timeout_s=120.0,  # today's net.PRECHECK_TIMEOUT_S
    allowlist=Allowlist(
        orca=ASK_READ_ORCA.templates,
        git=ASK_READ_GIT.templates,
        check_orca=functools.partial(check, ASK_READ_ORCA),
        check_git=functools.partial(check, ASK_READ_GIT),
    ),
)
