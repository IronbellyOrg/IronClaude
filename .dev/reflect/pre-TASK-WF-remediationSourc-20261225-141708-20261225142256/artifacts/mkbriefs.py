"""Write the two reviewer briefs, the input snapshot and tier_decision.yaml. Run from the repo root."""
import hashlib
import json
import re

O = ".dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256"
P = ".dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708"
SPEC = P + "/source.md"
PLAN = P + "/TASK-WF-remediationSourc-20261225-141708.md"
ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-1853"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def numbered(path, a=None, b=None):
    lines = open(path).read().split("\n")
    a = a or 1
    b = b or len(lines)
    return "\n".join("%d\t%s" % (i, lines[i - 1]) for i in range(a, b + 1))


files = sorted([(PLAN, sha(PLAN)), (SPEC, sha(SPEC))])
tree = hashlib.sha256(json.dumps(files).encode()).hexdigest()
with open(O + "/artifacts/input-snapshot.yaml", "w") as f:
    f.write("input_tree_sha256: %s\nfile_list:\n" % tree)
    for p, h in files:
        f.write("  - path: %s\n    sha256: %s\n" % (p, h))
    f.write("file_count: %d\n" % len(files))

card = open(O + "/t1-card.md").read()
matrix = open(O + "/artifacts/coverage-matrix.md").read()
FINDINGS_LINE = (
    'End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced '
    'findings-v2 block (the code fence\'s label is exactly "findings-v2", never "json"): JSON lines, one object '
    "per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or "
    "false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, "
    'other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs '
    "(requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative "
    "path, line_start, line_end and an optional quote). Example line: "
    '{"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":'
    '"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md",'
    '"line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model '
    "you are running as in one line."
)
RUN = "codegraph run state: index_state=fresh checked_at=2026-12-25T14:23:10Z worktree_root=%s projectPath=%s" % (ROOT, ROOT)


def section(title, pat):
    m = re.search(r"^## %s\n.*?(?=^## |\Z)" % pat, card, re.S | re.M)
    return m.group(0)


def hunk(path, a=None, b=None, lang="text"):
    n = len(open(path).read().split("\n"))
    return "### %s:%d-%d\n\n````%s\n%s\n````\n" % (path, a or 1, b or n, lang, numbered(path, a, b))


COMMON = (
    "You review a plan BEFORE it is executed. The plan is the file `%s`; the document it must fulfil is `%s`. "
    "You are read-only: return your card as your reply, write no file, run nothing. Look for concrete defects: "
    "an acceptance line that cannot be met as written, a requirement of the spec the plan drops or contradicts, "
    "a step that would let a command pass that a guard refuses today, a task that cannot be done from what it "
    "names, a wrong file or line. Grade each finding by what changes if the flawed text is corrected: Blocking "
    "only when a named decision, required behaviour, acceptance check or quoted number rests on it, when a "
    "required deliverable is missing in substance, or when following the text would break a safety boundary; a "
    "real weakness nothing rests on is Medium (severity MAJOR, blocking false); wording only is a Note (MINOR). "
    "A zero-finding card is valid: then say what you checked. Do not invent findings. Cite plan and spec lines "
    "you have read (line numbers are in the hunks below; you may also Read the repository files the plan names, "
    "for example the test files and the two guard scripts under src/superclaude/hooks/scripts/). The Tier 1 "
    "card below was written by the plan's author; treat it as a claim to test, not as a finding list to copy.\n\n"
) % (PLAN, SPEC)

briefs = {
    1: (
        "analyzer",
        "Persona lens: analyzer. Check the logic of each task against the real code and tests: are the listed "
        "rows really refused or allowed today as the plan says, can each acceptance line be met, do the task "
        "dependencies and the order of failing and passing tests hold, are the named lines right.\n\n",
        section("Findings", "Findings") + "\n" + section("Risks checked", "Risks checked"),
        [hunk(PLAN, lang="markdown")],
        "\n".join(l for l in matrix.split("\n") if l.startswith("| id") or l.startswith("|---") or "| parsed |" in l or "INF-0" in l and "| none |" in l),
    ),
    2: (
        "qa",
        "Persona lens: qa. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any "
        "requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Check that every "
        "acceptance bullet of the spec (its Acceptance section and its test lists) has an acceptance line in a "
        "task that would fail if the requirement were ignored.\n\n",
        section("Coverage", "Coverage") + "\n" + section("Best-practice grade", "Best-practice grade"),
        [hunk(SPEC, lang="markdown"), hunk(PLAN, lang="markdown")],
        matrix,
    ),
}
for n, (persona, lens, excerpt, hunks, cov) in briefs.items():
    with open("%s/reviewer-briefs/reviewer-%d.md" % (O, n), "w") as f:
        f.write("# Reviewer %d brief (persona: %s)\n\n%s%s" % (n, persona, COMMON, lens))
        f.write("## T1 card excerpt\n\n%s\n\n%s\n\n" % (excerpt.strip(), FINDINGS_LINE))
        f.write("## Grounding hunks\n\n%s\n\n%s\n" % (RUN, "\n".join(hunks)))
        f.write("## Coverage slice\n\n%s\n" % cov)

with open(O + "/artifacts/tier_decision.yaml", "w") as f:
    f.write(
        "selected_tier: 2\nfired_rule_number: 6\ncoverage_degraded: parsed-sparse\nsurface_unreached: null\n"
        "composite_score: 5\nper_signal_breakdown:\n  scope_size: 1\n  task_count: 1\n  blast_radius: 1\n"
        "  spec_density: 1\n  ambiguity_signals: 1\n"
        "escalation_reason: parsed-sparse pre-filter forbids a Tier 1 stop (48 inferred rows against 10 parsed); the calibrated confidence is recorded in audit.log\n"
        "t2_engine_requested: panel\nt2_engine_effective: panel\npanel_fallback_reason: null\n"
    )
print(tree)
print(sha(ROOT + "/../../../../.claude/skills/sc-reflect-protocol/refs/reviewer-spec.md") if False else sha("/home/coder/.claude/skills/sc-reflect-protocol/refs/reviewer-spec.md"))
