"""Step 3B.0: materialize per-reviewer brief packages with verbatim hunks. uv run python -I build_briefs.py"""
import json, re

ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse"
OUT = ROOT + "/.dev/reflect/pre-runuseSource-20261201220307"
PKG = ".dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551"
SPEC = PKG + "/source.md"
PLAN = PKG + "/TASK-WF-runuseSource-20261201-215551.md"
CONTRACT = "src/superclaude/core/WORKER-CONTRACT.md"
TESTS = "tests/skills/test_worker_contract.py"
STATE = ("codegraph run state: index_state=fresh checked_at=2026-12-01T21:56:08Z "
         f"worktree_root={ROOT} projectPath={ROOT}")


def lines(rel):
    return open(f"{ROOT}/{rel}").read().split("\n")


def hunk(rel, a, b, lang="markdown"):
    body = "\n".join(lines(rel)[a - 1:b])
    return f"### {rel}:{a}-{b}\n\n````{lang}\n{body}\n````\n"


plan_lines = lines(PLAN)
heads = [i + 1 for i, l in enumerate(plan_lines) if l.startswith("## ")]
heads.append(len(plan_lines) + 1)
task_range = {}
for i, h in enumerate(heads[:-1]):
    m = re.match(r"## Task (\d+):", plan_lines[h - 1])
    if m:
        task_range[int(m.group(1))] = (h, heads[i + 1] - 1)

card = open(OUT + "/t1-card.md").read()


def sec(title):
    m = re.search(rf"(?ms)^## {re.escape(title)}\n(.*?)(?=^## |\Z)", card)
    return m.group(0).strip()


m = json.load(open(OUT + "/artifacts/coverage-matrix.json"))["matrix"]


def cov(ids):
    rows = [r for r in m if ids is None or r["id"] in ids]
    t = "| Requirement | Card ID | Status | Grounding |\n|---|---|---|---|\n"
    for r in rows:
        st = "covered" if r["match_method"] == "containment" else "unmapped-by-matcher"
        t += f"| {r['id']}: {r['quote'][:70].replace('|', '/')} | T1-card | {st} (task {r['best_task']}, ratio {r['ratio']}) | {r['cite']} |\n"
    return t


analyzer_ids = {f"INF-{n:03d}" for n in list(range(4, 18)) + [30, 31]}

briefs = {
 1: dict(
   excerpt=sec("Root-cause and deviation findings (analyzer slice)"),
   hunks=[hunk(SPEC, 22, 33), hunk(SPEC, 35, 44), hunk(PLAN, *task_range[1]), hunk(PLAN, *task_range[3]),
          hunk(CONTRACT, 87, 99), hunk(TESTS, 602, 620, "python")],
   cov=cov(analyzer_ids)),
 2: dict(
   excerpt=sec("Coverage and acceptance findings (qa slice)"),
   hunks=[hunk(SPEC, 1, len(lines(SPEC)) - 1)] +
         [hunk(PLAN, *task_range[k]) for k in (2, 4, 5, 6)] + [hunk(PLAN, 1, 24)],
   cov=cov(None)),
}
for n, b in briefs.items():
    txt = ("## T1 card excerpt\n\n" + b["excerpt"] + "\n\n## Grounding hunks\n\n" + STATE + "\n\n" +
           "\n".join(b["hunks"]) + "\n## Coverage slice\n\n" + b["cov"])
    open(f"{OUT}/reviewer-briefs/reviewer-{n}.md", "w").write(txt)
    print(n, len(txt.split("\n")), "lines")
print(task_range)
