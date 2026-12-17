"""T0-cron: the same wake test, sent by the real cron daemon. Adds ONE temporary line to the user crontab, waits for
three cron-sent messages on the scratch Run, then restores the exact previous crontab and verifies it byte for byte.
The managed blocks are untouched; the temporary line sends only to the scratch Run.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

SHIM = "/home/coder/.config/orca/linux-orca-cli-shim/orca"
ALL = "status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat"
RUN = sys.argv[2]
OUT = Path(sys.argv[1])
MARK = "# TEMP-757-T0-CRON (this line is removed by the test)"
LOG = "/tmp/757-cron-test.log"


def orca(*args: str):
    p = subprocess.run([SHIM, "orchestration", *args, "--json"], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=60)
    try:
        return json.loads(p.stdout)
    except ValueError:
        return {"unparsed": p.stdout[:200]}


def crontab_text() -> str:
    return subprocess.run(["crontab", "-l"], capture_output=True, text=True).stdout


def set_crontab(text: str) -> None:
    subprocess.run(["crontab", "-"], input=text, text=True, check=True)


before = crontab_text()
(OUT / "crontab.before").write_text(before)
FROM = sys.argv[3] if len(sys.argv) > 3 else None  # v2: an explicit sender handle, as the first cron run asked for
line = (f"* * * * * {SHIM} orchestration send {('--from ' + FROM + ' ') if FROM else ''}--to run:{RUN} --type status --subject '[coord-watch] T0-cron' "
        f"--body 'cron test only' --payload '{{\"source\":\"coord-watch\",\"version\":1,\"test\":true}}' --json >> {LOG} 2>&1")
results, restored_ok = [], False
try:
    # drain anything left in the scratch inbox first
    d = orca("check", "--run", RUN)
    while d.get("result", {}).get("count"):
        d = orca("check", "--run", RUN, "--ack", d["result"]["deliveryId"])
    installed = time.time()
    set_crontab(before.rstrip("\n") + "\n" + MARK + "\n" + line + "\n")
    for i in (1, 2, 3):
        t0 = time.time()
        p = subprocess.Popen([SHIM, "orchestration", "check", "--run", RUN, "--wait", "--types", ALL, "--timeout-ms", "150000", "--json"],
                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, stdin=subprocess.DEVNULL)
        out, _ = p.communicate(timeout=200)
        r = json.loads(out).get("result", {}) if out.strip() else {}
        msgs = r.get("messages", [])
        results.append({
            "cycle": i, "woke": bool(r.get("count")) and not r.get("timedOut"), "waited_s": round(time.time() - t0, 1),
            "seconds_since_install": round(time.time() - installed, 1), "count": r.get("count"),
            "subjects": [m.get("subject") for m in msgs], "from": [m.get("from_handle") for m in msgs],
            "created_at": [m.get("created_at") for m in msgs],
        })
        if r.get("deliveryId"):
            orca("check", "--run", RUN, "--ack", r["deliveryId"])
finally:
    set_crontab(before)
    restored_ok = crontab_text() == before
    summary = {"results": results, "crontab_restored_byte_identical": restored_ok, "temp_line_still_present": MARK in crontab_text()}
    (OUT / ("t0-cron-v2-with-from.json" if FROM else "t0-cron.json")).write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary))
