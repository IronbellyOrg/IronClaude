"""Replay the collector's `_event` over every saved timeline, local files only.

Reads raw/issue-<N>-timeline, raw/blocker-<N>-timeline and raw/pr-<N>-timeline of the
experiment folder. Prints counts, never the text of an issue. Writes nothing.
"""

import collections
import re
import sys
from pathlib import Path

EXPERIMENT = Path(__file__).resolve().parents[5] / ".dev/eval-workspaces/exp-claim-preflight"
sys.dont_write_bytecode = True
sys.path.insert(0, str(EXPERIMENT))
import collect  # noqa: E402

raw = Path(sys.argv[1]) if len(sys.argv) > 1 else EXPERIMENT / "raw"
for family in ("issue", "blocker", "pr"):
    names = sorted(p.name for p in raw.iterdir() if re.fullmatch(family + r"-\d+-timeline", p.name))
    events, refused, unfinished = 0, collections.Counter(), collections.Counter()
    for name in names:
        read = collect.load_read(raw, name)
        if read["state"] != "complete":  # its events below cover only the saved pages
            unfinished[(read["state"], str(read["reason"]))] += 1
        for item in read["items"] or []:
            events += 1
            try:
                collect._event(item)
            except collect.ReplyFieldMissing as missing:
                refused[(str(item.get("event")), str(missing))] += 1
    print("%s: folders %d, events %d, refused %d" % (family, len(names), events, sum(refused.values())))
    print("  folders not read completely %d" % sum(unfinished.values()))
    for (state, reason), count in sorted(unfinished.items()):
        print("  %s (%s): %d" % (state, reason, count))
    for (kind, field), count in sorted(refused.items()):
        print("  refused %s, missing field %s: %d" % (kind, field, count))
