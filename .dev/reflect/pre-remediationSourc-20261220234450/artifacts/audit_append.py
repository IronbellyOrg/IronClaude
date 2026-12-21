"""Append per-step audit rows to <output>/audit.log.

Each argument is "wave|step|outcome|evidence_ref|note". The timestamp is the modification time of the
evidence file when it exists, else the current UTC time (never an estimate).
"""
import datetime
import json
import os
import pathlib
import sys

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
OUT = ROOT / ".dev/reflect/pre-remediationSourc-20261220234450"
LOG = OUT / "audit.log"

if not LOG.exists():
    hdr = {
        "audit_header": True,
        "skill": "sc-reflect-protocol",
        "run_id": "reflect-pre-remediationSourc-20261220234450",
        "mode": "pre",
        "spec": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md",
        "tasklist": ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md",
        "output_root": str(OUT.relative_to(ROOT)),
        "caller": "sc-workflow-protocol Wave 4",
        "opened_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    LOG.write_text(json.dumps(hdr) + "\n")

with LOG.open("a") as f:
    for a in sys.argv[1:]:
        wave, step, outcome, ev, note = (a.split("|", 4) + [""] * 5)[:5]
        ref = None if ev in ("", "-") else ev
        if ref and (ROOT / ref).exists():
            ts = datetime.datetime.fromtimestamp((ROOT / ref).stat().st_mtime, datetime.timezone.utc)
        else:
            ts = datetime.datetime.now(datetime.timezone.utc)
        row = {"wave": int(wave) if wave.isdigit() else wave, "step": step, "timestamp": ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
               "outcome": outcome, "evidence_ref": ref}
        if note:
            row["note"] = note
        f.write(json.dumps(row) + "\n")
print(LOG.read_text().count("\n"), "rows incl. header")
