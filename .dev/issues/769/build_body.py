import glob
import re

D = "draft-20261124-182000-trim-startup-token-costs"
B = "757/worker-brainstorm"


def rd(p, a=None, b=None):
    L = open(p).read().split("\n")
    return "\n".join(L[(a - 1 if a else 0):b])


def det(title, body):
    return f"\n<details>\n<summary>{title}</summary>\n\n{body.strip()}\n\n</details>\n"


head = open(f"{D}/head.md").read()
rel = """- #757 (the issue whose brainstorm produced these measurements: run the sweep outside the coordinator session and wake it only on change).
- #766 (bug: read workers show as "could not determine"; found during the same measurements, no code overlap).
- #767 (coordinator compacts its conversation too often; adjacent token-cost problem, not a duplicate).
- #575 and #580 (closed: evaluation of Bash output pruners; the RTK and Headroom comparison in the findings reaches the same conclusion on fleet data).
- No existing issue is about trimming the start-up context (searches: "startup token", "token cost", "CLAUDE.md size")."""
out = head.replace("@@RELATED@@", rel)
out += "\n## Findings and recommendations (full text)\n\nEverything below was measured or produced on 2026-11-24 from `.dev/issues/757/worker-brainstorm/` in the Coordinator checkout (scripts rerunnable; only sizes and counts were read, never message text). Each part was brainstormed by one agent (proposal, cross-examination by the other four, final position). The five agents agreed on nine joint points (S1 to S9: one table-driven frontmatter test; one combined frontmatter change in a fixed order; corrected reach of our agent files; cap pilot scope; `evidence-validator` as Tier 2; hook fallback to full copy; settings keys kept in separate commits; install trim; figures not additive).\n"
out += det("1. How the bill was measured (fleet of 12,753 sessions)", rd(f"{B}/token-research/VERDICT-2-all-sessions.md", 3, 34))
bd = f"{B}/startup-trim/00-breakdown.md"
out += det("2. Start-up context: method, summary and ranked table of every part", rd(bd, 3, 21) + "\n\n" + rd(bd, 73, 98) + "\n\nRanks 21 to 35 (each 0.5 percent of the bill or less: other repositories' instruction files, Ponytail text, our agents listing, scheduling and DesignSync tools, harness prompt, Dropbox and Notion auth tools, memory index, other plugins' skills, Workflow, MCP server instructions, our session hooks) and the reconciliation are in `.dev/issues/757/worker-brainstorm/startup-trim/00-breakdown.md` in the Coordinator checkout (lines 99 to 150).")
titles = {
    1: "Rank 1, Artifact tools: final position and paste-ready section",
    2: "Rank 2, project CLAUDE.md: final position and paste-ready section",
    3: "Rank 3, skills listing: final position, pilot procedure and paste-ready section",
    4: "Rank 4, user CLAUDE.md and the doubled Bash policy: final position",
    5: "Rank 5, custom agent bodies: final position, A/B design and pilot",
}
for n, t in titles.items():
    p = glob.glob(f"{B}/startup-trim/{n}-*/FINAL.md")[0]
    out += det(f"{n + 2}. {t}", re.sub(r"^# .*\n", "", rd(p)))
out += det("8. Union of the whole plan without double counting", re.sub(r"^# .*\n", "", rd(f"{B}/startup-trim/2-project-claude-md/UNION-SAVINGS.md")))
out += open(f"{D}/tail.md").read()
open(f"{D}/issue-body.md", "w").write(out)
print(len(out.encode()), len(out))
