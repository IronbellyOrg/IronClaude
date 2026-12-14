"""Wave 5.x drift guard: recompute the input tree hash and compare it with the snapshot."""
import hashlib
import json
import re
import sys
from pathlib import Path

snap = Path(sys.argv[1]).read_text()
want = re.search(r"input_tree_sha256: (\w+)", snap).group(1)
paths = re.findall(r"path: (\S+)\n", snap)
fl = sorted((p, hashlib.sha256(Path(p).read_bytes()).hexdigest()) for p in paths)
got = hashlib.sha256(json.dumps(fl).encode()).hexdigest()
print("drift none" if got == want else "DRIFT", want[:12], got[:12], len(paths))
