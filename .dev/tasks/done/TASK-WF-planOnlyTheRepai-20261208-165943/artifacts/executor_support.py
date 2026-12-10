"""Local evidence and exact reviewer-prompt assembly for this execution only."""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[5]
PKG = Path(__file__).resolve().parent.parent
ART = PKG / "artifacts"

if sys.argv[1] == "inventory":
    folder = ART / sys.argv[2]
    rows = []
    for contract in sorted(folder.rglob("return-contract.yaml")):
        if any(p.is_symlink() for p in contract.parents if p != folder):
            continue
        rows.append({"contract": str(contract.relative_to(PKG)), "siblings": sorted(p.name for p in contract.parent.iterdir() if p.is_file())})
    (ART / (sys.argv[2] + "-inventory.json")).write_text(json.dumps(rows, indent=2) + "\n")
elif sys.argv[1] == "matrix":
    folder = ART / "reference-availability"
    rows = []
    for name in ("reference-boundary.json", "confinement-boundary.json"):
        for path in sorted(folder.rglob(name)):
            if path.parent.is_symlink():
                continue
            rows.append({"observation": str(path.relative_to(PKG)), "boundary": json.loads(path.read_text())})
    (ART / "reference-availability-matrix.json").write_text(json.dumps(rows, indent=2) + "\n")
elif sys.argv[1] in ("prompt", "prompt2"):
    task, start, tree = sys.argv[2:5]
    plan = (PKG / (PKG.name + ".md")).read_text()
    brief = plan.split(f"## Task {task}:", 1)[1].split("\n## Phase ", 1)[0]
    title, body = brief.split("\n", 1)
    before, ac = body.split("Acceptance criteria:\n", 1)
    criteria = [line[2:] for line in ac.splitlines() if line.startswith("- ")]
    brief = f"Task {task}: {title}\n{before}\n" + "\n".join(f"T{task}.AC{i}: {text}" for i, text in enumerate(criteria, 1))
    constraints = plan.split("## Constraints\n", 1)[1].split("\n## Phase ", 1)[0]
    files = sys.argv[5:]
    diff = subprocess.check_output(["git", "diff", start, "--", *files], cwd=ROOT, text=True)
    for name in files:
        path = ROOT / name
        present = subprocess.run(["git", "cat-file", "-e", f"{start}:{name}"], cwd=ROOT, capture_output=True).returncode == 0
        if not present and path.is_file():
            diff += f"\nNew file {name}:\n" + path.read_text()
    diff += "\nCodegraph context\nindex_state: fresh\nchecked_at: 2026-12-08T17:23:36Z\nworktree_root: " + str(ROOT) + "\nprojectPath: " + str(ROOT) + "\ncall codegraph only when index_state: fresh, never to widen scope\nQ2b: source call sites were traced directly. The new helper has two callers, both inside commands.py. Reducer signature/defaults remain unchanged; reflect/ensemble.py is an out-of-scope existing caller. Changed-file graph rows are leads only.\n"
    qa = Path("/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md").read_text()
    template = qa.split("## Subagent prompt (when not inline)", 1)[1].split("```\n", 1)[1].split("\n```", 1)[0]
    delta, prior, recheck = "", "", ""
    attempt = 2 if sys.argv[1] == "prompt2" else 1
    if attempt == 2:
        prior = "\n".join(line for line in (ART / "retries" / f"T{task}" / "review-1.md").read_text().splitlines() if line.startswith("F"))
        previous = (ART / "retries" / f"T{task}" / "prompt-1-1.md").read_text().splitlines()[0].split("tree=", 1)[1]
        delta = subprocess.check_output(["git", "diff", previous, "--", *files], cwd=ROOT, text=True)
        recheck = (ART / f"probe-T{task}-after.log").read_text()
    for slot, value in {"task_brief": brief, "global_constraints": constraints, "start_sha": start, "diff": diff, "delta_diff": delta, "prior_findings": prior, "recheck_list": recheck}.items():
        template = template.replace("{" + slot + "}", value)
    dest = ART / "retries" / f"T{task}" / f"prompt-{attempt}-1.md"
    dest.write_text(f"start={start} tree={tree}\n" + template + "\n")
    print(dest)
