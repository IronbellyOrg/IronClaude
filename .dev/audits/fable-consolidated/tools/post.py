"""Create the sub-issues of issue 1703 from issues/*.md and record their numbers in issues/numbers.json.

Run from the repository root:  uv run python .dev/audits/fable-consolidated/tools/post.py
Safe to run again: an area that already has a number in numbers.json is skipped. Every gh call names the repository.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
sys.path.insert(0, str(HERE))
from areadata import INFO  # noqa: E402
from areas import AREAS  # noqa: E402

REPO = "IronbellyOrg/IronClaude"
NUMF = OUT / "issues" / "numbers.json"
nums = json.loads(NUMF.read_text()) if NUMF.exists() else {}
ids = nums.setdefault("_ids", {})
titles = json.loads((OUT / "issues" / "titles.json").read_text())
new = [a for a in AREAS if not a[0].startswith("x")]


def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"gh {' '.join(args[:4])} failed: {r.stderr.strip()[:400]}")
    return r.stdout.strip()


for i, a in enumerate(new, 1):
    k = a[0]
    if k in nums:
        continue
    stem = f"{i:02d}-{a[1]}"
    url = gh("issue", "create", "--repo", REPO, "--title", titles[k], "--body-file", str(OUT / "issues" / f"{stem}.md"),
             "--label", "bug" if INFO[k]["type"] == "bug" else "enhancement")
    assert url.startswith(f"https://github.com/{REPO}/issues/"), url
    n = int(url.rsplit("/", 1)[1])
    nums[k] = n
    ids[k] = int(gh("api", f"repos/{REPO}/issues/{n}", "--jq", ".id"))
    NUMF.write_text(json.dumps(nums, indent=1) + "\n")
    cards = OUT / "issues" / f"{stem}.cards.md"
    if cards.exists():
        gh("issue", "comment", str(n), "--repo", REPO, "--body-file", str(cards))
    print(k, n)
    time.sleep(3)
