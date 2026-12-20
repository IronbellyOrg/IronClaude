"""Builds the two reviewer briefs with verbatim hunks (SKILL step 3B.0); run: uv run python -I make_briefs.py"""
import json
import re

ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-1452"
PKG_REL = ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752"
OUT = ROOT + "/" + PKG_REL + "/artifacts/reflect-pre"
CARD = open(OUT + "/reflection-card-t1.md", encoding="utf-8").read()
MATRIX = json.load(open(OUT + "/artifacts/coverage-matrix.json", encoding="utf-8"))["matrix"]
STATE = ("codegraph run state: index_state=fresh checked_at=2026-12-18T19:45:39Z worktree_root=%s projectPath=%s" % (ROOT, ROOT))


def section(name):
    m = re.search(r"(?ms)^# %s\n(.*?)(?=^# |\Z)" % re.escape(name), CARD)
    return "# %s\n%s" % (name, m.group(1).strip("\n")) if m else ""


def hunk(path, start, end, lang):
    lines = open(ROOT + "/" + path, encoding="utf-8").read().split("\n")[start - 1 : end]
    return "### %s:%d-%d\n\n```%s\n%s\n```\n" % (path, start, end, lang, "\n".join(lines))


def coverage(ids):
    rows = ["| Requirement | Spec line | Match | Plan task | Quote |", "|---|---|---|---|---|"]
    for m in MATRIX:
        if m["id"] in ids:
            rows.append("| %s | %d | %s (%.2f) | %s | %s |" % (m["id"], m["line"], m["match"], m["ratio"], ", ".join(m["tasks"]) or "none", m["quote"].replace("|", "\\|")))
    return "\n".join(rows)


COMMON = """Return your result as the final message of your turn: a card in YAML, nothing else. Fields:
reviewer: <N>
persona: <persona>
verdict: PASS | FAIL   # FAIL only when a Blocking finding exists
findings:
  - id: F1
    grade: Blocking | Medium | Note
    claim: <one or two sentences>
    evidence: [<file:line, the line you Read>]
    consequence: <what changes if it is corrected>
    inferred: false | true   # true when you could not cite a line
self_confidence: <0.00-1.00>
reviewer_model_self_report: <the model you are running as, one line>
Grade by consequence, not label. Blocking only when correcting the text would change a named decision, outcome or acceptance check the plan rests on, or a required step is absent, or following the plan would lose data or act outside its scope; name which. A defect in substance that nothing named rests on is Medium. Wording, formatting, a wrong tag or line number on a true statement is a Note. A zero-finding review is valid: say what you checked. Do not invent findings. You are read-only: no commands, no edits; audit the supplied evidence plus what you can Read, Grep and Glob in the checkout at %s. Re-Read every file:line before you cite it. Call codegraph tools only because the run state line says index_state=fresh, passing that projectPath. A claim you cannot ground is tagged inferred: true. The Tier 1 card below was written by the same session that wrote the plan: treat it as a lead to test, not as a verdict, and disagree with it where the evidence says so.
""" % ROOT

PERSONAS = {
    1: ("analyzer", "analyzer: find where the plan's described mechanism would not do what the spec requires. Test each task's described code change against the real source in the hunks (and the rest of the files named in the plan): wrong line anchors, wrong helper names, call paths that bypass the new check, states the plan does not handle.",
        ["Verdict", "Findings", "Checked and found consistent"],
        [("src/superclaude/cli/asks/relay.py", 471, 514, "python"), ("src/superclaude/cli/asks/store.py", 215, 243, "python"),
         ("src/superclaude/cli/asks/decision_ingest.py", 1053, 1099, "python"), ("src/superclaude/cli/sweep/asks.py", 696, 732, "python"),
         (PKG_REL + "/TASK-WF-remediationSourc-20261218-202752.md", 30, 52, "markdown"), (PKG_REL + "/TASK-WF-remediationSourc-20261218-202752.md", 88, 132, "markdown")],
        {"INF-003", "INF-005", "INF-006", "INF-012", "INF-013", "INF-016", "INF-021", "INF-022", "INF-025", "INF-026", "INF-029"}),
    2: ("qa", "qa: audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check that every acceptance criterion of the spec can be verified by a step in some task, and that each task's acceptance criteria are testable as written.",
        ["Verdict", "Coverage (spec has no labeled IDs: parsed 0, inferred 30; full matrix in artifacts/coverage-matrix.json)", "Findings", "Checked and found consistent", "Gaps in grounding"],
        [(PKG_REL + "/source.md", 1, 86, "markdown"), (PKG_REL + "/TASK-WF-remediationSourc-20261218-202752.md", 17, 27, "markdown"), (PKG_REL + "/TASK-WF-remediationSourc-20261218-202752.md", 100, 132, "markdown")],
        {m["id"] for m in MATRIX}),
}

for n, (persona, lens, secs, hunks, ids) in PERSONAS.items():
    body = ["# Reviewer %d brief (%s)\n" % (n, persona), "Spec: %s/source.md. Plan: %s/TASK-WF-remediationSourc-20261218-202752.md. Mode: UC-1 pre-execution review of a plan; nothing has been implemented. Lens, %s\n" % (PKG_REL, PKG_REL, lens), COMMON,
            "## T1 card excerpt\n", "\n\n".join(section(s) for s in secs) + "\n",
            "## Grounding hunks\n", STATE + "\n", "\n".join(hunk(*h) for h in hunks),
            "## Coverage slice\n", coverage(ids) + "\n"]
    open("%s/reviewer-briefs/reviewer-%d.md" % (OUT, n), "w", encoding="utf-8").write("\n".join(body))
    print("brief", n, persona, len("\n".join(body)), "chars; sections", [s for s in secs if not section(s)])
