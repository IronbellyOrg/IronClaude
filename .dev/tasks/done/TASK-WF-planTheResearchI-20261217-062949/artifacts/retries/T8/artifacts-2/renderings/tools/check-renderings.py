"""Check the Task 8 acceptance criteria over the twelve renderings."""
import glob
import os
import re

R = "/home/coder/workspaces/worktrees/IronClaude/issue-961/.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings"
NEED = {
    "pr951": [
        "full repository test suite and typecheck", "current-head automated review", "model-backed rejected-merge witness",
        "how this body was created", "commit list", "edited after the merge",
    ],
    "small": ["whether an issue tracked", "how this body was created", "commit list"],
    "large": ["adds each row to the Project", "state of issue 1267", "how this body was created", "three failures", "commit list"],
}
FINISHED = {"pr951": False, "small": False, "large": True}
WORDS_LC = ["LC- row", "`works`", "`not run`", "issue #N", "`not applicable`", "evidence"]
WORDS_RH = ["read-only", "real host", "output pasted", "not applicable"]
ok = True
files = sorted(glob.glob(f"{R}/*.md"))
for f in files:
    name = os.path.basename(f)
    m = re.match(r"(pr951|small|large)-(incumbent|variant-a|variant-b|variant-c)\.md$", name)
    if not m:
        print("skip", name)
        continue
    sample, variant = m.groups()
    txt = open(f, encoding="utf-8").read()
    low = txt.lower()
    first = txt.split("\n", 1)[0]
    probs = []
    if not first.startswith("Rendering of sample") or sample not in first or variant not in first:
        probs.append("header")
    closes = len(re.findall(r"Closes", txt))
    if (closes > 0) != FINISHED[sample]:
        probs.append(f"closes={closes}")
    for need in NEED[sample]:
        if need.lower() not in low:
            probs.append("missing: " + need)
    lc = [l for l in txt.split("\n") if re.match(r"- \[[ x]\] Launch contexts:", l)]
    rh = [l for l in txt.split("\n") if re.match(r"- \[[ x]\] Any changed command that reads live Orca or ledger data", l)]
    if len(lc) != 1 or any(w not in lc[0] for w in WORDS_LC):
        probs.append("launch line")
    if len(rh) != 1 or any(w not in rh[0] for w in WORDS_RH):
        probs.append("real-host line")
    if len(re.findall(r"rebased onto `origin/", txt)) != 1:
        probs.append("base phrase")
    if sample == "pr951" and "2026-12-17T07:36:07Z" not in first:
        probs.append("body version missing")
    if re.search(r"<!--", txt.split("\n", 2)[2]):
        probs.append("left comment lines: %d" % len(re.findall(r"<!--", txt)))
    print(name, "OK" if not probs else probs)
    ok = ok and not probs
print("ALL OK" if ok else "PROBLEMS", len(files), "files")
