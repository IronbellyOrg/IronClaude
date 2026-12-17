"""Step 3B.0 (run 2): materialize the per-reviewer brief packages (three sections, verbatim hunks)."""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
PK = ".dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027"
PLAN = f"{PK}/TASK-WF-designSpecRegen1-20261213-071027.md"
SPEC = f"{PK}/source.md"
REM = "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"
MR = ".dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md"
RUN_STATE = ("codegraph run state: index_state=fresh checked_at=2026-12-13T07:25:59Z "
             "worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1319 "
             "projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1319")
PLAN_LINES = len(Path(PLAN).read_text().splitlines())
SPEC_LINES = len(Path(SPEC).read_text().splitlines())

FINDINGS_LINE = (
    'End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced '
    'findings-v2 block (the code fence\'s label is exactly "findings-v2", never "json"): JSON lines, one object '
    'per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or '
    'false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, '
    'other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs '
    '(requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative '
    'path, line_start, line_end and, whenever the finding rests on a quote, a quote of at least 12 characters '
    'copied verbatim from the cited lines). Example line: {"id":"F1","severity":"MAJOR","blocking":false,'
    '"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],'
    '"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. Emit exactly one findings-v2 '
    'fence and no other fenced block labelled findings. After the block add a '
    'reviewer_model_self_report line stating the model you are running as in one line.'
)

TASK = """You audit a PLAN before it is executed (UC-1, pre-execution). The plan is the first hunk under `## Grounding hunks`; the spec it must deliver is `""" + SPEC + """` (also read it with Read). The plan is a tasklist for changing `/sc:workflow` Wave 4R routing (issue 1319). This plan is a REGENERATION: the final section of the spec (the regeneration notes, spec lines 233-255) lists the 8 blocking, Medium and Note findings that the first plan had; check that this plan fixes each of them and does not repeat the Medium and Note points, and look for new defects. Find concrete defects of the plan: a task that contradicts itself, the spec or the code it names; an acceptance check that cannot pass where it is stated (including an acceptance bullet that names a result a later task writes); a wrong file, line or symbol; a wrong order or missing dependency; a spec requirement the plan does not deliver. Verify every claim against the files with Read, Grep and Glob (codegraph only when the run state line says fresh); do not run commands. The Tier 1 excerpt below is another reviewer's view: treat it as a lead to confirm or refute, and report anything it missed. Report only what you verified, with file and line citations.

Grading (the rule of the reflect agent file): a finding is blocking (blocking true, severity CRITICAL or MAJOR) only when, by what changes if it is corrected, it changes a named decision, required behaviour, acceptance check or quoted number the plan rests on (Decision), a required deliverable is absent in substance (Missing), or following the text would lose data, expose a secret or act outside the declared scope (Safety). A real weakness that nothing named rests on is Medium (severity MAJOR, blocking false). Wording, formatting or a wrong label on a true statement is a Note (severity MINOR). Zero findings is a valid result if you state what you checked."""

PERSONA = {
    1: ("analyzer", "Lens: analyzer. Look for contradictions inside the plan and between plan, spec and code; impossible acceptance checks; wrong dependencies, order and line or symbol claims; behaviour the spec requires that no task delivers."),
    2: ("qa", "Lens: qa. Look at coverage and acceptance: can each acceptance criterion be run and pass at the point where it is stated; is every spec requirement delivered by a task. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding."),
}


def hunk(path, a, b):
    lines = Path(path).read_text().splitlines()[a - 1:b]
    lang = "python" if path.endswith(".py") else "markdown"
    body = "\n".join(lines)
    fence = "````" if "```" in body else "```"
    return f"### {path}:{a}-{b}\n\n{fence}{lang}\n{body}\n{fence}\n"


def excerpt(card, heads):
    out, keep = [], False
    for ln in card.splitlines():
        if ln.startswith("## "):
            keep = any(ln.startswith(h) for h in heads)
        if keep:
            out.append("#### " + ln[3:] if ln.startswith("## ") else ln)
    return "\n".join(out)


card = (OUT / "t1-card.md").read_text()
cm = json.loads((OUT / "artifacts" / "coverage-matrix.json").read_text())["matrix"]


def slice_rows(rows):
    t = ["| Requirement / Task | Card ID | Status | Grounding |", "|---|---|---|---|"]
    for r in rows:
        status = "covered" if r["match_method"] != "none" else "UNMATCHED"
        tasks = ",".join("Task %s" % x for x in r["matched_task_ids"]) or "none"
        q = r.get("quote", "")[:90].replace("|", "/")
        ground = ("source.md:%s %s" % (r["line"], q)) if r["source"] == "inferred" else "source.md:222-231"
        t.append("| %s (%s, %s%s) | %s | %s | %s |" % (
            r["requirement_id"], r["source"], r["match_method"],
            (" %.2f" % r["ratio"]) if "ratio" in r else "", tasks, status, ground))
    return "\n".join(t)


parsed = [r for r in cm if r["source"] == "parsed"]
unmatched = [r for r in cm if r["match_method"] == "none" and r["source"] == "inferred"]
inferred_all = [r for r in cm if r["source"] == "inferred"]

H = {
    1: [hunk(PLAN, 1, PLAN_LINES), hunk(SPEC, 44, 138), hunk(SPEC, 152, 159), hunk(SPEC, 193, 207),
        hunk(SPEC, 233, SPEC_LINES),
        hunk(REM, 36, 39), hunk(REM, 65, 112), hunk(REM, 125, 136), hunk(REM, 587, 608),
        hunk(REM, 644, 665), hunk(REM, 702, 764), hunk(MR, 184, 184)],
    2: [hunk(PLAN, 1, PLAN_LINES), hunk(SPEC, 1, SPEC_LINES)],
}
EX = {1: ("## Gap registry", "## Risk register"), 2: ("## Coverage / acceptance", "## Recommendations")}
COV = {1: parsed + unmatched, 2: parsed + inferred_all}

(OUT / "reviewer-briefs").mkdir(exist_ok=True)
for n in (1, 2):
    persona, line = PERSONA[n]
    text = (
        "## T1 card excerpt\n\n" + TASK + "\n\n" + line + "\n\n"
        + excerpt(card, EX[n]) + "\n\n" + FINDINGS_LINE + "\n\n"
        "## Grounding hunks\n\n" + RUN_STATE + "\n\n" + "\n".join(H[n]) + "\n"
        "## Coverage slice\n\n" + slice_rows(COV[n]) + "\n"
    )
    (OUT / "reviewer-briefs" / f"reviewer-{n}.md").write_text(text)
    print(n, persona, len(text.splitlines()), "lines;", len(re.findall(r"^## ", text, re.M)), "h2 sections")
