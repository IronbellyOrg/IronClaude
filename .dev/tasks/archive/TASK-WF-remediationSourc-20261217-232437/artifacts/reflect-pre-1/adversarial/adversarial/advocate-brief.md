# Advocate brief (shared by all three advocates; written by the debate-orchestrator)

You are an advocate agent in a structured adversarial debate (the sc:adversarial pipeline, Mode A, depth standard, focus: correctness, coverage, deviation-classification). The three "variants" are three independent read-only reviews (reviewer cards) of ONE implementation plan. You argue for your own card's findings, grades and verified_ok items; you do not argue for the plan.

## Paths (all absolute; PKG = /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437)
- The plan: PKG/TASK-WF-remediationSourc-20261217-232437.md
- The spec the plan must deliver: PKG/source.md
- Variant 1 (reviewer 1, analyzer, sonnet): PKG/artifacts/reflect-pre-1/adversarial/adversarial/variant-1-original.md
- Variant 2 (reviewer 2, qa, haiku): PKG/artifacts/reflect-pre-1/adversarial/adversarial/variant-2-original.md
- Variant 3 (reviewer 3, refactorer, opus): PKG/artifacts/reflect-pre-1/adversarial/adversarial/variant-3-original.md
- Diff analysis (diff points S-NNN, C-NNN, X-NNN, A-NNN): PKG/artifacts/reflect-pre-1/adversarial/adversarial/diff-analysis.md
- Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-1443 (read any cited file to check a citation)
- Coverage matrix (context): PKG/artifacts/reflect-pre-1/artifacts/coverage-matrix.md

## The grading rule (authoritative; grades in this debate follow it, whatever label a reviewer used)
Blocking only when one of these holds, and the finding says which and names the affected action and evidence:
- Decision: correcting the text would change a named decision, recommendation, behaviour, acceptance check or quoted number the plan rests on, or the stated reason for it is false.
- Missing: a required deliverable, behaviour or step named by the spec, template or acceptance criteria is absent in substance.
- Safety: data loss, secret exposure, safety boundary, or acting outside declared scope.
Medium: a real defect in substance that nothing named rests on.
Note: wording, formatting, a wrong label, citation or line number on a true statement.
The label a reviewer used is information, never the grade.

## Facts already checked by the orchestrator (neutral evidence, you may re-check any of them)
- F1. A scratch script (PKG/artifacts/reflect-pre-1/adversarial/adversarial/probe-lifecycle.py) used only the helpers of tests/sweep/test_classify.py (make_ctx, orca, run, sweep_input) and the production `report.to_json(result, ctx, "")`. Result: outcome succeeded, partial, failed gave detail.dimensions.lifecycle "settled"; outcome None gave "unknown"; outcome in_progress gave "running".
- F2. tests/sweep/test_classify.py:26 already imports `report as report_module` and line 2318 uses `report_module.render(result, ctx)` on a `run(...)` result. test_classify.py is one of the plan's allowed files (plan lines 19, 60-62).
- F3. tests/coord_watch/test_module.py:328 edits a row dict after `world.scan(...)` returns (`data["rows"][0]["notes"] = [...]`). scan() at test_module.py:41-61 hardcodes `"rule": "running"`.
- F4. src/superclaude/cli/coord_watch/changes.py:36 sets HYSTERESIS_S = 240.
- F5. Makefile lines 48-50: `lint: lint-architecture` then `uv run ruff check .`; no type checker is named in the Makefile.
- F6. No `sc:issue:criteria` block exists in PKG (grep count 0); the workflow quality gate that requires REQ ids on a `Covers:` line (~/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:30) applies only when that block exists.
- F7. tests/coord_watch/test_observation.py:14-22 does not import Row; tests/coord_watch/test_changes.py:38 and test_pending.py:41 build Row(...) directly.

## Rules
1. Argue for your variant's strengths with evidence (finding ids, file:line you have Read). Cite for every claim.
2. STEELMAN FIRST: for each opposing variant, state the strongest version of its argument and what it gets right, before any critique.
3. Acknowledge real weaknesses of your own variant honestly (concessions).
4. For each shared assumption A-002, A-003, A-004, A-005 in diff-analysis.md, answer exactly one of ACCEPT, REJECT or QUALIFY with a reason and evidence. An omitted A-NNN is flagged.
5. For each diff point you take a position on, name the winner (V1, V2, V3, "none" or "merge") and, for grade questions, the final grade you argue for under the grading rule above (Blocking with its reason, Medium, or Note). You must cover at least C-001, C-002, C-003, C-005, C-006, C-007, X-001, X-002, X-003 and A-002 to A-005; cover others if you have something to say.
6. Do not invent facts. If you cannot verify something, write [INFERRED] or "unchecked".

## Hard constraints
- Read-only on everything except the one output file you are told to write. Never edit the plan, the spec, the cards or any repo file.
- In any Bash command do not write the word `orca`, or `git` together with commit, push, merge or pull, or `gh` with `api` (a guard hook blocks the whole call). Prefer Read, Grep and Glob. Bare `python` and `python3` are blocked: use `uv run`. No foreground `sleep`.
- Never print or write a secret (token, key, password).
- Do not send messages to other sessions; do not run /sc: commands; do not spawn other agents.
- Write real timestamps only (take them from `date -u`); never from memory.
- Plain English, no em dashes.

## Output format (write it to the file path in your prompt, with the Write tool; create a header stub first, then fill it)
# Round <1 or 2> advocate: Variant <N> (<model>:<persona>)
## Position summary (1 to 3 sentences)
## Steelman of each opposing variant
## Strengths claimed (numbered, each with evidence)
## Weaknesses identified in the other variants (numbered, each with evidence)
## Concessions
## Shared assumptions: A-002, A-003, A-004, A-005 (ACCEPT / REJECT / QUALIFY each, with reason)
## Per-point positions (table: point id | winner | argued final grade (grade questions only) | one-line evidence)
Return in your final message only the output file path and a two-line summary.
