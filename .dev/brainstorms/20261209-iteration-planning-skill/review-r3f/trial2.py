"""Second read-only trial set for 3f: negative cases, defer by category, revise and a clean second round."""
import json
import subprocess
from pathlib import Path

REPO = "/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill"
OUT = Path("/tmp/r3f-trials/run1")
cand = (OUT / "candidate-plan.md").read_text()
log = []


def sh(*args):
    p = subprocess.run(["uv", "run", "superclaude", "review", *args], cwd=REPO, capture_output=True, text=True)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def merge(name, body, rnd=1, ledger=None, doc=None):
    rp = OUT / f"report2-{name}.md"
    rp.write_text(body)
    led = ledger or OUT / f"ledger2-{name}.json"
    rc, so, se = sh("merge", "--ledger", str(led), "--doc", str(doc or OUT / "candidate-plan.md"), "--round", str(rnd), "--report", f"qa-1={rp}", "--out", str(OUT / f"merged2-{name}.md"))
    short = so
    try:
        j = json.loads(so)
        short = json.dumps({k: j.get(k) for k in ("verdict", "decision", "new", "brief_ids", "cleared", "regressed", "warnings", "block_ok")})
    except Exception:
        pass
    log.append(f"### {name}\nexit {rc}\nstdout: {short[:900]}\nstderr: {se[:900]}\n")
    return led


good_anchor = next(l for l in cand.splitlines() if l.startswith("1. Find your epic"))[:80]
blk = lambda *fs: "## Findings block\n\n```findings-v1\n" + "\n".join(json.dumps(f) for f in fs) + "\n```\n"
# E: an anchor that is not in the candidate
merge("E-anchor-not-in-candidate", "review: 1 of 3\n\n" + blk({"id": "F1", "severity": "CRITICAL", "blocking": True, "category": "contradiction", "anchor": "this sentence is not in the candidate file at all", "refs": ["X"], "claim": "t"}))
# F: no findings block at all
merge("F-no-block", "review: 1 of 3\n\nStatus: incomplete\n\nThe reviewer wrote nothing here.\n")
# F2: stub left empty (the fill marker still there)
merge("F2-empty-stub-marker", "Status: incomplete\n\n## Findings block\n\n{{RF_PLACEHOLDER:findings}}\n")
# G: a clean empty block
merge("G-empty-block-pass", "review: 1 of 3\n\n## Findings block\n\n```findings-v1\n```\n\nverdict: PASS\n")
# H: category for a missing row whose requirement text is quoted (missing-requirement) - done in trial 1 (F3)
# I: defer by category on the ledger of trial 1 (A-plain): L1 contradiction, L2 other, L3 missing-requirement, L4 safety
led = OUT / "ledger-A-plain.json"
for lid in ("L4", "L3", "L2"):
    rc, so, se = sh("ledger", "defer", "--ledger", str(led), "--lid", lid, "--reason", "trial: accept at the cap")
    log.append(f"### defer {lid}\nexit {rc}\nstdout: {so[:400]}\nstderr: {se[:400]}\n")
rc, so, se = sh("ledger", "verdict", "--ledger", str(led))
log.append(f"### verdict after defers\nexit {rc}\nstdout: {so[:500]}\nstderr: {se[:300]}\n")
# J: revise: the reviser fixes L1 (edit the candidate line), fixmap names L1 applied; then a clean round 2
led2 = OUT / "ledger-J.json"
merge("J1-round1", "review: 1 of 3\n\n" + blk({"id": "F1", "severity": "CRITICAL", "blocking": True, "category": "contradiction", "anchor": good_anchor, "refs": ["HND-3"], "claim": "t"}), ledger=led2)
new = OUT / "candidate-plan-fixed.md"
new.write_text(cand.replace(good_anchor, good_anchor.replace("Find your epic", "Find your owner file")))
fm = OUT / "fixmap-J.md"
fm.write_text("## Fix map\n\n```fixmap-v1\n" + json.dumps({"id": "L1", "action": "applied", "reason": "trial: reworded"}) + "\n```\n")
rc, so, se = sh("ledger", "revise", "--ledger", str(led2), "--old", str(OUT / "candidate-plan.md"), "--new", str(new), "--fixmap", str(fm))
log.append(f"### revise J\nexit {rc}\nstdout: {so[:600]}\nstderr: {se[:400]}\n")
merge("J2-round2-clean", "review: 2 of 3\n\n## Findings block\n\n```findings-v1\n" + json.dumps({"prior": "L1", "status": "resolved"}) + "\n```\n\nverdict: PASS\n", rnd=2, ledger=led2, doc=new)
rc, so, se = sh("ledger", "verdict", "--ledger", str(led2))
log.append(f"### verdict J\nexit {rc}\nstdout: {so[:500]}\nstderr: {se[:300]}\n")
(OUT / "results2.txt").write_text("\n".join(log))
print("\n".join(log))
