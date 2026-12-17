# ARCHIVED, NOT RERUNNABLE: a one-off tool of the revision package TASK-WF-revisionRequest2-20261201-080804 (issue 1081).
# It reads the draft .dev/issues/761/gap-coverage-761.draft.md, which was never committed, and its package path (PKG below)
# names the old to-do folder of a package that now sits under .dev/tasks/done/. Kept as a record only; do not run it.
"""Make the review inputs and the closed-template prompt of one review of one task (parent tool, writes only review inputs,
the saved prompt and one git ref).

Usage: uv run python -I mk_review.py <task number N> <attempt k> <review j> [<previous reviewed tree or none>] [--recheck "text"]
Writes:  <pkg>/artifacts/review-inputs/T<N>-diff-<k>-<j>.txt, T<N>-delta-<k>-<j>.diff (when a previous tree is given),
         <pkg>/artifacts/retries/T<N>/prompt-<k>-<j>.md (line 1 the start sha, then the closed template filled),
         the ref refs/superclaude/implement/<slug>/retry/T<N>/r<k>-<j>.
Prints the reviewed tree.
"""
import os
import re
import subprocess
import sys

N, k, j = sys.argv[1:4]
prev = None
recheck = ""
args = sys.argv[4:]
while args:
    a = args.pop(0)
    if a == "--recheck":
        recheck = args.pop(0)
    else:
        prev = None if a == "none" else a
ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-761"
SLUG = "TASK-WF-revisionRequest2-20261201-080804"
PKG = ".dev/tasks/to-do/" + SLUG
DRAFT = ".dev/issues/761/gap-coverage-761.draft.md"
PLAN = ROOT + "/" + PKG + "/" + SLUG + ".md"
RET = ROOT + "/" + PKG + "/artifacts/retries/T" + N
TEMPLATE_TAIL = open(ROOT + "/" + PKG + "/artifacts/retries/T4/prompt-1-2.md", encoding="utf-8").read().split("\n")[21:]


def git(*a, env=None):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True, check=True, env=env).stdout


ledger = open(ROOT + "/" + PKG + "/progress.md", encoding="utf-8").read().split("\n")
start = [m.group(1) for m in (re.match(r"^T%s: start sha=([0-9a-f]{40})$" % re.escape(N), l) for l in ledger) if m][-1]

# tree of the worktree, the Q0 temp-index sequence
idx = subprocess.run(["mktemp", "-u"], capture_output=True, text=True).stdout.strip()
env = dict(os.environ, GIT_INDEX_FILE=idx)
git("read-tree", "HEAD", env=env)
subprocess.run(["git", "-C", ROOT, "add", "-A"], env=env, capture_output=True)
tree = git("write-tree", env=env).strip()
if os.path.exists(idx):
    os.remove(idx)
git("update-ref", "refs/superclaude/implement/%s/retry/T%s/r%s-%s" % (SLUG, N, k, j), tree)

paths = [":(literal)" + DRAFT, ":(literal)%s/artifacts/change-feed.md" % PKG, ":(literal)%s/artifacts/draft-hashes.txt" % PKG]
ri = ROOT + "/" + PKG + "/artifacts/review-inputs"
os.makedirs(ri, exist_ok=True)
diff_name = "T%s-diff-%s-%s.txt" % (N, k, j)
open(ri + "/" + diff_name, "w", encoding="utf-8").write(start + "\n" + tree + "\n" + git("diff", "--no-renames", start, tree, "--", *paths))
delta_name = None
if prev:
    delta_name = "T%s-delta-%s-%s.diff" % (N, k, j)
    open(ri + "/" + delta_name, "w", encoding="utf-8").write(
        "delta from %s to %s\n" % (prev, tree) + git("diff", "--no-renames", prev, tree, "--", *paths))

# task text from the plan
plan = open(PLAN, encoding="utf-8").read().split("\n")
hs = [i for i, l in enumerate(plan) if re.match(r"^## Task %s:" % re.escape(N), l)][0]
he = next((i for i in range(hs + 1, len(plan)) if plan[i].startswith("## ")), len(plan))
heading = plan[hs]
writes = next((l for l in plan[hs:he] if l.startswith("Writes:")), "")
ai = next(i for i in range(hs, he) if plan[i].startswith("Acceptance criteria:"))
acs = [l[2:] for l in plan[ai + 1:he] if l.startswith("- ")]
ac_lines = ["T%s.AC%d: %s" % (N, n, t) for n, t in enumerate(acs, 1)]
# line range of the task: heading line to the line before the next heading (1-based)
lo, hi = hs + 1, he
while hi > lo and plan[hi - 1].strip() == "":
    hi -= 1

# earlier blocking findings of this start, byte for byte
priors = []
if os.path.isdir(RET):
    for name in sorted(os.listdir(RET)):
        if re.match(r"^(review|repair)-\d+(-\d+)?\.md$", name):
            for l in open(RET + "/" + name, encoding="utf-8").read().split("\n")[1:]:
                if re.match(r"^F\d+\.\d+ sev=blocking ", l):
                    priors.append(l)

out = []
out.append(start)
out.append("Review one task for spec compliance.")
out.append("")
out.append("Task brief: " + heading)
out.append("The full task text is in the plan file %s, lines %d to %d (the heading above to the line before the next heading); read it there. %s" % (PLAN, lo, hi, writes))
out.append("Its acceptance criteria, with their ids in source order:")
out.extend(ac_lines)
out.append("Global constraints: the plan's `## Constraints` section, in full: Read lines 18 to 32 of %s (it is the only constraint section; the plan has no out-of-scope or non-goal section)" % PLAN)
out.append("Start sha: " + start)
out.append("Diff against the start snapshot: the full diff is in the file %s/%s/artifacts/review-inputs/%s (line 1: the start sha; line 2: the reviewed tree; then `git diff` output of the start tree against the reviewed tree for the task's touched paths). Read it. The files themselves are in the worktree %s A = %s/artifacts. Rows of A/evidence-moved.md and the rows named in A/open-findings-t2.md (F9.1) are UNVERIFIED leads; do not accept a claim only because it appears there. Pin 2 is 6cc2e8291258e25d6fce531a72137ee8a7b0002e: read pin 2 text with git show and git grep -n, check every quoted fragment, line number and pull request credit (git blame at the pin) yourself. For AC checks of byte-equality run bash A/section-hashes.sh on the draft and compare with the D<n> lines of A/draft-hashes.txt (the label of this task's own line and the line before it). Also check that each pull request credit follows one pull request per clause, that each GitHub fact carries its register row, that every register row and claim-table row the diff changes has the cell count of its own table header (count pipes after removing each backslash-pipe), and that every negative or search statement the diff adds says command, scope, whole-word or substring, limit, count, total and read time (plan Constraints, defect check (b))." % (ROOT, PKG, diff_name, ROOT, PKG))
if prev:
    out.append("Delta diff from the previous reviewed tree (empty on the first review): The delta diff from the previous reviewed tree (%s) to this reviewed tree (%s) is in the file %s/%s/artifacts/review-inputs/%s; read it." % (prev, tree, ROOT, PKG, delta_name))
else:
    out.append("Delta diff from the previous reviewed tree (empty on the first review): ")
out.append("Earlier blocking findings of this start (empty on the first review): " + ("\n".join(priors) if priors else ""))
out.append("Saved-probe re-check hit locations (may be empty): " + recheck)
out.append("")
out.extend(TEMPLATE_TAIL)
open(RET + "/prompt-%s-%s.md" % (k, j), "w", encoding="utf-8").write("\n".join(out))
print(tree)
