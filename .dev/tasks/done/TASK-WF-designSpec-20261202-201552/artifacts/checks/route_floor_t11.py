"""Task 11 acceptance check: steps 2a and 4a, the guarantee, the Wave 6 paragraph, `refused`.

Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t11.py
"""

import re
import subprocess
from pathlib import Path

CLAIM = Path("src/superclaude/skills/sc-issue-protocol/refs/claim.md")
text = CLAIM.read_text(encoding="utf-8")
lines = text.split("\n")


def index(prefix: str, start: int = 0) -> int:
    for i in range(start, len(lines)):
        if lines[i].startswith(prefix):
            return i
    raise AssertionError(f"no line starts with {prefix!r}")


# added lines only
diff = subprocess.run(
    ["git", "diff", "-U0", "--", str(CLAIM)], capture_output=True, text=True, check=True
).stdout
removed = [ln for ln in diff.split("\n") if re.match(r"^-[^-]", ln)]
assert removed == [], removed
assert diff, "claim.md has no diff"
print("added lines only OK")

# 2a sits between Wave 5 steps 2 and 3, with the verb and the STOP code
wave5 = index("## Wave 5")
s2 = index("2. Write `<D>/next-steps.md`", wave5)
s2a = index("2a. ", wave5)
s3 = index("3. Launch level rule:", wave5)
assert s2 < s2a < s3
block = "\n".join(lines[s2a:s3])
for needle in ("route-floor check", "E-ROUTE-FLOOR", "--stage", "Route floor: held",
               "Route floor: applied, /sc:recommend started at <command>",
               "Default row not used", "before Wave 6"):
    assert needle in block, needle
# the guarantee paragraph follows 2a and names what is not covered
for needle in ("`--pipeline none`", "a typed `--stage`", "an agent started outside `launch`",
               "a misjudged type or complexity", "does not follow `next-steps.md` in order",
               "malformed or shell step", "bug and simple claims included"):
    assert needle in block, needle
assert "stops implementation" not in block
print("step 2a and the guarantee OK")

# 4a sits between steps 4 and 5
s4 = index("4. Set the plan boundary.", wave5)
s4a = index("4a. ", wave5)
s5 = index("5. Render the launch prompt", wave5)
assert s4 < s4a < s5
assert "route-floor check --json" in lines[s4a] and "next_steps_sha256" in lines[s4a]
assert "E-ROUTE-FLOOR" in lines[s4a]
print("step 4a OK")

# the Wave 6 paragraph is between steps 2 and 3 of Wave 6
wave6 = index("## Wave 6")
w2 = index("2. Claim comment:", wave6)
w3 = index("3. A post or edit that fails", wave6)
para = "\n".join(lines[w2 + 1 : w3])
assert "--pipeline none" in para and "16 hex" in para and "step 4a" in para
assert "only this model-run check ran" in para
print("Wave 6 paragraph OK")

# the refused bullet follows the blocked bullet
b = index("   - `blocked`:")
r = index("   - `refused`:")
assert r == b + 1
assert "handoff not written: route floor refused (<code>)" in lines[r]
assert "no agent may start" in lines[r].lower() or "No agent may start" in lines[r]
print("refused bullet OK")
print("ALL TASK 11 CHECKS PASSED")
