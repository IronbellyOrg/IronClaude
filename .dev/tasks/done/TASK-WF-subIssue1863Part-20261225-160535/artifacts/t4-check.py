"""Read-only assertions on the generated cases.json (Task 4, on-repository check).

Usage: t4-check.py <experiment folder> <repository folder>
"""
import collections
import json
import pathlib
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import notes  # noqa: E402

repo = sys.argv[2]
raw = (pathlib.Path(sys.argv[1]) / "cases.json").read_bytes()
data = json.loads(raw)
paths = notes.list_notes(repo, notes.POOL_COMMIT)
check = data["line_check"]
assert data["pool_commit"] == notes.POOL_COMMIT
assert check["files"] == len(paths) == 784, (check["files"], len(paths))
assert check["mismatches"] == 0
print(f"line_check files={check['files']} list_notes paths={len(paths)} expected=784 mismatches={check['mismatches']}: ok")

roles = collections.Counter(entry["role"] for entry in data["packages"])
assert roles == {"stage1": 15, "stage2": 15, "pilot": 3}, roles
assert len({entry["package"] for entry in data["packages"]}) == 33
print(f"roles stage1={roles['stage1']} stage2={roles['stage2']} pilot={roles['pilot']} (30 with a stage role, 3 pilot): ok")

counts = collections.Counter()
for path in paths:
    package, task = notes.package_and_task(path)
    counts[package] += len(notes.parse_notes(notes.read_notes(repo, notes.POOL_COMMIT, path), package, task, path)[0])
kept = not_assessed = 0
for entry in data["packages"]:
    assert len(entry["kept"]) + len(entry["not_assessed"]) == counts[entry["package"]], entry["package"]
    assert len(entry["kept"]) <= 20 and entry["age_days"] >= 7
    assert not set(entry["kept"]) & set(entry["not_assessed"])
    kept += len(entry["kept"])
    not_assessed += len(entry["not_assessed"])
print(f"kept plus not_assessed equals the number of findings for each of the 33 packages (kept={kept} not_assessed={not_assessed}): ok")
assert sum(data["age_groups"].values()) == kept
print(f"age_groups {data['age_groups']} sum={kept}: ok")

lines = raw.count(b"\n")
assert lines < 1000 and len(raw) < 200000, (lines, len(raw))
print(f"cases.json lines={lines} bytes={len(raw)} (limits 1000 lines, 200000 bytes): ok")
with_finding = sum(1 for count in counts.values() if count)
print(
    f"pool_size={data['pool_size']} removed_by_floor={len(data['removed_by_floor'])} "
    f"no_landing_commit={len(data['no_landing_commit'])} packages_with_a_finding={with_finding} "
    f"packages_with_notes={len(counts)}"
)
assert data["pool_size"] + len(data["removed_by_floor"]) + len(data["no_landing_commit"]) == with_finding
print("pool plus removed plus no-landing equals the packages with a finding (a package with no finding is in no list): ok")
