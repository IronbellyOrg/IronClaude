"""Find and read the gateway proxy's log: which model answered a started agent.

The proxy is the local program that forwards model calls. For each successful message reply to
a started agent it writes one ``AGENT`` line with the model that answered, or ``unknown`` when
the reply named none; an error reply and a token count write none. Standard library only.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

STAMP = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\S*"
AGENT_LINE = re.compile(rf"^{STAMP} AGENT asked=\S+ agent=(\S+) served=(\S+)\s*$", re.M)
_ONE_M = re.compile(r"\[1m\]$")


def proxy_slice(agent_id: str) -> str | None:
    """The proxy log's lines that name this agent, from the log and its rotated copy."""
    named = os.environ.get("GW_PROXY_LOGFILE")
    cache = os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache"
    log = Path(named) if named else Path(cache) / "ccsession" / "proxy.log"
    mark = f" agent={agent_id} "
    lines = []
    for path in (log.with_name(log.name + ".1"), log):
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            lines += [ln for ln in text.splitlines() if mark in ln]
    return "".join(ln + "\n" for ln in lines) or None


def same_model(requested: str | None, served: str | None) -> bool:
    """Exact ids, the ``[1m]`` context mark aside."""
    if not requested or not served:
        return False
    return _ONE_M.sub("", requested.strip()) == _ONE_M.sub("", served.strip())
