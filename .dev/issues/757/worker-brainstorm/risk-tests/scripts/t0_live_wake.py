"""T0: does a headless send wake a waiting coordinator? Uses a scratch Run only; never the coordinator's Run.

Per trial (3 trials):
  1 drain the scratch Run inbox
  2 T0b  wait with the OWNER's types (no status) for 30 s; a headless send happens at +3 s; the wait must NOT return early
  3 T0c  the message must still be unread: a plain check replays the same deliveryId twice
  4 T0a' a wait WITH status in its types, started while that message is unacked, must return at once
  5 ack, then the inbox is empty
  6 T0a  a fresh wait WITH status, a headless send at +3 s; the wait must return within 10 s of the send
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

SHIM = "/home/coder/.config/orca/linux-orca-cli-shim/orca"
ALL = "status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat"
OWNER = "worker_done,escalation,question"
CRON_ENV = {
    "HOME": "/home/coder", "LOGNAME": "coder", "SHELL": "/bin/sh",
    "PATH": "/home/coder/.local/bin:/usr/local/bin:/usr/bin:/bin",
}


def orca(*args: str, headless: bool = False, timeout: int = 60):
    cmd = [SHIM, "orchestration", *args, "--json"]
    kw = dict(capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
    if headless:
        kw.update(env=CRON_ENV, start_new_session=True)
    p = subprocess.run(cmd, **kw)
    try:
        data = json.loads(p.stdout)
    except ValueError:
        data = {"unparsed": p.stdout[:300], "stderr": p.stderr[-300:]}
    return p.returncode, data


def waiter(run: str, types: str, timeout_ms: int):
    cmd = [SHIM, "orchestration", "check", "--run", run, "--wait", "--types", types,
           "--timeout-ms", str(timeout_ms), "--json"]
    return subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
                            stdin=subprocess.DEVNULL, start_new_session=True)


def result_of(data):
    r = data.get("result", {}) if isinstance(data, dict) else {}
    return {"count": r.get("count"), "deliveryId": r.get("deliveryId"), "timedOut": r.get("timedOut"),
            "subjects": [m.get("subject") for m in r.get("messages", [])]}


def drain(run: str) -> int:
    n, rc, d = 0, 0, None
    rc, d = orca("check", "--run", run)
    while result_of(d)["count"]:
        n += result_of(d)["count"]
        rc, d = orca("check", "--run", run, "--ack", result_of(d)["deliveryId"])
    return n


def send(run: str, subject: str):
    """Send from a detached process: new session, forked away from this shell (reparented), empty cron-like env, no stdin."""
    import os, shlex
    tag = f"/tmp/757-send-{os.getpid()}-{int(time.time() * 1000)}"
    args = [SHIM, "orchestration", "send", "--to", f"run:{run}", "--type", "status", "--subject", subject,
            "--body", "test only", "--payload", json.dumps({"source": "coord-watch", "version": 1, "test": True}), "--json"]
    envs = " ".join(f"{k}={shlex.quote(v)}" for k, v in CRON_ENV.items())
    inner = f"env -i {envs} {' '.join(shlex.quote(a) for a in args)} < /dev/null > {tag}.out 2>&1; echo $? > {tag}.rc"
    t = time.time()
    subprocess.run(["setsid", "-f", "sh", "-c", inner], check=True)
    while not os.path.exists(f"{tag}.rc") and time.time() - t < 30:
        time.sleep(0.2)
    secs = round(time.time() - t, 2)
    try:
        rc = int(open(f"{tag}.rc").read().strip())
        d = json.loads(open(f"{tag}.out").read())
    except (OSError, ValueError):
        rc, d = -1, {"unparsed": True}
    for ext in (".out", ".rc"):
        try:
            os.unlink(tag + ext)
        except OSError:
            pass
    return t, secs, rc, d.get("ok") if isinstance(d, dict) else None, d


def trial(run: str, n: int) -> dict:
    out = {"trial": n, "drained_at_start": drain(run)}
    # T0b: owner's types, a status arrives
    w = waiter(run, OWNER, 30000)
    start = time.time()
    time.sleep(3)
    t_send, send_s, rc, ok, d = send(run, f"[coord-watch] T0b trial {n}")
    stdout, _ = w.communicate(timeout=60)
    ended = time.time() - start
    r = result_of(json.loads(stdout)) if stdout.strip() else {}
    out["T0b"] = {"send_exit": rc, "send_ok": ok, "send_seconds": send_s, "wait_returned_after_s": round(ended, 1),
                  "wait": r, "woke_early": ended < 25 and not r.get("timedOut")}
    # T0c: still unread, replayed with the same id
    rc1, c1 = orca("check", "--run", run)
    rc2, c2 = orca("check", "--run", run)
    r1, r2 = result_of(c1), result_of(c2)
    out["T0c"] = {"first": r1, "second": r2, "same_delivery": bool(r1["deliveryId"]) and r1["deliveryId"] == r2["deliveryId"]}
    # T0a': wait WITH status while a delivery is pending
    t0 = time.time()
    w = waiter(run, ALL, 20000)
    stdout, _ = w.communicate(timeout=40)
    out["T0a_pending"] = {"returned_after_s": round(time.time() - t0, 1),
                          "wait": result_of(json.loads(stdout)) if stdout.strip() else {}}
    out["drained_after"] = drain(run)
    # T0a: fresh wait WITH status, headless send at +3 s
    w = waiter(run, ALL, 60000)
    time.sleep(3)
    t_send, send_s, rc, ok, d = send(run, f"[coord-watch] T0a trial {n}")
    stdout, _ = w.communicate(timeout=90)
    lat = time.time() - t_send
    r = result_of(json.loads(stdout)) if stdout.strip() else {}
    out["T0a"] = {"send_exit": rc, "send_ok": ok, "send_seconds": send_s, "latency_s": round(lat, 1), "wait": r,
                  "woke": bool(r.get("count")) and not r.get("timedOut")}
    out["drained_end"] = drain(run)
    return out


if __name__ == "__main__":
    outdir = Path(sys.argv[1])
    run = sys.argv[2]
    for n in (1, 2, 3):
        res = trial(run, n)
        (outdir / f"t0-trial-{n}.json").write_text(json.dumps(res, indent=1, default=str))
        print(json.dumps(res, default=str))
