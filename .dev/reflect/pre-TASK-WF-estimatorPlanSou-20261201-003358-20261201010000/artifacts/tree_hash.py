import hashlib, json, sys
from pathlib import Path
root = Path(sys.argv[1]); out = Path(sys.argv[2]); files = sys.argv[3:]
entries = sorted((f, hashlib.sha256((root / f).read_bytes()).hexdigest()) for f in files)
tree = hashlib.sha256(json.dumps(entries).encode()).hexdigest()
lines = [f"input_tree_sha256: {tree}", "file_list:"]
for p, h in entries:
    lines += [f"  - path: {p}", f"    sha256: {h}"]
lines.append(f"file_count: {len(entries)}")
out.write_text("\n".join(lines) + "\n")
print(tree, len(entries))
