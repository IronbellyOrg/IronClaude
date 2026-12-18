# Reviewer brief 1 (persona: analyzer, model class: sonnet)

You are an independent, read-only reviewer of a PROPOSED implementation plan (pre-execution). You may only Read, Grep and Glob. Do NOT run commands, tests or git. Audit only what this brief and the files named in it show. Report the card as plain text in your reply (the orchestrator saves it); do not claim a file path.

## Review target

- Spec (what must be delivered): `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/source.md`
- Plan under review (7 tasks, 4 phases): `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/TASK-WF-remediationSourc-20261217-232437.md`
- Repository root for source files: `/home/coder/workspaces/worktrees/IronClaude/issue-1443`

## Your lens: correctness of the design against the real code

Check whether Tasks 4 and 6 (the changes to `src/superclaude/cli/coord_watch/observation.py`) would do what the spec says when applied to the real code, and whether the plan misdescribes the code. Look for: a case where the described `_unread_rows` rule marks a row read that should stay unread (or the reverse); an interaction with `terminal_ask` rows, `fold`, the `new_decision` branch or the `unread_ticks` counter in `src/superclaude/cli/coord_watch/changes.py`; a claim in the plan about a line, symbol or caller that does not match the file.

## Grounding hunks (Read these ranges first)

1. Codegraph run state: `index_state: fresh`, `checked_at: 2026-12-17T23:25:04Z`, `worktree_root` and `projectPath` both `/home/coder/workspaces/worktrees/IronClaude/issue-1443`. Call codegraph only if `index_state` is `fresh` (it is); rows are leads, Read before citing.
2. `src/superclaude/cli/coord_watch/observation.py` lines 35 to 100 (constants, `Row`), 127 to 200 (`_parse_row`, `_unread_rows`), 201 to 310 (`observe`, `diff_fields`, `fold`).
3. `src/superclaude/cli/coord_watch/changes.py` lines 236 to 330 (`confirmed`, `candidate`, `detect` loop) and the `_seed` function near line 164.
4. `src/superclaude/cli/sweep/probes.py` lines 2125 to 2140 and 2310 to 2345 (the `worktree removed: contract gone` reason and where the contract source row is kept).
5. `src/superclaude/cli/sweep/classify.py` lines 60 to 95 (the `NOTE_*` constants), 265 to 280, 975 to 995, 949 to 954.

## Coverage slice

The spec's acceptance bullets map to tasks as: unread exemptions (lines 24 to 27) -> Tasks 1, 4; guard for a cleaned row (line 28) -> Tasks 5, 6; replay witnesses (line 29) -> Tasks 4, 7.

## Grading rule (use exactly this)

- Blocking only if one of: Decision (correcting it changes a named decision, behaviour, acceptance check or number the plan rests on), Missing (a required deliverable, behaviour or step of the spec is absent in substance), Safety (data loss, secret exposure, or acting outside the declared scope). Say which, name the affected action, give evidence.
- Medium: a real defect in substance that nothing named rests on. Note: wording, formatting, a wrong tag or line number on a true statement.
- A zero-finding result is valid; if you find nothing, list what you checked. Never invent a finding.
- Every claim needs a `file:line` citation you have Read, or the tag `[INFERRED]`.

## Output (plain text, this shape)

```yaml
reviewer: 1
persona: analyzer
verdict: PASS | FAIL        # FAIL only with at least one Blocking finding
findings:
  - id: A1
    grade: Blocking | Medium | Note
    blocking_reason: Decision | Missing | Safety | null
    claim: <one sentence>
    evidence: <file:line citations, or [INFERRED]>
    consequence_if_corrected: <what changes>
    suggested_fix: <smallest edit to the plan>
verified_ok: [<claims you checked and found correct, with file:line>]
checked: <what you looked at>
self_confidence: <0.0-1.0>
```
