"""Step 3B.0: materialize the two self-contained reviewer briefs (refs/reviewer-spec.md).

Usage (from the repository root): uv run python -I make_briefs.py
"""
import json
import pathlib

PKG = pathlib.Path(".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506")
OUT = PKG / "artifacts/reflect-pre"
PLAN = PKG / "TASK-WF-designSpecR2-20261222-145506.md"
SPEC = PKG / "source.md"
card = (OUT / "t1-card.md").read_text(encoding="utf-8").splitlines()
matrix = json.loads((OUT / "artifacts/coverage-matrix.json").read_text(encoding="utf-8"))
kinds = {r["id"]: r["kind"] for r in json.loads((OUT / "artifacts/pass2-inferred.json").read_text(encoding="utf-8"))}


def section(title):
    start = next(i for i, l in enumerate(card) if l.startswith("## " + title))
    end = next((i for i in range(start + 1, len(card)) if card[i].startswith("## ")), len(card))
    body = card[start:end]
    body[0] = "**" + body[0][3:] + "**"  # keep the brief at exactly three H2 sections
    return "\n".join(body).rstrip()


def hunk(path, a, b, lang=""):
    lines = path.read_text(encoding="utf-8").splitlines()[a - 1:b]
    body = "\n".join(lines)
    return f"### {path}:{a}-{b}\n\n````{lang}\n{body}\n````\n"


INSTR = (
    'End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced '
    'findings-v2 block (the code fence\'s label is exactly "findings-v2", never "json"): JSON lines, one '
    'object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking '
    '(true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, '
    'missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 '
    'characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or '
    'spec, a repo-relative path, line_start, line_end and an optional quote). Example line: '
    '{"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre",'
    '"claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md",'
    '"line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model '
    'you are running as in one line.'
)
RULE = (
    "Grading rule for your findings (set `blocking` accordingly): a finding is blocking (true, severity "
    "CRITICAL or MAJOR) only when it changes a named decision, destination, required behaviour or acceptance "
    "check the plan rests on (Decision), when a required deliverable or step named by the spec is absent in "
    "substance (Missing), or when following the plan would lose or expose data or a secret, break a safety "
    "boundary or act outside the declared scope (Safety). A real defect that nothing named rests on is "
    "severity MAJOR with blocking false (Medium). A defect of form only (wording, formatting, a wrong tag or "
    "line number on a true statement) is severity MINOR (Note). Report each defect with evidence and name the "
    "consequence of correcting it; a review that finds no defect states what it checked."
)
STATE = (
    "codegraph run state: index_state=fresh checked_at=2026-12-22T15:01:49Z "
    "worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1301 "
    "projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1301"
)
unm = [r for r in matrix["rows"] if r["source"] == "inferred" and not r["matched_task_ids"]]
parsed = [r for r in matrix["rows"] if r["source"] == "parsed"]


def table(rows):
    out = ["| Requirement | Source | Matched task | Method | Quote (inferred rows) |", "|---|---|---|---|---|"]
    for r in rows:
        q = (r.get("quote") or "").replace("|", "\\|")
        out.append(f"| {r['requirement_id']} | {r['source']} | {', '.join(r['matched_task_ids']) or 'none'} | "
                   f"{r['match_method']} | {q} |")
    return "\n".join(out)


analyzer_kinds = {"rule", "edit", "scope", "decision", "doc"}
rows_a = [r for r in unm if kinds.get(r["requirement_id"]) in analyzer_kinds]
rows_q = parsed + [r for r in unm if kinds.get(r["requirement_id"]) not in analyzer_kinds]

briefs = {
    1: dict(persona="analyzer", lens="focus on root-cause analysis and evidence-based reasoning for code",
            extra="Check the plan's claims about the real code (the helper issue_prepare.py, the tests and the refs it names) "
                  "against the files you can Read: a task that names a symbol, line or sentence that does not exist, or an "
                  "edit that would break a pinned test, is a finding.",
            excerpt=[section("Findings"), section("Risks")], rows=rows_a),
    2: dict(persona="qa", lens="focus on test surface, edge cases, regression risk, and acceptance criteria",
            extra="Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any "
                  "requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Also check that "
                  "each task's acceptance criteria can be run and that task order and Depends on lines are consistent.",
            excerpt=[section("Coverage (deterministic matcher"),
                     section("Reading of the 10 unmapped rows")],
            rows=rows_q),
}
(OUT / "reviewer-briefs").mkdir(exist_ok=True)
for n, b in briefs.items():
    text = f"""# Reviewer brief {n} (reflect-pre, UC-1)

You are reviewer {n}. Persona lens: {b['persona']} ({b['lens']}). You are a read-only reviewer of a PLAN against the SPEC it was built from: you have no shell and edit nothing; audit only the evidence below plus what you can Read, Grep and Glob. Review target: the plan `{PLAN}` against the spec snapshot `{SPEC}` (every `file:line` is repo-relative; read any file in pieces of at most 80 lines). The plan was written to implement a revised design: Priority becomes the first heading of eight issue templates, one criteria name is used, and `/sc:issue --create` writes the chosen Priority to the issue fields. {b['extra']}

{RULE}

## T1 card excerpt

{chr(10).join(b['excerpt'])}

{INSTR}

## Grounding hunks

{STATE}

{hunk(PLAN, 1, 30, 'markdown')}
{hunk(PLAN, 31, 78, 'markdown')}
{hunk(PLAN, 79, 140, 'markdown')}
{hunk(PLAN, 141, 200, 'markdown')}
{hunk(PLAN, 201, 260, 'markdown')}
{hunk(PLAN, 261, 311, 'markdown')}
{hunk(SPEC, 1, 70, 'markdown')}
{hunk(SPEC, 71, 135, 'markdown')}
{hunk(SPEC, 136, 178, 'markdown')}
## Coverage slice

{table(b['rows'])}
"""
    (OUT / "reviewer-briefs" / f"reviewer-{n}.md").write_text(text, encoding="utf-8")
    print(n, len(text.splitlines()), "lines;", len(b["rows"]), "coverage rows;", len(text), "chars")
