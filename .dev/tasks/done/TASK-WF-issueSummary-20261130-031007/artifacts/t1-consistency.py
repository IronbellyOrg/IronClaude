"""Read-only, reproducible replacement check against HEAD and captured observations."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
baseline = "d42e1b24198ed74cadaa6ac132fb687a96e62fd0"
observation_path = Path(__file__).with_name("gateway-observations.json")
if not observation_path.is_file():
    observation_path = root / ".dev/issues/926/gateway-observations.json"
observations = json.loads(observation_path.read_text())
old_ids = observations["catalog"]["replaced_ids"]
new_ids = observations["catalog"]["verified_ids"]
assert old_ids == ["glm-5.3", "Qwen3.8-max"]
assert new_ids == ["glm-5.4", "qwen4-max"]
paths = {
    "src/superclaude/skills/ccsession-tag/ccsession-models.json": ("2026-11-11.1", "2026-11-30.1"),
    "src/superclaude/cli/review/data/review-tiers.default.json": ("1.2.0", "1.3.0"),
}
for path, versions in paths.items():
    before = subprocess.check_output(["git", "show", f"{baseline}:{path}"], cwd=root, text=True)
    expected = before
    for old, new in zip(old_ids, new_ids):
        expected = expected.replace(old, new)
    expected = expected.replace("GLM 5.3", "GLM 5.4").replace("Qwen 3.8 Max", "Qwen 4 Max")
    expected = expected.replace(f'"version": "{versions[0]}"', f'"version": "{versions[1]}"')
    assert (root / path).read_text() == expected, path
unchanged = [
    "tests/review/fixtures/review-tiers.frozen-1.0.0.json",
    "tests/review/fixtures/panel-golden-default-live7.json",
    "src/superclaude/skills/ccsession-tag/models.py",
    "src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py",
]
hashes = {}
for path in unchanged:
    actual = (root / path).read_bytes()
    assert actual == subprocess.check_output(["git", "show", f"{baseline}:{path}"], cwd=root), path
    hashes[path] = hashlib.sha256(actual).hexdigest()
print(json.dumps({
    "status": "pass", "issues": [915, 922, 926],
    "exact_old_ids": old_ids, "exact_new_ids": new_ids,
    "data_only_exact_replacement_and_version_bumps": True,
    "unrelated_order_windows_slots_notes_unchanged": True,
    "frozen_and_runtime_sha256": hashes,
    "observation_sha256": hashlib.sha256(observation_path.read_bytes()).hexdigest(),
}, indent=2))
