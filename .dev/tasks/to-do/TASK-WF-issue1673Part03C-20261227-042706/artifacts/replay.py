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

raw = EXPERIMENT / "raw"
for family in ("issue", "blocker", "pr"):
    names = sorted(p.name for p in raw.iterdir() if re.fullmatch(family + r"-\d+-timeline", p.name))
    events, refused = 0, collections.Counter()
    for name in names:
        read = collect.load_read(raw, name)
        for item in read["items"] or []:
            events += 1
            try:
                collect._event(item)
            except collect.ReplyFieldMissing as missing:
                refused[(str(item.get("event")), str(missing))] += 1
    print("%s: folders %d, events %d, refused %d" % (family, len(names), events, sum(refused.values())))
    for (kind, field), count in sorted(refused.items()):
        print("  refused %s, missing field %s: %d" % (kind, field, count))
