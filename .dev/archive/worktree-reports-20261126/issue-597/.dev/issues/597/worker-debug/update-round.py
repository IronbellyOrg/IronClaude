"""Locked, idempotent patch-round bookkeeping required by the troubleshoot protocol."""
import fcntl
import json
import os
from pathlib import Path
import re
import sys
import tempfile

store, snapshot = map(Path, sys.argv[1:3])
branch, venue = sys.argv[3:5]
venue = re.sub(r"\d", "", venue)
assert branch and venue
store.parent.mkdir(parents=True, exist_ok=True)

def atomic_json(path, data):
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".")
    try:
        with os.fdopen(fd, "w") as stream:
            json.dump(data, stream, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)

with store.with_suffix(".lock").open("a") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    data = json.loads(store.read_text()) if store.exists() else {}
    assert isinstance(data, dict)
    for values in data.values():
        assert isinstance(values, dict)
        assert all(type(n) is int and n >= 0 for n in values.values())
    # The snapshot's intent makes an interrupted retry idempotent under this lock.
    if snapshot.exists():
        intent = json.loads(snapshot.read_text())
        assert intent["branch"] == branch and intent["repro-venue-id"] == venue
        target = intent["round"]
    else:
        target = data.get(branch, {}).get(venue, 0) + 1
        atomic_json(snapshot, {"branch": branch, "repro-venue-id": venue, "round": target})
    assert type(target) is int and target >= 1
    if data.get(branch, {}).get(venue, 0) < target:
        data.setdefault(branch, {})[venue] = target
        atomic_json(store, data)
    assert json.loads(store.read_text())[branch][venue] >= target
    print(json.dumps({"branch": branch, "venue": venue, "round": target}))
