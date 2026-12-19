"""S5: for rows whose contract was 'outside root', show the exact text the candidate path was cut from. Read-only."""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from superclaude.cli.sweep import commands, probes
from superclaude.cli.sweep.models import SweepContext, report_folders

RUN = "run_3c5063203944"
ROOT = Path("/home/coder/workspaces/worktrees/IronClaude/Coordinator")
now = datetime.now(timezone.utc).replace(microsecond=0)
span = commands._parse_window("6h")
ctx = SweepContext(now, span, now - span, ROOT, (RUN,))
inp = probes.collect(ctx, (RUN,), ROOT, probes.Budget(shows=150, total_s=240))
out = []
by_origin = {"quoted_or_bare_regex": 0, "report_folders": 0}
for obs in inp.orca_rows:
    for field, text in (("task_spec_text", obs.task_spec_text), ("body_text", obs.body_text)):
        if not text:
            continue
        rf = {f"{f}/{probes.CONTRACT_FILE}" for f in report_folders(text, obs.worktree_path)}
        for m in probes._CONTRACT_PATH_RE.finditer(probes._QUOTED_CONTRACT_RE.sub(" ", text)):
            cand = m.group(1)
            if cand in rf:
                continue
            s = max(0, m.start() - 45)
            before = text[s:m.start()]
            if before and not before[-1].isspace() and before[-1] not in "'\"`(<":
                by_origin["quoted_or_bare_regex"] += 1
                if len(out) < 4:
                    out.append({"dispatch": obs.dispatch, "field": field, "text_around_match": text[s:m.end() + 5],
                                "regex_match": cand, "char_before_match": before[-1]})
print(json.dumps({"relative_path_misread_as_absolute_count": by_origin["quoted_or_bare_regex"], "examples": out}, default=str))
