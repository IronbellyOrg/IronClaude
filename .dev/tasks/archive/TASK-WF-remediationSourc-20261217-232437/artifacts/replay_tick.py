"""Read-only replay of one coord_watch tick over a captured sweep payload, through the production
functions observe() and pending.tick() with a temporary state folder and a recording sender."""
import json
import sys
import tempfile
from pathlib import Path

from superclaude.cli.coord_watch import observation, pending, state

payload = json.loads(Path(sys.argv[1]).read_text())
root = Path(payload["scope"]["root"])
obs = observation.observe(payload, root)
print("observe ->", type(obs).__name__, "complete =", getattr(obs, "complete", None))
sent = []


def send(subject, body, pl):
    sent.append(subject)
    return "msg_replay"


with tempfile.TemporaryDirectory() as tmp:
    res = pending.tick(Path(tmp), root, obs, send=send, now=payload["observed_at"])
    print("tick outcome =", res.outcome, "| sends =", len(sent), "| state file written =", (Path(tmp) / state.STATE_NAME).exists())
