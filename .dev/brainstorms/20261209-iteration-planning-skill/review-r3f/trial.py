"""Read-only trials for revision 3f: can `superclaude review merge` take the planning skill's review files?
Everything is written under /tmp/r3f-trials/run1; the repository is only read.
"""
import json
import subprocess
from pathlib import Path

I4 = Path("/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/iterations/iteration-4")
REPO = "/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill"
OUT = Path("/tmp/r3f-trials/run1")
OUT.mkdir(parents=True, exist_ok=True)

work_map = (I4 / "WORK-MAP.md").read_text()
stories = json.loads((I4 / "stories.json").read_text())
rows = stories if isinstance(stories, list) else stories.get("stories", stories)
tsv = ["story\towner\tfeature\tsize\tstarts"]
for s in rows[:40]:
    tsv.append("\t".join(str(s.get(k, "")) for k in ("key", "owner", "feature", "size", "starts")))
# the candidate is a joined file, as the design would build it for the target "plan": PLAN-like text, then the TSV
cand = "# Candidate for target plan (joined by the driver)\n\n## WORK-MAP.md\n\n" + work_map + "\n\n## apply-plan.tsv (first 40 stories)\n\n" + "\n".join(tsv) + "\n"
(OUT / "candidate-plan.md").write_text(cand)

lines = cand.splitlines()
def pick(prefix, n=80):
    for ln in lines:
        if ln.startswith(prefix) and len(ln) >= 40:
            return ln[:n]
    raise SystemExit(f"no line starts with {prefix!r}")

a1 = pick("1. Find your epic")           # a WORK-MAP.md line
a2 = pick("3. Read **Overlaps**")         # the other side of a contradiction
a3 = tsv[3][:100]                         # a TSV row (tab characters inside)
a4 = pick("Priority is the proposed level")
findings = [
    {"id": "F1", "severity": "CRITICAL", "blocking": True, "category": "contradiction", "anchor": a1, "anchor2": a2, "refs": ["HND-3"], "claim": "trial: two rules say different things"},
    {"id": "F2", "severity": "MAJOR", "blocking": False, "category": "other", "anchor": a3, "refs": ["MAP-7"], "claim": "trial: a TSV row anchors"},
    {"id": "F3", "severity": "CRITICAL", "blocking": True, "category": "missing-requirement", "anchor": a4, "refs": ["REQ 8.2"], "claim": "trial: a row that is missing, anchored on the sentence that promises it"},
    {"id": "F4", "severity": "CRITICAL", "blocking": True, "category": "safety", "anchor": pick("**Authority and connected decisions:**", 120), "refs": ["HND-9"], "claim": "trial: a safety finding"},
]
block = "## Findings block\n\n```findings-v1\n" + "\n".join(json.dumps(f) for f in findings) + "\n```\n"
reports = {
    "A-plain": "review: 1 of 3\n\n" + block + "\nverdict: FAIL\n",
    "B-stub-incomplete": "Status: incomplete\n\n# QA review of target plan\n\nreview: 1 of 3\n\n" + block + "\nverdict: FAIL\n",
    "C-stub-incomplete-no-review-line": "Status: incomplete\n\n# QA review of target plan\n\n" + block,
    "D-stub-complete": "Status: complete\n\n# QA review of target plan\n\nreview: 1 of 3\n\n" + block + "\nverdict: FAIL\n",
}
log = []
for name, body in reports.items():
    rp = OUT / f"report-{name}.md"
    rp.write_text(body)
    ledger = OUT / f"ledger-{name}.json"
    out = OUT / f"merged-{name}.md"
    cmd = ["uv", "run", "superclaude", "review", "merge", "--ledger", str(ledger), "--doc", str(OUT / "candidate-plan.md"), "--round", "1", "--report", f"qa-1={rp}", "--out", str(out)]
    p = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
    log.append(f"### {name}\nexit {p.returncode}\nstdout: {p.stdout.strip()[:1200]}\nstderr: {p.stderr.strip()[:800]}\n")
(OUT / "results.txt").write_text("\n".join(log))
print("\n".join(log))
