"""Read-only pre-check: every repo path named in backticks in the plan exists (or is a new file the plan creates)."""
import re
import sys
from pathlib import Path

plan = Path(sys.argv[1]).read_text()
root = Path(".")
paths = sorted(set(re.findall(r"`((?:src|tests|docs|plugins)/[A-Za-z0-9_./-]+\.(?:py|md|yaml|yml))`", plan)))
paths += sorted(set(re.findall(r"`(\.dev/(?:brainstorms|reflect)/[A-Za-z0-9_./-]+\.md)`", plan)))
missing = [p for p in paths if not (root / p).exists()]
print("named paths:", len(paths), "missing:", missing)
for sym, f in (("_read_regenerations", "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"),
               ("_cmd_route", "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"),
               ("LINEAGE_KEYS", "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"),
               ("_body_sha256", "tests/agents/test_agent_frontmatter_policy.py"),
               ("_OWNER_YES", "tests/agents/test_agent_frontmatter_policy.py")):
    print(sym, (root / f).read_text().count(sym))
