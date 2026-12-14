"""Task 6: how each transcript above 4 MiB is read after the change. Read only.

Over the same "all" set as measure-loop.py (the project folders with IronClaude in the name under
~/.claude/projects/), for every file larger than TRANSCRIPT_TAIL it reads the file with
superclaude.cli.sweep.probes.read_transcript_tail and prints one JSON object: how many ended at
byte 0, how many stopped at a person's reply, how many hit the byte cap (the case that gets the
"scan cap" source row), and the largest file. Files over the cap are listed with their size.
"""

import json
import time
from pathlib import Path

from superclaude.cli.sweep import probes

home = Path.home() / ".claude" / "projects"
files = sorted(p for d in home.iterdir() if "IronClaude" in d.name for p in d.glob("*.jsonl"))
big = [p for p in files if p.stat().st_size > probes.TRANSCRIPT_TAIL]
out = {"files": len(files), "over_tail": len(big), "reached_byte_0": 0, "stopped_at_reply": 0, "cap_hit": 0}
cap_files = []
t0 = time.perf_counter()
for p in big:
    tail = probes.read_transcript_tail(p)
    if tail.tail_complete:
        out["reached_byte_0"] += 1
    elif tail.ask_coverage_unknown or not tail.readable:
        out["cap_hit"] += 1
        cap_files.append((p.stat().st_size, p.name))
    else:
        out["stopped_at_reply"] += 1
out["seconds"] = round(time.perf_counter() - t0, 2)
out["largest_mib"] = round(max((p.stat().st_size for p in big), default=0) / 1048576, 1)
out["cap_files_mib"] = [(round(s / 1048576, 1), n[:8]) for s, n in sorted(cap_files, reverse=True)]
print(json.dumps(out))
